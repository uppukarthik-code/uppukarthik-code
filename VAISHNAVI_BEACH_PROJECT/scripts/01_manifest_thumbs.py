"""Phase 0: source manifest (CSV) + 1200px working thumbnails (unrotated). Read-only on SOURCE_ROOT."""
import os, csv, sys, concurrent.futures as cf
from PIL import Image, ExifTags
SR = sys.argv[1]; P = sys.argv[2]
TH = os.path.join(P, 'ANALYSIS', 'thumbs_raw'); os.makedirs(TH, exist_ok=True)
def ratio(v):
    try: return float(v)
    except Exception: return ''
def one(f):
    p = os.path.join(SR, f); im = Image.open(p); ex = im.getexif(); sub = ex.get_ifd(0x8769)
    row = dict(filename=f, bytes=os.path.getsize(p), width=im.size[0], height=im.size[1],
               camera=f"{ex.get(271,'')} {ex.get(272,'')}".strip(), orientation_tag=ex.get(274),
               capture_time=sub.get(36867, ex.get(306, '')), exposure_s=ratio(sub.get(33434)),
               f_number=ratio(sub.get(33437)), iso=sub.get(34855), focal_mm=ratio(sub.get(37386)),
               lens=sub.get(42036, ''), exp_comp=ratio(sub.get(37380)), wb_mode=sub.get(41987))
    out = os.path.join(TH, f)
    if not os.path.exists(out):
        im.draft('RGB', (1500, 1000)); im = im.convert('RGB'); im.thumbnail((1200, 1200), Image.LANCZOS)
        im.save(out, quality=90)
    return row
files = sorted(x for x in os.listdir(SR) if x.upper().endswith('.JPG'))
with cf.ProcessPoolExecutor() as ex: rows = list(ex.map(one, files))
with open(os.path.join(P, 'REPORTS', 'source_manifest.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows; first', rows[0]['capture_time'], 'last', rows[-1]['capture_time'])
