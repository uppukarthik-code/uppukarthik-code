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
L = ['# Vaishnavi - White Town, her favourites', '', '> **FINAL French Town version** (chosen by the client). The set-1 Canon R8 version in `VAISHNAVI_PROJECT/` is kept only as an alternate.', '',
     'Third deliverable set, built around the 15 French Town photos Vaishnavi picked. They come from a second photographer (Sony A7R III + FE 85mm F1.8, Drive folder "Shree white town pic"), not from the set-1 Canon download.', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** 163 JPEGs downloaded read-only from the shared Drive folder, every file MD5-verified. They are the photographer\'s finished Lightroom edits; no RAW files were in the folder. Originals are kept outside the repository (`/home/user/SOURCE_ROOT/set3`) and never modified.',
     '- **Her favourites:** all 16 uploads were found in this folder by feature matching (15 distinct photos; two uploads are the same frame) and confirmed visually (`REPORTS/phase1_classification_report.md`).',
     '- **Identification:** outfit-based only (pink tie-dye vs. the other woman\'s blue print, inside each person\'s segmentation mask), no face recognition; every frame reviewed. 124 solo frames; 28 of the other woman and 11 with both women were excluded.',
     '- **Look:** **not re-graded.** The warm, vivid look is the photographer\'s edit, which is what she chose, so colours and tones are kept exactly as delivered. Output sharpening after downsizing is limited so it never creates new clipping. QC notes that the brightest hot-pink areas of the dress are already at 255 in the photographer\'s files (up to 50% of dress pixels in DSC07989); that is part of the delivered edit and cannot be recovered from a JPEG.',
     '- **Waist/tummy (client request "tummy should look flat"):** the same subtle local warp as sets 1 and 2 (10% of half-width, reduced near straight lines such as railings and door frames), applied to 10 of the 16 frames; close-ups and the hand detail have no visible waist and are unchanged. The **natural versions** in `EDITED_PHOTOS/_natural_no_reshape/` are byte-identical copies of the photographer\'s files; `EXPORTS/carousel_natural_no_reshape/` is the carousel made from them.',
     '- **No generative fill, no background changes, no face reshaping;** crops are for framing only.',
     '- **Credit:** these edits are the photographer\'s work (owner of the Drive folder); credit them as they prefer when posting.',
     '- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
L += lst('REEL', {'vaishnavi_white_town_reel.mp4': '16 shots (15 favourites + bracelet detail), cuts on a 96 BPM grid, small WHITE TOWN end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover, no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS'); L += lst('EDITED_PHOTOS/_natural_no_reshape')
L += lst('EXPORTS'); L += lst('EXPORTS/carousel_natural_no_reshape') if os.path.isdir(os.path.join(P, 'EXPORTS', 'carousel_natural_no_reshape')) else []
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 16 selected frames', 'selected.csv': 'Selected frames: favourite?, slide, shot, source MD5'})
L += lst('REPORTS', {'source_manifest.csv': 'All 163 sources: MD5, size, camera, lens, software', 'classification.csv': 'Class of every frame (+ manual overrides with reasons)',
     'phase1_classification_report.md': 'Phase 1 method, counts, findings', 'selection.md': 'Which favourite goes where',
     'editing_breakdown.csv': 'Per-photo changes (waist warp only; grade kept as delivered)', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + 18 hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 12 README), runnable in order.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
