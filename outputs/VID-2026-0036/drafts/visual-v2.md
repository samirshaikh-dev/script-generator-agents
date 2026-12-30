# Visual Direction & Google Gemini / Veo AI Video Prompts v2 — `VID-2026-0036`

**Styling Applied (`reel-styling.md`):**
> `minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling`

*(Explicit override over `brand/meelte-brand.json`'s default flat 2D vector illustration treatment, documented in Notes & Compliance Check.)*

## Beat-by-Beat Visual Direction & Overlays (Post-Production Only)

| Beat | Shot & Camera | Expression / Delivery | Transition | On-Screen Text (Post-Production) | Music & SFX |
| --- | --- | --- | --- | --- | --- |
| `0-10s` | Fast push-in (`0-3s`) to eye-level medium two-shot; slight rack focus down to Kabir's phone screen (`5-10s`). | Rohan stressed/anxious scrolling; Kabir relaxed, taps Rohan's shoulder and opens app on **his own** phone. | Snap zoom / rack focus | `0-3s`: `"31st KA PLAN FLOP?"` (`#FEA711` bold pop on `#171923` shadow) | Subtle record scratch → crisp notification ding → upbeat lo-fi hip-hop groove drops |
| `10-20s` | Steady over-the-shoulder push-in (`10-16s`) → locked static clean hold (`16-20s`, **4.0s zero dialogue**). | Focused calm **Kabir (VO)**; quick reaction glance at Rohan's widening eyes at `19-20s`. | Smooth OTS push-in | `10-16s`: `"ADVERTISEMENTS • EVENTS"` (`#F4EFFD` on `#743BAA` pill); `16-20s`: `"Representative offer / event"` small clear label | Crisp UI tap → soft dip in music bed during 4s clean hold |
| `20-30s` | Tight thumb tap on purple **`Directions >`** → whip-swipe into warm, fairy-lit unbranded café medium-wide shot. | Relieved smiles; warm inviting nod from Café Host serving steaming chai & snacks; friends sip & grin. | Clean horizontal swipe transition | `20-25s`: `"DIRECTIONS → SEEDHA PAHUNCHO"` (`#171923` on `#FEA711` accent strip) | Upbeat groove lifts, gentle café ambience, warm chime on arrival |
| `30-35s` | Uncluttered medium two-shot clinking warm cups, crisp negative space. | Pure relief, joy, relaxed laughter — resolving Beat 1's flop-plan stress. | Clean hold at `35s` → hard cut to post-added 5s end clip (no dissolve) | `30-35s`: `"31st SORTED"` (`#FFFFFF` bold on clean shadow) | One short crisp musical sting right at `35s` |

---

## Mandatory Post-Production UI Masking Table (`mobile-ui-refernce-asset/`)

> **CRITICAL (Hard Fail Rule #3 — Clip UI Payoff):** All three real UI screenshots are **layout / tab-chrome references ONLY**. NEVER ship any raw screenshot unmodified into the finished reel.

| Asset File | Keep | MUST Mask / Replace in Post-Production |
| --- | --- | --- |
| `home-screen.jpg` | Purple gradient background, top `M` mark, **`Advertisements`** & **`Events`** toggle pills, bottom nav bar (`Search \| Chat \| Interest \| SS`) | Strip/replace third-party store logos (**DELL, Lenovo, HP** on `Apoorva computers`), **`Silver`** tier badge, **`UPTO 5% OFF`**, **`UPTO 30% OFF`**, **`Bengaluru`** city tag, and unused **heart / comment** icons |
| `event.jpg` | Deep purple gradient theme & **`Events`** active pill chrome | Strip/replace **`Tea point`** listing, past **November 2026** date, **morning clock timestamp** (violates dates-only rule), **`₹12`** price badge, **`Bengaluru`** city tag, and unused **heart (`6`) / comment** icons |
| `event-detailed.jpg` | Deep purple detail sheet, rounded hero photo frame, floating date tile slot, **`Public`** indicator, category/date/location rows (`>`), and bottom **`Interested`** + **`Request to Join`** pills | Strip/replace **`Tea point`** name, **`11 NOV` / `11 Nov 2026`** date, **morning clock-time range**, **`₹ 12`** ticket badge, **`101, Bengaluru, Karnataka, India`**, **`nawaz nawaz`**, **`WORKSHOPS` / `Workshops`**, and unused **share / interest-node** icons — replace with live merchant-approved New Year event or clearly labelled **`"Representative event"`** café meetup |
| `ad-detail.jpg` | Card frame & bottom purple **`Directions >`** button | Strip/replace **`I - FAB`**, **`ALL FOOTWEAR ALL BAG AND BELT`**, **`GET UPTO 40% DISCOUNT`**, **`Dec 5, 2026 – Jul 31, 2027`**, **`MUSTHAFA m`**, and unused **heart (`3`) / comment (`1`) / share** icons — composite either a live merchant-approved New Year café listing or a clearly labelled **`"Representative offer"`** card with warm chai-snacks photo |

*(Editorial Spelling Reminder: Phonetic `"milte"` appears inside the AI video prompt speech quotes **solely** so TTS/Veo pronounces the brand cleanly. Subtitles, on-screen text, and captions MUST always spell **`meelTe`**.)*

---

## AI Video Prompts (Google Gemini / Veo — 3 × 10s Clips)

> **STRICT RULES:**
> 1. **NO CTA, NO store badges, and NO end card** inside any of the 3 prompts (the 5s download end clip is added separately in post).
> 2. **NO garbled AI text / real app UI hallucination:** Prompt blank `#00FF00` / matte-black phone screens for clean post-compositing of masked screenshots per the table above.

### Shared Continuity Notes (Locked Bible)

- **Aspect Ratio & Style (`reel-styling.md`):** 9:16 vertical, **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** — crisp cel-influenced 3D shading, clean expressive silhouettes, uncluttered backgrounds, dramatic rim lighting.
- **Brand Color Palette Lock (`brand/meelte-brand.json` tokens):** Orange **`#FEA711`** (rim light/accents), Purple **`#743BAA`** (brand anchor/shadows), Lavender **`#F4EFFD`** & White **`#FFFFFF`** (highlights), Charcoal **`#171923`** (deep outlines/shadows).
- **Locked Setting & Spatial Flow:**
  - **Street (Clip 1, `0-10s`):** Minimalist twinkling evening Indian market street decorated for New Year with warm `#FEA711` fairy lights and deep `#743BAA` / `#171923` shadows; subtle glowing **`30 December`** calendar backdrop.
  - **Café Interior (Clip 3, `20-30s`):** Unbranded cozy local café bursting with warm `#FEA711` fairy lights, wood-grain tables with steaming ceramic chai/coffee cups and festive snack plates, minimalist smiling diners.
- **Locked Character Bible (EXACT same faces, hair, builds & outfits across all 3 clips):**
  - **Rohan:** Early 20s Indian young man, expressive sharp anime/manhwa eyes, messy textured dark charcoal hair, lean build, **amber-orange (`#FEA711`) utility jacket over charcoal (`#171923`) crew-neck tee and dark slim jeans**.
  - **Kabir:** Early 20s Indian young man, calm confident grin, neat wavy dark hair, slim-average build, **deep purple (`#743BAA`) zip hoodie over soft lavender (`#F4EFFD`) tee and dark joggers**, holding a **matte black smartphone**.
  - **Café Host (Clip 3):** Friendly late-20s Indian barista/host in a **charcoal (`#171923`) apron over a crisp white (`#FFFFFF`) rolled-sleeve shirt**.
- **Voiceover & Brand Pronunciation Lock:** Natural peer-to-peer **Hinglish**. Pronounce **`meelTe`** strictly as **`"milte"`** (Hindi **`"मिलते"`**, soft `त` sound — NOT `"milday"` or `"mil-day"`). Captions/subtitles always spell **`meelTe`**.

### Clip 1 (0–10s) — Hook, Stress & App Launch

> **UI Reference Required:** `[ATTACH: mobile-ui-refernce-asset/icon_meelte.png -> mobile-ui-refernce-asset/splash-screen.jpg -> mobile-ui-refernce-asset/home-screen.jpg]` *(layout/tab-chrome ref ONLY; mask logos/badges in post or render screen flat `#00FF00` for clean composite)*
>
> **Prompt:** 10-second vertical 9:16 video in a **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). Deep dramatic `#171923` and `#743BAA` evening shadows contrasted sharply against warm `#FEA711` fairy-light rim lighting on a clean, uncluttered Indian market street decorated for New Year, with a subtle glowing `30 December` calendar element in the background. **Characters:** **Rohan** (early 20s, expressive anime eyes, messy dark hair, amber-orange `#FEA711` utility jacket over charcoal `#171923` tee, dark jeans) and **Kabir** (early 20s, neat wavy dark hair, calm grin, deep purple `#743BAA` zip hoodie over lavender `#F4EFFD` tee, dark joggers, matte black phone). **(0–3s)** Fast dramatic push-in on **Rohan** looking anxiously stressed while thumb-scrolling generic blurry chat bubbles on his phone; anxious Hinglish dialogue: *"Kal 31st — plan flop hoga?"* **(3–10s)** **Kabir** steps smoothly beside him, taps Rohan's shoulder reassuringly, holds up **his own** matte black phone showing the app downloaded/installed, and taps the orange-magenta `M` icon himself to open it (`icon_meelte.png` → `splash-screen.jpg` → clean masked `home-screen.jpg`). Natural Hinglish dialogue (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): *"Arre, maine apne phone pe abhi milte download kiya — dekh, kholta hoon!"* Leave clean top negative space for post-added text overlay. **SFX:** subtle record scratch, soft notification ping, crisp upbeat lo-fi hip-hop groove dropping in. **NO text overlays rendered by AI, NO third-party logos, NO store badges, NO CTA, NO end card.**

### Clip 2 (10–20s) — Clean Tab Chrome, Event Detail (`event-detailed.jpg`) & 4s Silent Clean Hold

> **Image-to-Video Reference Lock:** Start from **`[REF: Clip 1 final frame at 10s]`** + **`[ATTACH: mobile-ui-refernce-asset/home-screen.jpg -> mobile-ui-refernce-asset/event.jpg -> mobile-ui-refernce-asset/event-detailed.jpg -> mobile-ui-refernce-asset/ad-detail.jpg]`** *(use a blank **`#00FF00` phone screen** in Veo and track-composite the masked real UI layouts in post so zero `Tea point`, `11 NOV`, `nawaz nawaz`, clock timestamps, or `I - FAB` details leak).*
>
> **Prompt:** 10-second vertical 9:16 video continuing **seamlessly from Clip 1's final frame** in the exact same **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). Same evening market street softly out of focus with warm `#FEA711` fairy lights and deep `#743BAA` / `#171923` shadows. Same **Rohan** (amber-orange `#FEA711` utility jacket) and **Kabir** (deep purple `#743BAA` zip hoodie). **(10–16s)** Clean, steady over-the-shoulder push-in onto **Kabir's** matte black smartphone (blank `#00FF00` green screen for post-compositing clean masked **`Advertisements`** and **`Events`** tab chrome from `home-screen.jpg` → `event.jpg`, then tapping into the **`event-detailed.jpg`** layout showing the rounded hero café photo slot, floating date tile, **`Public`** / category / date / location `>` rows, and bottom **`Interested`** + **`Request to Join`** buttons — fully masked & labelled **`"Representative event"`**). Natural Hinglish **Kabir (VO)** (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): *"milte ke Advertisements aur Events tabs mein paas ke plans dekho."* **(16–20s)** **Locked silent 4.0s clean hold** (zero dialogue, soft music dip) keeping the phone steady and readable so viewers clearly see the clean **`"Representative event"`** detail layout (`event-detailed.jpg`, zero unused share/network/price icons) transitioning smoothly at `19–20s` to the matching café **`"Representative offer"`** card (`ad-detail.jpg` layout keeping the glowing purple **`Directions >`** button ready for Clip 3's tap), plus a quick rack-focus reaction glimpse at **Rohan's** widening, excited anime eyes nodding yes. **UI Note:** Do NOT put a `Directions >` pill on the `event-detailed.jpg` screen — keep `event-detailed.jpg`'s real bottom buttons (`Interested` / `Request to Join`) & location row `>`, and reserve the full-width purple `Directions >` button for `ad-detail.jpg`. **NO raw `I - FAB`, `Tea point`, `nawaz nawaz`, `11 NOV`, `DELL/Lenovo/HP`, `₹12`, or clock timestamps rendered by AI; NO text overlays rendered by AI, NO CTA, NO end card.**

### Clip 3 (20–30s) — Directions Tap & Fairy-Lit Café Arrival

> **Image-to-Video Reference Lock:** Attach **`[REF: Clip 1 Rohan & Kabir character still]`** + **`[REF: Clip 2 final phone frame at 20s]`** + **`[ATTACH: mobile-ui-refernce-asset/ad-detail.jpg]`** *(use a blank **`#00FF00` phone screen** in Veo for the `20–22s` tap and composite the masked `"Representative offer"` card keeping ONLY `ad-detail.jpg`'s bottom purple **`Directions >`** button — do NOT reference Clip 2's `18s` `event-detailed.jpg` frame for this tap).*
>
> **Prompt:** 10-second vertical 9:16 continuation in the exact same **minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling** (`reel-styling.md`). **(20–21.5s)** Quick close-up thumb tap on the glowing purple **`Directions >`** pill at the bottom of Kabir's phone screen (masked **`ad-detail.jpg`** `"Representative offer"` layout — keep `event-detailed.jpg`'s `Interested` / `Request to Join` buttons strictly out of this shot), triggering a crisp horizontal light-streak swipe transition (`#FEA711` → `#743BAA`). **(21.5–25s)** Both **Rohan** (amber-orange `#FEA711` utility jacket over charcoal `#171923` tee) and **Kabir** (deep purple `#743BAA` zip hoodie over lavender `#F4EFFD` tee) step inside a cozy, unbranded local café glowing warmly with `#FEA711` fairy lights, deep `#743BAA` evening window accents, and happy minimalist diners around wooden tables with steaming chai/coffee cups and festive snack plates. **Rohan** looks around smiling and says briskly in natural Hinglish (pronounce app name strictly as Hindi **`"मिलते"` / `"milte"`**, soft `त` sound, NOT `"milday"`): *"milte Directions se pahunch gaye!"* **(25–28.5s)** A welcoming **Café Host** (late-20s Indian barista in charcoal `#171923` apron over crisp white `#FFFFFF` shirt) smiles warmly, sets down two steaming cups and a snack plate on their table, and replies warmly in Hinglish: *"Swagat hai, lo garma-garam chai!"* **(28.5–30s)** **1.5s silent buffer:** Rohan & Kabir take a quick sip and grin at each other happily (**only 2 spoken lines / 10 words total so all dialogue finishes cleanly inside 10s**). **Audio:** upbeat lo-fi hip-hop groove lifts warmly, soft café chime. Clean uncluttered composition ready for the `30–35s` payoff shot. **NO raw `I - FAB`, `Tea point`, or unused badges rendered by AI; NO text overlays rendered by AI, NO store badges, NO CTA, NO end card.**

### Quick Generation Tips

1. **Audio Split & Pronunciation:** Generate clips muted (or mute AI vocal stems) if Gemini/Veo drifts on Hinglish lip-sync or says `"milday"`. Record or synthesize clean Hinglish VO using Devanagari **`"मिलते"`** so all 4 spoken mentions match your post-added 5s end clip's voice & loudness. *(Remember: `"milte"` is ONLY for spoken audio — always spell **`meelTe`** in captions, subtitles, and overlays!)*
2. **Pixel-Accurate Masked UI Composite (Required):** Track-composite masked UI onto Clip 1 & 2's flat `#00FF00` phone screens following the **Mandatory Post-Production UI Masking Table** above.
3. **Frame Chaining & 30–35s Payoff:** Chain Clip 1's `10s` frame into Clip 2, and Clip 2's still into Clip 3. Extend/capture a warm `5s` medium two-shot (`30–35s`) of Rohan & Kabir clinking warm cups smiling (`"31st sorted yaar! Ab har plan milte pe!"`) with one short sting at `35s`, then **hard cut** (no dissolve) to your post-added 5s download end clip.
4. **AI Disclosure:** Enable Instagram/YouTube's **"AI-generated / Altered content"** label when publishing.
