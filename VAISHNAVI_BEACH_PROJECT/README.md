# Vaishnavi - beach portrait editorial ("By the sea")

> **Alternate, not final.** The final beach version is the photographer's edit in `VAISHNAVI_BEACH_PRO_PROJECT/`.

Second set, from the shared Drive `beach` folder. Canon EOS R8 + RF 50mm F1.8 STM (all selected frames); the folder also holds 133 Canon EOS 5D Mark III frames.

QC: **Overall: PASS**  (details: `REPORTS/qc_report.md`)

## What was done
- **Source:** 1122 JPEGs downloaded read-only from the shared Drive folder; the CR3 RAW files of all Vaishnavi frames were downloaded from its `raw` folder and the 18 selected frames were developed from **RAW**. Originals are never modified and are kept outside the repository (`/home/user/SOURCE_ROOT/set2`).
- **Identification:** outfit-based only (her red top over a white floral skirt vs. the second woman's red floral dress, measured inside each person's segmentation mask), no face recognition; every class reviewed on contact sheets, 230 manual overrides with reasons. 483 solo frames; 513 frames of other subjects, 107 with others and 6 with a person at the edge were excluded (`REPORTS/phase1_classification_report.md`).
- **Her references:** the four beach photos she chose were matched to IMG_2857, 2866, 2888 and 2956; all four are used, and the grade was built to match her reference edits: bright, airy exposure metered on her face, soft matte blacks, gentle highlight roll-off that keeps sky and surf detail, a clean pale-blue sea and sky, a rich but unclipped red top, olive (not neon) greens and warm, natural skin.
- **Edit (per image, from RAW):** camera white balance, lens vignetting correction, face-metered exposure with per-image trims, log highlight shoulder, matte tone curve, HSL as above, chroma-only noise reduction (no skin smoothing), face/hair-weighted sharpening, fine grain. Every value is in `REPORTS/editing_breakdown.csv`.
- **Waist/tummy (client request "tummy should look flat"):** subtle local liquify-style warp around the waist only (10 % of half-width), automatically reduced near straight lines (boats, horizon) so nothing bends; off for the seated, back-view and still-life frames (2905, 2956, 2971, 3223). **Un-reshaped versions** are in `EDITED_PHOTOS/_natural_no_reshape/` and `EXPORTS/carousel_natural_no_reshape/`.
- **No generative fill, no background changes, no face reshaping;** crops are for framing only.
- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.

## Deliverables

