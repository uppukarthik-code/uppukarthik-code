"""Phase 1 report, selection, selected contact sheet (Ramya, beach)."""
import os, sys, json, csv, collections
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS')
rows = list(csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))); cnt = collections.Counter(r['class'] for r in rows)
G = json.load(open(os.path.join(P, 'REPORTS', 'grade_validation.json'))); SEL = json.load(open(os.path.join(A, 'selects.json')))
def runs(fs):
    out = []
    for pre in ('369A', 'IMG_'):
        ks = sorted(int(f[4:8]) for f in fs if f.startswith(pre)); g = []
        for k in ks:
            if g and g[-1][1] + 1 == k: g[-1][1] = k
            else: g.append([k, k])
        out += [f'{pre}{a}' if a == b else f'{pre}{a}-{b}' for a, b in g]
    return ', '.join(out)
L = ['# Phase 1 - Classification report (Ramya, beach)', '',
     'Source: the same read-only beach download as the Vaishnavi beach sets: **1122 camera JPEGs** (989 Canon EOS R8, IMG_2779-3767; 133 Canon 5D Mark III, 369A1052-1230) '
     'plus the photographer\'s Lightroom edits of 122 R8 frames (`set3/photo123`).', '',
     '## Method (no face recognition)',
     '1. Person detection + segmentation (YOLO11m-seg, detection only) from the shared beach analysis; outfit colour inside each mask gives a first sort '
     '(red floral dress = Ramya; red top with white floral skirt = Vaishnavi; white printed shirt = the man; small people = kids or bystanders) - `ANALYSIS/presort.csv`.',
     '2. **Every candidate frame was then reviewed by eye** on contact sheets (`ANALYSIS/sheets/review_01-09.jpg`), and uncertain frames at larger size. '
     'The outfit rule alone was not reliable: Vaishnavi and Ramya both wear red, so the visual review decides.',
     '3. Per your choice, only frames with **Ramya alone** or **Ramya with the kids** are used. Frames with the man, with Vaishnavi, or with bystanders who cannot be cropped out are excluded.', '',
     '| Class | Frames | Used? |', '|---|---|---|']
USE = {'RAMYA_SOLO': 'yes', 'RAMYA_WITH_KIDS': 'yes', 'RAMYA_SOLO_BG': 'only if the bystander crops out (none used)', 'KIDS_ONLY': 'no (could be added on request)'}
L += [f'| {c} | {n} | {USE.get(c, "no")} |' for c, n in cnt.most_common()]
L += ['', f"- **RAMYA_SOLO:** {runs([r['filename'] for r in rows if r['class'] == 'RAMYA_SOLO'])}",
      f"- **RAMYA_WITH_KIDS:** {runs([r['filename'] for r in rows if r['class'] == 'RAMYA_WITH_KIDS'])}",
      f"- **KIDS_ONLY (not used):** {runs([r['filename'] for r in rows if r['class'] == 'KIDS_ONLY'])}", '',
      '## The photographer\'s look', 'Only four photographer edits show Ramya (IMG_3383, 3384, 3387, 3388, all close portraits). Two of them (3384, 3387) are used exactly as delivered. '
      'For every other frame the photographer\'s grade was **learned** from the 107 pixel-aligned pairs of camera JPEG and photographer edit, as one global colour transform '
      '(33x33x33 3D LUT; scripts/04_learn_grade.py), with Ramya\'s four edits weighted 20x because they share her light and dress.', '',
      f"- Held-out test pairs (every 5th pair, not used for fitting): mean colour difference to the photographer's edit **{G['test_mean_dE2000_camera_vs_edit']} -> {G['test_mean_dE2000_lut_vs_edit']} dE2000** (camera JPEG -> learned grade).",
      '- Ramya\'s own edits, each tested with the LUT fitted without it: ' + '; '.join(f"{k[4:8]} {v['camera']} -> {v['lut_ramya_weighted']}" for k, v in G['ramya_leave_one_out_weighted'].items()) + ' dE2000.',
      '- What remains is mostly per-photo exposure and contrast that the photographer set by hand on each frame. A single global grade cannot know it, so the graded frames are a little flatter than the hand-edited ones.',
      '- The 5D Mark III frames (369A...) have no photographer edits, so the grade cannot be measured for that camera. It is applied at 75% strength, chosen by eye: at full strength those frames looked milky.']
open(os.path.join(P, 'REPORTS', 'phase1_classification_report.md'), 'w').write('\n'.join(L) + '\n')
car = {l['source']: l['slide'] for l in json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))}
reel = {s['source']: s['shot'] for s in json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))['shots']}
cl = {r['filename'].rsplit('.', 1)[0] + '.jpg': r['class'] for r in rows}
ed = {r['output'].replace('_edit', ''): r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'editing_breakdown.csv')))}
M = ['# Selection', '', f'{len(SEL)} frames, best of each burst (face sharpness and exposure, `REPORTS/quality_metrics.csv`), then chosen by eye for expression and variety. '
     f"{sum(cl[f] == 'RAMYA_WITH_KIDS' for f in SEL)} of them are with the kids.", '',
     '| Frame | Class | Look | Carousel | Reel | Cover |', '|---|---|---|---|---|---|']
M += [f"| {f} | {cl[f]} | {'photographer edit' if 'kept' in ed[f]['grade'] else 'learned grade x' + ed[f]['strength']} | {car.get(f, '-')} | {reel.get(f, '-')} | {'yes' if f == 'IMG_3535.jpg' else '-'} |" for f in SEL]
open(os.path.join(P, 'REPORTS', 'selection.md'), 'w').write('\n'.join(M) + '\n')
TH = os.path.join(P, 'ANALYSIS', 'selected_thumbs'); os.makedirs(TH, exist_ok=True)
from PIL import Image
for f in SEL:
    im = Image.open(os.path.join(P, 'EDITED_PHOTOS', f.replace('.jpg', '_edit.jpg'))); im.draft('RGB', (800, 800)); im = im.convert('RGB'); im.thumbnail((600, 600)); im.save(os.path.join(TH, f), quality=85)
sheet(SEL, TH, os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=7, cell=300, title=f'Selected frames ({len(SEL)}) - edited')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'look', 'carousel_slide', 'reel_shot'])
    for f in SEL: w.writerow([f, cl[f], ed[f]['grade'], car.get(f, ''), reel.get(f, '')])
print('reports written')
