"""Ramya + Vaishnavi - White Town carousel (4:5), from the photographer's edits of the two of them at the yellow wall (DSC08252-08262),
used as delivered (already graded by the photographer). Edits: 4:5 crop, light output sharpening and, at the client's request, the subtle waist/tummy
correction for both women (scripts/waist_pair.py, 10 % of half-width). No face changes, no generative fill, no background changes.
NATURAL_NO_RESHAPE/ holds the uncorrected versions.
DSC08262 (hair-touch pose) was ranked but left out: a 4:5 crop of that landscape frame cuts through Ramya's raised arm."""
import os, sys, json, hashlib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from waist_pair import waist_pair
TUMMY = float(os.environ.get('TUMMY', 0.10))
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/uppukarthik-code/RAMYA_BEACH_PROJECT/scripts'); from crops import finish
SRC = '/home/user/SOURCE_ROOT/set3/white_town'; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLIDES = [  # (frame, role, crop [x0, y0, w] as fractions of the image)
 ('DSC08258', 'Hero - both smiling to camera', [0.15, 0.30, 0.80]),
 ('DSC08255', 'Laughing at each other', [0.265, 0.0, 0.5335]),
 ('DSC08252', 'Smiling at each other', [0.07, 0.22, 0.90]),
 ('DSC08256', 'Sharing a laugh, closing', [0.265, 0.0, 0.5335]),
]
for d in ('UPLOAD', 'MASTERS', 'NATURAL_NO_RESHAPE'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))
plan = []
for i, (f, role, (fx, fy, fw)) in enumerate(SLIDES, 1):
    src = os.path.join(SRC, f + '.jpg'); im = Image.open(src); icc = im.info.get('icc_profile'); im = im.convert('RGB'); W, H = im.size
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch)
    assert y0 >= 0 and x0 + cw <= W, (f, x0, y0, cw, ch, W, H)
    name = f'{i:02d}_{f}'; nat = im.crop((x0, y0, x0 + cw, y0 + ch))
    wa, note = waist_pair(np.asarray(im, np.float32) / 255, TUMMY)
    c = Image.fromarray((np.clip(wa[y0:y0 + ch, x0:x0 + cw], 0, 1) * 255 + 0.5).astype(np.uint8)); del wa
    finish(nat.resize((1080, 1350), Image.LANCZOS)).save(os.path.join(P, 'NATURAL_NO_RESHAPE', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    c.save(os.path.join(P, 'MASTERS', name + f'_{cw}x{ch}.jpg'), quality=95, subsampling=0, icc_profile=icc)
    finish(c.resize((1080, 1350), Image.LANCZOS)).save(os.path.join(P, 'UPLOAD', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    plan.append(dict(slide=i, file=name + '.jpg', source=os.path.relpath(src, '/home/user/SOURCE_ROOT'),
                     source_md5=hashlib.md5(open(src, 'rb').read()).hexdigest(), look="photographer's edit as delivered",
                     role=role, crop_px=[x0, y0, cw, ch], source_px_per_output_px=round(cw / 1080, 2), waist=note))
    print(i, f, [x0, y0, cw, ch], note, flush=True)
json.dump(plan, open(os.path.join(P, 'carousel_plan.json'), 'w'), indent=1)
th = [Image.open(os.path.join(P, 'UPLOAD', p['file'])).resize((360, 450), Image.LANCZOS) for p in plan]
S = Image.new('RGB', (len(th) * 370 + 10, 500), (245, 242, 236)); d = ImageDraw.Draw(S)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, t in enumerate(th):
    x = 10 + i * 370; S.paste(t, (x, 10)); d.text((x, 468), f"{i + 1}  {plan[i]['file'][3:-4]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(P, 'carousel_preview.jpg'), quality=90)
