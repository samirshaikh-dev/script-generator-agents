# Hook Library — `VID-2026-0037`

> **User-Locked Active Hook (Scene 1, 0–7s):** `"Bhaiya! Kal New Year hai, saari taiyaari ho gayi?"` — preserved verbatim per user instruction (`do not change dialogue or length`). The 16 alternate hooks below are provided for future A/B testing only (`<= 6 words`, natural Hinglish, single consistent playful/curious emotion, zero overlap with `refernces/used-lines.json` or `VID-2026-0036`).

## 1. Hook Library (16 Distinct Angles)

1. `[C Problem-Based]` `"Dukaan saj gayi, phone khaali?"`
2. `[Q Humour]` `"Offer chhupake New Year manaaoge?"`
3. `[Z Local/Neighbourhood]` `"Party hai — neighbours ko bataya?"`
4. `[A Curiosity]` `"Ek zaroori cheez bhool gaye?"`
5. `[B Question]` `"Lights laga di, offer daala?"`
6. `[D Relatable]` `"Stock full, par sadak khaali?"`
7. `[E Contrarian]` `"Sirf lights se customer nahi aate."`
8. `[F Storytelling]` `"31st shaam, sab taiyaar, ek galti."`
9. `[G Emotional]` `"Mehnat poori — par dekhega kaun?"`
10. `[H Pattern-Interrupt]` `"Ruko bhaiya! Board adhoora hai!"`
11. `[I Direct-Address]` `"Apna offer sirf counter pe?"`
12. `[L Comparison]` `"Sajawat 100%, digital zero?"`
13. `[O Observation]` `"Lights chamak rahi, offer gum."`
14. `[P FOMO]` `"Kal 1st hai — abhi post kiya?"`
15. `[S Scenario]` `"Music night ready, guest list?"`
16. `[X Future-Vision]` `"2027 ka pehla customer kahaan?"`

**Stated Count:** **16 hooks** *(list contains exactly 16 entries)* | **Coverage:** 16 distinct categories (A, B, C, D, E, F, G, H, I, L, O, P, Q, S, X, Z) | **Discarded:** 0.

## 2. Top 5 Alternate Hooks (for A/B Testing Only)

| Rank | ID & Category | Text | Psychological Angle | Opening Variation |
| --- | --- | --- | --- | --- |
| 1 | `#1 [C Problem-Based]` | `"Dukaan saj gayi, phone khaali?"` | Instant visual contrast between glowing physical decor and zero online visibility. | Customer points from fairy lights straight to Shopkeeper's dark phone screen. |
| 2 | `#2 [Q Humour]` | `"Offer chhupake New Year manaaoge?"` | Friendly neighbourhood teasing lowers defensiveness and lands a laugh in 2 seconds. | Customer peeks under the decorated counter looking for the "hidden" offer. |
| 3 | `#3 [Z Local/Neighbourhood]` | `"Party hai — neighbours ko bataya?"` | Activates the community-events side of meelTe right from frame one. | Two-shot beside a New Year banner; Customer raises an eyebrow curiously. |
| 4 | `#14 [P FOMO]` | `"Kal 1st hai — abhi post kiya?"` | Gentle calendar-accurate nudge (31 Dec -> 1 Jan) without fake urgency or pressure. | Quick push-in on a subtle `2027` wall banner, whip-pan to Shopkeeper. |
| 5 | `#4 [A Curiosity]` | `"Ek zaroori cheez bhool gaye?"` | Opens an immediate information gap before revealing `meelTe`. | Shopkeeper freezes mid-taping a fairy light strand, squinting puzzled. |

## 3. Selected Top-3 Alternates for Final Script ("Other hook lines to test")

1. `"Dukaan saj gayi, phone khaali?"` *(Visual Contrast — physical vs. digital gap)*
2. `"Offer chhupake New Year manaaoge?"` *(Playful Tease — hidden discount pain)*
3. `"Party hai — neighbours ko bataya?"` *(Community Event Angle — local celebration discovery)*

## 4. `hook_set` (JSON Summary)

```json
{
  "active_locked_hook": "Bhaiya! Kal New Year hai, saari taiyaari ho gayi?",
  "total_alternate_hooks": 16,
  "top_5_ids": [1, 2, 3, 14, 4],
  "recommended_test_alternates": [
    "Dukaan saj gayi, phone khaali?",
    "Offer chhupake New Year manaaoge?",
    "Party hai — neighbours ko bataya?"
  ],
  "coverage": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "L", "O", "P", "Q", "S", "X", "Z"],
  "discarded_count": 0
}
```
