# Vaishnavi - White Town, her favourites

> **FINAL French Town version** (chosen by the client). The set-1 Canon R8 version in `VAISHNAVI_PROJECT/` is kept only as an alternate.

Third deliverable set, built around the 15 French Town photos Vaishnavi picked. They come from a second photographer (Sony A7R III + FE 85mm F1.8, Drive folder "Shree white town pic"), not from the set-1 Canon download.

QC: **Overall: PASS**  (details: `REPORTS/qc_report.md`)

## What was done
- **Source:** 163 JPEGs downloaded read-only from the shared Drive folder, every file MD5-verified. They are the photographer's finished Lightroom edits; no RAW files were in the folder. Originals are kept outside the repository (`/home/user/SOURCE_ROOT/set3`) and never modified.
- **Her favourites:** all 16 uploads were found in this folder by feature matching (15 distinct photos; two uploads are the same frame) and confirmed visually (`REPORTS/phase1_classification_report.md`).
- **Identification:** outfit-based only (pink tie-dye vs. the other woman's blue print, inside each person's segmentation mask), no face recognition; every frame reviewed. 124 solo frames; 28 of the other woman and 11 with both women were excluded.
- **Look:** **not re-graded.** The warm, vivid look is the photographer's edit, which is what she chose, so colours and tones are kept exactly as delivered. Output sharpening after downsizing is limited so it never creates new clipping. QC notes that the brightest hot-pink areas of the dress are already at 255 in the photographer's files (up to 50% of dress pixels in DSC07989); that is part of the delivered edit and cannot be recovered from a JPEG.
- **Waist/tummy (client request "tummy should look flat"):** the same subtle local warp as sets 1 and 2 (10% of half-width, reduced near straight lines such as railings and door frames), applied to 10 of the 16 frames; close-ups and the hand detail have no visible waist and are unchanged. The **natural versions** in `EDITED_PHOTOS/_natural_no_reshape/` are byte-identical copies of the photographer's files; `EXPORTS/carousel_natural_no_reshape/` is the carousel made from them.
- **No generative fill, no background changes, no face reshaping;** crops are for framing only.
- **Credit:** these edits are the photographer's work (owner of the Drive folder); credit them as they prefer when posting.
- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.

## Deliverables

