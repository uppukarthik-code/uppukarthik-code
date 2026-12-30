"""Phase 3 (beach, photographer edits): these are the photographer's finished Lightroom edits - the exact look Vaishnavi chose - so NO re-grade.
Only change: the client-requested waist/tummy warp (same algorithm and strength as sets 1 and 2). Natural versions are the untouched files.
Output: full-resolution q95 JPEG, original ICC profile and EXIF kept."""
import os, sys, json, csv, shutil, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__)); from waist import waist_warp
P = sys.argv[1]; SR = sys.argv[2]; TUMMY = float(os.environ.get('TUMMY', 0.10))
SEL = json.load(open(os.path.join(P, 'ANALYSIS', 'selects.json')))
PR = json.load(open(os.path.join(P, 'ANALYSIS', 'edit_params.json'))) if os.path.exists(os.path.join(P, 'ANALYSIS', 'edit_params.json')) else {}
os.makedirs(os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape'), exist_ok=True); log = []
for f in SEL:
    src = os.path.join(SR, f); im = Image.open(src); icc = im.info.get('icc_profile'); exif = im.info.get('exif')
    nat = os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', f.replace('.jpg', '_edit.jpg')); shutil.copyfile(src, nat)
    t = PR.get(f, {}).get('tummy', TUMMY); dst = os.path.join(P, 'EDITED_PHOTOS', f.replace('.jpg', '_edit.jpg'))
    if t > 0:
        a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
        b, note = waist_warp(a, t)
    else: b, note = None, 'off: ' + PR.get(f, {}).get('note', '')
    if b is None or note.startswith('skipped'):
        shutil.copyfile(src, dst); kind = 'untouched copy (no waist visible / correction off)'
    else:
        Image.fromarray((np.clip(b, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst, quality=95, subsampling=0, icc_profile=icc, exif=exif); kind = 'waist warp, re-saved q95 4:4:4'
    log.append(dict(output=os.path.basename(dst), source=f, grade="photographer's Lightroom edit kept as delivered (no re-grade)", reshape=note, file=kind, size=f'{im.size[0]}x{im.size[1]}'))
    print(f, note, flush=True)
with open(os.path.join(P, 'REPORTS', 'editing_breakdown.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(log[0])); w.writeheader(); w.writerows(log)
