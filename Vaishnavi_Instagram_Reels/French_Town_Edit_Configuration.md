# 02_Vaishnavi_Pink_Bougainvillea_French_Town_4K.mp4: edit configuration

**Identity: "Pink Bougainvillea."** Soft, dreamy travel-lifestyle.
- A slow 72 BPM pulse.
- Pastel tones with lifted shadows; the pinks held and the greenery cooled toward mint.
- A gentle highlight bloom, like a diffusion filter on the lens.
- Fine grain, no film-projection effects, no text.
- It ends on a hold that fades into a 75 % cream wash.

It shares no look with Ramya's White Town reel (1990s postcard: heavy grain, gate weave, flicker, serif title), even though both were shot in the same streets.

**Final duration:** 20.83 s, 625 frames, 10 shots.

**Client revisions:** the bracelets-on-the-railing detail (DSC08038) was replaced with DSC07967; DSC07974 (close over-the-shoulder look, one of her favourites) was added; the ending walk was shortened from 3.33 s to 1.67 s; and the lipstick is toned from bright red toward the terracotta shade she wore (`scripts/lips.py`, see below).
**Rebuild:** `python3 scripts/render_reel.py scripts/french_town_config.json`.

## Timeline (72 BPM grid, 1 beat = 0.833 s)

| # | In (s) | Dur (s) | Beats | Still | Content | Speed | Camera move (scale) | Transition in | Exposure trim |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.67 | 2 | DSC07962 | Hook: frangipani at her face | 1.0 | 1.00 → 0.93 push | open | −0.20 EV |
| 2 | 1.67 | 2.50 | 3 | DSC08160 | Pink dress swinging under the bougainvillea | **0.85x** | 1.00 → 0.95 | **match cut** (pink flowers → pink dress) | +0.09 EV |
| 3 | 4.17 | 2.50 | 3 | DSC07926 | Walking the tree-lined street | 1.0 | 0.92 → 1.00 pull-out | cut | −0.17 EV |
| 4 | 6.67 | 1.67 | 2 | DSC08138 | Garden wall, hand in her curls | 1.0 | lateral drift at 0.97 | **dissolve 0.50 s** (street → garden) | +0.20 EV |
| 5 | 8.33 | 1.67 | 2 | DSC07967 | Flower in her hair, smiling to camera (replaced the bracelets detail, DSC08038) | 1.0 | 1.00 → 0.95, drift | cut | +0.16 EV |
| 6 | 10.00 | 2.50 | 3 | DSC08048 | Down the steps, dress in motion | **0.8x** | 1.00 → 0.95 | cut | +0.03 EV |
| 7 | 12.50 | 1.67 | 2 | DSC07974 | Close over-the-shoulder look, flower in her hair (added: one of her favourites) | 1.0 | 1.00 → 0.94 | cut | +0.20 EV |
| 8 | 14.17 | 2.50 | 3 | DSC07989 | Hand on her head at the white wall | 1.0 | slow vertical drift at 0.97 | cut | −0.20 EV |
| 9 | 16.67 | 2.50 | 3 | DSC07970 | Flower in her hair, the warmest smile (high point) | 1.0 | 1.00 → 0.90 push | cut | −0.06 EV |
| 10 | 19.17 | 1.67 | 2 | DSC08126 | Walking past the bougainvillea (shortened) | 1.0 | 0.92 → 0.98; hold from 20.53 s, cream fade 20.13–20.83 s | cut | −0.02 EV |

**Transitions:** 7 clean cuts, 1 match cut and 1 soft dissolve. No film dissolve or film hold; those are Ramya's postcard language. Every cut is on a whole beat (QC-verified).

## Lipstick (client request)

"The lipstick shade should be a little less prominent. It was terra cota shade." `scripts/lips.py` runs on each source before the grade (`"lips": true` in the config). Inside the lower half of the detected face box (detection only, no identity), pixels of the lipstick's saturated red are shifted 13° toward orange, saturation ×0.72, value ×0.86, under a soft feathered mask. Teeth, skin, the pink dress and the flowers fall outside the mask, and nothing is moved or reshaped. Shot 1 (no face box: profile behind the flowers) is left as delivered. Checked at 100 % on the 4K frames of shots 5, 7 and 9.

## Grade: an individual profile

| Control | Value | Why |
|---|---|---|
| Exposure | +0.15 EV | Airy |
| Contrast | −8 | Soft, pastel |
| Highlights | −20, soft shoulder | Bright walls keep texture |
| Shadows | +20 | Open, detailed shadows |
| Temperature / Tint | +2 / +4 (rose) | Warm-pink air without an orange cast |
| Saturation / Vibrance | −6 / +8 | Gentle overall; the pinks come through |
| Fade | +8 | Pastel lift |
| Split-tone | shadows (−0.004, +0.006, +0.008) mint, highlights (+0.012, +0.004, +0.006) rose-cream | Cinematic separation: cool green-blue shade against pink light. Eased off on skin |
| Protect | hue 335° ±30°, held at ≥1.04x | The dress and the bougainvillea |
| Mute | hue 100° ±50° at 0.78x; hue 40° ±10° at 0.93x | Foliage recedes; no orange cast |
| Skin limiter | hue 25° ±18° held within 0.97–1.03x | Natural skin |
| Bloom | threshold 0.70, strength 0.22, radius 1.2 % of the crop width | Diffusion-filter softness on highlights only. Midtone and skin detail are untouched |
| Grain | σ 2.4 at 3-px size | Fine |
| Vignette | −4 | Barely there |

No sharpening and no noise reduction are applied.

## Resolution budget

Sony frames at 5304x7952 give 1.49–2.01 source pixels per output pixel. None is upscaled.

## Export (single master)

Same as the beach reel:
- 2160x3840, 30 fps
- HEVC Main 10 yuv420p10le `hvc1`, ABR 45 Mbps (VBV 60 / 120 Mb)
- Rec.709 with the BT.709 matrix stated explicitly
- AAC 48 kHz stereo, 320 kbps encoder setting, silent placeholder
- `+faststart`

## Captions

1. "Pink skies, painted walls, slow afternoons."
2. "Wandering where the bougainvillea grows."
3. "A soft little postcard from Pondichéry."
