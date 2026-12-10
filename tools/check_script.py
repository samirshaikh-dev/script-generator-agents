"""Count dialogue words, check beat pacing (<= 2.0 w/s), and verify meelTe v3 script rules.

Usage:
    python tools/check_script.py <script.md> [--used-lines refernces/used-lines.json] [--json]
"""

import argparse
from difflib import SequenceMatcher
import json
import re
import sys
from pathlib import Path

MAX_WORDS_PER_SEC = 2.0
TARGET_DURATION_S = 35.0
TARGET_BEAT_COUNT = 4
MAX_TOTAL_WORDS = 60
MAX_FINAL_BEAT_WORDS = 8
NEAR_DUPLICATE_THRESHOLD = 0.70
FIRST_MEELTE_DEADLINE_S = 10.0
MIN_MEELTE_MENTIONS = 3
MAX_MEELTE_MENTIONS = 4
EXACT_CLOSING_VO = "Download the meelTe app. Now available on Play Store and App Store."
MANDATORY_HASHTAGS = (
    "#meelTe",
    "#LocalDiscovery",
    "#ShopLocal",
    "#SupportLocal",
    "#LocalBusiness",
)
BAD_BRAND_CASING_RE = re.compile(r"(?<![A-Za-z/._-])(Meelte|meelte|MELTE)(?![A-Za-z/._-])")
CLOCK_TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\s*(?:AM|PM)\b", re.IGNORECASE)
FILLER_PHRASES = (
    "arey waah",
    "yeh kya nayi cheez hai",
    "kya nayi cheez hai",
    "bilkul madam",
    "pack kar do",
)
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
    """Count spoken words, treating em/en-dashes as separators and ignoring standalone dashes."""
    normalized = re.sub(r"[—–]+", " ", text)
    tokens = [t for t in normalized.split() if re.search(r"[A-Za-z0-9\u0900-\u097F]", t)]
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
        is_exact_closing_vo = normalize_line(spoken) == normalize_line(EXACT_CLOSING_VO)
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
                "is_exact_closing_vo": is_exact_closing_vo,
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
    first_meelte_beat_obj = next((b for b in beats if b["meelte_mentions"] > 0), None)
    first_meelte_beat = first_meelte_beat_obj["time"] if first_meelte_beat_obj else None
    first_meelte_ok = (
        first_meelte_beat_obj is not None
        and first_meelte_beat_obj["start_s"] < FIRST_MEELTE_DEADLINE_S
    )

    timeline_gaps = []
    if beats:
        if abs(beats[0]["start_s"] - 0.0) > 0.01:
            timeline_gaps.append(f"Starts at {beats[0]['start_s']}s instead of 0s")
        for prev, curr in zip(beats, beats[1:]):
            if abs(prev["end_s"] - curr["start_s"]) > 0.01:
                timeline_gaps.append(f"Gap/overlap between {prev['time']} and {curr['time']}")
    contiguous_ok = len(beats) > 0 and len(timeline_gaps) == 0

    missing_hashtags = [tag for tag in MANDATORY_HASHTAGS if tag not in md_text]
    closing_vo_in_beats = any(b["is_exact_closing_vo"] for b in beats)
    bad_brand_casings = sorted(set(BAD_BRAND_CASING_RE.findall(md_text)))

    clock_time_warnings = []
    for line in md_text.splitlines():
        if "12:00 am" in line.lower() and "11:59 pm" in line.lower():
            continue
        for match in CLOCK_TIME_RE.findall(line):
            clock_time_warnings.append(match)

    claimed_m = re.search(
        r"Total dialogue word count:\s*\*\*(\d+)\s*words?\*\*", md_text, re.IGNORECASE
    )
    claimed_words = int(claimed_m.group(1)) if claimed_m else None

    claimed_wps_matches = re.findall(
        r"every\s+(?:dialogue\s+)?beat\s*(?:is\s*)?`?(?:at\s+or\s+under|<=|≤|under)\s*~?(\d+(?:\.\d+)?)\s*(?:words?/sec(?:ond)?|w/s)`?",
        md_text,
        re.IGNORECASE,
    )
    claimed_max_wps = float(claimed_wps_matches[0]) if claimed_wps_matches else None
    actual_max_wps = max((b["words_per_sec"] for b in beats), default=0.0)
    claimed_wps_ok = (
        claimed_max_wps is None or actual_max_wps <= claimed_max_wps
    )

    timing_conflicts = []
    for b in beats:
        if not b["pacing_ok"] and b.get("is_exact_closing_vo"):
            min_dur = round(b["words"] / MAX_WORDS_PER_SEC, 1)
            proposed_start = round(TARGET_DURATION_S - max(min_dur, 6.0), 1)
            timing_conflicts.append(
                {
                    "time": b["time"],
                    "words": b["words"],
                    "duration_s": b["duration_s"],
                    "wps": b["words_per_sec"],
                    "max_wps": MAX_WORDS_PER_SEC,
                    "proposed_fix": (
                        f"Exact required VO ({b['words']}w) runs at {b['words_per_sec']} w/s in {b['duration_s']}s. "
                        f"Extend closing beat to {proposed_start:.0f}–{TARGET_DURATION_S:.0f}s "
                        f"(trimming an earlier beat to keep total {TARGET_DURATION_S:.0f}s)."
                    ),
                }
            )

    secondary_cta_patterns = (
        r"\bdownload\s+the\s+meelte\s+app\b",
        r"\bnow\s+available\s+on\s+play\s+store\b",
        r"\bshare\s+k(?:ar|aro|ijiye)\b",
        r"\bfollow\b",
        r"\bsubscribe\b",
        r"\bcomment\s+mein\b",
        r"\bcoins?\s+pao\b",
        r"\bcoins?\s+kamao\b",
    )
    secondary_cta_warnings = []
    for b in beats:
        norm_spoken = normalize_line(b["spoken"])
        for pat in secondary_cta_patterns:
            if re.search(pat, norm_spoken, re.IGNORECASE):
                secondary_cta_warnings.append(
                    {"time": b["time"], "line": b["spoken"], "pattern": pat}
                )
                break

    duplicates = []
    near_duplicates = []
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
                if not norm:
                    continue
                if norm in used_map:
                    duplicates.append({"line": sub.strip(), "seen_in": used_map[norm]})
                elif len(norm.split()) >= 3:
                    best_ratio = 0.0
                    best_match = None
                    for used_norm, vids in used_map.items():
                        ratio = SequenceMatcher(None, norm, used_norm).ratio()
                        if ratio >= NEAR_DUPLICATE_THRESHOLD and ratio > best_ratio:
                            best_ratio = ratio
                            best_match = (used_norm, vids)
                    if best_match:
                        near_duplicates.append(
                            {
                                "line": sub.strip(),
                                "similar_to": best_match[0],
                                "similarity": round(best_ratio, 2),
                                "seen_in": best_match[1],
                            }
                        )

    filler_hits = []
    for b in beats:
        norm_spoken = normalize_line(b["spoken"])
        for phrase in FILLER_PHRASES:
            if phrase in norm_spoken:
                filler_hits.append({"time": b["time"], "phrase": phrase, "line": b["spoken"]})

    overpacked = [b for b in beats if not b["pacing_ok"]]
    beat_count_ok = len(beats) == TARGET_BEAT_COUNT
    duration_ok = abs(total_duration - TARGET_DURATION_S) < 0.01
    total_words_ok = total_words <= MAX_TOTAL_WORDS
    final_beat_words_ok = not beats or beats[-1]["words"] <= MAX_FINAL_BEAT_WORDS
    meelte_count_ok = MIN_MEELTE_MENTIONS <= meelte_total <= MAX_MEELTE_MENTIONS
    strict_failures = []
    if not beat_count_ok:
        strict_failures.append(f"beat_count {len(beats)} != {TARGET_BEAT_COUNT}")
    if not duration_ok:
        strict_failures.append(f"duration {total_duration}s != {TARGET_DURATION_S}s")
    if not total_words_ok:
        strict_failures.append(f"total_words {total_words} > {MAX_TOTAL_WORDS}")
    if not final_beat_words_ok:
        strict_failures.append(
            f"final beat words {beats[-1]['words']} > {MAX_FINAL_BEAT_WORDS}"
        )
    if claimed_words is not None and claimed_words != total_words:
        strict_failures.append(f"claimed_words {claimed_words} != actual {total_words}")
    if not claimed_wps_ok:
        strict_failures.append(
            f"claimed max {claimed_max_wps} w/s contradicted by actual {actual_max_wps} w/s"
        )
    if overpacked:
        strict_failures.append(f"{len(overpacked)} overpacked beat(s)")
    if secondary_cta_warnings:
        strict_failures.append(f"{len(secondary_cta_warnings)} secondary spoken CTA(s) in body beats")
    if not contiguous_ok:
        strict_failures.append("non-contiguous beat timeline")
    if not meelte_count_ok:
        strict_failures.append(f"meelTe mentions {meelte_total} not in {MIN_MEELTE_MENTIONS}-{MAX_MEELTE_MENTIONS}")
    if not first_meelte_ok:
        strict_failures.append(f"first meelTe mention not before {FIRST_MEELTE_DEADLINE_S}s")
    if closing_vo_in_beats:
        strict_failures.append("closing VO / end-card row must not be in the 35s beat table")
    if missing_hashtags:
        strict_failures.append(f"missing hashtags: {', '.join(missing_hashtags)}")
    if bad_brand_casings:
        strict_failures.append(f"bad brand casing: {', '.join(bad_brand_casings)}")
    if clock_time_warnings:
        strict_failures.append(f"clock times found: {', '.join(clock_time_warnings)}")
    if duplicates:
        strict_failures.append(f"{len(duplicates)} duplicate line(s)")
    if near_duplicates:
        strict_failures.append(f"{len(near_duplicates)} near-duplicate line(s)")
    if filler_hits:
        strict_failures.append(f"{len(filler_hits)} filler phrase(s)")

    return {
        "file": str(md_path),
        "beat_count": len(beats),
        "target_beat_count": TARGET_BEAT_COUNT,
        "beat_count_ok": beat_count_ok,
        "total_duration_s": total_duration,
        "target_duration_s": TARGET_DURATION_S,
        "duration_ok": duration_ok,
        "total_words": total_words,
        "max_total_words": MAX_TOTAL_WORDS,
        "total_words_ok": total_words_ok,
        "final_beat_words_ok": final_beat_words_ok,
        "claimed_words": claimed_words,
        "claimed_matches_actual": (claimed_words == total_words)
        if claimed_words is not None
        else None,
        "claimed_max_wps": claimed_max_wps,
        "actual_max_wps": actual_max_wps,
        "claimed_wps_ok": claimed_wps_ok,
        "timing_conflicts": timing_conflicts,
        "secondary_cta_warnings": secondary_cta_warnings,
        "contiguous_ok": contiguous_ok,
        "timeline_gaps": timeline_gaps,
        "meelte_mentions": meelte_total,
        "meelte_count_ok": meelte_count_ok,
        "first_meelte_beat": first_meelte_beat,
        "first_meelte_ok": first_meelte_ok,
        "closing_vo_in_beats": closing_vo_in_beats,
        "missing_hashtags": missing_hashtags,
        "bad_brand_casings": bad_brand_casings,
        "clock_time_warnings": clock_time_warnings,
        "overpacked_beats": [
            {"time": b["time"], "words": b["words"], "wps": b["words_per_sec"]}
            for b in overpacked
        ],
        "duplicate_lines": duplicates,
        "near_duplicate_lines": near_duplicates,
        "filler_phrases": filler_hits,
        "strict_ok": len(strict_failures) == 0,
        "strict_failures": strict_failures,
        "beats": beats,
    }


