# Visual Direction & AI Video Prompts (v3 — User Feedback Applied) — VID-2026-0021

## Shared Base Block
```text
Aspect Ratio: 9:16 vertical video. Photorealistic, cinematic 4K, 24fps.
Settings:
- Apartment living room & front doorway: Warm, lived-in urban Indian flat with a fabric sofa, coffee table, entry console table, and front doorway.
- Acoustic cafe lounge (religion-neutral): Warm indoor/semi-covered evening cafe lounge lit with golden fairy lights, wooden tables, an easel chalkboard near the stage/wall (left blank for post-production "Acoustic Night" compositing), and a small corner stage with an acoustic guitarist playing softly in the background (no visible brand logos or religious symbols).
Characters & Two Wardrobe States (reuse same character reference images across all shots):
- State A — Pre-change loungewear (living room sofa, 0–7s & 16.5–20s):
  - Varun (Indian male, 23): grey hoodie and sweatpants.
  - Sana (Indian female, 22): soft-blue lounge t-shirt and grey joggers.
  - Nikhil (Indian male, 24): charcoal t-shirt and dark lounge joggers.
- State B — Post-change going-out night outfits (apartment montage/doorway 20–24s & lounge 25–35s; NO sunglasses):
  - Varun (Indian male, 23): olive overshirt over crisp white crew-neck t-shirt, dark jeans, and clean white sneakers.
  - Sana (Indian female, 22): classic blue denim jacket over black top, dark jeans, and crossbody bag.
  - Nikhil (Indian male, 24): dark casual bomber jacket over white t-shirt, chinos, and wristwatch.
Rules: NO text overlays, NO logos, NO watermarks, NO sunglasses, NO AI-generated app screens or readable phone UI rendered by AI (use real phone recordings for 7–16.5s; composite "Acoustic Night" chalkboard text cleanly in post).
```

## Shot Prompts (1s–5s Individual Generations Using Character Reference Images)
- **Shot 1A (0–2s) [State A]:** `[Shared Base Block — State A]` Wide low-angle shot of the apartment sofa. Varun, Sana, and Nikhil sit slumped silently in loungewear, faces lit by smartphones (screens away from camera), nobody talking; Varun sighs tiredly.
- **Shot 1B (2–7s) [State A]:** `[Shared Base Block — State A]` Medium shot on the sofa. Sana sits up energetically, locks her phone, and nudges Nikhil toward his smartphone (screen away from camera) with a playful smile.
- **Shot 2B (16.5–20s) [State A]:** `[Shared Base Block — State A]` Medium shot in the living room. Nikhil spins his smartphone (screen away from camera) toward Sana and Varun; all three grin and leap excitedly off the sofa.
- **Shot 3B-1 (20–21s, 1s cut) [State B]:** `[Shared Base Block — State B]` Close-up at ankle level on the apartment floor: Varun's clean white sneakers and dark jeans step firmly onto the floor ready to head out. *(Generate separately using Varun's State B reference image.)*
- **Shot 3B-2 (21–22s, 1s cut) [State B]:** `[Shared Base Block — State B]` Medium shot in the apartment living room/hallway: Sana swings on her classic blue denim jacket over her black top with a quick excited smile. *(Generate separately using Sana's State B reference image.)*
- **Shot 3B-3 (22–23s, 1s cut) [State B]:** `[Shared Base Block — State B]` Medium close-up by the apartment entry table: Nikhil, wearing his dark bomber jacket, straps on a wristwatch and snatches silver apartment keys off the table (no sunglasses). *(Generate separately using Nikhil's State B reference image.)*
- **Shot 3B-4 (23–24s, 1s cut) [State B]:** `[Shared Base Block — State B]` Medium shot right at the open apartment front doorway: Varun, Sana, and Nikhil—all dressed in their State B going-out outfits—land an energetic three-way high-five and step out into the corridor. *(Generate separately using all three State B reference images.)*
- **Shot 3C (25–30s) [State B]:** `[Shared Base Block — State B]` Precede with 1s `"Thodi der baad..."` time-jump card in edit. Warm evening medium shot as Varun, Sana, and Nikhil (State B outfits) walk into the fairy-lit indoor/semi-covered acoustic cafe lounge; an acoustic guitarist strums on a small corner stage beside a blank dark chalkboard *(composite `"Acoustic Night"` in post)*.
- **Shot 4 (30–35s) [State B]:** `[Shared Base Block — State B]` Medium three-shot under warm fairy lights in the acoustic lounge, guitarist and blank chalkboard *(composited `"Acoustic Night"` in post)* softly in the background. Varun looks playfully at Sana and Nikhil as they clink glasses and laugh, phones completely tucked away.

*(Time `7–16.5s` uses real phone recordings only: Play Store `Install` → `Open` [`7–10s`] + **Clip H** `Events` tab search [`10–14s`] + `2.5s` slow zoom & finger tap on the event card [`14–16.5s`].)*
