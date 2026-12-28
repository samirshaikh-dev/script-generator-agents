# Stage 4B: Visual Direction & AI Video Prompts — VID-2026-0034

## Styling Rule Applied (`reel-styling.md`)

> `minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling`

All three Google Gemini / Veo prompts strictly follow this styling, using the meelTe brand tokens from `brand/meelte-brand.json` (orange `#FEA711`, purple `#743BAA`, lavender `#F4EFFD`, charcoal `#171923`, white `#FFFFFF`) as disciplined high-contrast accents against clean, uncluttered store geometry.

---

## Human-Filmable Shot Direction (`visual_direction`)

```json
{
  "shots": [
    {
      "time": "0-10s",
      "shot": "close-up to medium two-shot",
      "angle": "eye level",
      "expression": "Ramesh: quiet worry; Vijay: calm friendly confidence",
      "delivery": "natural neighbour conversation",
      "scene": "29 DEC calendar and neat festive gift packs on counter -> Ramesh -> Vijay enters with meelTe QR poster -> Ramesh scans QR and taps Install.",
      "transition": "snap push-in on calendar, whip pan to Vijay",
      "phone_screen": "QR scanner -> Play Store / App Store install screen -> mobile-ui-refernce-asset/icon_meelte.png",
      "on_screen_text": "29 Dec — 2 din baaki!",
      "b_roll": ["wall calendar reading 29 DEC", "neatly tied winter gift packs", "hand scanning QR poster"],
      "notes": "Establishes gift packs and install path before opening app in next beat."
    },
    {
      "time": "10-20s",
      "shot": "over-shoulder phone shot -> full-screen UI composite",
      "angle": "slight top-down",
      "expression": "focused, then relieved",
      "delivery": "short, crisp narration finishing by ~15.5s",
      "scene": "Ramesh taps meelTe icon, fills Create Advertisement form (29 Dec – 31 Dec, no clock times), posts offer. Clean static hold 16-20s (~4s) on ad-detail card.",
      "transition": "match cut from icon tap to real screen recording",
      "phone_screen": "mobile-ui-refernce-asset/home-screen.jpg -> ad-creaation-1.jpg -> ad-creaation-2.jpg -> ad-detail.jpg (labelled Representative offer)",
      "on_screen_text": "Representative offer | Valid: 29–31 Dec",
      "b_roll": ["thumb tapping meelTe icon", "static clean hold on ad-detail card"],
      "notes": "Never AI-generate app UI text; composite real screenshots in post."
    },
    {
      "time": "20-30s",
      "shot": "medium tracking shot -> counter two-shot",
      "angle": "eye level",
      "expression": "Customer: pleasant discovery; Ramesh: warm welcoming smile",
      "delivery": "casual, grateful customer exchange",
      "scene": "Customer checks phone, taps purple Directions button, enters store, receives gift pack from Ramesh.",
      "transition": "cut on Directions button tap -> smooth follow into shop",
      "phone_screen": "mobile-ui-refernce-asset/ad-detail.jpg (Directions > button highlighted)",
      "on_screen_text": "Offer dekho, Directions se pahuncho",
      "b_roll": ["finger tapping Directions > button", "handing over gift pack across counter"],
      "notes": "Pays off Directions UI element shown in 10-20s."
    },
    {
      "time": "30-35s",
      "shot": "medium-wide warming to close-up",
      "angle": "eye level",
      "expression": "relief, quiet pride, confident smile",
      "delivery": "warm sigh of relief, <=8 spoken words",
      "scene": "Two customers browsing in background; Ramesh packs a neat festive gift pack and smiles straight to lens.",
      "transition": "hard cut at 35s to post-added 5s end clip (no dissolve)",
      "phone_screen": "None",
      "on_screen_text": "Naya Saal, Nayee Shuruaat",
      "b_roll": ["hands tying ribbon on gift pack", "warm evening shop glow"],
      "notes": "No closing download CTA; emotional payoff resolves 0-3s quiet-shop worry."
    }
  ],
  "music": { "mood": "minimal warm lo-fi", "drops_at": ["16-20s clean UI hold", "35s sting + hard cut"] },
  "editing": "snappy hook cut, calm steady UI hold (4s), smooth walk-in rhythm, clean emotional hold + hard cut at 35s",
  "location": "one neighbourhood general store, natural afternoon/warm evening light",
  "unfilmable_items": []
}
```

---

## AI Video Prompts (Google Gemini / Veo — 3 × 10s Clips)

