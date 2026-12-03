"""Count dialogue words, check beat pacing (<= 2.25 w/s), and verify meelTe script rules.

Usage:
    python tools/check_script.py <script.md> [--used-lines refernces/used-lines.json] [--json]
"""

import argparse
import json
import re
import sys
from pathlib import Path

MAX_WORDS_PER_SEC = 2.25
TARGET_DURATION_S = 40.0
MAX_TOTAL_WORDS = 90
TIME_RANGE_RE = re.compile(r"(\d+(?:\.\d+)?)\s*[-–—]\s*(\d+(?:\.\d+)?)\s*s", re.IGNORECASE)
QUOTED_RE = re.compile(r'"([^"]+)"')
SPEAKER_PREFIX_RE = re.compile(r"\*\*[^*]+:\*\*\s*")


def normalize_line(text: str) -> str:
    """Lowercase and collapse whitespace/punctuation for cross-script duplicate checks."""
    cleaned = re.sub(r"[\"'*_`]", "", text).strip().lower()
    return re.sub(r"\s+", " ", cleaned)


def extract_spoken_text(dialogue_cell: str) -> str:
    """Extract spoken words from a scene-table Dialogue cell."""
    quotes = QUOTED_RE.findall(dialogue_cell)
    if quotes:
        return " ".join(quotes)
    # Fallback: strip markdown speaker labels and HTML breaks
    plain = re.sub(r"<br\s*/?>", " ", dialogue_cell, flags=re.IGNORECASE)
    plain = SPEAKER_PREFIX_RE.sub("", plain)
    plain = re.sub(r"[*_`]", "", plain)
    return plain.strip()


def count_words(text: str) -> int:
    """Count spoken words, ignoring standalone dashes."""
    tokens = [t for t in text.split() if re.search(r"[A-Za-z0-9\u0900-\u097F]", t)]
    return len(tokens)


def parse_scene_table(md_text: str) -> list[dict]:
    """Parse rows from the 4- or 5-column house scene table."""
    beats = []
    in_table = False
    dialogue_idx = 2
    for line in md_text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            if in_table:
                break
            continue
        cols = [c.strip() for c in stripped.split("|")[1:-1]]
        if not cols:
            continue
        if not in_table:
            lower_cols = [c.lower() for c in cols]
            if "time" in lower_cols and any("dialogue" in c for c in lower_cols):
                in_table = True
                dialogue_idx = next(
                    (i for i, c in enumerate(lower_cols) if "dialogue" in c), 2
                )
            continue
        # Skip separator row (|---|---|...)
        if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cols):
            continue
        if len(cols) <= dialogue_idx:
            continue

        time_cell = cols[0].replace("**", "").strip()
        m = TIME_RANGE_RE.search(time_cell)
        if not m:
            continue
        start_s, end_s = float(m.group(1)), float(m.group(2))
        duration_s = max(end_s - start_s, 0.1)
        spoken = extract_spoken_text(cols[dialogue_idx])
        words = count_words(spoken)
        wps = round(words / duration_s, 2)
        beats.append(
            {
                "time": time_cell,
                "start_s": start_s,
                "end_s": end_s,
                "duration_s": duration_s,
                "spoken": spoken,
                "words": words,
                "words_per_sec": wps,
                "pacing_ok": wps <= MAX_WORDS_PER_SEC,
                "meelte_mentions": len(re.findall(r"\bmeelte\b", spoken, re.IGNORECASE)),
            }
        )
    return beats


def extract_hooks_and_lines(md_text: str, beats: list[dict]) -> list[str]:
    """Collect hook, alternate hooks, and spoken beat lines for duplicate checking."""
    lines = []
    hook_m = re.search(r"##\s*3\.\s*Hook[^\n]*\n+(?:>.*\n)*", md_text)
    if hook_m:
        for q in QUOTED_RE.findall(hook_m.group(0)):
            lines.append(q)
    for b in beats:
        for q in QUOTED_RE.findall(f'"{b["spoken"]}"'):
            lines.append(q)
    alt_m = re.search(
        r"##\s*9\.\s*Other Hook Lines[^\n]*\n(.*?)(?:\n---|\Z)", md_text, re.S
    )
    if alt_m:
        for q in QUOTED_RE.findall(alt_m.group(1)):
            lines.append(q)
    return lines


