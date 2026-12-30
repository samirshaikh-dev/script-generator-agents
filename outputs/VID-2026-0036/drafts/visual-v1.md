# Visual Direction & Google Gemini / Veo AI Video Prompts — `VID-2026-0036`

**Styling Applied (`reel-styling.md`):**
> `minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling`

*(Explicit override over `brand/meelte-brand.json`'s default flat 2D vector illustration treatment, documented in Notes & Compliance Check.)*

## Beat-by-Beat Visual Direction & Overlays (Post-Production Only)

| Beat | Shot & Camera | Expression / Delivery | Transition | On-Screen Text (Post-Production) | Music & SFX |
| --- | --- | --- | --- | --- | --- |
| `0-10s` | Fast push-in (`0-3s`) to eye-level medium two-shot; slight rack focus down to Kabir's phone screen (`5-10s`). | Rohan stressed/anxious scrolling; Kabir relaxed, reassuring tap on shoulder. | Snap zoom / rack focus | `0-3s`: `"31st KA PLAN FLOP?"` (`#FEA711` bold pop on `#171923` shadow) | Subtle record scratch → crisp notification ding → upbeat lo-fi hip-hop groove drops |
| `10-20s` | Steady over-the-shoulder push-in (`10-16s`) → locked static clean hold (`16-20s`, **4.0s zero dialogue**). | Focused calm VO; quick reaction glance at Rohan's widening eyes at `18-20s`. | Smooth OTS push-in | `10-16s`: `"ADVERTISEMENTS • EVENTS"` (`#F4EFFD` on `#743BAA` pill); `16-20s`: `"Representative offer / event"` small clear label | Crisp UI tap → soft dip in music bed during 4s clean hold |
| `20-30s` | Tight thumb tap on purple `Directions >` → whip-swipe into warm, fairy-lit local café medium-wide shot. | Relieved smiles; warm inviting nod from Café Host placing steaming chai & snacks. | Clean horizontal swipe transition | `20-25s`: `"DIRECTIONS → SEEDHA PAHUNCHO"` (`#171923` on `#FEA711` accent strip) | Upbeat groove lifts, gentle café ambience, warm chime on arrival |
| `30-35s` | Uncluttered medium two-shot clinking warm cups, crisp negative space. | Pure relief, joy, relaxed laughter — resolving Beat 1's flop-plan stress. | Clean hold at `35s` → hard cut to post-added 5s end clip (no dissolve) | `30-35s`: `"31st SORTED"` (`#FFFFFF` bold on clean shadow) | One short crisp musical sting right at `35s` |

---

## AI Video Prompts (Google Gemini / Veo — 3 × 10s Clips)

> **STRICT RULES:**
> 1. **NO CTA, NO store badges, and NO end card** inside any of the 3 prompts (the 5s download end clip is added separately in post).
> 2. **NO garbled AI text / real app UI hallucination:** Keep phone screens locked via image-to-video reference or blank `#00FF00` green screen for clean post-compositing of exact screenshots from `mobile-ui-refernce-asset/`.
> 3. **Real UI Reference Warnings:**
>    - `mobile-ui-refernce-asset/home-screen.jpg` has top tabs **`Advertisements`** and **`Events`** (never label it `"Events & Offers"`).
>    - `mobile-ui-refernce-asset/event.jpg` shows a past Bengaluru listing (`Tea point`, November 2026) — **do not ship unmodified** as a live New Year event.
>    - `mobile-ui-refernce-asset/ad-detail.jpg` shows `I - FAB` (`ALL FOOTWEAR ALL BAG AND BELT`, `GET UPTO 40% DISCOUNT`, purple **`Directions >`** button) — **layout reference ONLY**; post-composite a live merchant-approved New Year café listing or clearly label **`Representative offer` / `Representative event`**.

### Shared Continuity Notes (Locked Bible)

- **Aspect Ratio & Style (`reel-styling.md`):** 9:16 vertical, **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** — crisp cel-influenced 3D shading, clean expressive silhouettes, uncluttered backgrounds, dramatic rim lighting.
- **Brand Color Palette Lock (`brand/meelte-brand.json` tokens):**
  - Primary Accent / Rim Light: **Orange `#FEA711`**
  - Brand Anchor / Cool Night Shadow: **Purple `#743BAA`**
  - Highlights / Soft Glow: **Lavender `#F4EFFD`** & **White `#FFFFFF`**
  - Deep Outlines / Shadows: **Charcoal `#171923`** *(avoid muddy black `#000000`)*
- **Locked Setting & Spatial Flow:**
  - **Street (Clip 1, `0-10s`):** Minimalist, twinkling evening Indian market street decorated for New Year with clean warm `#FEA711` fairy lights and deep `#743BAA` / `#171923` architectural shadows; a clean glowing **`30 December`** wall/stall calendar visible subtly behind.
  - **Café Interior (Clip 3, `20-30s`):** Unbranded, cozy local café interior bursting with warm `#FEA711` fairy lights, wood-grain tables with steaming ceramic chai/coffee cups and festive snack plates, minimalist smiling background diners, crisp depth of field.
- **Locked Character Bible (EXACT same faces, hair, builds & outfits across all 3 clips):**
  - **Rohan:** Early 20s Indian young man, expressive sharp anime/manhwa eyes, messy textured dark charcoal hair, lean build, wearing an **amber-orange (`#FEA711`) utility jacket over a charcoal (`#171923`) crew-neck tee and dark slim jeans**.
  - **Kabir:** Early 20s Indian young man, calm confident grin, neat wavy dark hair, slim-average build, wearing a **deep purple (`#743BAA`) zip hoodie over a soft lavender (`#F4EFFD`) tee and dark joggers**, holding a **matte black smartphone**.
  - **Café Host (Clip 3):** Friendly late-20s Indian barista/host in a **charcoal (`#171923`) apron over a crisp white (`#FFFFFF`) rolled-sleeve shirt**.
- **UI Reference Lock (`mobile-ui-refernce-asset/`):** Deep royal-purple to plum gradient (`#2D1259` → `#743BAA`), orange-magenta `M` logo mark (`icon_meelte.png`), top toggle pills **`Advertisements`** and **`Events`** (`home-screen.jpg`), single-column rounded cards with yellow-gold (`#FEA711`) badges, purple **`Directions >`** CTA pill (`ad-detail.jpg` layout), bottom floating nav bar (`Search | Chat | Interest | SS`).
- **Voiceover & Brand Pronunciation Lock:** Energetic, natural peer-to-peer **Hinglish**. Pronounce **`meelTe`** strictly as **`"milte"`** (Hindi **`"मिलते"`**, soft `त` sound — rhymes with *"dil-te"*, NOT `"milday"` or `"mil-day"`). Keep spelling **`meelTe`** in text overlays and captions.

### Clip 1 (0–10s) — Hook, Stress & App Launch

> **UI Reference Required:** `[ATTACH: mobile-ui-refernce-asset/icon_meelte.png -> mobile-ui-refernce-asset/splash-screen.jpg -> mobile-ui-refernce-asset/home-screen.jpg]` *(or render phone screen flat matte-black / `#00FF00` for clean post-compositing)*
>
> **Prompt:** 10-second vertical 9:16 video in a **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). Deep dramatic `#171923` and `#743BAA` evening shadows contrasted sharply against warm `#FEA711` fairy-light rim lighting on a clean, uncluttered Indian market street decorated for New Year, with a soft glowing `30 December` calendar element in the background. **Characters:** **Rohan** (early 20s, expressive anime eyes, messy dark hair, amber-orange `#FEA711` utility jacket over charcoal `#171923` tee, dark jeans) and **Kabir** (early 20s, neat wavy dark hair, calm grin, deep purple `#743BAA` zip hoodie over lavender `#F4EFFD` tee, dark joggers, matte black phone). **(0–3s)** Fast dramatic push-in on **Rohan** looking anxiously stressed while thumb-scrolling generic blurry chat bubbles on his phone; anxious Hinglish dialogue: *"Kal 31st — plan flop hoga?"* **(3–10s)** **Kabir** steps smoothly beside him, taps Rohan's shoulder reassuringly, holds up his own matte black phone displaying the **meelTe** app ready/installed, and taps the orange-magenta `M` **meelTe** icon (`icon_meelte.png` → `splash-screen.jpg` → `home-screen.jpg`). Natural Hinglish dialogue (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): *"Arre, mere phone pe abhi milte download kiya—chalo icon tap kar!"* Clean uncluttered framing; leave clean top negative space for post-added text overlay. **SFX:** subtle record scratch, soft notification ping, crisp upbeat lo-fi hip-hop groove dropping in. **NO text overlays rendered by AI, NO store badges, NO CTA, NO end card.**

