# Research Summary — VID-2026-0008 (v3 Regeneration)

## Stage Output: `research_summary_text`
- **Goal:** Drive Participation, Build Connection & Create Awareness (meelTe App Promotion: show that meelTe is our app, helps nearby people see local offers, and is downloadable on Play Store & App Store).
- **Audience:** Independent local retail shopkeepers (kirana/general retail) with slow-moving shelf items, and neighbourhood shoppers looking for local clearance offers.
- **Tone:** Warm, empathetic, energetic, humorous, and plain-spoken everyday Hinglish (owner-as-hero), with an English store-download closing VO.
- **Key Message:** Clear slow-moving shelf stock by posting a bigger-discount clearance offer with a 2-day calendar end date on meelTe so nearby shoppers spot it and visit your counter.
- **Missing Details & Assumptions:**
  - `duration`: Overridden to `40s` (from original `20 sec`) per current meelTe App Promotion Pipeline Override.
  - `cta`: Overridden to exact store-download VO `"Download the meelTe app. Now available on Play Store and App Store."` per current meelTe App Promotion Pipeline Override.
  - `setting` & `characters`: Local retail shop (Harish, 40s shopkeeper; Mohan, regular chai-break neighbour; Kavita, nearby resident shopper) assumed for concrete, relatable Hinglish storytelling.
  - `discount` / `price`: No specific rupee amounts or percentage figures invented beyond the brief's "bigger discount" and "2-day end date".
- **Claims to Verify:** Offers run by calendar date (12:00 AM to 11:59 PM); no clock times or countdown clocks; green `OFF` badge appears on **Clip B** feed card; **Clip K** shows pricing with large discount and 2-day calendar end date.

## JSON Contract (`research_summary`)
```json
{
  "original_input": "Aakhri 5 Piece\" (20 sec)\n•\tHook (0-3s): A shelf with just a few unsold items and a worried owner. \"Purana stock, kya karun?\"\n•\tScript: He posts a clearance ad with a bigger discount and a 2-day end date. Nearby customers see it in their feed. Shelf empties, owner does a little dance.\n•\tPhone screen (clips K and B): Pricing with a large discount, the schedule end date, then the ad on the feed with the OFF badge.\n•\tCTA: \"Clear old stock. Reach nearby buyers. Meelte.\"",
  "observed_facts": [
    "Working title: Aakhri 5 Piece",
    "Hook (0-3s): Shelf with just a few unsold items and a worried owner saying \"Purana stock, kya karun?\"",
    "Core action: Posts a clearance ad with a bigger discount and a 2-day end date",
    "Outcome: Nearby customers see it in their feed, shelf empties, owner does a little dance",
    "Phone screens: Clip K (pricing with large discount, schedule end date) and Clip B (ad on the feed with the OFF badge)",
    "Original CTA in input: \"Clear old stock. Reach nearby buyers. Meelte.\" (overridden by meelTe promo rules)"
  ],
  "goal": "Drive Participation, Build Connection & Create Awareness — meelTe App Promotion (viewer understands meelTe is our app, shows nearby local offers, and is available on Play Store & App Store)",
  "audience": "Independent local retail shopkeepers with slow-moving shelf stock and neighbourhood shoppers looking for nearby clearance offers",
  "tone": "Warm, empathetic, energetic, humorous, plain-spoken everyday Hinglish dialogue with English download VO",
  "key_message": "Post a clearance offer with a bigger discount and 2-day calendar end date on meelTe so nearby buyers spot it and clear your shelf.",
  "missing_details": [
    {
      "field": "duration",
      "status": "assumed",
      "value": "40s",
      "reason": "meelTe App Promotion Pipeline Override requires 40 seconds (replacing 20 sec in raw input)"
    },
    {
      "field": "cta_voiceover",
      "status": "assumed",
      "value": "Download the meelTe app. Now available on Play Store and App Store.",
      "reason": "meelTe App Promotion Pipeline Override requires exact store-download VO and brand spelling 'meelTe'"
    },
    {
      "field": "setting",
      "status": "assumed",
      "value": "Independent local retail / general store with wooden shelf holding 5 unsold boxed items",
      "reason": "Grounds the 'Aakhri 5 Piece' shelf visual in an authentic retail setting"
    },
    {
      "field": "characters",
      "status": "assumed",
      "value": "Harish (shopkeeper, 42), Mohan (neighbouring shopkeeper/friend, 38), Kavita (nearby resident shopper, 30)",
      "reason": "Supports the 40s 3-10s friend suggestion and 26-35s customer arrival beats"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "top shelf", "clearance offer", "aakhri 5 piece", "dabbe"],
    "relationship_dynamic": "Harish (shopkeeper) and Mohan (friendly neighbouring trader dropping by during a slow afternoon)",
    "owner_objection": "Do din mein kaun itna door se dekhne aayega?"
  },
  "reference_sources": [
    "refernces/test Script.md",
    "refernces/Videos Scripts.md",
    "refernces/gold-40s-examples.md",
    "refernces/shop-personas.json"
  ],
  "claims_to_verify": [
    "2-day calendar end date runs 12:00 AM to 11:59 PM (no clock times or countdowns)",
    "Clip K displays pricing with large discount and schedule end date",
    "Clip B displays the ad card on the nearby discovery feed with green OFF badge"
  ],
  "intent_preserved": true
}
```
