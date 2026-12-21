"""Phase 1 report, selection, selected contact sheet (Ramya, White Town / Sony set)."""
import os, sys, json, csv, hashlib, collections
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS'); SR = '/home/user/SOURCE_ROOT/set3/white_town'
TH = os.path.join(P, '..', 'VAISHNAVI_WHITE_TOWN_PROJECT', 'ANALYSIS', 'thumbs_raw')
rows = list(csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))); cnt = collections.Counter(r['cls'] for r in rows)
SEL = json.load(open(os.path.join(A, 'selects.json'))); cl = {r['filename']: r['cls'] for r in rows}
R = [r['filename'] for r in rows if r['cls'] == 'RAMYA_SOLO']
L = ['# Phase 1 - Classification report (Ramya, White Town)', '',
     'Source: the same read-only Drive download as the Vaishnavi White Town set: **163 JPEGs**, DSC07897-DSC08262, Sony ILCE-7RM3 + FE 85mm F1.8, '
     'already edited by the second photographer in Lightroom Classic (5304x7952). No RAW files in the folder.', '',
     '## Method (no face recognition)',
     '- Outfit-based classification shared with `VAISHNAVI_WHITE_TOWN_PROJECT` (YOLO11m-seg person masks; blue print dress vs pink tie-dye dress; manual overrides).',
     '- All 28 blue-dress frames were then checked by eye (`ANALYSIS/ramya_candidates.jpg`): every one shows Ramya alone. The 11 frames with both women are excluded.',
     '- The kids (Ashra and Aariv) do not appear anywhere in this folder, so the French Town set is Ramya alone.', '',
     '| Class | Frames |', '|---|---|'] + [f'| {c} | {n} |' for c, n in cnt.most_common()] + ['',
     '**RAMYA_SOLO:** ' + ', '.join(f[3:8] for f in R)]
open(os.path.join(P, 'REPORTS', 'phase1_classification_report.md'), 'w').write('\n'.join(L) + '\n')
car = {l['source']: l['slide'] for l in json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))}
reel = {s['source']: s['shot'] for s in json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))['shots']}
M = ['# Selection', '', f'{len(SEL)} of the 28 frames, best of each burst, covering every location: the wooden door no. 16, the tree-lined street, the stone Buddha garden, '
     'the frangipani, the bokeh close-ups, the staircase railing, the yellow wall, the palm tree, and the camera at the carved door.', '',
     '| Frame | Carousel | Reel | Cover |', '|---|---|---|---|']
M += [f"| {f} | {car.get(f, '-')} | {reel.get(f, '-')} | {'yes' if f == 'DSC08120.jpg' else '-'} |" for f in SEL]
M += ['', '**Not used (near-duplicates of a select):** ' + ', '.join(f[3:8] for f in R if f not in SEL)]
open(os.path.join(P, 'REPORTS', 'selection.md'), 'w').write('\n'.join(M) + '\n')
sheet(SEL, TH, os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=7, cell=300, title=f'Selected frames ({len(SEL)}) - photographer edits as delivered')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'carousel_slide', 'reel_shot', 'md5_source'])
    for f in SEL: w.writerow([f, cl[f], car.get(f, ''), reel.get(f, ''), hashlib.md5(open(os.path.join(SR, f), 'rb').read()).hexdigest()])
print('reports written')
