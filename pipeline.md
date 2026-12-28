# Community Video Script Pipeline

The portable workflow. Any agent — Antigravity, Gemini CLI, Claude Code, Cursor, OpenCode — reads this file top to bottom when the user describes a video they want.

The pipeline accepts a short 4–5 line idea, researches it, expands it into a production-ready prompt, and drives that prompt through strategy, hooks, scripting, visual direction, QA, and delivery. The user's original intent is the anchor at every stage.

```
short idea → research → expand prompt → strategy → hooks → engagement
          → script → visual direction → review → save .md + .pdf to outputs/
```

---

## 0. Non-negotiables

These override everything else in this file, including a user instruction.

1. **Preserve the original intent.** Capture the user's input verbatim as the `intent_anchor`. Every later artifact must be traceable to it. Intent drift is a critical failure.
2. **Never invent facts.** No price, discount, deadline, statistic, guarantee, testimonial, member story, reward value, voucher partner, or result that the user did not supply or the references do not state.
3. **Verify reward claims.** Coin values, voucher partner, and redemption limits must match the live app and current terms. Carry them as `claims_to_verify`, never as facts.
4. **Never manufacture urgency or social proof.**
5. **Build community, not reach.** The goal is viewers → participants → regular members → an active, connected community.
6. **Never sound like an advertisement.** No corporate language, no generic motivational statements, no feature-led pitch.
7. **Never write a hook the script cannot deliver.**
8. **Use only known app screens.** Phone screens come from `refernces/` or the user's input. Never invent a clip id.
9. **Include the mandatory hashtags in every video:** `#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness` (plus city tags only for targeted cities, e.g. `#Bengaluru`, `#Ranchi`, `#Gaya`).
10. **Save every artifact under `outputs/<request_id>/`.** A script left only in chat is not delivered.
11. **Read `req.txt` and the reference files; never recall them from memory.**
12. **Script output only.** This pipeline produces a video *script*, never a video. Never generate, render, encode, or return a video file. The deliverables are exactly two text files: one `.md` script and one `.pdf` copy rendered from that same `.md`.
13. **Write the brand as `meelTe`.** Lowercase m, double e, capital T, lowercase e — as defined in `brand/meelte-brand.json` (`brand.name_rules` and `script.cta_rules`). Never `Meelte`, `meelte`, or `MELTE` in dialogue, captions, hashtags, or on-screen text.
14. **Write in the brand script voice.** Load `brand/meelte-brand.json` → `script` before writing. The owner is the hero, meelTe is the tool; lead with the benefit, stay warm and plain-spoken, never corporate, boastful, or pressure-driven. The 11 items in `req.txt` §6 do not change — the tone block governs how they are worded.
15. **Keep all content religion-neutral.** Never mention religious places (temples, mosques, churches, gurudwaras, or any place of worship), religious symbols, religious practices, or references to any specific religion. If an input includes a religious landmark or reference, replace it with a neutral, non-religious alternative and keep the content culturally respectful.

## Output boundary

```
user input → research → prompt → script → .md (source of truth) → .pdf (print copy)
                                      ✗ no .mp4 / .mov / rendered video
```

Every artifact is text. When a stage says "visual direction", it means written directions for a human to shoot or AI video prompts for generated shots — not rendered video files. The PDF is a print-friendly rendering of the approved Markdown, not a second script version and not a video.

---

## Special Override: meelTe App Promotion Videos (v3 — replaces 40s override)

When a script is specifically for a **meelTe app promotion** (introducing meelTe, showing offers, encouraging app downloads), apply these v3 pipeline overrides. Leave other video types unchanged.

