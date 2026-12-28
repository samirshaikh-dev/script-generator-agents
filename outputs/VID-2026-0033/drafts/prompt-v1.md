# Improved Prompt — VID-2026-0033

## Stage Output: Prompt Expansion (`video-prompt-expansion`)

> Note: The final script does not exist yet at this stage.

### Intent Anchor (verbatim user input)

> 7. "App Se Pay Karo, Extra Bachao"
> Format: meelTe influencer video
> Duration: 75-85 seconds
> Language: Hinglish
> Mood: energetic, warm and playful, like a friendly local talking to a customer.
> ... (full verbatim input preserved in `outputs/VID-2026-0033/input-verbatim.md`)

### Structured `improved_prompt`

```json
{
  "intent_anchor": "See outputs/VID-2026-0033/input-verbatim.md (full verbatim draft preserved unchanged).",
  "concept": "In a lively daylight market, friendly local creator [Name] catches a customer about to pay cash and shows how meelTe lets them find a nearby offer, follow Directions to the shop, and pay via the app for an extra 20% off (up to ₹50, *Terms apply)—a win-win for both customer and shopkeeper.",
  "goal": "Create awareness & drive participation — introduce meelTe's local offer discovery and new in-app payment flow so everyday shoppers discover nearby deals, reach the shop via Directions, and save extra at checkout.",
  "audience": "Everyday local market shoppers and neighbourhood residents who make routine daily purchases and want simple, reliable savings at nearby shops.",
  "tone": "Energetic, warm, and playful Hinglish — like a friendly local creator chatting with a neighbour at a shop counter.",
  "key_message": "Roz ke kharche pe extra bachat — meelTe pe aas-paas ka offer dhundiye, Directions se dukaan pahunchiye, aur app se pay karke 20% off (₹50 tak)* bachaiye.",
  "production": {
    "duration_seconds": 35,
    "end_clip_seconds": 5,
    "duration_label": "35s script + 5s end clip (added in post)",
    "platform": "short-form vertical (9:16)",
    "language": "Hinglish",
    "setting": "Busy daylight neighbourhood market & clean local retail shop counter (neutral Indian city, religion-neutral).",
    "characters": [
      "Influencer [Name] — friendly local creator, warm & playful energy",
      "Customer — everyday neighbourhood shopper reaching for cash at the counter",
      "Shopkeeper — welcoming local shop owner smiling behind the counter"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-10s",
      "what_we_see": "Busy daylight market. Influencer [Name] walks up to camera with the hook, then steps beside a Customer reaching for cash at a shop counter and mentions downloading meelTe.",
      "beat_intent": "Land the <= 6 word hook in 0-3s, establish the everyday cash/no-discount pain, introduce [Name] and meelTe (first brand mention before 10s), and cover the install gap ('meelTe download karo').",
      "key_facts_to_land": ["Hook <= 6 words, energetic playful emotion", "Customer paying cash wishes for regular bachat", "First mention of meelTe + install setup by 10s"],
      "phone_screen": "None (setup before icon tap in Beat 2)"
    },
    {
      "time": "10-20s",
      "what_we_see": "[Name] taps the meelTe icon, shows the nearby offers feed and ad detail card (Directions button visible) with a >= 3s clean hold on the card and no dialogue over key numbers.",
      "beat_intent": "Open meelTe via icon tap, show real app offer discovery + Directions button, reveal the extra '20% off, ₹50 tak' hook (*Terms apply on screen).",
      "key_facts_to_land": ["Tap meelTe icon -> real app screens", ">= 3s clean hold on offer card", "20% off, ₹50 tak (*Terms apply)"],
      "phone_screen": "mobile-ui-refernce-asset/home-screen.jpg -> mobile-ui-refernce-asset/ad-detail.jpg (Directions visible)"
    },
    {
      "time": "20-30s",
      "what_we_see": "Directions -> Customer arrives at shop counter -> pays via meelTe app (payment UI screenshot pending) -> Shopkeeper smiles behind the counter.",
      "beat_intent": "Show the 3-step flow (Offer -> Directions -> App se pay) and the win-win for both customer and shopkeeper.",
      "key_facts_to_land": ["Step flow: Offer -> Dukaan -> App se pay", "meelTe mentioned naturally", "Customer + shopkeeper both benefit"],
      "phone_screen": "mobile-ui-refernce-asset/ad-detail.jpg (Directions) -> [payment UI screenshot pending — do not AI-render]"
    },
    {
      "time": "30-35s",
      "what_we_see": "Customer and Shopkeeper smiling at the counter alongside [Name], warm daylight payoff resolving the hook problem.",
      "beat_intent": "Emotional payoff for the hook (relief, smart saving, warmth). Strictly <= 8 spoken words or reaction only. No closing download VO or end card.",
      "key_facts_to_land": ["<= 8 spoken words", "Resolves hook problem (customer switches to app se pay)", "Hard cut at 35s to post-added 5s end clip"],
      "phone_screen": "None"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["bill", "cash", "counter", "offer", "discount", "Directions", "bachat"],
    "relationship_dynamic": "Friendly local creator [Name] chatting playfully with a Customer reaching for cash at a shop counter; warm Shopkeeper behind the counter.",
    "owner_objection": "Customer hesitation: roz kharcha hota hai par discount kabhi kabhi hi milta hai."
  },
  "transitions": [
    "0-10s -> 10-20s: Snappy whip-pan/push-in onto the phone screen as [Name] taps the meelTe icon",
    "10-20s -> 20-30s: Brief music dip before the '20% off' reveal, then crisp match-cut into the shop counter",
    "20-30s -> 30-35s: Smooth gentle pull-back to a warm two/three-shot at the counter",
    "35s: Clean musical sting + hard cut to post-added 5s Download meelTe end clip"
  ],
  "music": "Cheerful, warm upbeat acoustic-pop market groove; brief dip before the 20% off reveal; returns crisply for the 3-step flow; ends cleanly at 35s with one short sting and hard cut to end clip.",
  "on_screen_text": [
    "0-10s: BILL PE BACHAT?",
    "10-20s: EXTRA 20% OFF (₹50 TAK)*",
    "20-30s: OFFER → DUKAAN → APP SE PAY",
    "30-35s: DONO KHUSH! (*Terms apply)"
  ],
  "cta_voiceover": "None in the 35s script (fixed 5s 'Download meelTe' end clip with Play Store & App Store badges is added in post). Caption carries the download line + engagement question.",
  "caption": "Roz ke bill pe extra bachat? 💰 meelTe pe aas-paas ka offer dekho, Directions se dukaan pahuncho, aur app se pay karke extra 20% off (₹50 tak)* bachao! (*Terms apply)\n\nAap market mein sabse zyada kis cheez pe discount dhoondhte ho? Comment karke batao! 👇\n\n#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness",
  "hashtags": ["#meelTe", "#LocalDiscovery", "#ShopLocal", "#SupportLocal", "#LocalBusiness"],
  "preserved_elements": [
    "Title: App Se Pay Karo, Extra Bachao",
    "Characters: Influencer [Name], Customer reaching for cash, smiling Shopkeeper",
    "Setting & Mood: Busy daylight market, energetic, warm and playful Hinglish",
    "Core value: roz kharcha vs. regular bachat via meelTe",
    "Offer callout: 20% off, ₹50 tak (*Terms apply)",
    "3-step flow: offer dhundiye -> Directions se dukaan -> meelTe app se pay",
    "Win-win: customer ko extra bachat, dukaandaar ka offer saamne",
    "Customer payoff: opting to pay via app next time"
  ],
  "added_specifications": [
    { "detail": "Adapted 75-85s 7-scene draft to v3 35s 4-beat script + 5s post-added end clip", "reason": "Explicitly selected by user during clarification to match repo v3 promo override." },
    { "detail": "Added install-gap mention ('meelTe download karo') in Beat 1 and icon-tap before real UI in Beat 2", "reason": "v3 Hard Fail Rule #1 (install gap)." },
    { "detail": "Tightened hook to <= 6 words and final beat to <= 8 words", "reason": "v3 Pacing & Hook rules (max 2.0 w/s, 50-60 total words)." },
    { "detail": "Marked payment UI screen as 'payment UI screenshot pending'", "reason": "No payment screenshot exists in mobile-ui-refernce-asset/; never invent or AI-render UI." },
    { "detail": "Removed closing spoken CTA / end-card row from the 35s table", "reason": "v3 rule: 5s download end clip is added in post." },
    { "detail": "Core hashtags only (no city tags)", "reason": "User confirmed neutral city targeting." }
  ],
  "claims_to_verify": [
    "In-app payment processing ('meelTe app se pay kijiye') — verify live production readiness, supported payment methods, and supply real payment UI screenshot to replace pending placeholder.",
    "Offer value '20% off, ₹50 tak (*Terms apply)' — verify minimum bill amount, eligible shops/categories, max redemptions per user, and exact calendar start/end dates (12:00 AM to 11:59 PM) before publishing.",
    "Live listing verification — any shop/offer card shown in the real app recording (home-screen.jpg / ad-detail.jpg) must correspond to a real live listing with merchant consent; sample assets show Bengaluru listings while video targets a neutral city."
  ]
}
```
