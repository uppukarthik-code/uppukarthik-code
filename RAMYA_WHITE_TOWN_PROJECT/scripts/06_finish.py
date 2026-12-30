"""Phase 3 (Ramya, White Town): the photographer's finished Lightroom edits are used exactly as delivered - no re-grade, no reshaping,
no retouching. EDITED_PHOTOS/*_edit.jpg are byte-identical copies (verified by MD5); output sharpening happens only on resized exports."""
import os, sys, json, csv, shutil, hashlib
from PIL import Image
P = sys.argv[1]; SR = sys.argv[2]
SEL = json.load(open(os.path.join(P, 'ANALYSIS', 'selects.json'))); log = []
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
for f in SEL:
    src = os.path.join(SR, f); dst = os.path.join(P, 'EDITED_PHOTOS', f.replace('.jpg', '_edit.jpg')); shutil.copyfile(src, dst)
    assert md5(src) == md5(dst); im = Image.open(dst)
    log.append(dict(output=os.path.basename(dst), source=f, grade="photographer's Lightroom edit kept as delivered (no re-grade)", reshape='none',
                    file='byte-identical copy (MD5 verified)', md5=md5(dst), size=f'{im.size[0]}x{im.size[1]}'))
with open(os.path.join(P, 'REPORTS', 'editing_breakdown.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(log[0])); w.writeheader(); w.writerows(log)
print(len(log), 'copied + verified')
