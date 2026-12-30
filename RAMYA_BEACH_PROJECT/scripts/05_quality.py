"""Phase 1 steps 4-5: technical quality metrics + perceptual-hash bursts for Ramya frames (solo and with kids); face = largest person via pose keypoints, no recognition.
Face region comes from pose keypoints (detection only). Writes REPORTS/quality_metrics.csv and ANALYSIS/bursts.json."""
import os, sys, csv, json, numpy as np, cv2, imagehash
from PIL import Image
from ultralytics import YOLO
P = sys.argv[1]; SR = sys.argv[2]
rows = [r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'source_manifest.csv'))) if r['cls'].startswith('RAMYA')]
rot = json.load(open(os.path.join(P, '..', 'VAISHNAVI_BEACH_PROJECT', 'ANALYSIS', 'rotation.json'))); D = json.load(open(os.path.join(P, '..', 'VAISHNAVI_BEACH_PROJECT', 'ANALYSIS', 'detections.json')))
man = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'source_manifest.csv')))}
pose = YOLO(os.path.join(P, 'yolo11s-pose.pt')); out = []
for r in rows:
    f = r['filename']; im = Image.open(os.path.join(SR, f)); im.draft('RGB', (3000, 2000)); im = im.convert('RGB')
    if rot[f]: im = im.rotate(rot[f], expand=True)
    a = np.array(im); H, W = a.shape[:2]; g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    k = pose.predict(a[:, :, ::-1], imgsz=960, verbose=False, conf=0.3)[0]
    face = None; eyes = None
    if k.keypoints is not None and len(k.boxes):
        i = int(np.argmax((k.boxes.xywh[:, 2] * k.boxes.xywh[:, 3]).cpu().numpy())); kp = k.keypoints.data[i].cpu().numpy()
        hp = kp[:5][kp[:5, 2] > 0.4]
        if len(hp) >= 2:
            cx, cy = hp[:, 0].mean(), hp[:, 1].mean()
            sh = kp[5:7][kp[5:7, 2] > 0.4]
            s = max(np.ptp(hp[:, 0]) * 2.2, (np.ptp(sh[:, 0]) * 0.6 if len(sh) == 2 else 0), 0.04 * W)
            face = [float(cx - s / 2), float(cy - s / 2), float(s), float(s)]
            ey = kp[1:3]; eyes = [float(x) for x in ey[:, :2].flatten()] if (ey[:, 2] > 0.4).all() else None
    def lapvar(x): return float(cv2.Laplacian(x, cv2.CV_64F).var())
    fs = None; fl = None
    if face:
        x, y, s, _ = [int(v) for v in face]; x0, y0 = max(x, 0), max(y, 0); crop = g[y0:y + s, x0:x + s]
        if crop.size > 400: fs = lapvar(cv2.resize(crop, (256, 256))); fl = float(crop.mean())
    hist_hi = float((g >= 250).mean()); hist_lo = float((g <= 5).mean())
    # outfit clipping: saturated red (the tank top) with a channel at 255
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); pink = ((hsv[..., 0] >= 170) | (hsv[..., 0] <= 7)) & (hsv[..., 1] > 110)
    clip = float((a[pink].max(1) >= 254).mean()) if pink.any() else 0.0
    main = D[f]['persons'][0] if D[f]['persons'] else {'area': 0}
    out.append(dict(filename=f, cls=r['cls'], time=man[f]['capture_time'][11:], shutter=man[f]['exposure_s'], f=man[f]['f_number'], iso=man[f]['iso'],
                    subject_area=round(main['area'], 3), face_found=face is not None, face_size_frac=round(face[2] / W, 3) if face else '',
                    face_sharp=round(fs, 1) if fs else '', face_lum=round(fl, 1) if fl else '', global_sharp=round(lapvar(cv2.resize(g, (W // 4, H // 4))), 1),
                    mean_lum=round(float(g.mean()), 1), clip_hi=round(hist_hi, 4), clip_lo=round(hist_lo, 4), dress_clip=round(clip, 4),
                    phash=str(imagehash.phash(im.resize((512, int(512 * H / W))))), face_box=json.dumps(face), eyes=json.dumps(eyes)))
    print(f, out[-1]['face_sharp'], flush=True)
with open(os.path.join(P, 'REPORTS', 'quality_metrics.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
# bursts: consecutive frames, phash distance <= 14 and < 20 s apart
def t(s): h, m, x = map(int, s.split(':')); return h * 3600 + m * 60 + x
bursts = []; cur = [out[0]]
for p, q in zip(out, out[1:]):
    d = imagehash.hex_to_hash(p['phash']) - imagehash.hex_to_hash(q['phash'])
    if d <= 14 and t(q['time']) - t(p['time']) < 20: cur.append(q)
    else: bursts.append([x['filename'] for x in cur]); cur = [q]
bursts.append([x['filename'] for x in cur])
json.dump(bursts, open(os.path.join(P, 'ANALYSIS', 'bursts.json'), 'w'), indent=1)
print('frames', len(out), 'bursts', len(bursts))
