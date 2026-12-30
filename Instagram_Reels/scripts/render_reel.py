"""Reel renderer: builds a 1080x1920 30 fps H.264 Reel from the full-resolution edited stills, driven by a JSON config.
Movement = sub-pixel affine camera moves (push / pull / pan / tilt) with sine easing. A shot's 'speed' scales how far the
camera travels in its duration (0.8 = the move runs at 80% pace: the stills equivalent of slow motion; nothing is interpolated).
Grade per scripts/grade.py on the pre-scaled source; vignette, grain and (optional) film flicker / gate weave per output frame.
Usage: python3 render_reel.py config.json"""
import os, sys, json, subprocess, importlib.util, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from grade import grade
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(R)
C = json.load(open(sys.argv[1])); FPS = 30; OW, OH = 1080, 1920; BEAT = 60 / C['bpm_grid']
proj = os.path.join(ROOT, C['project'])
spec = importlib.util.spec_from_file_location('crops_' + C['name'], os.path.join(proj, 'scripts', 'crops.py')); cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
G = C['grade']; rng = np.random.default_rng(C.get('seed', 3))
def ease(t): return 0.5 - 0.5 * np.cos(np.pi * np.clip(t, 0, 1))
shots = []; t = 0.0
for i, s in enumerate(C['shots']):
    d = s['beats'] * BEAT; shots.append(dict(s, i=i + 1, start=t, dur=d)); t += d
TOTAL = t; NF = int(round(TOTAL * FPS))
# ---- per-shot preparation: crop region, pre-scale, grade, exposure trim -------------------------------------------
def subject_luma(img, f, W, H, sc):
    b, face = cm.subject(f, W, H); x, y, w, h = face if face else (b[0], b[1], b[2] - b[0], (b[3] - b[1]) * 0.3)
    x0, y0 = int(max(x * sc, 0)), int(max(y * sc, 0)); c = img[y0:y0 + max(int(h * sc), 2), x0:x0 + max(int(w * sc), 2)]
    return float((0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]).mean())
prep = {}
for s in shots:
    im = Image.open(os.path.join(proj, 'EDITED_PHOTOS', s['source'].replace('.jpg', '_edit.jpg'))); W, H = im.size
    box = cm.crop_box(s['source'], W, H, OW / OH, s['crop']); mv = s['move']; sp = s.get('speed', 1.0)
    s0, s1 = mv['s']; s1 = s0 + (s1 - s0) * sp; s['s_eff'] = (s0, s1)
    s['dx_eff'] = [v * sp for v in mv.get('dx', (0, 0))]; s['dy_eff'] = [v * sp for v in mv.get('dy', (0, 0))]
    k = min((OW * 1.5) / (box[2] * min(s0, s1)), 1.0)
    src = np.asarray(im.convert('RGB').resize((int(W * k), int(H * k)), Image.LANCZOS)).astype(np.float32) / 255
    base = grade(src, G); s['_luma0'] = subject_luma(base, s['source'], W, H, k)
    prep[s['i']] = (src, [v * k for v in box], (W, H, k))
lum = np.array([s['_luma0'] for s in shots]); target = float(np.median(lum))
for s in shots:  # shot-specific correction: pull the subject exposure halfway toward the reel median (max +-0.2 EV)
    trim = s.get('trim_ev', float(np.clip(0.5 * 2.2 * np.log2(target / max(s['_luma0'], 1e-3)), -0.2, 0.2)))  # sRGB luma ratio -> approx. EV
    s['trim_ev'] = round(trim, 3); src, box, _ = prep[s['i']]
    prep[s['i']] = (grade(src, G, trim) * 255, box, _)
