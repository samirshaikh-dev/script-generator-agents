# Research Summary — `VID-2026-0037`

## 1. `research_summary` (JSON Contract)

```json
{
  "original_input": "note : do not change dialogue or length \n\nScene 1 – Attention-grabbing hook (0–7 sec)\nThe shopkeeper is busy decorating his shop for the New Year.\n\nCustomer: Bhaiya! Kal New Year hai, saari taiyaari ho gayi?\n\nShopkeeper: Haan bhai! Decoration, naya stock, special discounts... sab ready hai!\n\nCustomer: Aur meelTe par offer post kiya?\n\nShopkeeper looks confused. Funny sound effect.\n\nShopkeeper: Arre! Woh toh bhool hi gaya!\nScene 2 – Introduce the solution (7–18 sec)\nCustomer: Kya bhaiya! Itne achhe offers rakhe hain, lekin aas-paas ke customers ko pata kaise chalega?\n\nCustomer: Abhi meelTe app kholo, apne products ki photos daalo, offer details add karo aur advertisement publish kar do!\n\nShow the actual meelTe advertisement creation screen.\nScene 3 – Promote events (18–28 sec)\nShopkeeper: Achha! Aur agar kisi ko New Year party ya celebration organize karna ho toh?\n\nCustomer: Uske liye bhi meelTe hai! New Year party, music night ya koi special celebration — apna event create karo aur aas-paas ke logon tak pahunchao!\n\nShow the actual event creation screen.\nScene 4 – New Year punchline (28–38 sec)\nShopkeeper: Matlab naye saal ki taiyaari sirf dukaan mein nahi, meelTe par bhi honi chahiye!\n\nCustomer: Bilkul bhaiya! Calendar badalne ka wait mat karo, business badhane ki shuruaat aaj se karo!\nScene 5 – Call to action (38–45 sec)\nBoth characters smile and look towards the camera.\n\nVoiceover:\n\n\"Kal se naya saal, aaj se naye mauke! Apne offers aur events abhi post karein meelTe par. Download meelTe today!\"\n\nDisplay the meelTe logo, fireworks, App Store and Google Play badges.",
  "observed_facts": [
    "Explicit user lock: 'do not change dialogue or length' — verbatim 5-scene script, 45 seconds total (0-7s, 7-18s, 18-28s, 28-38s, 38-45s).",
    "Two on-screen characters: Shopkeeper (decorating shop for New Year) and Customer (regular neighbourhood shopper/friend).",
    "Setting: Local Indian shop decorated for New Year ('Kal New Year hai', 'naya stock', 'special discounts').",
    "Required real UI screens: meelTe Create Advertisement screen (Scene 2) and Create Event screen (Scene 3), both present in mobile-ui-refernce-asset/.",
    "Required end card (Scene 5, 38-45s): both characters smiling at camera, verbatim VO, meelTe logo, fireworks, App Store and Google Play badges.",
    "Brand name spelled 'meelTe' consistently in user input; 6 spoken occurrences total (4 in body Scenes 1-4, 2 in Scene 5 VO).",
    "No specific city, price, discount percentage, reward coin value, voucher partner, or shop name is supplied."
  ],
  "goal": "Create awareness & drive participation (meelTe app promotion: show local shopkeepers and event organizers how to post New Year offers via Create Advertisement and celebrations via Create Event on meelTe).",
  "audience": "Local neighbourhood shopkeepers, small retail owners, and local New Year event/celebration organizers across India preparing for New Year's Eve (31 Dec 2026 -> 1 Jan 2027).",
  "tone": "Warm, playful, energetic Hinglish banter between a regular customer and a local shopkeeper; upbeat festive New Year mood without corporate or fear-based selling.",
  "key_message": "Preparing the shop for New Year is only half the job — post your offers and New Year celebrations on meelTe so nearby people can actually find them.",
  "missing_details": [
    {
      "field": "duration",
      "status": "assumed",
      "value": "45s total (5 scenes: 0-7s, 7-18s, 18-28s, 28-38s, 38-45s) — user-locked override",
      "reason": "User explicitly instructed 'do not change dialogue or length', overriding the v3 35s + 5s post-added end clip default."
    },
    {
      "field": "platform",
      "status": "assumed",
      "value": "Instagram Reels / YouTube Shorts (9:16 vertical)",
      "reason": "Standard short-form vertical promo format across repo references."
    },
    {
      "field": "visual_style",
      "status": "assumed",
      "value": "minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling (reel-styling.md)",
      "reason": "Overrides brand/meelte-brand.json default 2D flat vector treatment per pipeline AI prompt styling rule."
    },
    {
      "field": "posting_date",
      "status": "assumed",
      "value": "Thursday, 31 December 2026 (recommended posting date)",
      "reason": "Current local date is 30 Dec 2026, while dialogue says 'Kal New Year hai' and 'Kal se naya saal', which matches 31 Dec 2026 accurately."
    },
    {
      "field": "city_location",
      "status": "assumed",
      "value": "Pan-India / city-agnostic (core hashtags only, no city tags)",
      "reason": "No target city supplied in brief; pipeline prohibits adding city hashtags without targeting."
    },
    {
      "field": "shop_type",
      "status": "assumed",
      "value": "Unbranded neighbourhood festive/general retail shop",
      "reason": "User said 'his shop' with 'decoration, naya stock, special discounts'; unbranded avoids shop-name web/Maps collision."
    },
    {
      "field": "discount_details",
      "status": "needs_user_input",
      "value": null,
      "reason": "Dialogue says 'special discounts' without a specific percentage or ₹ value; visuals, overlays, and caption must NOT invent any price or discount figure."
    },
    {
      "field": "official_logo_lockup",
      "status": "needs_user_input",
      "value": null,
      "reason": "brand/assets/logo/ does not exist; only mobile-ui-refernce-asset/icon_meelte.png (icon mark) is available. Scene 5 end card reserves wordmark zone marked 'approved horizontal logo lockup pending'."
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "naya stock", "decoration", "festive display", "special discounts"],
    "relationship_dynamic": "Friendly regular customer dropping by a neighbourhood shopkeeper's counter during New Year's Eve prep — playful, helpful, peer-like warmth.",
    "owner_objection": "He got so absorbed in physical shop prep (decoration, new stock, discounts) that he forgot to post online on meelTe — then immediately wonders whether events/parties also work on the app."
  },
  "reference_sources": [
    "refernces/test Script.md",
    "refernces/Videos Scripts.md",
    "refernces/shop-personas.json",
    "refernces/used-lines.json",
    "brand/meelte-brand.json",
    "reel-styling.md",
    "mobile-ui-refernce-asset/ad-creaation-1.jpg",
    "mobile-ui-refernce-asset/ad-creaation-2.jpg",
    "mobile-ui-refernce-asset/event-creaation-1.jpg",
    "mobile-ui-refernce-asset/event-creaation-2.jpg",
    "mobile-ui-refernce-asset/icon_meelte.png",
    "mobile-ui-refernce-asset/splash-screen.jpg",
    "mobile-ui-refernce-asset/home-screen.jpg",
    "mobile-ui-refernce-asset/event.jpg"
  ],
  "claims_to_verify": [
    "No invented discount percentages, prices, or offer dates (dialogue says 'special discounts' generically).",
    "Confirm current live-app self-serve publishing flow for merchants ('advertisement publish kar do' / 'event create karo') vs. onboarding terms (pipeline notes 'no self-serve shop onboarding' — verify already-onboarded merchant vs. new shop).",
    "Confirm live app Event creation screen note: event-creaation-2.jpg currently displays 'Upload Advertisement Image' placeholder text under 'Event Cover Image * (Max 1)' — keep accurate or mask/crop in post if app UI updates.",
    "Confirm official horizontal meelTe logo lockup + App Store / Google Play official badge assets for Scene 5 post-production end card.",
    "Recommended posting date: 31 December 2026 so 'Kal New Year hai' / 'Kal se naya saal' aligns with 1 January 2027."
  ],
  "intent_preserved": true
}
```

## 2. `research_summary_text`

This is a **45-second, 5-scene locked-dialogue meelTe New Year promo** where a regular **Customer** catches a local **Shopkeeper** decorating his shop for New Year and reminds him to post his offers (`Create Advertisement`) and any New Year celebrations (`Create Event`) on **meelTe**. Because the user explicitly instructed **"do not change dialogue or length"**, every spoken line and the exact `0-7s / 7-18s / 18-28s / 28-38s / 38-45s` structure (including Scene 5 CTA VO) are preserved verbatim as an explicit user override over the v3 `35s + 5s` default. Matching real app screenshots exist in `mobile-ui-refernce-asset/` (`ad-creaation-1.jpg`, `ad-creaation-2.jpg`, `event-creaation-1.jpg`, `event-creaation-2.jpg`, `home-screen.jpg`, `event.jpg`, `icon_meelte.png`, `splash-screen.jpg`). No price, discount number, or city is invented; the best posting date is **Thursday, 31 December 2026** so *"Kal New Year hai"* hits on time. *(Improved prompt and final script do not exist yet at this stage.)*
