# Maa Ka Order — Video Script (meelTe App Promotion)

| Field | Value |
|---|---|
| Request ID | VID-2026-0018 |
| Duration | 35s script + 5s end clip (added in post) |
| Platform | Short-form vertical (9:16 Instagram Reels / YouTube Shorts) |
| Language | Hinglish dialogue (5s post-added end clip has standard store-download VO) |
| Spoken `meelTe` count | 4 times in body dialogue (first at `0–10s`) |
| Deliverable type | `script_md` + `script_pdf` — this `.md` and its print copy |
| Video generated | No (Production-ready script with AI video prompts & app recording cues) |
| Verdict | `pending_qa` |
| Revision round | 2 (Rewritten to v3 35s + 5s post-added end clip spec: 4 beats, <= 6w hook, install gap closed, religion-neutral store name `Naya Mod Kirana`, pacing <= 1.50 w/s, AI video prompts added) |
| Known limitations | **Shop name check:** Confirm `"Naya Mod Kirana"` on Google Maps for the specific target city before locking (broad web search found no conflicting major listing). Clip B displays `"Representative offer"` legibly (`>= 1.5s`, readable size) unless kept live in the app. Add targeted city hashtags only when publishing to specific cities. Acted characters are presented as a story, not testimonials. |

---

## 1. Video Objective & Value Proposition

**meelTe App Promotion.** Ensure every viewer clearly understands:
1. **meelTe is our app.**
2. **It helps nearby people see local offers and items with distance tags.**
3. **They can download it from the Play Store and App Store** (via the post-added 5s end clip).

---

## 2. Target Audience

Young adults, sons/daughters living with family, students, and urban residents (18–35) running urgent household errands; neighbourhood kirana merchants.

---

## 3. Hook (0–3s)

Open immediately on the urgent kitchen errand in natural Hinglish (6 words, consistent urgent-errand emotion; establishes both `kheer` and `kesar` before naming):

> **Sunita (urgent):** `"Beta, kheer ke liye kesar chahiye!"`

Paired with Sunita holding a wooden ladle in the kitchen doorway, followed immediately by Kabir's panicked `"Yahan milega kahan?"` on the living room sofa.

---

## 4. Complete Ready-to-Record Script (4-Beat Scene Table)

Duration: 35s script + 5s end clip (added in post)  
Total dialogue word count: **37 words** (Verified via `python tools/check_script.py --strict`; fits 35.0 seconds across 4 beats, with every beat `<= 1.50 words/sec`).  
Spoken "meelTe" count: **4 times** (First spoken at `0–10s`).

**Causal chain:** `Sunita calls from kitchen ("Beta, kheer ke liye kesar chahiye!") -> Kabir panics ("Yahan milega kahan?") -> sister Ananya says to download meelTe ("meelTe download kar, paas mein milega!") -> Kabir taps meelTe icon (10–14s VO: 6w = 1.50 w/s) & Clip B holds cleanly 14–20s on "Search ads" -> "Kesar" -> Naya Mod Kirana (200m, legible "Representative offer" >= 1.5s) -> Kabir jogs to Naya Mod Kirana & buys kesar from Shopkeeper -> "10 minute baad..." (1s card) Sunita smiles in warm relief ("Wah! meelTe se itni jaldi!") -> hard cut at 35s to post-added 5s end clip`.

| Time | What we see | Dialogue | On-screen text | Phone screen |
|---|---|---|---|---|
| **0–10s** | `0–3s`: Sunita peeks from the kitchen doorway holding a wooden ladle beside a steaming pot of kheer. `3–6s`: Cut to Kabir on the living room sofa looking panicked. `6–10s`: Sister Ananya looks up from the side chair and gestures toward Kabir's phone. | **Sunita (urgent):** "Beta, kheer ke liye kesar chahiye!"<br>**Kabir (panicked):** "Yahan milega kahan?"<br>**Ananya:** "meelTe download kar, paas mein milega!" | Maa Ka Order! 🚨<br>meelTe download kar! 📱 | None |
| **10–20s** | `10–14s`: Real app recording of Kabir's thumb tapping the `meelTe` icon, tapping `"Search ads"`, and typing `"Kesar"` (`6w / 4s = 1.50 w/s`). `14–20s`: **Clip B** holds cleanly for **6s** (no VO over key numbers) showing **`Naya Mod Kirana`** (`200m`) and a **legible `"Representative offer"` tag (`>= 1.5s`, readable size)**. | **Kabir (VO, 10–14s):** "meelTe pe abhi check karta hoon!" | Search Ads • 200m 📍<br>**Representative offer** *(legible >= 1.5s)* | **Real meelTe app recording:** 1s thumb tap on `meelTe` icon → **Clip B** (`"Search ads"` bar → `"Kesar"` → **`Naya Mod Kirana • 200m`** clean 6s hold). |
| **20–30s** | `20–23s`: Kabir slips on sandals and jogs down to **`Naya Mod Kirana`** (signboard matching Clip B letter-for-letter). `23–28s`: At the counter, Kabir shows his phone to the **Shopkeeper**, who hands over a small kesar box. `28–30s`: Kabir pays and heads back. | **Kabir (showing phone):** "Bhaiya, meelTe pe dekha, kesar chahiye."<br>**Shopkeeper:** "Bilkul, yeh lijiye fresh box!" | Naya Mod Kirana • 200m | None |
| **30–35s** | `30–31s`: `"10 minute baad..."` time-jump card (1s). `31–35s`: Medium shot in the kitchen — Kabir places the kesar box beside the kheer pot; Sunita opens it and smiles warmly in relief. | **Sunita (relieved):** "Wah! meelTe se itni jaldi!" | 10 minute baad...<br>Mission Pass! ❤️ | None |