### Clip 2 (10–20s) — Real App Tabs & 4s Silent Clean Hold

> **Image-to-Video Reference Lock:** Start from **`[REF: Clip 1 final frame at 10s]`** + **`[ATTACH: mobile-ui-refernce-asset/home-screen.jpg -> mobile-ui-refernce-asset/event.jpg -> mobile-ui-refernce-asset/ad-detail.jpg]`** *(or blank `#00FF00` screen for exact UI tracking in post).*
>
> **Prompt:** 10-second vertical 9:16 video continuing **seamlessly from Clip 1's final frame** in the exact same **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). Same evening market street glowing softly out of focus with warm `#FEA711` fairy lights and deep `#743BAA` / `#171923` shadows. Same **Rohan** (amber-orange `#FEA711` utility jacket) and **Kabir** (deep purple `#743BAA` zip hoodie). **(10–16s)** Clean, steady over-the-shoulder push-in onto **Kabir's** matte black smartphone displaying the deep purple **meelTe** UI (**`home-screen.jpg`** showing **`Advertisements`** and **`Events`** toggle tabs, sliding to **`event.jpg`**). Natural Hinglish VO (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): *"milte ke Advertisements aur Events tabs mein paas ke plans dekho."* **(16–20s)** **Locked silent 4.0s clean hold** (zero dialogue, soft music dip) keeping the phone card crisp and readable (reserved for post-compositing a warm local café **`Representative offer / event`** card with steaming chai-snacks photo and purple **`Directions >`** button matching `ad-detail.jpg` layout), with a quick rack-focus reaction glimpse at **Rohan's** widening, excited anime eyes nodding yes at `19–20s`. **NO raw `I - FAB` or `Tea point` text invented by AI, NO text overlays rendered by AI, NO CTA, NO end card.**

