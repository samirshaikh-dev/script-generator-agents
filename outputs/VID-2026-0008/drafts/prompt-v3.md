# Improved Prompt — VID-2026-0008 (v3 Regeneration)

## Stage Output: `improved_prompt_text`
A 40-second vertical (9:16) Hinglish meelTe app promotion reel titled **"Aakhri 5 Piece"**. Shopkeeper Harish stands worriedly beside a wooden shelf holding 5 unsold good-condition boxed items (`0–3s` hook: *"Purana stock, kya karun?"*). His neighbouring trader friend Mohan drops by (`3–10s`) and suggests posting a clearance offer on `meelTe`, while Harish voices his real doubt (*"Do din mein kaun itna door se dekhne aayega?"*). Mohan explains simply (`10–17s`) how nearby shoppers spot local offers on the `meelTe` app. Real app screen recording **Clip K** (`17–26s`) shows Harish entering a bigger discount and setting a 2-day calendar end date (no clock times, calendar dates only). After a brief `"Agle do din..."` time-jump card and a 1-second **Clip B** real app feed-card insert showing the green `OFF` badge (`26–35s`), nearby shopper Kavita arrives saying she saw the clearance offer on `meelTe`; quick cuts show hands taking the remaining boxes until the shelf is bare, and Harish breaks into a joyful little dance. Clean branded end card (`35–40s`) holds with the exact voiceover: *"Download the meelTe app. Now available on Play Store and App Store."*

