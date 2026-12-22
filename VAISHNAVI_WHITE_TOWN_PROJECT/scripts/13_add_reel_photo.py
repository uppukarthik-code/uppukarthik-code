"""Prepare extra White Town photos for the French Town reel exactly as 06_finish.py + 05_subjects.py do for the selects
(photographer's edit kept as delivered; the waist warp where a waist is visible; subject + face box by detection only, no identity),
without re-running the whole set. Usage: 13_add_reel_photo.py DSC07967.jpg [...]"""
import os, sys, json, shutil, numpy as np
from PIL import Image
from ultralytics import YOLO
sys.path.insert(0, os.path.dirname(__file__)); from waist import waist_warp
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = '/home/user/SOURCE_ROOT/set3/white_town'; TUMMY = 0.10
SJ = os.path.join(P, 'ANALYSIS', 'subjects.json'); S = json.load(open(SJ))
seg = YOLO(os.path.join(P, 'yolo11m-seg.pt')); pose = YOLO(os.path.join(P, 'yolo11s-pose.pt'))
for f in sys.argv[1:]:
    src = os.path.join(SR, f); im = Image.open(src); icc = im.info.get('icc_profile'); exif = im.info.get('exif')
    nat = os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', f.replace('.jpg', '_edit.jpg')); shutil.copyfile(src, nat)
    dst = os.path.join(P, 'EDITED_PHOTOS', f.replace('.jpg', '_edit.jpg'))
    b, note = waist_warp(np.asarray(im.convert('RGB')).astype(np.float32) / 255, TUMMY)
    if note.startswith('skipped'): shutil.copyfile(src, dst)
    else: Image.fromarray((np.clip(b, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst, quality=95, subsampling=0, icc_profile=icc, exif=exif)
    rgb = Image.open(nat).convert('RGB'); W, H = rgb.size; sc = 1600 / max(W, H); a = np.asarray(rgb.resize((int(W * sc), int(H * sc)), Image.LANCZOS))[:, :, ::-1]
    r = seg.predict(a, imgsz=1024, classes=[0], conf=0.25, verbose=False)[0]; box = None
    if len(r.boxes):
        j = int(np.argmax((r.boxes.xywh[:, 2] * r.boxes.xywh[:, 3]).cpu().numpy())); x0, y0, x1, y1 = (r.boxes.xyxy[j].cpu().numpy() / sc).tolist(); box = [x0, y0, x1 - x0, y1 - y0]
    k = pose.predict(a, imgsz=960, conf=0.25, verbose=False)[0]; face = None
    if k.keypoints is not None and len(k.boxes):
        j = int(np.argmax((k.boxes.xywh[:, 2] * k.boxes.xywh[:, 3]).cpu().numpy())); kp = k.keypoints.data[j].cpu().numpy()[:5]; v = kp[kp[:, 2] > 0.4]
        if len(v) >= 2:
            cx, cy = v[:, 0].mean() / sc, v[:, 1].mean() / sc; s = max(np.ptp(v[:, 0]), np.ptp(v[:, 1]), 20) / sc * 1.6; face = [float(x) for x in (cx - s / 2, cy - s / 2, s, s)]
    S[f] = dict(size=[W, H], box=box or [0, 0, W, H], face=face); print(f, note, [round(x) for x in S[f]['box']], face and [round(x) for x in face], flush=True)
json.dump(S, open(SJ, 'w'), indent=1)
