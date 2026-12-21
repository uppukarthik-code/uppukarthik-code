# Vaishnavi - beach ("By the sea"), photographer's edit

Rebuild of the beach set from the photographer's own Lightroom edits instead of my RAW grade. The RAW version stays unchanged in `VAISHNAVI_BEACH_PROJECT/`.

QC: **Overall: PASS**  (details: `REPORTS/qc_report.md`)

## What was done
- **Source:** 122 edited JPEGs from the Drive folder "Shree photo 123" (Canon EOS R8 + RF 50mm F1.8 STM), downloaded read-only and MD5-verified. The "Shree photo" folder holds re-exports of 40 of the same edits and adds nothing. Originals are kept outside the repository (`/home/user/SOURCE_ROOT/set3`) and never modified.
- **Why this version:** the 4 beach photos Vaishnavi sent as references **are** these photographer edits (IMG_2857, 2866, 2888, 2956; mean difference under 1 level of 255), so this is exactly the look she picked.
- **Identification:** each frame keeps the class of its camera original from the reviewed beach classification (outfit-based, no face recognition). 95 of the 122 are Vaishnavi alone; frames with the other woman or with others are never used.
- **Selection:** same story, order and crops as the RAW beach set. Where the photographer did not edit a frame I had chosen, the nearest edited frame of the same moment replaces it (`REPORTS/selection.md`); 17 frames, all 4 references included.
- **Look:** **not re-graded**: colours and tones are the photographer's, as delivered. Output sharpening after downsizing is limited so it never creates new clipping (checked in QC against each source file).
- **Waist/tummy (client request "tummy should look flat"):** the same subtle local warp as the other sets (10% of half-width, reduced near straight lines such as boat hulls and the horizon); off for the seated back view (2956) and the sandals still-life (2902), and skipped automatically on the close-up 3270. The **natural versions** in `EDITED_PHOTOS/_natural_no_reshape/` are byte-identical copies of the photographer's files; `EXPORTS/carousel_natural_no_reshape/` is the carousel made from them.
- **No generative fill, no background changes, no face reshaping;** crops are for framing only.
- **Credit:** these edits are the photographer's work (owner of the Drive folder); credit them as they prefer when posting.
- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.

## Deliverables

