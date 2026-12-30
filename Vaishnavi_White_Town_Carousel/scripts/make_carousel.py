"""Vaishnavi - top-6 White Town carousel (4:5).
Source: the photographer's finished edits (Drive "Shree white town pic", local read-only copy in SOURCE_ROOT/set3/white_town).
Edits: framing crop to 4:5, the client-requested subtle waist warp on full-length frames (same algorithm/strength as the
earlier sets), output sharpening that never creates new clipping. The photographer's colour grade is kept as delivered.
No face recognition, no generative fill, no background changes, no face reshaping.
Outputs: UPLOAD/ 1080x1350 (Instagram's native 4:5 size, so it is not resized again), MASTERS/ full-resolution 4:5 crops,
NATURAL_NO_RESHAPE/ same crops without the waist warp, preview sheet, plan json."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
WT = '/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT/scripts'; sys.path.insert(0, WT)
from waist import waist_warp
from crops import finish
SRC = '/home/user/SOURCE_ROOT/set3/white_town'; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUMMY = 0.10
# (frame, role, crop [x0, y0, w] as fractions of width/height/width, waist warp?)
SLIDES = [  # only locations that are NOT in the French Town Reel (no bougainvillea, avenue, flower close-ups, staircase)
 ('DSC07984', 'Hero - big laugh, hand in her curls, framed by leaves on the colonial street', [0.10, 0.205, 0.8], True),
 ('DSC07903', 'Smiling straight at the camera at the carved wooden door no. 16', [0.0, 0.10, 1.0], True),
 ('DSC08222', 'Full length at the yellow colonial facade among the plants', [0.0, 0.13, 1.0], True),
 ('DSC07908', 'Close-up - profile at the carved door, eyes lowered', [0.0, 0.0, 1.0], False),
 ('DSC07901', 'Closing - eyes closed, soft smile at the carved door', [0.0, 0.10, 1.0], True),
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
        a, note = base, 'none (close-up, no waist in frame)'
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
