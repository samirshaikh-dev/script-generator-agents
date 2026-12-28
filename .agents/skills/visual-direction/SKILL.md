---
name: visual-direction
description: Use when adding camera shots, scene choices, text overlays, facial expressions, delivery style, b-roll, music mood, or editing and pacing to a community video script. Use when a script has no scene directions or when the visual plan fights the message. Owns the visual and delivery direction.
---

# Visual Direction

Turns a written script into something a person can actually record and edit, without stealing focus from the community message.

## When to use

- A script exists and needs shot-by-shot direction.
- The user asks for camera angles, scenes, overlays, b-roll, music, or pacing.
- A script reads well but has no visual plan.
- The visuals are over-produced relative to an authentic community tone.

## Inputs

- `improved_prompt` (its `beat_sheet` and `phone_screen` values).
- `video_script` from `video-scriptwriting`.
- `video_brief` from `community-video-strategy`.
- `refernces/test Script.md` and `refernces/Videos Scripts.md` — the house `Phone screen` column and known app screens.
- `req.txt` — Visual Direction, Video Script Structure, section 4.

## Procedure

1. **Match every script block to a shot.** One shot per block is normal; two only when the idea genuinely changes.
2. **Choose the camera angle and shot size** deliberately: close-up for emotion and confession, medium for conversation, wide for place and belonging, over-shoulder for observation.
3. **Set facial expression and delivery style** per block — warm, curious, matter-of-fact, amused. Keep it human, not presenter-polished.
4. **Define scene transitions** between blocks (cut, match cut, push in, handheld walk, freeze frame). Keep transitions simple.
5. **Write the on-screen text** for each block. Short, exact, legible. No paragraph of text on screen.
6. **Handle the phone-screen column.** The house format expects an app screen or UI action per beat. Use only screens named in `refernces/` or the user's input; if one applies, name its clip id, otherwise describe the screen in words. Never invent a clip id. Use `None` when no screen is shown.
7. **List b-roll** that adds information, not decoration — the place, the hands, the ordinary detail the hook mentions.
8. **Set the background music mood** in one or two words (warm, low, playful, quiet) and note where it drops so the hook and CTA land clearly.
9. **Set editing and pacing** — fast cuts in the hook, slower in the story, a clean hold on the CTA.
10. **Flag anything that cannot be filmed** with the available resources and propose a simple alternative (phone on a window ledge, natural light, one location).

## Output contract

Return a `visual_direction` object:

```json
{
  "shots": [
    {
      "time": "0-3s",
      "shot": "close-up",
      "angle": "eye level",
      "expression": "curious",
      "delivery": "direct to camera",
      "scene": "…",
      "transition": "hard cut",
      "phone_screen": "None | known clip id | plain description",
      "on_screen_text": "…",
      "b_roll": ["…"],
      "notes": "…"
    }
  ],
  "music": { "mood": "warm and low", "drops_at": ["0-3s", "CTA"] },
  "editing": "fast hook cuts, slower story, clean CTA hold",
  "location": "one location, natural light",
  "unfilmable_items": []
}
```

## Quality checklist

- [ ] Every script block has a shot.
- [ ] Shot sizes vary; the video is not one static talking head.
- [ ] Expressions and delivery are described, not left to the actor.
- [ ] Phone screens are known or plainly described; no invented clip id.
- [ ] On-screen text is short and matches the spoken line.
- [ ] B-roll adds meaning rather than filler.
- [ ] Music mood is stated and does not cover the hook or CTA.
- [ ] Pacing changes across the structure.
- [ ] The plan is filmable with a phone and one location.
- [ ] No claim is illustrated that the script does not make.

## meelTe App Promotion Rule Override (v3)

When directing visuals for a **meelTe app promotion video**:
- **AI Video Prompts Output (Google Gemini / Veo — 3 × 10s clips):** In addition to human camera/shot direction, always read `reel-styling.md` first and apply its visual, character/world design, lighting/FX, color palette, text/overlay, and framing rules to provide **3 AI video prompts (10 seconds each)** adapted from the Hinglish script so they stay visually consistent across cuts:
  1. **Shared Continuity Notes:** Aspect ratio & look (9:16 vertical, visual & aesthetic style from `reel-styling.md`, lighting/setting, color palette, UI aesthetic, soundtrack mood) and fixed Character descriptions (consistent wardrobe/design, age, appearance across all 3 clips).
  2. **3 Clip Prompts (`0–10s`, `10–20s`, `20–30s`):** Format each as `### Clip N (<range>) — <Title>` followed by `> **Prompt:** 10-second vertical UGC...` with internal sub-timestamps (e.g. `(0–4s)`, `(4–10s)`), spoken Hinglish dialogue/VO, explicit brand pronunciation (`meelTe` pronounced `"milte"` / Hindi `"मिलते"`), and bold text overlays.
  3. **No CTA / No End Card:** Do **NOT** include any CTA, download ask, or end card in any of the 3 prompts (the 5s download end clip is added in post).
  4. **Mobile UI Reference Gate (`mobile-ui-refernce-asset/`):** Whenever any clip shows the **meelTe** mobile app UI, check `mobile-ui-refernce-asset/` for matching real screenshots first. Attach the exact matching file path (`[ATTACH: mobile-ui-refernce-asset/<file>.jpg]`) and a **UI Lock** instruction in the clip prompt so the generator renders strictly from the real screenshot without inventing UI. If a needed screen is missing from `mobile-ui-refernce-asset/`, flag it clearly and ask the user for the screenshot before finalizing.
  5. **Quick Generation Tips:** Include notes on splitting audio/VO in an editor if Hinglish lip-sync drifts, locking a single real meelTe screenshot as image-to-video reference (or compositing the real screen recording in post; generic mock UI with no third-party brand like Amazon/Flipkart), chaining last frames between clips, and adding the platform AI disclosure label. Leave at least `3s` of clean hold on the Clip card in `10–20s` with no dialogue over key numbers.
- **Audio & Cut:** Music ends cleanly at `35s` with one short sting. Do not dissolve into the post-added 5s end clip; hard cut. Generated VO voice and loudness must match the end clip's voice (`"meelTe"` pronounced `"milte"` / Hindi `"मिलते"`).
- **Visual accuracy:**
  - Show unsold but good stock, never spoiled goods.
  - Count taps, cuts, time cards (~1s each), and text overlays so every beat is visually and audibly possible in its time slot.
  - No countdown clocks or start/end time graphics on screen (offers run by dates only).

## Example

**Hook:** "Maybe the library isn't really about books at all."

- 0–3s: close-up, eye level, direct to camera, curious expression. Hard cut on the last word. On-screen text: "Not about books?"
- 3–8s: medium shot, handheld walk through the entrance. B-roll: the door, a chair, two people talking.
- 25–35s: wide shot of the reading area, natural light. Hold two seconds on the CTA.

## Constraints and failure cases

- **No filming access:** Do not invent scenes inside a private place. Use public, accessible shots and say so.
- **Sensitive participants:** Never direct a shot at an identifiable person without consent; use hands, backs, or empty-space details instead.
- **Text overload:** If on-screen text exceeds roughly eight words per shot, cut it.
- **Never** promise a look that requires gear, crew, or location access the user has not confirmed.

## Sources

Adapted from `req.txt` — Visual Direction, section 4, Script Structure scene directions. Hand-authored; `Source: untracked`.
