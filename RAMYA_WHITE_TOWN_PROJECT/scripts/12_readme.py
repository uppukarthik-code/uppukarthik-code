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
L = ['# Ramya - White Town', '',
     'French Town set for Ramya, from the second photographer\'s finished edits (Sony A7R III + FE 85mm F1.8, Drive folder "Shree white town pic").', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** the 163 photographer-edited JPEGs already downloaded read-only for the Vaishnavi White Town set (MD5-verified, kept outside the repository and never modified). 28 of them show Ramya alone; 20 were selected.',
     '- **Identification:** outfit-based only (her blue print dress inside each person\'s segmentation mask), no face recognition; all 28 checked by eye. Frames with Vaishnavi are excluded. The kids do not appear in this folder.',
     '- **Look:** **not re-graded.** These are the photographer\'s Lightroom edits, used exactly as delivered: `EDITED_PHOTOS/` holds byte-identical copies (MD5-checked in QC). Output sharpening after downsizing never creates new clipping.',
     '- **No reshaping of any kind, no retouching, no generative fill, no background changes;** crops are for framing only.',
     '- **No names on screen.** The only text is a small WHITE TOWN title at the end of the Reel.',
     '- **Credit:** these edits are the photographer\'s work; credit them as they prefer when posting.',
     '- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md`.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
L += lst('REEL', {'ramya_white_town_reel.mp4': '16 shots, cuts on a 96 BPM grid, small WHITE TOWN end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover, no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS', {})
L += lst('EXPORTS'); L += lst('EXPORTS/carousel_natural_no_reshape') if os.path.isdir(os.path.join(P, 'EXPORTS', 'carousel_natural_no_reshape')) else []
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 20 selected frames', 'selected.csv': 'Selected frames: slide, shot, source MD5'})
L += lst('REPORTS', {'source_manifest.csv': 'All 163 sources in the folder: MD5, size, camera, lens, software', 'classification.csv': 'Class of every frame (+ manual overrides with reasons)',
     'phase1_classification_report.md': 'Phase 1 method, counts, findings', 'selection.md': 'Which frame goes where',
     'editing_breakdown.csv': 'Per-photo record: photographer edit kept as delivered, MD5', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 12 README), runnable in order.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