*(Note: A fixed 5s "Download meelTe" end clip with logo, Play Store/App Store badges, and standard VO is added in post after 35.0s.)*

---

## 5. AI Video Prompts

*Generated shots provide visual continuity. Generative AI content must be labelled where required by platform policies. No end-card AI prompt is included (5s end clip is added in post).*

### Shared Base Block
```text
Aspect Ratio: 9:16 vertical video. Photorealistic, cinematic 4K, 24fps.
Settings:
- Apartment kitchen & living room: Warm, bright middle-class Indian apartment with a kitchen doorway, simmering pot of kheer on stove, and a nearby living room sofa.
- Neighbourhood kirana counter & exterior: Daytime Indian local grocery shop ("Naya Mod Kirana") with shelves of jars/spices and a wooden counter.
Characters:
- Sunita (Mother): Indian woman, ~48, wearing a simple cotton kurti, holding a wooden cooking ladle.
- Kabir (Son): Indian male, ~22, wearing a casual olive crew-neck t-shirt, holding a smartphone (screen facing away from camera).
- Ananya (Sister): Indian woman, ~20, wearing a casual mustard top, sitting nearby in the living room.
- Shopkeeper: Indian male, ~42, wearing a clean light-blue half-sleeve shirt behind the kirana counter.
Rules: NO text overlays, NO logos, NO watermarks, NO AI-generated app screens or readable phone UI rendered by AI (use real app screen recordings in edit; add "Naya Mod Kirana" signboard cleanly in edit/set dressing).
```

### Shot Prompts
- **Shot 1A (0–3s):** `[Shared Base Block]` Medium shot on the kitchen doorway: Sunita holds a wooden ladle beside a steaming pot of kheer and calls out urgently toward the living room.
- **Shot 1B (3–10s):** `[Shared Base Block]` Whip pan to Kabir sitting on the living room sofa looking panicked while holding his smartphone (screen facing away from camera); Ananya looks up from the side chair and gestures toward his phone.
- **Shot 2 (10–14s lead-in):** `[Shared Base Block]` Brief over-the-shoulder close-up of Kabir looking down at his smartphone (screen facing away from camera) before cutting to the real `meelTe` icon-tap + Clip B screen recording (`14–20s`).
- **Shot 3 (20–30s):** `[Shared Base Block]` Quick cut of Kabir slipping on sandals and jogging down apartment stairs; then daytime shot at `"Naya Mod Kirana"` counter as Kabir shows his phone to the Shopkeeper, who smiles and hands over a small red kesar box, followed by Kabir stepping out of the shop. *(Ensure `"Naya Mod Kirana"` signboard matches Clip B letter-for-letter).*
- **Shot 4 (30–35s):** `[Shared Base Block]` Precede with 1s `"10 minute baad..."` card. Medium two-shot in the kitchen: Kabir places the small kesar box beside the kheer pot, and Sunita smiles warmly in relief.

---

## 6. Voice and Music Notes

- **Brand Pronunciation & Voice Match:** Pronounce "meelTe" as **"milday"** (input phonetic "Milday" into voice tools). Keep written/on-screen spelling strictly as `meelTe`. Generated VO voice and loudness must match the post-added 5s end clip's voice.
- **Music & SFX:**
  - `0–3s`: Soft kitchen pan/simmer ambience.
  - `3–14s`: Crisp tap SFX into a light, upbeat acoustic-folk guitar groove (30% volume).
  - `14–20s`: Clean digital whoosh into Clip B card hold (soft bed under clean hold).
  - `20–34.8s`: Brisk footsteps and kirana counter chime resolving into a warm acoustic chord as Sunita smiles.
- **End Cut (35.0s):** Music ends cleanly at **35.0s** with one short sting (`34.8s–35.0s`). **Hard cut** to the post-added 5s end clip (do not dissolve).

---

## 7. Caption and Hashtags

**Caption:**  
Maa ka order, 10 minute mein. meelTe. 😅  
Mummy ne achanak koi cheez mangwayi ho, toh gali-gali mat bhatko — meelTe ke "Search ads" bar mein type karo aur dekho sabse paas kaunsi dukaan mein mil raha hai.

Download the meelTe app. Now available on Play Store and App Store.

Mummy ne achanak kaunsi cheez mangwayi hai jo dhoondhna mushkil tha? Comment mein bataiye!

#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness

*(Note: Add targeted city hashtags only for the specific cities being targeted when publishing.)*