| File | Specs | Notes |
|---|---|---|
| `CAROUSEL/01_2857.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 1: Hero - looking back over her shoulder, sandals in hand, surf (one of her favourites) |
| `CAROUSEL/02_2966.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 2: Wind in her hair - eyes closed, smiling |
| `CAROUSEL/03_2834.jpg` | 1080x1350 JPEG, 0.6 MB | Slide 3: The fishing boats - seated on the hull, direct smile |
| `CAROUSEL/04_2905.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 4: Detail - her sandals left on the sand, her in the soft background |
| `CAROUSEL/05_2866.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 5: Laughing in the surf (one of her favourites) |
| `CAROUSEL/06_3101.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 6: Hand in her hair - soft smile to camera |
| `CAROUSEL/07_3154.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 7: Arms open at the water line |
| `CAROUSEL/08_2956.jpg` | 1080x1350 JPEG, 0.5 MB | Slide 8: Seated on the sand, looking out to sea (one of her favourites) |
| `CAROUSEL/09_3265.jpg` | 1080x1350 JPEG, 0.4 MB | Slide 9: Close - wind-blown curls, big smile |
| `CAROUSEL/10_2888.jpg` | 1080x1350 JPEG, 0.3 MB | Slide 10: Closing - profile to the sea, sandals in hand (one of her favourites) |
| `CAROUSEL/carousel_preview.jpg` | 1680x900 JPEG, 0.2 MB | Preview sheet of the 10 slides in order |
| `REEL/vaishnavi_by_the_sea_reel.mp4` | 1080x1920, 30 fps, 26.27 s, h264 High + aac (silent), 33.1 MB | 15 shots, cuts on a 96 BPM grid, small BY THE SEA end title |
| `COVER/reel_cover_1080x1920.jpg` | 1080x1920 JPEG, 0.7 MB | Reel cover, no text, face inside the grid crop |
| `COVER/reel_cover_grid_preview_1080x1350.jpg` | 1080x1350 JPEG, 0.5 MB | How the cover shows on the profile grid |
| `EDITED_PHOTOS/IMG_2790_edit.jpg` | 4000x6000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/IMG_2834_edit.jpg` | 4000x6000 JPEG, 7.0 MB |  |
| `EDITED_PHOTOS/IMG_2847_edit.jpg` | 4000x6000 JPEG, 7.1 MB |  |
| `EDITED_PHOTOS/IMG_2857_edit.jpg` | 4000x6000 JPEG, 5.7 MB |  |
| `EDITED_PHOTOS/IMG_2866_edit.jpg` | 4000x6000 JPEG, 5.6 MB |  |
| `EDITED_PHOTOS/IMG_2888_edit.jpg` | 4000x6000 JPEG, 5.6 MB |  |
| `EDITED_PHOTOS/IMG_2905_edit.jpg` | 4000x6000 JPEG, 6.3 MB |  |
| `EDITED_PHOTOS/IMG_2956_edit.jpg` | 6000x4000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/IMG_2966_edit.jpg` | 4000x6000 JPEG, 7.0 MB |  |
| `EDITED_PHOTOS/IMG_2971_edit.jpg` | 4000x6000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/IMG_3039_edit.jpg` | 4000x6000 JPEG, 6.3 MB |  |
| `EDITED_PHOTOS/IMG_3101_edit.jpg` | 4000x6000 JPEG, 6.4 MB |  |
| `EDITED_PHOTOS/IMG_3128_edit.jpg` | 4000x6000 JPEG, 6.5 MB |  |
| `EDITED_PHOTOS/IMG_3154_edit.jpg` | 4000x6000 JPEG, 6.2 MB |  |
| `EDITED_PHOTOS/IMG_3180_edit.jpg` | 4000x6000 JPEG, 6.0 MB |  |
| `EDITED_PHOTOS/IMG_3223_edit.jpg` | 6000x4000 JPEG, 5.8 MB |  |
| `EDITED_PHOTOS/IMG_3265_edit.jpg` | 4000x6000 JPEG, 7.1 MB |  |
| `EDITED_PHOTOS/IMG_3270_edit.jpg` | 4000x6000 JPEG, 7.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2790_edit.jpg` | 4000x6000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2834_edit.jpg` | 4000x6000 JPEG, 7.0 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2847_edit.jpg` | 4000x6000 JPEG, 7.1 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2857_edit.jpg` | 4000x6000 JPEG, 5.7 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2866_edit.jpg` | 4000x6000 JPEG, 5.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2888_edit.jpg` | 4000x6000 JPEG, 5.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2905_edit.jpg` | 4000x6000 JPEG, 6.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2956_edit.jpg` | 6000x4000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2966_edit.jpg` | 4000x6000 JPEG, 7.0 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_2971_edit.jpg` | 4000x6000 JPEG, 6.6 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3039_edit.jpg` | 4000x6000 JPEG, 6.3 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3101_edit.jpg` | 4000x6000 JPEG, 6.5 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3128_edit.jpg` | 4000x6000 JPEG, 6.5 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3154_edit.jpg` | 4000x6000 JPEG, 6.2 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3180_edit.jpg` | 4000x6000 JPEG, 6.0 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3223_edit.jpg` | 6000x4000 JPEG, 5.8 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3265_edit.jpg` | 4000x6000 JPEG, 7.1 MB |  |
| `EDITED_PHOTOS/_natural_no_reshape/IMG_3270_edit.jpg` | 4000x6000 JPEG, 7.3 MB |  |
| `EXPORTS/captions_and_hashtags.txt` | 2 KB |  |
| `EXPORTS/carousel_natural_no_reshape/01_2857.jpg` | 1080x1350 JPEG, 0.3 MB |  |
| `EXPORTS/carousel_natural_no_reshape/02_2966.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/03_2834.jpg` | 1080x1350 JPEG, 0.6 MB |  |
| `EXPORTS/carousel_natural_no_reshape/04_2905.jpg` | 1080x1350 JPEG, 0.3 MB |  |
| `EXPORTS/carousel_natural_no_reshape/05_2866.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/06_3101.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/07_3154.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/08_2956.jpg` | 1080x1350 JPEG, 0.5 MB |  |
| `EXPORTS/carousel_natural_no_reshape/09_3265.jpg` | 1080x1350 JPEG, 0.4 MB |  |
| `EXPORTS/carousel_natural_no_reshape/10_2888.jpg` | 1080x1350 JPEG, 0.3 MB |  |
| `EXPORTS/carousel_natural_no_reshape/carousel_preview.jpg` | 1680x900 JPEG, 0.2 MB |  |
| `SELECTED/selected.csv` | 1 KB | Selected frames with their role |
| `SELECTED/selected_contact_sheet.jpg` | 2400x1018 JPEG, 0.2 MB | The 18 selected originals |
| `REPORTS/captions_and_hashtags.md` | 2 KB | 3 captions + 18 hashtags |
| `REPORTS/carousel_plan.json` | 2 KB | Carousel order, roles and crop boxes |
| `REPORTS/classification.csv` | 85 KB | Class of every frame (+ manual overrides with reasons) |
| `REPORTS/duplicates_and_rejections.md` | 11 KB | Bursts, kept vs rejected frames |
| `REPORTS/editing_breakdown.csv` | 11 KB | Per-photo adjustments (final, with waist correction) |
| `REPORTS/editing_breakdown_natural.csv` | 9 KB | Per-photo adjustments (natural versions) |
| `REPORTS/phase1_classification_report.md` | 3 KB | Phase 1 method, counts, findings |
| `REPORTS/qc_report.md` | 9 KB | Automated QC results |
| `REPORTS/quality_metrics.csv` | 128 KB | Sharpness, exposure, clipping, pHash per Vaishnavi frame (489) |
| `REPORTS/ranking.md` | 3 KB | Ranking and selection with reasons |
| `REPORTS/reel_storyboard.json` | 6 KB | Storyboard data |
| `REPORTS/reel_storyboard.md` | 3 KB | Shot-by-shot storyboard with timings |
| `REPORTS/source_manifest.csv` | 133 KB | All 1122 sources: size, dimensions, camera clock time, exposure, lens |

Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (00 download -> 12 README; `03b` writes the Phase 1 report), runnable in order.
