"""Unit tests for tools/check_script.py."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_script  # noqa: E402


VALID_35S_SCRIPT = """# Bakery Tray — Video Script (meelTe App Promotion)

Duration: 35s script + 5s end clip (added in post)
meelTe mentions: 3 (first at 0–10s)
Total dialogue word count: **40 words**

| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
| **0–10s** | Baker stares at a full tray. Daughter shows him meelTe. | **Suresh:** "Shaam ho gayi, tray bhari hai!"<br>**Meera:** "Papa, meelTe download karo aur cream rolls daalo." | None |
| **10–20s** | Suresh taps the meelTe icon. Real Clip K holds cleanly on screen. | **Suresh:** "meelTe khol liya, ab dates daal deta hoon." | Clip K |
| **20–30s** | Customer walks in after spotting the offer on meelTe. | **Ankit:** "Bhaiya, meelTe wala cream roll offer abhi hai kya?"<br>**Suresh:** "Haan ji, bilkul!" | Deal card |
| **30–35s** | Suresh smiles as the tray clears out. | **Suresh:** "Shaam ko bhi counter chal gaya!" | None |

## 9. Other Hook Lines to Test

1. "Tray bhari hai, par counter khaali hai!"

#meelTe #LocalDiscovery #ShopLocal #Bengaluru #SupportLocal #LocalBusiness
"""


class TestCheckScript(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.tmp_path = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_md(self, name: str, content: str) -> Path:
        p = self.tmp_path / name
        p.write_text(content, encoding="utf-8")
        return p

    def test_valid_35s_script_passes_strict(self) -> None:
        md = self.write_md("VID-2026-9999_script_v1_final.md", VALID_35S_SCRIPT)
        used = self.write_md("used.json", json.dumps({"scripts": []}))
        res = check_script.check_script(md, used)
        self.assertTrue(res["strict_ok"], f"Unexpected strict failures: {res['strict_failures']}")
        self.assertTrue(res["duration_ok"])
        self.assertTrue(res["beat_count_ok"])
        self.assertEqual(res["beat_count"], 4)
        self.assertTrue(res["total_words_ok"])
        self.assertTrue(res["final_beat_words_ok"])
        self.assertTrue(res["contiguous_ok"])
        self.assertTrue(res["meelte_count_ok"])
        self.assertTrue(res["first_meelte_ok"])
        self.assertFalse(res["closing_vo_in_beats"])
        self.assertEqual(res["missing_hashtags"], [])
        self.assertEqual(res["bad_brand_casings"], [])
        self.assertEqual(res["clock_time_warnings"], [])
        self.assertEqual(res["overpacked_beats"], [])

    def test_rejects_closing_vo_row_and_over_8_words_in_final_beat(self) -> None:
        bad = (
            VALID_35S_SCRIPT
            .replace(
                '**Suresh:** "Shaam ko bhi counter chal gaya!"',
                '**Voiceover:** "Download the meelTe app. Now available on Play Store and App Store."',
            )
        )
        md = self.write_md("VID-2026-9998_script_v1_final.md", bad)
        res = check_script.check_script(md, None)
        self.assertTrue(res["closing_vo_in_beats"])
        self.assertFalse(res["final_beat_words_ok"])
        self.assertFalse(res["strict_ok"])

    def test_detects_timeline_gap_and_bad_casing_and_clock_time(self) -> None:
        broken = (
            VALID_35S_SCRIPT
            .replace("**10–20s**", "**11–20s**")
            .replace("meelTe khol liya", "Meelte khol liya")
            .replace("ab dates daal deta hoon", "5:00 PM tak daal deta hoon")
        )
        md = self.write_md("broken.md", broken)
        res = check_script.check_script(md, None)
        self.assertFalse(res["contiguous_ok"])
        self.assertIn("Meelte", res["bad_brand_casings"])
        self.assertIn("5:00 PM", res["clock_time_warnings"])
        self.assertFalse(res["strict_ok"])

    def test_detects_near_duplicate_and_append_preserves_metadata(self) -> None:
        md = self.write_md("VID-2026-9997_script_v1_final.md", VALID_35S_SCRIPT)
        used = self.write_md(
            "used.json",
            json.dumps(
                {
                    "scripts": [
                        {
                            "request_id": "VID-2026-0001",
                            "hooks": [],
                            "alternate_hooks": [],
                            "key_lines": [
                                "Papa, meelTe download karo aur cream rolls daal do!"
                            ],
                        },
                        {
                            "request_id": "VID-2026-9997",
                            "hooks": [],
                            "alternate_hooks": [],
                            "key_lines": [],
                            "performance": {"hook_3s_hold_pct": 42.5},
                            "human_edits": [{"beat": "3-10s", "reason": "tightened"}],
                        },
                    ]
                }
            ),
        )
        res = check_script.check_script(md, used)
        self.assertTrue(len(res["near_duplicate_lines"]) >= 1)

        check_script.append_used_lines(md, used, res["beats"])
        updated = json.loads(used.read_text(encoding="utf-8"))
        entry = next(s for s in updated["scripts"] if s["request_id"] == "VID-2026-9997")
        self.assertEqual(entry["performance"]["hook_3s_hold_pct"], 42.5)
        self.assertEqual(len(entry["human_edits"]), 1)
        self.assertTrue(len(entry["key_lines"]) >= 4)

    def test_nine_failures_on_v2_and_pipeline_rules(self) -> None:
        """Regression suite covering all 9 audited failure classes and VID-2026-0009 v2."""
        v2_path = ROOT / "outputs" / "VID-2026-0009" / "final" / "VID-2026-0009_script_v2_final.md"
        self.assertTrue(v2_path.exists(), f"Missing v2 fixture: {v2_path}")
        v2_res = check_script.check_script(v2_path, ROOT / "refernces" / "used-lines.json")

        # Failure 5: secondary spoken CTA ("Dost ko batao, coins pao.") in non-closing beat
        self.assertTrue(
            any("coins pao" in w["line"].lower() for w in v2_res["secondary_cta_warnings"]),
            "Expected secondary spoken CTA warning in v2 17-26s beat",
        )
        # Failure 9: closing VO 2.40 w/s flagged in overpacked_beats & timing_conflicts,
        # and contradicts v2's prose claim "<= 2.00 words/sec"
        self.assertTrue(
            any(b["time"] == "35–40s" and b["wps"] == 2.4 for b in v2_res["overpacked_beats"]),
            "Expected 35-40s closing VO (2.40 w/s) in overpacked_beats",
        )
        self.assertTrue(len(v2_res["timing_conflicts"]) >= 1)
        self.assertFalse(v2_res["claimed_wps_ok"])
        self.assertFalse(v2_res["strict_ok"])

        # Failures 1-8: verify general rules are codified in skills & rubric (blocking verdict)
        scriptwriting = (ROOT / ".agents" / "skills" / "video-scriptwriting" / "SKILL.md").read_text(encoding="utf-8")
        qa_skill = (ROOT / ".agents" / "skills" / "script-quality-review" / "SKILL.md").read_text(encoding="utf-8")
        rubric = (ROOT / ".agents" / "skills" / "script-quality-review" / "references" / "review-rubric.md").read_text(encoding="utf-8")
        research_skill = (ROOT / ".agents" / "skills" / "video-input-research" / "SKILL.md").read_text(encoding="utf-8")

        # 1 & 6: Natural speech (no clipped endings, no redundant setting words)
        self.assertIn("clipped", scriptwriting.lower())
        self.assertIn("redundant", rubric.lower())
        # 2 & 7: Dialogue continuity (previous/next line, direct questions answered before punchline)
        self.assertIn("previous line, next line", scriptwriting.lower())
        self.assertIn("direct question", rubric.lower())
        # 3: Setup before any new object/concept/step
        self.assertIn("new object, concept", scriptwriting.lower())
        # 4: POV alignment
        self.assertIn("point of view", scriptwriting.lower())
        self.assertIn("pov", qa_skill.lower())
        # 8: Unverified reward claim including recipient/eligibility
        self.assertIn("recipient/eligibility", research_skill.lower())
        # Enforcement: timing or continuity failure blocks both pass and pass_with_notes
        self.assertIn("blocks both `pass` and `pass_with_notes`", rubric)


if __name__ == "__main__":
    unittest.main()
