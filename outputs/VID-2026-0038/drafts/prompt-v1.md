# Improved Prompt — VID-2026-0038 (`prompt-v1`)

## Stage Status
- **Stage completed:** `video-prompt-expansion`
- **Artifacts carried forward:** `research_summary`
- **Artifacts produced:** `improved_prompt`, `improved_prompt_text`
- **Not yet produced:** final `video_script`

## Production-Ready Prompt (`improved_prompt_text`)
Produce a **35-second script + 5s post-added end clip** (`9:16` vertical Hinglish **meelTe** app promotion Reel) styled per `reel-styling.md` (*minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling*) with the `brand/meelte-brand.json` orange + purple + lavender + charcoal + white palette guiding lighting and post-production overlays (no raw hex codes inside AI prompts). Keep settings unbranded and religion-neutral, and film a fresh **customer-side daytime winter morning** opening: at a bright sunlit apartment foyer/corridor, **Vikram** grabs his house keys and canvas shopping tote ready to head out blindly for shoes (*"joota"*). His friend **Dev** stops him in the first 3 seconds with the playful hook **`"Shopping se pehle meelTe check kiya?"`**, answers Vikram's curiosity by showing **meelTe** freshly downloaded on his own phone (`icon_meelte.png` tap → masked `home-screen.jpg` chrome → masked `ad-detail.jpg` card labelled **`"Representative offer"`** held cleanly & silently for `4.0s` at `16–20s` with purple **`Directions >`** button visible). At `20s`, Dev taps **`Directions >`** and both friends walk straight into a bright sunlit unbranded local footwear shop for a warm exchange with the **Shopkeeper**. At `30–35s`, Vikram steps outside smiling proudly with his kraft shopping bag — relieved and confident that checking **meelTe** first made shopping smart (`<= 8` spoken words). Zero closing download VO, zero end-card row, and zero CTA/end card in the 3 × 10s AI video prompts. Pronounce **`meelTe`** strictly as **`"milte"`** (Hindi **`"मिलते"`**, soft `त`). Core hashtags only (no city tags).