## JSON Contract (`improved_prompt`)
```json
{
  "intent_anchor": "Aakhri 5 Piece\" (20 sec)\n•\tHook (0-3s): A shelf with just a few unsold items and a worried owner. \"Purana stock, kya karun?\"\n•\tScript: He posts a clearance ad with a bigger discount and a 2-day end date. Nearby customers see it in their feed. Shelf empties, owner does a little dance.\n•\tPhone screen (clips K and B): Pricing with a large discount, the schedule end date, then the ad on the feed with the OFF badge.\n•\tCTA: \"Clear old stock. Reach nearby buyers. Meelte.\"",
  "concept": "Shopkeeper Harish clears his last 5 unsold boxed items by posting a bigger-discount clearance offer with a 2-day calendar end date on meelTe, bringing nearby buyer Kavita to his shelf.",
  "goal": "Drive Participation, Build Connection & Create Awareness (meelTe App Promotion)",
  "audience": "Independent local retail shopkeepers with slow-moving shelf items and neighbourhood shoppers seeking local clearance offers",
  "tone": "Warm, empathetic, humorous, plain-spoken everyday Hinglish",
  "key_message": "Post a clearance offer with a bigger discount and 2-day calendar end date on meelTe so nearby buyers spot it and visit your shop.",
  "production": {
    "duration_seconds": 40,
    "platform": "short-form vertical (9:16)",
    "language": "Hinglish dialogue, English closing voiceover",
    "setting": "Harish's neat local retail shop with a wooden shelf holding 5 unsold good-condition boxed items",
    "characters": [
      "Harish (shopkeeper, 42)",
      "Mohan (neighbouring trader/friend, 38)",
      "Kavita (nearby resident shopper, 30)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-3s",
      "what_we_see": "Close-up of wooden shelf with 5 lonely good-condition boxed items; Harish leans beside it worriedly.",
      "beat_intent": "Hook: loud, relatable shopkeeper problem in Hinglish (<= 8 words).",
      "key_facts_to_land": ["\"Purana stock, kya karun?\""],
      "phone_screen": "None"
    },
    {
      "time": "3-10s",
      "what_we_see": "Neighbouring trader Mohan steps by the counter; Harish gestures at the 5 boxes with doubt.",
      "beat_intent": "Friend suggests meelTe (first mention before 10s); owner voices real objection.",
      "key_facts_to_land": ["meelTe suggested for clearance offer", "Harish doubts anyone will see it in 2 days"],
      "phone_screen": "None"
    },
    {
      "time": "10-17s",
      "what_we_see": "Mohan taps his phone casually and points toward the neighbourhood street outside.",
      "beat_intent": "Natural in-character explanation that nearby shoppers spot local offers on the meelTe app (~15 words max).",
      "key_facts_to_land": ["Nearby people see local clearance offers on meelTe app"],
      "phone_screen": "None"
    },
    {
      "time": "17-26s",
      "what_we_see": "Real app screen recording (Clip K): Create Advertisement pricing with bigger discount and 2-day calendar end date.",
      "beat_intent": "Show real app setup; owner VO reacts to how quick and clear it is.",
      "key_facts_to_land": ["Bigger discount entered", "2-day calendar end date set (no clock times)"],
      "phone_screen": "Real meelTe app recording: Clip K — pricing with large discount and 2-day calendar end date"
    },
    {
      "time": "26-35s",
      "what_we_see": "Time-jump card ('Agle do din...') + 1s Clip B deal-card insert with green OFF badge; Kavita arrives for the clearance offer; hands clear the 5 boxes; Harish does a happy little dance.",
      "beat_intent": "Time bridge + discovery proof + shelf empties + celebratory dance.",
      "key_facts_to_land": ["Time-jump bridge", "Clip B OFF badge", "Kavita saw clearance offer on meelTe", "Shelf bare, Harish dances"],
      "phone_screen": "Post-production insert: Clip B (1s) — ad card on nearby discovery feed with green OFF badge"
    },
    {
      "time": "35-40s",
      "what_we_see": "Clean branded meelTe end card with logo, 'Download meelTe', Play Store & App Store badges.",
      "beat_intent": "Exact store-download voiceover over clean silence.",
      "key_facts_to_land": ["Download the meelTe app. Now available on Play Store and App Store."],
      "phone_screen": "Clean branded graphic end card"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "top shelf", "clearance offer", "aakhri 5 piece", "dabbe"],
    "relationship_dynamic": "Harish (shopkeeper) and Mohan (friendly neighbouring trader dropping by)",
    "owner_objection": "Do din mein kaun itna door se dekhne aayega?"
  },
  "transitions": [
    "0-3s -> 3-10s: Hard cut to counter two-shot",
    "10-17s -> 17-26s: Smooth cut into Clip K real app screen recording",
    "17-26s -> 26-35s: 'Agle do din...' time-jump card + 1s Clip B feed insert",
    "26-35s -> 35-40s: Crisp transition sting at 34.8s-35.0s into clean end card"
  ],
  "music": "Quirky low-tempo plucked tune (0-3s), light acoustic rhythm (3-26s), joyful celebratory beat (26-34.8s), crisp sting at 34.8-35.0s, silence under VO (35-40s).",
  "on_screen_text": [
    "Purana stock, kya karun?",
    "meelTe pe clearance offer?",
    "Aas-paas ke log dekhenge",
    "Bada Discount • 2-Day End Date",
    "Agle do din... Shelf Khali!",
    "Download meelTe [Play Store] [App Store]"
  ],
  "cta_voiceover": "Download the meelTe app. Now available on Play Store and App Store.",
  "caption": "Aakhri 5 piece bache hain aur shelf atka hai? meelTe pe bada discount aur 2 din ki calendar end date lagaiye — aas-paas ke log aapka clearance offer feed pe dekh kar dukaan tak aa sakte hain!\n\nDownload the meelTe app. Now available on Play Store and App Store.\n\nAapki dukaan ka sabse purana stock kaunsa item hai? Comment mein bataiye!\n\n#meelTe #LocalDiscovery #ShopLocal #Bengaluru #Ranchi #Gaya #SupportLocal #LocalBusiness",
  "hashtags": [
    "#meelTe",
    "#LocalDiscovery",
    "#ShopLocal",
    "#Bengaluru",
    "#Ranchi",
    "#Gaya",
    "#SupportLocal",
    "#LocalBusiness"
  ],
  "preserved_elements": [
    "Title: Aakhri 5 Piece",
    "Hook (0-3s): Shelf with few unsold items and worried owner saying 'Purana stock, kya karun?'",
    "Clearance ad with bigger discount and 2-day end date",
    "Nearby customers see it in their feed",
    "Shelf empties and owner does a little dance",
    "Clips K and B with green OFF badge"
  ],
  "added_specifications": [
    {
      "detail": "Duration expanded from 20s to 40s with 6-beat structure",
      "reason": "meelTe App Promotion Pipeline Override requires 40s structure with friend suggestion, plain app explanation, real app recording, time bridge + customer arrival, and end card."
    },
    {
      "detail": "Closing CTA replaced with exact Play Store / App Store voiceover and brand spelled 'meelTe'",
      "reason": "meelTe App Promotion Pipeline Override requires exact download VO and strict brand casing."
    },
    {
      "detail": "Added 'Agle do din...' time-jump card before customer arrival",
      "reason": "Story Continuity rule requires a time bridge before result scenes and avoids implying instant guaranteed sales."
    }
  ],
  "claims_to_verify": [
    "2-day calendar end date runs 12:00 AM to 11:59 PM (no clock times or countdowns)",
    "Clip K displays pricing with large discount and schedule end date",
    "Clip B displays the ad card on the nearby discovery feed with green OFF badge"
  ]
}
```
