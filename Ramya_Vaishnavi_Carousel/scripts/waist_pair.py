"""Waist/tummy correction for a TWO-person photo (client request: "tummy should look flat" for Vaishnavi, "she should not look fat" for
Ramya), built on the single-person tool in VAISHNAVI_WHITE_TOWN_PROJECT/scripts/waist.py: the same subtle liquify-style pull of the
silhouette at the belly line (10 % of half-width, Gaussian falloff, face/arms above the waist/legs/height untouched, eased off next to
straight background lines). It is applied to each of the two largest people in turn (detection only, no recognition).
Change for pairs: a side is only pulled in where there is background beside it. Where the two women stand touching, that inner side is
left alone, so neither body is stretched into the other; the outer side then carries the correction."""
import os, numpy as np, cv2
from ultralytics import YOLO
MP = '/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT'
_M = {}
def models():
    if not _M: _M['pose'] = YOLO(MP + '/yolo11s-pose.pt'); _M['seg'] = YOLO(MP + '/yolo11m-seg.pt')
    return _M
def _detect(a):
    H, W = a.shape[:2]; sc = 1600 / max(H, W)
    small = cv2.resize((np.clip(a, 0, 1) * 255).astype(np.uint8), (int(W * sc), int(H * sc)), interpolation=cv2.INTER_AREA)[:, :, ::-1]
    m = models(); k = m['pose'].predict(small, imgsz=960, verbose=False, conf=0.3)[0]
    r = m['seg'].predict(small, imgsz=1024, classes=[0], conf=0.3, retina_masks=True, verbose=False)[0]
    mk = r.masks.data.cpu().numpy() > 0.5; order = np.argsort(-mk.reshape(len(mk), -1).sum(1))[:2]
    masks = [mk[j] for j in order]; kb = k.boxes.xyxy.cpu().numpy(); kps = k.keypoints.data.cpu().numpy()
    people = []
    for msk in masks:  # match each mask to the pose detection whose box overlaps it most
        ys, xs = np.nonzero(msk); best, bi = 0, None
        for i, b in enumerate(kb):
            x0, y0, x1, y1 = b.astype(int); ov = msk[max(y0, 0):y1, max(x0, 0):x1].sum() / msk.sum()
            if ov > best: best, bi = ov, i
        people.append((cv2.resize(msk.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST), kps[bi] / [sc, sc, 1] if bi is not None else None))
    return people
def _warp_one(a, mask, other, kp, strength):
    H, W = a.shape[:2]
    if kp is None: return a, 'skipped: no pose'
    sh, hp = kp[5:7], kp[11:13]
    if (sh[:, 2] < 0.4).all() or (hp[:, 2] < 0.4).all(): return a, 'skipped: hips/shoulders not visible'
    sy = sh[sh[:, 2] >= 0.4, 1].mean(); hy = hp[hp[:, 2] >= 0.4, 1].mean(); torso = hy - sy
    if torso < 0.05 * H: return a, 'skipped: torso too small'
    by = sy + 0.75 * torso; sig = 0.28 * torso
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
    yc = int(by); y0, y1 = int(max(by - 1.5 * sig, 0)), int(min(by + 1.5 * sig, H))
    # gap to the other person on each side, at the belly band (median over rows): the side is warped only if that gap is
    # wider than the stretch band plus the pull, so the warp never reaches the other person.
    gap = {}
    for side in (1, -1):
        gs = []
        for y in range(y0, y1, 4):
            e = int(R[y] if side == 1 else L[y]); seg = other[y, e + 1:] if side == 1 else other[y, :max(e, 0)][::-1]
            hit = np.flatnonzero(seg); gs.append(hit[0] if len(hit) else W)
        gap[side] = float(np.median(gs))
    need = float(band[yc, 0] + kpx[yc, 0] + 10)
    free = {sd: gap[sd] > need for sd in (1, -1)}
    fac = {sd: (1.0 if free[sd] else 0.0) for sd in (1, -1)}
    gray = cv2.cvtColor((np.clip(a, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    gxs = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3); bgm = (mask[y0:y1] == 0) & (other[y0:y1] == 0)
    colmean = np.abs((gxs[y0:y1] * bgm).sum(0) / np.maximum(bgm.sum(0), 1)); colmean[bgm.sum(0) < 0.6 * (y1 - y0)] = 0
    energy = {}
    for side in (1, -1):
        e = float(np.median((R if side == 1 else L)[y0:y1])); b = float(np.median(0.55 * half[y0:y1]))
        xa, xb = sorted((int(e + side * 4), int(e + side * (b + 4)))); xa, xb = max(xa, 0), min(xb, W)
        energy[side] = float(colmean[xa:xb].max()) if xb > xa else 0.0
        if energy[side] > 0.035: fac[side] *= 0.25
    if max(fac.values()) == 0: return a, f'skipped: no free side (gaps R={gap[1]:.0f}px L={gap[-1]:.0f}px)'
    X = np.tile(np.arange(W, dtype=np.float32), (H, 1)); Cc, Lc_, Rc = C[:, None], L[:, None], R[:, None]; src = X.copy()
    for side in (1, -1):
        if fac[side] == 0: continue
        e = Rc if side == 1 else Lc_; kpx_s = kpx * fac[side]; e2 = e - side * kpx_s
        inner = (side * (X - Cc) >= 0) & (side * (X - e2) <= 0)
        src = np.where(inner, Cc + (X - Cc) * (e - Cc) / np.where(np.abs(e2 - Cc) < 1, 1, e2 - Cc), src)
        outer = (side * (X - e2) > 0) & (side * (X - (e + side * band)) < 0)
        src = np.where(outer, e + (X - e2) * band / (band + kpx_s), src)
    Y = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W))
    out = cv2.remap(a, src.astype(np.float32), Y, interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return out, (f'{strength:.0%} of half-width at y={by / H:.2f}H, x={C[yc] / W:.2f}W; right side x{fac[1]:.2f} left side x{fac[-1]:.2f} '
                 f'(gap to other person R={gap[1]:.0f}px L={gap[-1]:.0f}px, need {need:.0f}px; straight-line R={energy[1]:.3f} L={energy[-1]:.3f}); max {float(kpx.max()) * max(fac.values()):.0f}px')
def waist_pair(a, strength=0.10, only=None):
    """only=None: both people; only='left' / 'right': just that person (by position, left to right). If only one person is
    detected, falls back to the single-person tool for the person in frame."""
    notes = []
    for idx in ((0, 1) if only is None else ((0,) if only == 'left' else (1,))):  # re-detect after each warp
        people = _detect(a)
        if len(people) < 2:
            import sys; sys.path.insert(0, MP + '/scripts'); from waist import waist_warp
            a, n = waist_warp(a, strength); notes.append('one person detected, single-person tool: ' + n); break
        people.sort(key=lambda p: np.flatnonzero(p[0].any(0)).mean())  # left to right
        mask, kp = people[idx]; other = people[1 - idx][0]
        a, n = _warp_one(a, mask, other, kp, strength); notes.append(('left person: ' if idx == 0 else 'right person: ') + n)
    return a, '; '.join(notes)
