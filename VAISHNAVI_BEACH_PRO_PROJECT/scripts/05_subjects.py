"""Subject (person) box and face box for each select, full-res pixel coords [x, y, w, h]. Detection only (YOLO seg + pose keypoints), no identity."""
import os, sys, json, numpy as np
from PIL import Image
from ultralytics import YOLO
P = sys.argv[1]; SEL = json.load(open(os.path.join(P, 'ANALYSIS', 'selects.json')))
seg = YOLO(os.path.join(P, 'yolo11m-seg.pt')); pose = YOLO(os.path.join(P, 'yolo11s-pose.pt')); out = {}
for f in SEL:
    im = Image.open(os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', f.replace('.jpg', '_edit.jpg'))).convert('RGB'); W, H = im.size
    sc = 1600 / max(W, H); a = np.asarray(im.resize((int(W * sc), int(H * sc)), Image.LANCZOS))[:, :, ::-1]
    r = seg.predict(a, imgsz=1024, classes=[0], conf=0.25, verbose=False)[0]; box = None
    if len(r.boxes):
        j = int(np.argmax((r.boxes.xywh[:, 2] * r.boxes.xywh[:, 3]).cpu().numpy())); x0, y0, x1, y1 = (r.boxes.xyxy[j].cpu().numpy() / sc).tolist(); box = [x0, y0, x1 - x0, y1 - y0]
    k = pose.predict(a, imgsz=960, conf=0.25, verbose=False)[0]; face = None
    if k.keypoints is not None and len(k.boxes):
        j = int(np.argmax((k.boxes.xywh[:, 2] * k.boxes.xywh[:, 3]).cpu().numpy())); kp = k.keypoints.data[j].cpu().numpy()[:5]; v = kp[kp[:, 2] > 0.4]
        if len(v) >= 2:
            cx, cy = v[:, 0].mean() / sc, v[:, 1].mean() / sc; s = max(np.ptp(v[:, 0]), np.ptp(v[:, 1]), 20) / sc * 1.6; face = [float(x) for x in (cx - s / 2, cy - s / 2, s, s)]
    out[f] = dict(size=[W, H], box=box or [0, 0, W, H], face=face); print(f, [round(x) for x in out[f]['box']], face and [round(x) for x in face])
json.dump(out, open(os.path.join(P, 'ANALYSIS', 'subjects.json'), 'w'), indent=1)
