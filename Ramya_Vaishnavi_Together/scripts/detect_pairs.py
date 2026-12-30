"""Count people in every camera photo of the beach and French colony shoots (YOLO person detection only - no recognition), to find
frames where two or more sizeable people are in view; those frames are then checked by eye (outfits only) for Ramya and Vaishnavi
together. The White Town and photographer-edit folders were checked by eye directly. Usage: detect_pairs.py <set> <part> <nparts>"""
import os, sys, csv, json
from PIL import Image
from ultralytics import YOLO
H = '/home/user/uppukarthik-code'; S = '/home/user/SOURCE_ROOT'
def rot(p): return {r['filename']: int(r['rot_ccw'] or 0) for r in csv.DictReader(open(p))}
SETS = {'beach': (S + '/set2/jpeg', rot(H + '/VAISHNAVI_BEACH_PROJECT/REPORTS/classification.csv')),
        'french': (S + '/french colony/jpeg', rot(H + '/VAISHNAVI_PROJECT/REPORTS/classification.csv'))}
name, part, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); d, R = SETS[name]
m = YOLO(H + '/VAISHNAVI_WHITE_TOWN_PROJECT/yolo11s-pose.pt'); out = {}
F = sorted(f for f in os.listdir(d) if f.lower().endswith('.jpg'))[part::n]
for f in F:
    im = Image.open(os.path.join(d, f)); im.draft('RGB', (1000, 1000)); im = im.convert('RGB')
    if R.get(f): im = im.rotate(R[f], expand=True)
    im.thumbnail((960, 960)); W, Hh = im.size
    r = m.predict(im, conf=0.35, imgsz=640, verbose=False)[0]
    B = r.boxes.xyxy.cpu().numpy().tolist() if r.boxes is not None else []
    out[f'{name}/{f}'] = dict(n=len(B), areas=sorted([round((b[2]-b[0])*(b[3]-b[1])/(W*Hh), 4) for b in B], reverse=True))
json.dump(out, open(f'/tmp/claude-0/s/043320117723/scratchpad/det_{name}_{part}.json', 'w'))
