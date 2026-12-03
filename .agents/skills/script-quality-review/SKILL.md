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
   - `pass_with_notes` — only minor issues, listed.
   - `revise` — any critical issue, or two or more major issues.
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
8. **Cap revisions** at two rounds per script. On exhaustion, stop and report the remaining issues honestly.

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
1. **Objective Gate:** Every beat's dialogue advances the story toward the brief's objective; delete/flag any line that merely narrates what the screen already shows.
2. **Audience Gate:** Dialogue uses `scene_context.shop_category_jargon` and `relationship_dynamic`, not generic retail filler.
3. **Tone Gate:** Owner-as-hero, warm, spoken Hinglish (no stiff "translated English" syntax like *"dekh sakte hain"*); zero brochure pitches or stock filler (*"Arey waah!"*, *"Yeh kya nayi cheez hai?"*, *"Bilkul madam!"*, *"Pack kar do!"*).
4. **Narrative Flow & Pacing Gate:** Causal chain is unbroken, `python tools/check_script.py <script.md> --strict` passes (`40.0s`, `<= 90` words, `<= 2.25 w/s` per beat, contiguous timeline, `meelTe` 3–4x with first `< 10s`, exact closing VO, mandatory hashtags, and zero verbatim or `>= 70%` near-duplicate lines vs. `refernces/used-lines.json`).

For meelTe app promotion videos, run this **REVIEW CHECK** and fail the script (`revise` — never mark as `pass`) if ANY answer is NO:
- [ ] Does every use of meelTe by a character have an earlier setup?
- [ ] Is there a time bridge (e.g., *"Agle din"*, *"Thodi der baad"*, spoken bridge, or visible discovery action) before the result scene?
- [ ] Does the result come after the causing action?
- [ ] Does the customer's reason for acting match what was created (same offer noun)?
- [ ] Did you count the dialogue words yourself (or verify via `tools/check_script.py`) and does it match the number stated in the script?
- [ ] Is every beat within **~2.25 words/second** (e.g., <= 15 words in 7s, <= 20 words in 9s)?
- [ ] Does the title match the story?
- [ ] Does every compliance line refer to something actually in the file (no "36 hooks" check without a 36-hook list; wording says "no clock times, calendar dates only")?
- [ ] Are the hook, alternate hooks, and key lines new compared with `refernces/used-lines.json` (zero verbatim or `>= 70%` near-duplicate lines, and zero flagged filler phrases)?
- [ ] Do duration (40s), hook rules (loud, relatable Hinglish problem, <= 8 words), `meelTe` mention count (3–4, first by 10s), product-fact accuracy (dates only, no stock/payment/footfall claims), religion-neutrality, and the exact closing voiceover (*"Download the meelTe app. Now available on Play Store and App Store."*) still match requirements?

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
