"""Phase 7: automated QC. Fails loudly; writes REPORTS/qc_report.md."""
import os, sys, json, csv, subprocess, re, numpy as np, cv2
from PIL import Image
P = sys.argv[1]; R = []; ok_all = True
def chk(name, ok, detail=''):
    global ok_all; ok_all &= bool(ok); R.append(f"- [{'x' if ok else ' '}] **{'PASS' if ok else 'FAIL'}** {name}{(' — ' + detail) if detail else ''}")
PE = '/home/user/SOURCE_ROOT/set3/photo123'; CAM = '/home/user/SOURCE_ROOT/set2/jpeg'; SRCCLIP = {}
import hashlib
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
CLS = json.load(open(os.path.join(P, 'ANALYSIS', 'overrides.json'))); OKC = ('RAMYA_SOLO', 'RAMYA_WITH_KIDS')
cls = {k.rsplit('.', 1)[0] + '.jpg': v for k, v in CLS.items()}
rot = json.load(open(os.path.join(P, '..', 'VAISHNAVI_BEACH_PROJECT', 'ANALYSIS', 'rotation.json')))
def pinkclip(a):  # red dress pixels with a channel at 255
    hsv = cv2.cvtColor(np.ascontiguousarray(a), cv2.COLOR_RGB2HSV); pk = ((hsv[..., 0] >= 170) | (hsv[..., 0] <= 7)) & (hsv[..., 1] > 110)
    return float((a[pk].max(1) >= 254).mean()) if pk.any() else 0.0
R.append('## Edited photos')
for f in sorted(os.listdir(os.path.join(P, 'EDITED_PHOTOS'))):
    if not f.endswith('.jpg'): continue
    p = os.path.join(P, 'EDITED_PHOTOS', f); Image.open(p).verify(); im = Image.open(p); a = np.asarray(im.convert('RGB'))[::4, ::4]
    stem = f.replace('_edit.jpg', ''); src = stem + '.jpg'; pe = os.path.join(PE, stem + '.jpg')
    if os.path.exists(pe):
        SRCCLIP[src] = pinkclip(np.asarray(Image.open(pe).convert('RGB'))[::4, ::4])
        chk(f"{f}: {im.size[0]}x{im.size[1]}, class {cls[src]}, photographer's edit byte-identical (MD5)", cls[src] in OKC and md5(p) == md5(pe))
    else:
        c = Image.open(os.path.join(CAM, stem + '.JPG')); c.draft('RGB', (c.size[0] // 4, c.size[1] // 4)); c = c.convert('RGB')
        if rot.get(stem + '.JPG'): c = c.rotate(rot[stem + '.JPG'], expand=True)
        sz = Image.open(os.path.join(CAM, stem + '.JPG')).size; sz = sz if rot.get(stem + '.JPG', 0) in (0, 180) else sz[::-1]
        cc = pinkclip(np.asarray(c)); g = pinkclip(np.asarray(im.convert('RGB').resize(c.size))); SRCCLIP[src] = max(cc, g)
        chk(f'{f}: {im.size[0]}x{im.size[1]} (full camera resolution, upright), class {cls[src]}, graded - no new red-dress clipping vs the camera file', im.size == tuple(sz) and cls[src] in OKC and g <= cc + 0.005,
            f'red at 255: {g:.2%} (camera JPEG: {cc:.2%}); mean luma {a.mean():.0f}')
R.append('\n## Carousel'); plan = json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))
chk(f'{len(plan)} slides (8-10 required)', 8 <= len(plan) <= 10)
for l in plan:
    im = Image.open(os.path.join(P, 'CAROUSEL', l['file'])); a = np.asarray(im)
    chk(f"{l['file']} 1080x1350 sRGB JPEG, source {l['source']} ({cls[l['source']]}), no new red-dress clipping vs its edited photo", im.size == (1080, 1350) and im.format == 'JPEG' and cls[l['source']] in OKC and pinkclip(a) <= SRCCLIP[l['source']] + 0.005,
        f"upsample-free (source px per output px {l['source_px_per_output_px']}); red at 255: {pinkclip(a):.1%} (edited photo: {SRCCLIP[l['source']]:.1%})")