> **STRICT RULE:** NO CTA, NO download end-screen, and NO end card appear in any of the 3 prompts below. The fixed 5s `"Download meelTe"` end clip is added in post after the `30–35s` beat.

### Shared Continuity Notes

- **Aspect Ratio & Framing:** 9:16 vertical, clean uncluttered compositions with breathing room for top/bottom text overlays.
- **Visual Style (`reel-styling.md`):** Minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling — crisp cel-shaded rim lighting, clean stylized geometry, expressive faces, soft depth-of-field, subtle cinematic camera drift.
- **Color Palette (`brand/meelte-brand.json`):** Disciplined high-contrast balance — deep charcoal (`#171923`) shadows, clean lavender/white (`#F4EFFD` / `#FFFFFF`) shelf surfaces, warm orange (`#FEA711`) key highlights (festive lights, ribbon accents, highlight badges), and rich purple (`#743BAA`) brand UI accents. No neon rainbow clutter, no banned dominant red/teal washes.
- **Setting:** Minimalist stylized Indian neighbourhood general store (signboard reads simply `GENERAL STORE` — no invented business name), neat shelves stocked with winter festive New Year gift/dry-fruit packs, a crisp wall calendar displaying `29 DEC`, and warm December evening rim light through the storefront glass.
- **Fixed Characters (keep identical across all 3 clips):**
  - **Ramesh:** Indian man, early 40s, neat short dark hair, light moustache, wearing a crisp off-white collared shirt under a dark charcoal sweater vest (`#171923`), warm expressive eyes.
  - **Vijay (Padosi):** Indian man, mid-30s, friendly rounded jawline, wearing a muted lavender-grey casual jacket, holding a clean printed poster with a generic QR square and orange/purple accent stripe (no garbled AI text).
  - **Customer:** Young Indian man, late 20s, clean fade haircut, wearing a casual charcoal/orange winter hoodie, carrying a modern matte smartphone.
- **Brand Pronunciation:** In all spoken audio / VO directions, **`meelTe`** MUST be pronounced **`"milte"`** (Hindi **`"मिलते"`** — soft `त` sound, NOT `"milday"`).
- **Audio & UI Aesthetic:** Hinglish natural conversational voices matching a warm neighbourhood tone. Never let the AI invent fake app text — lock real screenshots from `mobile-ui-refernce-asset/` or composite them cleanly in post.

---

### Clip 1 (0–10s) — Quiet Shop Hook & QR Scan

> **Prompt:** 10-second vertical 9:16 video in a minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling, crisp cel-shaded rim lighting, deep charcoal shadows (`#171923`), clean white/lavender shop shelves (`#FFFFFF` / `#F4EFFD`), and warm orange (`#FEA711`) festive bulb highlights. Inside a tidy Indian neighbourhood general store (generic signboard `GENERAL STORE`), neat winter New Year gift packs sit on the foreground counter beside a sharp wall calendar reading `29 DEC`. **(0–3s)** Dramatic slow push-in past the calendar to **Ramesh** (early 40s Indian shopkeeper, crisp off-white shirt, charcoal sweater vest) looking quietly worried across the empty store, saying in natural Hinglish: *"2 din baaki, offer kahan?"* **(3–10s)** Whip-pan right as **Vijay** (mid-30s friendly neighbour, muted lavender-grey jacket) steps in holding a printed QR poster with purple (`#743BAA`) and orange (`#FEA711`) accents. Vijay says warmly: *"Ramesh, QR scan karke meelTe download karo."* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** Ramesh lifts his phone to scan the QR poster and asks skeptically: *"Sach mein log aayenge?"* Vijay nods calmly: *"Aas-paas wale dekhenge."* Screen briefly shows the app icon tile `[ATTACH: mobile-ui-refernce-asset/icon_meelte.png]` **(UI Lock: render the app icon strictly from the attached PNG without altering colors or proportions)**. Bold clean overlay top-safe zone (0–3s): `"29 Dec — 2 din baaki!"`. No logos invented, no watermark, no CTA, no end card.

---

### Clip 2 (10–20s) — Posting the Offer & Clean UI Hold

