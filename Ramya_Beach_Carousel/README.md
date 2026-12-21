# Ramya: beach carousel (Instagram 4:5), different from the Reel

Six photos of Ramya from the beach shoot, in posting order.
All 390 beach photos of her (alone and with the kids) were ranked (`RANKING.md`). The carousel leaves out every moment or set-up already in her beach Reel (`Ramya_Instagram_Reels/01_Ramya_By_The_Sea_Final_4K.mp4`): reaching to the camera, the windswept close-ups, the baby on the dune grass (and the dunes altogether), the baby close-up, walking the shore with both kids, walking and twirling in the surf, running with her daughter, and the back view holding her daughter's hand.
At your request ("she should not look fat") the selection favours three-quarter turns and portraits over straight-on full-length frames, and full-length frames get the same subtle waist correction as Vaishnavi's sets.

| Slide | File | Photo | Why it sits here |
|---|---|---|---|
| 1 | `UPLOAD/01_369A1205.jpg` | Windswept at the sea, soft smile | Hero: the highest-ranked photo outside the Reel; flattering three-quarter angle |
| 2 | `UPLOAD/02_369A1065.jpg` | Golden-hour portrait, chin on her hand | Warm light, direct gaze |
| 3 | `UPLOAD/03_369A1097.jpg` | Big smile at the wooden catamaran, sunglasses | Backlit and happy |
| 4 | `UPLOAD/04_369A1114.jpg` | Close with the baby, the sea behind | A family moment the Reel does not have |
| 5 | `UPLOAD/05_IMG_3517.jpg` | Looking down at the lace, smiling | Intimate close-up |
| 6 | `UPLOAD/06_369A1087.jpg` | Arms open at the water line | Full-length ending |

The Reel uses IMG_3535, IMG_3384, 369A1161, IMG_3239, IMG_3244, IMG_3469, IMG_3354, IMG_3442 and IMG_3691.

`carousel_preview.jpg` shows all six in a row.

## What was done
- **Look:** the same photographer look as her beach Reel and project. It is the grade learned from the photographer's own edits (`RAMYA_BEACH_PROJECT/ANALYSIS/photographer_lut33.npy`), applied at 0.75 strength on the Canon 5D frames (369A...) and 1.0 on the Canon R8 frame (IMG_3517).
- **Crop:** framing only, to 4:5. Slides 2 and 3 are cropped tight on her face so arms close to the lens don't dominate.
- **Waist:** slides 1 and 6 have the same subtle waist/tummy correction as Vaishnavi's sets (10 % of half-width, eased off near straight lines), as you asked. Slides 2–5 are portraits or close-ups with no waist in frame (on slide 4 the baby covers it), so they are unchanged. Versions without the correction are in `NATURAL_NO_RESHAPE/`.
- **Sharpening:** light output sharpening after downsizing. It never creates new clipped highlights.
- **Not done:** no face recognition, no face reshaping, no generative fill, no background changes.

## Files
- `UPLOAD/`: 1080x1350 JPEG, q95, Instagram's native carousel size. **Post these.**
- `MASTERS/`: the same crops at full resolution.
- `NATURAL_NO_RESHAPE/`: slides 1 and 6 without the waist correction.
- `RANKING.md`: all 390 photos scored and checked against the Reel.
- `carousel_plan.json`: crop boxes in source pixels, source MD5s, look, and the waist-warp log.
- `scripts/make_carousel.py`: rebuilds everything from the read-only originals.

## Captions
From your brief (the same as her beach Reel):
1. "Where little moments become lifelong memories."
2. "A little salt, a little sunshine, a lot of memories."
3. "The happiest moments are often the simplest."
4. "Somewhere, time slowed down."

The kids' names are not in the captions; add them if you want.
