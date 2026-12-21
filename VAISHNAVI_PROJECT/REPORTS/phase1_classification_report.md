# Phase 1 — Classification report (checkpoint)

Source: Google Drive `french colony/jpeg` (shared link), downloaded read-only and MD5-verified: **550 JPEGs**, IMG_3768–IMG_4317,
6000×4000, Canon EOS R8 + RF50mm F1.8 STM, 12:04–13:15 IST. **No RAW folder exists in the Drive copy** — edits will use the JPEGs.

## Method (no face recognition)
1. **Orientation** – every file has EXIF Orientation = 1, but the Canon MakerNote `AutoRotate` (camera gravity sensor) records the real grip
   (530 vertical, 20 horizontal). That is used as ground truth.
2. **People** – YOLO11m-seg person segmentation (detection only, no identity model).
3. **Outfit** – share of pink-magenta vs indigo-blue pixels inside each person's eroded mask (background bougainvillea can't leak in).
4. **Rules** – pink main subject alone → VAISHNAVI_SOLO; + small persons (<15% of her area) → SOLO_WITH_BACKGROUND_PERSON;
   pink + blue, or a second sizeable person → WITH_OTHERS; blue main subject → OTHER_SUBJECT.
5. **Visual review** of every class on contact sheets; 30 manual overrides (listed in the CSV `note` column).

## Counts
| Class | Frames |
|---|---|
| VAISHNAVI_SOLO | 151 |
| SOLO_WITH_BACKGROUND_PERSON | 24 |
| WITH_OTHERS | 4 |
| OTHER_SUBJECT | 370 |
| NO_PERSON | 0 |
| UNSURE | 1 |

## Frame runs
- **VAISHNAVI_SOLO:** 3783–3795, 3804–3808, 3810–3813, 3818, 3821, 3827–3831, 3871–3891, 3893–3903, 3914–3917, 3919–3928, 3932–3938, 3940–3945, 3949–3959, 3967–3978, 4015–4044, 4065–4074
- **SOLO_WITH_BACKGROUND_PERSON:** 3768, 3796, 3797, 3798, 3799, 3800, 3801, 3802, 3803, 3809, 3814, 3815, 3816, 3817, 3819, 3820, 3822, 3823, 3824, 3825, 3826, 3892, 3939, 3946
- **WITH_OTHERS (never used):** 3918, 3947, 3948, 3964
- **UNSURE:** 3910
- **OTHER_SUBJECT (second woman, excluded):** 3769–3782, 3832–3870, 3904–3909, 3911–3913, 3929–3931, 3960–3963, 3965–3966, 3979–4014, 4045–4064, 4075–4317

## Findings that differ from the brief
- Vaishnavi's scenes are wider than A/B: mural wall (3783–3794), arcade street with lanterns (3795–3831), lamp post + white railings (3871–3888),
  frangipani tree + yellow wall (3889–3917), carved door no. 16 (3919–3928), Saraf House street (3932–3946), flower close-ups (3967–3978),
  garden/palms (4015–4044), red-and-white staircase (4065–4074).
- The two women alternate frames **within the same locations**, so outfit, not shooting order, decides each frame.
- **Café scene: only IMG_3768 exists**, and a man is clearly visible at the left — a usable crop must exclude him.
- **No glasses shots** besides 3768; she wears sunglasses in parts of the street scenes.
- **No person-free B-roll frames** exist; the carved-door hand series (4283–4290) belongs to the second woman's scene and is excluded.
