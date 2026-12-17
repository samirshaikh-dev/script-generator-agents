# Research Summary (v2 — meelTe App Promotion v3) — VID-2026-0021

## 1. Original input (verbatim)
```text
Weekend Plan Hai?" (25 sec)
•	Hook (0-3s): Friends on a sofa, all scrolling, nobody talking. "Kya karein aaj?"
•	Script: One of them taps the Events tab, searches nearby events and finds one tonight. They all jump up and get ready in a quick outfit montage.
•	Phone screen (clip H): The Events tab with its search bar, then an event card.
•	CTA: "Weekend sorted. Find events on Meelte."
```

## 2. Observed facts
- **Title:** "Weekend Plan Hai?"
- **Input duration (legacy v1):** 25 seconds (overridden by v3 `meelTe App Promotion` contract to `35s script + 5s end clip (added in post)`).
- **Hook (0–3s):** Friends on a sofa, all scrolling, nobody talking. `"Kya karein aaj?"`
- **Core action:** One of them taps the `Events` tab, searches nearby events, and finds one tonight. They all jump up and get ready in a quick outfit montage.
- **Phone screen specified:** **Clip H** — The `Events` tab with its search bar, then an event card.
- **Legacy CTA in input:** `"Weekend sorted. Find events on Meelte."` (overridden by v3 rule: no closing spoken download CTA or end-card row inside the 35s script; fixed 5s `"Download meelTe"` end clip is added in post; brand casing fixed to `meelTe`).

## 3. Video goal & objective
- **Primary Goal:** Drive Participation (Objective 5) & Create Awareness (Objective 4) as an explicit **meelTe App Promotion**.
- **Product Value Proposition:** Every viewer must understand:
  1. **meelTe is our app.**
  2. **It helps nearby people discover local events (and offers) happening around them.**
  3. **It is available on the Play Store and App Store** (via the post-added 5s end clip).

## 4. Target audience
- Urban roommates, college friends, and young working professionals (18–30) stuck in silent weekend sofa scrolling who want spontaneous local plans nearby tonight.

## 5. Tone & voice
- Warm, energetic, relatable, lightly comedic everyday Hinglish dialogue (`brand/meelte-brand.json` → `script`: plain-spoken, human, non-corporate, friends talking naturally, zero stock filler).

## 6. Key message
- Stop scrolling silently in separate feeds—download `meelTe`, check the `Events` tab for tonight's live local happenings, and turn a dull evening into a real plan together.

## 7. Scene context
- **Shop / setting jargon:** `sofa`, `scrolling`, `Events tab`, `live music`, `outfit check`, `fairy lights`, `acoustic night`.
- **Relationship dynamic:** Three close roommates/friends (Varun, Sana, Nikhil) sharing an apartment living room on a dull evening—playful nudge turning into instant collective energy.
- **Implicit friction / objection:** Passive phone-scrolling inertia (*"Kya karein aaj?"*) and assuming finding a plan for tonight takes endless group-chat debate.

## 8. Missing details & assumptions
| Field | Status | Value | Reason |
|---|---|---|---|
| `duration` | `assumed` | `35s script + 5s end clip (added in post)` | v3 `meelTe App Promotion` contract (4 beats: `0–10s`, `10–20s`, `20–30s`, `30–35s`). |
| `characters` | `assumed` | Varun (23), Sana (22), Nikhil (24) | Fresh character names (not reused from `VID-2026-0016`/`0018`/`0019`/`0020`/`0021 v1`). |
| `install_setup` | `assumed` | Sana says `"meelTe download kar"` (`3–10s`); `10–12s` shows Play Store `Install` → `Open` | Satisfies v3 Install Gap hard-fail rule before first `meelTe` open. |
| `event_category` | `assumed` | `"Live Music"` / `"Acoustic Night • Tonight"` at a warm indoor/semi-covered cafe lounge | Seasonally appropriate for December (2026-12-17) with denim jackets/hoodies; avoids invented prices or clock times (`7:30 PM` removed). |
| `city_hashtags` | `assumed` | Core hashtags only by default (`#Bengaluru` only if targeted at launch) | v3 rule: city tags only for targeted cities. |

