"""Phase 6: Reel cover 1080x1920 (no text) + 1080x1350 profile-grid preview (centre crop, as the grid shows it)."""
import os, sys
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__)); from crops import crop_box
P = sys.argv[1]; f = 'IMG_3977.JPG'
im = Image.open(os.path.join(P, 'EDITED_PHOTOS', f.replace('.JPG', '_edit.jpg'))); W, H = im.size
# face placed at 42% height so it sits inside the centred 4:5 grid crop (which keeps y 14.8%-85.2% of the 9:16 frame)
x0, y0, cw, ch = crop_box(f, W, H, 1080 / 1920, {'mode': 'portrait', 'zoom': 0.78, 'face_y': 0.42})
c = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 35, 2))
os.makedirs(os.path.join(P, 'COVER'), exist_ok=True)
c.save(os.path.join(P, 'COVER', 'reel_cover_1080x1920.jpg'), quality=95, subsampling=0, icc_profile=im.info.get('icc_profile'))
g = c.crop((0, (1920 - 1350) // 2, 1080, (1920 - 1350) // 2 + 1350)); g.save(os.path.join(P, 'COVER', 'reel_cover_grid_preview_1080x1350.jpg'), quality=95, subsampling=0)
print('cover crop', [round(v) for v in (x0, y0, cw, ch)])
