---
name: community-video-strategy
description: Use at the start of every community video request to define the video objective, target audience, purpose, and content pillar. Use when a brief is product-led and needs a community-first angle, when the audience or purpose is unclear, or when a concept risks sounding like an advertisement. Owns the community-building objective and the participation ladder.
---

# Community Video Strategy

Turns a rough topic into a community-first brief before any hook or script is written. It is the gate that keeps the video from becoming an ad.

## When to use

- Any community-building video script request.
- The topic is given but the audience, purpose, or pillar is not.
- A concept is feature-led or promotional and needs a belonging/trust angle.
- You need to state briefly how the video contributes to community building.

## Inputs

- The `improved_prompt` from `video-prompt-expansion`. This is the brief's source of truth.
- The verbatim `original_input` and `research_summary` carried from the earlier stages.
- `req.txt` — role, primary objectives, content pillars, creative standard.

Do not derive the brief directly from the raw user input. The research and expansion stages have already resolved goal, audience, tone, and key message; use their output.

## Procedure

1. **Start from the improved prompt.** Copy its goal, audience, tone, key message, duration, setting, characters, and `scene_context` into the brief. Keep the verbatim `original_input` alongside it as the intent anchor.
2. **Identify the domain and real audience.** Who experiences this topic in daily life? Prefer a specific, relatable group ("new parents in our neighbourhood") over "everyone". If no audience is supplied in the improved prompt, choose one and state it as an explicit default.
3. **Name the content pillar.** Pick one primary pillar from the list below. A video can touch several, but one must lead.
4. **Set the video objective.** Choose one of the six primary objectives. Write it as a behaviour change, not a reach target. When the improved prompt states a product goal, map it onto a community objective rather than replacing the community objective with the product goal.
5. **Define the purpose in one sentence.** Explain what the viewer should understand, feel, or do — never "get views" or "grow followers".
6. **Map the participation ladder.** State where the viewer starts and which step this video asks them to take: viewer → commenter/participant → regular member → active, connected member.
7. **List constraints.** No invented facts, no fabricated statistics, no fake testimonials, no manufactured urgency, no corporate language, no generic motivation. Carry forward `claims_to_verify` from the improved prompt.
8. **Ask at most one clarification question**, and only when the answer materially changes the audience, the pillar, or a claim that cannot be invented.

## Content pillars

- Community awareness
- Everyday problems and shared experiences
- Local stories and people
- Educational content
- Questions and discussions
- Behind-the-scenes content
- Community success stories
- User-generated content
- Tips and recommendations
- Events and activities
- Community participation

## Primary objectives

1. Build connection — make viewers feel they belong to something meaningful.
2. Build trust — communicate authentically and establish credibility.
3. Encourage engagement — make people comment, share opinions, ask questions, participate.
4. Create awareness — help people understand the community, its purpose, and its value.
5. Drive participation — encourage viewers to join discussions and become active members.
6. Build relationships — make the audience feel heard, valued, and included.

## Output contract

Return a `video_brief` object:

```json
{
  "original_input": "verbatim intent anchor",
  "topic": "…",
  "audience": "…",
  "purpose": "one sentence",
  "primary_pillar": "one of the content pillars",
  "video_objective": "one of the six objectives",
  "participation_ladder_step": "viewer -> participant | participant -> regular | regular -> active",
  "default_assumptions": ["…"],
  "scene_context": {
    "shop_category_jargon": ["…"],
    "relationship_dynamic": "…",
    "owner_objection": "…"
  },
  "constraints": ["…"],
  "clarification_needed": null
}
```

Also return a one-sentence `community_building_rationale` explaining how the video turns viewers into participants.

## Quality checklist

- [ ] The verbatim original input is carried as the intent anchor.
- [ ] Every field matches the improved prompt; no silent re-decision.
- [ ] A specific human audience is named, not "everyone".
- [ ] One primary pillar and one primary objective are chosen.
- [ ] Purpose describes understanding, feeling, or participation — not views or followers.
- [ ] The ladder step names a concrete next action.
- [ ] Every default is stated out loud.
- [ ] No price, statistic, testimonial, deadline, or result was invented.
- [ ] The concept would not read as a product advertisement (Exception: For meelTe app promotion videos, the video is openly a meelTe app promotion told through a relatable shop story).

## meelTe App Promotion Rule Override (v3)

When creating a **meelTe app promotion video**:
- **Advertising tone override:** The video is openly a meelTe app promotion, told through a relatable story. It does NOT get rejected for being promotional or introducing the app.
- **Audience & Goal:** Viewer must understand: 1. meelTe is our app; 2. It helps nearby people see local offers; 3. They can download it from Play Store and App Store (via the post-added 5s end clip).
- **Structure (35s + 5s post-added end clip):** Exactly 35 seconds, 4 beats (`0–10s`, `10–20s`, `20–30s`, `30–35s`), vertical, Hinglish. `0–10s` hook lands in first 3s + setup (friend/character says to download meelTe, first mention by 10s), `10–20s` icon tap + real Clip (B/J) holds >= 3s cleanly with no dialogue over key numbers, `20–30s` customer goes to shop and completes visit, `30–35s` emotional payoff for the hook problem (<= 8 words or reaction only). No closing download VO or end-card row in the 35s script.
- **Variety & Seasonal Fit:** Rotate openings (shop side, app side, customer side, comparison) and do not reuse the same arc, prop, or setting in consecutive scripts. Check planned posting date for seasonal fit.
- **Product facts constraint:** No start/end times or countdowns (dates only: 12:00 AM to 11:59 PM). No payment claims, no footfall/sales/authenticity/ranking guarantees ("always first"), no "no return" policy claims, no self-serve shop onboarding, city hashtags only for targeted cities. Acted customers are a story, not real testimonials. Replace any old hook/CTA with these requirements and record in notes.

## Example

**Input:** "a video about our neighbourhood library"

**Output:** audience = "people in the neighbourhood who did not know the library is more than books"; pillar = Community awareness; objective = Drive participation; purpose = "show that the library is a place to meet, not just to borrow"; ladder step = viewer → participant; default = 35–45 second talking-head short; constraints = no invented membership numbers, no fake quotes.

## Constraints and failure cases

- **Feature-led brief:** If the user only supplies a product or service, reframe around the shared experience it touches. Ask one question only if the reframe is impossible.
- **Sensitive local topic:** Do not invent neighbourhood problems or quote residents. Switch to an observational, non-claiming angle.
- **Intent drift:** If the improved prompt conflicts with the verbatim original input, route it back to `video-prompt-expansion`; never patch it here.
- **No community context:** If no community exists yet, define the "community" as the people sharing the experience and say so explicitly.
- **Never proceed** with an invented statistic, fake member story, or unsupported claim just to make the brief concrete.

## Sources

Adapted from `req.txt` — Role; Primary Objectives; Content Pillars; Creative Standard. Hand-authored; `Source: untracked`.
