"""Phase 1: analysis of the two source Reels (read-only) and the still photographs they were built from.
Per source video: stream specs, shot boundaries (frame-difference scene detection), per-shot exposure / sharpness / motion,
contact sheets (one frame per shot + one frame every 0.5 s). Per still: full-res sharpness of the subject region, exposure, clipping."""
import os, sys, json, subprocess, importlib.util, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(R)
SRC = {'beach': ('VAISHNAVI_BEACH_PRO_PROJECT', 'REEL/vaishnavi_by_the_sea_reel_photographer_edit.mp4'),
       'french_town': ('VAISHNAVI_WHITE_TOWN_PROJECT', 'REEL/vaishnavi_white_town_reel.mp4')}
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
def probe(p):
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)
    v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in j['streams'] if s['codec_type'] == 'audio']
    vol = subprocess.run(['ffmpeg', '-i', p, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mx = [l.split(':')[-1].strip() for l in vol.splitlines() if 'max_volume' in l]
    return dict(width=v['width'], height=v['height'], fps=eval(v['r_frame_rate']), codec=v['codec_name'], pix_fmt=v['pix_fmt'], frames=int(v['nb_frames']),
                duration=float(j['format']['duration']), bitrate_mbps=round(int(j['format']['bit_rate']) / 1e6, 1),
                audio=(f"{a[0]['codec_name']} {a[0]['sample_rate']} Hz, max volume {mx[0] if mx else '?'}" if a else 'none'))
def sheet(ims, labels, cols, path, cw=216, ch=384, title=''):
    rows = (len(ims) + cols - 1) // cols; S = Image.new('RGB', (cols * (cw + 6) + 6, rows * (ch + 26) + 36), (20, 20, 20)); d = ImageDraw.Draw(S)
    d.text((8, 8), title, fill=(255, 255, 255), font=FONT)
    for i, (im, lb) in enumerate(zip(ims, labels)):
        x, y = 6 + (i % cols) * (cw + 6), 36 + (i // cols) * (ch + 26); S.paste(Image.fromarray(im).resize((cw, ch)), (x, y)); d.text((x, y + ch + 4), lb, fill=(255, 220, 120), font=FONT)
    S.save(path, quality=88)
report = {}
for key, (proj, rel) in SRC.items():
    V = os.path.join(ROOT, proj, rel); info = probe(V)
    cap = cv2.VideoCapture(V); frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        frames.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    small = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), (135, 240)).astype(np.float32) for f in frames]
    diff = np.array([0] + [float(np.abs(a - b).mean()) for a, b in zip(small, small[1:])])
    med = np.median(diff); cuts = [0] + [i for i in range(1, len(diff)) if diff[i] > max(12, 8 * med)]
    dup = int(sum(d < 0.02 for d in diff[1:]))  # exact repeats (none expected: grain + motion)
    sb = json.load(open(os.path.join(ROOT, proj, 'REPORTS', 'reel_storyboard.json')))['shots']
    shots = []
    for k, a in enumerate(cuts):
        b = cuts[k + 1] if k + 1 < len(cuts) else len(frames); mid = frames[(a + b) // 2]; g = cv2.cvtColor(mid, cv2.COLOR_RGB2GRAY)
        t = a / info['fps']; src = max((s for s in sb if s['start_s'] <= t + 0.05), key=lambda s: s['start_s'])
        shots.append(dict(index=k + 1, start_s=round(t, 2), dur_s=round((b - a) / info['fps'], 2), source_still=src['source'], purpose=src['purpose'],
                          mean_luma=round(float(g.mean()), 1), sharpness_lapvar=round(float(cv2.Laplacian(g, cv2.CV_64F).var()), 1),
                          motion_px_per_frame=round(float(np.mean(diff[a + 1:b])) if b - a > 1 else 0, 2)))
    os.makedirs(os.path.join(R, 'Contact_Sheets'), exist_ok=True)
    sheet([frames[min(int((s['start_s'] + s['dur_s'] / 2) * info['fps']), len(frames) - 1)] for s in shots], [f"{s['index']} {s['source_still'][:-4]}" for s in shots], 8,
          os.path.join(R, 'Contact_Sheets', f'source_{key}_shots.jpg'), title=f'SOURCE {key}: one frame per detected shot ({len(shots)} shots)')
    idx = list(range(7, len(frames), 15))
    sheet([frames[i] for i in idx], [f'{i / info["fps"]:.1f}s' for i in idx], 10, os.path.join(R, 'Contact_Sheets', f'source_{key}_every_0.5s.jpg'), cw=162, ch=288,
          title=f'SOURCE {key}: every 0.5 s ({len(frames)} frames analysed)')
    # stills behind the video (full resolution)
    spec = importlib.util.spec_from_file_location(f'crops_{key}', os.path.join(ROOT, proj, 'scripts', 'crops.py')); cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
    stills = {}
    for f in sorted(os.listdir(os.path.join(ROOT, proj, 'EDITED_PHOTOS'))):
        if not f.endswith('_edit.jpg'): continue
        im = Image.open(os.path.join(ROOT, proj, 'EDITED_PHOTOS', f)); W, H = im.size; a = np.asarray(im.convert('L'))
        src = f.replace('_edit', ''); b, face = cm.subject(src, W, H)
        fr = face or [b[0], b[1], b[2] - b[0], (b[3] - b[1]) * 0.25]; x, y, w, h = [int(max(v, 0)) for v in fr]
        crop = a[y:y + h, x:x + w]
        stills[src] = dict(size=f'{W}x{H}', face_found=bool(face), subject_sharp=round(float(cv2.Laplacian(cv2.resize(crop, (256, 256)), cv2.CV_64F).var()), 1) if crop.size else None,
                           mean_luma=round(float(a.mean()), 1), clip_hi_pct=round(float((a >= 254).mean() * 100), 2), clip_lo_pct=round(float((a <= 2).mean() * 100), 2))
    report[key] = dict(video=f'{proj}/{rel}', specs=info, detected_shots=len(shots), exact_repeated_frames=dup, shots=shots, stills=stills)
    print(key, info, len(shots), 'shots')
json.dump(report, open(os.path.join(R, 'analysis', 'source_analysis.json'), 'w'), indent=1)
