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
L = ['# Vaishnavi - beach ("By the sea"), photographer\'s edit', '', '> **FINAL beach version** (chosen by the client). The RAW-graded version in `VAISHNAVI_BEACH_PROJECT/` is kept only as an alternate.', '',
     'Rebuild of the beach set from the photographer\'s own Lightroom edits instead of my RAW grade. The RAW version stays unchanged in `VAISHNAVI_BEACH_PROJECT/`.', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** 122 edited JPEGs from the Drive folder "Shree photo 123" (Canon EOS R8 + RF 50mm F1.8 STM), downloaded read-only and MD5-verified. The "Shree photo" folder holds re-exports of 40 of the same edits and adds nothing. Originals are kept outside the repository (`/home/user/SOURCE_ROOT/set3`) and never modified.',
     '- **Why this version:** the beach photos Vaishnavi picked **are** these photographer edits (IMG_2857, 2866, 2888, 2956, then 2989, 3139, 3167; mean difference under 1 level of 255), so this is exactly the look she likes.',
     '- **Identification:** each frame keeps the class of its camera original from the reviewed beach classification (outfit-based, no face recognition). 95 of the 122 are Vaishnavi alone; frames with the other woman or with others are never used.',
     '- **Selection:** same story as the RAW beach set, with **all seven of her picks in both the carousel and the Reel**. Where the photographer did not edit a frame I had chosen, the nearest edited frame of the same moment replaces it (`REPORTS/selection.md`); 16 frames in all.',
     '- **Look:** **not re-graded**: colours and tones are the photographer\'s, as delivered. Output sharpening after downsizing is limited so it never creates new clipping (checked in QC against each source file).',
     '- **Waist/tummy (client request "tummy should look flat"):** the same subtle local warp as the other sets (10% of half-width, reduced near straight lines such as boat hulls and the horizon); off for the seated back view (2956), skipped automatically on the close-up 3270. The **natural versions** in `EDITED_PHOTOS/_natural_no_reshape/` are byte-identical copies of the photographer\'s files; `EXPORTS/carousel_natural_no_reshape/` is the carousel made from them.',
     '- **No generative fill, no background changes, no face reshaping;** crops are for framing only.',
     '- **Credit:** these edits are the photographer\'s work (owner of the Drive folder); credit them as they prefer when posting.',
     '- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md` so a track can be laid in later.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
L += lst('REEL', {'vaishnavi_by_the_sea_reel_photographer_edit.mp4': '16 shots, all seven of her picks, cuts on a 96 BPM grid, small BY THE SEA end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover, no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS'); L += lst('EDITED_PHOTOS/_natural_no_reshape')
L += lst('EXPORTS'); L += lst('EXPORTS/carousel_natural_no_reshape') if os.path.isdir(os.path.join(P, 'EXPORTS', 'carousel_natural_no_reshape')) else []
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 16 selected frames', 'selected.csv': 'Selected frames: her pick?, slide, shot, source MD5'})
L += lst('REPORTS', {'source_manifest.csv': 'All 122 sources: MD5, size, camera, lens, software', 'classification.csv': 'Class of every frame (+ manual overrides with reasons)',
     'phase1_classification_report.md': 'Sources, reference match, classes', 'selection.md': 'Which frame goes where, and what it replaces',
     'editing_breakdown.csv': 'Per-photo changes (waist warp only; grade kept as delivered)', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + 18 hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review/working sheets (contact sheets per class, comparisons) are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 12 README), runnable in order.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
