# Improved Prompt — VID-2026-0035 (`video-prompt-expansion`)

```json
{
  "intent_anchor": "**\"Aapka Offer Kisko Pata Hai?\"**\nDukaandaar ke liye, Question + Urgency hook, 30 seconds, post on 30 December\n\n| Time | Visual | Dialogue |\n|---|---|---|\n| **0-7s** | Ramesh apna offer board pakde khaali dukaan ke bahar. Ek aadmi bina dekhe nikal jaata hai. Padosi camera ki taraf dekhta hai. | **Padosi:** \"Aapka New Year offer kisko pata hai? Sirf 1 din baaki!\"<br>**Ramesh:** \"Bas is board ko!\" |\n| **7-16s** | Padosi QR poster dikhata hai. Ramesh scan karke app install karta hai aur ad banata hai. | **Padosi:** \"milte download karo, apna offer daalo.\"<br>**Ramesh:** \"Isse kya hoga?\"<br>**Padosi:** \"Aas-paas ke log phone pe offer dekhenge.\"<br>**Ramesh:** \"Chalo, milte pe ad daalta hoon.\" |\n| **16-23s** | Customer phone par ad dekhta hai, directions tap karke dukaan pahunchta hai. | **Customer:** \"Bhaiya, milte pe aapka offer dekha! Raasta bhi wahin se mil gaya.\" |\n| **23-30s** | Dukaan mein customers. Ramesh packing karte hue camera ki taraf dekhta hai. | **Ramesh:** \"Sirf 1 din baaki hai! Aapka offer kisko pata hai? Aaj hi milte pe daalo!\" |\n\n**End:** apni download clip jodein.\n\n**On-screen text**\n- **0-3s:** \"Aapka Offer Kisko Pata Hai? 🤔\"\n- **16-23s:** \"Offer dekho, seedha dukaan pahuncho 📍\"\n- **23-30s:** \"Sirf 1 Din Baaki! ⏳\"\n\n**Caption:** \"Aapka New Year offer kisko pata hai? Sirf 1 din baaki, aaj hi milte pe daalo! #NewYearOffer #meelTe #LocalDukaan\"",
  "concept": "On 30 December evening, a passerby ignores Ramesh's hand-held offer board outside his empty Gujarat market shop; Padosi gets him to post his New Year offer on meelTe via QR poster, a nearby Customer discovers it and navigates straight in via Directions, and Ramesh closes from his bustling counter urging shopkeepers not to miss the final day.",
  "goal": "Create awareness & Drive participation (meelTe app promotion for shopkeepers)",
  "audience": "Small local shopkeepers (dukaandaars) running year-end/New Year offers",
  "tone": "Relatable, warm, neighbourly Hinglish with gentle year-end urgency ('Sirf 1 din baaki!')",
  "key_message": "A board outside an empty shop only gets glanced past; posting your offer on meelTe helps nearby people see it on their phone and reach your shop via Directions.",
  "production": {
    "duration_seconds": 30,
    "post_added_end_clip": "apni download clip jodein (fixed Download meelTe clip added in post after 30s)",
    "platform": "Instagram Reels / YouTube Shorts (9:16 vertical)",
    "posting_date": "30 December 2026",
    "language": "Hinglish",
    "setting": "Small Indian general store in a Gujarat town market, warm evening light, New Year decorations, wall calendar reading 30 December (visual styling from reel-styling.md; same shop layout as VID-2026-0034)",
    "characters": [
      "Ramesh (lead shopkeeper, early 40s, off-white collared shirt with rolled sleeves, dark charcoal knitted sweater vest, dark grey trousers, silver wristwatch on left wrist)",
      "Padosi (neighbour, mid-30s, muted lavender-grey zip-up jacket over plain white tee, carrying printed QR poster)",
      "Customer (shopper, late 20s, dark charcoal winter pullover hoodie with thin orange accent, dark blue jeans, matte black smartphone)",
      "Passerby (background pedestrian in casual winter wear walking past Ramesh's offer board without looking)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-7s",
      "what_we_see": "Ramesh holds his physical offer board outside his quiet, fairy-lit shop doorway (30 December calendar visible inside). A passerby walks right past without glancing at it. Padosi turns to camera, then Ramesh looks wryly at his board.",
      "beat_intent": "Question + urgency hook contrasting physical sidewalk board invisibility with 1 day left to New Year.",
      "key_facts_to_land": ["New Year offer", "Sirf 1 din baaki", "Nobody knows about it except the board"],
      "phone_screen": "None"
    },
    {
      "time": "7-16s",
      "what_we_see": "Padosi holds up a printed meelTe QR poster. Ramesh scans it, installs the app, and creates his New Year offer ad inside the shop at the teak counter.",
      "beat_intent": "Establish install via QR poster, answer Ramesh's objection ('Isse kya hoga?'), and show ad creation start.",
      "key_facts_to_land": ["QR download -> install meelTe", "Nearby people see offers on phone", "Ramesh creates ad"],
      "phone_screen": "QR scanner -> install -> icon_meelte.png -> home-screen.jpg -> ad-creaation-1.jpg -> ad-creaation-2.jpg"
    },
    {
      "time": "16-23s",
      "what_we_see": "Outside in the warm evening market lane, Customer checks the offer card on their smartphone, taps the purple Directions button, and walks into Ramesh's shop.",
      "beat_intent": "Demonstrate discovery-to-visit via Directions.",
      "key_facts_to_land": ["Saw offer on meelTe", "Found route via Directions", "Arrived at shop"],
      "phone_screen": "ad-detail.jpg (layout reference ONLY — post-composite live listing or 'Representative offer' card; do not ship raw I - FAB / 40% discount)"
    },
    {
      "time": "23-30s",
      "what_we_see": "Shop interior now lively with browsing customers. Ramesh packs festive parcels happily at the counter and looks straight into the camera.",
      "beat_intent": "Emotional payoff + direct closing question/urgency call-out leading into post-added download clip.",
      "key_facts_to_land": ["Shop active with customers", "Sirf 1 din baaki", "Put your offer on meelTe today"],
      "phone_screen": "None (hard cut at 30s to post-added download clip)"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["offer board", "counter", "festive gift pack", "packing", "shutter doorway"],
    "relationship_dynamic": "Recurring Day-2 New Year countdown pair — Ramesh and Padosi, plus Customer.",
    "owner_objection": "Holding a physical board outside the shop and asking 'Isse kya hoga?'"
  },
  "transitions": [
    "0-7s -> 7-16s: Smooth pan/step inside doorway from offer board to Padosi's QR poster.",
    "7-16s -> 16-23s: Clean cut outside to market lane showing Customer looking at phone and tapping Directions.",
    "16-23s -> 23-30s: Continuous walk-in through fairy-lit doorway to lively shop interior.",
    "30s -> end clip: Hard cut with short musical sting to post-added download end clip (no dissolve)."
  ],
  "music": "Warm minimal evening groove with a subtle rhythmic tick in 0-7s, brightening gently at 16s when Customer arrives, ending cleanly at 30s with one short sting.",
  "on_screen_text": [
    "0-3s: Aapka Offer Kisko Pata Hai? 🤔 (added in post — NO text in AI video)",
    "16-23s: Offer dekho, seedha dukaan pahuncho 📍 (added in post — NO text in AI video)",
    "23-30s: Sirf 1 Din Baaki! ⏳ (added in post — NO text in AI video)"
  ],
  "cta_voiceover": "None written in script — user appends fixed download end clip after 30s ('End: apni download clip jodein.').",
  "caption": "Aapka New Year offer kisko pata hai? Sirf 1 din baaki, aaj hi meelTe pe daalo! #NewYearOffer #meelTe #LocalDukaan #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness",
  "hashtags": ["#NewYearOffer", "#meelTe", "#LocalDukaan", "#LocalDiscovery", "#ShopLocal", "#SupportLocal", "#LocalBusiness"],
  "preserved_elements": [
    "Title: 'Aapka Offer Kisko Pata Hai?'",
    "Hook angle: Question + Urgency",
    "30s duration & exact 4 beats (0-7s, 7-16s, 16-23s, 23-30s)",
    "30 December posting date ('Sirf 1 din baaki!')",
    "Offer board + ignoring passerby opening visual",
    "All user-supplied dialogue lines and speaker turns",
    "All 3 user-supplied on-screen text overlays",
    "User-supplied caption wording + #NewYearOffer #meelTe #LocalDukaan",
    "Post-added download clip instruction ('End: apni download clip jodein.')"
  ],
  "added_specifications": [
    {
      "detail": "Written brand spelling normalized from 'milte' -> 'meelTe' (spoken pronunciation locked as 'milte' / Hindi 'मिलते', soft 'त' sound).",
      "reason": "brand/meelte-brand.json and pipeline.md Non-negotiable #13."
    },
    {
      "detail": "Added 4th column 'Phone screen' referencing actual files in mobile-ui-refernce-asset/ plus ad-detail.jpg layout warning.",
      "reason": "House script format (refernces/test Script.md) and visual-direction UI lock gate."
    },
    {
      "detail": "Applied reel-styling.md (Gujarat town market, realistic cinematic style, warm evening light, New Year decorations, no text on screen) and locked same Ramesh/Padosi/Customer cast as VID-2026-0034 with wall calendar updated from 29 Dec -> 30 Dec.",
      "reason": "reel-styling.md compliance and Day-1 -> Day-2 visual continuity."
    },
    {
      "detail": "Appended mandatory brand hashtags (#LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness) alongside user tags; no city tags.",
      "reason": "pipeline.md Non-negotiable #9 and v3 city-tag rule."
    },
    {
      "detail": "Kept AI-generated offer board and QR poster blank/clean (no AI text) with post-production overlay instructions.",
      "reason": "reel-styling.md strictly specifies 'no text on screen'."
    },
    {
      "detail": "Documented v3 rule differences (30s vs 35s, pacing > 2.0 w/s, 64w vs 60w cap, closing CTA in Beat 4, duplicate lines vs VID-2026-0034) honestly in Notes & Compliance Check.",
      "reason": "Transparency without silently overriding user's Day-2 30s script format."
    }
  ],
  "claims_to_verify": [
    "Real meelTe offer listing (with merchant consent) or clearly labelled 'Representative offer' card for post-production compositing over ad-detail.jpg (do NOT ship raw I - FAB / 40% discount listing).",
    "Real meelTe QR download poster asset for Padosi's prop / post-production composite.",
    "Ensure any composite New Year offer shows calendar dates only (30 Dec - 31 Dec, valid 12:00 AM to 11:59 PM).",
    "No reward/coin/voucher claims are made."
  ]
}
```

