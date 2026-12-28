# Stage 4B (Revised v2): Visual Direction & AI Video Prompts — VID-2026-0034

## Styling Rule Applied (`reel-styling.md`)

> `Realistic cinematic style, small Indian shop in a Gujarat town market, warm evening light, New Year decorations, natural expressions, same character faces and clothes in every scene, no text on screen.`

All three Google Gemini / Veo prompts strictly obey **every** requirement in `reel-styling.md` — including **NO text on screen** inside any AI-generated clip (text overlays are applied strictly in post-production).

---

## Human-Filmable Shot Direction (`visual_direction`)

```json
{
  "shots": [
    {
      "time": "0-10s",
      "shot": "close-up to medium two-shot",
      "angle": "eye level",
      "expression": "Ramesh: natural quiet worry; Vijay: calm friendly warmth",
      "delivery": "natural neighbour conversation",
      "scene": "Small Indian shop in a Gujarat town market, warm evening light, New Year decorations. 29 DEC calendar and neat festive gift packs on counter -> Ramesh -> Vijay enters with QR poster -> Ramesh scans QR and taps Install.",
      "transition": "gentle push-in on calendar, smooth pan to Vijay",
      "phone_screen": "QR scanner -> Play Store / App Store install screen -> mobile-ui-refernce-asset/icon_meelte.png",
      "on_screen_text": "29 Dec — 2 din baaki! (post-production overlay only)",
      "b_roll": ["wall calendar reading 29 DEC", "neatly tied winter gift packs", "warm New Year bunting and fairy lights", "hand scanning QR poster"],
      "notes": "Establishes gift packs and install path before opening app in next beat."
    },
    {
      "time": "10-20s",
      "shot": "over-shoulder phone shot -> full-screen UI composite",
      "angle": "slight top-down",
      "expression": "natural focus, easing into quiet relief",
      "delivery": "short, natural Hinglish finishing by ~15.5s",
      "scene": "Ramesh taps meelTe icon, fills Create Advertisement form (29 Dec – 31 Dec, no clock times), posts offer. Clean static hold 16-20s (~4s) on post-composited offer card.",
      "transition": "match cut from icon tap to real screen recording composite",
      "phone_screen": "Layout references: mobile-ui-refernce-asset/home-screen.jpg -> ad-creaation-1.jpg -> ad-creaation-2.jpg -> ad-detail.jpg (layout ref ONLY; post-composite live listing or Ramesh 'Representative offer', omit unused heart/comment badges)",
      "on_screen_text": "Representative offer | Valid: 29–31 Dec (post-production overlay only)",
      "b_roll": ["thumb tapping meelTe icon", "static clean hold on composited offer card"],
      "notes": "Never AI-generate app UI text; composite real/representative screenshots in post."
    },
    {
      "time": "20-30s",
      "shot": "medium tracking shot -> counter two-shot",
      "angle": "eye level",
      "expression": "Customer: pleasant discovery; Ramesh: warm welcoming smile",
      "delivery": "casual, natural customer exchange",
      "scene": "Evening lane in Gujarat town market: Customer checks phone, taps purple Directions > button, enters shop, receives gift pack from Ramesh.",
      "transition": "cut on Directions button tap -> smooth follow into shop",
      "phone_screen": "mobile-ui-refernce-asset/ad-detail.jpg (layout ref ONLY — purple Directions > button highlighted; post-composite matching Ramesh listing)",
      "on_screen_text": "Offer dekho, Directions se pahuncho (post-production overlay only)",
      "b_roll": ["finger tapping Directions > button", "handing over gift pack across counter"],
      "notes": "Pays off Directions UI element shown in 10-20s."
    },
    {
      "time": "30-35s",
      "shot": "medium-wide warming to close-up",
      "angle": "eye level",
      "expression": "natural relief, quiet pride, genuine warm smile",
      "delivery": "warm sigh of relief, <=8 spoken words",
      "scene": "Two customers browsing in background under warm evening shop glow; Ramesh packs a neat festive gift pack and smiles naturally to lens.",
      "transition": "hard cut at 35s to post-added 5s end clip (no dissolve)",
      "phone_screen": "None",
      "on_screen_text": "Naya Saal, Nayee Shuruaat (post-production overlay only)",
      "b_roll": ["hands tying ribbon on gift pack", "warm evening lights inside Gujarat market shop"],
      "notes": "No closing download CTA; emotional payoff resolves 0-3s quiet-shop worry."
    }
  ],
  "music": { "mood": "minimal warm lo-fi", "drops_at": ["16-20s clean UI hold", "35s sting + hard cut"] },
  "editing": "natural hook pace, steady clean UI hold (4s), smooth walk-in rhythm, warm emotional hold + hard cut at 35s",
  "location": "one small Indian shop in a Gujarat town market, warm evening light, New Year decorations",
  "unfilmable_items": []
}
```

---

## AI Video Prompts (Google Gemini / Veo — 3 × 10s Clips)

