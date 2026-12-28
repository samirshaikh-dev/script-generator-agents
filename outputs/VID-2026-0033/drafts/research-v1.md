# Research Summary — VID-2026-0033

## Stage Output: Research (`video-input-research`)

> Note: Improved prompt and final script do not exist yet at this stage.

```json
{
  "original_input": "7. \"App Se Pay Karo, Extra Bachao\"\nFormat: meelTe influencer video\nDuration: 75-85 seconds\nLanguage: Hinglish\nMood: energetic, warm and playful, like a friendly local talking to a customer.\nScene 1: Hook (0-7s)\n[Busy market, warm daylight. Influencer walks up to camera and stops. Cheerful beat.]\nInfluencer: Bill ke paise bachane hain?\n[Pause, raise eyebrows, then smile]\nToh app se pay kijiye!\nOn screen: APP SE PAY, EXTRA BACHAO!\nScene 2: Problem (7-18s)\n[Customer at a shop counter, reaching for cash.]\nInfluencer: Roz kharcha hota hai, par discount kabhi kabhi hi milta hai.\nCustomer: Haan yaar, bachat ka koi tareeka bata do.\nOn screen: ROZ KHARCHA, BACHAT KAB?\nScene 3: meelTe (18-30s)\n[Show the real app to the customer.]\nInfluencer: Hi, main [Name] hoon. Aur yeh hai meelTe! Yahan aas-paas ke local offers dekhte hain.\nOn screen: meelTe KYA HAI?\nScene 4: Second hook (30-37s)\n[Music cuts. Customer looks curious. Influencer leans in.]\nCustomer: Aur extra kitna milega?\nInfluencer: 20% off, ₹50 tak!\nOn screen: EXTRA 20% OFF (₹50 TAK)\nScene 5: How it works (37-55s)\n[Music returns. Close-ups of each step.]\nInfluencer: Pehle offer dhundiye. Directions se dukaan pahunchiye. Phir meelTe app se pay kijiye. Bas!\nOn screen: OFFER → DUKAAN → APP SE PAY\nScene 6: Win-win (55-70s)\n[Offer card, then the shopkeeper smiling at the counter]\nInfluencer: Customer ko extra bachat, aur dukaandaar ka offer saamne. Dono ka faayda!\nOn screen: CUSTOMER BHI KHUSH, DUKAANDAAR BHI\nScene 7: Call to action (70-82s)\n[Both at the counter, smiling. Warm, uplifting music.]\nInfluencer: Toh paise bachane mein der kyun? meelTe kholiye, aur agle bill pe extra bachaiye!\nCustomer: Agli baar app se hi pay karta hoon!\nOn screen: APP SE PAY, EXTRA BACHAO*\n(*small text: Terms apply)\n[Add your download end clip",
  "observed_facts": [
    "Title: \"App Se Pay Karo, Extra Bachao\"",
    "Format: meelTe influencer video featuring an Influencer [Name], a local Customer, and a Shopkeeper in a busy daylight market.",
    "Language: Hinglish; Mood: energetic, warm, and playful, like a friendly local talking to a customer.",
    "Core flow: find nearby local offer on meelTe -> reach shop using Directions -> pay via the meelTe app -> extra 20% off up to ₹50 (*Terms apply) -> win-win for customer and shopkeeper.",
    "User requested adaptation (via clarification) to the repo's v3 35s 4-beat reel + 5s post-added download end clip format.",
    "User confirmed (via clarification) to keep 'App se pay' as a new live feature (payment UI screenshot marked as pending).",
    "User confirmed (via clarification) to keep '20% off, ₹50 tak' with '*Terms apply' and flag exact T&Cs in claims_to_verify.",
    "User confirmed (via clarification) neutral city targeting (no city hashtag yet) and placeholder [Name] for the influencer."
  ],
  "goal": "Create awareness & drive participation — introduce meelTe's local offer discovery and new in-app payment flow so everyday shoppers discover nearby deals, reach the shop via Directions, and save extra at checkout.",
  "audience": "Everyday local market shoppers and neighbourhood residents who make routine daily purchases and want simple, reliable savings at nearby shops.",
  "tone": "Energetic, warm, and playful Hinglish — like a friendly local creator chatting with a neighbour at a shop counter.",
  "key_message": "Roz ke kharche pe extra bachat — meelTe pe aas-paas ka offer dhundiye, Directions se dukaan pahunchiye, aur app se pay karke 20% off (₹50 tak)* bachaiye.",
  "missing_details": [
    { "field": "duration", "status": "resolved_by_user", "value": "35s script + 5s end clip (added in post)", "reason": "User chose to adapt 75–85s draft into v3 35s 4-beat format." },
    { "field": "payment_ui_screenshot", "status": "pending", "value": "payment UI screenshot pending", "reason": "Not yet present in mobile-ui-refernce-asset/; user confirmed keeping 'App se pay' as a new live feature and marking UI screenshot pending." },
    { "field": "offer_terms", "status": "needs_verification", "value": "20% off, ₹50 tak (*Terms apply)", "reason": "Exact minimum bill, eligibility, per-user cap, and calendar validity dates must be verified against live app T&Cs before publishing." },
    { "field": "influencer_name", "status": "assumed", "value": "[Name]", "reason": "User supplied [Name] placeholder and confirmed keeping it." },
    { "field": "city_targeting", "status": "resolved_by_user", "value": "Neutral (no city tag)", "reason": "User confirmed neutral city targeting; core hashtags only." },
    { "field": "platform", "status": "assumed", "value": "Short-form vertical (9:16) — Instagram Reels / YouTube Shorts", "reason": "Standard meelTe v3 vertical reel format." }
  ],
  "scene_context": {
    "shop_category_jargon": ["bill", "cash", "counter", "offer", "discount", "Directions", "bachat"],
    "relationship_dynamic": "Friendly local creator [Name] chatting playfully with an everyday shopper reaching for cash at a busy neighbourhood shop counter, with the smiling shopkeeper behind the counter.",
    "owner_objection": "Customer objection: 'Roz kharcha hota hai, par discount kabhi kabhi hi milta hai — bachat ka koi pakka tareeka kahan hai?'"
  },
  "reference_sources": [
    "refernces/test Script.md",
    "refernces/Videos Scripts.md",
    "refernces/used-lines.json",
    "brand/meelte-brand.json",
    "reel-styling.md",
    "pipeline.md",
    "mobile-ui-refernce-asset/home-screen.jpg",
    "mobile-ui-refernce-asset/ad-detail.jpg"
  ],
  "claims_to_verify": [
    "In-app payment processing ('meelTe app se pay kijiye') — verify live production readiness, supported payment methods, and supply the real payment screen recording/screenshot to replace the pending placeholder. (Overrides historical pipeline.md note of 'no payment processing claims' per explicit user instruction.)",
    "Offer value '20% off, ₹50 tak (*Terms apply)' — verify minimum bill amount, eligible shops/categories, max redemptions per user, and exact calendar start/end dates (12:00 AM to 11:59 PM) before publishing.",
    "Live listing verification — any shop/offer card shown in the real app recording (home-screen.jpg / ad-detail.jpg) must correspond to a real live listing with merchant consent; note that sample screenshots show Bengaluru listings while the video targets a neutral city."
  ],
  "intent_preserved": true
}
```

## Research Summary Text

This is a **meelTe app promotion influencer video** titled *"App Se Pay Karo, Extra Bachao"*, originally drafted as a 75–85s 7-scene Hinglish reel and confirmed by the user to be adapted into the repo's **v3 35-second 4-beat script + 5s post-added download end clip**. The audience is everyday local market shoppers who spend daily at neighbourhood shops and miss out on regular savings. The tone is energetic, warm, and playful — a friendly local creator `[Name]` talking to a customer reaching for cash at a counter, with a smiling shopkeeper representing the local win-win. Per user confirmation, the new **`app se pay`** feature and **`20% off, ₹50 tak (*Terms apply)`** offer are retained, with the **payment UI screenshot marked pending** and full offer T&Cs flagged in `claims_to_verify`. City targeting is neutral (core hashtags only).
