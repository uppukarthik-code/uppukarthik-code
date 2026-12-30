"""Phase 1a: per-frame upright rotation (pose keypoints), person segmentation, outfit colour features.
Detection/segmentation only - no face recognition or identity matching."""
import os, sys, json, numpy as np, cv2
from PIL import Image
from ultralytics import YOLO
P = sys.argv[1]; TH = os.path.join(P, 'ANALYSIS', 'thumbs_raw')
pose = YOLO(os.path.join(P,'yolo11s-pose.pt')); seg = YOLO(os.path.join(P,'yolo11m-seg.pt'))
ROTS = [0, 90, 270, 180]  # degrees CCW (PIL)
def upright_score(r):
    best = 0.0
    if r.keypoints is None or len(r.boxes) == 0: return 0.0
    kp = r.keypoints.data.cpu().numpy(); cf = r.boxes.conf.cpu().numpy()
    for k, c in zip(kp, cf):
        head = k[0:5]; sh = k[5:7]; hip = k[11:13]
        def my(a): 
            a = a[a[:, 2] > 0.4]; return a[:, 1].mean() if len(a) else None
        hy, sy, py = my(head), my(sh), my(hip)
        s = 0.0
        if hy is not None and sy is not None: s += 1.0 if hy < sy else -1.0
        if sy is not None and py is not None: s += 1.0 if sy < py else -1.0
        n_vis = (k[:, 2] > 0.4).sum() / 17
        best = max(best, c * (s + n_vis))
    return best
def _cf(hsv):
    h, s, v = hsv[:, 0].astype(int), hsv[:, 1].astype(int), hsv[:, 2].astype(int)
    n = max(len(h), 1)
    pink = ((h >= 140) | (h <= 4)) & (s > 60) & (v > 90)
    blue = (h >= 95) & (h <= 130) & (s > 50) & (v > 35)
    white = (s < 45) & (v > 150)
    red = ((h <= 7) | (h >= 170)) & (s > 110) & (v > 60)
    return dict(pink=float(pink.sum() / n), blue=float(blue.sum() / n), white=float(white.sum() / n), red=float(red.sum() / n))
def colour_feats(img, mask):
    """Outfit colour fractions over the whole person mask and over its upper / lower band
    (torso 20-45% of the mask height, skirt 45-70%). Colour only - no identity features."""
    m = cv2.erode(mask.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    if m.sum() < 200: m = mask > 0
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    ys = np.where(m.any(1))[0]; y0, y1 = (ys[0], ys[-1]) if len(ys) else (0, 0); hgt = max(y1 - y0, 1)
    out = _cf(hsv[m])
    for name, a, b in (('top', 0.20, 0.45), ('bot', 0.45, 0.70)):
        mm = m.copy(); mm[:int(y0 + a * hgt)] = False; mm[int(y0 + b * hgt):] = False
        for k, v in _cf(hsv[mm]).items(): out[name + '_' + k] = v
    return out
# Upright rotation: Canon MakerNote AutoRotate (camera gravity sensor) is ground truth when available;
# the pose-keypoint vote is kept only as a fallback / cross-check.
CAM = json.load(open(os.path.join(P, 'ANALYSIS', 'rotation_camera.json'))) if os.path.exists(os.path.join(P, 'ANALYSIS', 'rotation_camera.json')) else {}
OUTP = os.path.join(P, 'ANALYSIS', 'detections.json')
out = json.load(open(OUTP)) if os.path.exists(OUTP) else {}
files = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else sorted(os.listdir(TH))
for i, f in enumerate(files):
    im0 = Image.open(os.path.join(TH, f)).convert('RGB')
    scores = {}
    for rot in ROTS:
        im = im0.rotate(rot, expand=True) if rot else im0
        scores[rot] = float(upright_score(pose.predict(np.array(im)[:, :, ::-1], imgsz=640, verbose=False, conf=0.3)[0]))
    rot = max(scores, key=scores.get) if max(scores.values()) > 0.5 else None
    pose_rot = rot
    if f in CAM: rot = CAM[f]
    im = im0.rotate(rot, expand=True) if rot else im0
    arr = np.array(im); H, W = arr.shape[:2]
    r = seg.predict(arr[:, :, ::-1], imgsz=1024, classes=[0], conf=0.25, retina_masks=True, verbose=False)[0]
    persons = []
    if r.masks is not None:
        for b, c, mk in zip(r.boxes.xyxy.cpu().numpy(), r.boxes.conf.cpu().numpy(), r.masks.data.cpu().numpy()):
            area = float(mk.sum() / (H * W))
            persons.append(dict(box=[float(x) for x in b], conf=float(c), area=area, **colour_feats(arr, mk)))
    persons.sort(key=lambda p: -p['area'])
    out[f] = dict(rot=rot, pose_rot=pose_rot, rot_scores=scores, size=[W, H], persons=persons)
    if i % 25 == 0: print(i, f, rot, len(persons), flush=True)
json.dump(out, open(OUTP, 'w'), indent=1)
print('done', len(out))
