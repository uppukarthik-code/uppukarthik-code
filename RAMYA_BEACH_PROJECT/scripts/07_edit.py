"""Phase 3 (Ramya, beach). Photographer's look first:
 - frames the photographer edited (IMG_3384, IMG_3387 among the selects) are used exactly as delivered (byte-identical copy, MD5-verified);
 - every other select is the camera JPEG with the learned photographer grade (ANALYSIS/photographer_lut33.npy, scripts/04_learn_grade.py)
   applied as one global colour transform: full strength on Canon R8 frames (validated on held-out pairs), 0.75 on the 5D Mark III frames
   (no photographer edits exist for that camera, so the strength is a visual judgement, not a measured match).
No reshaping, no retouching, no local or generative edits. Full resolution, q95 4:4:4, sRGB, EXIF kept with orientation reset after rotating pixels."""
import os, sys, json, csv, shutil, hashlib, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__)); from grade import apply_arr
P = sys.argv[1]; CAM = '/home/user/SOURCE_ROOT/set2/jpeg'; PE = '/home/user/SOURCE_ROOT/set3/photo123'
rot = json.load(open(os.path.join(P, '..', 'VAISHNAVI_BEACH_PROJECT', 'ANALYSIS', 'rotation.json')))
SEL = json.load(open(os.path.join(P, 'ANALYSIS', 'selects.json'))); log = []
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
from PIL import ImageCms
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
for f in SEL:
    stem = f.rsplit('.', 1)[0]; dst = os.path.join(P, 'EDITED_PHOTOS', stem + '_edit.jpg')
    pe = os.path.join(PE, stem + '.jpg')
    if os.path.exists(pe):
        shutil.copyfile(pe, dst); assert md5(pe) == md5(dst)
        log.append(dict(output=os.path.basename(dst), source='photo123/' + stem + '.jpg', grade="photographer's Lightroom edit kept as delivered", strength='', reshape='none', file='byte-identical copy (MD5 verified)', size='x'.join(map(str, Image.open(dst).size))))
    else:
        src = os.path.join(CAM, stem + '.JPG'); im = Image.open(src); exif = im.getexif(); icc = im.info.get('icc_profile')
        a = im.convert('RGB')
        if rot.get(stem + '.JPG'): a = a.rotate(rot[stem + '.JPG'], expand=True)
        st = 0.75 if stem.startswith('369A') else 1.0
        x = np.asarray(a, np.float32) / 255; y = apply_arr(x, st)
        exif[274] = 1
        Image.fromarray((np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst, quality=95, subsampling=0, icc_profile=icc or SRGB, exif=exif.tobytes())
        log.append(dict(output=os.path.basename(dst), source='camera/' + stem + '.JPG', grade='learned photographer grade (33^3 LUT)', strength=st, reshape='none', file='graded, q95 4:4:4', size='x'.join(map(str, Image.open(dst).size))))
    print(log[-1]['output'], log[-1]['grade'], log[-1]['strength'], flush=True)
with open(os.path.join(P, 'REPORTS', 'editing_breakdown.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(log[0])); w.writeheader(); w.writerows(log)
