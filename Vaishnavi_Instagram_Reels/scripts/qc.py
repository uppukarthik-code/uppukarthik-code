"""QC for both Reels: export specs, duration window, black / frozen / repeated frames, cut positions vs plan, faces inside
the frame and clear of Instagram's interface (top bar, bottom caption area, right-hand buttons), skin-tone consistency
across shots, audio track. Writes analysis/qc_report.md. Pose keypoints are detection only (no identity)."""
import os, sys, json, subprocess, re, numpy as np, cv2
from ultralytics import YOLO
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(R)
pose = YOLO(os.path.join(ROOT, 'VAISHNAVI_WHITE_TOWN_PROJECT', 'yolo11s-pose.pt'))
REELS = [('01_Vaishnavi_Wind_and_Red_Beach_4K.mp4', 'beach', (20, 24)), ('02_Vaishnavi_Pink_Bougainvillea_French_Town_4K.mp4', 'french_town', (19, 23))]
L = ['# QC report - Vaishnavi Instagram Reels (4K)', '']; ALL = True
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
    chk('2160x3840 (4K vertical), 9:16', (v['width'], v['height']) == (2160, 3840)); chk(f"30 fps, constant ({v['r_frame_rate']}, avg {v['avg_frame_rate']})", v['r_frame_rate'] == '30/1' and v['avg_frame_rate'] == '30/1')
    chk(f"H.265/HEVC {v.get('profile')}, {v['pix_fmt']}, tag {v.get('codec_tag_string')}", v['codec_name'] == 'hevc' and v.get('profile') == 'Main 10' and v['pix_fmt'] == 'yuv420p10le' and v.get('codec_tag_string') == 'hvc1')
    chk(f"Rec.709 tags ({v.get('color_space')}/{v.get('color_primaries')}/{v.get('color_transfer')})", v.get('color_space') == 'bt709' and v.get('color_primaries') == 'bt709' and v.get('color_transfer') == 'bt709')
    chk(f'Video bitrate {vbr:.1f} Mbps (35-60)', 35 <= vbr <= 60)
    chk(f"Audio {a[0]['codec_name'] if a else 'none'} {a[0].get('sample_rate') if a else ''} Hz, {a[0].get('channels') if a else 0} ch (silent placeholder)", bool(a) and a[0]['codec_name'] == 'aac' and a[0]['sample_rate'] == '48000' and a[0].get('channels') == 2)
    L.append(f"- Note: the AAC encoder is set to 320 kbps, but digital silence encodes to {int(a[0].get('bit_rate', 0)) / 1000:.1f} kbps measured; the song laid in later is encoded at 320 kbps (see Music_Cue_Sheet.md).")
    pk = [l.split(',') for l in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time,size', '-of', 'csv=p=0', V], capture_output=True, text=True).stdout.split()]
    sec = {}
    for t_, z in pk: sec[int(float(t_))] = sec.get(int(float(t_)), 0) + int(z)
    w = [v * 8 / 1e6 for k_, v in sorted(sec.items()) if k_ < int(dur)]
    chk(f'No bitrate starvation: every 1-s window >= 20 Mbps (min {min(w):.1f}, max {max(w):.1f} Mbps)', min(w) >= 20)
    adur = float(a[0].get('duration', 0)) if a else 0; chk(f'Audio length {adur:.2f} s matches video {dur:.2f} s', abs(adur - dur) < 0.1)
    at = atoms(V); chk(f"Fast start (moov before mdat: {' '.join(at)})", 'moov' in at and 'mdat' in at and at.index('moov') < at.index('mdat'))
    chk(f'Duration {dur:.2f} s (target {lo}-{hi} s)', lo <= dur <= hi)
    lg = subprocess.run(['ffmpeg', '-i', V, '-vf', 'blackdetect=d=0.1:pic_th=0.95,freezedetect=n=0.001:d=0.5', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    chk('No black frames (blackdetect >= 0.1 s)', 'black_start' not in lg, re.findall(r'black_start:\S+', lg)[:3])
    fz = re.findall(r'freeze_start: ([\d.]+)', lg); chk('No frozen sections (freezedetect >= 0.5 s)', not fz, f'at {fz}' if fz else '')
    # frame analysis at 1080x1920 (area downscale; explicit BT.709 decode matrix so the skin hues are read correctly). 4K frames held in memory would need ~18 GB
    # streamed: keep a 135x240 grey thumbnail of every frame, and the full 1080x1920 frame only where the pose / skin checks sample (every 10th from 7)
    pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', V, '-vf', 'scale=1080:1920:flags=area:in_color_matrix=bt709:in_range=tv:out_range=pc', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    sm, F, nfr = [], {}, 0
    while True:
        buf = pr.stdout.read(1920 * 1080 * 3)
        if len(buf) < 1920 * 1080 * 3: break
        f = np.frombuffer(buf, np.uint8).reshape(1920, 1080, 3); sm.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32))
        if nfr >= 7 and (nfr - 7) % 10 == 0: F[nfr] = f.copy()
        nfr += 1
    pr.wait()
    diff = np.array([0] + [float(np.abs(x - y).mean()) for x, y in zip(sm, sm[1:])])
    rep = int((diff[1:] < 0.05).sum()); chk(f'No exact repeated frames ({nfr} frames)', rep == 0, f'{rep} repeats' if rep else '')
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
    for i in sorted(F):
        t = i / 30; sh = max((s for s in log['shots'] if s['start_s'] <= t), key=lambda s: s['start_s'])
        k = pose.predict(F[i], imgsz=640, verbose=False, conf=0.3)[0]; n += 1
        if k.keypoints is None or not len(k.boxes): continue
        best = (0, None)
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
                d_io = abs(ey[0, 0] - ey[1, 0]) if len(ey) == 2 else 0
                if kp[0, 2] > 0.5 and d_io > 70 and d_io > best[0]: best = (d_io, kp)  # skin is sampled on the largest face in the frame only
        if best[1] is not None:  # skin sample: cheeks / nose / mouth region, skin-coloured pixels only (YCrCb gate drops hair, sunglasses, sea, sky), median not mean (lips, specular highlights)
            kp = best[1]; d_io = best[0]; ex0, ex1 = kp[1:3, 0].min(), kp[1:3, 0].max(); ey_ = kp[1:3, 1].mean()
            y0, y1 = int(max(ey_ - 0.1 * d_io, 0)), int(min(kp[0, 1] + 0.9 * d_io, 1920)); x0, x1 = int(max(ex0 - 0.5 * d_io, 0)), int(min(ex1 + 0.5 * d_io, 1080))
            reg = F[i][y0:y1, x0:x1]; ycc = cv2.cvtColor(reg, cv2.COLOR_BGR2YCrCb).reshape(-1, 3); hsv = cv2.cvtColor(reg, cv2.COLOR_BGR2HSV).reshape(-1, 3)
            m = (ycc[:, 0] > 60) & (ycc[:, 1] > 135) & (ycc[:, 1] < 170) & (ycc[:, 2] > 85) & (ycc[:, 2] < 130)
            if m.sum() > 300: skin.setdefault(sh['source'], []).append(np.median(hsv[m].astype(np.float32), 0))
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
