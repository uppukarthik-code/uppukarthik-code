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
G = json.load(open(os.path.join(P, 'REPORTS', 'grade_validation.json')))
L = ['# Ramya - beach ("By the sea"), with the kids', '',
     'Beach set for Ramya: frames of her alone and with the kids. Frames with the man, with Vaishnavi, or with bystanders are not used.', '',
     f'QC: {qc}  (details: `REPORTS/qc_report.md`)', '',
     '## What was done',
     '- **Source:** the read-only beach download (1122 camera JPEGs from a Canon R8 and a Canon 5D Mark III, plus the photographer\'s Lightroom edits of 122 R8 frames). Originals stay outside the repository (`/home/user/SOURCE_ROOT`) and are never modified.',
     '- **Identification:** outfit-based only (her red floral dress inside each person\'s segmentation mask), no face recognition. Every candidate frame was reviewed by eye, because Vaishnavi also wore red that day. Result: 252 frames of Ramya alone and 131 with the kids (`REPORTS/phase1_classification_report.md`).',
     '- **Look, photographer\'s edits first:** only 4 photographer edits show Ramya (all close portraits). Two are used exactly as delivered (IMG_3384, IMG_3387; byte-identical, MD5-checked). '
     f"Every other frame carries the photographer's grade **learned** from 107 aligned pairs of camera file and photographer edit, as a single global colour transform (3D LUT). On held-out pairs it brings the colour within {G['test_mean_dE2000_lut_vs_edit']} dE2000 of the photographer's edit (camera file: {G['test_mean_dE2000_camera_vs_edit']}). "
     'It is not the photographer\'s hand-tuned edit: per-photo exposure and contrast choices cannot be learned, so the graded frames look a little softer than IMG_3384 and IMG_3387. '
     'The 5D Mark III frames (369A…) have no photographer edits to check against, so they get the grade at 75% strength, chosen by eye.',
     '- **No reshaping of any kind, no retouching, no generative fill, no background changes;** crops are for framing only. QC checks that grading created no new clipping in the red dress.',
     '- **No names on screen.** The only text is a small BY THE SEA title at the end of the Reel. The kids\' names are not in the captions; add them if you want.',
     '- **Credit:** the look is the photographer\'s; credit them as they prefer when posting.',
     '- **Music:** no licensed track was supplied, so none was added. The Reel has a silent AAC track and every cut sits on a 96 BPM grid (one beat = 0.625 s); cut times are in `REPORTS/reel_storyboard.md`.', '',
     '## Deliverables', '', '| File | Specs | Notes |', '|---|---|---|']
L += lst('CAROUSEL', {**plan, 'carousel_preview.jpg': 'Preview sheet of the 10 slides in order'})
CL = json.load(open(os.path.join(P, 'ANALYSIS', 'overrides.json'))); SBS = json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))['shots']
nk = sum(CL[s['source'].rsplit('.', 1)[0] + '.JPG'] == 'RAMYA_WITH_KIDS' for s in SBS)
L += lst('REEL', {'ramya_by_the_sea_reel.mp4': f'{len(SBS)} shots ({nk} with the kids), cuts on a 96 BPM grid, small BY THE SEA end title'})
L += lst('COVER', {'reel_cover_1080x1920.jpg': 'Reel cover (IMG_3535), no text, face inside the grid crop', 'reel_cover_grid_preview_1080x1350.jpg': 'How the cover shows on the profile grid'})
L += lst('EDITED_PHOTOS')
L += lst('SELECTED', {'selected_contact_sheet.jpg': 'The 21 selected frames', 'selected.csv': 'Selected frames: class, look, slide, shot'})
L += lst('REPORTS', {'source_manifest.csv': 'The 390 Ramya frames: camera, exposure, class', 'classification.csv': 'Class of all 1122 beach frames (from visual review)',
     'phase1_classification_report.md': 'Method, counts, frame lists, how the grade was learned and tested', 'selection.md': 'Which frame goes where',
     'editing_breakdown.csv': 'Per-photo look: photographer edit or learned grade (+ strength)', 'grade_validation.json': 'Held-out test numbers for the learned grade',
     'quality_metrics.csv': 'Sharpness / exposure metrics per frame', 'reel_storyboard.md': 'Shot-by-shot storyboard with timings', 'reel_storyboard.json': 'Storyboard data',
     'carousel_plan.json': 'Carousel order, roles and crop boxes', 'captions_and_hashtags.md': '3 captions + hashtags', 'qc_report.md': 'Automated QC results'})
L += ['', 'Review and working sheets are in `ANALYSIS/`. Every step is a script in `scripts/` (01 manifest -> 14 README), runnable in order; `ANALYSIS/photographer_lut33.npy` is the learned grade.']
open(os.path.join(P, 'README.md'), 'w').write('\n'.join(L) + '\n'); print('README lines', len(L))