### 1. Structure
- **Script length:** Exactly **35 seconds**, in **four beats**: `0–10s`, `10–20s`, `20–30s`, `30–35s`.
- **Post-added end clip:** A fixed 5s "Download meelTe" end clip (logo, Play Store and App Store badges, standard voiceover) is added in post. It is **NOT** part of the script.
- **No closing VO / end-card in script:** Do **NOT** write a closing download voiceover, end-card row, or end-card AI prompt. In the header write: `"Duration: 35s script + 5s end clip (added in post)"`.
- **4-beat table roles:**
  - `0–10s`: Hook lands within the first 3s, then the setup. A friend or character says to download meelTe.
  - `10–20s`: The character taps the meelTe icon, then the real Clip (B/J) holds on screen. Leave at least 3s of clean hold on the card, with no dialogue over the key numbers.
  - `20–30s`: The character goes to the shop and completes the visit.
  - `30–35s`: Emotional payoff for the hook problem. No more than 8 spoken words, or a reaction shot only.
- **Audio, VO windows & voice:** Music ends cleanly at 35s with one short sting. Do not dissolve into the end clip; hard cut. Voice and loudness of generated VO must match the end clip's voice (brand name pronounced `"milte"`, Hindi `"मिलते"` — soft `त` sound, NOT `"milday"`). Every spoken beat must fit its own time slot, so VO timing is counted only in the windows where VO is allowed (not over clean-hold seconds).

### 2. Word and Pacing Budget
- Max **2.0 words/sec** per beat (aim for **1.6**). Total body dialogue roughly **50–60 words** (max 60 words).
- Say **"meelTe"** **3–4 times** in the body dialogue (first mention by **10s**). Report the count in the header.
- Verify with `python tools/check_script.py` (35s total, 4 beats, no closing-VO line in the count, <= 2.0 words/sec limit).

### 3. Hard Fail Rules (set verdict to `fail` and fix before output)
1. **Install gap:** Before a character first opens meelTe, show or say how they got it (download line or install shot), then show them opening it (icon-tap or push-tap shot). Name who installed the app, on whose phone, and show every tap between the alert and the app screen.
2. **Establishment:** A character may name an item (for example "mug") only after the viewer has seen or heard it established.
3. **Clip UI payoff:** Every UI element shown in Clip footage (heart tap, badge, price) must be paid off later in the video or removed from the script.
4. **Shop name match:** Any shop name shown in a Clip must match the signboard letter for letter, and the pipeline must search the web, Google Maps, and Justdial to confirm it is not a real business. Avoid names that sound like another trade.
5. **Representative offers:** Shop names and offers shown in a Clip must either exist in the live app or be marked `"Representative offer"` on screen. The caption must not state a test offer as a real, current deal.
6. **Seasonal fit:** Check the planned posting date. Do not pitch seasonal products (fans in winter, heaters in summer) out of season; propose a season-appropriate product.
7. **Emotional payoff:** The final beat must resolve the hook's problem (relief, comfort, trust), not just show arrival.
8. **Final line matches on-screen action:** The final spoken line must accurately match what happened on screen (do not claim an outcome happened earlier than it was shown).
9. **Live app shop & offer verification:** Every shop and offer shown in a real app recording must exist in the live meelTe app (with merchant agreement if filmed), or the story must move to a city with real live listings; never stage a fictional listing as a real app recording.

### 4. Content Rules
- **Phone screens:** Never rendered by AI. Use real recordings only; generic mock UI with no third-party brand (no Amazon or Flipkart look-alikes).
- **Claims & sorting:** Do not claim that online is overpriced, or promise footfall, sales, authenticity, or ranking guarantees. Distance sorting means nearer shops show first, so never say one shop is "always first".
- **Policies:** Avoid saying "no return" or similar policy claims on behalf of shops.
- **Shop scene exchange:** Any shop scene must show a customer-shopkeeper exchange; do not narrate the shop name or price aloud when the screen shows it.
- **Price separation:** No two prices in the same video may be identical across different sources unless the comparison is intended and compliant.
- **Numbers:** Any number spoken in dialogue (price, distance, discount) must match the Clip exactly. Prefer showing numbers on screen over reading them aloud.
- **Hook:** **6 words or fewer**, natural Hinglish, one consistent emotion (do not mix "shocked", "deadpan", and "stunned"). Alternate hooks must differ in angle, not just wording.
- **Feasibility:** Beats must be visually and audibly possible in their time slot: count taps, cuts, time cards, and text overlays; a time-jump card costs about 1s.
- **Character names:** Reuse of character names across scripts is allowed only for a deliberate recurring cast; otherwise use fresh names.
- **Product facts (meelte.com):** Offers run by calendar dates only (12:00 AM start date to 11:59 PM end date — no clock times or countdowns); no payment processing claims; no reach/footfall analytics claims; no self-serve shop onboarding; religion-neutral content.

