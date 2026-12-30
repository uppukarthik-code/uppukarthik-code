# Shot selection report: Vaishnavi 4K reels

## 1. Finding the source footage

Every video in the environment was inspected (`ffprobe`: codec, size, frame rate, duration). There are six candidates for Vaishnavi, and **all of them are photo-slideshow reels made earlier in this project.** There is no camera video of her anywhere in the environment.

| File | Spec | Status |
|---|---|---|
| `VAISHNAVI_BEACH_PRO_PROJECT/REEL/vaishnavi_by_the_sea_reel_photographer_edit.mp4` | 1080x1920, 30 fps, 27.5 s | **Used.** The beach set you chose as FINAL (photographer's edits) |
| `VAISHNAVI_WHITE_TOWN_PROJECT/REEL/vaishnavi_white_town_reel.mp4` | 1080x1920, 30 fps, 25.6 s | **Used.** The French Town set you chose as FINAL |
| `VAISHNAVI_BEACH_PROJECT/REEL/vaishnavi_by_the_sea_reel.mp4` | 1080x1920, 30 fps, 26.3 s | Not used: the alternate beach grade you passed over |
| `VAISHNAVI_PROJECT/REEL/vaishnavi_french_colony_reel.mp4` | 1080x1920, 30 fps, 27.5 s | Not used: the alternate French Town set (none of her favourites in it) |
| `Instagram_Reels/01_Beach_Cinematic_Reel.mp4`, `02_French_Town_Vintage_Reel.mp4` | 1080x1920, 20–21 s | Not used: my earlier re-edits of the two FINAL sets |

Ramya's files were not used.

Because the sources are slideshows, the real originals are the photographs behind them. The new reels are rendered from those at full resolution:

- **Beach:** `VAISHNAVI_BEACH_PRO_PROJECT/EDITED_PHOTOS`. Canon R8, 4000x6000; the photographer's edits with the approved waist adjustment.
- **French Town:** `VAISHNAVI_WHITE_TOWN_PROJECT/EDITED_PHOTOS`. Sony, 5304x7952.

Nothing in the source folders was modified.

**Analysis outputs:**
- `analysis/source_analysis.json`: per-shot exposure, sharpness and move speed for both source reels, plus per-still sharpness and clipping.
- Contact sheets in `Contact_Sheets/`:
  - `source_*`: one frame per shot, and one every 0.5 s
  - `final_*`: the new reels every 0.5 s, plus the frames on either side of every cut

**Detection, not identity.** Pose keypoints are used for framing and QC only; no face recognition.

## 2. What kind of footage this is

- **Beach:** fashion and lifestyle portraiture. A red top, wind, surf and painted boats; one person, lots of movement in hair and water.
  - Direction: **"Wind and Red"**, editorial and windswept. A brisker pulse, crisp contrast, and colour separation between the red and a steel-blue sea. It ends on a held smile that fades down.
- **French Town:** travel and lifestyle. A pink dress, bougainvillea, pastel walls, staircases and flowers.
  - Direction: **"Pink Bougainvillea"**, soft and dreamy. A slow pulse, pastel tones, a gentle highlight bloom like a diffusion filter, and a fade to cream.
  - This is deliberately not Ramya's 1990s postcard: no gate weave, no flicker, no heavy grain, no serif title.

## 3. Beach: selection (10 shots)

| Role | Still | Why | Dropped alternatives |
|---|---|---|---|
| Hook | IMG_3082 | Looking back over her shoulder, wind in her curls, smiling. Replaced IMG_3181 at the client's request (she disliked the laugh); colour original, since the photographer's edit is black and white | IMG_3181: dropped |
| Texture | IMG_2966 | Wind through her curls, eyes closed, at 0.8x | IMG_2845: sunglasses, and a seated pose (her preference) |
| Match cut | IMG_2913 | The hair blows left, then she walks away left, looking back | — |
| Place | IMG_2790 | Standing at the painted boat, direct smile. Replaces the seated IMG_2834, which she doesn't want used | IMG_2834 (her request) |
| Joy | IMG_2866 | Laughing in the surf (her pick) | — |
| Energy | IMG_3139 | The kick and spray at 0.75x | IMG_3167 (twirl): soft (subject sharpness 93), and it would show at 4K |
| Line | IMG_2857 | Along the water line, sandals in hand (sharpness 1016) | IMG_2888: back view |
| Space | IMG_2989 | The widest, quietest frame. The one dissolve | IMG_3031 (dune grass): breaks the location |
| Lead-in | IMG_3127 | Reaching toward the camera, pulling the viewer in | — |
| Close | IMG_3270 | Her warmest close smile, held, then a slow fade down | — |

**Not used:** IMG_2834 (her request), 2845, 2888, 2956 (back view), 3031, 3167.

## 4. French Town: selection (10 shots)

| Role | Still | Why | Dropped alternatives |
|---|---|---|---|
| Hook | DSC07962 | Frangipani at her face | DSC07974: dark (mean luma 52); later added as shot 7 |
| Match cut | DSC08160 | Pink flowers become the pink dress swinging under the bougainvillea, at 0.85x | DSC08171: the same wall again |
| Place | DSC07926 | Walking the tree-lined street | DSC07933: same street |
| Dissolve | DSC08138 | Street dissolves into the garden wall, hand in her curls | — |
| Portrait | DSC07967 | Flower in her hair, smiling straight to camera. Replaced the bracelets-on-the-railing detail (DSC08038), which she did not like | DSC08038: hand-only detail, dropped |
| Steps | DSC08054 | On the steps, facing the camera, head up. Replaced DSC08048 at the client's request: looking down, the top of her head showed | DSC08048: dropped; DSC08076: railing |
| Close-up | DSC07974 | Close over-the-shoulder look, flower in her hair. Added at the client's request (one of her favourites) | — |
| Portrait | DSC07989 | Hand on her head at the white wall (sharpness 1408) | — |
| High point | DSC07970 | Flower in her hair, the warmest smile | DSC07966: same moment, less open smile |
| Ending | DSC08126 | Walking past the bougainvillea, then a fade to cream | — |

## 5. Resolution

Source pixels per 4K output pixel at each shot's tightest moment:

- **Beach:** 1.00–1.48. The tightest is IMG_2790, re-cropped wider so it stays at 1.00 rather than being upscaled.
- **French Town:** 1.49–2.01.

**No shot is upscaled.**

## 6. Limitations

1. **No camera video exists.** Motion is a camera move over still photographs; "slow motion" is a slower move, and no frames are interpolated.
2. **No ambient sound** in any source. The audio is a silent placeholder.
3. **DSC07962** (the French Town hook): the photographer framed her head at the photo's own left edge, so an ear touches the frame edge.
4. **Song timestamps are not verified** (see `Music_Cue_Sheet.md`).
