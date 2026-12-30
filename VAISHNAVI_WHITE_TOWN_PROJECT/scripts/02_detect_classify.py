"""Phase 1 (White Town set): person segmentation (YOLO11m-seg, detection only - no identity model) and outfit colours inside each mask.
Pink tie-dye dress = Vaishnavi; indigo/blue print dress = the other woman. Manual overrides in ANALYSIS/overrides.json win."""
import os, sys, json, csv, numpy as np, cv2
from ultralytics import YOLO
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS'); TH = os.path.join(A, 'thumbs_raw')
seg = YOLO(os.path.join(P, 'yolo11m-seg.pt'))
def feats(img, mask):
    m = cv2.erode(mask.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    if m.sum() < 200: m = mask > 0
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)[m]; h, s, v = (hsv[:, i].astype(int) for i in range(3)); n = max(len(h), 1)
    return dict(pink=float((((h >= 140) | (h <= 4)) & (s > 60) & (v > 90)).sum() / n), blue=float(((h >= 95) & (h <= 130) & (s > 50) & (v > 35)).sum() / n))
OV = json.load(open(os.path.join(A, 'overrides.json'))) if os.path.exists(os.path.join(A, 'overrides.json')) else {}
rows = []
for f in sorted(os.listdir(TH)):
    a = cv2.cvtColor(cv2.imread(os.path.join(TH, f)), cv2.COLOR_BGR2RGB); H, W = a.shape[:2]
    r = seg.predict(a[:, :, ::-1], imgsz=1024, classes=[0], conf=0.25, retina_masks=True, verbose=False)[0]; ps = []
    if r.masks is not None:
        for m, c in zip(r.masks.data.cpu().numpy(), r.boxes.conf.cpu().numpy()):
            m = cv2.resize(m, (W, H)) > 0.5; ar = m.mean()
            if c >= 0.4 and ar >= 0.002: ps.append(dict(conf=float(c), area=float(ar), **feats(a, m)))
    ps.sort(key=lambda p: -p['area'])
    out = lambda p: 'PINK' if p['pink'] >= 0.08 and p['pink'] >= 2.5 * p['blue'] else 'BLUE' if p['blue'] >= 0.08 and p['blue'] >= 2.5 * p['pink'] else '?'
    o = [out(p) for p in ps]; note = ''
    if not ps: cls = 'NO_PERSON'
    elif 'PINK' in o and 'BLUE' in o: cls = 'WITH_OTHERS'; note = 'pink+blue both visible'
    elif o[0] == 'BLUE': cls = 'OTHER_SUBJECT'
    elif o[0] == 'PINK': cls = 'VAISHNAVI_SOLO' if len(ps) == 1 else 'SOLO_WITH_BACKGROUND_PERSON' if all(p['area'] < 0.15 * ps[0]['area'] for p in ps[1:]) else 'WITH_OTHERS'
    else: cls = 'UNSURE'
    if f in OV: cls, note = OV[f]['class'], 'MANUAL: ' + OV[f]['reason']
    m = ps[0] if ps else {}
    rows.append(dict(filename=f, cls=cls, n_persons=len(ps), main_area=round(m.get('area', 0), 4), main_pink=round(m.get('pink', 0), 3), main_blue=round(m.get('blue', 0), 3), note=note))
with open(os.path.join(P, 'REPORTS', 'classification.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections; print(collections.Counter(r['cls'] for r in rows))
for k in ('OTHER_SUBJECT', 'WITH_OTHERS', 'UNSURE', 'NO_PERSON', 'SOLO_WITH_BACKGROUND_PERSON'):
    print(k, [r['filename'][3:8] for r in rows if r['cls'] == k])
