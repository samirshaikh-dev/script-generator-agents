# Hook Library — VID-2026-0035 (`hook-library`)

**Note on active hook vs. alternate hooks:** The user supplied an exact Day-2 Question + Urgency hook (`"Aapka New Year offer kisko pata hai? Sirf 1 din baaki!"` + `"Bas is board ko!"`). That supplied hook is preserved verbatim inside the primary 30s script. Below are **18 high-contrast, fresh, v3-compliant alternate hooks** (`<= 6 words`, natural Hinglish, one consistent emotion, checked against `refernces/used-lines.json` — zero verbatim duplicates) for A/B testing or a future v3 cut.

## 18 Fresh High-Contrast Hooks (`<= 6 words`)

| # | Category | Hook (Hinglish) | Words | Emotion |
|---|---|---|---|---|
| 1 | B Question | `"Board kaun padh raha hai?"` | 5 | Wry frustration |
| 2 | C Problem-Based | `"Kal New Year, dukaan khaali!"` | 5 | Quiet worry |
| 3 | D Relatable | `"Board lagaya, phir bhi sannata?"` | 5 | Relatable resignation |
| 4 | E Contrarian | `"Bheed sadak pe, nazar phone."` | 5 | Sharp realization |
| 5 | F Storytelling | `"Grahak aage se guzar gaya!"` | 5 | Mild disbelief |
| 6 | G Emotional | `"Itni mehnat, koi rukta nahi."` | 5 | Honest ache |
| 7 | H Pattern-Interrupt | `"Board neeche rakho, Ramesh bhai!"` | 5 | Direct urgency |
| 8 | I Direct-Address | `"Kal aakhri din, ready ho?"` | 5 | Alert urgency |
| 9 | J Challenge | `"Board hataao, phone check karo."` | 5 | Confident nudge |
| 10 | K Confession | `"Bas ye board jaanta hai."` | 5 | Dry humour |
| 11 | L Comparison | `"Gali se better phone screen?"` | 5 | Curious provocation |
| 12 | M Myth-Busting | `"Bada board se bheed nahi?"` | 5 | Matter-of-fact surprise |
| 13 | N Community-Identity | `"Mohalle ke offers kahan dikhenge?"` | 5 | Neighbourly curiosity |
| 14 | O Observation | `"Sab phone dekh ke chalte."` | 5 | Calm observation |
| 15 | P FOMO (honest timing) | `"Aakhri din, chook na jao!"` | 5 | Brisk urgency |
| 16 | Q Humour | `"Offer sirf hawa ke liye?"` | 5 | Playful teasing |
| 17 | S Scenario | `"Haath mein board, koi nahi."` | 5 | Relatable awkwardness |
| 18 | Z Local/Neighbourhood | `"Pados wale offer dhoondhte hain!"` | 5 | Warm nudge |

*(Stated count: **18 hooks** — list contains exactly **18** hooks across 18 distinct A–Z categories.)*

## Top 5 Alternate Hooks (`<= 6 words`, distinct angles)

```json
{
  "user_locked_active_hook": "Aapka New Year offer kisko pata hai? Sirf 1 din baaki! / Bas is board ko!",
  "hook_count": 18,
  "top_hooks": [
    {
      "id": 1,
      "category": "B Question",
      "text": "Board kaun padh raha hai?",
      "psychological_angle": "Instant self-recognition — makes shopkeepers question whether their sidewalk board actually gets noticed.",
      "opening_variation": "Padosi points gently at Ramesh's board as a passerby walks past without looking."
    },
    {
      "id": 4,
      "category": "E Contrarian",
      "text": "Bheed sadak pe, nazar phone.",
      "psychological_angle": "Pattern-interrupt contrast showing why offline footfall misses offers unless they live on shoppers' phones.",
      "opening_variation": "Two pedestrians scroll while passing right past Ramesh's doorway."
    },
    {
      "id": 16,
      "category": "Q Humour",
      "text": "Offer sirf hawa ke liye?",
      "psychological_angle": "Gentle, relatable humour disarms defensive owners while landing the exact visibility gap in 1 second.",
      "opening_variation": "Padosi raises an eyebrow playfully at the empty lane in front of Ramesh."
    },
    {
      "id": 6,
      "category": "G Emotional",
      "text": "Itni mehnat, koi rukta nahi.",
      "psychological_angle": "Empathy first — validates the effort shopkeepers put into preparing New Year deals before introducing the fix.",
      "opening_variation": "Close-up of Ramesh glancing down at his board as footsteps fade past."
    },
    {
      "id": 8,
      "category": "I Direct-Address",
      "text": "Kal aakhri din, ready ho?",
      "psychological_angle": "Calm year-end calendar reminder echoing the 30 December posting date without shrill fear-selling.",
      "opening_variation": "Padosi glances toward camera with the 30 December calendar softly visible behind Ramesh."
    }
  ],
  "recommended_alternate_ids": [1, 4, 16],
  "coverage": ["B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "S", "Z"],
  "discarded_count": 0
}
```
