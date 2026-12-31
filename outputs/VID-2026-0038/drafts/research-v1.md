# Research Summary — VID-2026-0038 (`research-v1`)

## Stage Status
- **Stage completed:** `video-input-research`
- **Artifacts produced:** `research_summary`, `research_summary_text`
- **Not yet produced:** `improved_prompt`, `video_script`

## Plain-Text Summary (`research_summary_text`)
This request is a playful, Hinglish peer-to-peer **meelTe app promotion** draft introducing **meelTe** as the smart first check before stepping out to shop — discovering nearby local shops, latest offers, and new businesses. The user supplied a 30-second draft (~66 words, with `MeelTe` casing and no install step, real app screen hold, shop visit, or `30–35s` emotional payoff beat). Under the **meelTe v3 Promo Override**, we expand the pacing to `35s script + 5s end clip (added in post)` in 4 beats (`0–10s`, `10–20s`, `20–30s`, `30–35s`), trim spoken lines to `50–60` words (`<= 2.0 w/s`), normalize brand spelling to **`meelTe`**, add the install-gap setup + real `mobile-ui-refernce-asset/` app flow + unbranded local footwear shop visit, and verify seasonal fit for **31 December 2026** (winter — everyday casual footwear/bags, all-season). No prices, discounts, deadlines, or city names are invented.

