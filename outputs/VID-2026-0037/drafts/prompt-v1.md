# Improved Production Prompt — `VID-2026-0037`

> **Stage Status:** Research complete; expansion complete. Final script does not exist yet at this stage.

## 1. Intent Anchor (Verbatim User Input)

> note : do not change dialogue or length 
>
> Scene 1 – Attention-grabbing hook (0–7 sec)
> The shopkeeper is busy decorating his shop for the New Year.
> Customer: Bhaiya! Kal New Year hai, saari taiyaari ho gayi?
> Shopkeeper: Haan bhai! Decoration, naya stock, special discounts... sab ready hai!
> Customer: Aur meelTe par offer post kiya?
> Shopkeeper looks confused. Funny sound effect.
> Shopkeeper: Arre! Woh toh bhool hi gaya!
> Scene 2 – Introduce the solution (7–18 sec)
> Customer: Kya bhaiya! Itne achhe offers rakhe hain, lekin aas-paas ke customers ko pata kaise chalega?
> Customer: Abhi meelTe app kholo, apne products ki photos daalo, offer details add karo aur advertisement publish kar do!
> Show the actual meelTe advertisement creation screen.
> Scene 3 – Promote events (18–28 sec)
> Shopkeeper: Achha! Aur agar kisi ko New Year party ya celebration organize karna ho toh?
> Customer: Uske liye bhi meelTe hai! New Year party, music night ya koi special celebration — apna event create karo aur aas-paas ke logon tak pahunchao!
> Show the actual event creation screen.
> Scene 4 – New Year punchline (28–38 sec)
> Shopkeeper: Matlab naye saal ki taiyaari sirf dukaan mein nahi, meelTe par bhi honi chahiye!
> Customer: Bilkul bhaiya! Calendar badalne ka wait mat karo, business badhane ki shuruaat aaj se karo!
> Scene 5 – Call to action (38–45 sec)
> Both characters smile and look towards the camera.
> Voiceover:
> "Kal se naya saal, aaj se naye mauke! Apne offers aur events abhi post karein meelTe par. Download meelTe today!"
> Display the meelTe logo, fireworks, App Store and Google Play badges.

## 2. `improved_prompt` (JSON Contract)

