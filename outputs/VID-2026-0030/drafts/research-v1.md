# Research Summary — VID-2026-0030

```json
{
  "original_input": "convert it into 30 sec script\n\n9. \"Offer Ki Date, Aapki Marzi\"\nFormat: meelTe influencer video\nDuration: 75-85 seconds\nLanguage: Hinglish\nMood: energetic, warm and playful, like a friendly local talking to a shop owner.\nScene 1: Hook (0-7s)\n[Busy market, warm daylight. Influencer walks up to camera and stops. Cheerful beat.]\nInfluencer: Offer khatam ho gaya, par log ab bhi poochh rahe?\n[Pause, raise eyebrows, then smile]\nArre, date aapke haath mein hai!\nOn screen: OFFER KI DATE, AAPKI MARZI!\nScene 2: Problem (7-18s)\n[A customer enters, pointing at an old offer poster. The shopkeeper looks awkward.]\nCustomer: Bhai, woh offer abhi chal raha hai na?\nShopkeeper: Woh toh kal khatam ho gaya.\nInfluencer: Aisa roz hota hai. Customer ka chakkar bekaar, aur dukaandaar ka bhi.\nOn screen: OFFER KHATAM, LOG AAYE\nScene 3: meelTe (18-30s)\n[Show the real app to the shopkeeper.]\nInfluencer: Hi, main [Name] hoon. Aur yeh hai meelTe! Yahan aas-paas ke log local offers dekhte hain, aur offer sirf tab dikhta hai jab woh chal raha ho.\nOn screen: meelTe KYA HAI?\nScene 4: Second hook (30-37s)\n[Music cuts. Shopkeeper looks worried. Influencer leans in.]\nShopkeeper: Toh kya baar baar offer hatana padega?\nInfluencer: Bilkul nahi!\nOn screen: KHUD HI KHATAM!\nScene 5: How it works (37-55s)\n[Music returns. Close-ups of the date picker on the phone.]\nInfluencer: Main dikhata hoon. Offer daaliye, start date chuniye, end date chuniye. Offer start date ki raat 12 baje live hoga, aur end date ki raat 11:59 pe khatam!\nOn screen: START DATE → END DATE\nScene 6: Why businesses choose it (55-70s)\n[Live offer card with dates, then the Directions button]\nInfluencer: Customer ko dates, price ya discount sab saaf dikhta hai. Offer chal raha ho toh hi dikhta hai, aur Directions se seedha dukaan pahunchte hain!\nOn screen: DATE → PRICE → DIRECTIONS",
  "observed_facts": [
    "Source script is #9 'Offer Ki Date, Aapki Marzi', a 75-85s meelTe influencer video in Hinglish.",
    "User explicitly requested converting it into a 30-second script.",
    "Mood is energetic, warm, and playful, like a friendly local talking to a shop owner in a busy market.",
    "Core problem: customer asks about an expired offer poster; shopkeeper awkwardly explains it ended yesterday.",
    "Core solution: on meelTe, shopkeeper sets Start Date and End Date; offer goes live at 12:00 AM on start date and auto-ends at 11:59 PM on end date without manual removal.",
    "Customer benefits shown: dates, price/discount clearly visible, offer shown only while active, and Directions button leads straight to the shop."
  ],
  "goal": "Create awareness and build trust with local shopkeepers by showing how meelTe's calendar-date offer scheduling prevents awkward expired-poster moments.",
  "audience": "Local neighborhood shopkeepers (kirana, retail, boutique, general stores) who still rely on paper posters or manual updates and worry about managing online offers.",
  "tone": "Energetic, warm, and playful Hinglish — like a friendly local neighbor chatting with a shop owner.",
  "key_message": "Set your offer's start and end dates once on meelTe — it goes live and expires automatically, so customers only see active deals and reach your shop via Directions.",
  "missing_details": [
    {
      "field": "duration",
      "status": "assumed",
      "value": "30s (3 beats: 0-10s, 10-20s, 20-30s)",
      "reason": "Explicitly requested by user ('convert it into 30 sec script'), matching the 3x10s AI video prompt structure."
    },
    {
      "field": "influencer_name",
      "status": "assumed",
      "value": "Kabir (friendly local creator) and Ramesh ji (shopkeeper)",
      "reason": "Replaces [Name] placeholder with fresh, relatable names."
    },
    {
      "field": "shop_setting",
      "status": "assumed",
      "value": "Busy neighborhood retail/general store in warm daylight with a faded paper offer poster on the counter",
      "reason": "Fits 'busy market, warm daylight' and keeps content religion-neutral and seasonally neutral."
    },
    {
      "field": "phone_screens",
      "status": "assumed",
      "value": "Real meelTe app recording: Create Advertisement date picker (Clip K) and Live Offer Card with dates + Directions button (Clip B)",
      "reason": "Matches existing reference clips in refernces/ without inventing clip IDs."
    },
    {
      "field": "city_tags",
      "status": "assumed",
      "value": "Core hashtags only unless targeted to specific cities (#Bengaluru, #Ranchi, #Gaya)",
      "reason": "v3 hashtag rule: city tags only for targeted cities."
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "offer poster", "start date", "end date", "Directions"],
    "relationship_dynamic": "Friendly local creator (Kabir) chatting warmly with a neighborhood shopkeeper (Ramesh ji) right after an awkward customer walk-in.",
    "owner_objection": "Toh kya baar baar offer hatana padega? (Fear of extra manual tech work to take down expired offers.)"
  },
  "reference_sources": ["refernces/test Script.md", "refernces/Videos Scripts.md", "refernces/gold-40s-examples.md"],
  "claims_to_verify": [
    "Verify in live meelTe app that scheduled offers go live at 12:00 AM on the start date and auto-expire at 11:59 PM on the end date."
  ],
  "intent_preserved": true
}
```

## Research Summary (Text)
- **Goal**: Create awareness and build trust with local shopkeepers by showing how meelTe's calendar-date offer scheduling eliminates expired-offer confusion.
- **Audience**: Local neighborhood shop owners who use paper posters and worry online offers require constant manual upkeep.
- **Tone**: Energetic, warm, playful Hinglish — like a friendly local neighbor talking to a shopkeeper.
- **Key Message**: Set your offer's Start Date and End Date once on meelTe; it goes live and ends automatically, showing only active deals with a Directions button straight to your shop.
- **Scope**: Compressed from 75–85s into a tight **30-second** (3 × 10s beats) script with 3 × 10s Google Gemini / Veo prompts styled per `reel-styling.md`.
- **Claims to Verify**: Confirm 12:00 AM start / 11:59 PM end-date automation in the live app.
