"""Phase 1 report, favourites match table, selection, selected contact sheet (White Town / Sony set)."""
import os, sys, json, csv, hashlib, collections
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS'); SR = '/home/user/SOURCE_ROOT/set3/white_town'
rows = list(csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))); cnt = collections.Counter(r['cls'] for r in rows)
FAV = json.load(open(os.path.join(A, 'favourites_match.json'))); SEL = json.load(open(os.path.join(A, 'selects.json')))
def runs(fs):
    ks = sorted(int(f[3:8]) for f in fs); g = []
    for k in ks:
        if g and g[-1][1] + 1 == k: g[-1][1] = k
        else: g.append([k, k])
    return ', '.join(f'{a:05d}' if a == b else f'{a:05d}-{b:05d}' for a, b in g)
L = ['# Phase 1 - Classification report (White Town, second photographer)', '',
     'Source: Drive folder **"Shree white town pic"** (shortcut inside the "Photos" folder), downloaded read-only, every file MD5-verified against Drive: '
     '**163 JPEGs**, DSC07897-DSC08262, Sony ILCE-7RM3 + FE 85mm F1.8, already edited by the photographer in Lightroom Classic (5304x7952). '
     'No RAW files are in the folder. The camera clock reads 2019-07-30, which is clearly not the shoot date, so no times are claimed. '
     'Same outing as set 1 (same outfits and locations), a different camera.', '',
     '## Method (no face recognition)', '1. YOLO11m-seg person segmentation (detection only).',
     '2. Pink-magenta vs indigo/blue pixel share inside each person mask: pink tie-dye dress = Vaishnavi, blue print dress = the other woman.',
     f'3. Visual review of every frame on a contact sheet; {sum(r["note"].startswith("MANUAL") for r in rows)} manual overrides with reasons in the CSV '
     '(stone Buddha statues detected as people, close-ups and hand details with too little dress visible, a blue/green dress read as unsure).', '',
     '| Class | Frames |', '|---|---|'] + [f'| {c} | {cnt.get(c, 0)} |' for c in ('VAISHNAVI_SOLO', 'SOLO_WITH_BACKGROUND_PERSON', 'WITH_OTHERS', 'OTHER_SUBJECT', 'NO_PERSON', 'UNSURE')] + ['']
for c, lab in (('VAISHNAVI_SOLO', 'VAISHNAVI_SOLO'), ('WITH_OTHERS', 'WITH_OTHERS (both women - never used)'), ('OTHER_SUBJECT', 'OTHER_SUBJECT (excluded)')):
    L.append(f'- **{lab}:** ' + runs([r['filename'] for r in rows if r['cls'] == c]))
L += ['', '## Her 16 French Town favourites', 'Matched by SIFT features + RANSAC homography (robust to crops and grading; no identity model). Every favourite matched one frame with 597-1206 inliers '
      '(runner-up frames at most 771, and only for near-identical burst neighbours); all confirmed visually (`ANALYSIS/overview/favourites_pairs.jpg`). '
      'Two of the 16 uploads are the same photo, so there are **15 distinct favourites**. None of them is in the set-1 (Canon R8) download.', '',
      '| Upload | Frame | Inliers | Class |', '|---|---|---|---|']
cl = {r['filename']: r['cls'] for r in rows}
L += [f'| {k} | {v[0][1]} | {v[0][0]} | {cl[v[0][1]]} |' for k, v in FAV.items()]
open(os.path.join(P, 'REPORTS', 'phase1_classification_report.md'), 'w').write('\n'.join(L) + '\n')
fav = sorted({v[0][1] for v in FAV.values()})
M = ['# Selection', '', f'All {len(fav)} distinct favourites are used (carousel and/or Reel), plus one detail frame: DSC08038 (her amber-bead bracelets and rings on the wooden railing) as a Reel texture beat.',
     'Frames were not re-ranked against her choice: her favourites define the set.', '',
     '| Frame | Favourite | Carousel | Reel |', '|---|---|---|---|']
car = {l['source']: l['slide'] for l in json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))}
reel = {s['source']: s['shot'] for s in json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))['shots']}
M += [f"| {f} | {'yes' if f in fav else '-'} | {car.get(f, '-')} | {reel.get(f, '-')} |" for f in SEL]
M += ['', '**Strong alternates not used:** 07901-07903 (carved door no. 16), 07946-07950 (Buddha statue garden), 08003-08008 (flower in hands), 08185-08190 (yellow wall through leaves), 08229-08242 (seated at the red door).']
open(os.path.join(P, 'REPORTS', 'selection.md'), 'w').write('\n'.join(M) + '\n')
sheet(SEL, os.path.join(A, 'thumbs_raw'), os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=8, cell=300, title=f'Selected frames ({len(SEL)}) - photographer edits as delivered')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'her_favourite', 'carousel_slide', 'reel_shot', 'md5_source'])
    for f in SEL: w.writerow([f, cl[f], f in fav, car.get(f, ''), reel.get(f, ''), hashlib.md5(open(os.path.join(SR, f), 'rb').read()).hexdigest()])
# natural versions must be byte-identical to the photographer's files
bad = [f for f in SEL if hashlib.md5(open(os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', f.replace('.jpg', '_edit.jpg')), 'rb').read()).digest() != hashlib.md5(open(os.path.join(SR, f), 'rb').read()).digest()]
print('natural copies identical to source:', not bad, bad)
