"""Vaishnavi - beach carousel (4:5), photos that are not used in her beach Reel.
Source: the photographer's finished beach edits (Drive "Shree photo 123", Canon R8; local read-only copy in SOURCE_ROOT/set3/photo123).
Edits: framing crop to 4:5, the client-requested subtle waist warp on full-length frames (same algorithm/strength as the
earlier sets), output sharpening that never creates new clipping. The photographer's colour grade is kept as delivered.
No face recognition, no generative fill, no background changes, no face reshaping.
Outputs: UPLOAD/ 1080x1350 (Instagram's native 4:5 size, so it is not resized again), MASTERS/ full-resolution 4:5 crops,
NATURAL_NO_RESHAPE/ same crops without the waist warp, preview sheet, plan json."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
WT = '/home/user/uppukarthik-code/VAISHNAVI_WHITE_TOWN_PROJECT/scripts'; sys.path.insert(0, WT)
from waist import waist_warp
from crops import finish
SRC = '/home/user/SOURCE_ROOT/set3/photo123'; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUMMY = 0.10
# (frame, role, crop [x0, y0, w] as fractions of width/height/width, waist warp?)
SLIDES = [  # none is in the beach Reel or from a Reel moment/set-up; no seated front views (her preference)
 ('IMG_3101', 'Hero - hand on her head, smiling straight at the camera, wind in her curls', [0.0, 0.14, 1.0], True),
 ('IMG_3041', 'On the dune grass - twirling, hair flying, laughing', [0.095, 0.325, 0.75], True),
 ('IMG_2960', 'Wind and a sideways smile, hand on her arm, surf behind', [0.0, 0.08, 1.0], True),
 ('IMG_3154', 'Arms wide open at the water line', [0.0, 0.167, 1.0], True),
 ('IMG_2902', 'Still life - her sandals on the sand, her soft figure behind', [0.0, 0.13, 1.0], False),
 ('IMG_2956', 'Closing - sitting on the sand, looking out to sea (back view; one of her own favourites)', [0.105, 0.0, 0.533], False),
]
for d in ('UPLOAD', 'MASTERS', 'NATURAL_NO_RESHAPE'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))  # rebuild cleanly
plan = []
for i, (f, role, (fx, fy, fw), warp) in enumerate(SLIDES, 1):
    path = os.path.join(SRC, f + '.jpg'); md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    im0 = Image.open(path); icc = im0.info.get('icc_profile'); im = ImageOps.exif_transpose(im0); W, H = im.size
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch); cw = min(cw, W - x0)
    assert x0 + cw <= W and y0 >= 0
    base = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    if warp:
        a, note = waist_warp(base, TUMMY)
    else:
        a, note = base, 'none (no waist correction for this frame: detail shot or seated back view)'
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
