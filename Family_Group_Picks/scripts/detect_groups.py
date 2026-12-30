"""Find beach frames that may show all four (Ramya, Vaishnavi, Ashra, Aariv): person detection only (counts and sizes), no recognition."""
import csv, json, numpy as np
from PIL import Image
from ultralytics import YOLO
from concurrent.futures import ThreadPoolExecutor
P = '/home/user/uppukarthik-code/'; SRC = '/home/user/SOURCE_ROOT/set2/jpeg/'
V = {r['filename']: r for r in csv.DictReader(open(P + 'VAISHNAVI_BEACH_PROJECT/REPORTS/classification.csv'))}
R = {r['filename']: r for r in csv.DictReader(open(P + 'RAMYA_BEACH_PROJECT/REPORTS/classification.csv'))}
C = sorted(f for f in V if V[f]['cls'] == 'WITH_OTHERS' or R[f]['class'] in ('RAMYA_WITH_KIDS', 'VAISHNAVI', 'KIDS_ONLY', 'WITH_MAN') or V[f]['cls'] == 'OTHER_SUBJECT' and R[f]['class'] == 'NOT_RAMYA')
m = YOLO(P + 'VAISHNAVI_WHITE_TOWN_PROJECT/yolo11m-seg.pt')
def load(f):
    im = Image.open(SRC + f); im.draft('RGB', (1600, 1600)); a = im.convert('RGB'); r = int(V[f]['rot_ccw'] or 0)
    return f, (a.rotate(r, expand=True) if r else a)
out = {}
with ThreadPoolExecutor(4) as ex:
    for f, a in ex.map(load, C):
        r = m.predict(np.asarray(a)[:, :, ::-1], imgsz=1024, verbose=False, conf=0.3, classes=[0])[0]
        A = a.size[0] * a.size[1]; boxes = r.boxes.xyxy.cpu().numpy()
        out[f] = dict(n=int(len(boxes)), boxes=[[round(float(v), 1) for v in b] for b in boxes], areas=sorted([round(float((b[2]-b[0])*(b[3]-b[1])/A), 4) for b in boxes], reverse=True), size=a.size)
json.dump(out, open(P + 'Family_Group_Picks/scripts/detections.json', 'w'))
g = [f for f, d in out.items() if sum(x > 0.004 for x in d['areas']) >= 3]
print(len(C), 'candidates;', len(g), 'with 3+ people'); print(g)
