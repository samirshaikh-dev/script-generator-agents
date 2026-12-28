# Stage 1: Research Summary — VID-2026-0034

## `research_summary`

```json
{
  "original_input": "**\"Naye Saal Se Pehle Ye Galti Mat Karna!\"**\n30 seconds, post on 29 December\n\n| Time | Visual | Dialogue |\n|---|---|---|\n| **0-7s** | Ramesh camera ki taraf haath dikhata hai. Peeche khaali dukaan aur 29 December ka calendar. | **Ramesh:** \"Ruko! Naye saal se pehle ye galti mat karna! Sirf 2 din baaki, aur offer kisi ko pata hi nahi!\" |\n| **7-16s** | Padosi QR poster dikhata hai. Ramesh scan karke app install karta hai aur ad banata hai. | **Padosi:** \"milday download karo, apna offer daalo.\"<br>**Ramesh:** \"Isse customer aayenge?\"<br>**Padosi:** \"Aas-paas ke log offer dekhenge.\"<br>**Ramesh:** \"Chalo, milday pe ad daalta hoon.\" |\n| **16-23s** | Customer phone par ad dekhta hai, directions tap karke dukaan pahunchta hai. | **Customer:** \"Bhaiya, milday pe aapka offer dekha! Raasta bhi wahin se mil gaya.\" |\n| **23-30s** | Dukaan mein customers. Ramesh packing karte hue camera ki taraf dekhta hai. | **Ramesh:** \"2 din baaki hain, aap bhi milday pe aa jao! Apna New Year offer aaj hi daalo!\" |\n\n**End:** apni download clip jodein.\n\n**On-screen text**\n- **0-3s:** \"Dukaandaar, ye galti mat karna! ⚠️\"\n- **16-23s:** \"Offer dekho, seedha dukaan pahuncho 📍\"\n- **23-30s:** \"Sirf 2 Din Baaki! ⏳\"\n\n**Caption:** \"Naya saal sirf 2 din door! Apna offer milday pe daalo aur aas-paas ke customers tak pahuncho. #NewYearOffer #meelTe #LocalDukaan\"",
  "observed_facts": [
    "Working title: 'Naye Saal Se Pehle Ye Galti Mat Karna!'",
    "Requested posting date: 29 December (2 days before New Year — calendar dates 29–31 December, seasonal winter / year-end context).",
    "User drafted 30s script with 4 beats plus a post-added download end clip ('End: apni download clip jodein').",
    "Characters: Ramesh (local shopkeeper), Padosi (neighbouring shopkeeper/friend with QR poster), Customer (nearby shopper using Directions button).",
    "Setting: Local Indian general/kirana/gift shop with a 29 December calendar visible in the background.",
    "User wrote phonetic misspelling 'milday' in dialogue and caption; brand spelling must be 'meelTe' (pronounced 'milte' / Hindi 'मिलते').",
    "Core journey: empty shop before New Year -> neighbour shares QR poster -> Ramesh scans QR, installs meelTe, posts New Year offer -> customer sees ad on meelTe, taps Directions, walks in -> shop feels lively and Ramesh feels relieved/proud.",
    "No specific price, discount percentage, product SKU, or reward value was supplied by the user."
  ],
  "goal": "Drive participation & app awareness (meelTe app promotion through a relatable local-shop New Year story): encourage local shopkeepers to post their year-end/New Year offers on meelTe and nearby shoppers to discover them.",
  "audience": "Local Indian shopkeepers (especially small neighbourhood store owners preparing year-end/New Year offers) and nearby shoppers looking for local year-end deals.",
  "tone": "Warm, urgent-yet-friendly, relatable Hinglish — speaking owner-to-owner without corporate jargon or fear-based pressure.",
  "key_message": "Naye saal se pehle apna local offer meelTe pe daalo, taaki aas-paas ke log usse dekh sakein aur seedha dukaan tak pahunch sakein.",
  "missing_details": [
    {
      "field": "duration",
      "status": "assumed",
      "value": "35s script + 5s end clip (added in post)",
      "reason": "v3 meelTe app promotion override replaces 30s draft with 35s 4-beat structure (0-10s, 10-20s, 20-30s, 30-35s) plus fixed 5s post-added end clip."
    },
    {
      "field": "brand_spelling_and_pronunciation",
      "status": "assumed",
      "value": "meelTe (pronounced 'milte' / Hindi 'मिलते', soft 'त' sound — NOT 'milday')",
      "reason": "brand/meelte-brand.json name_rules and pipeline.md v3 override."
    },
    {
      "field": "shop_category",
      "status": "assumed",
      "value": "Neighbourhood kirana / general store with year-end festive dry-fruit/gift packs (winter & New Year season-appropriate)",
      "reason": "User says 'dukaan' and 'packing karte hue'; festive gift/dry-fruit/snack packs fit 29 December New Year season."
    },
    {
      "field": "city_location",
      "status": "assumed",
      "value": "Not targeted to a single city (omit city hashtags)",
      "reason": "User did not specify a target city; v3 rule states add city tags only for targeted cities."
    },
    {
      "field": "offer_details",
      "status": "assumed",
      "value": "Generic 'New Year Offer' (no invented price or % discount); labelled 'Representative offer' on mock card if shown",
      "reason": "No price or discount supplied; pipeline non-negotiable #2 forbids inventing offer numbers."
    },
    {
      "field": "real_app_ui_assets",
      "status": "assumed",
      "value": "Real screenshots available in mobile-ui-refernce-asset/: icon_meelte.png, home-screen.jpg, ad-creaation-1.jpg, ad-creaation-2.jpg, ad-detail.jpg",
      "reason": "Verified on disk; ad-detail.jpg includes the real 'Directions >' button referenced in the user's draft."
    },
    {
      "field": "live_shop_and_offer_verification",
      "status": "needs_user_input",
      "value": null,
      "reason": "Before filming/publishing with a real app recording, confirm whether Ramesh's New Year offer is a live listing (with merchant permission) or composite a clearly labelled 'Representative offer' card."
    },
    {
      "field": "qr_poster_url_or_asset",
      "status": "needs_user_input",
      "value": null,
      "reason": "Confirm actual meelTe QR download poster asset to hold in the neighbour's hand during filming/post-edit."
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "gift pack", "festive shelf", "gali landmark", "packing tape"],
    "relationship_dynamic": "Two neighbouring shopkeepers on friendly chai-break terms; neighbour shares practical advice without lecturing.",
    "owner_objection": "Mere offer se sach mein aas-paas ke log aayenge? (Skeptical whether posting an offer digitally helps a small neighbourhood shop.)"
  },
  "reference_sources": [
    "brand/meelte-brand.json",
    "pipeline.md",
    "reel-styling.md",
    "refernces/test Script.md",
    "refernces/shop-personas.json",
    "refernces/used-lines.json",
    "mobile-ui-refernce-asset/home-screen.jpg",
    "mobile-ui-refernce-asset/ad-creaation-1.jpg",
    "mobile-ui-refernce-asset/ad-creaation-2.jpg",
    "mobile-ui-refernce-asset/ad-detail.jpg"
  ],
  "claims_to_verify": [
    "Live app listing & merchant consent if filming a real New Year offer card instead of a 'Representative offer' overlay.",
    "Actual meelTe Play Store / App Store QR code poster for the scan-to-install shot.",
    "Do not claim guaranteed customer footfall or sales — frame as nearby discovery ('aas-paas ke log dekh sakte hain') and Directions access."
  ],
  "intent_preserved": true
}
```

## `research_summary_text`

- **Goal:** meelTe app promotion & local-shop participation story for 29 December (New Year year-end timing).
- **Audience:** Local Indian shopkeepers preparing New Year offers + nearby shoppers.
- **Tone:** Warm, plain-spoken Hinglish — neighbour-to-neighbour, practical, no corporate pitch or fear-mongering.
- **Key message:** Before New Year arrives, put your local offer on meelTe so nearby shoppers can discover it and tap Directions straight to your shop.
- **Key adjustments from draft:** `"milday"` corrected to **`meelTe`** (pronounced `"milte"` / Hindi `"मिलते"`); expanded from 30s draft to **v3 35s 4-beat structure + 5s post-added end clip**; no invented discounts/prices; no footfall guarantees; no clock-time countdowns (calendar dates 29–31 December only).
- **Claims to verify:** Live offer listing / `"Representative offer"` label, and real QR poster asset.
- **Status:** Stage 1 complete — improved prompt and final script come next.
