"""Phase 4: 4:5 carousel (1080x1350) from edited full-res photos + preview sheet."""
import os, sys, json
from PIL import Image, ImageFilter, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from crops import crop_box, finish
P = sys.argv[1]
ORDER = [  # (source, role, crop spec) - all ten are frames Vaishnavi picked as favourites
 ('DSC07970.jpg', 'Hero - flower in her hair, hand at her ear, warm smile', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.36}),
 ('DSC08126.jpg', 'The bougainvillea wall - full length, the street and the colour', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07962.jpg', 'Detail - smelling the flowers', {'mode': 'manual', 'box': [0.0, 0.08, 1.0]}),
 ('DSC07926.jpg', 'Walking down the middle of the tree-lined street', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC08076.jpg', 'Leaning back on the staircase railing', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07974.jpg', 'Close - looking back over her shoulder, flower in her hair', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.42}),
 ('DSC08209.jpg', 'The yellow colonial facade - she is small among the plants', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07989.jpg', 'Hand on her head against the white wall', {'mode': 'full', 'foot_bias': 0.6}),
 ('DSC07966.jpg', 'Soft smile, flower in her hair', {'mode': 'portrait', 'zoom': 1.0, 'face_y': 0.36}),
 ('DSC08160.jpg', 'Closing - twirling under the bougainvillea', {'mode': 'full', 'foot_bias': 0.6}),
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