| File | Specs | Notes |
|---|---|---|
| `CAROUSEL/01_2857.jpg` | 1080x1350 JPEG, 0.2 MB | Slide 1: Hero - looking back over her shoulder, sandals in hand, surf (her reference photo) |
| `CAROUSEL/02_2966.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 2: Wind in her hair - eyes closed, smiling |
| `CAROUSEL/03_2834.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 3: The fishing boats - seated on the hull, direct smile |
| `CAROUSEL/04_2902.jpg` | 1080x1350 JPEG, 0.2 MB | Slide 4: Detail - her sandals left on the sand, her a soft shape behind |
| `CAROUSEL/05_2866.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 5: Laughing in the surf (her reference photo) |
| `CAROUSEL/06_3101.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 6: Hand in her hair - soft smile to camera |
| `CAROUSEL/07_3154.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 7: Arms open at the water line |
| `CAROUSEL/08_2956.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 8: Seated on the sand, looking out to sea (her reference photo) |
| `CAROUSEL/09_3270.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 9: Close - wind-blown curls, her warmest smile |
| `CAROUSEL/10_2888.jpg` | 1080x1350 JPEG, 0.2 MB | Slide 10: Closing - profile to the sea, sandals in hand (her reference photo) |
| `CAROUSEL/carousel_preview.jpg` | 1680x900 JPEG, 0.3 MB | Preview sheet of the 10 slides in order |
| `REEL/vaishnavi_by_the_sea_reel_photographer_edit.mp4` | 1080x1920, 30 fps, 26.27 s, h264 High + aac (silent), 29.2 MB | 15 shots, cuts on a 96 BPM grid, small BY THE SEA end title |
| `COVER/reel_cover_1080x1920.jpg` | 1080x1920 JPEG, 0.5 MB | Reel cover, no text, face inside the grid crop |
| `COVER/reel_cover_grid_preview_1080x1350.jpg` | 1080x1350 JPEG, 0.4 MB | How the cover shows on the profile grid |
| `EDITED_PHOTOS/IMG_2790_edit.jpg` | 4000x6000 JPEG, 3.4 MB |  |
| `EDITED_PHOTOS/IMG_2834_edit.jpg` | 4000x6000 JPEG, 3.5 MB |  |
| `EDITED_PHOTOS/IMG_2845_edit.jpg` | 4000x6000 JPEG, 3.6 MB |  |
| `EDITED_PHOTOS/IMG_2857_edit.jpg` | 4000x6000 JPEG, 1.7 MB |  |
| `EDITED_PHOTOS/IMG_2866_edit.jpg` | 4000x6000 JPEG, 1.9 MB |  |
| `EDITED_PHOTOS/IMG_2888_edit.jpg` | 4000x6000 JPEG, 1.5 MB |  |
| `EDITED_PHOTOS/IMG_2902_edit.jpg` | 4000x6000 JPEG, 0.6 MB |  |
| `EDITED_PHOTOS/IMG_2913_edit.jpg` | 4000x6000 JPEG, 1.8 MB |  |
| `EDITED_PHOTOS/IMG_2956_edit.jpg` | 6000x4000 JPEG, 1.3 MB |  |
| `EDITED_PHOTOS/IMG_2966_edit.jpg` | 4000x6000 JPEG, 2.8 MB |  |
| `EDITED_PHOTOS/IMG_3031_edit.jpg` | 3675x5512 JPEG, 1.7 MB |  |
| `EDITED_PHOTOS/IMG_3101_edit.jpg` | 4000x6000 JPEG, 2.5 MB |  |
| `EDITED_PHOTOS/IMG_3127_edit.jpg` | 4000x6000 JPEG, 2.1 MB |  |
| `EDITED_PHOTOS/IMG_3154_edit.jpg` | 4000x6000 JPEG, 2.2 MB |  |
| `EDITED_PHOTOS/IMG_3164_edit.jpg` | 4000x6000 JPEG, 1.2 MB |  |
| `EDITED_PHOTOS/IMG_3181_edit.jpg` | 4000x6000 JPEG, 2.1 MB |  |
| `EDITED_PHOTOS/IMG_3270_edit.jpg` | 4000x6000 JPEG, 1.2 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2790_edit.jpg` | 4000x6000 JPEG, 1.9 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2834_edit.jpg` | 4000x6000 JPEG, 1.7 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2845_edit.jpg` | 4000x6000 JPEG, 1.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2857_edit.jpg` | 4000x6000 JPEG, 0.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2866_edit.jpg` | 4000x6000 JPEG, 0.9 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2888_edit.jpg` | 4000x6000 JPEG, 0.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2902_edit.jpg` | 4000x6000 JPEG, 0.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2913_edit.jpg` | 4000x6000 JPEG, 0.9 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2956_edit.jpg` | 6000x4000 JPEG, 1.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2966_edit.jpg` | 4000x6000 JPEG, 1.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3031_edit.jpg` | 3675x5512 JPEG, 0.9 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3101_edit.jpg` | 4000x6000 JPEG, 1.2 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3127_edit.jpg` | 4000x6000 JPEG, 1.0 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3154_edit.jpg` | 4000x6000 JPEG, 1.1 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3164_edit.jpg` | 4000x6000 JPEG, 0.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3181_edit.jpg` | 4000x6000 JPEG, 1.1 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3270_edit.jpg` | 4000x6000 JPEG, 1.2 MB |  |
| `EXPORTS/captions_and_hashtags.txt` | 2 KB |  |
| `EXPORTS/carousel_natural_no_reshape/01_2857.jpg` | 1080x1350 JPEG, 0.2 MB |  |
| `EXPORTS/carousel_natural_no_reshape/02_2966.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/03_2834.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/04_2902.jpg` | 1080x1350 JPEG, 0.2 MB |  |
| `EXPORTS/carousel_natural_no_reshape/05_2866.jpg` | 1080x1350 JPEG, 0.3 MB |  |
| `EXPORTS/carousel_natural_no_reshape/06_3101.jpg` | 1080x1350 JPEG, 0.3 MB |  |
| `EXPORTS/carousel_natural_no_reshape/07_3154.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/08_2956.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/09_3270.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/10_2888.jpg` | 1080x1350 JPEG, 0.2 MB |  |
| `EXPORTS/carousel_natural_no_reshape/carousel_preview.jpg` | 1680x900 JPEG, 0.3 MB |  |
| `SELECTED/selected.csv` | 1 KB | Selected frames: reference?, slide, shot, source MD5 |
| `SELECTED/selected_contact_sheet.jpg` | 2520x652 JPEG, 0.2 MB | The 17 selected frames |
| `REPORTS/captions_and_hashtags.md` | 2 KB | 3 captions + 18 hashtags |
| `REPORTS/carousel_plan.json` | 2 KB | Carousel order, roles and crop boxes |
| `REPORTS/classification.csv` | 15 KB | Class of every frame (+ manual overrides with reasons) |
| `REPORTS/editing_breakdown.csv` | 5 KB | Per-photo changes (waist warp only; grade kept as delivered) |
| `REPORTS/phase1_classification_report.md` | 1 KB | Sources, reference match, classes |
| `REPORTS/qc_report.md` | 11 KB | Automated QC results |
| `REPORTS/reel_storyboard.json` | 6 KB | Storyboard data |
| `REPORTS/reel_storyboard.md` | 3 KB | Shot-by-shot storyboard with timings |
| `REPORTS/selection.md` | 1 KB | Which frame goes where, and what it replaces |
| `REPORTS/source_manifest.csv` | 24 KB | All 122 sources: MD5, size, camera, lens, software |

Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 12 README), runnable in order.
