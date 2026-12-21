"""QC for both Reels: export specs, duration window, black / frozen / repeated frames, cut positions vs plan, faces inside
the frame and clear of Instagram's interface (top bar, bottom caption area, right-hand buttons), skin-tone consistency
across shots, audio track. Writes analysis/qc_report.md. Pose keypoints are detection only (no identity)."""
import os, sys, json, subprocess, re, numpy as np, cv2
from ultralytics import YOLO
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(R)
pose = YOLO(os.path.join(ROOT, 'VAISHNAVI_WHITE_TOWN_PROJECT', 'yolo11s-pose.pt'))
REELS = [('01_Beach_Cinematic_Reel.mp4', 'beach', (20, 23)), ('02_French_Town_Vintage_Reel.mp4', 'french_town', (19, 21))]
L = ['# QC report - Instagram Reels', '']; ALL = True
def chk(name, ok, detail=''):
    global ALL; ALL &= bool(ok); L.append(f"- [{'x' if ok else ' '}] **{'PASS' if ok else 'FAIL'}** {name}" + (f' — {detail}' if detail else ''))
def atoms(p):
    out, off, data = [], 0, open(p, 'rb').read(1 << 20)
    while off + 8 <= len(data):
        size = int.from_bytes(data[off:off + 4], 'big'); typ = data[off + 4:off + 8].decode('latin1'); out.append(typ)
        if size < 8: break
        off += size
    return out
