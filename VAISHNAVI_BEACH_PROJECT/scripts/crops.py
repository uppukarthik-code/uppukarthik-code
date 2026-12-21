"""Shared crop logic for carousel (4:5), Reel (9:16) and cover, computed on the upright full-res frame.
Never generative: only crops. Positions use the subject's person box (segmentation) and face box (pose keypoints)."""
import json, csv, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(P, 'ANALYSIS', 'detections.json')))
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
def subject(f, W, H):
    d = D[f]; tw, th = d['size']; s = W / tw; b = [v * s for v in d['persons'][0]['box']]
    fb = json.loads(Q[f]['face_box']) if Q[f]['face_box'] else None
    face = [v * 2 for v in fb] if fb else None
    return b, face
def crop_box(f, W, H, aspect, spec):
    """aspect = w/h. spec: {'mode': 'portrait'|'full'|'manual', 'zoom': z, 'box': [x0,y0,w] fractions, 'face_y': 0.33, 'dx': 0}"""
    if spec.get('mode') == 'manual':
        x0, y0, w = spec['box']; cw = w * W; ch = cw / aspect; return [x0 * W, y0 * H, cw, ch]
    z = spec.get('zoom', 1.0); ch = min(H, W / aspect) * z; cw = ch * aspect
    b, face = subject(f, W, H)
    fx, fy = (face[0] + face[2] / 2, face[1] + face[3] / 2) if face else ((b[0] + b[2]) / 2, b[1] + 0.12 * (b[3] - b[1]))
    cx = 0.65 * fx + 0.35 * (b[0] + b[2]) / 2 + spec.get('dx', 0) * W
    if spec.get('mode') == 'full':
        top = b[1] - 0.04 * ch; bot = b[3] + 0.03 * ch
        y0 = top if bot - top <= ch else top  # keep head room first; feet only if they fit
        if bot - top <= ch: y0 = top - (ch - (bot - top)) * spec.get('foot_bias', 0.55)
    else:
        y0 = fy - spec.get('face_y', 0.33) * ch
    x0 = min(max(cx - cw / 2, 0), W - cw); y0 = min(max(y0, 0), H - ch)
    return [x0, y0, cw, ch]

def finish(img, amount=0.35, radius=0.8):
    """Output sharpening after downscale, faded out near the top of the range so halos never push the
    saturated dress pinks to 255 (a plain UnsharpMask did)."""
    import numpy as np, cv2
    from PIL import Image
    a = np.asarray(img).astype(np.float32) / 255
    blur = cv2.GaussianBlur(a, (0, 0), radius); mx = a.max(2, keepdims=True)
    w = amount * (1 - np.clip((mx - 0.80) / (0.94 - 0.80), 0, 1))
    out = a + (a - blur) * w
    m2 = out.max(2, keepdims=True); out = np.where(m2 > 0.96, out * (0.96 / np.maximum(m2, 1e-6)), out)  # scale (keep hue/sat), never clip
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))
