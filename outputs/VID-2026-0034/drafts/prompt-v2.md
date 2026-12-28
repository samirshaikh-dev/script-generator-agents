# Stage 2 (Revised v2): Improved Production Prompt — VID-2026-0034

> **Revision v2:** Synced with live `reel-styling.md` (*"Realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, same character faces and clothes in every scene, no text on screen."*) and added explicit `ad-detail.jpg` layout-reference-only note per QA review.

## `improved_prompt`

```json
{
  "intent_anchor": "**\"Naye Saal Se Pehle Ye Galti Mat Karna!\"**\n30 seconds, post on 29 December\n\n| Time | Visual | Dialogue |\n|---|---|---|\n| **0-7s** | Ramesh camera ki taraf haath dikhata hai. Peeche khaali dukaan aur 29 December ka calendar. | **Ramesh:** \"Ruko! Naye saal se pehle ye galti mat karna! Sirf 2 din baaki, aur offer kisi ko pata hi nahi!\" |\n| **7-16s** | Padosi QR poster dikhata hai. Ramesh scan karke app install karta hai aur ad banata hai. | **Padosi:** \"milday download karo, apna offer daalo.\"<br>**Ramesh:** \"Isse customer aayenge?\"<br>**Padosi:** \"Aas-paas ke log offer dekhenge.\"<br>**Ramesh:** \"Chalo, milday pe ad daalta hoon.\" |\n| **16-23s** | Customer phone par ad dekhta hai, directions tap karke dukaan pahunchta hai. | **Customer:** \"Bhaiya, milday pe aapka offer dekha! Raasta bhi wahin se mil gaya.\" |\n| **23-30s** | Dukaan mein customers. Ramesh packing karte hue camera ki taraf dekhta hai. | **Ramesh:** \"2 din baaki hain, aap bhi milday pe aa jao! Apna New Year offer aaj hi daalo!\" |\n\n**End:** apni download clip jodein.\n\n**On-screen text**\n- **0-3s:** \"Dukaandaar, ye galti mat karna! ⚠️\"\n- **16-23s:** \"Offer dekho, seedha dukaan pahuncho 📍\"\n- **23-30s:** \"Sirf 2 Din Baaki! ⏳\"\n\n**Caption:** \"Naya saal sirf 2 din door! Apna offer milday pe daalo aur aas-paas ke customers tak pahuncho. #NewYearOffer #meelTe #LocalDukaan\"",
  "concept": "On 29 December, two days before New Year, shopkeeper Ramesh stands inside his quiet small Indian shop in a Gujarat town market with New Year decorations and festive gift packs ready — until his neighbour shows him a meelTe QR poster, Ramesh installs meelTe and posts his New Year offer, a nearby shopper sees it and taps Directions straight to the shop, and Ramesh ends the evening smiling and packing orders.",
  "goal": "meelTe app promotion & local-shop participation (awareness + action): inspire local shopkeepers to share their New Year offers on meelTe and nearby shoppers to discover them.",
  "audience": "Local Indian shopkeepers (neighbourhood store owners preparing New Year offers) and nearby shoppers seeking local year-end deals.",
  "tone": "Warm, conversational, relatable Hinglish — neighbour-to-neighbour, honest, confident without corporate hype or fear-based selling.",
  "key_message": "Naye saal se pehle apna New Year offer meelTe pe daalo, taaki aas-paas ke log offer dekh sakein aur seedha dukaan tak pahunch sakein.",
  "production": {
    "duration_seconds": 35,
    "end_clip_note": "35s script + 5s end clip (added in post)",
    "platform": "short-form vertical (9:16 — Instagram Reels / YouTube Shorts)",
    "language": "Hinglish",
    "posting_date": "29 December",
    "visual_style": "Realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, same character faces and clothes in every scene, no text on screen (reel-styling.md).",
    "setting": "Small Indian general/kirana store in a Gujarat town market, decorated with subtle New Year bunting and warm fairy lights, neat shelves with winter festive gift/dry-fruit packs, and a wall calendar showing '29 DEC'.",
    "characters": [
      "Ramesh (local shopkeeper, early 40s, warm relatable expression, off-white collared shirt under dark charcoal sweater vest)",
      "Vijay / Padosi (friendly neighbouring shopkeeper, mid-30s, muted lavender-grey casual jacket, holding a clean printed QR poster)",
      "Customer (young local shopper, late 20s, casual dark charcoal winter hoodie, carrying smartphone)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-10s",
      "what_we_see": "Hook (0-3s): Ramesh at an empty counter, wall calendar showing '29 DEC', winter gift packs and New Year decorations. (3-10s): Padosi Vijay steps in holding a QR poster; Ramesh scans the QR code on his phone and taps Install.",
      "beat_intent": "Land a <=6-word Hinglish hook within 0-3s capturing the quiet-shop New Year worry; introduce the neighbour and solve the install gap.",
      "key_facts_to_land": ["29 December / 2 days left", "Offer unknown locally", "First 'meelTe' mention before 10s", "QR scan / download instruction"],
      "phone_screen": "QR scanner -> Play Store / App Store install screen -> mobile-ui-refernce-asset/icon_meelte.png"
    },
    {
      "time": "10-20s",
      "what_we_see": "Ramesh taps the meelTe icon, posts his New Year offer (calendar dates: 29 Dec–31 Dec, no clock times). Real app UI layout holds cleanly for >=3s on screen with no dialogue over key UI fields/numbers.",
      "beat_intent": "Show Ramesh opening meelTe and setting up his New Year offer card using real app UI layout references. Keep >=3s clean hold on the card so viewers actually read it.",
      "key_facts_to_land": ["Tap meelTe icon", "Create Advertisement form with calendar dates", ">=3s clean hold with silence over key UI details"],
      "phone_screen": "Layout references: mobile-ui-refernce-asset/home-screen.jpg -> ad-creaation-1.jpg -> ad-creaation-2.jpg -> ad-detail.jpg (layout ref only; post-composite live listing or Ramesh 'Representative offer' for 29–31 Dec, omit unused heart/comment badges)"
    },
    {
      "time": "20-30s",
      "what_we_see": "Nearby Customer looks at the offer card on their phone, taps the purple 'Directions >' button, walks up to Ramesh's counter, and exchanges a warm smile while Ramesh hands over a gift pack.",
      "beat_intent": "Pay off the 'Directions' UI element, show a natural customer-shopkeeper exchange, and confirm discovery without promising guaranteed footfall.",
      "key_facts_to_land": ["Customer saw offer on meelTe", "Tapped Directions to reach shop", "Natural exchange at counter"],
      "phone_screen": "mobile-ui-refernce-asset/ad-detail.jpg (layout ref only — purple Directions > button highlighted; post-composite matching Ramesh listing)"
    },
    {
      "time": "30-35s",
      "what_we_see": "Shop feels warm and lively with 2 shoppers browsing; Ramesh packs a neat festive gift pack, looks up with genuine relief and a confident smile. Hard cut at 35s to post-added 5s end clip.",
      "beat_intent": "Emotional payoff resolving the quiet-shop worry from 0-3s. <=8 spoken words or reaction shot only. NO viewer-aimed closing download CTA.",
      "key_facts_to_land": ["Emotional relief/trust", "<=8 words", "No closing download VO / no end-card row"],
      "phone_screen": "None"
    }
  ],
  "added_specifications": [
    {
      "detail": "Applied live reel-styling.md: realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, consistent faces/clothes, NO text on screen inside AI prompts.",
      "reason": "Mandatory reel-styling.md compliance (on-screen text moved strictly to post-production notes)."
    },
    {
      "detail": "Flagged ad-detail.jpg as UI layout reference only (actual screenshot shows I - FAB footwear/bag/belt, 40% discount, heart/comment badges).",
      "reason": "v3 shop-name match & Clip UI payoff hard-fail rules."
    },
    {
      "detail": "Duration updated from 30s draft to 35s script (4 beats) + 5s post-added end clip; 'milday' corrected to 'meelTe' (pronounced 'milte' / Hindi 'मिलते'); closing download VO removed from 30-35s beat.",
      "reason": "Mandatory v3 meelTe app promotion override & brand/meelte-brand.json."
    },
    {
      "detail": "Core hashtags added (#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness) alongside #NewYearOffer; no city hashtags added since the user brief did not target a specific city.",
      "reason": "pipeline.md non-negotiable #9 (city tags only for targeted cities)."
    }
  ],
  "claims_to_verify": [
    "Live app listing & merchant consent if filming a real New Year offer card instead of a 'Representative offer' overlay.",
    "Actual meelTe Play Store / App Store QR code poster for the scan-to-install shot.",
    "Do not claim guaranteed customer footfall or sales — frame as nearby discovery ('aas-paas ke log dekh sakte hain') and Directions access."
  ]
}
```

