# 01_Vaishnavi_Wind_and_Red_Beach_4K.mp4: edit configuration

**Identity: "Wind and Red."** Editorial, windswept portraiture.
- A brisker 90 BPM pulse.
- Crisp contrast, with fine grain and no film effects.
- The red top as the hero colour, separated from a steel-blue sea by a gentle split-tone: cool shadows, warm highlights, eased off on skin.
- No on-screen text.
- It ends on her smile: held, then a slow fade down to 20 %. Never fully black, so it loops cleanly.

**Final duration:** 22.00 s, 660 frames, 10 shots.

**Client revision:** shot 1 (IMG_3181, she disliked the laugh) was replaced with IMG_3082, looking over her shoulder. The photographer delivered IMG_3082 only in black and white, so the colour camera original is used: upright, the beach grade, then a global colour match toward the neighbouring photographer edit IMG_2966 (`VAISHNAVI_BEACH_PRO_PROJECT/scripts/13_colour_from_original.py`). Tone and colour only; nothing reshaped.
**Rebuild:** `python3 scripts/render_reel.py scripts/beach_config.json`.

## Timeline (90 BPM grid, 1 beat = 0.667 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.00 | 3 | IMG_3082 | Hook: looking back over her shoulder, wind in her curls (replaced IMG_3181) | 1.0 | 1.00 → 0.93 push, slight drift | open | +0.20 EV |
| 2 | 2.00 | 2.67 | 4 | IMG_2966 | Wind through her curls | **0.8x** | 0.98 → 0.93, left drift | cut | −0.20 EV |
| 3 | 4.67 | 2.00 | 3 | IMG_2913 | Walking away, looking back; tilt to the sandals | 1.0 | 1.00 → 1.07 pull, tilt | **match cut** (leftward drift) | −0.12 EV |
| 4 | 6.67 | 2.00 | 3 | IMG_2790 | At the painted fishing boat | 1.0 | 1.00 → 0.95 | cut | −0.20 EV |
| 5 | 8.67 | 2.00 | 3 | IMG_2866 | Laughing in the surf | 1.0 | 1.00 → 0.94 | cut | −0.20 EV |
| 6 | 10.67 | 2.67 | 4 | IMG_3139 | The kick and spray | **0.75x** | 0.85 → 0.80 | cut | +0.09 EV |
| 7 | 13.33 | 2.00 | 3 | IMG_2857 | Along the water line, sandals in hand | 1.0 | lateral drift at 0.95 | cut | +0.01 EV |
| 8 | 15.33 | 2.00 | 3 | IMG_2989 | Widest frame, alone against the sea | 1.0 | 0.94 → 1.00 pull-out | **dissolve 0.45 s** | +0.20 EV |
| 9 | 17.33 | 1.33 | 2 | IMG_3127 | Reaching toward the camera | 1.0 | 1.00 → 0.94 | cut | −0.01 EV |
| 10 | 18.67 | 3.33 | 5 | IMG_3270 | Closing smile | 1.0 | 1.00 → 0.90; hold from 21.5 s, fade to 20 % over 21.0–22.0 s | cut | +0.20 EV |

**Transitions:** 8 clean cuts, 1 match cut and 1 dissolve. Every cut is on a whole beat (QC-verified).

**Slow motion** (0.8x, 0.75x) is camera-move pace. The sources are stills, so no frames are interpolated.

## Grade: an individual profile, not shared with any other reel

| Control | Value | Why |
|---|---|---|
| Exposure | +0.1 EV | Overcast light; keep the sky readable |
| Contrast | +14 | Editorial crispness |
| Highlights | −35, soft shoulder above 92 % | Surf and sky keep detail |
| Shadows | +10 | Detail in hair and the hull without lifting blacks much |
| Temperature | −2 | A cooler, neutral sea, so the red stands out |
| Saturation / Vibrance | −10 / +6 | A restrained palette |
| Fade | +3 | A hint only |
| Split-tone | shadows (−0.010, +0.002, +0.012), highlights (+0.010, +0.004, −0.006) | Colour separation: steel-blue depth, warm light. Eased 75 % off on skin |
| Protect | hue 2° ±16°, held at ≥1.06x | The red top is the hero colour |
| Mute | hue 185° ±30° at 0.75x | No turquoise water |
| Skin limiter | hue 25° ±18° held within 0.97–1.03x | Natural skin |
| Grain | σ 2.0 at 2-px size (fine) | Subtle texture only |
| Vignette | −6 | |

No sharpening and no noise reduction are applied. Detail comes from the oversampled source; skin texture is the photograph's own.

## Resolution budget

R8 frames at 4000x6000 give 1.00–1.48 source pixels per output pixel. None is upscaled. IMG_2790 was re-cropped wider (crop width 57 % of the photo) to stay at 1.00.

## Export (single master)

| | |
|---|---|
| Resolution | 2160x3840 (9:16), 30 fps constant |
| Video | HEVC Main 10, yuv420p10le, `hvc1`, libx265 medium, ABR 45 Mbps (VBV 60 / 120 Mb). No SAO, deblock −1, psy-rd 2.0, psy-rdoq 1.5, aq-mode 3 |
| Colour | Rec.709 SDR, BT.709 conversion matrix stated explicitly, tags set |
| Audio | AAC-LC 48 kHz stereo, 320 kbps encoder setting, silent placeholder |
| Container | MP4 `+faststart` |
| Pipeline | Full-res JPEG → Lanczos pre-scale to 1.5x output → float grade → bicubic sub-pixel warp → 16-bit RGB pipe → one encode. No intermediate files |

## Captions

1. "Red, wind and a little bit of salt."
2. "Let the sea do the talking."
3. "Windswept and wonderfully unbothered."