## Improved Prompt Text (Stage Output)

> **Concept:** 30-second vertical 9:16 Hinglish Day-2 New Year countdown reel (`30 December`) in a **realistic cinematic style** inside and just outside the exact same small Indian general store in a Gujarat town market from `VID-2026-0034` (`reel-styling.md`: warm evening light, New Year decorations, natural expressions, same character faces and clothes, **no text on screen**). Calendar updated to **`30 December`**.
> - **0–7s:** Outside the fairy-lit doorway, Ramesh holds his physical offer board while a passerby walks past ignoring it. Padosi speaks directly to camera (`"Aapka New Year offer kisko pata hai? Sirf 1 din baaki!"`), Ramesh replies wryly (`"Bas is board ko!"`).
> - **7–16s:** Padosi shows a `meelTe` QR poster. Ramesh scans, installs, and creates his New Year offer ad (`icon_meelte.png` → `home-screen.jpg` → `ad-creaation-1.jpg` → `ad-creaation-2.jpg` composited in post).
> - **16–23s:** Outside in the market lane, Customer checks the offer card on their phone (`ad-detail.jpg` layout ref only — composite live listing or `"Representative offer"`), taps `Directions >`, and enters the shop.
> - **23–30s:** Lively shop interior; Ramesh packs parcels, looks to camera for the final 1-day countdown line. Hard cut at `30s` to the user's post-added download end clip.
> - **Post-production overlays (NOT in AI video):** 3 Hinglish overlays from the user input + mandatory hashtag set (`#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness`) alongside `#NewYearOffer #LocalDukaan`.
> - **Stage note:** Final script does not exist yet at this stage.
