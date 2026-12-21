# Phase 1 - Classification report (Ramya, beach)

Source: the same read-only beach download as the Vaishnavi beach sets: **1122 camera JPEGs** (989 Canon EOS R8, IMG_2779-3767; 133 Canon 5D Mark III, 369A1052-1230) plus the photographer's Lightroom edits of 122 R8 frames (`set3/photo123`).

## Method (no face recognition)
1. Person detection + segmentation (YOLO11m-seg, detection only) from the shared beach analysis; outfit colour inside each mask gives a first sort (red floral dress = Ramya; red top with white floral skirt = Vaishnavi; white printed shirt = the man; small people = kids or bystanders) - `ANALYSIS/presort.csv`.
2. **Every candidate frame was then reviewed by eye** on contact sheets (`ANALYSIS/sheets/review_01-09.jpg`), and uncertain frames at larger size. The outfit rule alone was not reliable: Vaishnavi and Ramya both wear red, so the visual review decides.
3. Per your choice, only frames with **Ramya alone** or **Ramya with the kids** are used. Frames with the man, with Vaishnavi, or with bystanders who cannot be cropped out are excluded.

| Class | Frames | Used? |
|---|---|---|
| NOT_RAMYA | 689 | no |
| RAMYA_SOLO | 252 | yes |
| RAMYA_WITH_KIDS | 131 | yes |
| KIDS_ONLY | 28 | no (could be added on request) |
| VAISHNAVI | 14 | no |
| RAMYA_SOLO_BG | 7 | only if the bystander crops out (none used) |
| WITH_MAN | 1 | no |

- **RAMYA_SOLO:** 369A1061-1075, 369A1077, 369A1079-1101, 369A1150-1154, 369A1205-1208, IMG_3274-3300, IMG_3304-3305, IMG_3307-3355, IMG_3358-3389, IMG_3445-3512, IMG_3517-3542
- **RAMYA_WITH_KIDS:** 369A1109, 369A1111-1115, 369A1139, 369A1141, 369A1143-1145, 369A1155-1158, 369A1160-1166, IMG_3238-3239, IMG_3244-3255, IMG_3406-3420, IMG_3422-3442, IMG_3557, IMG_3560-3584, IMG_3612-3635, IMG_3688-3696
- **KIDS_ONLY (not used):** 369A1102-1108, 369A1129, 369A1134, IMG_3739-3757

## The photographer's look
Only four photographer edits show Ramya (IMG_3383, 3384, 3387, 3388, all close portraits). Two of them (3384, 3387) are used exactly as delivered. For every other frame the photographer's grade was **learned** from the 107 pixel-aligned pairs of camera JPEG and photographer edit, as one global colour transform (33x33x33 3D LUT; scripts/04_learn_grade.py), with Ramya's four edits weighted 20x because they share her light and dress.

- Held-out test pairs (every 5th pair, not used for fitting): mean colour difference to the photographer's edit **11.78 -> 4.73 dE2000** (camera JPEG -> learned grade).
- Ramya's own edits, each tested with the LUT fitted without it: 3383 9.8 -> 5.88; 3384 13.85 -> 4.35; 3387 15.59 -> 6.34; 3388 14.2 -> 5.93 dE2000.
- What remains is mostly per-photo exposure and contrast that the photographer set by hand on each frame. A single global grade cannot know it, so the graded frames are a little flatter than the hand-edited ones.
- The 5D Mark III frames (369A...) have no photographer edits, so the grade cannot be measured for that camera. It is applied at 75% strength, chosen by eye: at full strength those frames looked milky.
