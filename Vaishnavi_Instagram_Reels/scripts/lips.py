"""Client request (French Town reel): "the lipstick shade should be a little less prominent. It was terra cota shade."
Tones the lipstick down toward terracotta: inside a mouth search area (lower half of the detected face box - detection only, no
identity; shots with no face box are left alone) pixels of the lipstick's saturated red hue are shifted a few degrees
toward orange-brown, desaturated and darkened slightly. Soft, feathered mask; the pink dress, pink flowers (hue < 345 deg) and skin
(low saturation) fall outside the mask. Nothing is moved or reshaped."""
import numpy as np, cv2
HUE_SHIFT, SAT, VAL = 13.0, 0.72, 0.86  # degrees toward orange; saturation x; value x  (bright red ~0-5 deg -> muted terracotta ~15 deg)
def lip_mask(rgb, area):
    x0, y0, x1, y1 = [int(v) for v in area]; h, w = rgb.shape[:2]; x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, w), min(y1, h)
    m = np.zeros(rgb.shape[:2], np.float32)
    if x1 - x0 < 4 or y1 - y0 < 4: return m
    c = (np.clip(rgb[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8); hsv = cv2.cvtColor(c, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    hue = hsv[..., 0] * 360 / 256; sat = hsv[..., 1] / 255; val = hsv[..., 2] / 255
    dh = ((hue - 2) + 180) % 360 - 180  # signed distance from 2 deg
    hm = np.where(dh < 0, np.clip(1 + dh / 10, 0, 1), np.clip(1 - (dh - 6) / 10, 0, 1) * (dh >= 0) + (dh < 6) * 0)  # red side gone by -8 deg (dress/flowers ~320-345); orange side flat to 8 deg, gone by 18
    hm = np.clip(np.where((dh >= 0) & (dh <= 6), 1.0, hm), 0, 1)
    smin = np.where(dh > 6, 0.62, 0.40)  # orange-red needs a strong saturation, so warm skin (S ~0.35-0.55) never qualifies
    m[y0:y1, x0:x1] = hm * np.clip((sat - smin) / 0.12, 0, 1) * np.clip((val - 0.18) / 0.1, 0, 1)
    # even coverage: close the small gaps left by glossy highlights, drop stray specks, and keep near-colourless pixels (teeth,
    # skin highlights) out, so the lip changes evenly and nothing else does
    L = max(x1 - x0, y1 - y0); b = (m > 0.3).astype(np.uint8)
    ck = max(3, int(0.015 * L) | 1); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ck, ck)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    if n > 1:
        big = st[1:, cv2.CC_STAT_AREA].max(); keep = np.zeros(n, np.uint8); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.15 * big; b = keep[lab]
    w8 = b.astype(np.float32); w8[y0:y1, x0:x1] *= np.clip((sat - 0.22) / 0.12, 0, 1) * np.clip(1 - np.minimum(np.abs(((hue - 2) + 180) % 360 - 180), 99) / 30, 0, 1)
    k = max(3, int(0.012 * L) | 1); return cv2.GaussianBlur(w8, (k, k), 0)
def soften_lips(rgb, face, box):
    """rgb float 0-1 (full image or resized; face/box already in the same pixel scale). face [x, y, w, h] or None; box [x0, y0, x1, y1]."""
    if face is None: return rgb, 0.0  # no face found (e.g. profile behind the flowers): leave the shot alone rather than guess
    x, y, w, h = face; area = (x + 0.10 * w, y + 0.45 * h, x + 0.90 * w, y + 1.05 * h)
    m = lip_mask(rgb, area)[..., None]
    if m.max() < 0.05: return rgb, 0.0
    hsv = cv2.cvtColor(np.clip(rgb, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)  # float: H 0-360, S, V 0-1
    hsv[..., 0] = (hsv[..., 0] + HUE_SHIFT) % 360; hsv[..., 1] *= SAT; hsv[..., 2] *= VAL
    out = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB); return rgb * (1 - m) + out * m, float((m > 0.5).sum())
