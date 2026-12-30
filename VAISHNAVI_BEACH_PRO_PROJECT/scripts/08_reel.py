"""Phase 5: cinematic 9:16 Reel (1080x1920, 30 fps, H.264 + AAC) from the edited stills.
No licensed track was provided -> cuts sit on a documented 96 BPM grid (beat = 0.625 s) so music can be laid in later;
the file carries a silent AAC track for platform compatibility. Movement: restrained push/pull/pan with sine easing,
sub-pixel (affine) so slow moves don't jitter. Transitions: hard/match cuts, two short dissolves."""
import os, sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from crops import crop_box
P = sys.argv[1]; FPS = 30; OW, OH = 1080, 1920; BPM = 96; BEAT = 60 / BPM
# shot: source, beats, crop spec (9:16 base box), move (s0->s1 scale of base box, pan dx/dy in box fractions), transition IN, purpose
SB = [
 ('IMG_2866.jpg', 3, {'mode': 'portrait', 'zoom': 0.80, 'face_y': 0.32}, dict(s=(1.00, 0.93)), 'open', 'Hook - laughing in the surf (her pick)'),
 ('IMG_2966.jpg', 2, {'mode': 'portrait', 'zoom': 0.75, 'face_y': 0.32}, dict(s=(0.96, 0.94), dx=(0.01, -0.01)), 'cut', 'Wind through her curls, eyes closed'),
 ('IMG_2845.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.26}, dict(s=(1.0, 0.95)), 'cut', 'The boats - sunglasses, hand in her hair'),
 ('IMG_2790.jpg', 3, {'mode': 'full', 'foot_bias': 0.55}, dict(s=(0.92, 1.0)), 'cut', 'Establishing - leaning on the painted fishing boat, gentle pull-out'),
 ('IMG_2834.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.28}, dict(s=(1.0, 0.95)), 'cut', 'Seated on the hull, direct smile'),
 ('IMG_2913.jpg', 3, {'mode': 'manual', 'box': [0.22, 0.25, 0.5625]}, dict(s=(1.0, 1.07), dy=(-0.01, 0.065)), 'cut', 'Walking away, looking back - tilt down to her sandals left on the sand'),
 ('IMG_2857.jpg', 3, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.95, 0.95), dx=(-0.03, 0.03)), 'cut', 'Looking back, sandals in hand (her pick), lateral drift'),
 ('IMG_2989.jpg', 2, {'mode': 'full', 'foot_bias': 0.45}, dict(s=(0.96, 0.96), dx=(0.02, -0.02)), 'cut', 'Standing in the surf, looking out to sea (her pick)'),
 ('IMG_3139.jpg', 2, {'mode': 'full', 'foot_bias': 0.45}, dict(s=(1.0, 0.94)), 'cut', 'A kick through the waves, spray flying (her pick)'),
 ('IMG_3181.jpg', 2, {'mode': 'full', 'foot_bias': 0.55}, dict(s=(0.97, 0.97), dy=(0.01, -0.01)), 'match cut', 'Match: movement continues - striding out of the surf'),
 ('IMG_3167.jpg', 3, {'mode': 'full', 'foot_bias': 0.45}, dict(s=(1.0, 0.93)), 'cut', 'Twirling at the water line, arms out (her pick)'),
 ('IMG_3127.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.30}, dict(s=(1.0, 0.95)), 'cut', 'Reaching toward the camera'),
 ('IMG_3031.jpg', 3, {'mode': 'full', 'foot_bias': 0.5}, dict(s=(1.0, 1.0), dy=(-0.04, 0.02)), 'cut', 'Breath - alone on the dune grass, sky and space'),
 ('IMG_2956.jpg', 3, {'mode': 'manual', 'box': [0.17, 0.0, 0.375]}, dict(s=(1.0, 0.94)), 'dissolve 0.40s', 'Seated, looking out to sea (her pick)'),
 ('IMG_3270.jpg', 3, {'mode': 'portrait', 'zoom': 0.75, 'face_y': 0.38}, dict(s=(1.0, 0.90)), 'cut', 'Climax - closest, warmest smile, longest push'),
 ('IMG_2888.jpg', 6, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.90, 0.97)), 'dissolve 0.60s', 'Closing - profile to the sea (her pick); small BY THE SEA title'),
]
def ease(t): return 0.5 - 0.5 * np.cos(np.pi * np.clip(t, 0, 1))
shots = []; t = 0.0
for i, (f, beats, spec, mv, tr, why) in enumerate(SB):
    d = beats * BEAT; shots.append(dict(i=i + 1, f=f, start=t, dur=d, spec=spec, mv=mv, tr=tr, why=why, beats=beats)); t += d
TOTAL = t; NF = int(round(TOTAL * FPS))
cache = {}
def prep(sh):
    f = sh['f']
    if f in cache: return cache[f]
    im = Image.open(os.path.join(P, 'EDITED_PHOTOS', f.replace('.jpg', '_edit.jpg'))); W, H = im.size
    box = crop_box(f, W, H, OW / OH, sh['spec'])
    k = (OW * 1.6) / (box[2] * min(sh['mv']['s']))  # pre-scale so the tightest framing is still ~1.6x oversampled
    k = min(k, 1.0); src = np.asarray(im.resize((int(W * k), int(H * k)), Image.LANCZOS)).astype(np.float32)
    cache[f] = (src, [v * k for v in box]); return cache[f]