def check_script(md_path: Path, used_lines_path: Path | None = None) -> dict:
    md_text = md_path.read_text(encoding="utf-8")
    beats = parse_scene_table(md_text)
    total_words = sum(b["words"] for b in beats)
    total_duration = max((b["end_s"] for b in beats), default=0.0)
    meelte_total = sum(b["meelte_mentions"] for b in beats)
    first_meelte_beat = next((b["time"] for b in beats if b["meelte_mentions"] > 0), None)

    claimed_m = re.search(
        r"Total dialogue word count:\s*\*\*(\d+)\s*words?\*\*", md_text, re.IGNORECASE
    )
    claimed_words = int(claimed_m.group(1)) if claimed_m else None

    duplicates = []
    if used_lines_path and used_lines_path.exists():
        data = json.loads(used_lines_path.read_text(encoding="utf-8"))
        used_map: dict[str, list[str]] = {}
        for entry in data.get("scripts", []):
            vid = entry.get("request_id", "unknown")
            if vid in md_path.stem:
                continue
            for item in (
                entry.get("hooks", [])
                + entry.get("alternate_hooks", [])
                + entry.get("key_lines", [])
            ):
                norm = normalize_line(item)
                if norm:
                    used_map.setdefault(norm, []).append(vid)

        for candidate in extract_hooks_and_lines(md_text, beats):
            for sub in re.split(r"(?<=[!?।.])\s+", candidate):
                norm = normalize_line(sub)
                if norm and norm in used_map:
                    duplicates.append({"line": sub.strip(), "seen_in": used_map[norm]})

    overpacked = [b for b in beats if not b["pacing_ok"]]
    return {
        "file": str(md_path),
        "beat_count": len(beats),
        "total_duration_s": total_duration,
        "target_duration_s": TARGET_DURATION_S,
        "duration_ok": abs(total_duration - TARGET_DURATION_S) < 0.01,
        "total_words": total_words,
        "max_total_words": MAX_TOTAL_WORDS,
        "total_words_ok": total_words <= MAX_TOTAL_WORDS,
        "claimed_words": claimed_words,
        "claimed_matches_actual": (claimed_words == total_words)
        if claimed_words is not None
        else None,
        "meelte_mentions": meelte_total,
        "first_meelte_beat": first_meelte_beat,
        "overpacked_beats": [
            {"time": b["time"], "words": b["words"], "wps": b["words_per_sec"]}
            for b in overpacked
        ],
        "duplicate_lines": duplicates,
        "beats": beats,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check script word count, pacing, and duplicates.")
    parser.add_argument("script", type=Path, help="Path to script .md file")
    parser.add_argument(
        "--used-lines",
        type=Path,
        default=Path("refernces/used-lines.json"),
        help="Path to used-lines.json (optional)",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"File not found: {args.script}", file=sys.stderr)
        return 2

    result = check_script(args.script, args.used_lines)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    print(f"File: {result['file']}")
    print(
        f"Duration: {result['total_duration_s']}s (target {result['target_duration_s']}s, ok={result['duration_ok']}) | "
        f"Actual words: {result['total_words']} (max {result['max_total_words']}, ok={result['total_words_ok']}) | "
        f"Claimed: {result['claimed_words']} "
        f"(match={result['claimed_matches_actual']})"
    )
    print(
        f"meelTe mentions: {result['meelte_mentions']} "
        f"(first at {result['first_meelte_beat']})"
    )
    print("Beats:")
    for b in result["beats"]:
        flag = "OK" if b["pacing_ok"] else f"OVER (>{MAX_WORDS_PER_SEC} w/s)"
        print(
            f"  {b['time']:<8} {b['words']:>2}w / {b['duration_s']:.1f}s "
            f"= {b['words_per_sec']:.2f} w/s [{flag}]"
        )
    if result["duplicate_lines"]:
        print("Duplicate lines vs used-lines:")
        for d in result["duplicate_lines"]:
            print(f"  - \"{d['line']}\" (seen in {', '.join(d['seen_in'])})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
