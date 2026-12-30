"""Aariv - small beach carousel (4:5), from his top-ranked photos (Aariv_Best_Picks), none of them in any Reel or carousel yet.
Source: the read-only camera JPEGs of the beach shoot (SOURCE_ROOT/set2/jpeg), rotated upright, colour-graded with the same learned
photographer look used for the beach sets (RAMYA_BEACH_PROJECT/ANALYSIS/photographer_lut33.npy): 0.75 strength on Canon 5D frames, 1.0 on R8.
Edits: crop to 4:5 and light output sharpening only. No reshaping of anyone, no face changes, no generative fill, no background changes."""
import os, sys, json, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/uppukarthik-code/RAMYA_BEACH_PROJECT/scripts')
from grade import apply_arr
from crops import finish
CAM = '/home/user/SOURCE_ROOT/set2/jpeg'
ROT = json.load(open('/home/user/uppukarthik-code/VAISHNAVI_BEACH_PROJECT/ANALYSIS/rotation.json'))
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLIDES = [  # (frame, role, crop [x0, y0, w] as fractions of the upright image)
 ('369A1131', 'Hero - sitting in the sand, big laugh, waves behind', [0.0, 0.05, 1.0]),
 ('369A1123', 'Lifted up, smiling straight into the lens', [0.0, 0.10, 1.0]),
 ('369A1166', 'Cheek to cheek with Ramya', [0.0, 0.03, 1.0]),
 ('369A1162', 'With Ramya on the green dunes, both smiling', [0.0, 0.06, 1.0]),
 ('369A1125', 'Held up high against the sky', [0.0, 0.08, 1.0]),
 ('IMG_3743', 'Closing detail - tiny feet in the foam', [0.0, 0.08, 1.0]),
]
for d in ('UPLOAD', 'MASTERS'):
    os.makedirs(os.path.join(P, d), exist_ok=True)
    for x in os.listdir(os.path.join(P, d)): os.remove(os.path.join(P, d, x))
plan = []
for i, (f, role, (fx, fy, fw)) in enumerate(SLIDES, 1):
    src = os.path.join(CAM, f + '.JPG'); im = Image.open(src); icc = im.info.get('icc_profile'); a = im.convert('RGB')
    if ROT.get(f + '.JPG'): a = a.rotate(ROT[f + '.JPG'], expand=True)
    st = 0.75 if f.startswith('369A') else 1.0
    base = apply_arr(np.asarray(a, np.float32) / 255, st); H, W = base.shape[:2]
    cw = round(fw * W); ch = round(cw * 5 / 4); x0 = round(fx * W); y0 = min(round(fy * H), H - ch); assert y0 >= 0
    c = Image.fromarray((np.clip(base[y0:y0 + ch, x0:x0 + cw], 0, 1) * 255 + 0.5).astype(np.uint8))
    name = f'{i:02d}_{f}'
    c.save(os.path.join(P, 'MASTERS', name + f'_{cw}x{ch}.jpg'), quality=95, subsampling=0, icc_profile=icc)
    finish(c.resize((1080, 1350), Image.LANCZOS)).save(os.path.join(P, 'UPLOAD', name + '.jpg'), quality=95, subsampling=0, icc_profile=icc)
    plan.append(dict(slide=i, file=name + '.jpg', source=os.path.relpath(src, '/home/user/SOURCE_ROOT'),
                     source_md5=hashlib.md5(open(src, 'rb').read()).hexdigest(), look=f'learned photographer grade x{st}',
                     role=role, crop_px=[x0, y0, cw, ch], source_px_per_output_px=round(cw / 1080, 2)))
    print(i, f, W, H, [x0, y0, cw, ch], flush=True)
json.dump(plan, open(os.path.join(P, 'carousel_plan.json'), 'w'), indent=1)
th = [Image.open(os.path.join(P, 'UPLOAD', p['file'])).resize((360, 450), Image.LANCZOS) for p in plan]
S = Image.new('RGB', (len(th) * 370 + 10, 500), (245, 242, 236)); d = ImageDraw.Draw(S)
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, t in enumerate(th):
    x = 10 + i * 370; S.paste(t, (x, 10)); d.text((x, 468), f"{i + 1}  {plan[i]['file'][3:-4]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(P, 'carousel_preview.jpg'), quality=90)
