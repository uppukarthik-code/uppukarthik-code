"""QC viewing aid: a frame every 0.5 s of a rendered Reel, plus every transition boundary (+-1 frame)."""
import sys, os, json, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
V, LOG, OUT = sys.argv[1:4]; FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
import subprocess  # decode at 540x960 with the BT.709 matrix stated explicitly (works for 1080p H.264 and 4K 10-bit HEVC alike)
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', V, '-vf', 'scale=540:960:flags=area:in_color_matrix=bt709:in_range=tv:out_range=pc', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = list(np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3))
idx = list(range(7, len(F), 15)); cw, ch, cols = 162, 288, 10
rows = (len(idx) + cols - 1) // cols; S = Image.new('RGB', (cols * (cw + 4) + 4, rows * (ch + 22) + 30), (18, 18, 18)); d = ImageDraw.Draw(S)
d.text((6, 6), os.path.basename(V) + f'  ({len(F)} frames, every 0.5 s)', fill='white', font=FONT)
for k, i in enumerate(idx):
    x, y = 4 + (k % cols) * (cw + 4), 30 + (k // cols) * (ch + 22); S.paste(Image.fromarray(F[i]).resize((cw, ch)), (x, y)); d.text((x, y + ch + 3), f'{i / 30:.1f}s', fill=(255, 220, 120), font=FONT)
S.save(OUT, quality=88)
sh = json.load(open(LOG))['shots']; B = []
for s in sh[1:]:
    c = int(round(s['start_s'] * 30)); B += [(c - 1, f"{c - 1}"), (c, f"{c} {s['transition_in']}")]
cw, ch = 135, 240; S = Image.new('RGB', (len(B) * (cw + 4) + 4, ch + 30), (18, 18, 18)); d = ImageDraw.Draw(S)
for k, (i, lb) in enumerate(B):
    S.paste(Image.fromarray(F[i]).resize((cw, ch)), (4 + k * (cw + 4), 4)); d.text((4 + k * (cw + 4), ch + 8), lb[:18], fill=(255, 220, 120), font=FONT)
S.save(OUT.replace('.jpg', '_cuts.jpg'), quality=88)
