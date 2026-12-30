"""Learn the photographer's beach grade (camera JPEG -> Lightroom edit) as a 3D LUT from aligned pairs.
Global colour transform only: no local/generative edits. Validated on held-out pairs incl. Ramya's 4 edits."""
import os, json, numpy as np
from PIL import Image
from pathlib import Path
from skimage.color import rgb2lab, deltaE_ciede2000
ROOT = Path(__file__).resolve().parents[1]
P = '/home/user/SOURCE_ROOT/set3/photo123/'; S = '/home/user/SOURCE_ROOT/set2/jpeg/'
rot = json.load(open(ROOT.parent/'VAISHNAVI_BEACH_PROJECT/ANALYSIS/rotation.json'))
N = 33
def load(path, r, size):
    im = Image.open(path); im.draft('RGB', (size[0]*2, size[1]*2)); im = im.convert('RGB')
    if r: im = im.rotate(r, expand=True)
    return np.asarray(im.resize(size, Image.LANCZOS), np.float32)/255
pairs = []
for f in sorted(os.listdir(P)):
    k = f.replace('.jpg', '.JPG'); r = rot.get(k, 0)
    e = Image.open(P+f)
    a = Image.open(S+k).size; a = a if r in (0, 180) else a[::-1]
    if e.size != a: continue
    sz = (200, 300) if e.size[0] < e.size[1] else (300, 200)
    pairs.append((k, load(S+k, r, sz), load(P+f, 0, sz)))
HOLD = {'IMG_3383.JPG', 'IMG_3384.JPG', 'IMG_3387.JPG', 'IMG_3388.JPG'}
test = [p for i, p in enumerate(pairs) if i % 5 == 0 or p[0] in HOLD]
train = [p for p in pairs if p not in test]
def fit(ps):
    X = np.concatenate([p[1].reshape(-1, 3) for p in ps]); Y = np.concatenate([p[2].reshape(-1, 3) for p in ps])
    # global 2nd-order polynomial (fallback for empty bins)
    def feat(x): r, g, b = x.T; return np.stack([np.ones_like(r), r, g, b, r*r, g*g, b*b, r*g, r*b, g*b], 1)
    W = np.linalg.lstsq(feat(X), Y, rcond=None)[0]
    g = np.linspace(0, 1, N); G = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    lut = feat(G) @ W
    idx = np.clip(np.rint(X*(N-1)).astype(int), 0, N-1); flat = (idx[:, 0]*N + idx[:, 1])*N + idx[:, 2]
    cnt = np.bincount(flat, minlength=N**3); sums = np.stack([np.bincount(flat, Y[:, c], N**3) for c in range(3)], 1)
    w = (cnt/(cnt+50.0))[:, None]  # shrink sparse bins toward polynomial
    lut = w*(sums/np.maximum(cnt, 1)[:, None]) + (1-w)*lut
    lut = lut.reshape(N, N, N, 3)
    from scipy.ndimage import gaussian_filter
    lut = np.stack([gaussian_filter(lut[..., c], 0.7, mode='nearest') for c in range(3)], -1)
    return np.clip(lut, 0, 1)
def apply(lut, x):
    from scipy.ndimage import map_coordinates
    c = (x.reshape(-1, 3)*(N-1)).T
    out = np.stack([map_coordinates(lut[..., k], c, order=1, mode='nearest') for k in range(3)], 1)
    return out.reshape(x.shape)
def de(a, b): return float(deltaE_ciede2000(rgb2lab(a), rgb2lab(b)).mean())
if __name__ == '__main__':
    lut = fit(train)
    rows = []
    for k, x, y in test:
        rows.append((k, de(x, y), de(apply(lut, x), y)))
    base = np.mean([r[1] for r in rows]); got = np.mean([r[2] for r in rows])
    ram = [r for r in rows if r[0] in HOLD]
    rep = {'pairs_used': len(pairs), 'train': len(train), 'test': len(test),
           'test_mean_dE2000_camera_vs_edit': round(base, 2), 'test_mean_dE2000_lut_vs_edit': round(got, 2),
           'ramya_heldout': {r[0]: {'camera': round(r[1], 2), 'lut': round(r[2], 2)} for r in ram},
           'worst_test': sorted([(r[0], round(r[2], 2)) for r in rows], key=lambda t: -t[1])[:5]}
    print(json.dumps(rep, indent=1))
    json.dump(rep, open(ROOT/'REPORTS/grade_validation.json', 'w'), indent=1)
    # Ramya-weighted variant: her 4 edits (same light) x20 on top of all pairs; leave-one-out on those 4
    R = [p for p in pairs if p[0] in HOLD]; O = [p for p in pairs if p[0] not in HOLD]
    loo = {}
    for t in R:
        l2 = fit(O + [r for r in R if r is not t]*20)
        loo[t[0]] = {'camera': round(de(t[1], t[2]), 2), 'lut_ramya_weighted': round(de(apply(l2, t[1]), t[2]), 2)}
    rep['ramya_leave_one_out_weighted'] = loo
    rep['final_lut'] = 'all 107 aligned pairs + Ramya 4 edits x20 (33^3, trilinear)'
    print(json.dumps(loo, indent=1))
    json.dump(rep, open(ROOT/'REPORTS/grade_validation.json', 'w'), indent=1)
    np.save(ROOT/'ANALYSIS/photographer_lut33.npy', fit(O + R*20).astype(np.float32))
