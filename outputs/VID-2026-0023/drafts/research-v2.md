# Research Summary (v2 — meelTe App Promotion v3) — VID-2026-0023

## 1. Original input (verbatim)
- **Source file:** `outputs/VID-2026-0023/input-verbatim.md`
- **Title:** `"New City, No Friends"` (legacy input duration: 35 sec)
- **Hook (0–3s):** A girl eats alone in a new city. Text: `"Day 12 in Bengaluru."`
- **Script:** She opens `meelTe` and finds people who share her interests in the `Interests` tab. She chats, then shares her location to meet at a cafe. Next scene: she's laughing with friends. Text: `"Day 20."`
- **Phone screen (Clip I):** `Interests` tab, open a chat, tap `+` and choose `Location`.
- **Legacy CTA:** `"Real people. Real friendships. Meelte."` (overridden by v3 rule: no closing download VO or end-card row inside the 35s script; fixed 5s `"Download meelTe"` end clip added in post; brand casing normalized to `meelTe`).

## 2. Video goal & objective
- **Primary Goal:** Drive Connection (Objective 6) & Create Awareness (Objective 4) as an explicit **meelTe App Promotion**.
- **Product Value Proposition:** Every viewer clearly understands:
  1. **meelTe is our app.**
  2. **It helps nearby people connect around shared interests (and local offers/events).**
  3. **It is available on the Play Store and App Store** (via the post-added 5s end clip).

## 3. Target audience
- Young professionals, newcomers, students, and remote workers (20–32) who recently moved to Bengaluru (or similar cities) and want real offline friendships over shared interests.

## 4. Tone & voice
- Warm, empathetic, uplifting, plain-spoken Hinglish (`brand/meelte-brand.json` → `script`: human, non-corporate, zero stock filler, zero fake intimacy).

## 5. Key message
- Moving to a new city doesn't mean staying alone—download `meelTe`, discover neighbours with matching interests, share a safe cafe pin in chat, and meet real friends nearby.

## 6. Scene context
- **Setting jargon:** `Day 12 in Bengaluru`, `Interests tab`, `Books & Sketching`, `location pin`, `cafe table`, `Day 20`.
- **Relationship dynamic:** Newcomer **Ishita** (24) eating alone on Day 12, nudged via phone call/voice message by her friend **Kriti** (25) from back home to install `meelTe` on Ishita's own phone, then meeting local peers **Roshni** (24) and **Tanmay** (25) at a Bengaluru cafe on Day 20.
- **Implicit friction / objection:** Urban newcomer isolation (*"12 din... koi dost nahi."*) and hesitation about meeting people in a new city.

## 7. Missing details & assumptions
| Field | Status | Value | Reason |
|---|---|---|---|
| `duration` | `assumed` | `35s script + 5s end clip (added in post)` | v3 `meelTe App Promotion` contract (4 beats: `0–10s`, `10–20s`, `20–30s`, `30–35s`). |
| `characters` | `assumed` | Ishita (24), Kriti (25, phone voice), Roshni (24), Tanmay (25) | Fresh names avoiding reuse across `0016`–`0023 v1`. |
| `install_setup` | `assumed` | Kriti prompts `"Ishita, apne phone pe meelTe download kar!"` (`2.5–7s`) + `7–10s` Play Store `Install -> Open` on Ishita's phone | Satisfies explicit v3 Install Gap rule (names installer/prompt, target phone, and shows `Install -> Open` before Clip I). |
| `seasonal_fit` | `assumed` | Warm December Bengaluru indoor/semi-covered cafe table with muted olive knit cardigan (State A) and warm terracotta sweater/jacket + denim/overshirt (State B); no sunglasses | Fits December 2026 Bengaluru weather. |
| `city_hashtags` | `assumed` | Mandatory core tags + `#Bengaluru` only (omit untargeted `#Ranchi` / `#Gaya`) | `"Day 12 in Bengaluru."` explicitly targets Bengaluru. |

## 8. Claims to verify
- **Clip I live app & consent:** Use a real `meelTe` recording of `Interests` tab → open chat → tap `+` → `Location` (using test/consented accounts and a real consented Bengaluru cafe or `"Representative UI"` / `"Representative profile"` label `>= 1.5s` legible on screen; do not claim staged profiles as real testimonials).
- **No unverified claims:** No clock times, no invented prices/offers, no safety/authenticity guarantees beyond what the screen shows.

## 9. Intent preservation check
- `intent_preserved: true` — Preserves girl eating alone in a new city + `"Day 12 in Bengaluru."`, opening `meelTe` `Interests` tab, chatting, tapping `+` and choosing `Location` (**Clip I**), meeting at a cafe, `"Day 20."`, and laughing with friends.

```json
{
  "original_input_ref": "outputs/VID-2026-0023/input-verbatim.md",
  "observed_facts": [
    "Girl eats alone in a new city; text: 'Day 12 in Bengaluru.'",
    "Opens meelTe, finds shared-interest peers in Interests tab, chats, taps + and chooses Location (Clip I)",
    "Meets at a cafe; next scene laughing with friends; text: 'Day 20.'"
  ],
  "goal": "Drive Connection (Objective 6) & Create Awareness (Objective 4) — meelTe App Promotion",
  "audience": "Relocated young professionals, newcomers, and students (20–32) in Bengaluru",
  "tone": "Warm, empathetic, uplifting, plain-spoken everyday Hinglish",
  "key_message": "Download meelTe, find neighbours who share your interests, share a cafe pin in chat, and turn a new city into home.",
  "missing_details": [
    { "field": "duration", "status": "assumed", "value": "35s script + 5s end clip (added in post)", "reason": "v3 meelTe App Promotion override" },
    { "field": "characters", "status": "assumed", "value": "Ishita (24), Kriti (25, phone voice), Roshni (24), Tanmay (25)", "reason": "Fresh names avoiding reuse" },
    { "field": "install_setup", "status": "assumed", "value": "Kriti prompts Ishita to download onto Ishita's phone (2.5–7s) + Play Store Install->Open (7–10s)", "reason": "Explicit v3 Install Gap rule" },
    { "field": "city_hashtags", "status": "assumed", "value": "#Bengaluru added alongside core hashtags; #Ranchi/#Gaya omitted", "reason": "Bengaluru explicitly targeted in input" }
  ],
  "reference_sources": ["refernces/test Script.md", "refernces/Videos Scripts.md", "brand/meelte-brand.json", "pipeline.md"],
  "claims_to_verify": [
    "Confirm live Clip I recording (Interests tab -> chat -> + -> Location) with consented accounts/cafe, or label 'Representative UI' (>= 1.5s legible).",
    "Do not present acted characters as real user testimonials."
  ],
  "intent_preserved": true
}
```