| File | Specs | Notes |
|---|---|---|
| `CAROUSEL/01_07970.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 1: Hero - flower in her hair, hand at her ear, warm smile |
| `CAROUSEL/02_08126.jpg` | 1080x1350 JPEG, 1.0 MB | Slide 2: The bougainvillea wall - full length, the street and the colour |
| `CAROUSEL/03_07962.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 3: Detail - smelling the flowers |
| `CAROUSEL/04_07926.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 4: Walking down the middle of the tree-lined street |
| `CAROUSEL/05_08076.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 5: Leaning back on the staircase railing |
| `CAROUSEL/06_07974.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 6: Close - looking back over her shoulder, flower in her hair |
| `CAROUSEL/07_08209.jpg` | 1080x1350 JPEG, 0.8 MB | Slide 7: The yellow colonial facade - she is small among the plants |
| `CAROUSEL/08_07989.jpg` | 1080x1350 JPEG, 0.8 MB | Slide 8: Hand on her head against the white wall |
| `CAROUSEL/09_07966.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 9: Soft smile, flower in her hair |
| `CAROUSEL/10_08160.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 10: Closing - twirling under the bougainvillea |
| `CAROUSEL/carousel_preview.jpg` | 1680x900 JPEG, 0.4 MB | Preview sheet of the 10 slides in order |
| `REEL/vaishnavi_white_town_reel.mp4` | 1080x1920, 30 fps, 25.63 s, h264 High + aac (silent), 28.1 MB | 16 shots (15 favourites + bracelet detail), cuts on a 96 BPM grid, small WHITE TOWN end title |
| `COVER/reel_cover_1080x1920.jpg` | 1080x1920 JPEG, 0.7 MB | Reel cover, no text, face inside the grid crop |
| `COVER/reel_cover_grid_preview_1080x1350.jpg` | 1080x1350 JPEG, 0.5 MB | How the cover shows on the profile grid |
| `EDITED_PHOTOS/DSC07926_edit.jpg` | 5304x7952 JPEG, 4.9 MB |  |
| `EDITED_PHOTOS/DSC07933_edit.jpg` | 5304x7952 JPEG, 5.0 MB |  |
| `EDITED_PHOTOS/DSC07962_edit.jpg` | 5304x7952 JPEG, 2.2 MB |  |
| `EDITED_PHOTOS/DSC07966_edit.jpg` | 5304x7952 JPEG, 3.2 MB |  |
| `EDITED_PHOTOS/DSC07970_edit.jpg` | 5304x7952 JPEG, 2.5 MB |  |
| `EDITED_PHOTOS/DSC07974_edit.jpg` | 5304x7952 JPEG, 2.4 MB |  |
| `EDITED_PHOTOS/DSC07989_edit.jpg` | 5304x7952 JPEG, 7.4 MB |  |
| `EDITED_PHOTOS/DSC08038_edit.jpg` | 5304x7952 JPEG, 1.3 MB |  |
| `EDITED_PHOTOS/DSC08048_edit.jpg` | 5304x7952 JPEG, 5.8 MB |  |
| `EDITED_PHOTOS/DSC08054_edit.jpg` | 5304x7952 JPEG, 6.1 MB |  |
| `EDITED_PHOTOS/DSC08076_edit.jpg` | 5304x7952 JPEG, 5.5 MB |  |
| `EDITED_PHOTOS/DSC08126_edit.jpg` | 5304x7952 JPEG, 9.1 MB |  |
| `EDITED_PHOTOS/DSC08138_edit.jpg` | 5304x7952 JPEG, 6.8 MB |  |
| `EDITED_PHOTOS/DSC08160_edit.jpg` | 5304x7952 JPEG, 6.3 MB |  |
| `EDITED_PHOTOS/DSC08171_edit.jpg` | 5304x7952 JPEG, 5.3 MB |  |
| `EDITED_PHOTOS/DSC08209_edit.jpg` | 5304x7952 JPEG, 7.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07926_edit.jpg` | 5304x7952 JPEG, 2.5 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07933_edit.jpg` | 5304x7952 JPEG, 2.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07962_edit.jpg` | 5304x7952 JPEG, 2.2 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07966_edit.jpg` | 5304x7952 JPEG, 3.2 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07970_edit.jpg` | 5304x7952 JPEG, 2.5 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07974_edit.jpg` | 5304x7952 JPEG, 2.4 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC07989_edit.jpg` | 5304x7952 JPEG, 3.7 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08038_edit.jpg` | 5304x7952 JPEG, 1.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08048_edit.jpg` | 5304x7952 JPEG, 2.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08054_edit.jpg` | 5304x7952 JPEG, 2.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08076_edit.jpg` | 5304x7952 JPEG, 2.7 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08126_edit.jpg` | 5304x7952 JPEG, 5.0 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08138_edit.jpg` | 5304x7952 JPEG, 3.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08160_edit.jpg` | 5304x7952 JPEG, 3.1 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08171_edit.jpg` | 5304x7952 JPEG, 2.5 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/DSC08209_edit.jpg` | 5304x7952 JPEG, 4.0 MB |  |
| `EXPORTS/captions_and_hashtags.txt` | 2 KB |  |
| `EXPORTS/carousel_natural_no_reshape/01_07970.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/02_08126.jpg` | 1080x1350 JPEG, 1.0 MB |  |
| `EXPORTS/carousel_natural_no_reshape/03_07962.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/04_07926.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/05_08076.jpg` | 1080x1350 JPEG, 0.6 MB |  |
| `EXPORTS/carousel_natural_no_reshape/06_07974.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/07_08209.jpg` | 1080x1350 JPEG, 0.8 MB |  |
| `EXPORTS/carousel_natural_no_reshape/08_07989.jpg` | 1080x1350 JPEG, 0.8 MB |  |
| `EXPORTS/carousel_natural_no_reshape/09_07966.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/10_08160.jpg` | 1080x1350 JPEG, 0.6 MB |  |
| `EXPORTS/carousel_natural_no_reshape/carousel_preview.jpg` | 1680x900 JPEG, 0.4 MB |  |
| `SELECTED/selected.csv` | 1 KB | Selected frames: favourite?, slide, shot, source MD5 |
| `SELECTED/selected_contact_sheet.jpg` | 2400x692 JPEG, 0.3 MB | The 16 selected frames |
| `REPORTS/captions_and_hashtags.md` | 2 KB | 3 captions + 18 hashtags |
| `REPORTS/carousel_plan.json` | 2 KB | Carousel order, roles and crop boxes |
| `REPORTS/classification.csv` | 9 KB | Class of every frame (+ manual overrides with reasons) |
| `REPORTS/editing_breakdown.csv` | 4 KB | Per-photo changes (waist warp only; grade kept as delivered) |
| `REPORTS/phase1_classification_report.md` | 4 KB | Phase 1 method, counts, findings |
| `REPORTS/qc_report.md` | 10 KB | Automated QC results |
| `REPORTS/reel_storyboard.json` | 6 KB | Storyboard data |
| `REPORTS/reel_storyboard.md` | 3 KB | Shot-by-shot storyboard with timings |
| `REPORTS/selection.md` | 1 KB | Which favourite goes where |
| `REPORTS/source_manifest.csv` | 31 KB | All 163 sources: MD5, size, camera, lens, software |

Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 12 README), runnable in order.
