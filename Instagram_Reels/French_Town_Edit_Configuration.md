# 02_French_Town_Vintage_Reel.mp4: edit configuration

**Final duration:** 20.27 s, 608 frames. The target was 19–21 s. The timeline is 20.25 s; the container rounds up to the AAC frame.
**Mood:** a 1990s French travel postcard. Pinks are preserved, foliage is muted, and there is no orange cast.
**Rebuild:** `python3 scripts/render_reel.py scripts/french_town_config.json`.

## Timeline (80 BPM grid, 1 beat = 0.75 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.25 | 3 | DSC07962 | Hook: pink frangipani at her face | 1.0 | 1.00 → 0.93 push | open | −0.20 EV |
| 2 | 2.25 | 2.25 | 3 | DSC07926 | Walking down the tree-lined street | 1.0 | 0.92 → 1.00 pull-out | **match cut** (pink blossoms → pink dress) | 0.00 EV |
| 3 | 4.50 | 2.25 | 3 | DSC08138 | Bougainvillea wall, hand in her curls | 1.0 | lateral drift at 0.97 | **film dissolve 0.60 s** (4.50–5.10), street → garden | +0.20 EV |
| 4 | 6.75 | 2.25 | 3 | DSC08160 | Full length, dress swinging | **0.85x** | 1.00 → 0.95 push | **match cut** (flowers → floral dress, same wall) | +0.20 EV |
| 5 | 9.00 | 1.50 | 2 | DSC08038 | Insert: bracelets on the railing | 1.0 | 1.00 → 0.95, lateral drift | cut | −0.02 EV |
| 6 | 10.50 | 2.25 | 3 | DSC08076 | Leaning back on the staircase railing | 1.0 | 1.00 → 0.94 push | cut | −0.05 EV |
| 7 | 12.75 | 2.25 | 3 | DSC07989 | Standing portrait at the white wall | **0.8x** | slow vertical drift at 0.97 | cut | −0.20 EV |
| 8 | 15.00 | 3.00 | 4 | DSC07970 | Flower in her hair, warmest smile | 1.0 | 1.00 → 0.90 push | cut | +0.12 EV |
| 9 | 18.00 | 2.25 | 3 | DSC08126 | Final walk past the bougainvillea | 1.0 | 0.92 → 0.98 pull-out | cut | +0.15 EV |

**Soft ending:**
- 0.8 s film hold: the move freezes from 19.45 s.
- "Pondichéry" fades in from 18.25 s, over 0.8 s.
- Fade to 20 % brightness over the last 0.6 s.

**Transitions:**
- 5 hard cuts
- 2 match cuts: flowers → dress and flowers → dress swing
- 1 film dissolve with an optical-printer bloom (+6 % brightness and a warm lift at the crossover)
- 1 film hold

Every cut lands on a whole beat; QC confirmed each one.

**Slow motion:** the sources are stills, so "0.85x" and "0.8x" are camera-move pace, not interpolated frames.

## Grade

| Control | Brief | Applied |
|---|---|---|
| Exposure | +0.1 | +0.1 EV |
| Contrast | −5 | −5 |
| Highlights | −25 | −25, with a soft shoulder above 92 % |
| Shadows | +18 | +18 |
| Temperature | +5 | +5 |
| Tint | +2 | +2 (toward magenta) |
| Saturation | −5 | −5 |
| Vibrance | +10 | +10 |
| Fade | +10 | +10 (blacks lifted 4.5 %, whites lowered 1.5 %) |
| Grain | 18–22 | sigma 4.0 at 3-px size, weighted toward the midtones. Set by eye to the middle of the brief's 18–22, clearly heavier than the beach reel; there is no exact slider conversion |
| Vignette | −8 | −8 |

**Film effects:**
- Gate weave: random walk, σ 0.22 px per frame, damped 0.85.
- Exposure flicker: σ 0.4 %, damped 0.7.

**Colour protections:**
- **Pinks preserved:** hue 335° ±30° is exempt from desaturation and held at ≥1.03x (dress, bougainvillea, frangipani).
- **Foliage muted:** hue 100° ±50° is reduced to 0.84x.
- **No orange cast:** hue 40° ±10° is reduced to 0.93x, so the warm temperature shift doesn't push walls and skin orange.
- **Skin limiter:** hue 25° ±18° is held within 0.97–1.03x.

QC skin check: hue 25° in both measurable faces.

## Typography

- "Pondichéry" in EB Garamond 12 Italic (a vintage serif), 52 px.
- Cream (244, 236, 220) at 90 % opacity with a soft shadow.
- Centred at 14 % from the top: below Instagram's top bar and above her head.
- Last shot only. It is never over her.

## Export

Identical to the beach reel:
- 1080x1920, 30 fps, H.264 High, yuv420p, `-tune grain`, 16/20 Mbps (measured 15.9 Mbps)
- Rec.709 tags
- AAC 48 kHz silent placeholder
- `+faststart`
- Safe zones verified

## Captions

- Primary: **"Some days feel like old photographs."**
- Alternatives: "Lost somewhere in a postcard." / "A little colour from another time." / "The art of wandering."