---

## 8. Other Hook Lines to Test (Alternate Hooks)

1. *"Maa ka order! Milega kahan?!"* (5 words — Errand panic, Son's POV)
2. *"Chaar dukaan ghoomna band karo!"* (5 words — Time-waste contrast)
3. *"Kheer ban rahi, kesar gayab?"* (5 words — Kitchen crisis question)

---

## 9. Notes & Compliance Check

- **Rules Applied (v3 Override):**
  - **Structure (35s + 5s post-added end clip):** 4 beats (`0–10s`, `10–20s`, `20–30s`, `30–35s`), no closing download VO, no end-card row, and no end-card AI prompt in the script. Music ends cleanly at 35s with one short sting and hard cut.
  - **Word & Pacing Budget:** Verified via `python tools/check_script.py --strict`: `37 words` total (`<= 60` max), every beat `<= 1.50 w/s` (`<= 2.0 w/s` limit), `30–35s` payoff `5w / 5.0s = 1.00 w/s` (`<= 8` words), `4` spoken `meelTe` mentions (first at `0–10s`).
  - **Hard Fail & Content Rules Checked:**
    1. *Install gap:* Ananya says `"meelTe download kar, paas mein milega!"` in `0–10s` before Kabir taps the `meelTe` icon in `10–20s`.
    2. *Establishment:* Both `kheer` and `kesar` are established in `0–3s` (seen + spoken) before Kabir searches `"Kesar"`.
    3. *Clip UI payoff:* Clip B shows `"Search ads"`, `"Kesar"`, `Naya Mod Kirana`, and `200m`; all are paid off in `20–35s` with no un-paid-off heart taps or badges.
    4. *Shop name match & religion-neutrality:* Replaced v1 `"Shree Krishna General Store"` with religion-neutral `"Naya Mod Kirana"` (broad web search found no conflicting major listing; confirm on Google Maps for target city before locking). `20–30s` includes customer-shopkeeper counter exchange and does not read shop name aloud.
    5. *Representative offers:* Clip B displays `"Representative offer"` legibly (`>= 1.5s`, readable size); caption does not claim a live deal.
    6. *Seasonal fit:* Kesar kheer is seasonally appropriate for December winter.
    7. *Emotional payoff:* `30–35s` resolves the hook's urgent errand with Sunita's warm relief (`"Wah! meelTe se itni jaldi!"`).
  - **Product Facts:** Offers run by calendar date (12:00 AM to 11:59 PM); no clock times, no footfall/sales/ranking guarantees, no "no return" claims, religion-neutral.

---

## Appendix: Research Summary

- **Original input (from `input-verbatim.md`, brand spelling normalized to `meelTe`):**
  ```text
  "Maa Ka Order" (30 sec)
  •	Hook (0-3s): A mother's call: "Beta, ek cheez leke aana, bahut zaroori hai." The son panics: "Yahan milega kahan?"
  •	Script: He opens meelTe, types the item in the search bar and finds shops with it, each showing its distance. He picks the nearest and is back in 10 minutes. Mother: "Wah!"
  •	Phone screen (clip B): Tap the "Search ads" bar, type, results appear with distance on each card.
  •	CTA: "Maa ka order, 10 minute mein. meelTe."
  ```
- **Goal:** meelTe App Promotion (v3) + Drive Local Discovery & Footfall (Objective 5).
- **Target Audience:** Young adults (18–35) running household errands; neighbourhood kirana merchants.
- **Tone:** Warm, relatable, humorous, affectionate Hinglish.
- **Key Message:** Check `meelTe` to find which nearby shop has what you need and how close it is, instead of wandering street to street.
- **Assumptions & Claims to Verify:** Characters Sunita, Kabir, Ananya, Shopkeeper; item `kesar` for `kheer`; fictional store `Naya Mod Kirana` (`200m`); confirm `Naya Mod Kirana` on Google Maps for target city; Clip B uses real app recording with `"Representative offer"` if illustrative.

---

## Appendix: Production-Ready Improved Prompt

- **Title:** Maa Ka Order (meelTe App Promotion — 35s script + 5s post-added end clip)
- **4-Beat Sheet:** `0–10s` (Sunita's urgent call for kesar, Kabir's `"Yahan milega kahan?"`, Ananya's `"meelTe download kar"`), `10–20s` (10–14s icon tap + VO; 14–20s Clip B `"Search ads"` → `"Kesar"` → `Naya Mod Kirana • 200m` clean 6s hold), `20–30s` (walk to shop + counter exchange with Shopkeeper), `30–35s` (`"10 minute baad..."` 1s card + Sunita's `"Wah! meelTe se itni jaldi!"`).
- **Preserved Elements:** `"Yahan milega kahan?"`, Clip B `"Search ads"` + distance, 10-minute return, `"Wah!"`, and `"Maa ka order, 10 minute mein. meelTe."` in caption.
- **Mandatory Hashtags:** `#meelTe #LocalDiscovery #ShopLocal #SupportLocal #LocalBusiness` (plus targeted city tags only when publishing to specific cities).