> **STRICT RULES:**
> 1. **NO text on screen** inside any AI-generated clip (all Hinglish text overlays, labels, and badges are added strictly in post-production).
> 2. **NO CTA, NO download end-screen, and NO end card** in any of the 3 prompts (the fixed 5s `"Download meelTe"` end clip is added in post after the `30–35s` beat).
> 3. **UI Screenshot Warning (`ad-detail.jpg`):** `mobile-ui-refernce-asset/ad-detail.jpg` is a **UI layout reference only** — the live file contains Shop Name **`I - FAB`**, Item **`ALL FOOTWEAR ALL BAG AND BELT`**, **`GET UPTO 40% DISCOUNT`**, **`Dec 5, 2026 – Jul 31, 2027`**, plus heart (`3`) and comment (`1`) badges. **Never drop it unmodified into Ramesh's reel.** In post-production, either replace it with a real live meelTe New Year listing (with merchant consent) or composite Ramesh's **`Representative offer`** (festive gift pack, `29–31 Dec`, no invented `%` discount), keeping the purple `Directions >` button and omitting unused heart/comment badges.

### Shared Continuity Notes

- **Aspect Ratio & Style (`reel-styling.md`):** 9:16 vertical, **realistic cinematic style** filmed on a handheld 35mm cinema look, natural skin texture, shallow depth of field, authentic subtle grain.
- **Setting & Lighting (`reel-styling.md`):** Small Indian general/kirana shop in a **Gujarat town market**, **warm evening light** (amber incandescent bulb glow and storefront twilight spill), subtle **New Year decorations** (warm string fairy lights, simple festive marigold/paper bunting), neat wooden shelves stocked with winter festive gift/dry-fruit packs. Keep background signage unobtrusive and non-specific (no invented business name).
- **Fixed Characters (same faces and clothes in every scene):**
  - **Ramesh:** Indian man, early 40s, short neatly combed dark hair, light moustache, natural weathered face, warm expressive eyes, wearing a **crisp off-white collared cotton shirt under a dark charcoal knitted sweater vest**.
  - **Vijay (Padosi):** Indian man, mid-30s, friendly rounded face, wearing a **muted lavender-grey casual zip jacket over a plain white tee**, holding a clean printed card/poster with a plain QR square and orange/purple accent stripe (no readable AI-generated text).
  - **Customer:** Young Indian man, late 20s, clean short hair, wearing a **casual dark charcoal winter hoodie**, carrying a matte black smartphone.
- **Expressions:** Completely **natural, grounded, unexaggerated human expressions** — real quiet worry, friendly neighbourly warmth, pleasant surprise, quiet relief.
- **Brand Pronunciation:** In all spoken audio / VO directions, **`meelTe`** MUST be pronounced **`"milte"`** (Hindi **`"मिलते"`** — soft `त` sound, NOT `"milday"`).
- **No Text On Screen:** Zero subtitles, zero captions, zero floating labels, zero watermarks rendered by the video model.

---

### Clip 1 (0–10s) — Quiet Shop Hook & QR Scan

> **Prompt:** 10-second vertical 9:16 video in a **realistic cinematic style**, shot inside a small Indian general shop in a **Gujarat town market** during **warm evening light**, decorated with subtle **New Year decorations** (warm fairy lights and neat festive bunting). Natural 35mm lens look, realistic shadows, zero artificial sheen, **no text on screen**. Foreground counter holds neatly wrapped winter New Year gift packs beside a small desk/wall calendar subtly showing `29 DEC` as a practical prop. **(0–3s)** Gentle cinematic push-in to **Ramesh** (early 40s Indian shopkeeper, exact consistent face, short dark hair, light moustache, off-white collared shirt under dark charcoal knitted sweater vest) looking quietly worried across his empty counter, speaking softly in natural Hinglish: *"2 din baaki, offer kahan?"* **(3–10s)** Natural camera pan right as **Vijay** (mid-30s Indian neighbour, exact consistent face, muted lavender-grey casual zip jacket over plain white tee) steps into the shop entrance holding a clean printed QR square card with subtle purple and orange accents. Vijay speaks warmly: *"Ramesh, QR scan karke meelTe download karo."* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** Ramesh lifts his matte black smartphone to scan the QR card, asking with a natural skeptical expression: *"Sach mein log aayenge?"* Vijay nods calmly: *"Aas-paas wale dekhenge."* Brief close-up of Ramesh tapping to install; phone icon references `[ATTACH: mobile-ui-refernce-asset/icon_meelte.png]` **(UI Lock: icon only in post/composite; keep rest of frame clean)**. **No text on screen, no captions, no watermark, no CTA, no end card.**

---

### Clip 2 (10–20s) — Opening the App & Offer Setup

