"""Ramya - beach carousel (4:5), photos that are not used in her beach Reel (no Reel moment or set-up).
Source: the read-only camera JPEGs of the beach shoot (SOURCE_ROOT/set2/jpeg: Canon 5D Mark III 369A..., Canon R8 IMG_...), rotated upright,
with the photographer's look applied exactly as in her beach project: the learned photographer grade
(RAMYA_BEACH_PROJECT/ANALYSIS/photographer_lut33.npy), 0.75 strength on 5D frames, 1.0 on R8 frames. Frames the photographer edited himself are
used as delivered.
Edits: crop to 4:5; at the client's request ("she should not look fat") the same subtle waist/tummy correction as Vaishnavi's sets
(10 % of half-width, eased off near straight lines) on frames where her waist is visible; light output sharpening that never adds clipping.
No face recognition, no face reshaping, no generative fill, no background changes. NATURAL_NO_RESHAPE/ holds the uncorrected versions."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
RB = '/home/user/uppukarthik-code/RAMYA_BEACH_PROJECT/scripts'; sys.path.insert(0, RB)
from grade import apply_arr
from crops import finish
sys.path.insert(0, '/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT/scripts'); from waist import waist_warp
CAM = '/home/user/SOURCE_ROOT/set2/jpeg'; PE = '/home/user/SOURCE_ROOT/set3/photo123'
ROT = json.load(open('/home/user/uppukarthik-code/VAISHNAVI_BEACH_PROJECT/ANALYSIS/rotation.json'))
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TUMMY = float(os.environ.get('TUMMY', 0.10))
SLIDES = [  # (frame, role, crop [x0, y0, w] fractions, waist correction?) - flattering angles first: three-quarter turns and portraits
 ('369A1205', 'Hero - windswept at the sea, soft smile, three-quarter angle', [0.20, 0.20, 0.80], True),
 ('369A1065', 'Golden-hour portrait, chin on her hand', [0.06, 0.235, 0.75], False),
 ('369A1097', 'Close smile at the wooden catamaran', [0.12, 0.03, 0.80], False),
 ('369A1114', 'Close with the baby, the sea behind', [0.0, 0.167, 1.0], False),
 ('IMG_3517', 'Close-up - looking down at the lace, smiling', [0.0, 0.0, 1.0], False),
 ('369A1087', 'Closing - arms out at the water line', [0.0, 0.167, 1.0], True),
]
def load(stem):
    pe = os.path.join(PE, stem + '.jpg')
    if os.path.exists(pe):
        im = Image.open(pe); return np.asarray(im.convert('RGB'), np.float32) / 255, im.info.get('icc_profile'), pe, "photographer's edit as delivered"
    src = os.path.join(CAM, stem + '.JPG'); im = Image.open(src); icc = im.info.get('icc_profile'); a = im.convert('RGB')
    if ROT.get(stem + '.JPG'): a = a.rotate(ROT[stem + '.JPG'], expand=True)
    st = 0.75 if stem.startswith('369A') else 1.0
    return apply_arr(np.asarray(a, np.float32) / 255, st), icc, src, f'learned photographer grade x{st}'
for d in ('UPLOAD', 'MASTERS', 'NATURAL_NO_RESHAPE'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))
plan = []
for i, (f, role, (fx, fy, fw), warp) in enumerate(SLIDES, 1):
    base, icc, path, look = load(f); H, W = base.shape[:2]; md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch); cw = min(cw, W - x0)
    assert y0 >= 0
    a, note = waist_warp(base, TUMMY) if warp else (base, 'none (portrait/close-up: waist not in frame or hidden by the baby)')
    name = f'{i:02d}_{f}'
    for kind, arr in (('edited', a), ('natural', base)):
        c = Image.fromarray((np.clip(arr[y0:y0 + ch, x0:x0 + cw], 0, 1) * 255 + 0.5).astype(np.uint8))
        up = finish(c.resize((1080, 1350), Image.LANCZOS))
        if kind == 'edited':
            c.save(os.path.join(P, 'MASTERS', name + f'_{cw}x{ch}.jpg'), quality=95, subsampling=0, icc_profile=icc)
            up.save(os.path.join(P, 'UPLOAD', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
        elif warp:
            up.save(os.path.join(P, 'NATURAL_NO_RESHAPE', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    plan.append(dict(slide=i, file=name + '.jpg', source=os.path.relpath(path, '/home/user/SOURCE_ROOT'), source_md5=md5, look=look, role=role,
                     crop_px=[x0, y0, cw, ch], source_px_per_output_px=round(cw / 1080, 2), waist=note))
    print(i, f, look, [x0, y0, cw, ch], note, flush=True)
json.dump(plan, open(os.path.join(P, 'carousel_plan.json'), 'w'), indent=1)
th = [Image.open(os.path.join(P, 'UPLOAD', p['file'])).resize((360, 450), Image.LANCZOS) for p in plan]
S = Image.new('RGB', (len(th) * 370 + 10, 500), (245, 242, 236)); d = ImageDraw.Draw(S)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, t in enumerate(th):
    x = 10 + i * 370; S.paste(t, (x, 10)); d.text((x, 468), f"{i + 1}  {plan[i]['file'][3:-4]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(P, 'carousel_preview.jpg'), quality=90)
