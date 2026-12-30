"""README: every deliverable with its specs (read from the files themselves)."""
import os, sys, json, subprocess, csv
from PIL import Image
P = sys.argv[1]
def spec(p):
    sz = os.path.getsize(p) / 1e6
    if p.endswith(('.jpg', '.png')):
        w, h = Image.open(p).size; return f'{w}x{h} JPEG, {sz:.1f} MB'
    if p.endswith('.mp4'):
        pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)
        v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
        return f"{v['width']}x{v['height']}, {eval(v['r_frame_rate']):g} fps, {float(pr['format']['duration']):.2f} s, {v['codec_name']} {v.get('profile','')} + {a['codec_name']} (silent), {sz:.1f} MB"
    return f'{sz * 1000:.0f} KB' if sz < 1 else f'{sz:.1f} MB'
def lst(d, desc=None):
    out = []
    for f in sorted(os.listdir(os.path.join(P, d))):
        p = os.path.join(P, d, f)
        if os.path.isfile(p): out.append(f'| `{d}/{f}` | {spec(p)} | {(desc or {}).get(f, "")} |')
    return out
plan = {l['file']: f"Slide {l['slide']}: {l['role']}" for l in json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))}
qc = open(os.path.join(P, 'REPORTS', 'qc_report.md')).read().strip().splitlines()[-1]
L = ['# Vaishnavi - beach portrait editorial ("By the sea")', '', '> **Alternate, not final.** The final beach version is the photographer\'s edit in `VAISHNAVI_BEACH_PRO_PROJECT/`.', '',
     'Second set, from the shared Drive `beach` folder. Canon EOS R8 + RF 50mm F1.8 STM (all selected frames); the folder also holds 133 Canon EOS 5D Mark III frames.', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** 1122 JPEGs downloaded read-only from the shared Drive folder; the CR3 RAW files of all Vaishnavi frames were downloaded from its `raw` folder and the 18 selected frames were developed from **RAW**. Originals are never modified and are kept outside the repository (`/home/user/SOURCE_ROOT/set2`).',
     '- **Identification:** outfit-based only (her red top over a white floral skirt vs. the second woman\'s red floral dress, measured inside each person\'s segmentation mask), no face recognition; every class reviewed on contact sheets, 230 manual overrides with reasons. 483 solo frames; 513 frames of other subjects, 107 with others and 6 with a person at the edge were excluded (`REPORTS/phase1_classification_report.md`).',
     '- **Her references:** the four beach photos she chose were matched to IMG_2857, 2866, 2888 and 2956; all four are used, and the grade was built to match her reference edits: bright, airy exposure metered on her face, soft matte blacks, gentle highlight roll-off that keeps sky and surf detail, a clean pale-blue sea and sky, a rich but unclipped red top, olive (not neon) greens and warm, natural skin.',
     '- **Edit (per image, from RAW):** camera white balance, lens vignetting correction, face-metered exposure with per-image trims, log highlight shoulder, matte tone curve, HSL as above, chroma-only noise reduction (no skin smoothing), face/hair-weighted sharpening, fine grain. Every value is in `REPORTS/editing_breakdown.csv`.',
     '- **Waist/tummy (client request "tummy should look flat"):** subtle local liquify-style warp around the waist only (10 % of half-width), automatically reduced near straight lines (boats, horizon) so nothing bends; off for the seated, back-view and still-life frames (2905, 2956, 2971, 3223). **Un-reshaped versions** are in `EDITED_PHOTOS/_natural_no_reshape/` and `EXPORTS/carousel_natural_no_reshape/`.',
     '- **No generative fill, no background changes, no face reshaping;** crops are for framing only.',
     '- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
L += lst('REEL', {'vaishnavi_by_the_sea_reel.mp4': '15 shots, cuts on a 96 BPM grid, small BY THE SEA end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover, no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS'); L += lst('EDITED_PHOTOS/_natural_no_reshape')
L += lst('EXPORTS'); L += lst('EXPORTS/carousel_natural_no_reshape') if os.path.isdir(os.path.join(P, 'EXPORTS', 'carousel_natural_no_reshape')) else []
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 18 selected originals', 'selected.csv': 'Selected frames with their role'})
L += lst('REPORTS', {'source_manifest.csv': 'All 1122 sources: size, dimensions, camera clock time, exposure, lens', 'classification.csv': 'Class of every frame (+ manual overrides with reasons)',
     'phase1_classification_report.md': 'Phase 1 method, counts, findings', 'quality_metrics.csv': 'Sharpness, exposure, clipping, pHash per Vaishnavi frame (489)',
     'duplicates_and_rejections.md': 'Bursts, kept vs rejected frames', 'ranking.md': 'Ranking and selection with reasons', 'editing_breakdown.csv': 'Per-photo adjustments (final, with waist correction)',
     'editing_breakdown_natural.csv': 'Per-photo adjustments (natural versions)', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + 18 hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (00 download -> 12 README; `03b` writes the Phase 1 report), runnable in order.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