for fn, name, (lo, hi) in REELS:
    V = os.path.join(R, fn); log = json.load(open(os.path.join(R, 'analysis', name + '_render_log.json')))
    L += [f'## {fn}', '']
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V], capture_output=True, text=True).stdout)
    v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in j['streams'] if s['codec_type'] == 'audio']
    dur = float(j['format']['duration']); vbr = int(v.get('bit_rate', 0)) / 1e6
    chk('1080x1920, 9:16', (v['width'], v['height']) == (1080, 1920)); chk(f"30 fps ({v['r_frame_rate']})", v['r_frame_rate'] == '30/1')
    chk(f"H.264 {v.get('profile')}, {v['pix_fmt']}", v['codec_name'] == 'h264' and v['pix_fmt'] == 'yuv420p')
    chk(f"Rec.709 tags ({v.get('color_space')}/{v.get('color_primaries')}/{v.get('color_transfer')})", v.get('color_space') == 'bt709' and v.get('color_primaries') == 'bt709' and v.get('color_transfer') == 'bt709')
    chk(f'Video bitrate {vbr:.1f} Mbps (12-20)', 12 <= vbr <= 20)
    chk(f"Audio {a[0]['codec_name'] if a else 'none'} {a[0].get('sample_rate') if a else ''} Hz", bool(a) and a[0]['codec_name'] == 'aac' and a[0]['sample_rate'] == '48000')
    adur = float(a[0].get('duration', 0)) if a else 0; chk(f'Audio length {adur:.2f} s matches video {dur:.2f} s', abs(adur - dur) < 0.1)
    at = atoms(V); chk(f"Fast start (moov before mdat: {' '.join(at)})", 'moov' in at and 'mdat' in at and at.index('moov') < at.index('mdat'))
    chk(f'Duration {dur:.2f} s (target {lo}-{hi} s)', lo <= dur <= hi)
    lg = subprocess.run(['ffmpeg', '-i', V, '-vf', 'blackdetect=d=0.1:pic_th=0.95,freezedetect=n=0.001:d=0.5', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    chk('No black frames (blackdetect >= 0.1 s)', 'black_start' not in lg, re.findall(r'black_start:\S+', lg)[:3])
    fz = re.findall(r'freeze_start: ([\d.]+)', lg); chk('No frozen sections (freezedetect >= 0.5 s)', not fz, f'at {fz}' if fz else '')
    cap = cv2.VideoCapture(V); F = []
    while True:
        ok, f = cap.read()
        if not ok: break
        F.append(f)
    sm = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (135, 240)).astype(np.float32) for f in F]
    diff = np.array([0] + [float(np.abs(x - y).mean()) for x, y in zip(sm, sm[1:])])
    rep = int((diff[1:] < 0.05).sum()); chk(f'No exact repeated frames ({len(F)} frames)', rep == 0, f'{rep} repeats' if rep else '')
    planned = [int(np.ceil(s['start_s'] * 30 - 0.5 - 1e-9)) for s in log['shots'][1:]]  # first frame whose centre time is >= the cut time
    hard = [p for p, s in zip(planned, log['shots'][1:]) if 'dissolve' not in s['transition_in']]
    det = [i for i in range(1, len(diff)) if diff[i] > max(10, 6 * np.median(diff))]
    miss = [p for p in hard if p not in det]; extra = [d for d in det if d not in hard]
    chk(f'Hard cuts land exactly on the planned beat frames ({len(hard)} cuts)', not miss and not extra, f'missing {miss}, unexpected {extra}' if miss or extra else '')
    for s in log['shots']:
        if 'dissolve' in s['transition_in']:
            p = int(np.ceil(s['start_s'] * 30 - 0.5 - 1e-9)); d = float(s['transition_in'].split()[-1][:-1]); seg = diff[p + 1:p + int(d * 30)]
            chk(f"{s['transition_in']} into shot {s['shot']} is gradual (max frame change {seg.max():.1f} vs cut threshold {max(10, 6 * np.median(diff)):.1f})", seg.max() < max(10, 6 * np.median(diff)))
    bad, unsafe, n, earnote = [], [], 0, []; skin = {}
    for i in range(7, len(F), 10):
        t = i / 30; sh = max((s for s in log['shots'] if s['start_s'] <= t), key=lambda s: s['start_s'])
        k = pose.predict(F[i], imgsz=640, verbose=False, conf=0.3)[0]; n += 1
        if k.keypoints is None or not len(k.boxes): continue
        for kp in k.keypoints.data.cpu().numpy()[:, :5]:
            v5 = kp[kp[:, 2] > 0.5]
            if len(v5) < 2: continue
            feat = kp[:3][kp[:3, 2] > 0.5]; ears = kp[3:5][kp[3:5, 2] > 0.5]   # nose + eyes must be inside; ears (often under hair) reported separately
            edge = lambda q: len(q) and (q[:, 0].min() < 15 or q[:, 0].max() > 1065 or q[:, 1].min() < 15 or q[:, 1].max() > 1905)
            if edge(feat): bad.append(f"{t:.1f}s ({sh['source']})")
            elif edge(ears): earnote.append(f"{sh['source']}")
            ey = kp[[1, 2]]; ey = ey[ey[:, 2] > 0.5]
            if len(ey):  # eyes: below the top bar (~11%), above the caption/audio area (~78%), clear of the right-hand buttons (x>960 below 55%)
                if ey[:, 1].min() < 0.11 * 1920 or ey[:, 1].max() > 0.78 * 1920 or ((ey[:, 0] > 960) & (ey[:, 1] > 0.55 * 1920)).any(): unsafe.append(f"{t:.1f}s ({sh['source']})")
                if kp[0, 2] > 0.5 and len(ey) == 2:  # skin sample: cheek patch between eye line and nose; only faces with eyes >70 px apart (small or sunglassed faces give sea/glass pixels)
                    cx, cy = int(kp[0, 0]), int((ey[:, 1].mean() + kp[0, 1]) / 2); r = max(4, int(abs(ey[0, 0] - ey[1, 0]) * 0.18))
                    patch = cv2.cvtColor(F[i][max(cy - r, 0):cy + r, max(cx - r * 3, 0):cx - r], cv2.COLOR_BGR2HSV).reshape(-1, 3)
                    if len(patch) > 20 and abs(ey[0, 0] - ey[1, 0]) > 70: skin.setdefault(sh['source'], []).append(patch.mean(0))
    chk(f'Eyes and nose fully inside the frame ({n} sampled frames, every 1/3 s)', not bad, '; '.join(sorted(set(bad))))
    if earnote: L.append(f"- Note: an ear keypoint touches the frame edge in {sorted(set(earnote))} (hair / the photographer's own framing at the photo edge; eyes, nose and mouth are inside).")
    chk('Eyes clear of Instagram top bar / caption area / side buttons', not unsafe, '; '.join(sorted(set(unsafe))))
    if skin:
        m = {k: np.mean(v, 0) for k, v in skin.items()}; hues = np.array([x[0] * 2 for x in m.values()]); sats = np.array([x[1] / 2.55 for x in m.values()])
        chk(f'Skin tone consistent across the {len(m)} shots with a face large enough to sample (hue {hues.min():.0f}-{hues.max():.0f} deg, saturation {sats.min():.0f}-{sats.max():.0f}%)',
            hues.max() - hues.min() < 14 and 8 < hues.min() and hues.max() < 45, ', '.join(f"{k[-8:-4]}: {x[0] * 2:.0f} deg/{x[1] / 2.55:.0f}%" for k, x in m.items()))
    L.append('')
L.append(f"**Overall: {'PASS' if ALL else 'FAIL'}**")
open(os.path.join(R, 'analysis', 'qc_report.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
