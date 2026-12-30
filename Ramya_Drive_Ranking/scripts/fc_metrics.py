"""Ramya in the French colony camera photos: capture time, bursts and face sharpness (pose keypoints for the face area; detection only, no recognition)."""
import csv, json, numpy as np, cv2
from PIL import Image
from ultralytics import YOLO
from concurrent.futures import ThreadPoolExecutor
SRC = '/home/user/SOURCE_ROOT/french colony/jpeg/'; OUT = '/home/user/uppukarthik-code/Ramya_Drive_Ranking/'
C = list(csv.DictReader(open('/home/user/uppukarthik-code/VAISHNAVI_PROJECT/REPORTS/classification.csv')))
F = sorted(r['filename'] for r in C if r['cls'] == 'OTHER_SUBJECT'); ROT = {r['filename']: int(r['rot_ccw'] or 0) for r in C}
m = YOLO('/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT/yolo11s-pose.pt')
def load(f):
    im = Image.open(SRC + f); t = im.getexif().get_ifd(0x8769).get(36867) or im.getexif().get(306)
    im.draft('RGB', (2000, 2000)); a = im.convert('RGB')
    if ROT[f]: a = a.rotate(ROT[f], expand=True)
    return f, t, a
res = {}
with ThreadPoolExecutor(4) as ex:
    for f, t, a in ex.map(load, F):
        A = np.asarray(a); r = m.predict(A[:, :, ::-1], imgsz=960, verbose=False, conf=0.25)[0]
        d = dict(time=t, size=a.size, n=int(len(r.boxes)), fs=None, face=None, lum=float(np.asarray(a.convert('L')).mean()))
        if len(r.boxes):
            j = int(np.argmax((r.boxes.xywh[:, 2] * r.boxes.xywh[:, 3]).cpu().numpy())); k = r.keypoints.data[j].cpu().numpy()
            v = k[:5][k[:5, 2] > 0.4]
            d['area'] = float((r.boxes.xywh[j, 2] * r.boxes.xywh[j, 3]).item() / (a.size[0] * a.size[1]))
            if len(v) >= 2:
                cx, cy = v[:, 0].mean(), v[:, 1].mean(); S = max(np.ptp(v[:, 0]) * 2.6, np.ptp(v[:, 1]) * 3.2, 40)
                g = np.asarray(a.convert('L')).astype(np.float32)[int(max(cy - S / 2, 0)):int(cy + S / 2), int(max(cx - S / 2, 0)):int(cx + S / 2)]
                if g.size > 100:
                    d['fs'] = float(cv2.Laplacian(cv2.resize(g, (256, 256), interpolation=cv2.INTER_AREA), cv2.CV_32F).var()); d['face'] = [float(cx), float(cy), float(S)]
        res[f] = d
# bursts: consecutive frames no more than 2 s apart
import datetime as dt
ts = lambda f: dt.datetime.strptime(res[f]['time'], '%Y:%m:%d %H:%M:%S')
B, cur = [], [F[0]]
for a, b in zip(F, F[1:]):
    if (ts(b) - ts(a)).total_seconds() <= 2 and int(b[4:8]) - int(a[4:8]) == 1: cur.append(b)
    else: B.append(cur); cur = [b]
B.append(cur)
for b in B:
    mx = max((res[f]['fs'] or 0) for f in b) or 1
    for f in b: res[f]['tech_rel'] = round((res[f]['fs'] or 0) / mx, 3)
json.dump(res, open(OUT + 'scripts/fc_metrics.json', 'w'), indent=0); json.dump(B, open(OUT + 'scripts/fc_bursts.json', 'w'))
print(len(F), len(B), sum(1 for d in res.values() if d['fs'] is None))