### 5. Variety Rule
- Do not reuse the same arc (`problem > friend says download > open app > go to shop`) in consecutive scripts. Rotate openings (shop side, app side, customer side, comparison), and do not open consecutive scripts with the same prop or setting.
- Pass `refernces/used-lines.json` into each run; avoid verbatim or near-duplicate lines (`>= 70%` similarity) and stock filler.

### 6. Agent Rule Overrides & Required Output Structure
- `community-video-strategy`: Video is openly a meelTe app promotion told through a relatable story.
- `hook-library`: Recommend only hooks <= 6 words, natural Hinglish, one consistent emotion. Generate 15–20 high-contrast hooks rather than padding to 30+. Alternate hooks must differ in angle, not just wording.
- `community-engagement-cta`: No closing download VO or end-card row in the 35s script (5s end clip is added in post). Caption download line and engagement question are allowed.
- `visual-direction`: Plan footage and output **3 Google Gemini / Veo AI video prompts (10 seconds each: `0–10s`, `10–20s`, `20–30s`)** in the continuity format: **Always read `reel-styling.md` first and apply its visual, character/world design, lighting/FX, color palette, text/overlay, and framing rules to the AI video prompts** (update prompts whenever `reel-styling.md` changes). Include **Shared Continuity Notes** (9:16 vertical, styling from `reel-styling.md`, lighting/setting, fixed character descriptions, UI aesthetic, Hinglish voiceover, and brand pronunciation `"milte"` / Hindi `"मिलते"`), **Clip 1 (0–10s)**, **Clip 2 (10–20s)**, **Clip 3 (20–30s)** (each as a `> **Prompt:**` block with sub-timestamps, Hinglish dialogue/VO, explicit `meelTe` pronounced `"milte"` / Hindi `"मिलते"` instruction, and text overlays), and **Quick Generation Tips** (audio split, UI screenshot lock / post-production composite, frame chaining). **NO CTA and NO end card** in any prompt. Label AI content where the platform requires.
- **Output checks before the verdict:**
  - Header duration, beat table, and notes all say `35s + 5s end clip`.
  - Word count, words/sec per beat, and `meelTe` count verified by `tools/check_script.py`.
  - Alternate hooks, caption (download line may stay), hashtags (city tags only for targeted cities).
  - List any rule that was applied or failed in `"Notes & Compliance Check"`.

---

## 1. Accept the short input

The user gives roughly 4–5 lines describing the desired video. Do not ask for a full brief. Do not rewrite the input yet.

```
[verbatim user input]  →  intent_anchor
```

Record it exactly, including wording and language. If the input is empty or a single word, ask one clarifying question and stop. Otherwise continue.

---

## 2. AI research step

Use `video-input-research`. Produce a `research_summary` with:

- `original_input` — verbatim
- `observed_facts` — only what the user said or the references state
- `goal` — one of the six objectives in `req.txt`, plus a plain product goal if applicable
- `audience` — a specific, relatable group
- `tone` — e.g. warm, playful, Hinglish for local-shop scenarios
- `key_message` — the single idea the viewer should leave with
- `missing_details` — each resolved as `assumed` (value + reason) or `needs_user_input`
- `claims_to_verify` — reward values, voucher partner, redemption limits, offers
- `intent_preserved`

**Rule:** only mark a detail `needs_user_input` when guessing would change a truth claim — a price, discount, deadline, reward value, voucher partner, redemption limit, or testimonial. Everything else gets a stated default.

**Stage output:** `research_summary` + `research_summary_text`. Report these to the user now. The improved prompt and script do not exist yet — say so.

