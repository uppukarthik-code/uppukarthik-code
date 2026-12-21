# Shot selection report: Vaishnavi reels (Beach and French Town)

## 1. What the sources are

The brief names two videos (`VIDEO-2026-12-21-23-56-34.mp4` for the beach and `VIDEO-2026-12-21-23-34-46.mp4` for French Town). Neither file is in the repository or on the linked Drive folders. As agreed, the sources are the two reels made earlier for Vaishnavi:

| | Beach source | French Town source |
|---|---|---|
| File | `VAISHNAVI_BEACH_PRO_PROJECT/REEL/vaishnavi_by_the_sea_reel_photographer_edit.mp4` | `VAISHNAVI_WHITE_TOWN_PROJECT/REEL/vaishnavi_white_town_reel.mp4` |
| Spec | 1080x1920, 30 fps, H.264, 8.8 Mbps | 1080x1920, 30 fps, H.264, 8.8 Mbps |
| Length | 27.50 s, 825 frames | 25.63 s, 768 frames |
| Audio | silent AAC track (peak −91 dB) | silent AAC track (peak −91 dB) |
| Shots | 14 hard-cut shots (+2 dissolves) | 14 hard-cut shots (+2 dissolves) |

Both source reels are slideshows of still photographs with Ken Burns moves. They contain **no live-action footage**. The new reels are therefore rebuilt from the full-resolution finished stills behind them, never from the compressed MP4s:

- Beach: `VAISHNAVI_BEACH_PRO_PROJECT/EDITED_PHOTOS` (photographer's edits, 4000x6000)
- French Town: `VAISHNAVI_WHITE_TOWN_PROJECT/EDITED_PHOTOS` (5304x7952)

This is a second-generation-free rebuild: every frame is rendered from the original JPEG, so there is no recompression loss and the new grade starts from clean pixels.

The analysis is in `analysis/source_analysis.json`. It has per-shot luma, sharpness (Laplacian variance) and motion speed for the source reels, plus face, sharpness and clipping checks on each still. The contact sheets are in `Contact_Sheets/`:

- `source_*_shots.jpg`: one frame per detected shot
- `source_*_every_0.5s.jpg`: a frame every half second
- `final_*_every_0.5s.jpg` / `final_*_cuts.jpg`: the new reels, and the frames on either side of every cut

## 2. Beach: selection

| Brief slot | Chosen still | Why | Rejected alternatives |
|---|---|---|---|
| Hook: walking through waves | IMG_3181 | Striding toward camera out of the surf. Has forward motion, so it reads instantly as a hook. | IMG_2866 (laughing in the surf, the old hook): a static pose with less movement |
| Hair close-up, 0.8x | IMG_2966 | Wind through her curls, eyes closed. The strongest texture shot in the set. | IMG_2845 (sunglasses at the boats): eyes hidden |
| Match cut: hair → walking | IMG_2913 | The hair blows left, and she walks away to the left looking back, so the leftward drift carries through the cut. | — |
| Portrait at the boats (replaces the seated shot) | IMG_2790 | Standing against the painted fishing boat, direct smile, framed knee-up. Same location and mood as the seated frame. | IMG_2834 (seated on the hull): **removed at Vaishnavi's request**, because the seated pose shows her tummy. IMG_2845 (also seated, sunglasses): same issue, and her eyes are hidden |
| Shoreline walk | IMG_2857 | Sandals in hand, looking back along the water line (one of her picks). | — |
| Playful water, 0.75x | IMG_3139 | Kick through the waves, spray in the air (her pick). | IMG_3167 (twirl): too similar in energy, cut for length |
| Standing against the sea (wide) | IMG_2989 | The widest, quietest frame. Gives the reel room to breathe before the close. She is small in this frame, so it is used wide and never pushed in close. | IMG_3031 (dune grass): a different location, breaks continuity |
| Lead-in to the close | IMG_3127 | Reaching toward the camera, smiling. Added so the 17–21 s stretch isn't one photo; it pulls the viewer in just before the close. | — |
| Closing smile | IMG_3270 | Her warmest, closest smile. It closed the old reel as well, because nothing else lands as well. | — |

**Dropped:** IMG_2866, IMG_2845, IMG_3167 and IMG_3031 as redundant; IMG_2834 at Vaishnavi's request. In the old 27.5 s reel these repeated a beat already made by a stronger frame. Cutting to 21 s needed 6 of the 14 to go.

## 3. French Town: selection

| Brief slot | Chosen still | Why | Rejected alternatives |
|---|---|---|---|
| Flower close-up (hook) | DSC07962 | Smelling the pink frangipani. Colour, texture and a face in one frame. | — |
| Street walk | DSC07926 | The tree-lined street, walking to camera. Match cut: the pink blossoms land in the same place in the frame as the pink dress. | DSC07933: same street, closer, less sense of place |
| Film dissolve street → garden | DSC08138 | The bougainvillea wall, hand in her curls. | DSC08171: the same pose and wall; one wall shot is enough before the DSC08160 match cut |
| Bougainvillea full length, 0.85x | DSC08160 | Match cut on the same wall, from flowers to the floral dress swinging. | — |
| Bracelet insert | DSC08038 | Bracelets and rings on the wooden railing. The only detail insert in the set. | — |
| Railing | DSC08076 | Leaning back on the staircase railing. | DSC08048 / DSC08054 (walking the steps): cut for length |
| Standing portrait (slow) | DSC07989 | Hand on her head at the white wall. A clean background and one of the sharpest frames in the set (subject sharpness 1408). | — |
| Flower in hair close-up | DSC07970 | The warmest smile, flower in her hair. | DSC07966: the same moment and slightly sharper (1662 vs 1405), but DSC07970 has the warmer, open smile |
| Final walk, soft ending | DSC08126 | Walking past the bougainvillea. Brings the garden back for a bookend. Not in the old reel; taken from the same edited set. | DSC07974: dark (mean luma 52), a weak last frame |

**Dropped as redundant:** DSC07974, DSC07933, DSC08171, DSC08048, DSC08054 and DSC07966.

## 4. Opening and closing choices

- **Beach** opens on motion (walking out of the surf) and closes on stillness (a close smile held for 0.5 s). The emotional peak is the last shot.
- **French Town** opens on a detail (the flower) and closes wide (a walk-away past the flowers). The ending holds, fades to 20 % and brings in a small "Pondichéry" caption, like the end of a postcard.

## 5. Source limitations

1. **Stills, not video.** There is no real motion to slow down. The brief's slow-motion cues (0.7–0.85x) are done as camera-move pace: a 0.8x shot covers 80 % of the push in the same time. No frames are interpolated or invented.
2. **No ambient sound.** The sources carry a silent AAC track, so there is no wave or street sound to keep or layer.
3. **The two named videos were not found.** If they exist, the edit can be redone from them; the configs in `scripts/` can be pointed at new sources.
4. **French Town opener (DSC07962):** the photographer framed her head against the left edge of the photo. The crop starts at x = 0 and her ear touches the frame edge. Eyes, nose and mouth are inside the frame.
5. **Skin-tone QC** could sample only faces large enough and not behind sunglasses: 4 beach shots and 2 French Town shots.
