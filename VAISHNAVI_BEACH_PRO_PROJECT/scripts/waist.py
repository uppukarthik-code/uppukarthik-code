"""Waist/tummy warp from set 1 (scripts/06_edit.py), unchanged except model paths."""
import os, numpy as np, cv2
MP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_M = {}
def models():
    if not _M:
        from ultralytics import YOLO
        _M['pose'] = YOLO(os.path.join(MP, 'yolo11s-pose.pt')); _M['seg'] = YOLO(os.path.join(MP, 'yolo11m-seg.pt'))
    return _M
def waist_warp(a, strength):
    """Subtle liquify-style waist/tummy slimming requested by the client (user instruction, overrides 'no reshaping').
    Pulls the subject's silhouette inward around the belly line only: Gaussian falloff vertically, linear compression
    inside the body and gentle stretch of a narrow background band outside the edge. Face, arms above the waist,
    legs/hem and overall height are untouched. Skipped when hips are not detected."""
    H, W = a.shape[:2]; sc = 1600 / max(H, W); small = cv2.resize((np.clip(a, 0, 1) * 255).astype(np.uint8), (int(W * sc), int(H * sc)), interpolation=cv2.INTER_AREA)
    m = models(); k = m['pose'].predict(small[:, :, ::-1], imgsz=960, verbose=False, conf=0.3)[0]
    if k.keypoints is None or not len(k.boxes): return a, 'skipped: no person'
    i = int(np.argmax((k.boxes.xywh[:, 2] * k.boxes.xywh[:, 3]).cpu().numpy())); kp = k.keypoints.data[i].cpu().numpy() / [sc, sc, 1]
    sh, hp = kp[5:7], kp[11:13]
    if (sh[:, 2] < 0.4).all() or (hp[:, 2] < 0.4).all(): return a, 'skipped: hips/shoulders not visible'
    sy = sh[sh[:, 2] >= 0.4, 1].mean(); hy = hp[hp[:, 2] >= 0.4, 1].mean(); torso = hy - sy
    if torso < 0.05 * H: return a, 'skipped: torso too small/foreshortened'
    by = sy + 0.75 * torso; sig = 0.28 * torso
    r = m['seg'].predict(small[:, :, ::-1], imgsz=1024, classes=[0], conf=0.3, retina_masks=True, verbose=False)[0]
    if r.masks is None: return a, 'skipped: no mask'
    mk = r.masks.data.cpu().numpy(); j = int(np.argmax(mk.reshape(len(mk), -1).sum(1)))
    mask = cv2.resize(mk[j].astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST)
    rows = np.arange(int(max(by - 2.5 * sig, 0)), int(min(by + 2.5 * sig, H)))
    L = np.full(H, np.nan); R = np.full(H, np.nan)
    for y in rows:
        xs = np.flatnonzero(mask[y])
        if len(xs) > 10: L[y], R[y] = xs.min(), xs.max()
    ok = ~np.isnan(L)
    if ok.sum() < 10: return a, 'skipped: silhouette not found'
    def smooth(v):
        idx = np.arange(H); v = np.interp(idx, idx[ok], v[ok]); return cv2.GaussianBlur(v.reshape(-1, 1).astype(np.float32), (1, 0), sigmaX=0, sigmaY=sig * 0.4).ravel()
    L, R = smooth(L), smooth(R); C = (L + R) / 2; half = (R - L) / 2
    g = np.exp(-0.5 * ((np.arange(H) - by) / sig) ** 2).astype(np.float32)
    kpx = (strength * half * g)[:, None]; band = (0.55 * half)[:, None]
    X = np.tile(np.arange(W, dtype=np.float32), (H, 1)); Cc, Lc_, Rc = C[:, None], L[:, None], R[:, None]
    # which side bulges: silhouette at the belly line vs the straight chord between edges 1.6 sigma above/below.
    # The bulging side carries the correction (head direction is unreliable: over-the-shoulder looks).
    yt, yb_ = int(max(by - 1.6 * sig, 0)), int(min(by + 1.6 * sig, H - 1)); yc = int(by); hm = max(float(half[yc]), 1)
    bulge = {1: float(R[yc] - (R[yt] + R[yb_]) / 2) / hm, -1: float((L[yt] + L[yb_]) / 2 - L[yc]) / hm}
    fac = {sd: float(np.clip(0.6 + bulge[sd] / 0.06 * 0.4, 0.5, 1.0)) for sd in (1, -1)}  # floor: arms confound bulge
    dxn = bulge[1] - bulge[-1]
    # straight-line detector: signed horizontal gradient averaged DOWN each column over the warp band.
    # Door frames / poles / railings stay coherent across rows (large |mean|); foliage and bokeh average out.
    gray = cv2.cvtColor((np.clip(a, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    gxs = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3); y0, y1 = int(max(by - 1.5 * sig, 0)), int(min(by + 1.5 * sig, H))
    bg = (mask[y0:y1] == 0); colmean = np.abs((gxs[y0:y1] * bg).sum(0) / np.maximum(bg.sum(0), 1)); colmean[bg.sum(0) < 0.6 * (y1 - y0)] = 0
    energy = {}
    for side in (1, -1):
        e = float(np.median((R if side == 1 else L)[y0:y1])); b = float(np.median(0.55 * half[y0:y1]))
        xa, xb = sorted((int(e + side * 4), int(e + side * (b + 4)))); xa, xb = max(xa, 0), min(xb, W)
        energy[side] = float(colmean[xa:xb].max()) if xb > xa else 0.0
        if energy[side] > 0.035: fac[side] *= 0.25
    src = X.copy()
    for side in (1, -1):
        e = Rc if side == 1 else Lc_; kpx_s = kpx * fac[side]; e2 = e - side * kpx_s
        d_out = side * (X - Cc)
        inner = (d_out >= 0) & (side * (X - e2) <= 0)
        src = np.where(inner, Cc + (X - Cc) * (e - Cc) / np.where(np.abs(e2 - Cc) < 1, 1, e2 - Cc), src)
        outer = (side * (X - e2) > 0) & (side * (X - (e + side * band)) < 0)
        src = np.where(outer, e + (X - e2) * band / (band + kpx_s), src)
    Y = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W))
    out = cv2.remap(a, src.astype(np.float32), Y, interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return out, (f'waist warp {strength:.0%} of half-width at y={by / H:.2f}H; side factors R={fac[1]:.2f} L={fac[-1]:.2f} '
                 f'(bulge R={bulge[1]:+.3f} L={bulge[-1]:+.3f}, bg straight-line score R={energy[1]:.3f} L={energy[-1]:.3f}); max {float(kpx.max()) * max(fac.values()):.0f}px')
