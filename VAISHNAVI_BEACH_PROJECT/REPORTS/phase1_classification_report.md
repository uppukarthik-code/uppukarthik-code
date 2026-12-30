# Phase 1 - Classification report (beach set)

Source: Google Drive `beach` folder (shared link), downloaded read-only: **1122 JPEGs** - 989 from a Canon EOS R8 + RF50mm F1.8 STM (IMG_2779-3767) and 133 from a Canon EOS 5D Mark III (369A1052-1230, EF24-105mm f/4L and EF50mm f/1.8). The CR3 RAW files of the 489 Vaishnavi frames were downloaded from the `raw` folder and used for the edits. The two camera clocks disagree (and do not look like local time), so no shooting times are claimed.

## Method (no face recognition)
1. **Orientation** - R8: Canon MakerNote `AutoRotate`; 5D Mark III: EXIF Orientation.
2. **People** - YOLO11m-seg person segmentation and YOLO11s-pose keypoints (detection only, no identity model).
3. **Outfit** - Vaishnavi wears a solid red top and a white floral skirt; the second woman on the shoot wears a red floral dress. Red and white pixel shares are measured inside each person's mask, in the upper (20-45 %) and lower (45-70 %) bands of the mask and over the whole body; a red top over a mostly white lower half = Vaishnavi, red top and bottom = the other woman.
4. **Visual review** of every class on contact sheets (`ANALYSIS/sheets`, `ANALYSIS/overview`); 230 manual overrides, each with its reason in the CSV `note` column (seated and back views, wind-blown skirts and the 5D frames needed most of them).

## Counts
| Class | Frames |
|---|---|
| VAISHNAVI_SOLO | 483 |
| SOLO_WITH_BACKGROUND_PERSON | 6 |
| WITH_OTHERS | 107 |
| OTHER_SUBJECT | 513 |
| NO_PERSON | 13 |
| UNSURE | 0 |

## Frame runs (last 4 digits; 5D Mark III frames are 369Axxxx)
- **VAISHNAVI_SOLO:** 1170, 1173-1174, 2779-2913, 2920-3089, 3091-3128, 3130-3136, 3139-3198, 3200, 3205-3229, 3241, 3265, 3270, 3600-3603, 3642-3643, 3645-3646, 3651, 3656-3687
- **SOLO_WITH_BACKGROUND_PERSON (not used):** 3594-3599
- **WITH_OTHERS (never used):** 1110, 1116, 1120, 1122, 1127, 1142, 1146, 1212-1214, 1216, 1219-1221, 1223-1224, 2914-2919, 3090, 3129, 3137-3138, 3199, 3238, 3248-3251, 3253-3255, 3356-3357, 3390-3393, 3396-3402, 3515, 3551, 3553-3556, 3558-3559, 3585-3593, 3604-3611, 3715-3738, 3758-3767
- **NO_PERSON:** 1052, 1135, 3291, 3301-3303, 3306, 3380-3385
- **OTHER_SUBJECT (excluded):** 1061-1109, 1111-1115, 1117-1118, 1121, 1123-1126, 1128-1134, 1136-1141, 1143-1145, 1147-1166, 1168, 1171-1172, 1205-1210, 1215, 1222, 1227-1230, 3201-3204, 3230-3237, 3239-3240, 3242-3247, 3252, 3256-3264, 3266-3269, 3271-3290, 3292-3300, 3304-3305, 3307-3355, 3358-3379, 3386-3389, 3394-3395, 3403-3514, 3516-3550, 3552, 3557, 3560-3584, 3612-3641, 3644, 3647-3650, 3652-3655, 3688-3714, 3739-3757
