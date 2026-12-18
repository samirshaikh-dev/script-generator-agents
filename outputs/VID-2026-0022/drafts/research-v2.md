# Research Summary (v2 — meelTe App Promotion v3) — VID-2026-0022

## 1. Original input (verbatim)
```text
The Notification That Changed My Weekend" (20 sec)
•	Hook (0-3s): A phone on a table. The bell icon shows a badge. Text: "New Event near you."
•	Script: A person reads it, shrugs, goes anyway. Quick scenes of them having a great time at a Sunday cycling meetup. Voiceover: "Best notification I ever got."
•	Phone screen (clip H): The Notifications list with "New Event" items.
•	CTA: "Never miss what's happening nearby. Meelte."
```

## 2. Observed facts
- **Title:** "The Notification That Changed My Weekend"
- **Input duration (legacy v1):** 20 seconds (overridden by v3 `meelTe App Promotion` contract to `35s script + 5s end clip (added in post)`).
- **Hook (0–3s):** A phone on a table. The bell icon shows a badge. Text: `"New Event near you."`
- **Core action:** A person reads it, shrugs, goes anyway. Quick scenes of them having a great time at a Sunday cycling meetup. Voiceover: `"Best notification I ever got."`
- **Phone screen specified:** **Clip H** — The `Notifications` list with `"New Event"` items.
- **Legacy CTA in input:** `"Never miss what's happening nearby. Meelte."` (overridden by v3 rule: no closing spoken download CTA or end-card row inside the 35s script; fixed 5s `"Download meelTe"` end clip added in post; brand casing fixed to `meelTe`).

## 3. Video goal & objective
- **Primary Goal:** Drive Participation (Objective 5) & Build Connection (Objective 1) as an explicit **meelTe App Promotion**.
- **Product Value Proposition:** Every viewer clearly understands:
  1. **meelTe is our app.**
  2. **It alerts nearby people about local events (and offers) happening around them.**
  3. **It is available on the Play Store and App Store** (via the post-added 5s end clip).

## 4. Target audience
- Urban young professionals, solo apartment dwellers, casual cyclists, and weekend seekers (20–38) tired of noisy app spam who want real-world community plans nearby.

## 5. Tone & voice
- Warm, personal, uplifting, plain-spoken everyday Hinglish dialogue with the verbatim English VO payoff (`"Best notification I ever got."`), following `brand/meelte-brand.json` → `script`.

## 6. Key message
- Not all notifications are spam—when `meelTe` pings you about a Sunday cycling meetup nearby, showing up can turn a quiet weekend into real neighbourhood connection.

## 7. Scene context
- **Setting jargon:** `bell icon`, `notification badge`, `New Event near you`, `Sunday cycling`, `park avenue`, `helmet`, `chai break`.
- **Relationship dynamic:** Two flatmates/siblings (**Aditya**, 26, and **Pooja**, 24) at a quiet morning table—Pooja reminded him she installed `meelTe` on his phone yesterday—plus fellow cyclist **Rohan** (28) at the Sunday meetup.
- **Implicit friction / objection:** Mild morning skepticism (`"New event? Sunday cycling?"`) and shrugging before deciding to try it anyway.

## 8. Missing details & assumptions
| Field | Status | Value | Reason |
|---|---|---|---|
| `duration` | `assumed` | `35s script + 5s end clip (added in post)` | v3 `meelTe App Promotion` contract (4 beats: `0–10s`, `10–20s`, `20–30s`, `30–35s`). |
| `characters` | `assumed` | Aditya (26), Pooja (24), Rohan (28) + local cyclists | Fresh names avoiding reuse across `0016`–`0022 v1`. |
| `install_setup` | `assumed` | Pooja notes `"Kal hi meelTe download kiya tha"` (`3–7.5s`) + `7.5–10s` icon-tap shot opening `meelTe` | Explains the `0–3s` notification badge naturally while satisfying v3 Install Gap rule before first open. |
| `seasonal_fit` | `assumed` | Winter-morning cycling layers (windcheater/zip hoodie + helmet) & warm park chai/water bottles (no clock times; `"This Sunday"` date only) | Fits December 2026 morning weather and v3 date-only rule (removes `6:30 AM` from v1). |
| `city_hashtags` | `assumed` | Core hashtags + event tags only (`#Bengaluru` etc. only for targeted cities at publish) | v3 city-tag rule. |

