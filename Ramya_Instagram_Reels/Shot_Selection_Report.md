# Shot selection report: Ramya reels (By the Sea and White Town)

## 1. Sources and the resolution question

| | By the Sea source | White Town source |
|---|---|---|
| File | `RAMYA_BEACH_PROJECT/REEL/ramya_by_the_sea_reel.mp4` | `RAMYA_WHITE_TOWN_PROJECT/REEL/ramya_white_town_reel.mp4` |
| Spec (measured) | 1080x1920, 30 fps, H.264, 9.6 Mbps | 1080x1920, 30 fps, H.264, 9.7 Mbps |
| Length | 25.00 s, 750 frames | 25.63 s, 768 frames |
| Audio | silent AAC track (peak −91 dB): no ocean ambience to keep | silent AAC track (peak −91 dB) |
| Content | 14 hard-cut shots (16 in its storyboard, including 2 dissolves); 0 repeated frames | 14 hard-cut shots (16 in its storyboard); 0 repeated frames |

The brief says the earlier versions were about 512x910. The files in the repository measure 1080x1920. Those 512x910 copies were probably re-compressed by a messaging app on the way.

More importantly, both source reels are slideshows of still photographs, so there is no video footage to upscale. The new reels are rendered from the full-resolution finished photographs behind them:

- **By the Sea:** `RAMYA_BEACH_PROJECT/EDITED_PHOTOS`. Mostly Canon R8 frames at 4000x6000, plus Canon 5D frames (`369A…`) at 3840x5760. These are the photographer's own edits where they exist; the rest are graded with the colour profile learned from those edits.
- **White Town:** `RAMYA_WHITE_TOWN_PROJECT/EDITED_PHOTOS`. Sony frames at 5304x7952, the photographer's edits, byte-identical copies.

Every 4K frame is cropped from those photographs and then downsampled. The pixel budget per shot is in the edit configurations. Every shot has 1.16–2.0 source pixels per output pixel, so **no shot is upscaled**. IMG_3244 (the wide walk with both children) was the one exception at first, needing 0.82; its crop was widened to stay above 1.0.

The source videos were only read for analysis. Nothing was modified.

**Analysis outputs:**
- `analysis/source_analysis.json`: per shot, exposure (mean luma), sharpness (Laplacian variance) and camera-move speed. Per still, size, subject sharpness and clipping.
- Contact sheets in `Contact_Sheets/`:
  - `source_*_shots.jpg`: one frame per shot
  - `source_*_every_0.5s.jpg`
  - `final_*`: the new reels, plus the frames on either side of every cut

**Detection, not identity.** Faces and keypoints come from a pose model and are used only for framing and QC. No face recognition was used. Ramya and the children were already identified in the earlier, user-confirmed classification.

## 2. By the Sea: a family beach diary

The source reel was mostly a fashion sequence (boat, rings detail, twirl) with the children in the middle. The new edit is built as a story: her alone, then the baby, then both children, then her again, then play with her daughter, then walking away together. That gives 4 solo shots and 5 family shots, and neither side dominates.

| Brief slot | Chosen | Why | Considered and dropped |
|---|---|---|---|
| Opening portrait (hook) | IMG_3535 | Reaching toward the camera, smiling. Movement toward the viewer in the first frame. Subject sharpness 618. | IMG_3387: a stronger face, but static |
| Wind-blown close-up, 0.8x | IMG_3384 | Hair across her face, a direct look. The most cinematic close-up in the set (sharpness 714). | IMG_3387: very similar, and only one of the pair is needed |
| Mother and baby (emotional transition) | 369A1161 | Cheek to cheek with the baby. The reel's one dissolve carries the move from solo to family. | 369A1155 (dune grass): soft (40) |
| Baby close-up | IMG_3239 | The baby, thumb in mouth, held in her arms. Her hand keeps her in the shot. | — |
| Mother with both children (wide) | IMG_3244 | Walking the shoreline with the baby on her hip and her daughter beside her. The only frame with all three. | — |
| Solo portrait, slow | IMG_3469 | Eyes closed, face to the breeze, at 0.8x. The quiet breath of the reel. | IMG_3367: soft (149) and a similar mood; IMG_3517: a detail shot |
| Solo movement | IMG_3354 | Arms open in the surf, moving to the right. It sets up the movement match. | IMG_3503 (twirl) and IMG_3527: the same energy, softer |
| Playing with her daughter | IMG_3442 | Running through the waves hand in hand. **Match cut** on the same rightward motion. | IMG_3420: the same moment, less movement. IMG_3561 / IMG_3569: soft (44 / 109) and the daughter turned away |
| Walking away together (close) | IMG_3691 | Hand in hand at the water's edge, the two of them small against the sea. Ends the reel quietly with a small "BY THE SEA". | — |

**Dropped as redundant or weaker:** 3387, 369A1087, 369A1099 (sunglasses, soft), 369A1155, 3297 (rings detail; fashion, not story), 3367, 3420, 3503, 3517, 3527, 3561, 3569.

## 3. White Town: a 1990s French postcard

| Brief slot | Chosen | Why | Considered and dropped |
|---|---|---|---|
| Flower close-up (hook) | DSC07965 | Pink frangipani at her face, red lips, a side glance. Reframed so the blossoms sit beside her face (sharpness 1270). | — |
| Walking down the street | DSC07913 | The tree-lined street, walking toward camera. **Match cut** from the pink blossoms to the floral print of the dress. | DSC07917: same street, sunglasses |
| Portrait with greenery | DSC07952 | Beside the stone Buddha in the green garden. **Film dissolve** from the street to the garden, as the brief asks. | DSC07954: a near-duplicate pose |
| Wooden doorway (architecture) | DSC07897 | The carved wooden door "16". | DSC07900: same door, a near duplicate |
| Staircase, slow | DSC08013 | On the staircase railing at 0.8x. | DSC08022: same staircase, weaker expression |
| (Expression) | DSC08120 | The warmest smile, flower in her hair, at the palm. The emotional peak. | DSC08123 (eyes closed): one palm shot is enough |
| Camera-holding moment | DSC08223 | Behind the camera, shooting back. | DSC08225: the camera is lowered |
| Side-profile close-up | DSC07981 | Profile against the street bokeh. | DSC07976 / DSC07979: sharper (3284 / 2531) but they repeat the same look; 07981 is the cleanest profile |
| Doorway portrait (ending) | DSC08227 | At the carved doorway, camera in hand. Film hold, fade, and a small "WHITE TOWN / Pondicherry". | DSC08114 / DSC08118 (yellow lane): good, but they would make a second location ending |

**Dropped:** DSC07900, 07917, 07954, 07976, 07979, 07982, 08022, 08114, 08118, 08123, 08225. Their beats are already covered by a stronger frame.

## 4. Opening and closing

- **By the Sea** opens on a gesture toward the viewer and closes on mother and daughter walking away. The story goes from "me" to "us".
- **White Town** opens on a detail (the flower) and closes on a held, fading doorway portrait with the place name, like the last photo in an old travel album.

## 5. Limitations

1. **Stills, not video.** There is no real motion. Slow motion (0.8x) is done as a slower camera move. No frames are interpolated, and no stabilisation is needed.
2. **No ambient audio.** The sources carry silent tracks, so there is no ocean sound to preserve. The reels carry a silent AAC 320 kbps placeholder for the song.
3. **The 5D frames (`369A…`)** have no photographer's edit. They use the learned colour profile at 0.75 strength (see `RAMYA_BEACH_PROJECT`). In this reel that is only 369A1161.
4. **Skin-tone QC** samples only faces large enough and not behind sunglasses.
