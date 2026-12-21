"""Technical best per burst (face sharpness, exposure penalties) + review sheets of burst bests with the learned photographer grade applied."""
import os, sys, csv, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
from grade import apply_lut
P = sys.argv[1]; V = os.path.join(P, '..', 'VAISHNAVI_BEACH_PROJECT')
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
B = json.load(open(os.path.join(P, 'ANALYSIS', 'bursts.json'))); rot = json.load(open(os.path.join(V, 'ANALYSIS', 'rotation.json')))
def tech(f):
    q = Q[f]; s = float(q['face_sharp'] or 0) or float(q['global_sharp']) * 0.5
    return s * (1 - min(float(q['clip_hi']) * 20, 0.5) - min(float(q['dress_clip']) * 5, 0.3))
best = []
for b in B:
    sc = {f: tech(f) for f in b}; m = max(sc.values()) or 1
    for f in b: Q[f]['tech_rel'] = round(sc[f] / m, 3)
    best.append(max(sc, key=sc.get))
json.dump(best, open(os.path.join(P, 'ANALYSIS', 'burst_best.json'), 'w'))
with open(os.path.join(P, 'REPORTS', 'quality_metrics.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(next(iter(Q.values())))); w.writeheader(); w.writerows(Q.values())
GT = os.path.join(P, 'ANALYSIS', 'thumbs_graded'); os.makedirs(GT, exist_ok=True)
for f in best:
    im = Image.open(os.path.join(V, 'ANALYSIS', 'thumbs_raw', f)).convert('RGB')
    if rot.get(f): im = im.rotate(rot[f], expand=True)
    apply_lut(im).save(os.path.join(GT, f), quality=88)
short = {'RAMYA_SOLO': 'S', 'RAMYA_SOLO_BG': 'S-bg', 'RAMYA_WITH_KIDS': 'KIDS'}
lab = {f: f'{short[Q[f]["cls"]]} b{len(b)}' for b in B for f in b}
for j in range(0, len(best), 56):
    sheet(best[j:j + 56], GT, os.path.join(P, 'ANALYSIS', 'sheets', f'burstbest_{j // 56 + 1}.jpg'), cols=8, cell=230, labels=lab,
          title=f'Ramya beach - best of each burst, learned photographer grade ({j + 1}-{min(j + 56, len(best))} of {len(best)})')
print(len(best), 'burst bests')