## 9. Claims to verify
- **Clip H live event / Representative fallback:** Use a real live public cycling meetup notification/event on `meelTe` in a live city (with organizer/group consent for `21–35s`), or label Clip H `"Representative event"` legibly (`>= 1.5s`, readable size) and avoid stating a test meetup as a real current listing in the caption.
- **Distance & date only:** Omit clock times (remove `6:30 AM`); show distance (`1.0 km away`) only if displayed on the live app card.

## 10. Intent preservation check
- `intent_preserved: true` — Preserves verbatim phone-on-table bell badge + `"New Event near you."`, reading + shrugging + going anyway, Sunday cycling meetup scenes, Clip H (`Notifications` list with `"New Event"` items), and verbatim VO `"Best notification I ever got."`.

```json
{
  "original_input": "The Notification That Changed My Weekend\" (20 sec)\n•\tHook (0-3s): A phone on a table. The bell icon shows a badge. Text: \"New Event near you.\"\n•\tScript: A person reads it, shrugs, goes anyway. Quick scenes of them having a great time at a Sunday cycling meetup. Voiceover: \"Best notification I ever got.\"\n•\tPhone screen (clip H): The Notifications list with \"New Event\" items.\n•\tCTA: \"Never miss what's happening nearby. Meelte.\"",
  "observed_facts": [
    "Phone on a table, bell icon shows badge, text: 'New Event near you.'",
    "Person reads it, shrugs, goes anyway",
    "Quick scenes of great time at a Sunday cycling meetup",
    "Voiceover: 'Best notification I ever got.'",
    "Phone screen (Clip H): Notifications list with 'New Event' items"
  ],
  "goal": "Drive Participation (Objective 5) & Build Connection (Objective 1) — meelTe App Promotion",
  "audience": "Urban young professionals, solo apartment dwellers, casual cyclists, and weekend seekers (20–38)",
  "tone": "Warm, personal, uplifting, plain-spoken Hinglish + verbatim English VO payoff",
  "key_message": "A single meelTe local event alert can nudge you out of weekend inertia into real neighbourhood camaraderie.",
  "missing_details": [
    { "field": "duration", "status": "assumed", "value": "35s script + 5s end clip (added in post)", "reason": "v3 meelTe App Promotion override" },
    { "field": "characters", "status": "assumed", "value": "Aditya (26), Pooja (24), Rohan (28)", "reason": "Fresh names avoiding reuse" },
    { "field": "install_setup", "status": "assumed", "value": "Pooja mentions yesterday's download (3–7.5s) + icon-tap shot (7.5–10s)", "reason": "v3 Install Gap rule + logical notification badge setup" },
    { "field": "seasonal_fit", "status": "assumed", "value": "December morning windcheater/helmet layers + park chai/water bottles; no clock times", "reason": "December 2026 seasonal fit + v3 date-only rule" }
  ],
  "scene_context": {
    "shop_category_jargon": ["bell icon", "notification badge", "New Event near you", "Sunday cycling", "park avenue", "helmet"],
    "relationship_dynamic": "Flatmates/siblings at morning coffee table + friendly Sunday park cyclist",
    "owner_objection": "Morning skepticism: 'New event? Sunday cycling?'"
  },
  "reference_sources": ["refernces/test Script.md", "refernces/Videos Scripts.md", "brand/meelte-brand.json", "pipeline.md"],
  "claims_to_verify": [
    "Confirm live meelTe cycling meetup & group consent for Clip H / 21–35s, or label Clip H 'Representative event' (>= 1.5s legible).",
    "No clock times (removed 6:30 AM); show distance only if live app displays it."
  ],
  "intent_preserved": true
}
```