> **Prompt:** 10-second vertical 9:16 video continuing seamlessly in the exact same minimalist, high-contrast 3D anime/manhwa aesthetic (`reel-styling.md`), matching the previous clip's store interior, warm orange (`#FEA711`) rim light, charcoal shadows (`#171923`), and **Ramesh** (early 40s Indian shopkeeper, off-white shirt, charcoal sweater vest). **(10–15.5s)** Over-the-shoulder close-up of Ramesh holding his matte smartphone behind the counter with festive gift packs softly blurred in the background. His thumb taps to open the app and create a New Year offer (`29 Dec` to `31 Dec`, calendar dates only — no clock times). Spoken Hinglish voiceover: *"meelTe icon dabaya... New Year offer, 29 se 31 Dec set!"* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** `[ATTACH: mobile-ui-refernce-asset/home-screen.jpg]` `[ATTACH: mobile-ui-refernce-asset/ad-creaation-1.jpg]` `[ATTACH: mobile-ui-refernce-asset/ad-creaation-2.jpg]` **(UI Lock: composite or lock these real app screenshots faithfully with zero invented text or third-party brands).** **(16–20s)** Smooth zoom into a crisp, steady, full-frame clean hold (~4 seconds) of the offer detail screen `[ATTACH: mobile-ui-refernce-asset/ad-detail.jpg]` highlighting the purple (`#743BAA`) `Directions >` button at the bottom. Zero dialogue over 16–20s so the viewer can read cleanly. Subtle small pill overlay at top: `"Representative offer | Valid: 29–31 Dec"`. No CTA, no download prompt, no end card.

---

### Clip 3 (20–30s) — Directions Tap & First Customer Walk-In

> **Prompt:** 10-second vertical 9:16 video continuing seamlessly in the exact same minimalist, high-contrast 3D anime/manhwa aesthetic (`reel-styling.md`), high-contrast dramatic evening lighting with warm orange (`#FEA711`) storefront glow and deep charcoal (`#171923`) street shadows. **(20–23s)** Outside on a clean stylized Indian neighbourhood lane, **Customer** (late 20s Indian man, casual charcoal-and-orange winter hoodie) glances at his smartphone showing `[ATTACH: mobile-ui-refernce-asset/ad-detail.jpg]` **(UI Lock: strictly match the attached real screenshot, especially the purple `Directions >` button)** and taps `Directions >`. Bold clean overlay (20–25s): `"Offer dekho, Directions se pahuncho"`. **(23–30s)** Smooth tracking cut into **Ramesh's** store (`GENERAL STORE`, festive gift packs on counter). The Customer walks up to the counter smiling, holding up his phone lightly, and says in natural Hinglish: *"Bhaiya, meelTe pe New Year deal dekhi, map ne rasta dikha diya!"* **(Brand pronunciation: `meelTe` pronounced `"milte"` / Hindi `"मिलते"`, soft `त` sound, NOT `"milday"`.)** Ramesh beams with warm relief, hands over a neatly wrapped New Year gift pack, and replies: *"Aaiye, aapka gift pack taiyaar hai!"* Soft lo-fi warm lighting fills the counter. No CTA, no download badge, no end card.

*(Note: Beat 4 (`30–35s`) is a short 5s live-action/cutaway emotional payoff — Ramesh packing a gift pack with customers browsing behind him, smiling to camera: `"Bas, ab naya saal shaan se manega!"` — trimmed from a short continuation shot or filmed directly, ending with a short sting and **hard cut at 35s** to the post-added 5s download end clip.)*

---

## Quick Generation Tips

1. **Audio & Hinglish Lip-Sync:** If Google Gemini / Veo drifts on Hinglish lip-sync or mispronounces `meelTe` as `"milday"`, mute the generated speech and lay down clean recorded/TTS voiceover in your editor (pronounced `"milte"` / Hindi `"मिलते"`, loudness matched to the post-added 5s end clip).
2. **UI Screenshot Lock / Post Composite:** AI video generators frequently garble phone UI text. Treat the attached `mobile-ui-refernce-asset/*.jpg` screenshots as **exact post-production screen composites** (tracking the phone screen in CapCut/Premiere/After Effects) — especially for the `16–20s` clean 4s hold on `ad-detail.jpg`.
3. **Frame Chaining:** Export the final crisp frame of Clip 1 as the starting image-to-video reference for Clip 2, and keep Ramesh's sweater vest, off-white shirt, `29 DEC` calendar, and gift-pack layout locked across clips.
4. **Platform AI Disclosure:** Enable the platform's **"AI-generated / Altered content"** disclosure label when uploading generated 3D anime/manhwa visuals to Instagram Reels or YouTube Shorts.
5. **Real Poster Asset:** Replace the generic QR graphic in Vijay's hand with the real meelTe Play Store / App Store QR code poster if compositing for live distribution.
