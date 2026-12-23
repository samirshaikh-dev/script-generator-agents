# Script Review Rubric

Run every line against the 11 output items in `req.txt` §6. Tag each failure critical, major, or minor.

## Severity definitions

- **Critical** — breaks the community-first premise, dialogue continuity, timing/metadata accuracy, or the creative standard. **Any timing or continuity failure blocks both `pass` and `pass_with_notes` (verdict must be `revise`).** Must fix before delivery.
- **Major** — materially weakens the video or the participation goal. Fix before delivery.
- **Minor** — polish issue. Deliver and list it.

## Rubric

| # | Item | Check | Severity if failed |
|---|---|---|---|
| 1 | Video objective | One clear objective from the six; behaviour-focused, not reach-focused | Major |
| 2 | Target audience | Specific human group named; not "everyone" | Major |
| 3 | 30+ hooks | At least 30 hooks, no near-duplicates, 12+ categories, all eight quality rules pass | Major if count/duplicates; Minor if coverage short |
| 4 | Top 5 hooks | Exactly 5 selected, each with a psychological angle and an opening variation | Major |
| 5 | Reasons | Each top hook has a one-sentence reason tied to audience/objective | Minor |
| 6 | Ready-to-record script | Hook verbatim; 0–3/3–8/8–25/25–35/final structure; timestamps; spoken lines; natural spoken language; no ad tone | Critical if ad tone or hook missing; Major otherwise |
| 7 | Visual direction | Shot per block, angle, expression, delivery, transitions, b-roll, music, pacing, filmable | Major if missing; Minor if thin |
| 8 | On-screen text | Short, exact, legible, matches spoken line | Minor |
| 9 | CTA variations | 3+ distinct styles, one small action, no "follow us for more" default | Major |
| 10 | Social caption | Engaging opening, short context, CTA, relevant hashtags; not a tag wall | Minor |
| 11 | Community-building objective | Explicit explanation of how viewers become participants | Major |

## Cross-cutting critical failures

Any of these is critical regardless of which item it appears in:

- The final script drops, replaces, or contradicts an explicit element of the verbatim original user input.
- `research_summary`, `improved_prompt`, or `video_script` is missing at the final stage.
- The deliverable is a video file, or the prompt requests video generation/rendering instead of a written script.
- Invented price, statistic, testimonial, deadline, guarantee, reward value, voucher partner, or result.
- Mandatory hashtag set from `refernces/` is missing or reordered.

## Major failures specific to the house format

- Scene table is not four columns (`Time`, `What we see`, `Dialogue`, `Phone screen`).
- Timings are not contiguous, or no speaker is named in a dialogue line.
- A clip id is invented instead of naming a known screen or describing it in words.
- No CTA voiceover over the end card, or no 2–3 alternate hook lines.
- Fabricated urgency, scarcity, or social proof.
- Advertisement tone, corporate language, or generic motivational statements.
- Hook promises something the script does not deliver.
- Humour, shock, contrarian, or tag-a-friend framing on grief, health, money, or identity.
- A participant shown or named without consent implied by the direction.
- One of the 11 output items is entirely absent.

## Verdict rule

- Any critical → `revise`.
- No critical, two or more major → `revise`.
- No critical, zero or one major → `pass_with_notes` if minors exist, otherwise `pass`.
- Max two automatic revision rounds per script; on exhaustion stop and escalate with remaining open issues.
- Recheck all lines and word counts with `tools/check_script.py --strict` after every revision; never mark verified without actual tool output.

## Special Gate: meelTe App Promotion Videos (v3)

For meelTe app promotion videos, the following are **Critical Failures** (verdict must be `revise` / `fail`):
1. **Hook failure:** First spoken line not meeting v3 hook rules (must be `<= 6` words, natural Hinglish, one consistent emotion, no greeting or logo intro; alternates must differ in angle, not just wording).
2. **Brand mention count/timing:** "meelTe" not spoken 3 to 4 times in body dialogue, first mention not by 10s, or count not reported in header.
3. **Missing core value prop:** New viewer cannot tell what meelTe does (nearby people see local offers).
4. **Post-added end clip violation:** Script includes a closing download voiceover, end-card row, or end-card AI prompt (the 5s end clip is added in post; header must say `"Duration: 35s script + 5s end clip (added in post)"`).
5. **Duration / beat / word count drift:** Video not 35s across 4 beats (`0–10s`, `10–20s`, `20–30s`, `30–35s`), body dialogue exceeds 60 words (target 50–60), or `30–35s` beat exceeds 8 spoken words.
6. **False product claims:** Showing start/end times or countdowns (dates only: 12:00 AM to 11:59 PM), claiming online is overpriced, claiming payment processing, promising footfall/sales/authenticity/ranking guarantees ("always first"), claiming "no return" policies, or claiming self-serve merchant onboarding.
7. **Testimonial misrepresentation:** Presenting acted customer as a real testimonial.
8. **Missing AI prompts / bad prompts:** Missing the 3 × 10s Google Gemini / Veo AI video prompts (`0–10s`, `10–20s`, `20–30s`), failing to follow the styling in `reel-styling.md`, missing Shared Continuity Notes or Quick Generation Tips, including any CTA or end card in a prompt, or using third-party brand UI (Amazon/Flipkart).
9. **Hook count mismatch / city hashtag error:** Hook library header count does not match the list count, or city hashtags included for non-targeted cities.
10. **Repetitive boilerplate cloning / variety failure:** Reusing the same arc (`problem > friend says download > open app > go to shop`), opening prop/setting, or character names (unless deliberate recurring cast) in consecutive scripts; copying lines (`>= 70%` similarity in `check_script.py`) from `refernces/used-lines.json`; or using stock filler (*"Arey waah!"*, *"Yeh kya nayi cheez hai?"*, *"Bilkul madam!"*, *"Pack kar do!"*).
11. **v3 Hard Fail & Continuity/POV failures:** Any **Install gap** (first open without earlier download line/install shot), **Establishment** failure (item named before viewer sees/hears it), **Clip UI payoff** failure (heart tap/badge/price not paid off or removed), **Shop name match** failure (Clip shop name mismatches signboard or not checked on web/Maps/Justdial), **Representative offers** failure (not live and not marked `"Representative offer"` on screen, or caption states test offer as real), **Seasonal fit** failure (out-of-season product for posting date), **Emotional payoff** failure (`30–35s` does not resolve hook problem), clipped Hinglish, ignoring previous line/direct question, POV mismatch, redundant setting words, or unverified reward claim (including recipient/eligibility).
12. **Timing, shop exchange & price separation:** Any beat (or active VO window excluding clean-hold seconds) exceeds `2.0 w/s`, any shop scene lacks a customer-shopkeeper exchange or narrates shop name/price aloud when shown on screen, two prices across different sources are identical without an intended compliant comparison, spoken numbers mismatch the Clip, any stated prose pacing/word claim contradicts `tools/check_script.py --strict` output, or `"Notes & Compliance Check"` is missing.