def render(sh, tt):
    src, (bx, by, bw, bh) = prep(sh); u = ease((tt - sh['start']) / sh['dur'])
    s0, s1 = sh['mv']['s']; s = s0 + (s1 - s0) * u
    dx = np.interp(u, [0, 1], sh['mv'].get('dx', (0, 0))) * bw; dy = np.interp(u, [0, 1], sh['mv'].get('dy', (0, 0))) * bh
    cw, ch = bw * s, bh * s; cx, cy = bx + bw / 2 + dx, by + bh / 2 + dy
    Hs, Ws = src.shape[:2]; cw = min(cw, Ws); ch = cw * OH / OW
    if ch > Hs: ch = Hs; cw = ch * OW / OH
    x0 = min(max(cx - cw / 2, 0), Ws - cw); y0 = min(max(cy - ch / 2, 0), Hs - ch)
    sc = OW / cw; M = np.array([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]], np.float32)
    return cv2.warpAffine(src, M, (OW, OH), flags=cv2.INTER_AREA if sc < 0.5 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
FONT = ImageFont.truetype('/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Regular.otf', 38)
def title_layer():
    L = Image.new('L', (OW, OH), 0); d = ImageDraw.Draw(L); txt = ' '.join('BY THE SEA')
    w = d.textlength(txt, font=FONT); d.text(((OW - w) / 2, OH * 0.865), txt, font=FONT, fill=255)
    return np.asarray(L).astype(np.float32)[..., None] / 255
TITLE = title_layer(); CREAM = np.array([72, 60, 52], np.float32)  # warm charcoal: legible on the pale sand/sky
rng = np.random.default_rng(7)
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
       '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000', '-shortest',
       '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-tune', 'film', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS),
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
       '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', f'{NF / FPS:.3f}', os.path.join(P, 'REEL', 'vaishnavi_by_the_sea_reel_photographer_edit.mp4')]
ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for n in range(NF):
    tt = (n + 0.5) / FPS; cur = max(i for i, s in enumerate(shots) if s['start'] <= tt)
    fr = render(shots[cur], tt)
    # dissolve: blend from previous shot (its motion continued) over the first part of this one
    if shots[cur]['tr'].startswith('dissolve'):
        dd = float(shots[cur]['tr'].split()[1][:-1]); a = (tt - shots[cur]['start']) / dd
        if a < 1: fr = render(shots[cur - 1], tt) * (1 - ease(a)) + fr * ease(a)
    if cur == len(shots) - 1:  # end title fades in over the last 2 s, held at 85%
        a = np.clip((tt - (TOTAL - 2.6)) / 1.2, 0, 1) * 0.85
        if a > 0: fr = fr * (1 - TITLE * a) + CREAM * TITLE * a
    fr = fr + rng.standard_normal((OH // 2, OW // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None] * 1.3  # fine temporal grain
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    if n % 150 == 0: print('frame', n, '/', NF, flush=True)
ff.stdin.close(); ff.wait()
# storyboard
rows = []
for s in shots:
    rows.append(dict(shot=s['i'], source=s['f'], start_s=round(s['start'], 3), duration_s=round(s['dur'], 3), beats_at_96bpm=s['beats'],
                     cut_on_beat=int(round(s['start'] / BEAT)) + 1, movement=('push-in' if s['mv']['s'][1] < s['mv']['s'][0] else 'pull-out' if s['mv']['s'][1] > s['mv']['s'][0] else 'hold') +
                     (' + pan' if 'dx' in s['mv'] else '') + (' + tilt' if 'dy' in s['mv'] else ''), scale=f"{s['mv']['s'][0]:.2f}->{s['mv']['s'][1]:.2f} of base box",
                     transition_in=s['tr'], purpose=s['why'], crop_9x16=json.dumps(s['spec'])))
json.dump(dict(total_s=round(TOTAL, 3), fps=FPS, bpm_grid=BPM, shots=rows), open(os.path.join(P, 'REPORTS', 'reel_storyboard.json'), 'w'), indent=1)
md = ['# Reel storyboard - "Vaishnavi, by the sea" (photographer edit)', '', f'Duration {TOTAL:.2f} s - 30 fps - 1080x1920 - cut grid 96 BPM (1 beat = {BEAT:.3f} s, 1 bar = {4 * BEAT:.2f} s).',
      'No licensed track was supplied: the Reel has a silent AAC track. To add music, pick a ~96 BPM track (or retime: every cut is a whole number of beats) and align its downbeat to 0.000 s; the closing shot starts on beat ' + str(int(round(shots[-1]['start'] / BEAT)) + 1) + ' - place the track\'s resolution / last phrase there.', '',
      '| # | Source | In (s) | Dur (s) | Beats | Movement | Transition in | Narrative purpose |', '|---|---|---|---|---|---|---|---|']
md += [f"| {r['shot']} | {r['source']} | {r['start_s']:.3f} | {r['duration_s']:.3f} | {r['beats_at_96bpm']} | {r['movement']} ({r['scale']}) | {r['transition_in']} | {r['purpose']} |" for r in rows]
open(os.path.join(P, 'REPORTS', 'reel_storyboard.md'), 'w').write('\n'.join(md) + '\n')
print('done', NF, 'frames', round(TOTAL, 2), 's')
