"""Contact sheet helper: thumbnails with filename labels. rot map: {file: degrees CCW}."""
import os, json, math
from PIL import Image, ImageDraw, ImageFont
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default()
def sheet(files, thumbdir, out, cols=8, cell=260, rot=None, labels=None, title=None):
    rows = math.ceil(len(files) / cols); top = 40 if title else 0
    S = Image.new('RGB', (cols * cell, rows * (cell + 26) + top), (24, 24, 24)); d = ImageDraw.Draw(S)
    if title: d.text((10, 8), title, fill=(255, 255, 255), font=FONT)
    for i, f in enumerate(files):
        im = Image.open(os.path.join(thumbdir, f))
        if rot and rot.get(f): im = im.rotate(rot[f], expand=True)
        im.thumbnail((cell - 8, cell - 8)); x = (i % cols) * cell; y = top + (i // cols) * (cell + 26)
        S.paste(im, (x + (cell - im.width) // 2, y + (cell - im.height) // 2))
        lab = f.replace('IMG_', '').replace('.JPG', '') + ((' ' + labels[f]) if labels and f in labels else '')
        d.text((x + 6, y + cell + 2), lab, fill=(255, 230, 120), font=FONT)
    S.save(out, quality=85); return out
