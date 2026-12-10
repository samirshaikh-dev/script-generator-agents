---
name: script-quality-review
description: Use before delivering any community video script, when a script must be checked against the brief and brand of authenticity, when hooks feel repetitive or clickbaity, or when a revision needs routing to the right owner. Owns the pass/fail verdict, severity tags, and targeted revision instructions.
---

# Script Quality Review

Final gate. Reviews a complete script package against the brief and the community-building standard, then returns a verdict with severity-tagged issues and targeted revision instructions.

## When to use

- A script package is assembled and about to be delivered.
- A draft needs a pass/fail decision before recording.
- A revision request arrives and you must decide which agent owns the fix.
- A series is drifting into advertisement tone or repetitive hooks.

## Inputs

- `original_input`, `research_summary`, `improved_prompt`, `video_brief`, `hook_set`, `engagement_plan`, `video_script`, `visual_direction`.
- `refernces/test Script.md` and `refernces/Videos Scripts.md` — house format and mandatory hashtags.
- `req.txt` — Scriptwriting Guidelines, Hook Quality Rules, Final Output Format, Creative Standard.
- `references/review-rubric.md` — the full checklist with severity tags.

## Procedure

1. **Read the verbatim original input first**, then the research summary and improved prompt. Check that every explicit element of the user's idea survived. Intent drift is a critical failure.
2. **Read the brief.** Judge against the stated objective, audience, pillar, and ladder step — not against personal taste.
3. **Run the rubric in `references/review-rubric.md`** across all 11 output items.
4. **Tag each issue** critical, major, or minor.
5. **Return a verdict:**
   - `pass` — no critical or major issues.
   - `pass_with_notes` — only minor issues, listed. **Any timing or dialogue continuity failure is `critical` and blocks both `pass` and `pass_with_notes`.**
   - `revise` — any critical issue (including any timing or dialogue continuity failure), or two or more major issues.
6. **Route each issue to its owner**, never to a generic "rewrite":

   | Issue type | Route to |
   |---|---|
   | Original intent changed, over/under-expanded prompt | `video-prompt-expansion` |
   | Goal, audience, tone, or missing detail misread | `video-input-research` |
   | Objective, audience, pillar, invented fact in brief | `community-video-strategy` |
   | Hook quality, repetition, category gap, top-5 choice | `hook-library` |
   | Engagement question, CTA, "follow us for more" | `community-engagement-cta` |
   | Script tone, structure, timestamps, caption, missing output item | `video-scriptwriting` |
   | Shots, overlays, b-roll, music, pacing, filmability | `visual-direction` |

7. **Write one targeted instruction per issue** — name the block and the single change required.
9. **Separate review & verification rule:** Run as an independent review pass (never self-reviewed by the writer). Recheck all lines and word counts with `tools/check_script.py --strict` after every revision, and never claim `"verified"` without running the check and showing its output.

## Output contract

Return a `quality_review` object:

```json
{
  "verdict": "pass | pass_with_notes | revise",
  "issues": [
    {
      "severity": "critical | major | minor",
      "category": "script tone",
      "location": "8-25s block",
      "description": "…",
      "route_to": "video-scriptwriting",
      "instruction": "one specific change"
    }
  ],
  "checked_items": ["all 11 output items"],
  "intent_preserved": true,
  "stage_outputs_present": ["research_summary", "improved_prompt", "video_script"],
  "revision_round": 1,
  "max_revision_rounds": 2,
  "summary": "one honest sentence"
}
```

## Stage output

At this stage, return `research_summary`, `improved_prompt`, and the final `video_script` alongside the `quality_review`. This is the last stage before delivery, so all three artifacts must be present.

## Quality checklist for the reviewer

- [ ] The verbatim original input was compared with the final script; intent is preserved.
- [ ] Research summary, improved prompt, and final script are all present.
- [ ] Mandatory hashtag set is present in the caption, unchanged.
- [ ] Scene table has four columns, contiguous timings, and a named speaker per line.
- [ ] All 11 output items were checked, not sampled.
- [ ] Every issue has a severity, a location, an owner, and a one-change instruction.
- [ ] No issue was fixed silently by the reviewer.
- [ ] Verdict follows the rule above, exactly.
- [ ] Revision round is incremented and capped.
- [ ] The summary does not claim success when the verdict is `revise`.

## meelTe App Promotion Quality Gate