> **Prompt:** 10-second vertical 9:16 video continuing seamlessly in the exact same **realistic cinematic style**, same small Indian shop in a **Gujarat town market**, **warm evening light**, **New Year decorations**, and **Ramesh** (exact same face, early 40s, off-white collared shirt under dark charcoal knitted sweater vest). **No text on screen** outside the phone screen area. **(10–15.5s)** Natural over-the-shoulder close-up of Ramesh behind the wooden counter holding his matte black smartphone, festive gift packs softly blurred in warm amber light. His thumb taps to open the app and sets up a New Year offer (`29 Dec` to `31 Dec`, calendar dates only — no clock times). Natural Hinglish voiceover: *"meelTe khola... New Year offer, 29 se 31 Dec set!"* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** For **post-production screen replacement / UI layout reference only**: `[ATTACH: mobile-ui-refernce-asset/home-screen.jpg]` `[ATTACH: mobile-ui-refernce-asset/ad-creaation-1.jpg]` `[ATTACH: mobile-ui-refernce-asset/ad-creaation-2.jpg]`. **(16–20s)** Steady, calm 4-second frame holding on the smartphone screen area so editors can composite Ramesh's clean offer card using `[ATTACH: mobile-ui-refernce-asset/ad-detail.jpg]` **as layout reference ONLY** (do NOT render raw `I - FAB` footwear text or `40%` discount; replace in post with live listing or `"Representative offer"` gift-pack card for `29–31 Dec` and omit unused heart/comment badges). Zero dialogue during 16–20s. **No floating text on screen, no subtitles, no CTA, no end card.**

---

### Clip 3 (20–30s) — Directions Tap & Evening Customer Walk-In

> **Prompt:** 10-second vertical 9:16 video continuing seamlessly in the exact same **realistic cinematic style**, set in the same **Gujarat town market** during **warm evening light** with glowing storefronts and subtle **New Year decorations**. **No text on screen.** **(20–23s)** Outside on a lively but calm evening market lane, **Customer** (late 20s Indian man, exact consistent face, casual dark charcoal winter hoodie) glances at his matte black smartphone (screen area reserved for post-compositing `[ATTACH: mobile-ui-refernce-asset/ad-detail.jpg]` **as layout reference ONLY**, showing the purple `Directions >` button matching Ramesh's card), taps `Directions`, and walks warmly toward the glowing shop doorway. **(23–30s)** Smooth handheld tracking shot following the Customer up to the counter where **Ramesh** (exact same face, off-white collared shirt under dark charcoal knitted sweater vest) greets him with a natural, relieved smile. The Customer holds up his phone casually and says in natural Hinglish: *"Bhaiya, meelTe pe New Year deal dekhi, map ne rasta dikha diya!"* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** Ramesh beams naturally, hands over a neatly wrapped festive gift pack across the counter, and replies warmly: *"Aaiye, aapka gift pack taiyaar hai!"* **No text on screen, no captions, no watermark, no CTA, no end card.**

*(Note: Beat 4 (`30–35s`) is a short 5-second realistic cinematic cutaway shot — two customers browsing in the warm background while Ramesh ties a ribbon on a gift pack, exhales with natural relief, and smiles to camera: `"Bas, ab naya saal shaan se manega!"` — ending cleanly at 35s with one short music sting and a **hard cut** to the post-added 5s download end clip.)*

---

## Quick Generation Tips

1. **Zero In-Video Text (`reel-styling.md`):** Keep prompts strictly free of floating text overlays or subtitles. Add the 4 clean Hinglish overlays listed in Script §5 strictly inside your video editor during post-production.
2. **Real `ad-detail.jpg` Layout Warning:** Never ship the raw `mobile-ui-refernce-asset/ad-detail.jpg` (`I - FAB`, `ALL FOOTWEAR ALL BAG AND BELT`, `40% DISCOUNT`, heart `3`, comment `1`) inside Ramesh's general-store reel. Track a clean replacement screen in CapCut/Premiere/After Effects showing either a real live New Year meelTe listing (with merchant permission) or Ramesh's **`Representative offer`** gift-pack card (`29–31 Dec`, no invented `%` discount, purple `Directions >` button, unused heart/comment badges omitted).
3. **Character & Wardrobe Lock:** Generate Clip 1 first, extract sharp reference stills of Ramesh (off-white shirt + charcoal sweater vest) and the Gujarat market shop interior, and feed them as image-to-video reference frames for Clips 2 and 3 so faces, clothes, lighting, and New Year decorations stay identical.
4. **Audio & Brand Pronunciation:** If Veo drifts on Hinglish lip-sync or mispronounces `meelTe` as `"milday"`, replace speech with a clean recorded/TTS Hinglish voiceover (`"milte"` / Hindi `"मिलते"`, soft `त` sound) loudness-matched to the post-added 5s end clip.
5. **Platform AI Disclosure:** Enable Instagram/YouTube's **"AI-generated / Altered content"** label when posting.
6. **QR Poster Asset:** Composite the real meelTe Play Store / App Store QR code poster onto the card in Vijay's hand for live release.