def append_used_lines(md_path: Path, used_lines_path: Path, beats: list[dict]) -> None:
    """Register approved script hooks and key lines into used-lines.json."""
    md_text = md_path.read_text(encoding="utf-8")
    req_m = re.search(r"VID-\d{4}-\d+", md_path.stem)
    request_id = req_m.group(0) if req_m else md_path.stem
    title_line = next((l.lstrip("# ").strip() for l in md_text.splitlines() if l.startswith("# ")), md_path.stem)

    alt_hooks: list[str] = []
    alt_m = re.search(
        r"##\s*9\.\s*Other Hook Lines[^\n]*\n(.*?)(?:\n---|\Z)", md_text, re.S
    )
    if alt_m:
        alt_hooks = [q.strip() for q in QUOTED_RE.findall(alt_m.group(1)) if q.strip()]

    key_lines: list[str] = []
    for b in beats:
        for q in QUOTED_RE.findall(f'"{b["spoken"]}"'):
            if q.strip():
                key_lines.append(q.strip())

    data = json.loads(used_lines_path.read_text(encoding="utf-8")) if used_lines_path.exists() else {"scripts": []}
    existing = next((s for s in data.get("scripts", []) if s.get("request_id") == request_id), {})
    scripts = [s for s in data.get("scripts", []) if s.get("request_id") != request_id]
    entry = {
        "request_id": request_id,
        "title": title_line,
        "hooks": [],
        "alternate_hooks": alt_hooks,
        "key_lines": key_lines,
    }
    if "performance" in existing:
        entry["performance"] = existing["performance"]
    if "human_edits" in existing:
        entry["human_edits"] = existing["human_edits"]
    scripts.append(entry)
    data["scripts"] = scripts
    used_lines_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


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
    parser.add_argument(
        "--append-used",
        action="store_true",
        help="Register approved script lines in used-lines.json",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if any compliance, pacing, or duplicate gate fails",
    )
    args = parser.parse_args()

    if not args.script.exists():
        print(f"File not found: {args.script}", file=sys.stderr)
        return 2

    result = check_script(args.script, args.used_lines)
    if args.append_used and args.used_lines:
        append_used_lines(args.script, args.used_lines, result["beats"])
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1 if (args.strict and not result["strict_ok"]) else 0

    print(f"File: {result['file']}")
    print(
        f"Duration: {result['total_duration_s']}s (target {result['target_duration_s']}s, ok={result['duration_ok']}) | "
        f"Beats: {result['beat_count']} (target {result['target_beat_count']}, ok={result['beat_count_ok']}) | "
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
    if result["near_duplicate_lines"]:
        print(f"Near-duplicate lines (>={int(NEAR_DUPLICATE_THRESHOLD * 100)}% similar):")
        for d in result["near_duplicate_lines"]:
            print(
                f"  - \"{d['line']}\" ~ \"{d['similar_to']}\" "
                f"({d['similarity']:.0%} in {', '.join(d['seen_in'])})"
            )
    if result["filler_phrases"]:
        print("Flagged stock filler phrases:")
        for f in result["filler_phrases"]:
            print(f"  - [{f['time']}] \"{f['phrase']}\" in \"{f['line']}\"")
    if result["missing_hashtags"]:
        print(f"Missing mandatory hashtags: {', '.join(result['missing_hashtags'])}")
    if result["bad_brand_casings"]:
        print(f"Bad brand casing: {', '.join(result['bad_brand_casings'])}")
    if result["closing_vo_in_beats"]:
        print("Closing VO / end-card row found in beat table (added in post; remove from 35s script).")
    if not result["final_beat_words_ok"]:
        print(f"Final beat exceeds {MAX_FINAL_BEAT_WORDS} spoken words.")
    if result["clock_time_warnings"]:
        print(f"Clock time warnings: {', '.join(result['clock_time_warnings'])}")
    if not result["claimed_wps_ok"]:
        print(
            f"Pacing claim mismatch: claimed <= {result['claimed_max_wps']} w/s, "
            f"actual max {result['actual_max_wps']} w/s"
        )
    if result["timing_conflicts"]:
        print("Timing conflicts:")
        for tc in result["timing_conflicts"]:
            print(f"  - [{tc['time']}] {tc['proposed_fix']}")
    if result["secondary_cta_warnings"]:
        print("Secondary spoken CTA warnings:")
        for sc in result["secondary_cta_warnings"]:
            print(f"  - [{sc['time']}] \"{sc['line']}\"")
    if not result["contiguous_ok"]:
        print(f"Timeline issues: {'; '.join(result['timeline_gaps'])}")
    return 1 if (args.strict and not result["strict_ok"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