## 9. Claims to verify
- **Clip H live event / Representative event:** Use a real live public event on `meelTe` in a live city (with organizer/venue consent for filming `26–35s`), or display **`Representative event`** legibly (`>= 1.5s`, readable size) on the demo event card and avoid claiming a test event as a live listing in the caption.
- **No clock times / no unverified pricing:** Omit clock times (no `7:30 PM`) and omit invented ticket prices or `"Free Entry"` badges unless live in the app and paid off on screen.

## 10. Intent preservation check
- `intent_preserved: true` — Verbatim hook (`Friends on a sofa, all scrolling, nobody talking. "Kya karein aaj?"`), `Events` tab search, finding an event tonight, jumping up, quick outfit montage, and **Clip H** are all preserved intact. Duration (`35s + 5s post-added end clip`) and removal of closing spoken CTA/end card are explicit v3 Pipeline Override updates.

```json
{
  "original_input": "Weekend Plan Hai?\" (25 sec)\n•\tHook (0-3s): Friends on a sofa, all scrolling, nobody talking. \"Kya karein aaj?\"\n•\tScript: One of them taps the Events tab, searches nearby events and finds one tonight. They all jump up and get ready in a quick outfit montage.\n•\tPhone screen (clip H): The Events tab with its search bar, then an event card.\n•\tCTA: \"Weekend sorted. Find events on Meelte.\"",
  "observed_facts": [
    "Friends on a sofa, all scrolling, nobody talking: \"Kya karein aaj?\"",
    "One friend taps the Events tab, searches nearby events, finds one tonight",
    "All jump up and get ready in a quick outfit montage",
    "Phone screen (Clip H): Events tab with search bar, then event card"
  ],
  "goal": "Drive Participation (Objective 5) & Create Awareness (Objective 4) — meelTe App Promotion",
  "audience": "Urban roommates, college friends, and young working professionals (18–30) stuck in silent weekend sofa scrolling",
  "tone": "Warm, energetic, relatable, lightly comedic everyday Hinglish",
  "key_message": "Stop scrolling silently on the sofa—open meelTe's Events tab, find live local happenings tonight, and head out together.",
  "missing_details": [
    { "field": "duration", "status": "assumed", "value": "35s script + 5s end clip (added in post)", "reason": "v3 meelTe App Promotion override" },
    { "field": "characters", "status": "assumed", "value": "Varun, Sana, Nikhil", "reason": "Fresh names avoiding reuse across scripts" },
    { "field": "install_setup", "status": "assumed", "value": "Download nudge in 3–10s + Play Store Install->Open in 10–12s", "reason": "v3 Install Gap rule" },
    { "field": "event_type", "status": "assumed", "value": "Live Music / Acoustic Night (indoor/semi-covered lounge)", "reason": "December seasonal fit with jackets; no clock times or invented prices" }
  ],
  "scene_context": {
    "shop_category_jargon": ["sofa", "scrolling", "Events tab", "live music", "outfit check", "acoustic night"],
    "relationship_dynamic": "Three roommates sharing an apartment living room on a dull weekend evening",
    "owner_objection": "Silent phone-scrolling inertia: 'Kya karein aaj?'"
  },
  "reference_sources": ["refernces/test Script.md", "refernces/Videos Scripts.md", "brand/meelte-brand.json", "pipeline.md"],
  "claims_to_verify": [
    "Confirm live meelTe event & venue consent for Clip H, or label Clip H 'Representative event' (>= 1.5s legible).",
    "Do not show clock times or unverified Free Entry/price badges unless live and paid off."
  ],
  "intent_preserved": true
}
```
