# 02_Ramya_White_Town_Final_4K.mp4: edit configuration

**Identity:** a 1990s French travel postcard brought to life. It works like a sequence of old holiday photographs, each one moving a little:
- lifted blacks and muted foliage, with the pinks and the blue dress held;
- heavier grain;
- a faint gate weave and exposure flicker, like a projected print;
- one film dissolve;
- a held, fading last frame with a small serif "WHITE TOWN / Pondicherry".

It is deliberately the opposite of the beach reel, which is clean and minimal.

**Final duration:** 22.50 s, 675 frames, 9 shots.
**Rebuild:** `python3 scripts/render_reel.py scripts/white_town_config.json`.

## Timeline (80 BPM grid, 1 beat = 0.75 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.25 | 3 | DSC07965 | Flower close-up: frangipani at her face (reframed so the blossoms show) | 1.0 | 1.00 → 0.92 push | open | +0.20 EV |
| 2 | 2.25 | 2.25 | 3 | DSC07913 | Walking down the tree-lined street | 1.0 | 0.90 → 1.00 pull-out | **match cut** (pink blossoms → floral print) | −0.20 EV |
| 3 | 4.50 | 2.25 | 3 | DSC07952 | Portrait in the green garden, stone Buddha | 1.0 | 1.00 → 0.95 | **film dissolve 0.60 s** (4.50–5.10), street → garden | +0.07 EV |
| 4 | 6.75 | 2.25 | 3 | DSC07897 | The wooden door "16" | 1.0 | lateral drift at 0.97 | cut (architectural) | 0.00 EV |
| 5 | 9.00 | 3.00 | 4 | DSC08013 | Staircase railing | **0.8x** | 1.00 → 0.94 | cut | −0.20 EV |
| 6 | 12.00 | 2.25 | 3 | DSC08120 | Warmest smile, flower in her hair | 1.0 | 1.00 → 0.92 push | cut | −0.12 EV |
| 7 | 14.25 | 2.25 | 3 | DSC08223 | Behind the camera (character moment) | 1.0 | 1.00 → 0.95 | cut | −0.20 EV |
| 8 | 16.50 | 2.25 | 3 | DSC07981 | Side-profile close-up | 1.0 | 1.00 → 0.94 | cut | +0.20 EV |
| 9 | 18.75 | 3.75 | 5 | DSC08227 | Doorway portrait, camera in hand | 1.0 | 0.90 → 0.97, film hold from 21.70 s | cut | +0.06 EV |

**Ending:**
- Title fades in from 20.25 s (over 0.8 s, to 90 % opacity).
- Film hold from 21.70 s.
- Fade to 20 % brightness over 21.90–22.50 s.

**Transitions:**
- 6 hard cuts
- 1 match cut (flowers → floral dress)
- 1 film dissolve, with an optical-printer bloom at the crossover (+6 % brightness and a warm lift)
- 1 film hold

No speed ramps or modern presets. Every cut is on a whole beat (QC-verified).

## Grade

| Control | Brief | Applied |
|---|---|---|
| Exposure | +0.1 | +0.1 EV |
| Contrast | −5 | −5 |
| Highlights | −25 | −25, with a soft shoulder above 92 % |
| Shadows | +18 | +18 |
| Temperature | +5 | +5 |
| Tint | +2 | +2 (magenta) |
| Saturation | −5 | −5 |
| Vibrance | +10 | +10 |
| Fade | +10 | +10 (blacks lifted 4.5 %, whites lowered 1.5 %) |
| Grain | 18–22 | σ 4.0 at 6-px size (the 1080 setting scaled ×2), midtone-weighted. Clearly heavier than the beach reel |
| Vignette | −8 | −8 |

**Film effects:**
- Gate weave: random walk, σ 0.44 px per frame at 4K, damped 0.85.
- Exposure flicker: σ 0.4 %.

**Colour protections:**
- **Pinks preserved:** hue 335° ±30° is held at ≥1.03x (frangipani, the flower in her hair).
- **Blue dress as anchor:** hue 215° ±25° is exempt from the −5 saturation.
- **Foliage muted:** hue 100° ±50° is reduced to 0.84x.
- **No orange excess:** hue 28° ±14° is reduced to 0.85x. This mainly acts on the saturated teak doors; skin is protected by the limiter below. The first test render kept the doors visibly orange, so this was strengthened from 0.93x.
- **Natural skin:** hue 25° ±18° at low-to-mid saturation is limited to 0.97–1.03x.

No teal-orange split, no beauty filter, no sharpening.

**QC skin check:** median hue 14–24° across the 5 measurable faces. DSC07965 sits at the warm end; it was shot in redder evening light against a dark wall, and that difference is in the photograph.

## Resolution budget

The Sony frames are 5304x7952, giving 1.40–2.01 source pixels per output pixel. Every frame is downsampled; none is upscaled.

## Export (single master)

Same as the beach reel:
- 2160x3840, 30 fps constant
- HEVC Main 10 yuv420p10le `hvc1`, ABR 45 Mbps (VBV 60 / 120 Mb)
- Rec.709 with the BT.709 matrix stated explicitly
- AAC 48 kHz stereo, 320 kbps encoder setting, silent placeholder
- `+faststart`

## Captions

- Primary: **"A little corner of the world, a little piece of forever."**
- Alternatives:
  - "Postcards from a slower kind of life."
  - "Somewhere between old streets and new memories."
  - "A day that felt like another time."