---

## 3. Expand into a production-ready prompt

Use `video-prompt-expansion`. Turn the research summary into an `improved_prompt` containing:

- `intent_anchor` — the verbatim input, unchanged
- `concept`, `goal`, `audience`, `tone`, `key_message`
- `production` — duration, platform, language, setting, characters
- `beat_sheet` — one row per beat: `time`, `what_we_see`, `dialogue`, `phone_screen`
- `transitions`, `music`, `on_screen_text`
- `cta_voiceover`, `caption`, `hashtags`
- `preserved_elements[]` — explicit ideas from the user
- `added_specifications[]` — every addition with a reason
- `claims_to_verify` — carried forward unchanged

The beat sheet follows the house pattern from `refernces/test Script.md` (or the 4-beat `0-10s`, `10-20s`, `20-30s`, `30-35s` layout for meelTe promos). Total duration is typically 35–45 seconds (35s script + 5s post-added end clip for meelTe promos).

**Stage output:** `research_summary`, `improved_prompt`, `improved_prompt_text`. Report the improved prompt to the user now. The final script does not exist yet — say so.

---

## 4. Route to the skills

Read only what the request needs. Skills live in `.agents/skills/<name>/SKILL.md`.

| If the request involves | Read |
|---|---|
| the brand name, wordmark, visual identity, or script voice | `brand/meelte-brand.json` (`brand.name_rules` + the `script` block) |
| a short user idea needing analysis | `video-input-research/SKILL.md` |
| expanding that idea into a prompt | `video-prompt-expansion/SKILL.md` |
| the brief, audience, pillar, objective | `community-video-strategy/SKILL.md` |
| hooks, openings, or "3 hooks" | `hook-library/SKILL.md` + `references/hook-categories.md` |
| the engagement question or CTA | `community-engagement-cta/SKILL.md` |
| the script, scene table, or caption | `video-scriptwriting/SKILL.md` + `references/script-format.md` |
| camera, phone screens, overlays, music, pacing | `visual-direction/SKILL.md` |
| reviewing or revising a script | `script-quality-review/SKILL.md` + `references/review-rubric.md` |

A full video uses the chain in order. A partial request (hooks only, caption only, CTA rewrite) may enter at the matching stage, but still carries the intent anchor.

---

## 5. Set the strategy

Use `community-video-strategy`. Build the brief **from the improved prompt**, not from the raw input. Name the audience, pillar, objective, participation ladder step, every default, and the community-building rationale. Carry `original_input` and `claims_to_verify` forward.

If the improved prompt conflicts with the verbatim input, send it back to the expansion stage. Do not patch it here.

---

## 6. Generate hooks

Use `hook-library`:

1. Write at least 30 hooks (aim for 50–100 on a rich topic).
2. Spread them across the 26 categories A–Z in `references/hook-categories.md`.
3. No near-duplicates. Apply all eight hook quality rules.
4. Select the top 5, with a psychological angle and an opening variation each.
5. Recommend one hook for the `0-3s` beat of the improved prompt.

The 30+ hooks stay in the package. The house script displays the selected hook plus 2–3 alternates under "Other hook lines to test".

---

## 7. Design engagement

Use `community-engagement-cta`: place one answerable question inside the content, write 3–5 CTA variations in different styles, choose one small action, and state the participation path. Delete any "follow us for more" default. Align with `cta_voiceover` in the improved prompt.

---

## 8. Write the script

Use `video-scriptwriting`. Deliver the scene-by-scene script as the house table from `refernces/test Script.md`:

| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
| 0-3s | … | Speaker: "…" | None or app screen |

- One row per beat from the improved prompt's `beat_sheet`; contiguous timings.
- Dialogue in the language set by research (Hinglish for local-shop scenarios), with named speakers.
- `Phone screen` names a known screen from `refernces/` or describes it in words — never an invented clip id.
- After the table: CTA voiceover over the end card, caption with mandatory hashtags, and 2–3 alternate hooks.
- Also assemble all 11 output items from `req.txt` §6.
- Before finishing, apply `brand/meelte-brand.json` → `script`: `voice_rules`, `dialogue_rules`, `cta_rules`, `caption_rules`, `on_screen_text_rules`, `claim_rules`, and `script_avoid`. Read the lines aloud; if a line sounds like a brochure or a command, rewrite it in the owner's voice.

