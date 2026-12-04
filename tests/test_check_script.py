"""Unit tests for tools/check_script.py."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_script  # noqa: E402


VALID_40S_SCRIPT = """# Bakery Tray — Video Script (meelTe App Promotion)

Total dialogue word count: **76 words**

| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
| **0–3s** | Baker stares at a full tray. | **Suresh:** "Shaam ho gayi, tray bhari hai!" | None |
| **3–10s** | Daughter nudges him. | **Meera:** "Papa, cream rolls meelTe pe daalo na."<br>**Suresh:** "Phone pe kaun dimaag lagaye?" | None |
| **10–17s** | Meera points outside. | **Meera:** "Bas do tap. Gali ke bahar wale bhi meelTe app pe offer dekh lenge." | None |
| **17–26s** | Real app recording. | **Suresh (VO):** "Original rate, offer rate, aur aaj se Sunday ki date... arey, chai thandi hone se pehle ho gaya!" | Clip K |
| **26–35s** | Customer walks in. | **Ankit:** "Bhaiya, meelTe wala evening cream roll offer abhi hai kya? Char pack kar do." | Deal card |
| **35–40s** | Branded end card. | **Voiceover (Exact):** "Download the meelTe app. Now available on Play Store and App Store." | End card |

## 9. Other Hook Lines to Test

1. "Tray bhari hai, par counter khaali hai!"

#meelTe #LocalDiscovery #ShopLocal #Bengaluru #Ranchi #Gaya #SupportLocal #LocalBusiness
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

    def test_valid_40s_script_passes_strict(self) -> None:
        md = self.write_md("VID-2026-9999_script_v1_final.md", VALID_40S_SCRIPT)
        used = self.write_md("used.json", json.dumps({"scripts": []}))
        res = check_script.check_script(md, used)
        self.assertTrue(res["duration_ok"])
        self.assertTrue(res["total_words_ok"])
        self.assertTrue(res["contiguous_ok"])
        self.assertTrue(res["meelte_count_ok"])
        self.assertTrue(res["first_meelte_ok"])
        self.assertTrue(res["closing_vo_ok"])
        self.assertEqual(res["missing_hashtags"], [])
        self.assertEqual(res["bad_brand_casings"], [])
        self.assertEqual(res["clock_time_warnings"], [])
        self.assertEqual(len(res["overpacked_beats"]), 1)
        self.assertEqual(res["overpacked_beats"][0]["time"], "35–40s")
        self.assertEqual(len(res["timing_conflicts"]), 1)
        # Note: "pack kar do" is in VALID_40S_SCRIPT beat 26-35s, so let's verify filler detection works
        self.assertEqual(len(res["filler_phrases"]), 1)

    def test_strict_clean_without_filler(self) -> None:
        clean = (
            VALID_40S_SCRIPT
            .replace("Char pack kar do.", "Char de do bhaiya.")
            .replace("**26–35s**", "**26–34s**")
            .replace("**35–40s**", "**34–40s**")
        )
        md = self.write_md("VID-2026-9998_script_v1_final.md", clean)
        used = self.write_md("used.json", json.dumps({"scripts": []}))
        res = check_script.check_script(md, used)
        self.assertTrue(res["strict_ok"], f"Unexpected strict failures: {res['strict_failures']}")

    def test_detects_timeline_gap_and_bad_casing_and_clock_time(self) -> None:
        broken = (
            VALID_40S_SCRIPT
            .replace("**10–17s**", "**11–17s**")
            .replace("meelTe app", "Meelte app")
            .replace("Sunday ki date", "5:00 PM tak")
        )
        md = self.write_md("broken.md", broken)
        res = check_script.check_script(md, None)
        self.assertFalse(res["contiguous_ok"])
        self.assertIn("Meelte", res["bad_brand_casings"])
        self.assertIn("5:00 PM", res["clock_time_warnings"])
        self.assertFalse(res["strict_ok"])

    def test_detects_near_duplicate_and_append_preserves_metadata(self) -> None:
        clean = VALID_40S_SCRIPT.replace("Char pack kar do.", "Char de do bhaiya.")
        md = self.write_md("VID-2026-9997_script_v1_final.md", clean)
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
                                "Papa, shaam ke cream rolls meelTe pe daal do!"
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
