# Research Summary — VID-2026-0035 (`video-input-research`)

```json
{
  "request_id": "VID-2026-0035",
  "original_input": "**\"Aapka Offer Kisko Pata Hai?\"**\nDukaandaar ke liye, Question + Urgency hook, 30 seconds, post on 30 December\n\n| Time | Visual | Dialogue |\n|---|---|---|\n| **0-7s** | Ramesh apna offer board pakde khaali dukaan ke bahar. Ek aadmi bina dekhe nikal jaata hai. Padosi camera ki taraf dekhta hai. | **Padosi:** \"Aapka New Year offer kisko pata hai? Sirf 1 din baaki!\"<br>**Ramesh:** \"Bas is board ko!\" |\n| **7-16s** | Padosi QR poster dikhata hai. Ramesh scan karke app install karta hai aur ad banata hai. | **Padosi:** \"milte download karo, apna offer daalo.\"<br>**Ramesh:** \"Isse kya hoga?\"<br>**Padosi:** \"Aas-paas ke log phone pe offer dekhenge.\"<br>**Ramesh:** \"Chalo, milte pe ad daalta hoon.\" |\n| **16-23s** | Customer phone par ad dekhta hai, directions tap karke dukaan pahunchta hai. | **Customer:** \"Bhaiya, milte pe aapka offer dekha! Raasta bhi wahin se mil gaya.\" |\n| **23-30s** | Dukaan mein customers. Ramesh packing karte hue camera ki taraf dekhta hai. | **Ramesh:** \"Sirf 1 din baaki hai! Aapka offer kisko pata hai? Aaj hi milte pe daalo!\" |\n\n**End:** apni download clip jodein.\n\n**On-screen text**\n- **0-3s:** \"Aapka Offer Kisko Pata Hai? 🤔\"\n- **16-23s:** \"Offer dekho, seedha dukaan pahuncho 📍\"\n- **23-30s:** \"Sirf 1 Din Baaki! ⏳\"\n\n**Caption:** \"Aapka New Year offer kisko pata hai? Sirf 1 din baaki, aaj hi milte pe daalo! #NewYearOffer #meelTe #LocalDukaan\"",
  "observed_facts": [
    "Title: 'Aapka Offer Kisko Pata Hai?'",
    "Target viewer: Local shopkeepers ('Dukaandaar ke liye').",
    "Hook style requested: Question + Urgency.",
    "Supplied duration: 30 seconds (4 beats: 0-7s, 7-16s, 16-23s, 23-30s) + post-added download clip ('apni download clip jodein').",
    "Posting date: 30 December (1 day remaining before New Year's Eve — follow-up reel to VID-2026-0034 posted 29 December).",
    "Characters: Ramesh (shopkeeper), Padosi (neighbour holding QR poster), Customer (shopper who finds offer and uses Directions), passerby walking past without looking.",
    "Opening prop: Ramesh holds a physical offer board outside an empty shop; a passerby walks past ignoring it.",
    "App flow shown: QR poster scan -> install -> create ad -> Customer sees ad on phone -> taps Directions -> arrives at shop -> lively shop packing.",
    "Written draft spells brand 'milte' in dialogue and caption prose, while hashtag uses '#meelTe'. Brand rule requires written 'meelTe' everywhere, spoken pronunciation 'milte' (Hindi 'मिलते').",
    "Style anchor from reel-styling.md: 'Realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, same character faces and clothes in every scene, no text on screen.'"
  ],
  "goal": "Create awareness & Drive participation (openly a meelTe app promotion encouraging local shopkeepers to post their New Year offer on meelTe so nearby customers can discover it and navigate via Directions).",
  "audience": "Small local shopkeepers (dukaandaars) running neighbourhood retail/general stores who rely on physical boards and footfall, especially during year-end/New Year offers.",
  "tone": "Relatable, warm, slightly urgent year-end Hinglish — friendly neighbour-to-shopkeeper banter, owner as hero, no corporate jargon.",
  "key_message": "A physical offer board only reaches whoever stops to look; putting your New Year offer on meelTe helps nearby shoppers see it on their phone and reach your shop with Directions.",
  "missing_details": [
    {
      "field": "platform",
      "status": "assumed",
      "value": "Instagram Reels / YouTube Shorts (9:16 vertical)",
      "reason": "Standard short-form vertical reel format matching VID-2026-0034 and house workflow."
    },
    {
      "field": "language",
      "status": "assumed",
      "value": "Hinglish",
      "reason": "Matches the user's supplied dialogue, on-screen text, and caption."
    },
    {
      "field": "setting_and_style",
      "status": "assumed",
      "value": "Small Indian general store in a Gujarat town market, warm evening light, New Year decorations, 30 December wall calendar, same Ramesh/Padosi/Customer cast as VID-2026-0034",
      "reason": "Directly specified by reel-styling.md and Day-1/Day-2 series continuity with VID-2026-0034 (29 Dec -> 30 Dec)."
    },
    {
      "field": "offer_details_and_discount",
      "status": "needs_user_input",
      "value": null,
      "reason": "No specific item name, price, or discount % supplied — must not invent prices or percentages; use a clearly labelled 'Representative offer' New Year card or a live merchant-approved listing in post-production."
    },
    {
      "field": "qr_poster_asset",
      "status": "needs_user_input",
      "value": null,
      "reason": "No real meelTe QR poster image exists in mobile-ui-refernce-asset/; keep poster surface clean in AI video and composite real QR code in post."
    },
    {
      "field": "city_targeting",
      "status": "assumed",
      "value": "None (general pan-India shopkeeper reel; Gujarat town market is visual styling only)",
      "reason": "No specific target listing city was named in the input; omit city hashtags per v3 rule."
    },
    {
      "field": "mandatory_hashtags",
      "status": "assumed",
      "value": "Append #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness alongside user's #NewYearOffer #meelTe #LocalDukaan",
      "reason": "Required by pipeline.md Non-negotiable #9 and brand/meelte-brand.json."
    },
    {
      "field": "duration_vs_v3_override",
      "status": "assumed",
      "value": "Preserve user's supplied 30s script structure (0-7s, 7-16s, 16-23s, 23-30s) + post-added download clip; document v3 differences transparently",
      "reason": "Follows Day-2 series format matching VID-2026-0034_script_v2_final.md and preserves user intent anchor verbatim."
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["offer board", "counter", "festive gift pack", "packing", "shutter doorway"],
    "relationship_dynamic": "Recurring Day-2 New Year countdown pair — Ramesh (local general store owner) and Padosi (helpful neighbouring shopkeeper/friend), plus a neighbourhood Customer.",
    "owner_objection": "Believing a physical offer board outside the shop is enough, and asking what putting the offer on meelTe actually does ('Isse kya hoga?')."
  },
  "reference_sources": [
    "brand/meelte-brand.json",
    "reel-styling.md",
    "refernces/test Script.md",
    "refernces/Videos Scripts.md",
    "refernces/shop-personas.json",
    "refernces/used-lines.json",
    "mobile-ui-refernce-asset/icon_meelte.png",
    "mobile-ui-refernce-asset/home-screen.jpg",
    "mobile-ui-refernce-asset/ad-creaation-1.jpg",
    "mobile-ui-refernce-asset/ad-creaation-2.jpg",
    "mobile-ui-refernce-asset/ad-detail.jpg",
    "outputs/VID-2026-0034/final/VID-2026-0034_script_v2_final.md"
  ],
  "claims_to_verify": [
    "Real meelTe offer listing (with merchant consent) or clearly labelled 'Representative offer' card for post-production compositing over ad-detail.jpg (do NOT ship raw I - FAB / 40% discount listing).",
    "Real meelTe QR download poster asset for Padosi's prop / post-production composite.",
    "Ensure any composite New Year offer shows calendar dates only (e.g. 30 Dec - 31 Dec, valid 12:00 AM to 11:59 PM) — no clock-time countdowns inside app UI.",
    "No reward/coin/voucher claims are made in this script."
  ],
  "intent_preserved": true
}
```

## Research Summary Text (Stage Output)

- **Goal:** Awareness & participation for `meelTe` — show local shopkeepers why posting their New Year offer on `meelTe` reaches nearby shoppers beyond a physical sidewalk board.
- **Audience:** Local neighbourhood shopkeepers (*dukaandaars*) running year-end/New Year offers.
- **Tone:** Warm, relatable, conversational Hinglish with natural year-end urgency (`30 December` — Day 2 of the countdown after `VID-2026-0034`).
- **Key message:** *"Bas is board ko!"* → put your New Year offer on `meelTe` so nearby customers see it on their phone and reach your shop with `Directions`.
- **Assumed defaults:** 9:16 Reels/Shorts, Hinglish, Gujarat town market evening look from `reel-styling.md`, recurring Ramesh/Padosi/Customer cast (`30 December` calendar), no city hashtags, written brand fixed to `meelTe` (spoken `"milte"` / Hindi `"मिलते"`).
- **Claims to verify:** Supply real `meelTe` QR poster asset and a merchant-approved live New Year listing (or label the UI composite `"Representative offer"` instead of raw `I - FAB` / `40%` from `ad-detail.jpg`).
- **Stage note:** Improved prompt and final script do not exist yet at this stage.