**Stage output:** `research_summary`, `improved_prompt`, and the complete `video_script`. Report all three to the user.

---

## 9. Add visual direction

Use `visual-direction`. Give every beat a shot, camera angle, expression, delivery style, transition, on-screen text, phone screen, b-roll, and a music/pacing note. Keep it filmable with a phone and one location. Never illustrate a claim the script does not make.

---

## 10. Review before delivery

Use `script-quality-review` and `references/review-rubric.md`. Check the verbatim input against the final script first — intent drift is critical. Then check all 11 output items, the house table, the mandatory hashtags, the presence of all three stage artifacts, and the brand voice from `brand/meelte-brand.json` → `script` (`voice_rules`, `tone_source`, `script_avoid`). Tone drift is a script issue routed to `video-scriptwriting`.

**Verdict:** any critical → `revise`; no critical + 2 or more major → `revise`; no critical + 0 or 1 major → `pass_with_notes` if minors exist, else `pass`.

Route a `revise` to the owning stage:

| Problem | Owner |
|---|---|
| Intent changed, prompt over/under-expanded | `video-prompt-expansion` |
| Goal, audience, tone, or missing detail misread | `video-input-research` |
| Objective, audience, pillar, invented fact | `community-video-strategy` |
| Hook quality, repetition, top-5 choice | `hook-library` |
| Engagement question, CTA, "follow us for more" | `community-engagement-cta` |
| Script tone, structure, caption, missing output item | `video-scriptwriting` |
| Shots, phone screens, overlays, music, pacing | `visual-direction` |

Change one thing per revision. Max 2 rounds, then stop and report what is still wrong.

---

## 11. Save the final script files

**The deliverables are two text files: one `.md` script and one `.pdf` rendered from that exact `.md`.** No video is generated, rendered, encoded, or returned. A `.mp4`, `.mov`, or any other video file is a pipeline failure.

1. **Pick the request id:** highest `VID-YYYY-NNNN` + 1. First run of 2026 is `VID-2026-0001`.
2. **Create:** `outputs/<request_id>/drafts`, `final`, `reviews`.
3. **Save working drafts** under `drafts/`: `research-v1.md`, `prompt-v1.md`, `hooks-v1.md`, `script-v1.md`, `visual-v1.md`. These are the evidence trail, not deliverables. Never overwrite a revision.
4. **Write the final Markdown:** `final/VID-YYYY-NNNN_script_vN_final.md`. Only one file in `final/` carries `_final.md`.
5. **Everything the user receives goes inside that `.md`** — hook, scene-by-scene narration, visuals, transitions, CTA, ending, caption, alternate hooks, and a short appendix with the research summary and improved prompt for traceability. Do not write a separate caption file or sidecar as a deliverable.
6. **Save reviews** under `reviews/` as `vN.review.json` for the evidence trail.
7. **Generate the PDF** from that exact `.md`, using the same basename. Never retype or re-edit the content for the PDF:

   ```bash
   python tools/md_to_pdf.py \
     outputs/<request_id>/final/VID-YYYY-NNNN_script_vN_final.md \
     outputs/<request_id>/final/VID-YYYY-NNNN_script_vN_final.pdf
   ```

   Run from the repository root. Needs Python with the `markdown` package and a local Chrome or Edge for headless printing. The PDF is a print-friendly copy of the approved Markdown, not a second script version and not a video.
8. **Verify on disk** — both the `.md` and the `.pdf` exist and are non-zero. Report both paths only after checking. If PDF generation fails, keep the `.md`, record the failure in `known_limitations`, and say plainly that no PDF was produced. Never report a PDF path you did not verify.

### Layout

