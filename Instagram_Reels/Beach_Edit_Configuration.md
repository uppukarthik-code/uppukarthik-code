# 01_Beach_Cinematic_Reel.mp4: edit configuration

**Final duration:** 21.00 s, 630 frames, 9 shots. The target was 20–23 s.
**Mood:** muted coastal film. The red top stays vibrant, the water does not go turquoise, and skin stays natural.
**Rebuild:** `python3 scripts/render_reel.py scripts/beach_config.json`. The configuration is the single source of truth; this page describes it.

## Timeline (80 BPM grid, 1 beat = 0.75 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.25 | 3 | IMG_3181 | Hook: striding out of the waves | 1.0 | 1.00 → 0.93 push | open | +0.20 EV |
| 2 | 2.25 | 3.00 | 4 | IMG_2966 | Wind through her curls, eyes closed | **0.8x** | 0.98 → 0.93, slight left drift | cut | −0.20 EV |
| 3 | 5.25 | 2.25 | 3 | IMG_2913 | Walking away, looking back; tilt to the sandals | 1.0 | 1.00 → 1.07 pull, tilt down | **match cut** (hair → walk, leftward drift) | −0.11 EV |
| 4 | 7.50 | 2.25 | 3 | IMG_2790 | Portrait against the painted fishing boat, direct smile (knee-up crop) | 1.0 | 1.00 → 0.95 push | cut | −0.20 EV |
| 5 | 9.75 | 2.25 | 3 | IMG_2857 | Shoreline walk, sandals in hand | 1.0 | lateral drift at 0.95 | cut | 0.00 EV |
| 6 | 12.00 | 3.00 | 4 | IMG_3139 | Kick through the water | **0.75x** | 0.85 → 0.80 push | cut | +0.08 EV |
| 7 | 15.00 | 2.25 | 3 | IMG_2989 | Standing against the sea (widest) | 1.0 | 0.94 → 1.00 pull-out | **dissolve 0.50 s** (15.00–15.50) | +0.20 EV |
| 8 | 17.25 | 1.50 | 2 | IMG_3127 | Reaching toward the camera, smiling | 1.0 | 1.00 → 0.94 push | cut | −0.01 EV |
| 9 | 18.75 | 2.25 | 3 | IMG_3270 | Closing smile close-up | 1.0 | 1.00 → 0.90 push, holds the last 0.5 s | cut | +0.20 EV |

The scale is the fraction of the source frame shown: below 1.0 is a push in, above 1.0 is a pull out. Every move uses sine easing with sub-pixel affine sampling.

**Transitions:** 7 hard cuts (78 %), 1 match cut and 1 dissolve. This matches the brief's split of 70–80 % clean cuts, one match cut and one subtle dissolve. Every cut lands on a whole beat; QC confirmed each cut frame against the plan.

**Slow motion:** the sources are stills. "0.8x" means the shot travels 80 % of its planned camera move over its length, so it moves visibly slower than the shots around it. No frames are interpolated.

**Exposure trim:** each shot gets an automatic correction so the subject's brightness matches the reel median, clamped to ±0.2 EV, then the global grade goes on top.

## Grade (applied in floating point to the full-resolution still)

| Control | Brief | Applied |
|---|---|---|
| Exposure | +0.2 | +0.2 EV (linear light) |
| Contrast | +8 | +8 |
| Highlights | −30 | −30, with a soft shoulder above 92 % so the sky and surf don't clip |
| Shadows | +15 | +15 |
| Temperature | +3 | +3 |
| Tint | — | 0 |
| Saturation | −8 | −8 |
| Vibrance | +8 | +8 |
| Fade | +5 | +5 (blacks lifted 2.3 %, whites lowered 0.8 %) |
| Grain | 10–15 | sigma 2.6 at 2-px size, weighted toward the midtones. Set by eye to the light end of the brief's 10–15; slider scales differ between apps, so there is no exact conversion |
| Vignette | −5 | −5 (radial, exponent 2.2) |

**Colour protections:**
- **Red top kept vibrant:** hue 2° ±16° is exempt from the −8 saturation and held at ≥1.02x.
- **No turquoise water:** hue 185° ±25° is muted to 0.82x saturation.
- **Natural skin:** a skin limiter keeps hue 25° ±18° within 0.97–1.03x of its original saturation, whatever the global moves do.

QC skin check: hue 23–31°, saturation 28–41 % across the 4 measurable faces. IMG_2790 is the slightly paler, more yellow one: it was shot in flatter overcast light, and the grade leaves skin as the photographer delivered it.

## Export

| | |
|---|---|
| Resolution | 1080x1920 (9:16) |
| Frame rate | 30 fps, constant |
| Video | H.264 High, yuv420p, libx264 `-preset slow -tune grain`, 16 Mbps target / 20 Mbps max. Measured: 15.8 Mbps |
| Colour | Rec.709 primaries, transfer and matrix tagged |
| Audio | AAC 48 kHz stereo, **silent placeholder**, see `Music_Cue_Sheet.md` |
| Container | MP4, `+faststart` (moov before mdat, verified) |
| Safe zones | Eyes are kept below the top 11 % and above the bottom 22 %, and clear of the right-side buttons. QC checked this every 1/3 s. |
| On-screen text | none |

## Captions

- Primary: **"Somewhere between the waves and the wind."**
- Alternative: "The sea, the breeze and a moment worth keeping."

No name on screen, as instructed.