```json
{
  "intent_anchor": "verbatim user input captured in input-verbatim.md (do not change dialogue or length)",
  "concept": "On New Year's Eve, a friendly Customer catches a local Shopkeeper finishing shop decorations and reminds him that New Year prep also means posting offers via Create Advertisement and celebrations via Create Event on meelTe — closing with a festive 45s New Year download CTA end card.",
  "goal": "Create awareness & drive participation (meelTe app promotion: New Year offers & local event discovery/creation).",
  "audience": "Local neighbourhood shopkeepers, small retail owners, and local New Year event organizers preparing for 1 January 2027.",
  "tone": "Warm, playful, energetic Hinglish banter; festive New Year excitement without corporate or pushy language.",
  "key_message": "Naye saal ki taiyaari sirf dukaan mein nahi, meelTe par bhi honi chahiye — post offers and events today.",
  "production": {
    "duration_seconds": 45,
    "override_note": "User explicitly locked verbatim dialogue and 45s / 5-scene length (overrides v3 35s + 5s default).",
    "platform": "Instagram Reels / YouTube Shorts (9:16 vertical)",
    "language": "Hinglish (pronounce 'meelTe' strictly as 'milte' / Hindi 'मिलते')",
    "visual_style": "minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling (reel-styling.md)",
    "setting": "Unbranded neighbourhood Indian retail shop decorated for New Year's Eve (neutral fairy lights, geometric festive bunting, subtle '2027' banner, clean counter stocked with wrapped gift boxes & unbranded seasonal goods; religion-neutral).",
    "characters": [
      "Shopkeeper (mid-40s Indian shop owner, warm expressive eyes, neat short beard, purple #743BAA vest over crisp white #FFFFFF rolled-sleeve shirt, holding festive fairy lights/bunting)",
      "Customer (mid-20s friendly Indian regular shopper, bright smile, amber-orange #FEA711 bomber jacket over charcoal #171923 crew tee, holding matte black smartphone)"
    ]
  },
  "beat_sheet": [
    {
      "time": "0-7s",
      "what_we_see": "Shopkeeper hangs festive New Year lights above his unbranded shop counter. Customer walks up smiling and asks if prep is done. On 'meelTe par offer post kiya?', Shopkeeper freezes with a comical confused face, record-scratch / cartoon boing SFX hits, and he slaps his forehead.",
      "beat_intent": "Attention-grabbing comedic hook showing physical prep is done but digital offer posting on meelTe was forgotten.",
      "key_facts_to_land": ["Kal New Year hai", "Decoration, naya stock, special discounts ready", "meelTe mention #1"],
      "dialogue_locked": true,
      "phone_screen": "None"
    },
    {
      "time": "7-18s",
      "what_we_see": "Customer gestures toward the quiet street outside, then tilts his smartphone toward the Shopkeeper (tapping the already-installed meelTe icon -> Home 'Post Ad' button -> Create Advertisement scroll). Real masked UI screens composite cleanly over the phone frame.",
      "beat_intent": "Introduce Create Advertisement flow so nearby customers actually see the offers.",
      "key_facts_to_land": ["Aas-paas ke customers ko pata kaise chalega", "meelTe app kholo, photo daalo, offer details add karo, publish karo", "Show real Create Advertisement screen"],
      "dialogue_locked": true,
      "phone_screen": "icon_meelte.png -> splash-screen.jpg -> home-screen.jpg ('Post Ad' button ref, mask third-party logos/badges) -> ad-creaation-1.jpg -> ad-creaation-2.jpg (crop/mask status bar & 5% battery)"
    },
    {
      "time": "18-28s",
      "what_we_see": "Shopkeeper leans in curiously and asks about organizing a New Year party/celebration. Customer switches smoothly to the Events tab ('Host Event') and shows the real Create Event screen scrolling through Event Details, Event Settings, and Create Event button.",
      "beat_intent": "Expand awareness from shop offers to local New Year parties, music nights, and celebrations via Create Event.",
      "key_facts_to_land": ["New Year party, music night ya special celebration", "Apna event create karo aur aas-paas ke logon tak pahunchao", "Show real Create Event screen"],
      "dialogue_locked": true,
      "phone_screen": "event.jpg ('Host Event' button ref, mask past listing/Tea point/Nov date/clock time/₹12) -> event-creaation-1.jpg -> event-creaation-2.jpg (crop/mask status bar & 39% battery)"
    },
    {
      "time": "28-38s",
      "what_we_see": "Warm medium two-shot across the festive counter. Shopkeeper has an 'aha!' grin holding his phone up beside the decorations; Customer gives an encouraging thumbs-up/nod. Clean framing with celebratory #FEA711/#743BAA depth.",
      "beat_intent": "Deliver the memorable New Year punchline tying physical shop prep to digital discovery today.",
      "key_facts_to_land": ["Sirf dukaan mein nahi, meelTe par bhi taiyaari", "Calendar badalne ka wait mat karo, aaj se shuru karo"],
      "dialogue_locked": true,
      "phone_screen": "None"
    },
    {
      "time": "38-45s",
      "what_we_see": "Both characters smile warmly and look straight at the camera as subtle festive #FEA711 & #743BAA fireworks sparkle in the background. Post-production end card fades in with real meelTe logo asset, reserved wordmark zone ('meelTe'), fireworks FX, and official App Store & Google Play badges.",
      "beat_intent": "Festive New Year CTA encouraging immediate posting of offers/events and app download.",
      "key_facts_to_land": ["Kal se naya saal, aaj se naye mauke", "Post offers & events on meelTe", "Download meelTe today", "Logo + fireworks + store badges"],
      "dialogue_locked": true,
      "phone_screen": "Post-production end card: real icon_meelte.png + 'meelTe' wordmark lockup + official App Store & Google Play badges"
    }
  ],
  "scene_context": {
    "shop_category_jargon": ["counter", "naya stock", "decoration", "festive display", "special discounts"],
    "relationship_dynamic": "Friendly regular customer dropping by a neighbourhood shopkeeper's counter during New Year's Eve prep.",
    "owner_objection": "He forgot online posting while doing physical shop prep, then wonders if events/parties also fit."
  },
  "transitions": [
    "Scene 1 -> 2: Whip pan / quick cut on Shopkeeper's confused forehead slap.",
    "Scene 2 -> 3: Smooth tap-switch cut from Create Advertisement to Events -> Create Event.",
    "Scene 3 -> 4: Crisp match cut back to counter medium two-shot.",
    "Scene 4 -> 5: Soft festive light-burst transition into smiling hero frame + post-production end card."
  ],
  "music": "Playful, upbeat festive percussion/lo-fi groove starting after the comedic scratch/boing SFX in Scene 1, ducking cleanly under brisk dialogue, building softly through Scene 4, and lifting brightly with subtle firework pops in Scene 5 end card (ending cleanly at 45s).",
  "on_screen_text": [
    "0-7s: 'OFFER POST KIYA?' (bold #FEA711 pop)",
    "7-18s: 'CREATE ADVERTISEMENT' (#F4EFFD on #743BAA pill)",
    "18-28s: 'CREATE EVENT 🎉' (#F4EFFD on #743BAA pill)",
    "28-38s: 'AAJ SE SHURUAT' (#171923 on #FEA711 strip)",
    "38-45s: End card (real logo + App Store + Google Play badges — post-production only)"
  ],
  "cta_voiceover": "Kal se naya saal, aaj se naye mauke! Apne offers aur events abhi post karein meelTe par. Download meelTe today!",
  "caption": "Naye saal ki taiyaari sirf dukaan tak mat rakho! Apne New Year offers aur celebrations aas-paas ke logon tak pahunchao meelTe par. ✨\n\nAapki dukaan ya group ka New Year plan kya hai — special offer ya celebration event? Comment mein batao!",
  "hashtags": ["#meelTe", "#LocalDiscovery", "#ShopLocal", "#SupportLocal", "#LocalBusiness"],
  "preserved_elements": [
    "100% verbatim dialogue across all 5 scenes",
    "Exact 45s length and 5-scene boundaries (0-7s, 7-18s, 18-28s, 28-38s, 38-45s)",
    "Shopkeeper decorating shop for New Year + confused expression + funny sound effect",
    "Actual meelTe Create Advertisement screen in Scene 2",
    "Actual meelTe Create Event screen in Scene 3",
    "Both characters smiling to camera + verbatim Scene 5 VO + logo, fireworks, App Store & Google Play badges"
  ],
  "added_specifications": [
    { "detail": "reel-styling.md 3D anime/manhwa visual style + brand hex palette", "reason": "Required by AI video prompt styling rule in AGENTS.md / pipeline.md." },
    { "detail": "Fixed character wardrobes, unbranded religion-neutral shop setting, subtle '2027' festive decor", "reason": "Veo cross-clip continuity, shop-name non-collision, and religion-neutral non-negotiable." },
    { "detail": "Exact real screenshot paths & UI masking table (cropping 5%/39% battery status bars, masking third-party logos & past 'Tea point' event)", "reason": "Real-UI fidelity and preventing AI hallucination or leaked test listings." },
    { "detail": "4 × ~10s Gemini/Veo body prompts (strictly NO CTA/badges) + Scene 5 post-production end-card composite spec", "reason": "Respects AI generation clip limits and ensures real logo/store badges are never AI-hallucinated." },
    { "detail": "Brisk delivery/pacing warning (151w / 45s = 3.36 w/s; Scene 1 peaks at 4.43 w/s)", "reason": "Honest QA reporting verified via tools/check_script.py because user locked verbatim dialogue and length." },
    { "detail": "Mandatory core hashtags (#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness), no city tags", "reason": "Pipeline non-negotiable #9 + targeted-city rule." }
  ],
  "claims_to_verify": [
    "No invented discount percentages, prices, or offer dates.",
    "Verify already-onboarded merchant vs. self-serve ad/event publishing terms.",
    "Verify 'Upload Advertisement Image' label inside event-creaation-2.jpg.",
    "Supply official horizontal meelTe logo lockup & App Store/Google Play badge assets for Scene 5.",
    "Post on Thursday, 31 December 2026 so 'Kal New Year hai' / 'Kal se naya saal' matches 1 January 2027."
  ]
}
```

