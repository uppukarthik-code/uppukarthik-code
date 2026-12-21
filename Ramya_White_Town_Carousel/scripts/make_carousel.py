"""Ramya - White Town carousel (4:5). Her White Town Reel already covers every location except the yellow house, so (client's choice) this uses
the same places with photos in a clearly different pose from the Reel shot there; no Reel photo and no frame from the same moment.
Source: the photographer's finished edits (Drive "Shree white town pic", local read-only copy in SOURCE_ROOT/set3/white_town), colour kept as delivered.
At the client's request ("she should not look fat"): three-quarter angles and portraits preferred, and the same subtle waist/tummy correction as
Vaishnavi's sets on frames where her waist is visible. NATURAL_NO_RESHAPE/ holds the uncorrected versions.
No face recognition, no face reshaping, no generative fill, no background changes."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
WT = '/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT/scripts'; sys.path.insert(0, WT)
from waist import waist_warp
from crops import finish
SRC = '/home/user/SOURCE_ROOT/set3/white_town'; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUMMY = 0.10
# (frame, role, crop [x0, y0, w] as fractions of width/height/width, waist warp?)
SLIDES = [  # (frame, role, crop [x0, y0, w], waist correction?)
 ('DSC08225', 'Hero - smiling with her camera at the old wooden door', [0.15, 0.143, 0.85], True),
 ('DSC08114', 'The yellow house - full length, three-quarter turn (the one place not in the Reel)', [0.0, 0.166, 1.0], True),
 ('DSC07979', 'Leafy street - three-quarter portrait through the leaves', [0.0, 0.05, 1.0], False),
 ('DSC07900', 'Door no. 16 - three-quarter turn, hand in her hair', [0.0, 0.12, 1.0], True),
 ('DSC08018', 'Leaning on the staircase rail, smiling', [0.0, 0.195, 0.75], True),
 ('DSC08123', 'Closing - eyes closed, leaning on the palm trunk', [0.10, 0.194, 0.90], False),
]
for d in ('UPLOAD', 'MASTERS', 'NATURAL_NO_RESHAPE'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))  # rebuild cleanly
plan = []
for i, (f, role, (fx, fy, fw), warp) in enumerate(SLIDES, 1):
    path = os.path.join(SRC, f + '.jpg'); md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    im = Image.open(path); icc = im.info.get('icc_profile'); W, H = im.size
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch)
    assert x0 + cw <= W and y0 >= 0
    base = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    if warp:
        a, note = waist_warp(base, TUMMY)
    else:
        a, note = base, 'none (portrait, or arms crossed over the waist)'
    versions = {'reshaped': a, 'natural': base}
    name = f'{i:02d}_{f}'
    for kind, arr in versions.items():
        c = Image.fromarray((np.clip(arr[y0:y0 + ch, x0:x0 + cw], 0, 1) * 255 + 0.5).astype(np.uint8))
        up = finish(c.resize((1080, 1350), Image.LANCZOS))
        if kind == 'reshaped':
            c.save(os.path.join(P, 'MASTERS', name + f'_{cw}x{ch}.jpg'), quality=95, subsampling=0, icc_profile=icc)
            up.save(os.path.join(P, 'UPLOAD', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
        elif warp:
            up.save(os.path.join(P, 'NATURAL_NO_RESHAPE', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    plan.append(dict(slide=i, file=name + '.jpg', source=f + '.jpg', source_md5=md5, role=role,
                     crop_px=[x0, y0, cw, ch], master=f'{cw}x{ch}', source_px_per_output_px=round(cw / 1080, 2), waist=note))
    print(i, f, [x0, y0, cw, ch], note, flush=True)
json.dump(plan, open(os.path.join(P, 'carousel_plan.json'), 'w'), indent=1)
# preview: one row as on a phone
th = [Image.open(os.path.join(P, 'UPLOAD', p['file'])).resize((360, 450), Image.LANCZOS) for p in plan]
S = Image.new('RGB', (len(th) * 370 + 10, 500), (245, 242, 236)); d = ImageDraw.Draw(S)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, t in enumerate(th):
    x = 10 + i * 370; S.paste(t, (x, 10)); d.text((x, 468), f"{i + 1}  {plan[i]['source'][:-4]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(P, 'carousel_preview.jpg'), quality=90)
