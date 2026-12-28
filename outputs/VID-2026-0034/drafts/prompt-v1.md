# Stage 2: Improved Production Prompt — VID-2026-0034

## `improved_prompt`

```json
{
  "intent_anchor": "**\"Naye Saal Se Pehle Ye Galti Mat Karna!\"**\n30 seconds, post on 29 December\n\n| Time | Visual | Dialogue |\n|---|---|---|\n| **0-7s** | Ramesh camera ki taraf haath dikhata hai. Peeche khaali dukaan aur 29 December ka calendar. | **Ramesh:** \"Ruko! Naye saal se pehle ye galti mat karna! Sirf 2 din baaki, aur offer kisi ko pata hi nahi!\" |\n| **7-16s** | Padosi QR poster dikhata hai. Ramesh scan karke app install karta hai aur ad banata hai. | **Padosi:** \"milday download karo, apna offer daalo.\"<br>**Ramesh:** \"Isse customer aayenge?\"<br>**Padosi:** \"Aas-paas ke log offer dekhenge.\"<br>**Ramesh:** \"Chalo, milday pe ad daalta hoon.\" |\n| **16-23s** | Customer phone par ad dekhta hai, directions tap karke dukaan pahunchta hai. | **Customer:** \"Bhaiya, milday pe aapka offer dekha! Raasta bhi wahin se mil gaya.\" |\n| **23-30s** | Dukaan mein customers. Ramesh packing karte hue camera ki taraf dekhta hai. | **Ramesh:** \"2 din baaki hain, aap bhi milday pe aa jao! Apna New Year offer aaj hi daalo!\" |\n\n**End:** apni download clip jodein.\n\n**On-screen text**\n- **0-3s:** \"Dukaandaar, ye galti mat karna! ⚠️\"\n- **16-23s:** \"Offer dekho, seedha dukaan pahuncho 📍\"\n- **23-30s:** \"Sirf 2 Din Baaki! ⏳\"\n\n**Caption:** \"Naya saal sirf 2 din door! Apna offer milday pe daalo aur aas-paas ke customers tak pahuncho. #NewYearOffer #meelTe #LocalDukaan\"",
  "concept": "On 29 December, two days before New Year, shopkeeper Ramesh stares at his quiet shop with festive gift packs ready — until his neighbour shows him a meelTe QR poster, Ramesh installs meelTe and posts his New Year offer, a nearby shopper sees it and taps Directions straight to the shop, and Ramesh ends the year smiling and packing orders.",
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
    "setting": "Neighbourhood Indian general/kirana store decorated with neat shelves, festive New Year gift/dry-fruit packs (winter/year-end season-appropriate), and a wall calendar showing '29 December'.",
    "characters": [
      "Ramesh (local shopkeeper, early 40s, warm relatable expression, casual collared shirt)",
      "Vijay / Padosi (friendly neighbouring shopkeeper, mid-30s, holding a meelTe QR download poster)",
      "Customer (young local shopper, late 20s, casual winter jacket/hoodie, carrying smartphone)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-10s",
      "what_we_see": "Hook (0-3s): Ramesh at an empty counter, wall calendar showing '29 DEC', winter gift packs stacked neatly. (3-10s): Padosi Vijay steps in holding a meelTe QR poster; Ramesh scans the QR code on his phone and taps Install.",
      "beat_intent": "Land a <=6-word Hinglish hook within 0-3s capturing the quiet-shop New Year worry; introduce the neighbour and solve the install gap by showing/saying how Ramesh gets meelTe (QR scan + download).",
      "key_facts_to_land": ["29 December / 2 days left", "Offer unknown locally", "First 'meelTe' mention before 10s", "QR scan / download instruction"],
      "phone_screen": "QR scanner -> Play Store / App Store install screen -> mobile-ui-refernce-asset/icon_meelte.png"
    },
    {
      "time": "10-20s",
      "what_we_see": "Ramesh taps the meelTe icon, posts his New Year offer (calendar dates: 29 Dec–31 Dec, no clock times). Real app UI holds cleanly for >=3s on screen with no dialogue over key UI fields/numbers.",
      "beat_intent": "Show Ramesh opening meelTe and setting up his New Year offer card using real app screenshots. Keep >=3s clean hold on the real app card so viewers actually read it.",
      "key_facts_to_land": ["Tap meelTe icon", "Create Advertisement form with calendar dates", ">=3s clean hold with silence over key UI details"],
      "phone_screen": "mobile-ui-refernce-asset/home-screen.jpg -> mobile-ui-refernce-asset/ad-creaation-1.jpg -> mobile-ui-refernce-asset/ad-creaation-2.jpg -> mobile-ui-refernce-asset/ad-detail.jpg (labelled 'Representative offer')"
    },
    {
      "time": "20-30s",
      "what_we_see": "Nearby Customer looks at the offer card on their phone, taps the purple 'Directions >' button, walks up to Ramesh's counter, and exchanges a warm smile while Ramesh hands over a gift pack.",
      "beat_intent": "Pay off the 'Directions' UI element from the real ad-detail screen, show a natural customer-shopkeeper exchange, and confirm the offer discovery without promising guaranteed footfall.",
      "key_facts_to_land": ["Customer saw offer on meelTe", "Tapped Directions to reach shop", "Natural exchange at counter"],
      "phone_screen": "mobile-ui-refernce-asset/ad-detail.jpg (Directions > button highlighted)"
    },
    {
      "time": "30-35s",
      "what_we_see": "Shop now feels warm and lively with 2 shoppers browsing; Ramesh packs a neat festive gift pack, looks up with genuine relief and a confident smile. Hard cut at 35s to the post-added 5s end clip.",
      "beat_intent": "Emotional payoff resolving the quiet-shop worry from 0-3s (relief, pride, readiness for New Year). <=8 spoken words or reaction shot only. NO viewer-aimed closing download CTA.",
      "key_facts_to_land": ["Emotional relief/trust", "<=8 words", "No closing download VO / no end-card row"],
      "phone_screen": "None"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "gift pack", "festive shelf", "gali landmark", "packing tape"],
    "relationship_dynamic": "Neighbour-to-neighbour camaraderie between Ramesh and Vijay (Padosi); warm welcome between Ramesh and Customer.",
    "owner_objection": "Mere offer se sach mein aas-paas ke log aayenge?"
  },
  "transitions": [
    "0-10s: Snap push-in on calendar/Ramesh -> whip pan to Padosi entering with QR poster",
    "10-20s: Match cut from phone QR scan to real meelTe screen recording (clean >=3s hold)",
    "20-30s: Cut on 'Directions >' button tap -> smooth follow into the shop counter",
    "30-35s: Warm cut to Ramesh smiling & packing -> hard cut at 35s to post-added 5s end clip (no dissolve)"
  ],
  "music": "Minimal warm lo-fi acoustic beat with light rhythmic snap; ducks under dialogue, pauses slightly during the 3s clean UI hold, ends cleanly at 35s with one short sting. Hard cut to post-added 5s end clip.",
  "on_screen_text": [
    "0-3s: 29 Dec — 2 din baaki!",
    "10-20s: Representative offer (calendar dates: 29–31 Dec)",
    "20-30s: Offer dekho, Directions se pahuncho",
    "30-35s: Naya Saal, Nayee Shuruaat"
  ],
  "cta_voiceover": "None in 35s script (fixed 5s 'Download meelTe' end clip is added in post).",
  "caption": "Naya saal sirf 2 din door hai! Apna New Year offer meelTe pe daalo taaki aas-paas ke log use dekh sakein aur seedha dukaan tak pahunch sakein. Aapka shop kaunsa New Year offer la raha hai? Comments mein batao!",
  "hashtags": [
    "#meelTe",
    "#LocalDiscovery",
    "#ShopLocal",
    "#SupportLocal",
    "#LocalBusiness",
    "#NewYearOffer"
  ],
  "preserved_elements": [
    "Ramesh shopkeeper character",
    "29 December wall calendar & 2-days-before-New-Year timing",
    "Empty shop problem turning into lively shop with customers",
    "Padosi showing QR poster -> scan -> install -> post ad",
    "Customer seeing ad, tapping Directions, arriving at the shop",
    "Ramesh packing at the end with relief and pride",
    "Post-added download end clip ('End: apni download clip jodein')"
  ],
  "added_specifications": [
    {
      "detail": "Duration updated from 30s draft to 35s script (4 beats: 0-10s, 10-20s, 20-30s, 30-35s) + 5s post-added end clip.",
      "reason": "Mandatory v3 meelTe app promotion pipeline override."
    },
    {
      "detail": "Brand spelling corrected from 'milday' to 'meelTe' (pronounced 'milte' / Hindi 'मिलते').",
      "reason": "brand/meelte-brand.json name_rules & v3 pronunciation rule."
    },
    {
      "detail": "Hook shortened to <=6 words natural Hinglish (replacing 17-word draft opening).",
      "reason": "v3 hook rule (<=6 words, one consistent emotion, lands in 0-3s)."
    },
    {
      "detail": "Added explicit QR scan -> Install -> tap meelTe icon sequence and >=3s clean UI hold in 10-20s.",
      "reason": "v3 install-gap hard fail rule & clean-hold rule."
    },
    {
      "detail": "Removed viewer-aimed closing download CTA ('aap bhi milday pe aa jao') from 30-35s beat; replaced with <=8-word emotional payoff.",
      "reason": "v3 rule: no closing download VO in 35s script (5s end clip added in post); final beat resolves hook emotionally."
    },
    {
      "detail": "Added mandatory core hashtags (#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness) alongside #NewYearOffer; omitted city tags.",
      "reason": "brand/meelte-brand.json & pipeline non-negotiable #9 (city tags only for targeted cities)."
    },
    {
      "detail": "Added 3 × 10s Google Gemini / Veo AI video prompts styled per reel-styling.md (minimalist, high-contrast 3D anime/manhwa aesthetic) with real mobile UI screenshot attachments.",
      "reason": "v3 visual-direction override & reel-styling.md rule."
    },
    {
      "detail": "Dropped fear-based phrasing ('ye galti mat karna!') in main script hook in favor of relatable curiosity/worry; preserved original phrasing in intent_anchor & alternate angle notes.",
      "reason": "brand/meelte-brand.json script_avoid: no urgency pressure or fear-based selling."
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

Create a **35-second + 5s post-added end clip** vertical (9:16) Hinglish promo script for **meelTe** (always pronounced `"milte"` / Hindi `"मिलते"`, never `"milday"`), scheduled for **29 December**. Styled visually in `reel-styling.md`'s *minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling*.

- **0–10s:** Hook (`<= 6 words`, lands in `0–3s`) with Ramesh inside his quiet store beside a `29 DEC` wall calendar and neat winter festive gift packs. Padosi Vijay steps in with a meelTe QR poster, tells him to download meelTe (first `meelTe` mention before 10s), and Ramesh scans to install.
- **10–20s:** Ramesh taps the meelTe icon and opens the real `Create Advertisement` flow (`29 Dec–31 Dec`, calendar dates only — no clock times), with a **>=3s clean hold** on the real app card (`Representative offer` label, no dialogue over key UI details).
- **20–30s:** A nearby Customer checks the ad on their phone, taps the purple `Directions >` button, walks into Ramesh's store, and has a warm, brief counter exchange picking up a gift pack.
- **30–35s:** Quiet-shop worry resolved into genuine relief and pride; Ramesh packs an order and smiles as shoppers browse (`<= 8` spoken words). Music ends cleanly at 35s with one short sting and a **hard cut** to the post-added 5s download end clip.
- **Pacing:** 50–60 total body dialogue words, max `2.0 w/s` per beat (verified with `tools/check_script.py --strict`), `meelTe` spoken 3–4 times in body dialogue.
- **No closing download VO, no end-card row, no AI-generated CTA/end card.**
