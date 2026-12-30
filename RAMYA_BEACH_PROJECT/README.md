# Ramya - beach ("By the sea"), with the kids

Beach set for Ramya: frames of her alone and with the kids. Frames with the man, with Vaishnavi, or with bystanders are not used.

QC: **Overall: PASS**  (details: `REPORTS/qc_report.md`)

## What was done
- **Source:** the read-only beach download (1122 camera JPEGs from a Canon R8 and a Canon 5D Mark III, plus the photographer's Lightroom edits of 122 R8 frames). Originals stay outside the repository (`/home/user/SOURCE_ROOT`) and are never modified.
- **Identification:** outfit-based only (her red floral dress inside each person's segmentation mask), no face recognition. Every candidate frame was reviewed by eye, because Vaishnavi also wore red that day. Result: 252 frames of Ramya alone and 131 with the kids (`REPORTS/phase1_classification_report.md`).
- **Look, photographer's edits first:** only 4 photographer edits show Ramya (all close portraits). Two are used exactly as delivered (IMG_3384, IMG_3387; byte-identical, MD5-checked). Every other frame carries the photographer's grade **learned** from 107 aligned pairs of camera file and photographer edit, as a single global colour transform (3D LUT). On held-out pairs it brings the colour within 4.73 dE2000 of the photographer's edit (camera file: 11.78). It is not the photographer's hand-tuned edit: per-photo exposure and contrast choices cannot be learned, so the graded frames look a little softer than IMG_3384 and IMG_3387. The 5D Mark III frames (369A…) have no photographer edits to check against, so they get the grade at 75% strength, chosen by eye.
- **No reshaping of any kind, no retouching, no generative fill, no background changes;** crops are for framing only. QC checks that grading created no new clipping in the red dress.
- **No names on screen.** The only text is a small BY THE SEA title at the end of the Reel. The kids' names are not in the captions; add them if you want.
- **Credit:** the look is the photographer's; credit them as they prefer when posting.
- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md`.

## Deliverables

| File | Specs | Notes |
|---|---|---|
| `CAROUSEL/01_3535.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 1: Hero - reaching out to the camera, wind in her hair |
| `CAROUSEL/02_3420.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 2: Hand in hand with the little one through the surf |
| `CAROUSEL/03_3387.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 3: Close - windswept, red lips (photographer's edit) |
| `CAROUSEL/04_1161.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 4: Cheek to cheek with the baby |
| `CAROUSEL/05_3503.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 5: The twirl - dress swinging in the shallows |
| `CAROUSEL/06_3239.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 6: The baby in his striped shirt, thumb in mouth |
| `CAROUSEL/07_3442.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 7: Splashing through the waves together |
| `CAROUSEL/08_3517.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 8: Detail - lace, necklace and a shy smile |
| `CAROUSEL/09_3691.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 9: Walking into the sea, hand in hand |
| `CAROUSEL/10_3527.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 10: Closing - face up to the sky |
| `CAROUSEL/carousel_preview.jpg` | 1680x900 JPEG, 0.3 MB | Preview sheet of the 10 slides in order |
| `REEL/ramya_by_the_sea_reel.mp4` | 1080x1920, 30 fps, 25.00 s, h264 High + aac (silent), 30.1 MB | 16 shots (8 with the kids), cuts on a 96 BPM grid, small BY THE SEA end title |
| `COVER/reel_cover_1080x1920.jpg` | 1080x1920 JPEG, 0.7 MB | Reel cover (IMG_3535), no text, face inside the grid crop |
| `COVER/reel_cover_grid_preview_1080x1350.jpg` | 1080x1350 JPEG, 0.5 MB | How the cover shows on the profile grid |
| `EDITED_PHOTOS/369A1087_edit.jpg` | 3840x5760 JPEG, 4.0 MB |  |
| `EDITED_PHOTOS/369A1099_edit.jpg` | 3840x5760 JPEG, 4.0 MB |  |
| `EDITED_PHOTOS/369A1155_edit.jpg` | 3840x5760 JPEG, 5.1 MB |  |
| `EDITED_PHOTOS/369A1161_edit.jpg` | 3840x5760 JPEG, 5.0 MB |  |
| `EDITED_PHOTOS/IMG_3239_edit.jpg` | 4000x6000 JPEG, 6.1 MB |  |
| `EDITED_PHOTOS/IMG_3244_edit.jpg` | 4000x6000 JPEG, 3.4 MB |  |
| `EDITED_PHOTOS/IMG_3297_edit.jpg` | 4000x6000 JPEG, 6.9 MB |  |
| `EDITED_PHOTOS/IMG_3354_edit.jpg` | 4000x6000 JPEG, 4.1 MB |  |
| `EDITED_PHOTOS/IMG_3367_edit.jpg` | 4000x6000 JPEG, 5.3 MB |  |
| `EDITED_PHOTOS/IMG_3384_edit.jpg` | 4000x6000 JPEG, 1.7 MB |  |
| `EDITED_PHOTOS/IMG_3387_edit.jpg` | 4000x6000 JPEG, 1.8 MB |  |
| `EDITED_PHOTOS/IMG_3420_edit.jpg` | 4000x6000 JPEG, 3.7 MB |  |
| `EDITED_PHOTOS/IMG_3442_edit.jpg` | 4000x6000 JPEG, 4.2 MB |  |
| `EDITED_PHOTOS/IMG_3469_edit.jpg` | 4000x6000 JPEG, 3.9 MB |  |
| `EDITED_PHOTOS/IMG_3503_edit.jpg` | 4000x6000 JPEG, 3.9 MB |  |
| `EDITED_PHOTOS/IMG_3517_edit.jpg` | 4000x6000 JPEG, 5.6 MB |  |
| `EDITED_PHOTOS/IMG_3527_edit.jpg` | 4000x6000 JPEG, 3.9 MB |  |
| `EDITED_PHOTOS/IMG_3535_edit.jpg` | 4000x6000 JPEG, 5.4 MB |  |
| `EDITED_PHOTOS/IMG_3561_edit.jpg` | 4000x6000 JPEG, 4.2 MB |  |
| `EDITED_PHOTOS/IMG_3569_edit.jpg` | 4000x6000 JPEG, 4.3 MB |  |
| `EDITED_PHOTOS/IMG_3691_edit.jpg` | 4000x6000 JPEG, 4.8 MB |  |
| `SELECTED/selected.csv` | 2 KB | Selected frames: class, look, slide, shot |
| `SELECTED/selected_contact_sheet.jpg` | 2100x1018 JPEG, 0.3 MB | The 21 selected frames |
| `REPORTS/captions_and_hashtags.md` | 1 KB | 3 captions + hashtags |
| `REPORTS/carousel_plan.json` | 2 KB | Carousel order, roles and crop boxes |
| `REPORTS/classification.csv` | 35 KB | Class of all 1122 beach frames (from visual review) |
| `REPORTS/editing_breakdown.csv` | 3 KB | Per-photo look: photographer edit or learned grade (+ strength) |
| `REPORTS/grade_validation.json` | 1 KB | Held-out test numbers for the learned grade |
| `REPORTS/phase1_classification_report.md` | 3 KB | Method, counts, frame lists, how the grade was learned and tested |
| `REPORTS/qc_report.md` | 7 KB | Automated QC results |
| `REPORTS/quality_metrics.csv` | 97 KB | Sharpness / exposure metrics per frame |
| `REPORTS/reel_storyboard.json` | 6 KB | Storyboard data |
| `REPORTS/reel_storyboard.md` | 3 KB | Shot-by-shot storyboard with timings |
| `REPORTS/selection.md` | 2 KB | Which frame goes where |
| `REPORTS/source_manifest.csv` | 52 KB | The 390 Ramya frames: camera, exposure, class |

Review and working sheets are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 14 README), runnable in order; `ANALYSIS/photographer_lut33.npy` is the learned grade.