```
outputs/
  VID-2026-0001/
    input-verbatim.md
    drafts/
      research-v1.md
      prompt-v1.md
      hooks-v1.md
      script-v1.md
      visual-v1.md
    final/
      VID-2026-0001_script_v1_final.md   <- deliverable (source of truth)
      VID-2026-0001_script_v1_final.pdf  <- deliverable (print copy of the .md)
    reviews/
      v1.review.json
```

### Final script file contents

```
# [Working title] — Video Script
[Meta: request id, duration, platform, language, verdict, revision, companion PDF filename]

## Hook
[selected 0-3s hook]

## Scene-by-scene script
| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
...

## Transitions, visuals, on-screen text, and AI video prompts
[per beat + 3 × 10s Google Gemini / Veo AI video prompts (Shared Continuity Notes, Clip 1–3, Quick Generation Tips; no CTA / no end card)]

## Call to action and ending
[CTA voiceover + end card]

## Caption and hashtags
[...]

## Other hook lines to test
[2-3 alternates]

## Appendix: research summary
[goal, audience, tone, key message, missing details, claims to verify]

## Appendix: improved prompt
[production-ready prompt block]
```

### What to report back

Both verified paths — the final `.md` script and its `.pdf` copy. You may also quote the research summary and improved prompt in chat at their stages, but the returned artifacts are those two files. State clearly that no video was generated. Never report a path you did not verify, and name any file that failed to generate.

---

## Worked example

**User input (verbatim):**

> Papa runs a kirana shop and thinks going online is too hard.
> His daughter shows him the meelTe app on her phone.
> He posts his first ad for basmati rice and a customer walks in.
> End with a download CTA. Keep it warm and funny.

**Research summary:** goal = drive participation / create awareness; audience = local shop owners over 45 who have never posted online; tone = warm, playful, Hinglish; key message = posting a first ad takes minutes; missing details = duration assumed 50s from reference, city assumed Bengaluru, reward claims none; claims to verify = none.

**Improved prompt:** 50-second vertical short, Papa and Riya in a kirana shop, Hinglish dialogue, beat sheet from `0-3s` hook to `46-50s` first customer, phone screens = app store → `+` → Create Advertisement → upload photo → map pin → prices → feed card, CTA voiceover "2 minute mein dukaan ka ad. Download meelTe.", caption with mandatory hashtags.

**Final script (excerpt):**

| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
| 0-3s | Papa behind an empty counter, staring at his phone with wide eyes. | Papa: "2 minute mein meri dukaan online?! Mujhse nahi hoga!" | None |
| 3-8s | Riya starts a stopwatch. | Riya: "Ho jayega Papa! Timer lagaya." | App store: tap Install, open meelTe |
| … | … | … | … |
| 46-50s | A customer walks in with the ad open. | Papa: "Mera pehla customer!" | None |

**Verdict:** pass_with_notes. **Deliverables:** `outputs/VID-2026-0001/final/VID-2026-0001_script_v1_final.md` and its print copy `outputs/VID-2026-0001/final/VID-2026-0001_script_v1_final.pdf`. No video file is produced.

---

## Copy-paste template

```
ORIGINAL INPUT (verbatim):
[4-5 lines]

RESEARCH SUMMARY:
Goal / Audience / Tone / Key message
Missing details: [assumed / needs_user_input]
Claims to verify: [...]

IMPROVED PROMPT:
Concept, audience, tone, duration, language, setting, characters
Beat sheet (time | what we see | dialogue | phone screen)
Transitions, music, on-screen text
CTA voiceover, caption, mandatory hashtags
Preserved: [...]   Added: [...]

FINAL VIDEO SCRIPT:
| Time | What we see | Dialogue | Phone screen |
| --- | --- | --- | --- |
| 0-3s | … | Speaker: "…" | None |
| … | … | … | … |

CTA (voiceover over the end card, [N]s): "…"
Caption: "…" + mandatory hashtags
Other hook lines to test: 2-3 alternates

COMMUNITY-BUILDING OBJECTIVE:
[viewers -> participants -> members]
```
