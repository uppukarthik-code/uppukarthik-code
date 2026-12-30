"""Phase 1b: rule-based outfit classification from detections.json -> classification CSV + contact sheets.
Classes: VAISHNAVI_SOLO, SOLO_WITH_BACKGROUND_PERSON, WITH_OTHERS, OTHER_SUBJECT, NO_PERSON, UNSURE.
Manual overrides (after visual review) live in ANALYSIS/overrides.json and always win."""
import os, sys, json, csv
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS'); D = json.load(open(os.path.join(A, 'detections.json')))
OV = json.load(open(os.path.join(A, 'overrides.json'))) if os.path.exists(os.path.join(A, 'overrides.json')) else {}
def outfit(p):
    if p['pink'] >= 0.10 and p['pink'] >= 2.5 * p['blue']: return 'PINK'
    if p['blue'] >= 0.10 and p['blue'] >= 2.5 * p['pink']: return 'BLUE'
    return '?'
rows = []
for f, d in D.items():
    ps = [p for p in d['persons'] if p['conf'] >= 0.4 and p['area'] >= 0.002]
    for p in ps: p['outfit'] = outfit(p)
    main = ps[0] if ps else None; others = ps[1:]
    note = ''
    if not ps: cls = 'NO_PERSON'
    else:
        outs = {p['outfit'] for p in ps}
        if 'PINK' in outs and 'BLUE' in outs: cls = 'WITH_OTHERS'; note = 'pink+blue both visible'
        elif main['outfit'] == 'BLUE': cls = 'OTHER_SUBJECT'
        elif main['outfit'] == 'PINK':
            if not others: cls = 'VAISHNAVI_SOLO'
            elif all(o['area'] < 0.15 * main['area'] for o in others):
                cls = 'SOLO_WITH_BACKGROUND_PERSON'; note = f'{len(others)} small bg person(s)'
            else: cls = 'WITH_OTHERS'; note = 'second sizeable person'
        else:
            cls = 'UNSURE'; note = f"main pink={main['pink']:.2f} blue={main['blue']:.2f} area={main['area']:.3f}"
    if f in OV: cls, note = OV[f]['class'], 'MANUAL: ' + OV[f]['reason']
    m = main or {}
    rows.append(dict(filename=f, cls=cls, rot_ccw=d['rot'], n_persons=len(ps), main_area=round(m.get('area', 0), 4),
                     main_pink=round(m.get('pink', 0), 3), main_blue=round(m.get('blue', 0), 3), note=note))
with open(os.path.join(P, 'REPORTS', 'classification.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
rot = {r['filename']: r['rot_ccw'] for r in rows}
json.dump(rot, open(os.path.join(A, 'rotation.json'), 'w'))
from collections import Counter; c = Counter(r['cls'] for r in rows); print(c)
os.makedirs(os.path.join(A, 'sheets'), exist_ok=True)
for k in c:
    fs = [r['filename'] for r in rows if r['cls'] == k]
    for j in range(0, len(fs), 48):
        sheet(fs[j:j + 48], os.path.join(A, 'thumbs_raw'), os.path.join(A, 'sheets', f'{k}_{j // 48 + 1:02d}.jpg'),
              cols=8, cell=230, rot=rot, title=f'{k}  ({len(fs)} frames)  sheet {j // 48 + 1}')
