"""Phase 0 (beach, photographer edits): source manifest. Read-only on SOURCE_ROOT. Thumbnails are upright (EXIF orientation applied)."""
import os, sys, csv, hashlib
from PIL import Image
SR = sys.argv[1]; P = sys.argv[2]; rows = []
for f in sorted(os.listdir(SR)):
    p = os.path.join(SR, f); im = Image.open(p); ex = im.getexif(); sub = ex.get_ifd(0x8769)
    rows.append(dict(filename=f, bytes=os.path.getsize(p), md5=hashlib.md5(open(p, 'rb').read()).hexdigest(), width=im.size[0], height=im.size[1],
        camera=f"{ex.get(271,'')} {ex.get(272,'')}".strip(), orientation_tag=ex.get(274), software=ex.get(305, ''), capture_time=sub.get(36867, ex.get(306, '')),
        exposure_s=float(sub.get(33434, 0) or 0), f_number=float(sub.get(33437, 0) or 0), iso=sub.get(34855), focal_mm=float(sub.get(37386, 0) or 0), lens=sub.get(42036, '')))
with open(os.path.join(P, 'REPORTS', 'source_manifest.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections; print(len(rows), collections.Counter((r['camera'], r['lens'], r['software']) for r in rows), rows[0]['capture_time'], rows[-1]['capture_time'])
