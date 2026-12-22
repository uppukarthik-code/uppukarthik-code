"""IMG_3082 (looking over her shoulder) was delivered by the photographer only in black and white. For the beach reel's opening
shot (client request) the colour camera original from set2 is used instead: upright rotation, the beach grade (grade.py, R8
strength 1.0), then a global colour match toward the photographer's warm look (LAB mean shift 70 % toward IMG_2966_edit, a
neighbouring frame from the same light). Global tone/colour only - nothing is moved, reshaped or generated. Face-only close-up,
so no waist warp. Read-only on SOURCE_ROOT."""
import os, sys, json, shutil, numpy as np, cv2
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(P)
sys.path.insert(0, os.path.join(ROOT, 'RAMYA_BEACH_PROJECT', 'scripts')); from grade import apply_arr
SRC = '/home/user/SOURCE_ROOT/set2/jpeg/IMG_3082.JPG'; REF = os.path.join(P, 'EDITED_PHOTOS', 'IMG_2966_edit.jpg'); MIX = 0.7
rot = json.load(open(os.path.join(ROOT, 'VAISHNAVI_BEACH_PROJECT', 'ANALYSIS', 'rotation.json')))['IMG_3082.JPG']
im = Image.open(SRC); icc = im.info.get('icc_profile'); im = im.rotate(rot, expand=True).convert('RGB')
g = np.clip(apply_arr(np.asarray(im, np.float32) / 255, 1.0), 0, 1)
def lab(x): return cv2.cvtColor(x.astype(np.float32), cv2.COLOR_RGB2LAB)
r = Image.open(REF).convert('RGB'); r.thumbnail((1000, 1000)); mr = lab(np.asarray(r, np.float32) / 255).reshape(-1, 3).mean(0)
L = lab(g); mg = L[::8, ::8].reshape(-1, 3).mean(0); L += MIX * (mr - mg)
out = np.clip(cv2.cvtColor(L, cv2.COLOR_LAB2RGB), 0, 1)
dst = os.path.join(P, 'EDITED_PHOTOS', 'IMG_3082_edit.jpg')
Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(dst, quality=95, subsampling=0, icc_profile=icc)
shutil.copyfile(dst, os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', 'IMG_3082_edit.jpg'))
print('LAB shift', np.round(MIX * (mr - mg), 2), '->', dst)
