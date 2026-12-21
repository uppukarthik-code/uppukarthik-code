"""Look development: Lightroom-style controls implemented as explicit maths on float sRGB (0..1).
Applied on top of the photographer's edit of each still (their look is the base). No local/generative edits.
Controls: exposure (and optional split-tone) (EV, in linear light), contrast, highlights, shadows (luminance curve, colour ratios kept), temperature/tint
(channel gains), saturation / vibrance with hue protections, fade (lifted black, softened white). Grain and vignette are
applied per output frame by the renderer (they belong to the frame, not the photograph)."""
import numpy as np, cv2
def s2l(a): return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
def l2s(a): a = np.maximum(a, 0); return np.where(a <= 0.0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - 0.055)
def smooth(e0, e1, x): t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)
def hue_w(h, c, width):  # soft hue window (degrees), wraps around 360
    d = np.abs(((h - c + 180) % 360) - 180); return np.clip(1 - d / width, 0, 1)
def grade(a, p, trim_ev=0.0):
    a = a.astype(np.float32)
    a = l2s(s2l(a) * 2 ** (p['exposure'] + trim_ev)).astype(np.float32)
    Y = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
    Yc = np.clip(Y, 0, 1)
    Yn = Y + p['shadows'] / 100 * 0.30 * 6 * Yc * (1 - Yc) ** 4          # lifts shadows, peak near Y=0.2
    Yn = 0.5 + (Yn - 0.5) * (1 + p['highlights'] / 100 * 0.7 * smooth(0.5, 1.15, Yn))  # pulls highlights toward the mids
    Yn = 0.45 + (Yn - 0.45) * (1 + p['contrast'] / 100 * 0.8)             # linear contrast about mid-grey
    Yn = np.where(Yn < 0.92, Yn, 0.92 + 0.08 * np.tanh((Yn - 0.92) / 0.08))  # soft shoulder: no hard clipping from the grade
    a = a * (np.maximum(Yn, 0) / np.maximum(Y, 1e-4))
    t, ti = p['temperature'], p.get('tint', 0)
    a = a * np.array([1 + t * 0.006, 1 - ti * 0.004, 1 - t * 0.006], np.float32)
    a = np.clip(a, 0, 1.2)
    hsv = cv2.cvtColor(np.clip(a, 0, 1), cv2.COLOR_RGB2HSV); h, s = hsv[..., 0], hsv[..., 1]
    f = (1 + p['saturation'] / 100) * (1 + p['vibrance'] / 100 * (1 - s))
    for prot in p.get('protect', []):   # hue ranges kept at full colour (red top / pink dress & bougainvillea)
        w = hue_w(h, prot['hue'], prot['width']) * smooth(0.15, 0.35, s); f = f * (1 - w) + np.maximum(f, prot.get('min', 1.0)) * w
    for m in p.get('mute', []):         # hue ranges pulled back (foliage / turquoise water)
        w = hue_w(h, m['hue'], m['width']); f = f * (1 - w * (1 - m['factor']))
    skin = hue_w(h, 25, 18) * (1 - smooth(0.55, 0.75, s))  # natural skin tones: limit any saturation change there
    f = f * (1 - skin) + np.clip(f, 0.97, 1.03) * skin
    Y = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
    a = Y + (a - Y) * f[..., None]
    if p.get('split'):  # split-tone colour separation: a small RGB offset in the shadows and another in the highlights, eased off on skin so faces stay natural
        Y = np.clip(0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2], 0, 1)[..., None]; ks = (1 - 0.75 * skin)[..., None]
        a = a + (np.array(p['split']['shadows'], np.float32) * (1 - Y) ** 2 + np.array(p['split']['highlights'], np.float32) * Y ** 2) * ks
    blk = p['fade'] / 100 * 0.45; wht = 1 - p['fade'] / 100 * 0.15
    a = blk + np.clip(a, 0, 1) * (wht - blk)
    return np.clip(a, 0, 1).astype(np.float32)
