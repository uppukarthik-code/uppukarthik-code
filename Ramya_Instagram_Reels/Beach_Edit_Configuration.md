# 01_Ramya_By_The_Sea_Final_4K.mp4: edit configuration

**Identity:** a cinematic family beach diary. It's warm, natural and unhurried, with mostly clean cuts. One dissolve marks the turn from her alone to her family. The only typography is a small "BY THE SEA" in a light, widely spaced sans at the very end.
**Final duration:** 24.00 s, 720 frames, 9 shots.
**Rebuild:** `python3 scripts/render_reel.py scripts/beach_config.json`. The JSON config is the single source of truth.

## Timeline (80 BPM grid, 1 beat = 0.75 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.25 | 3 | IMG_3535 | Opening portrait: reaching toward the camera | 1.0 | 1.00 → 0.93 push | open | +0.10 EV |
| 2 | 2.25 | 3.00 | 4 | IMG_3384 | Wind-blown close-up, hair across her face | **0.8x** | 1.00 → 0.95, slight tilt | cut | +0.20 EV |
| 3 | 5.25 | 2.25 | 3 | 369A1161 | Mother and baby, cheek to cheek | 1.0 | 1.00 → 0.96 | **dissolve 0.50 s** (5.25–5.75) | +0.16 EV |
| 4 | 7.50 | 2.25 | 3 | IMG_3239 | Baby close-up, in her arms | 1.0 | 1.00 → 0.95 | cut | −0.20 EV |
| 5 | 9.75 | 3.00 | 4 | IMG_3244 | Wide: walking the shore with both children | 1.0 | 0.97 → 1.00 pull-out | cut | −0.03 EV |
| 6 | 12.75 | 2.25 | 3 | IMG_3469 | Solo: eyes closed in the breeze | **0.8x** | 1.00 → 0.94 | cut | −0.20 EV |
| 7 | 15.00 | 2.25 | 3 | IMG_3354 | Arms open in the surf, moving right | 1.0 | lateral drift at 0.97 | cut | −0.20 EV |
| 8 | 17.25 | 3.00 | 4 | IMG_3442 | Splashing through the waves with her daughter | 1.0 | 1.00 → 0.95 | **match cut** (rightward motion) | 0.00 EV |
| 9 | 20.25 | 3.75 | 5 | IMG_3691 | Walking away hand in hand; "BY THE SEA" from 21.6 s | 1.0 | 0.90 → 0.97, holds the last 0.6 s | cut | +0.20 EV |

**Scale** is the fraction of the 9:16 base crop shown: below 1.0 is a push in, above 1.0 a pull out. Moves use sine easing with sub-pixel affine sampling.

**Transitions:**
- 7 hard cuts (78 %), 1 match cut and 1 dissolve.
- No zooms, spins or glitches.
- Every cut lands on a whole beat (QC-verified frame by frame).

**Slow motion:** the sources are stills, so 0.8x is camera-move pace. No frames are interpolated, and no stabilisation is needed.

**Exposure trim:** each shot's subject brightness is pulled halfway toward the reel median, clamped to ±0.2 EV. That keeps exposure consistent across the R8 and 5D frames.

## Grade (float maths on the full-resolution still, before downsampling)

| Control | Brief | Applied |
|---|---|---|
| Exposure | +0.2 | +0.2 EV (linear light) |
| Contrast | +8 | +8 |
| Highlights | −30 | −30, with a soft shoulder above 92 % so sky and surf keep detail |
| Shadows | +15 | +15 |
| Temperature | +3 | +3 |
| Saturation | −8 | −8 |
| Vibrance | +8 | +8 |
| Fade | +5 | +5 (blacks lifted 2.3 %, whites lowered 0.8 %) |
| Grain | 10–15 | σ 2.6 at 4-px size (the 1080 setting scaled ×2 for 4K), midtone-weighted. A light grain, judged by eye; slider scales differ between apps |
| Vignette | −5 | −5 |

**Colour protections:**
- **Red floral dress kept vibrant:** hue 355° ±18° is exempt from the −8 saturation and held at ≥1.02x.
- **Blue-grey sea, no turquoise:** hue 185° ±25° is reduced to 0.82x saturation.
- **Natural skin:** hue 25° ±18° is limited to 0.97–1.03x of its original saturation.
- **No HDR look, no added sharpening:** the renderer applies no sharpening at all; detail comes from the 1.2–1.5x oversampled source.

## Resolution budget

| Still | Source | Source px per output px |
|---|---|---|
| IMG_3535 | 4000x6000 | 1.16 |
| IMG_3384 | 4000x6000 | 1.49 |
| 369A1161 | 3840x5760 | 1.43 |
| IMG_3239 | 4000x6000 | 1.27 |
| IMG_3244 | 4000x6000 | 1.06 (crop widened from 0.82 so it isn't upscaled) |
| IMG_3469 | 4000x6000 | 1.24 |
| IMG_3354 | 4000x6000 | 1.52 |
| IMG_3442 | 4000x6000 | 1.48 |
| IMG_3691 | 4000x6000 | 1.41 |

**Every frame is downsampled, never upscaled.**

**Pipeline:**
1. Lanczos pre-scale to 1.5x of the output.
2. Grade in 32-bit float.
3. Sub-pixel bicubic warp into the 2160x3840 frame.
4. A 16-bit RGB pipe to the encoder.

There are no intermediate files and only one lossy step, the final encode.

## Export (single master)

| | |
|---|---|
| Resolution | 2160x3840 (4K vertical, 9:16) |
| Frame rate | 30 fps constant (the source reels are 30 fps) |
| Video | H.265/HEVC Main 10, yuv420p10le, `hvc1` tag, libx265 `-preset medium`, ABR 45 Mbps (VBV max 60 Mbps, 120 Mb buffer). Grain-friendly settings: no SAO, deblock −1, psy-rd 2.0, psy-rdoq 1.5, aq-mode 3 |
| Colour | Rec.709 SDR. The RGB→YUV conversion uses the BT.709 matrix explicitly, and primaries, transfer and matrix are tagged |
| Audio | AAC-LC 48 kHz stereo, encoder 320 kbps, silent placeholder |
| Container | MP4, `+faststart` |

## Captions

- Primary: **"Where little moments become lifelong memories."**
- Alternatives:
  - "A little salt, a little sunshine, a lot of memories."
  - "The happiest moments are often the simplest."
  - "Somewhere, time slowed down."
