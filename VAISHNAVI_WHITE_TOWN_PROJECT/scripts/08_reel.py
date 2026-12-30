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
 ('DSC07962.jpg', 3, {'mode': 'manual', 'box': [0.05, 0.05, 0.8]}, dict(s=(1.00, 0.92)), 'open', 'Hook - smelling the flowers (one of her favourites)'),
 ('DSC07974.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.40}, dict(s=(0.97, 0.93)), 'cut', 'Close - looking back over her shoulder (favourite)'),
 ('DSC07926.jpg', 3, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.90, 1.00)), 'cut', 'Establishing - walking down the tree-lined street, pull-out (favourite)'),
 ('DSC07933.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.30}, dict(s=(1.0, 0.95)), 'cut', 'Same street, closer - hand to her face (favourite)'),
 ('DSC08138.jpg', 2, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.97, 0.97), dx=(-0.02, 0.02)), 'cut', 'The bougainvillea wall - hand in her curls (favourite)'),
 ('DSC08160.jpg', 2, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(1.0, 0.95)), 'match cut', 'Match: same wall - the twirl, dress swinging (favourite)'),
 ('DSC08171.jpg', 2, {'mode': 'portrait', 'zoom': 0.9, 'face_y': 0.28}, dict(s=(1.0, 0.95)), 'cut', 'Hand in her hair under the flowers (favourite)'),
 ('DSC08038.jpg', 2, {'mode': 'manual', 'box': [0.0, 0.10, 0.75]}, dict(s=(1.0, 0.94), dx=(0.02, -0.02)), 'cut', 'Detail - bracelets and rings on the wooden railing'),
 ('DSC08076.jpg', 3, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(1.0, 0.93)), 'cut', 'Leaning back on the staircase (favourite)'),
 ('DSC08048.jpg', 2, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.96, 0.96), dy=(0.01, -0.01)), 'cut', 'Walking down the steps, dress in motion (favourite)'),
 ('DSC08054.jpg', 2, {'mode': 'portrait', 'zoom': 0.95, 'face_y': 0.22}, dict(s=(1.0, 0.95)), 'cut', 'On the pavement, mid-step (favourite)'),
 ('DSC07989.jpg', 2, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.97, 0.97), dy=(-0.02, 0.02)), 'cut', 'Hand on her head at the white wall (favourite)'),
 ('DSC08209.jpg', 3, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(1.0, 1.0), dy=(-0.03, 0.02)), 'dissolve 0.40s', 'Breath - the yellow facade, she is small among the plants (favourite)'),
 ('DSC07966.jpg', 2, {'mode': 'portrait', 'zoom': 0.85, 'face_y': 0.36}, dict(s=(1.0, 0.95)), 'cut', 'Soft smile, flower in her hair (favourite)'),
 ('DSC07970.jpg', 3, {'mode': 'portrait', 'zoom': 0.80, 'face_y': 0.38}, dict(s=(1.0, 0.90)), 'cut', 'Climax - the warmest smile, longest push (favourite)'),
 ('DSC08126.jpg', 6, {'mode': 'full', 'foot_bias': 0.6}, dict(s=(0.90, 0.97)), 'dissolve 0.60s', 'Closing - walking past the bougainvillea (favourite); small WHITE TOWN title'),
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
    L = Image.new('L', (OW, OH), 0); d = ImageDraw.Draw(L); txt = ' '.join('WHITE TOWN')
    w = d.textlength(txt, font=FONT); d.text(((OW - w) / 2, OH * 0.07), txt, font=FONT, fill=255)  # top: the closing frame has her full length down to the kerb
    return np.asarray(L).astype(np.float32)[..., None] / 255
TITLE = title_layer(); SHADOW = cv2.GaussianBlur(TITLE, (0, 0), 6)[..., None]; CREAM = np.array([246, 238, 224], np.float32)  # warm cream: legible on the grey road
rng = np.random.default_rng(7)
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
       '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000', '-shortest',
       '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-tune', 'film', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS),
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
       '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', f'{NF / FPS:.3f}', os.path.join(P, 'REEL', 'vaishnavi_white_town_reel.mp4')]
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
        if a > 0: fr = fr * (1 - SHADOW * 0.45 * a / 0.85); fr = fr * (1 - TITLE * a) + CREAM * TITLE * a  # soft shadow keeps cream legible on the flowers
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
md = ['# Reel storyboard - "Vaishnavi, White Town"', '', f'Duration {TOTAL:.2f} s - 30 fps - 1080x1920 - cut grid 96 BPM (1 beat = {BEAT:.3f} s, 1 bar = {4 * BEAT:.2f} s).',
      'No licensed track was supplied: the Reel has a silent AAC track. To add music, pick a ~96 BPM track (or retime: every cut is a whole number of beats) and align its downbeat to 0.000 s; the closing shot starts on beat ' + str(int(round(shots[-1]['start'] / BEAT)) + 1) + ' - place the track\'s resolution / last phrase there.', '',
      '| # | Source | In (s) | Dur (s) | Beats | Movement | Transition in | Narrative purpose |', '|---|---|---|---|---|---|---|---|']
md += [f"| {r['shot']} | {r['source']} | {r['start_s']:.3f} | {r['duration_s']:.3f} | {r['beats_at_96bpm']} | {r['movement']} ({r['scale']}) | {r['transition_in']} | {r['purpose']} |" for r in rows]
open(os.path.join(P, 'REPORTS', 'reel_storyboard.md'), 'w').write('\n'.join(md) + '\n')
print('done', NF, 'frames', round(TOTAL, 2), 's')
