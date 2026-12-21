"""Pick technical best per burst (face sharpness normalised within burst, exposure penalties) and build review sheets."""
import os, sys, csv, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; SR = sys.argv[2]
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
B = json.load(open(os.path.join(P, 'ANALYSIS', 'bursts.json'))); rot = json.load(open(os.path.join(P, 'ANALYSIS', 'rotation.json')))
def tech(f):
    q = Q[f]; s = float(q['face_sharp'] or 0) or float(q['global_sharp']) * 0.5
    pen = 1 - min(float(q['clip_hi']) * 20, 0.5) - min(float(q['dress_clip']) * 5, 0.3)
    return s * pen
best = []
for b in B:
    sc = {f: tech(f) for f in b}; m = max(sc.values()) or 1
    for f in b: Q[f]['tech_rel'] = round(sc[f] / m, 3)
    best.append(max(sc, key=sc.get))
json.dump(best, open(os.path.join(P, 'ANALYSIS', 'burst_best.json'), 'w'))
lab = {f: f'b{i + 1}/{len(b)}' for i, b in enumerate(B) for f in b}
sheet(best[:42], os.path.join(P, 'ANALYSIS', 'thumbs_raw'), os.path.join(P, 'ANALYSIS', 'review_burstbest_a.jpg'), cols=7, cell=260, rot=rot, labels=lab)
sheet(best[42:], os.path.join(P, 'ANALYSIS', 'thumbs_raw'), os.path.join(P, 'ANALYSIS', 'review_burstbest_b.jpg'), cols=7, cell=260, rot=rot, labels=lab)
# face crops for expression/eyes review (all 176 frames)
FD = os.path.join(P, 'ANALYSIS', 'faces'); os.makedirs(FD, exist_ok=True); faces = []
for f, q in Q.items():
    fb = json.loads(q['face_box'])
    if not fb: continue
    im = Image.open(os.path.join(SR, f)); im.draft('RGB', (3000, 2000)); im = im.convert('RGB')
    if rot[f]: im = im.rotate(rot[f], expand=True)
    x, y, s, _ = fb; pad = s * 0.25
    im.crop((int(x - pad), int(y - pad), int(x + s + pad), int(y + s + pad))).resize((300, 300)).save(os.path.join(FD, f), quality=85); faces.append(f)
for j in range(0, len(faces), 60):
    sheet(faces[j:j + 60], FD, os.path.join(P, 'ANALYSIS', f'review_faces_{j // 60 + 1}.jpg'), cols=12, cell=150, labels={f: str(Q[f]['tech_rel']) for f in faces})
with open(os.path.join(P, 'REPORTS', 'quality_metrics.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(next(iter(Q.values())))); w.writeheader(); w.writerows(Q.values())
print(len(best), 'burst bests;', len(faces), 'faces')
