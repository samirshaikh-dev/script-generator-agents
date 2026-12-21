# Research Summary (v2 — meelTe App Promotion v3) — VID-2026-0024

## 1. Original input (verbatim)
- **Source file:** `outputs/VID-2026-0024/input-verbatim.md`
- **Title:** `"Scrolling Pays Now?"` (legacy input duration: 25 sec)
- **Hook (0–3s):** A bored student scrolling a feed. Text: `"Hours spent scrolling: 100. Money earned: ₹0."`
- **Script:** He opens `meelTe`'s Coins screen. Voiceover: `"Here, every action earns coins. 1 coin is worth ₹1 in an Amazon voucher."` He watches his `Coins Earned` bar fill up.
- **Phone screen (Clips C and D):** The `Coins` screen with `Earned`, `Consumed` and `Balance`, then the `"How Coins Work"` pop-up.
- **Legacy CTA:** `"Explore. Earn. Redeem. Meelte."` (overridden by v3 rule: no closing download VO or end-card row inside the 35s script; fixed 5s `"Download meelTe"` end clip added in post; brand casing normalized to `meelTe`).

## 2. Video goal & objective
- **Primary Goal:** Drive Participation (Objective 5) & Create Awareness (Objective 4) as an explicit **meelTe App Promotion**.
- **Product Value Proposition:** Every viewer clearly understands:
  1. **meelTe is our app.**
  2. **It lets nearby people explore local shop offers and events—and earn reward coins under live app terms.**
  3. **It is available on the Play Store and App Store** (via the post-added 5s end clip).

## 3. Target audience
- College students, hostel residents, Gen Z, and budget-conscious young adults (18–26) who spend hours scrolling unproductive feeds and appreciate reward-backed local discovery.

## 4. Tone & voice
- Playful, eye-opening, warm hostel-roommate Hinglish paired with the verbatim English reward lines (`brand/meelte-brand.json` → `script`: plain-spoken, zero false guarantees, zero stock filler).

## 5. Key message
- Swap empty timepass scrolling for exploring nearby local offers and events on `meelTe`, where eligible actions earn coins toward vouchers (subject to live app terms).

## 6. Scene context
- **Setting jargon:** `study desk`, `timepass scroll`, `Coins screen`, `Earned / Consumed / Balance`, `How Coins Work`, `local offers`.
- **Relationship dynamic:** Two college hostel roommates — **Yash** (20, slumped scrolling at his study desk) and **Pranav** (21, roommate who already uses `meelTe` and nudges Yash to install it on Yash's own phone).
- **Implicit friction / objection:** Screen-time fatigue (`"Sau ghante scroll... mila zero."`) and skepticism about how app coins actually work (`"meelTe pe coins? Value kitni hai?"`).

## 7. Missing details & assumptions
| Field | Status | Value | Reason |
|---|---|---|---|
| `duration` | `assumed` | `35s script + 5s end clip (added in post)` | v3 `meelTe App Promotion` contract (4 beats: `0–10s`, `10–20s`, `20–30s`, `30–35s`). |
| `characters` | `assumed` | Yash (20), Pranav (21) | Fresh names avoiding reuse across `0016`–`0024 v1`. |
| `install_setup` | `assumed` | Pranav tells Yash `"meelTe download kar bhai, coins milte hain!"` (`3–7s`) + Play Store `Install -> Open` + 1st feed-offer tap on Yash's phone (`7–10s`) | Closes explicit v3 Install Gap AND establishes an in-app action before `Coins Earned` ticks up in Clip C. |
| `seasonal_fit` | `assumed` | December hostel evening/afternoon layers: maroon sweatshirt (State A) and olive zip hoodie (State B); no sunglasses | Fits December 2026 winter weather. |
| `city_hashtags` | `assumed` | Core mandatory hashtags + topic tags (`#StudentLife #SmartScrolling`), no city tags unless targeted at publish | No specific city is named in input. |

## 8. Claims to verify (CRITICAL — `pipeline.md` §0.3)
- **Reward rate & voucher partner (`claims_to_verify`):** The user-supplied lines `"Here, every action earns coins."` and `"1 coin is worth ₹1 in an Amazon voucher."` MUST be verified against the live `meelTe` app and current Terms & Conditions before recording or publishing — specifically:
  1. Which exact user actions earn coins (and any daily/per-action caps).
  2. Whether `1 coin = ₹1` is the active conversion rate in **Clip D**.
  3. Whether **Amazon** is an active live voucher partner and what minimum redemption balance/limits apply.
- **No invented balances:** Do not read invented balance numbers aloud; record real **Clip C** & **Clip D** screens from the live app (or mark `"Representative UI — rewards subject to live app terms"` legibly `>= 1.5s`).

## 9. Intent preservation check
- `intent_preserved: true` — Preserves bored student scrolling + `"Hours spent scrolling: 100. Money earned: ₹0."`, opening `meelTe`'s `Coins` screen (**Clip C**: `Earned`, `Consumed`, `Balance`), `Coins Earned` bar filling up, `"How Coins Work"` pop-up (**Clip D**), and both verbatim VO lines (`"Here, every action earns coins."` and `"1 coin is worth ₹1 in an Amazon voucher."`).

```json
{
  "original_input_ref": "outputs/VID-2026-0024/input-verbatim.md",
  "observed_facts": [
    "Bored student scrolling a feed; text: 'Hours spent scrolling: 100. Money earned: ₹0.'",
    "Opens meelTe's Coins screen (Clip C: Earned, Consumed, Balance) and watches Coins Earned bar fill up",
    "Opens 'How Coins Work' pop-up (Clip D)",
    "Verbatim VO lines: 'Here, every action earns coins. 1 coin is worth ₹1 in an Amazon voucher.'"
  ],
  "goal": "Drive Participation (Objective 5) & Create Awareness (Objective 4) — meelTe App Promotion",
  "audience": "College students, hostel residents, Gen Z, and budget-conscious young adults (18–26)",
  "tone": "Playful, eye-opening, warm hostel-roommate Hinglish + verbatim English reward lines",
  "key_message": "Turn unproductive scrolling into local discovery on meelTe, where eligible actions earn coins toward vouchers under live app terms.",
  "claims_to_verify": [
    "Verify 'every action earns coins' (eligible actions & caps) against live meelTe app terms.",
    "Verify '1 coin is worth ₹1 in an Amazon voucher' (conversion rate, active Amazon partner status, minimum redemption threshold) against live Clip D & T&Cs.",
    "Record real Clip C and Clip D screens or display 'Representative UI' (>= 1.5s legible)."
  ],
  "intent_preserved": true
}
```
