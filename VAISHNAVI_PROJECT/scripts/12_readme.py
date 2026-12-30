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
L = ['# Vaishnavi — French Colony portrait editorial', '', '> **Alternate, not final.** The final French Town version is the White Town set built around her favourites, in `VAISHNAVI_WHITE_TOWN_PROJECT/`.', '',
     'Pondicherry, White Town · 20 Dec 2026, 12:04–13:15 IST · Canon EOS R8 + RF 50mm F1.8 STM.', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** 550 JPEGs downloaded read-only from the shared Drive folder (MD5-verified); the 16 selected frames were re-developed from their **CR3 RAW** files. Originals are never modified and are kept outside the repository (`/home/user/SOURCE_ROOT`).',
     '- **Identification:** outfit-based only (pink tie-dye vs. indigo print inside each person\'s segmentation mask), no face recognition; every class reviewed on contact sheets. 152 solo frames + 24 with small background people; 370 frames of the second woman and 4 frames with both women were excluded.',
     '- **Edit:** per-image measured white balance and face-metered exposure, highlight recovery, contrast, HSL (soft greens, rich but unclipped pink, protected skin), cream/olive split tone, light film fade, chroma-only noise reduction (no skin smoothing), face/hair-weighted sharpening, fine grain.',
     '- **Waist/tummy (client request):** subtle local liquify-style warp around the waist only — strongest on the side that bulges, automatically reduced next to straight architecture so no lines bend. Per-image amount in `REPORTS/editing_breakdown.csv`. **Un-reshaped versions** are in `EDITED_PHOTOS/_natural_no_reshape/` and `EXPORTS/carousel_natural_no_reshape/`.',
     '- **Music:** no licensed track was supplied. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (see storyboard) so a track can be laid in later.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
L += lst('REEL', {'vaishnavi_french_colony_reel.mp4': '15 shots, cuts on a 96 BPM grid, small PONDICHERRY end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover, no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS'); L += lst('EDITED_PHOTOS/_natural_no_reshape')
L += lst('EXPORTS'); L += lst('EXPORTS/carousel_natural_no_reshape') if os.path.isdir(os.path.join(P, 'EXPORTS', 'carousel_natural_no_reshape')) else []
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 16 selected originals', 'selected.csv': 'Selected frames with their role'})
L += lst('REPORTS', {'source_manifest.csv': 'All 550 sources: size, dimensions, capture time, exposure, lens', 'classification.csv': 'Class of every frame (+ manual overrides with reasons)',
     'phase1_classification_report.md': 'Phase 1 method, counts, findings', 'quality_metrics.csv': 'Sharpness, exposure, clipping, pHash per Vaishnavi frame',
     'duplicates_and_rejections.md': 'Bursts, kept vs rejected frames', 'ranking.md': 'Ranking and selection with reasons', 'editing_breakdown.csv': 'Per-photo adjustments (final, with waist correction)',
     'editing_breakdown_natural.csv': 'Per-photo adjustments (natural versions)', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + 18 hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (00 download → 12 README), runnable in order.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