# ---- per-frame rendering ------------------------------------------------------------------------------------------
yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32); r = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2) / np.sqrt(2)
VIG = (1 + C['vignette'] / 100 * 1.2 * r ** 2.2)[..., None].astype(np.float32)
weave = np.zeros(2, np.float32)
def render(s, tt, hold_from=None):
    src, (bx, by, bw, bh), _ = prep[s['i']]
    tl = min(tt, hold_from) if hold_from else tt
    u = ease((tl - s['start']) / (s['dur'] - (s['start'] + s['dur'] - hold_from if hold_from else 0)))
    sc = s['s_eff'][0] + (s['s_eff'][1] - s['s_eff'][0]) * u
    dx = np.interp(u, [0, 1], s['dx_eff']) * bw; dy = np.interp(u, [0, 1], s['dy_eff']) * bh
    cw, ch = bw * sc, bh * sc; cx, cy = bx + bw / 2 + dx, by + bh / 2 + dy; Hs, Ws = src.shape[:2]
    cw = min(cw, Ws); ch = cw * OH / OW
    if ch > Hs: ch = Hs; cw = ch * OW / OH
    x0 = min(max(cx - cw / 2, 0), Ws - cw); y0 = min(max(cy - ch / 2, 0), Hs - ch); z = OW / cw
    M = np.array([[z, 0, -x0 * z + weave[0]], [0, z, -y0 * z + weave[1]]], np.float32)
    return cv2.warpAffine(src, M, (OW, OH), flags=cv2.INTER_AREA if z < 0.5 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
title = None
if C.get('title'):
    T = C['title']; L = Image.new('L', (OW, OH), 0); d = ImageDraw.Draw(L); fn = ImageFont.truetype(T['font'], T['size'])
    w = d.textlength(T['text'], font=fn); d.text(((OW - w) / 2, OH * T['y']), T['text'], font=fn, fill=255)
    title = np.asarray(L).astype(np.float32)[..., None] / 255; tshadow = cv2.GaussianBlur(title, (0, 0), 5)[..., None]; tcol = np.array(T['colour'], np.float32)
out = os.path.join(R, C['output'])
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
       '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000', '-shortest',
       '-c:v', 'libx264', '-preset', 'slow', '-tune', 'grain', '-b:v', '16M', '-maxrate', '20M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS),
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
       '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{NF / FPS:.3f}', out]
ff = subprocess.Popen(cmd, stdin=subprocess.PIPE); FL = C.get('film', {}); flick = 0.0
gs = C['grain']['size']; gsig = C['grain']['sigma']
for n in range(NF):
    tt = (n + 0.5) / FPS; cur = max(i for i, s in enumerate(shots) if s['start'] <= tt); s = shots[cur]
    if FL.get('gate_weave'): weave = 0.85 * weave + rng.normal(0, FL['gate_weave'], 2).astype(np.float32)
    hold = (TOTAL - C['end']['hold_s']) if (cur == len(shots) - 1 and C['end'].get('hold_s')) else None
    fr = render(s, tt, hold)
    tr = s.get('transition', 'cut')
    if tr.startswith('dissolve') or tr.startswith('film dissolve'):
        dd = float(tr.split()[-1][:-1]); a = (tt - s['start']) / dd
        if a < 1:
            prev = shots[cur - 1]; fr = render(prev, tt) * (1 - ease(a)) + fr * ease(a)
            if tr.startswith('film dissolve'): fr = fr * (1 + 0.06 * np.sin(np.pi * a)) + np.array([3, 1.5, 0], np.float32) * np.sin(np.pi * a)  # optical-printer bloom at the crossover
    fr = fr * VIG
    if FL.get('flicker'): flick = 0.7 * flick + rng.normal(0, FL['flicker']); fr = fr * (1 + flick)
    if title is not None and cur == len(shots) - 1:
        a = np.clip((tt - (TOTAL - C['title']['in_s'])) / 0.8, 0, 1) * C['title']['opacity']
        if a > 0: fr = fr * (1 - tshadow * 0.6 * a); fr = fr * (1 - title * a) + tcol * title * a
    if C['end'].get('fade_s'):
        a = np.clip((tt - (TOTAL - C['end']['fade_s'])) / C['end']['fade_s'], 0, 1)
        if a > 0: fr = fr * (1 - (1 - C['end']['fade_to']) * ease(a))
    g = rng.standard_normal((OH // gs + 1, OW // gs + 1)).astype(np.float32)
    g = cv2.resize(g, (OW + gs, OH + gs), interpolation=cv2.INTER_LINEAR)[:OH, :OW]
    Yf = fr.mean(2, keepdims=True) / 255; fr = fr + g[..., None] * gsig * (0.35 + 2.6 * Yf * (1 - Yf))
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    if n % 150 == 0: print('frame', n, '/', NF, flush=True)
ff.stdin.close(); ff.wait()
log = dict(name=C['name'], output=C['output'], total_s=round(TOTAL, 3), frames=NF, reel_median_subject_luma=round(target, 3),
           shots=[dict(shot=s['i'], source=s['source'], start_s=round(s['start'], 3), dur_s=round(s['dur'], 3), beats=s['beats'], cut_on_beat=int(round(s['start'] / BEAT)) + 1,
                       speed=s.get('speed', 1.0), scale=f"{s['s_eff'][0]:.3f}->{s['s_eff'][1]:.3f}", transition_in=s.get('transition', 'cut'), trim_ev=s['trim_ev'],
                       subject_luma_before_trim=round(s['_luma0'], 3), purpose=s['purpose']) for s in shots])
json.dump(log, open(os.path.join(R, 'analysis', C['name'] + '_render_log.json'), 'w'), indent=1)
print('done', NF, 'frames', round(TOTAL, 2), 's ->', out)
