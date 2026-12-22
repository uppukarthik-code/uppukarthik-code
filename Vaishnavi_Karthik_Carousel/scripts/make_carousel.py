"""Vaishnavi + Karthik - beach carousel (4:5), from the couple frames of the beach shoot (369A1209-1224, IMG_3421-3444, IMG_3585-3611),
none of them in any Reel or carousel. Karthik is taken to be the man in the printed shirt she poses with as a couple (outfit only - no
face recognition). Source: read-only camera JPEGs, rotated upright, colour-graded with the learned photographer look of the beach sets
(0.75 on Canon 5D frames, 1.0 on R8). Edits: 4:5 crop, light sharpening and, as Vaishnavi asked for her photos ("tummy should look flat"),
the subtle waist correction on her only (scripts/waist_pair.py, 10 % of half-width; Karthik is not changed). NATURAL_NO_RESHAPE/ holds
the uncorrected slides. No face changes, no generative fill, no background changes."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/uppukarthik-code/RAMYA_BEACH_PROJECT/scripts'); from grade import apply_arr; from crops import finish
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from waist_pair import waist_pair
CAM = '/home/user/SOURCE_ROOT/set2/jpeg'; ROT = json.load(open('/home/user/uppukarthik-code/VAISHNAVI_BEACH_PROJECT/ANALYSIS/rotation.json'))
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TUMMY = float(os.environ.get('TUMMY', 0.10))
SLIDES = [  # (frame, role, crop [x0, y0, w], which person is Vaishnavi for the waist edit: 'left'/'right'/None = no edit)
 ('369A1213', 'Hero - his arms around her, both smiling to camera', [0.0, 0.0, 1.0], 'left'),
 ('IMG_3597', '"Follow me" - she leads him into the waves, laughing', [0.0, 0.17, 1.0], 'right'),
 ('369A1219', 'Close together, both smiling', [0.295, 0.0, 0.533], None),  # waist not in frame; the tool merged the hugging couple, so no edit
 ('IMG_3590', 'The twirl', [0.15, 0.30, 0.70], 'left'),
 ('IMG_3610', 'Closing - hand in hand at the sea', [0.0, 0.15, 1.0], 'right'),
]
for d in ('UPLOAD', 'MASTERS', 'NATURAL_NO_RESHAPE'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))
plan = []
for i, (f, role, (fx, fy, fw), who) in enumerate(SLIDES, 1):
    src = os.path.join(CAM, f + '.JPG'); im = Image.open(src); icc = im.info.get('icc_profile'); a = im.convert('RGB')
    if ROT.get(f + '.JPG'): a = a.rotate(ROT[f + '.JPG'], expand=True)
    st = 0.75 if f.startswith('369A') else 1.0
    base = apply_arr(np.asarray(a, np.float32) / 255, st); H, W = base.shape[:2]
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch); cw = min(cw, W - x0); assert y0 >= 0
    wa, note = waist_pair(base, TUMMY, only=who) if who else (base, 'none')
    name = f'{i:02d}_{f}'
    for kind, arr in (('edited', wa), ('natural', base)):
        c = Image.fromarray((np.clip(arr[y0:y0 + ch, x0:x0 + cw], 0, 1) * 255 + 0.5).astype(np.uint8)); up = finish(c.resize((1080, 1350), Image.LANCZOS))
        if kind == 'edited':
            c.save(os.path.join(P, 'MASTERS', name + f'_{cw}x{ch}.jpg'), quality=95, subsampling=0, icc_profile=icc)
            up.save(os.path.join(P, 'UPLOAD', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
        else: up.save(os.path.join(P, 'NATURAL_NO_RESHAPE', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    del wa, base
    plan.append(dict(slide=i, file=name + '.jpg', source=os.path.relpath(src, '/home/user/SOURCE_ROOT'), source_md5=hashlib.md5(open(src, 'rb').read()).hexdigest(),
                     look=f'learned photographer grade x{st}', role=role, crop_px=[x0, y0, cw, ch], source_px_per_output_px=round(cw / 1080, 2), waist_vaishnavi=note))
    print(i, f, [x0, y0, cw, ch], note, flush=True)
json.dump(plan, open(os.path.join(P, 'carousel_plan.json'), 'w'), indent=1)
th = [Image.open(os.path.join(P, 'UPLOAD', p['file'])).resize((360, 450), Image.LANCZOS) for p in plan]
S = Image.new('RGB', (len(th) * 370 + 10, 500), (245, 242, 236)); d = ImageDraw.Draw(S)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, t in enumerate(th):
    x = 10 + i * 370; S.paste(t, (x, 10)); d.text((x, 468), f"{i + 1}  {plan[i]['file'][3:-4]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(P, 'carousel_preview.jpg'), quality=90)