### Clip 3 (20–30s) — Directions Tap & Fairy-Lit Café Arrival

> **Image-to-Video Reference Lock:** Attach **`[REF: Clip 1 Rohan & Kabir character still]`** + **`[REF: Clip 2 phone frame at 18s]`** so character faces, hair, outfits, and lighting match **100% identically**.
>
> **Prompt:** 10-second vertical 9:16 continuation in the exact same **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). **(20–22s)** Close-up thumb tap on the glowing purple **`Directions >`** pill at the bottom of Kabir's phone screen, triggering a crisp horizontal light-streak swipe transition (`#FEA711` → `#743BAA`). **(22–30s)** Both **Rohan** (amber-orange `#FEA711` utility jacket over charcoal `#171923` tee) and **Kabir** (deep purple `#743BAA` zip hoodie over lavender `#F4EFFD` tee) step inside a cozy, unbranded local café glowing richly with warm `#FEA711` fairy lights, deep `#743BAA` evening window accents, and happy minimalist diners around wooden tables with steaming chai/coffee cups and festive snack plates. A welcoming **Café Host** (late-20s Indian barista in charcoal `#171923` apron over crisp white `#FFFFFF` shirt) smiles warmly and slides two steaming cups and a snack plate onto their table. Natural Hinglish dialogue (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): **Rohan:** *"Wah, milte Directions se seedha pahunch gaye!"* **Café Host:** *"Swagat hai, andar aaiye!"* **Kabir:** *"Chai-snacks bhi mast, jagah bhi!"* **Audio:** upbeat lo-fi hip-hop groove lifts warmly, soft café chime. Clean uncluttered composition leaving room for a crisp `30–35s` reaction continuation shot. **NO text overlays rendered by AI, NO store badges, NO CTA, NO end card.**

### Quick Generation Tips

1. **Audio Split & Pronunciation:** Generate clips muted (or mute AI vocal stems) if Gemini/Veo drifts on Hinglish lip-sync or says `"milday"`. Record or synthesize clean Hinglish VO using Devanagari **`"मिलते"`** so all 4 spoken mentions sound soft and match your post-added 5s end clip's voice & loudness.
2. **UI Reference Lock / Screen Replacement (Recommended):** For 100% pixel-accurate **meelTe** purple-gradient UI (`#2D1259` → `#743BAA`), render Clip 1 & 2 phone screens flat `#00FF00` or matte-black and track-composite exact screens from `mobile-ui-refernce-asset/` (`icon_meelte.png`, `splash-screen.jpg`, `home-screen.jpg`, `event.jpg`, and a merchant-approved New Year café card or clearly labelled **`Representative offer / event`** card using `ad-detail.jpg`'s purple **`Directions >`** button layout).
3. **Frame Chaining & 30–35s Payoff:** Chain Clip 1's `10s` frame into Clip 2, and Clip 2's character/phone still into Clip 3. Capture or extend a warm `5s` medium two-shot (`30–35s`) of Rohan & Kabir clinking warm cups smiling (`"31st sorted yaar! Ab har plan milte!"`) with a short sting right at `35s`, then **hard cut** (no dissolve) to your post-added 5s download end clip.
4. **AI Disclosure:** Turn on Instagram/YouTube's **"AI-generated / Altered content"** label when posting.