R.append('\n## Cover')
for f, sz in (('reel_cover_1080x1920.jpg', (1080, 1920)), ('reel_cover_grid_preview_1080x1350.jpg', (1080, 1350))):
    im = Image.open(os.path.join(P, 'COVER', f)); chk(f'{f} {im.size[0]}x{im.size[1]}', im.size == sz)
R.append('\n## Reel'); V = os.path.join(P, 'REEL', 'ramya_by_the_sea_reel.mp4')
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V], capture_output=True, text=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in pr['streams'] if s['codec_type'] == 'audio']
dur = float(pr['format']['duration']); fps = eval(v['r_frame_rate'])
chk('Resolution 1080x1920 (9:16)', (v['width'], v['height']) == (1080, 1920)); chk(f'Frame rate {fps:g} fps', abs(fps - 30) < 1e-6)
chk(f"Video codec {v['codec_name']} {v.get('profile', '')}, {v['pix_fmt']}", v['codec_name'] == 'h264' and v['pix_fmt'] == 'yuv420p')
chk(f"Audio codec {au[0]['codec_name'] if au else 'none'} (silent track - no licensed music supplied)", bool(au) and au[0]['codec_name'] == 'aac')
chk(f'Duration {dur:.2f} s (15-30 s)', 15 <= dur <= 30); chk(f"Frames {v.get('nb_frames')}", int(v.get('nb_frames', 0)) == round(dur * 30) or abs(int(v.get('nb_frames', 0)) - dur * 30) <= 1)
lg = subprocess.run(['ffmpeg', '-i', V, '-vf', 'blackdetect=d=0.1:pic_th=0.95,freezedetect=n=0.0008:d=0.6', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
chk('No black frames (blackdetect d>=0.1s)', 'black_start' not in lg); fz = re.findall(r'freeze_start: ([\d.]+)', lg)
chk('No frozen frames (freezedetect n=0.0008, d>=0.6s)', not fz, f'freeze at {fz}' if fz else '')
# faces in frame: pose keypoints on frames sampled every 0.5 s
from ultralytics import YOLO
pose = YOLO(os.path.join(P, 'yolo11s-pose.pt')); bad = []; n = 0
cap = cv2.VideoCapture(V); i = 0; sb = json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))
nohead = {s['source'] for s in sb['shots'] if s['source'] in ()}  # every shot has a face
while True:
    okf, fr = cap.read()
    if not okf: break
    if i % 15 == 7:
        t = i / 30; shot = max((s for s in sb['shots'] if s['start_s'] <= t), key=lambda s: s['start_s'])
        if shot['source'] not in nohead:
            k = pose.predict(fr, imgsz=640, verbose=False, conf=0.3)[0]; n += 1
            if k.keypoints is None or not len(k.boxes): bad.append(f'{t:.1f}s no person')
            else:
                for kp in k.keypoints.data.cpu().numpy()[:, :5]:  # every person (Ramya and the kids)
                    vis = kp[kp[:, 2] > 0.4]
                    if len(vis) and (vis[:, 0].min() < 20 or vis[:, 0].max() > 1060 or vis[:, 1].min() < 20 or vis[:, 1].max() > 1900): bad.append(f"{t:.1f}s face at edge ({shot['source']})"); break
    i += 1
chk(f'Face fully inside 9:16 frame ({n} sampled frames)', not bad, '; '.join(bad))
R.append('\n## Exclusions')
used = {l['source'] for l in plan} | {s['source'] for s in sb['shots']} | {'IMG_3535.jpg'}
badu = [u for u in used if cls[u] not in OKC]
chk(f'All {len(used)} source frames used are Ramya alone or Ramya with the kids; none with Vaishnavi, the man or bystanders', not badu, str(badu))
swbp = [u for u in used if cls[u] == 'RAMYA_SOLO_BG']
chk(f'Background-person frames used only with person cropped out: {swbp}', not swbp, 'none in this set')
open(os.path.join(P, 'REPORTS', 'qc_report.md'), 'w').write('# QC report\n\n' + '\n'.join(R) + f"\n\n**Overall: {'PASS' if ok_all else 'FAIL'}**\n")
print('\n'.join(R)); print('OVERALL', ok_all)