## 3. `improved_prompt_text`

Produce a **45-second, 9:16 vertical Hinglish meelTe New Year promotional Reel** (5 scenes locked verbatim: `0–7s`, `7–18s`, `18–28s`, `28–38s`, `38–45s`) in the **`reel-styling.md`** look (*minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling*) using the brand palette (`#FEA711`, `#743BAA`, `#F4EFFD`, `#171923`, `#FFFFFF`). Keep the shop unbranded and religion-neutral with festive New Year lights and subtle `2027` decor. **Scene 1 (`0–7s`):** Comedic hook where a regular Customer catches a Shopkeeper forgetting to post New Year offers on **meelTe** (record-scratch/boing SFX). **Scene 2 (`7–18s`):** Composite the real masked `Create Advertisement` screens (`ad-creaation-1.jpg`, `ad-creaation-2.jpg`, via `home-screen.jpg` `Post Ad` button). **Scene 3 (`18–28s`):** Composite the real masked `Create Event` screens (`event-creaation-1.jpg`, `event-creaation-2.jpg`, via `event.jpg` `Host Event` button). **Scene 4 (`28–38s`):** Warm counter punchline tying shop prep to digital discovery today. **Scene 5 (`38–45s`):** Smiling two-shot with subtle fireworks + post-production end card displaying the real **meelTe** logo asset, App Store & Google Play badges, and verbatim closing VO. Pronounce **`meelTe`** strictly as **`"milte"`** (Hindi **`"मिलते"`**, soft `त`). Zero invented discounts/prices/cities; add core hashtags only.
