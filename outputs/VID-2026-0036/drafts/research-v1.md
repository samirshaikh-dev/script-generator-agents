# Research Summary — `VID-2026-0036`

- **Original Input (`intent_anchor`):** Preserved verbatim in `outputs/VID-2026-0036/input-verbatim.md`. Core idea: a fresh New Year's Eve local discovery Reel for Wednesday, **30 December 2026** titled *"31st Ka Plan Flop Mat Karo!"*, featuring two friends (**Rohan** & **Kabir**) finding nearby local New Year café offers & events on **meelTe** (`milte` / `"मिलते"`), styled per `reel-styling.md` (*minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling*) with no CTA/end card inside the clips.
- **Observed Facts (from user input & repository files):**
  - Posting date target: **Wednesday, 30 December 2026** (eve of 31st December / New Year's Eve).
  - Prior themes explicitly avoided: *New Year QR poster* (`VID-2026-0034`, `VID-2026-0035`), *Dost Ko Bulao / Coins*, and *App Se Pay*.
  - `reel-styling.md` specifies: `minimalist, high-contrast 3D anime/manhwa aesthetic designed for dramatic storytelling`.
  - Brand voice (`brand/meelte-brand.json`): always spell **`meelTe`**, warm & plain-spoken, community-first, no invented prices/discounts/bookings/superlatives, core hashtags `#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness`.
  - Real UI assets in `mobile-ui-refernce-asset/`:
    - `icon_meelte.png` — orange-to-magenta `M` mark.
    - `splash-screen.jpg` — white splash screen with `M` mark and wordmark.
    - `home-screen.jpg` — top toggle tabs are **`Advertisements`** and **`Events`** (there is no `"Events & Offers"` tab).
    - `event.jpg` — shows a past Bengaluru listing (`Tea point`, November 2026), not a live New Year café/music event.
    - `ad-detail.jpg` — shows `I - FAB` (`ALL FOOTWEAR ALL BAG AND BELT`, `GET UPTO 40% DISCOUNT`, purple **`Directions >`** button), not a live café offer.
- **Goal:** Drive local app participation & awareness (**meelTe** app promotion told through a relatable peer story — discover nearby local `Advertisements` & `Events` for 31st plans).
- **Audience:** Young adults / college friends / local hangout planners (20–30s) in Indian cities scrolling on the eve of 31st December without a finalized plan.
- **Tone:** Energetic, relatable, warm, playful **Hinglish** — peer-to-peer banter, zero corporate or ad-brochure language.
- **Key Message:** Your 31st plan doesn't need endless group-chat scrolling — local `Advertisements` and `Events` nearby are easy to browse and navigate to on **meelTe**.
- **Missing Details Resolved:**
  - `duration`: **assumed** `35s script + 5s end clip (added in post)` per `pipeline.md` v3 override (user confirmed `"yes"` to upgrading the 30s draft to full v3).
  - `city_tag`: **assumed** none (pan-India rollout; core hashtags only — no city tag added because no specific listing city was targeted).
  - `install_step`: **assumed** Kabir downloaded `meelTe` on his own phone just before the scene and taps the app icon to launch (`icon_meelte.png` → `splash-screen.jpg` → `home-screen.jpg`).
  - `offer_event_cards`: **assumed** labelled `"Representative offer"` / `"Representative event"` on screen during post-compositing (no live café New Year listing exists in `mobile-ui-refernce-asset/`).
  - `style_override`: **documented** — `reel-styling.md` 3D anime/manhwa aesthetic overrides `brand/meelte-brand.json`'s default flat 2D vector style for AI video prompts.
  - `character_name_note`: **preserved** — `Rohan` & `Kabir` come directly from the user's draft (`Rohan` previously appeared in `VID-2026-0031`; fresh 3D outfits/visuals keep them distinct).
- **Claims to Verify (`claims_to_verify`):**
  1. Any real café New Year offer, live music event, or pricing card composited in post must exist live in the **meelTe** app (with merchant agreement if filmed) — otherwise it must stay explicitly labelled `"Representative offer"` / `"Representative event"`.
  2. Do not claim meelTe books/reserves tables or guarantees prices/seat availability ("budget bhi set", "sab jagah full aur mehenga" removed).
  3. Any caption must not pitch a representative card as a real current deal.
- **Intent Preserved:** `true` — keeps 30 Dec 2026 posting context, Rohan & Kabir, 31st plan FOMO/warning hook, `meelTe` (`milte` / `"मिलते"`) discovery of local `Events` & `Advertisements`, purple `Directions >` tap into a twinkling café, `reel-styling.md` 3D anime/manhwa style, and no CTA/end card in the 3 video clips.