## Structured Contract (`research_summary`)
```json
{
  "original_input": "**Title: Shopping Se Pehle MeelTe Check Kiya?**\n\n**[0–5 sec | Hook]**\n\nPerson 1: \"Bhai, chalo shopping karne chalte hain!\"\n\n**[5–10 sec | Twist]**\n\nPerson 2: \"Ruk bhai! Shopping se pehle MeelTe check kiya?\"\n\nPerson 1: \"MeelTe? Ye kya hai?\"\n\n**[10–20 sec | Introduction]**\n\nPerson 2: \"Arey! MeelTe par apne aas-paas ki local shops, latest offers aur naye businesses easily discover kar sakte ho.\"\n\n**[20–30 sec | Closing]**\n\nPerson 1: \"Matlab shopping par jaane se pehle hi pata chal jayega ki aas-paas kya-kya available hai?\"\n\nPerson 2: \"Bilkul! Ab shopping hogi aur bhi smart, with MeelTe!\"",
  "observed_facts": [
    "Title centers on asking 'Shopping Se Pehle MeelTe Check Kiya?' before stepping out.",
    "Two peers (Person 1 and Person 2) speak conversational Hinglish.",
    "Person 1 is eager to head straight out for shopping and has not heard of meelTe.",
    "Person 2 explains that meelTe helps discover nearby local shops, latest offers, and new businesses.",
    "Person 1 realises they can check what is available nearby before leaving home.",
    "Closing takeaway: shopping becomes smarter with meelTe.",
    "Raw draft uses 'MeelTe' casing; brand source of truth mandates 'meelTe'.",
    "Raw draft has ~66 spoken words in 30s with no install step, real app UI reference, shop visit, or 30-35s emotional payoff."
  ],
  "goal": "Create awareness — openly promote meelTe through a relatable friend-to-friend story so viewers understand that checking meelTe before shopping reveals nearby local shops, latest offers, and new businesses.",
  "audience": "Young urban Indian shoppers (ages 18–35) who step out for everyday local shopping without knowing which nearby shops have current offers or new stock.",
  "tone": "Warm, playful, curious, plain-spoken Hinglish between two close friends — no corporate pitch, no brochure phrasing.",
  "key_message": "Before heading out to shop, check meelTe once to discover nearby local shops, latest offers, and new businesses.",
  "missing_details": [
    {
      "field": "duration",
      "status": "assumed",
      "value": "35s script + 5s end clip (added in post)",
      "reason": "v3 meelTe app promotion override replaces the 30s draft; user did not lock duration or verbatim dialogue."
    },
    {
      "field": "platform",
      "status": "assumed",
      "value": "Instagram Reels / YouTube Shorts (9:16 vertical)",
      "reason": "Standard short-form vertical delivery format."
    },
    {
      "field": "posting_date_seasonal_fit",
      "status": "assumed",
      "value": "31 December 2026 (winter, India) — all-season everyday casual footwear/bags",
      "reason": "Matches current local date and aligns with real asset mobile-ui-refernce-asset/ad-detail.jpg without pitching out-of-season summer/cooling items."
    },
    {
      "field": "characters",
      "status": "assumed",
      "value": "Vikram (Person 1, eager shopper), Dev (Person 2, savvy friend), Shopkeeper (brief warm counter exchange)",
      "reason": "Fresh names rotated away from VID-2026-0036 (Rohan/Kabir) and VID-2026-0037 (Shopkeeper/Customer)."
    },
    {
      "field": "setting_and_prop",
      "status": "assumed",
      "value": "Bright sunlit winter late-morning apartment foyer/corridor (tote bag, house keys) transitioning to an unbranded sunlit local footwear shop",
      "reason": "Rotates away from VID-2026-0037 (New Year's Eve shop counter) and VID-2026-0036 (evening café market)."
    },
    {
      "field": "app_screens",
      "status": "assumed",
      "value": "mobile-ui-refernce-asset/icon_meelte.png, splash-screen.jpg, home-screen.jpg (masked tab/search chrome only), ad-detail.jpg (masked & labelled 'Representative offer' with Directions > button)",
      "reason": "Only real files present in mobile-ui-refernce-asset/; zero invented clip ids."
    },
    {
      "field": "city_location",
      "status": "assumed",
      "value": "Pan-India / city-neutral (core hashtags only, no city tags)",
      "reason": "User input does not target a specific city."
    },
    {
      "field": "discount_or_price",
      "status": "assumed",
      "value": "None spoken or invented; any masked card marked 'Representative offer'",
      "reason": "Zero truth claims invented."
    },
    {
      "field": "visual_style",
      "status": "assumed",
      "value": "minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling (from reel-styling.md)",
      "reason": "Mandatory style override in AGENTS.md/pipeline.md for all AI video prompts."
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["joota", "tote bag", "naya collection", "counter", "trial"],
    "relationship_dynamic": "Two close mid-20s friends stepping out together — Vikram rushes out blindly with keys and a canvas tote while Dev calmly stops him at the door to show meelTe.",
    "owner_objection": "Not an owner objection here — customer-side hesitation: 'Joota lene nikla hoon — yeh kya hai?' (healthy skepticism before trying a new app)."
  },
  "reference_sources": [
    "brand/meelte-brand.json",
    "pipeline.md",
    "reel-styling.md",
    "refernces/test Script.md",
    "refernces/Videos Scripts.md",
    "refernces/shop-personas.json",
    "refernces/used-lines.json",
    "mobile-ui-refernce-asset/icon_meelte.png",
    "mobile-ui-refernce-asset/splash-screen.jpg",
    "mobile-ui-refernce-asset/home-screen.jpg",
    "mobile-ui-refernce-asset/ad-detail.jpg"
  ],
  "claims_to_verify": [
    "Live app verification & merchant consent: mobile-ui-refernce-asset/ad-detail.jpg shows a live Bengaluru listing ('I - FAB', 'GET UPTO 40% DISCOUNT', 'MUSTHAFA m') and home-screen.jpg shows live listings ('Apoorva computers' with third-party logos, 'AURACRAFT UNISEX SALON'). Mask merchant identities, third-party logos, discount badges, and dates unless merchant permission is obtained; label masked preview 'Representative offer'.",
    "Confirm whether 'latest offers' and 'naye businesses' discovery works as described in every launch city without implying specific unverified discounts or always-first ranking.",
    "Supply official horizontal meelTe wordmark lockup and official App Store / Google Play badges for the post-added 5s end clip (only icon_meelte.png exists in mobile-ui-refernce-asset/)."
  ],
  "intent_preserved": true
}
```
