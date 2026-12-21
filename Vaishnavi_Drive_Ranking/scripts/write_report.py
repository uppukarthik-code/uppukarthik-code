import json, collections, csv
from PIL import Image, ImageOps, ImageDraw, ImageFont
R = json.load(open('ranking.json'))
ROT = {}
for p in ['VAISHNAVI_PROJECT', 'VAISHNAVI_BEACH_PROJECT']:
    ROT.update({r['filename'][:-4]: int(r['rot_ccw'] or 0) for r in csv.DictReader(open(f'/home/user/uppukarthik-code/{p}/REPORTS/classification.csv'))})
def path(s):
    if s.startswith('DSC'): return f'/home/user/SOURCE_ROOT/set3/white_town/{s}.jpg'
    if s.startswith('IMG_2853 '): return '/home/user/SOURCE_ROOT/set3/photo/IMG_2853.jpg'
    return ('/home/user/SOURCE_ROOT/french colony/jpeg/' if s > 'IMG_37' else '/home/user/SOURCE_ROOT/set2/jpeg/') + s + '.JPG'
def short(c):
    if c.startswith(('same set-up', 'same place', 'likely the same')): return 'same place'
    return 'USED' if ('Reel' in c or 'carousel' in c) and not c.startswith('same') else 'same moment' if c.startswith('same') else 'earlier only' if c.startswith('earlier') else 'NOT USED'
def cov(c):
    k = short(c); return k if c in ('not used', 'earlier version only') else f'{k}: {c}'
# best = one frame per moment (the highest-ranked), top 30 overall
# moments shot seconds apart in the same set-up count as one for the best list
GROUP = {}
for g in [range(70, 74), range(74, 77), range(2, 6), range(42, 44), range(52, 54), range(59, 61), range(64, 66)]:
    for i in g: GROUP[f'FR#{i}'] = f'FR#{g[0]}'
for g in [range(35, 38), range(38, 42), range(88, 90), range(94, 99), range(102, 108), range(136, 138), range(48, 53), range(17, 19), range(138, 140), range(119, 121)]:
    for i in g: GROUP[f'BE#{i}'] = f'BE#{g[0]}'
seen, best = set(), []
for r in R:
    key = r['moment'] if r['moment'] != 'WT' else r['photo']
    key = GROUP.get(key, key)
    if r['photo'] in ('DSC07983', 'DSC07985', 'DSC07968', 'DSC07966', 'DSC08127', 'DSC07958'): key = 'dup'  # near-duplicates of a better WT frame
    if key in seen or key == 'dup': continue
    seen.add(key); best.append(r)
    if len(best) == 24: break