## Structured Contract (`improved_prompt`)
```json
{
  "intent_anchor": "**Title: Shopping Se Pehle MeelTe Check Kiya?**\n\n**[0–5 sec | Hook]**\n\nPerson 1: \"Bhai, chalo shopping karne chalte hain!\"\n\n**[5–10 sec | Twist]**\n\nPerson 2: \"Ruk bhai! Shopping se pehle MeelTe check kiya?\"\n\nPerson 1: \"MeelTe? Ye kya hai?\"\n\n**[10–20 sec | Introduction]**\n\nPerson 2: \"Arey! MeelTe par apne aas-paas ki local shops, latest offers aur naye businesses easily discover kar sakte ho.\"\n\n**[20–30 sec | Closing]**\n\nPerson 1: \"Matlab shopping par jaane se pehle hi pata chal jayega ki aas-paas kya-kya available hai?\"\n\nPerson 2: \"Bilkul! Ab shopping hogi aur bhi smart, with MeelTe!\"",
  "concept": "Before stepping out blindly to buy shoes, a friend pauses his buddy at the door to check meelTe — revealing nearby local shops, latest offers, and new businesses so shopping feels smarter and effortless.",
  "goal": "Create awareness — openly promote meelTe through a relatable friend-to-friend story so viewers understand that checking meelTe before shopping reveals nearby local shops, latest offers, and new businesses.",
  "audience": "Young urban Indian shoppers (ages 18–35) who head out for everyday local shopping without knowing which nearby shops carry what they need.",
  "tone": "Warm, playful, curious, plain-spoken Hinglish between two close friends.",
  "key_message": "Before heading out to shop, check meelTe once to discover nearby local shops, latest offers, and new businesses.",
  "production": {
    "duration_seconds": 35,
    "post_added_end_clip_seconds": 5,
    "header_duration_label": "Duration: 35s script + 5s end clip (added in post)",
    "platform": "Instagram Reels / YouTube Shorts (9:16 vertical)",
    "language": "Hinglish",
    "posting_date": "2026-12-31 (winter, India)",
    "setting": "Bright sunlit winter late-morning apartment foyer/corridor -> unbranded sunlit local footwear & bags shop",
    "characters": [
      "Vikram (Person 1, mid-20s Indian man, clean-shaven, deep purple knit crewneck sweater over white collar, dark charcoal chinos, canvas tote + house keys)",
      "Dev (Person 2, mid-20s Indian man, neat light trimmed beard & minimal rounded glasses, amber-orange quilted puffer vest over dark charcoal henley, dark charcoal jeans, matte black smartphone)",
      "Shopkeeper (late-40s Indian man, warm smile, plain white cotton kurta/shirt under neutral charcoal apron, unbranded shop)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-10s",
      "what_we_see": "Sunlit apartment foyer/corridor; Vikram holds house keys and canvas shopping tote heading toward the door. Dev stops him playfully with a raised hand and his phone showing meelTe Installed state on the app store screen, then taps icon_meelte.png.",
      "beat_intent": "Land the <= 6-word hook by 3s, establish the shopping item ('joota'), answer the twist, and close the install gap before launching meelTe.",
      "key_facts_to_land": ["Hook lands <= 3s", "Establish 'joota' before app screen", "First meelTe mention by 3s", "Show/say download on Dev's phone before tapping icon"],
      "phone_screen": "Dev's phone: App store Installed state -> tap mobile-ui-refernce-asset/icon_meelte.png -> splash-screen.jpg"
    },
    {
      "time": "10-20s",
      "what_we_see": "Over-the-shoulder push-in on Dev's phone. Masked home-screen.jpg chrome highlights Advertisements & search, then shifts to masked ad-detail.jpg labelled 'Representative offer' with footwear/bags photo and purple Directions > button. Hold cleanly & silently for 4.0s (16-20s).",
      "beat_intent": "Explain what meelTe lets you discover (local shops, latest offers, new businesses) in 10-16s VO, then let the Representative offer card hold cleanly with zero dialogue over details.",
      "key_facts_to_land": ["local shops, latest offers, new businesses", "4.0s silent clean hold (16-20s)", "Directions > visible for Beat 3 payoff"],
      "phone_screen": "mobile-ui-refernce-asset/home-screen.jpg (masked feed-card area) -> mobile-ui-refernce-asset/ad-detail.jpg (masked merchant/discount/dates/badges, labelled 'Representative offer', purple Directions > button)"
    },
    {
      "time": "20-30s",
      "what_we_see": "Dev taps Directions > (20-21.5s). Crisp whip cut to a bright sunlit unbranded local footwear shop (zero signboard text). Shopkeeper greets them warmly and hands a crisp pair of everyday winter sneakers to Vikram; Vikram inspects them approvingly.",
      "beat_intent": "Pay off the Directions > tap and show a warm, real customer-shopkeeper exchange reflecting that Vikram already knew what was available nearby.",
      "key_facts_to_land": ["Directions > payoff", "Customer-shopkeeper exchange", "No narrated price or shop name"],
      "phone_screen": "Dev's phone: purple Directions > button tap"
    },
    {
      "time": "30-35s",
      "what_we_see": "Medium two-shot just outside the sunlit shop doorway. Vikram holds an unbranded kraft shopping bag grinning with relief and smart confidence; Dev smiles beside him. Clean music sting and hard cut at 35.0s.",
      "beat_intent": "Emotional payoff resolving blind-shopping risk with happy, smart confidence in <= 8 spoken words.",
      "key_facts_to_land": ["<= 8 spoken words", "Emotional payoff", "No closing download VO / end-card row"],
      "phone_screen": "None"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["joota", "tote bag", "naya collection", "counter", "trial"],
    "relationship_dynamic": "Two close mid-20s friends stepping out together — Vikram rushes out blindly with keys and a canvas tote while Dev calmly stops him at the door to show meelTe.",
    "owner_objection": "Customer-side skepticism: 'Joota lene nikla hoon — yeh kya hai?'"
  },
  "transitions": [
    "Hard speaker-locked cuts in Beat 1 (no listener mouth cut mid-line)",
    "Crisp tap-to-app zoom cut into Beat 2",
    "Whip-pan match cut from Directions > tap into sunlit footwear shop in Beat 3",
    "Soft sunny cut to doorway payoff in Beat 4; hard cut at 35.0s to post-added 5s end clip"
  ],
  "music": "Upbeat, warm, playful acoustic/lo-fi winter-morning groove ducked cleanly under Hinglish dialogue; gentle pause during 16-20s card hold; clean resolve with one short sting at 35.0s (hard cut into 5s end clip).",
  "on_screen_text": [
    "0-3s: 'SHOPPING SE PEHLE CHECK KIYA?'",
    "10-16s: 'LOCAL SHOPS • LATEST OFFERS'",
    "16-20s: 'Representative offer'",
    "20-25s: 'DIRECTIONS → SEEDHA SHOP'",
    "30-35s: 'SMART SHOPPING ✓'"
  ],
  "cta_voiceover": "None in 35s script (fixed 5s 'Download meelTe' end clip added in post).",
  "caption": "Ghar se nikalne se pehle ek baar check kar lo! 🛍️ Aas-paas ki local shops, latest offers aur naye businesses milenge meelTe par.\n\nShopping pe jaane se pehle aap sabse pehle kya check karte ho — price, reviews, ya distance? Comment mein batao!\n\nDownload meelTe on Play Store & App Store.",
  "hashtags": ["#meelTe", "#LocalDiscovery", "#ShopLocal", "#SupportLocal", "#LocalBusiness"],
  "preserved_elements": [
    "Title question hook: 'Shopping se pehle meelTe check kiya?'",
    "Friend-to-friend twist where Person 1 doesn't know meelTe yet",
    "Core value proposition: local shops, latest offers, and new businesses nearby",
    "Realisation that you can check what's available before heading out",
    "Closing theme: shopping becomes smarter with meelTe"
  ],
  "added_specifications": [
    { "detail": "Expanded from 30s draft to v3 '35s script + 5s end clip (added in post)' in 4 beats", "reason": "Mandatory meelTe v3 Promo Override; removes separate closing VO/end-card from script." },
    { "detail": "Trimmed dialogue from ~66w to ~51w (<= 2.0 w/s per beat, <= 8w in 30-35s)", "reason": "v3 pacing budget and natural Veo lip-sync finish." },
    { "detail": "Added install-gap setup ('Abhi download kiya hai — dekh!' + Installed state -> icon tap)", "reason": "Hard Fail Rule 1 (Install gap)." },
    { "detail": "Established 'joota' in Beat 1 and aligned with all-season footwear/bags layout in ad-detail.jpg", "reason": "Hard Fail Rules 2 (Establishment) & 6 (Seasonal fit for 31 Dec 2026)." },
    { "detail": "Masked live merchant info/badges in home-screen.jpg & ad-detail.jpg and added 'Representative offer' label", "reason": "Hard Fail Rules 3 (UI payoff), 4 (Shop name match), 5 (Representative offers), and 9 (Live app verification)." },
    { "detail": "Added Beat 3 unbranded shop visit & Shopkeeper exchange paying off Directions >", "reason": "v3 20-30s shop visit rule and customer-shopkeeper exchange requirement." },
    { "detail": "Normalized brand casing from 'MeelTe' to 'meelTe'", "reason": "brand/meelte-brand.json brand.name_rules." },
    { "detail": "Fresh names (Vikram, Dev), sunlit winter foyer setting, canvas tote + keys prop", "reason": "Variety Rule 5 (distinct from VID-2026-0036 and VID-2026-0037)." }
  ],
  "claims_to_verify": [
    "Live app verification & merchant consent: mobile-ui-refernce-asset/ad-detail.jpg shows 'I - FAB' ('GET UPTO 40% DISCOUNT', 'MUSTHAFA m') and home-screen.jpg shows 'Apoorva computers' (third-party logos) and 'AURACRAFT UNISEX SALON'. Mask merchant identities/third-party logos/discounts/dates unless merchant permission is obtained; label masked preview 'Representative offer'.",
    "Confirm whether 'latest offers' and 'naye businesses' discovery works as described in every launch city without implying unverified discounts or always-first ranking.",
    "Supply official horizontal meelTe wordmark lockup and official App Store / Google Play badges for the post-added 5s end clip."
  ]
}
```
