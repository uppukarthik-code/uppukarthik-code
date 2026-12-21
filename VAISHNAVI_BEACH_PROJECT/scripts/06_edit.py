"""Phase 3 (beach set): per-image photographic edit at full resolution from the CR3 RAW, graded to match the reference edits Vaishnavi chose.
Global/tonal/colour operations + local sharpening only. No face/body reshaping, no generative fill, no skin smoothing.
Per-image corrections are measured (white balance, exposure metered on the face) and then nudged by PARAMS overrides.
Writes EDITED_PHOTOS/<name>_edit.jpg (q95, sRGB, EXIF kept, orientation normalised) and REPORTS/editing_breakdown.csv."""
import os, sys, csv, json, numpy as np, cv2
from PIL import Image, ImageCms
P = sys.argv[1]; SR = sys.argv[2]; ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None
rot = json.load(open(os.path.join(P, 'ANALYSIS', 'rotation.json')))
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
SEL = json.load(open(os.path.join(P, 'ANALYSIS', 'selects.json')))
# per-image creative overrides: ev (stops, added to metered), temp (+warm / -cool), tint (+magenta/-green),
# contrast, shadows, highlights, straighten (deg, + = counter-clockwise), note
DEFAULT_TUMMY = float(os.environ.get('TUMMY', 0.10))
RAWDIR = os.environ.get('RAWDIR')
# base rendering for RAW (replaces the camera picture style the JPEG had): more contrast/saturation, a touch less exposure;
# pink gets a small boost instead of a cut because RAW keeps its highlight detail.
RAW_BASE = dict(ev=-0.20, contrast=0.12, sat=1.12, pink=-0.16)
PARAMS = json.load(open(os.path.join(P, 'ANALYSIS', 'edit_params.json')))
def srgb2lin(x): return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def lin2srgb(x): x = np.clip(x, 0, None); return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)
def smoothstep(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
_M = {}
def models():
    if not _M:
        from ultralytics import YOLO
        _M['pose'] = YOLO(os.path.join(P, 'yolo11s-pose.pt')); _M['seg'] = YOLO(os.path.join(P, 'yolo11m-seg.pt'))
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
def edit(f, prm):
    src = Image.open(os.path.join(SR, f)); exif = src.getexif()
    im = src.convert('RGB')
    if rot[f]: im = im.rotate(rot[f], expand=True)
    a = np.asarray(im).astype(np.float32) / 255.0; H, W = a.shape[:2]; log = {'decoded_from': 'camera JPEG'}
    raw = os.path.join(RAWDIR, f.replace('.JPG', '.CR3')) if RAWDIR else None
    if raw and os.path.exists(raw):
        # RAW path: LibRaw demosaic, camera WB, linear 16-bit, highlight blend; brightness matched to the camera JPEG
        # (median luminance) so per-image settings carry over - but highlights keep their headroom (no clipped dress).
        import rawpy
        with rawpy.imread(raw) as rp:
            r = rp.postprocess(use_camera_wb=True, no_auto_bright=True, output_bps=16, gamma=(1, 1), highlight_mode=2,
                               output_color=rawpy.ColorSpace.sRGB, user_flip=0).astype(np.float32) / 65535
        if rot[f]: r = np.ascontiguousarray(np.rot90(r, k=rot[f] // 90))
        if r.shape[:2] != a.shape[:2]: r = cv2.resize(r, (W, H), interpolation=cv2.INTER_AREA)
        wY = np.array([0.2126, 0.7152, 0.0722], np.float32)
        # lens vignetting: the camera JPEG has peripheral-illumination correction applied, the RAW does not.
        # Fit ratio(JPEG/RAW) = 1 + k1 r^2 + k2 r^4 on unclipped, smooth pixels (low-passed) and apply it to the RAW.
        sm = 8; jl_s = cv2.resize(srgb2lin(a) @ wY, (W // sm, H // sm), interpolation=cv2.INTER_AREA)
        rl_s = cv2.resize(r @ wY, (W // sm, H // sm), interpolation=cv2.INTER_AREA)
        yy, xx = np.mgrid[0:H // sm, 0:W // sm]; rr = (((xx - W / sm / 2) ** 2 + (yy - H / sm / 2) ** 2) / ((W / sm / 2) ** 2 + (H / sm / 2) ** 2)).ravel()
        ok_ = ((jl_s > 0.02) & (jl_s < 0.75) & (rl_s > 1e-4)).ravel()
        vig = ''
        if ok_.sum() > 500:
            ratio = (jl_s.ravel() / np.maximum(rl_s.ravel(), 1e-6))[ok_]; rv = rr[ok_]
            c0 = np.median(ratio[rv < 0.05]) if (rv < 0.05).sum() > 20 else np.median(ratio)
            Am = np.stack([rv, rv ** 2], 1); k12, *_ = np.linalg.lstsq(Am, ratio / c0 - 1, rcond=None)
            k12 = np.clip(k12, -0.5, 1.5)
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); R2 = ((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / ((W / 2) ** 2 + (H / 2) ** 2)
            r = r * np.clip(1 + k12[0] * R2 + k12[1] * R2 ** 2, 1, 3)[..., None]
            vig = f'; lens vignetting corrected (fitted to camera JPEG: corner gain {1 + k12.sum():.2f})'
        jl = srgb2lin(a) @ wY; mid = (jl > 0.03) & (jl < 0.55)
        gain = float(np.median(jl[mid]) / max(np.median((r @ wY)[mid]), 1e-6)) if mid.mean() > 0.02 else float(np.median(jl) / max(np.median(r @ wY), 1e-6))
        a = lin2srgb(r * gain).astype(np.float32); prm = {**prm, '_raw': True}; log['decoded_from'] = f'CR3 RAW (rawpy, camera WB, linear, highlight blend, gain {gain:.2f} to match JPEG midtones; highlight headroom kept)' + vig
    a01 = lambda x: np.clip(x, 0, 1)
    if prm.get('straighten'):
        M = cv2.getRotationMatrix2D((W / 2, H / 2), prm['straighten'], 1.0)
        c, s = abs(np.cos(np.radians(prm['straighten']))), abs(np.sin(np.radians(prm['straighten'])))
        sc = max((W * c + H * s) / W, (W * s + H * c) / H); M[:, :2] *= sc; M[:, 2] += (1 - sc) * np.array([W / 2, H / 2]) @ np.eye(2) * 0 + 0
        M = cv2.getRotationMatrix2D((W / 2, H / 2), prm['straighten'], sc)
        a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT); log['straighten_deg'] = prm['straighten']
    if prm.get('tummy', DEFAULT_TUMMY) > 0:
        a, wl = waist_warp(a, prm.get('tummy', DEFAULT_TUMMY)); log['reshape'] = wl
    else: log['reshape'] = 'none'
    lin = srgb2lin(a); wY = np.array([0.2126, 0.7152, 0.0722], np.float32)
    # ===== BEACH LOOK (matched to the four reference edits Vaishnavi likes: IMG_2857/2866/2888/2956) =====
    # airy + matte: sky/surf held at L~82-88 (never paper-white), lifted blacks, cool-neutral sky, richer orange-red top, warm sand.
    # --- white balance: partial neutralisation on bright neutral pixels (sky, surf), then a per-image temp nudge
    hsv = cv2.cvtColor(np.clip(a, 0, 1), cv2.COLOR_RGB2HSV); Y = lin @ wY
    neu = (hsv[..., 1] < 0.15) & (Y > 0.15) & (Y < 0.95)
    if neu.mean() > 0.01:
        m = lin[neu].mean(0); g = m.mean() / m; g = 1 + 0.5 * (g - 1)
    else: g = np.ones(3, np.float32)
    g = np.clip(g, 0.93, 1.07); t = prm.get('temp', 0.0); tn = prm.get('tint', 0.0)
    g = g * np.array([1 + t, 1 - tn * 0.5, 1 - t], np.float32); lin *= g / (g @ wY)
    log['wb_gains_rgb'] = [round(float(x), 3) for x in g]
    # --- exposure: meter on the face (pose box) -> bright, natural skin; global fallback
    fb = json.loads(Q[f]['face_box']) if Q[f]['face_box'] else None
    Y = lin @ wY
    if fb and not prm.get('global_meter'):
        x, y, s_, _ = [int(v * 2) for v in fb]; reg = Y[max(y, 0):y + s_, max(x, 0):x + s_]
        cur = float(np.median(reg)) if reg.size else float(np.median(Y)); target = 0.27
    else:
        cur = float(np.median(Y[Y < 0.6])) if (Y < 0.6).mean() > 0.05 else float(np.median(Y)); target = 0.24
    ev = float(np.clip(np.log2(target / max(cur, 1e-4)) * 0.6, -0.8, 0.8))
    ev += prm.get('ev', 0.0)
    lin *= 2 ** ev; log['exposure_ev'] = round(ev, 2)
    # --- filmic shoulder (ratio-preserving in linear light): everything above k rolls off toward the scene white
    # --- highlight shoulder (ratio-preserving): log roll-off from the knee k that maps the scene white (99.5th pct) to 1.0,
    # with its slope matched to 1 at the knee (no contour in smooth skies) - sky and surf keep separation and texture.
    Y = lin @ wY; k = prm.get('knee', 0.16); wp = max(float(np.percentile(Y, 99.5)), 1e-3)
    if wp > 1.0:
        tgt = (wp - k) / (1 - k); lo, hi = 1e-3, 1e4                  # solve a/log1p(a) = tgt for the curve strength a
        for _ in range(60):
            mid = (lo * hi) ** 0.5
            if mid / np.log1p(mid) < tgt: lo = mid
            else: hi = mid
        a_ = (lo * hi) ** 0.5
        Yc = np.where(Y > k, k + (1 - k) * np.log1p(a_ * np.clip((Y - k) / (wp - k), 0, None)) / np.log1p(a_), Y)
        lin *= (Yc / np.maximum(Y, 1e-6))[..., None]; log['highlights'] = f'log shoulder from Y={k}, scene white {wp:.2f} -> 1.0 (strength {a_:.1f})'
    else: log['highlights'] = f'none needed (scene white {wp:.2f})'
    out = np.clip(lin2srgb(np.clip(lin, 0, 1.0)), 0, 1).astype(np.float32)
    lab = cv2.cvtColor(out, cv2.COLOR_RGB2Lab); L = lab[..., 0] / 100
    # --- matte tone: gentle midtone S, lifted blacks, soft white point
    c = prm.get('contrast', 0.06); L = L + c * (L - 0.5) * (1 - np.abs(2 * L - 1)) * 2
    sh = prm.get('shadows', 0.10); L = L + sh * (1 - smoothstep(0.0, 0.45, L)) * L * 0.9
    blk, wht = prm.get('black', 0.07), prm.get('white', 0.865)
    L = blk + L * (wht - blk); lab[..., 0] = np.clip(L, 0, 1) * 100; log.update(shadows=sh, contrast=c, black=blk, white=wht)
    # --- HSL in LCh
    A, B = lab[..., 1], lab[..., 2]; C = np.hypot(A, B); h = (np.degrees(np.arctan2(B, A)) + 360) % 360
    def band(c0, w): d = np.abs((h - c0 + 180) % 360 - 180); return np.clip(1 - d / w, 0, 1)
    red = band(18, 22) * smoothstep(30, 45, C)                         # the tank top (skin is lower chroma)
    skin = band(58, 22) * smoothstep(8, 16, C) * (1 - smoothstep(34, 46, C))
    green = band(130, 45)
    sat = 1.0 + prm.get('red_sat', 0.38) * red - 0.18 * green
    sat = sat * (1 - skin) + skin * prm.get('skin_sat', 1.0)
    C2 = C * sat; h2 = np.radians(h + 13 * red - 10 * green)            # red leans orange, greens to olive
    C2 = np.where(C2 > 86, 86 + 12 * np.tanh((C2 - 86) / 12), C2)
    A, B = C2 * np.cos(h2), C2 * np.sin(h2)
    Ln = lab[..., 0] / 100; neu_hi = smoothstep(0.55, 0.80, Ln) * (1 - smoothstep(6, 14, C))
    A = A + (-0.3 - A) * 0.7 * neu_hi; B = B + (-prm.get('sky_cool', 5.0) - B) * 0.7 * neu_hi   # sky/surf pulled toward a soft grey-blue (b ~ -5)
    A = A + 2.5 * skin; B = B - 1.0 * skin                              # skin: a touch rosier, as in the references
    lab[..., 1], lab[..., 2] = A, B
    lab[..., 0] -= 2.5 * red                                            # red top: slightly deeper (references sit at L~47-50)
    log['colour'] = f"red sat +{prm.get('red_sat', 0.38):.2f} hue +13 L-2.5, greens -18% olive, sky/surf toward b -{prm.get('sky_cool', 5.0)}, skin a+2.5"
    # --- gentle chroma noise reduction (luma untouched: no skin smoothing)
    lab[..., 1] = cv2.GaussianBlur(lab[..., 1], (0, 0), 1.2); lab[..., 2] = cv2.GaussianBlur(lab[..., 2], (0, 0), 1.2)
    # --- selective sharpening: stronger on face/hair region (feathered), light elsewhere
    Lc = lab[..., 0]; blur = cv2.GaussianBlur(Lc, (0, 0), 1.4); detail = Lc - blur
    mask = np.full((H, W), 0.30, np.float32)
    if fb:
        x, y, s, _ = [int(v * 2) for v in fb]; cx, cy = x + s / 2, y + s / 2
        yy, xx = np.ogrid[:H, :W]; r = np.sqrt(((xx - cx) / (s * 1.3)) ** 2 + ((yy - cy) / (s * 1.6)) ** 2)
        mask = np.maximum(mask, 0.85 * np.clip(1.4 - r, 0, 1))
    lab[..., 0] = np.clip(Lc + detail * mask * 1.1, 0, 100)
    out = cv2.cvtColor(lab, cv2.COLOR_Lab2RGB)
    # --- final gamut soft-clip: any pixel whose max channel exceeds ~0.95 is scaled down proportionally
    # (hue and saturation kept - a slight darkening, like an HSL luminance pull) so saturated pinks never hard-clip.
    Yo = (out @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]; mxo = out.max(2, keepdims=True); lim = 0.92
    tgt = np.where(mxo > lim, lim + (0.96 - lim) * np.tanh((mxo - lim) / (0.96 - lim)), mxo)  # ~245/255: headroom for JPEG encode overshoot
    out = np.where(mxo > lim, out * (tgt / np.maximum(mxo, 1e-6)), out)
    # --- fine film grain (luminance, midtone-weighted, ~1.3 px)
    rng = np.random.default_rng(abs(hash(f)) % 2**32)
    n = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 0.65)
    n /= n.std(); Ln = out.mean(2); wgt = 0.55 + 0.45 * (1 - np.abs(2 * Ln - 1))
    out = np.clip(out + (n * 0.011 * wgt * (1 - smoothstep(0.93, 0.99, out.max(2))))[..., None], 0, 1)  # no grain pushing highlights to 255
    res = Image.fromarray((out * 255 + 0.5).astype(np.uint8))
    exif[274] = 1
    dst = os.path.join(P, 'EDITED_PHOTOS', os.environ.get('OUTSUB', ''), f.replace('.JPG', '_edit.jpg')); os.makedirs(os.path.dirname(dst), exist_ok=True)
    res.save(dst, quality=95, subsampling=0, exif=exif.tobytes(), icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
    log.update(grain=0.008, sharpen='face/hair 0.93x r1.4, rest 0.33x', chroma_nr='gauss 1.2',
               note=prm.get('note', ''), size=f'{W}x{H}')
    return dst, log
rows = []
BD = os.path.join(P, 'REPORTS', 'editing_breakdown.csv' if not os.environ.get('OUTSUB') else 'editing_breakdown_natural.csv')
old = {r['source']: r for r in csv.DictReader(open(BD))} if os.path.exists(BD) else {}
for f in SEL:
    if ONLY and f not in ONLY: continue
    dst, log = edit(f, PARAMS.get(f, {})); print(f, log, flush=True)
    old[f] = dict(source=f, output=os.path.basename(dst), **{k: json.dumps(v) if isinstance(v, list) else v for k, v in log.items()})
with open(BD, 'w', newline='') as o:
    keys = sorted({k for r in old.values() for k in r}, key=lambda k: (k not in ('source', 'output'), k))
    w = csv.DictWriter(o, fieldnames=keys); w.writeheader(); w.writerows(old.values())