Before issuing `pass`, run the **4-Gate Dialogue Validation** against the brief and `scene_context`:
1. **Objective & Continuity Gate:** Check every line against the previous line, next line, speaker's emotion, scene objective, and known information. Direct questions/requests must be answered before punchlines or beat transitions.
2. **Audience & Natural Speech Gate:** Complete, everyday Hinglish that this character would actually say (no clipped endings, no redundant setting words, no stiff translated English, zero stock filler).
3. **POV & Single-CTA Gate:** Voiceover speaker/pronouns must match who performs the on-screen action. Only the approved closing CTA may address the viewer (no mid-video viewer slogans).
4. **Product Claims & Timing Gate:** Any unverified claim (including reward recipient/eligibility) must be flagged for a human — never invented. Run `python tools/check_script.py <script.md> --strict` on **every** beat including the closing VO (`40.0s`, `<= 90` words, `<= 2.25 w/s` per beat, prose pacing claims match actuals, exact closing VO, mandatory hashtags, zero verbatim/`>= 70%` duplicates). If an exact required VO exceeds `2.25 w/s`, flag the timing conflict and propose adjusted beat timings keeping total `40.0s`.

For meelTe app promotion videos, run this **REVIEW CHECK** and fail the script (`revise` — never mark as `pass` or `pass_with_notes`) if ANY answer is NO:
- [ ] Before a character first opens meelTe, is there a download line or install shot showing how they got it, and before any character mentions or acts on something from meelTe, is there a shot showing them opening the app and seeing it? (Missing either means `revise` / `fail`.)
- [ ] Is every named item seen or heard established before a character names it, does any shop name in Clip B/K/J match the signboard letter-for-letter (checked on web/Maps/Justdial not to be a real business), and are Clip offers/shop names marked `'Representative offer'` or live in the app?
- [ ] Is every UI element shown in Clip footage (a heart tap, a badge) paid off later in the video or cut, and is seasonal fit checked against the posting date?
- [ ] Does every new object, concept, step, or use of meelTe have an earlier setup?
- [ ] Does every line acknowledge the previous line, answer direct questions/requests, and match the speaker's POV?
- [ ] Is there a time bridge (e.g., *"Agle din"*, *"Thodi der baad"*, spoken bridge, or visible discovery action) before the result scene, and does the result come after the causing action?
- [ ] Does the customer's reason for acting match what was created (same offer noun) without redundant setting words?
- [ ] Did `tools/check_script.py --strict` run after the final edit, and do all beats (including closing VO), total word counts, and prose pacing claims match its actual output?
- [ ] Is every beat within **~2.25 words/second** (or is an exact-VO timing conflict flagged with proposed beat timings keeping total 40s)?
- [ ] Does the title match the story, and is the closing VO the ONLY spoken CTA addressing the viewer?
- [ ] Does every compliance line refer to something actually in the file (no "36 hooks" check without a 36-hook list; wording says "no clock times, calendar dates only")?
- [ ] Are the hook, alternate hooks, and key lines new compared with `refernces/used-lines.json` (zero verbatim or `>= 70%` near-duplicate lines, and zero flagged filler phrases)?
- [ ] Do duration (40s), hook rules (loud, relatable Hinglish problem, <= 8 words), `meelTe` mention count (3–4, first by 10s), product-fact accuracy (dates only, no stock/payment/footfall claims, unverified reward recipient flagged), religion-neutrality, and the exact closing voiceover (*"Download the meelTe app. Now available on Play Store and App Store."*) still match requirements?

On failure: name the problem, the beat, and a suggested fix line. Do not mark as `pass`.

## Example

**Issue:** "Follow us for more" as the only CTA.

```json
{
  "severity": "major",
  "category": "CTA",
  "location": "final seconds",
  "description": "Generic follow request; no participation ask.",
  "route_to": "community-engagement-cta",
  "instruction": "Replace with one style-matched CTA that asks viewers to contribute an idea."
}
```

## Constraints and failure cases

- **Missing input:** If the brief is missing, stop — do not review a script in a vacuum.
- **Subjective preference:** "I would have written it differently" is not an issue. Require a rubric line.
- **Sensitive topic:** An otherwise good humour or tag-a-friend CTA on grief, health, money, or identity is a major issue.
- **Never** deliver a `revise` script as if it passed, and never bump the revision cap without user approval.

## Sources

Adapted from `req.txt` — Scriptwriting Guidelines, Hook Quality Rules, section 5, section 6, section 7, Creative Standard. Hand-authored; `Source: untracked`.
