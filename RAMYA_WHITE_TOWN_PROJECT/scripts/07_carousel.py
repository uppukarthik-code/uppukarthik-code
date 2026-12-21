"""Phase 4: 4:5 carousel (1080x1350) from edited full-res photos + preview sheet."""
import os, sys, json
from PIL import Image, ImageFilter, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from crops import crop_box, finish
P = sys.argv[1]
ORDER = [  # (source, role, crop spec) - photographer's edits, kept as delivered
 ('DSC08120.jpg', 'Hero - flower in her hair, leaning on the palm, warm smile', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.34}),
 ('DSC07913.jpg', 'Establishing - walking down the middle of the tree-lined street', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07965.jpg', 'Frangipani branch against the yellow wall', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.30}),
 ('DSC07897.jpg', 'The old wooden door no. 16', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07979.jpg', 'Close - framed through the leaves, bokeh street behind', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.34}),
 ('DSC08114.jpg', 'The yellow colonial wall and potted palms - full length', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC08223.jpg', 'Behind the camera - she shoots back', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.36}),
 ('DSC07952.jpg', 'Beside the stone Buddha in the garden', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC08013.jpg', 'On the staircase railing, flower in her hair', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC08227.jpg', 'Closing - camera in hand at the carved doorway', {'mode': 'full', 'foot_bias': 0.6}),
]
SRCD = os.path.join(P, 'EDITED_PHOTOS', os.environ.get('SRCSUB', ''))
OUT = os.path.join(P, os.environ.get('OUTDIR', 'CAROUSEL')); os.makedirs(OUT, exist_ok=True); for_old = [os.remove(os.path.join(OUT, x)) for x in os.listdir(OUT) if x.endswith('.jpg')]
log = []
for i, (f, role, spec) in enumerate(ORDER, 1):
    im = Image.open(os.path.join(SRCD, f.replace('.jpg', '_edit.jpg'))); W, H = im.size
    x0, y0, cw, ch = crop_box(f, W, H, 0.8, spec)
    c = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((1080, 1350), Image.LANCZOS)
    c = finish(c)
    name = f'{i:02d}_{f[3:8]}.jpg'; c.save(os.path.join(OUT, name), quality=95, subsampling=0, icc_profile=im.info.get('icc_profile'))
    log.append(dict(slide=i, file=name, source=f, role=role, crop_px=[round(v) for v in (x0, y0, cw, ch)], source_px_per_output_px=round(cw / 1080, 2)))
if not os.environ.get('OUTDIR'): json.dump(log, open(os.path.join(P, 'REPORTS', 'carousel_plan.json'), 'w'), indent=1)
# preview: two rows, phone-like
th = [Image.open(os.path.join(OUT, l['file'])).resize((324, 405)) for l in log]
S = Image.new('RGB', (5 * 334 + 10, 2 * 445 + 10), (245, 242, 236)); d = ImageDraw.Draw(S)
try: fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
except Exception: fn = ImageFont.load_default()
for i, t in enumerate(th):
    x, y = 10 + (i % 5) * 334, 10 + (i // 5) * 445; S.paste(t, (x, y)); d.text((x, y + 410), f"{i + 1}  {log[i]['source'][3:8]}", fill=(60, 50, 40), font=fn)
S.save(os.path.join(OUT, 'carousel_preview.jpg'), quality=90)
for l in log: print(l['slide'], l['source'], l['crop_px'], l['source_px_per_output_px'])
