# Phase 1 - Classification report (White Town, second photographer)

Source: Drive folder **"Shree white town pic"** (shortcut inside the "Photos" folder), downloaded read-only, every file MD5-verified against Drive: **163 JPEGs**, DSC07897-DSC08262, Sony ILCE-7RM3 + FE 85mm F1.8, already edited by the photographer in Lightroom Classic (5304x7952). No RAW files are in the folder. The camera clock reads 2019-07-30, which is clearly not the shoot date, so no times are claimed. Same outing as set 1 (same outfits and locations), a different camera.

## Method (no face recognition)
1. YOLO11m-seg person segmentation (detection only).
2. Pink-magenta vs indigo/blue pixel share inside each person mask: pink tie-dye dress = Vaishnavi, blue print dress = the other woman.
3. Visual review of every frame on a contact sheet; 16 manual overrides with reasons in the CSV (stone Buddha statues detected as people, close-ups and hand details with too little dress visible, a blue/green dress read as unsure).

| Class | Frames |
|---|---|
| VAISHNAVI_SOLO | 124 |
| SOLO_WITH_BACKGROUND_PERSON | 0 |
| WITH_OTHERS | 11 |
| OTHER_SUBJECT | 28 |
| NO_PERSON | 0 |
| UNSURE | 0 |

- **VAISHNAVI_SOLO:** 07901, 07903, 07907-07908, 07925-07926, 07931, 07933, 07936, 07943-07944, 07946-07948, 07950, 07955-07958, 07962, 07966-07974, 07983-07985, 07987, 07989-07993, 07996-08000, 08003, 08005-08009, 08012, 08028, 08033-08038, 08040, 08042, 08045, 08048-08049, 08054, 08057, 08061, 08063, 08068, 08071, 08073-08081, 08098, 08101, 08104, 08110, 08126-08127, 08129-08130, 08133, 08138, 08140, 08145, 08153-08154, 08160, 08165-08166, 08171, 08185-08187, 08189-08190, 08196, 08203, 08209, 08217, 08221-08222, 08228-08239, 08242-08244, 08247-08249
- **WITH_OTHERS (both women - never used):** 08252-08262
- **OTHER_SUBJECT (excluded):** 07897-07898, 07900, 07913, 07916-07917, 07952, 07954, 07965, 07976, 07978-07979, 07981-07982, 08013, 08017-08018, 08020, 08022, 08114, 08116, 08118, 08120-08121, 08123, 08223, 08225, 08227

## Her 16 French Town favourites
Matched by SIFT features + RANSAC homography (robust to crops and grading; no identity model). Every favourite matched one frame with 597-1206 inliers (runner-up frames at most 771, and only for near-identical burst neighbours); all confirmed visually (`ANALYSIS/overview/favourites_pairs.jpg`). Two of the 16 uploads are the same photo, so there are **15 distinct favourites**. None of them is in the set-1 (Canon R8) download.

| Upload | Frame | Inliers | Class |
|---|---|---|---|
| 0183d761-image.jpg | DSC07962.jpg | 597 | VAISHNAVI_SOLO |
| 1002e998-image.jpg | DSC07926.jpg | 1125 | VAISHNAVI_SOLO |
| 48dc194f-image.png | DSC08160.jpg | 1147 | VAISHNAVI_SOLO |
| 4fe152a5-image.jpg | DSC08054.jpg | 1122 | VAISHNAVI_SOLO |
| 6e00806f-image.png | DSC08126.jpg | 1062 | VAISHNAVI_SOLO |
| 82bb0e67-image.jpg | DSC08076.jpg | 1172 | VAISHNAVI_SOLO |
| 82bb171f-image.png | DSC08138.jpg | 1141 | VAISHNAVI_SOLO |
| 8ef94871-image.png | DSC08209.jpg | 1107 | VAISHNAVI_SOLO |
| 8ffa9ce0-image.jpg | DSC07970.jpg | 1126 | VAISHNAVI_SOLO |
| 95f48a6c-image.jpg | DSC07966.jpg | 1135 | VAISHNAVI_SOLO |
| a50b5cbb-image.jpg | DSC07989.jpg | 1151 | VAISHNAVI_SOLO |
| a7e154d5-image.jpg | DSC08048.jpg | 1098 | VAISHNAVI_SOLO |
| c164d003-image.jpg | DSC07989.jpg | 1151 | VAISHNAVI_SOLO |
| c2fc1d12-image.jpg | DSC07933.jpg | 1136 | VAISHNAVI_SOLO |
| ca0690ab-image.jpg | DSC07974.jpg | 887 | VAISHNAVI_SOLO |
| d591e837-image.png | DSC08171.jpg | 1206 | VAISHNAVI_SOLO |