unused = [r for r in best if short(r['cov']) in ('NOT USED', 'earlier only', 'same place')]
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
im = Image.new('RGB', (6 * 280, 4 * 456), (20, 20, 20)); d = ImageDraw.Draw(im)
for i, r in enumerate(best):
    s = r['photo']; t = Image.open(path(s)); t.draft('RGB', (700, 700)); t = ImageOps.exif_transpose(t) if s.startswith(('DSC', 'IMG_2853 ')) else t
    t = t.convert('RGB'); t = t.rotate(ROT.get(s, 0), expand=True) if ROT.get(s) else t
    t = ImageOps.pad(t, (280, 420), color=(20, 20, 20)); x, y = (i % 6) * 280, (i // 6) * 456; im.paste(t, (x, y))
    c = short(r['cov']); col = {'USED': (255, 110, 110), 'same moment': (255, 170, 90), 'earlier only': (120, 200, 255), 'same place': (230, 200, 90), 'NOT USED': (130, 230, 130)}[c]
    d.text((x + 4, y + 422), f"{i+1}. {s.split()[0]}  {r['score']}", fill=(255, 230, 150), font=fn); d.text((x + 4, y + 438), c, fill=col, font=fn)
im.save('best_24_contact_sheet.jpg', quality=90)
cnt = collections.Counter((r['shoot'].split(' (')[0], short(r['cov'])) for r in R)
L = ['# Vaishnavi: every photo in the Drive folder, ranked', '',
 'The shared Drive folder holds five sub-folders. Every photo of Vaishnavi in them was checked and ranked individually: **698 photos**.', '',
 '| Drive folder | What it is | Photos of Vaishnavi |', '|---|---|---|',
 '| french colony / jpeg | Camera originals, French colony shoot (pink dress) | 176 (152 alone, 24 with a bystander) |',
 '| beach / jpeg | Camera originals, beach shoot (red top) | 489 (483 alone, 6 with a bystander) |',
 '| Shree white town pic | Photographer\'s finished edits, White Town (pink dress) | 32 |',
 '| Shree photo | Photographer\'s edit | 1 (IMG_2853, beach) |',
 '| Shree photo 123 | Photographer\'s edits | 0 (the six files there are Ramya, a group shot and another person) |', '',
 'Not counted: 370 + 513 frames of other people, 4 + 107 group frames with others, 13 frames with nobody, and the RAW (CR3) duplicates of the same camera frames. The Drive folders match the local read-only copies file for file.', '',
 '## How the ranking was done', '',
 '- **Moments first:** the camera frames form 236 moments (bursts: 83 French colony, 153 beach). Each moment was looked at on contact sheets and scored out of 10 for expression, eyes, light, composition and how flattering the angle is.',
 '- **Then every frame:** inside a moment, the technically best frame (measured face sharpness and exposure) keeps the score; the other frames rank just below it, by sharpness. So every one of the 698 photos has its own rank.',
 '- **White Town:** the 32 photographer edits keep the scores from the full review done for her White Town carousel, where each was checked at 100 % on the face.',
 '- **Her preferences:** IMG_2834 is capped low (she asked never to use it). Seated front views on the boat hull are marked "she prefers to avoid".',
 '- **Face sharpness** (Laplacian variance of the face) only compares frames within the same scene.',
 '- No face recognition was used; photos were sorted by outfit and reviewed by eye.', '',
 '## Coverage key', '',
 '- **USED**: in one of the current deliverables: the two 4K Reels (Beach "Wind and Red", French Town "Pink Bougainvillea"), the White Town carousel or the Beach carousel.',
 '- **same moment**: a near-identical frame from the same burst is used.',
 '- **same place**: French colony camera photo taken at a place or set-up that is already used through the photographer\'s White Town frame of the same spot (it was one outing, photographed by two cameras).',
 '- **earlier only**: used only in an earlier version that was replaced: the first French colony and beach edits, and the 1080p Reels.',
 '- **NOT USED**: in nothing delivered.', '',
 '| Shoot | USED | same moment | same place | earlier only | NOT USED |', '|---|---|---|---|---|---|']
for sh in ['French colony', 'Beach', 'White Town']:
    L.append(f"| {sh} | " + ' | '.join(str(sum(v for (a, b), v in cnt.items() if a == sh and b == k)) for k in ['USED', 'same moment', 'same place', 'earlier only', 'NOT USED']) + ' |')
L += ['', '**The French colony camera photos and the White Town edits are the same outing** (same pink dress; the photographer\'s Sony and a Canon). No French colony camera photo is in a current Reel or carousel, but several of its set-ups are, through the photographer\'s frame of the same spot: smelling the flowers, the flower in her hair, door no. 16, the leafy street garden and the staircase. Places that appear only in the camera photos: the mural, the cafe, the blue lamp post, the Saraf House street, the tree by the yellow wall and the green gate.', '',
 '## The 24 best photos (one per moment or set-up)', '', '`best_24_contact_sheet.jpg` shows them in this order, labelled by coverage.', '',
 '| # | Photo | Score | Shoot | What | Coverage |', '|---|---|---|---|---|---|']
for i, r in enumerate(best, 1):
    L.append(f"| {i} | {r['photo']} | {r['score']} | {r['shoot']} | {r['what']} | {cov(r['cov'])} |")
L += ['', '## Best photos not in any current Reel or carousel', '', 'Truly new ones have no note; the others repeat a place that is already used.', '']
for r in unused:
    L.append(f"- **{r['photo']}** ({r['score']}, {r['shoot']}): {r['what']}" + (f" ({nb})" if (nb := '; '.join(x for x in r['notes'].split('; ') if x and x != 'best of its burst')) else '') + ('; used in an earlier version only' if short(r['cov']) == 'earlier only' else '') + (f"; **{r['cov']}**" if short(r['cov']) == 'same place' else ''))
L += ['', f'## Full ranking: all {len(R)} photos', '', 'Also in `ranking.csv` (sortable).', '',
 '| Rank | Photo | Score | Shoot | Moment | What | Face sharpness | Coverage | Notes |', '|---|---|---|---|---|---|---|---|---|']
for r in R:
    L.append(f"| {r['rank']} | {r['photo']} | {r['score']} | {r['shoot'].split(' (')[0]} | {r['moment']} | {r['what']} | {r['face'] or ''} | {cov(r['cov'])} | {r['notes']} |")
open('RANKING.md', 'w').write('\n'.join(L) + '\n')
print(len(best), len(unused)); print('\n'.join(L[28:80]))