## `improved_prompt_text`

Create a **35-second + 5s post-added end clip** vertical (9:16) Hinglish promo script for **meelTe** (pronounced `"milte"` / Hindi `"मिलते"`, never `"milday"`), scheduled for **29 December**. Visuals follow `reel-styling.md` strictly: **realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, same character faces and clothes in every scene, NO text on screen inside AI-generated clips** (all text overlays are added in post-production).

- **0–10s:** Hook (`<= 6 words`, lands in `0–3s`) with Ramesh inside his quiet store beside a `29 DEC` wall calendar, New Year decorations, and winter festive gift packs. Padosi Vijay steps in with a QR poster, tells him to download meelTe (first `meelTe` mention before 10s), and Ramesh scans to install.
- **10–20s:** Ramesh taps the meelTe icon and opens the `Create Advertisement` flow (`29 Dec–31 Dec`, calendar dates only — no clock times), with a **>=3s clean hold** on the offer card (`ad-detail.jpg` used as UI layout reference only; post-composite a live listing or Ramesh's `"Representative offer"` with no invented discount and unused heart/comment badges omitted).
- **20–30s:** A nearby Customer checks the offer card, taps the purple `Directions >` button, walks into Ramesh's store, and completes a warm counter exchange picking up a gift pack.
- **30–35s:** Quiet-shop worry resolved into genuine relief and pride; Ramesh packs an order and smiles as shoppers browse (`<= 8` spoken words). Music ends cleanly at 35s with one short sting and a **hard cut** to the post-added 5s download end clip.
- **Pacing:** 50–60 total body dialogue words, max `2.0 w/s` per beat (verified with `tools/check_script.py --strict`), `meelTe` spoken 3–4 times in body dialogue.
