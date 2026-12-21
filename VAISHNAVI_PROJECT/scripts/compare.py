"""Before/after strips: original (upright) vs edit, for visual QC."""
import os, sys, json
from PIL import Image
P = sys.argv[1]; SR = sys.argv[2]; files = sys.argv[3].split(','); out = sys.argv[4]
rot = json.load(open(os.path.join(P, 'ANALYSIS', 'rotation.json'))); tiles = []
for f in files:
    a = Image.open(os.path.join(P, 'ANALYSIS', 'thumbs_raw', f)); a = a.rotate(rot[f], expand=True) if rot[f] else a
    b = Image.open(os.path.join(P, 'EDITED_PHOTOS', f.replace('.JPG', '_edit.jpg'))); b.thumbnail(a.size)
    t = Image.new('RGB', (a.width * 2 + 10, a.height), (20, 20, 20)); t.paste(a, (0, 0)); t.paste(b, (a.width + 10, 0)); tiles.append(t)
h = 700; tiles = [t.resize((int(t.width * h / t.height), h)) for t in tiles]
S = Image.new('RGB', (sum(t.width for t in tiles) + 20 * len(tiles), h), (20, 20, 20)); x = 0
for t in tiles: S.paste(t, (x, 0)); x += t.width + 20
S.save(out, quality=88)
