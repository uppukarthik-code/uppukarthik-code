"""Apply the learned photographer grade (33^3 LUT from scripts/04_learn_grade.py) to an RGB image. Global colour transform only."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
LUT = np.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ANALYSIS', 'photographer_lut33.npy')); N = LUT.shape[0]
def apply_arr(x, strength=1.0):
    """x float32 HxWx3 in 0..1 -> graded float32. Processed in row blocks to bound memory."""
    out = np.empty_like(x)
    for r0 in range(0, x.shape[0], 512):
        blk = x[r0:r0 + 512]; c = (blk.reshape(-1, 3) * (N - 1)).T
        o = np.stack([map_coordinates(LUT[..., k], c, order=1, mode='nearest') for k in range(3)], 1).reshape(blk.shape)
        out[r0:r0 + 512] = blk + (o - blk) * strength
    return out
def apply_lut(im, strength=1.0):
    a = np.asarray(im.convert('RGB'), np.float32) / 255
    return Image.fromarray((np.clip(apply_arr(a, strength), 0, 1) * 255 + 0.5).astype(np.uint8))
