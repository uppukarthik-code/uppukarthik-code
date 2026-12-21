import json, collections, csv
from PIL import Image, ImageOps, ImageDraw, ImageFont
R = json.load(open('ranking.json'))
ROT = {}
for p in ['VAISHNAVI_PROJECT', 'VAISHNAVI_BEACH_PROJECT']:  # rotation tables cover every camera file in both folders
    ROT.update({r['filename'][:-4]: int(r['rot_ccw'] or 0) for r in csv.DictReader(open(f'/home/user/uppukarthik-code/{p}/REPORTS/classification.csv'))})
def path(s):
    if s.startswith('DSC'): return f'/home/user/SOURCE_ROOT/set3/white_town/{s}.jpg'
    if s.endswith('(edit)'): return '/home/user/SOURCE_ROOT/set3/photo123/' + s.split()[0] + '.jpg'
    if s.startswith('369A') or s < 'IMG_3768': return '/home/user/SOURCE_ROOT/set2/jpeg/' + s + '.JPG'
    return '/home/user/SOURCE_ROOT/french colony/jpeg/' + s + '.JPG'
def short(c):
    if c.startswith('same moment'): return 'same moment'
    if c.startswith(('same', 'likely')): return 'same place'
    return 'USED' if ('Reel' in c or 'carousel' in c) else 'earlier only' if c.startswith('earlier') else 'NOT USED'
def cov(c):
    k = short(c); return k if c in ('not used', 'earlier version only') else f'{k}: {c}'
# best = one frame per moment (the highest-ranked), top 30 overall
GROUP = {}
for g in [range(39, 47), range(64, 67), range(67, 71), range(72, 74), range(74, 77), range(77, 80), range(89, 92), range(96, 99), range(28, 32), range(51, 57), range(17, 19), range(0, 6)]:
    for i in g: GROUP[f'FR#{i}'] = f'FR#{g[0]}'
seen, best = set(), []
for r in R:
    if r['moment'] == 'WT': key = r['photo']
    elif r['moment'] == 'edit': key = 'edit' + r['photo']
    elif r['moment'].startswith('BE'): key = 'BE' + r['what']
    else: key = GROUP.get(r['moment'], r['moment'])
    if r['cov'].startswith('same moment') or r['photo'].endswith('(edit)') or key in seen: continue
    seen.add(key); best.append(r)
    if len(best) == 24: break
unused = [r for r in best if short(r['cov']) in ('NOT USED', 'earlier only', 'same place')]
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
im = Image.new('RGB', (6 * 280, 4 * 456), (20, 20, 20)); d = ImageDraw.Draw(im)
for i, r in enumerate(best):
    s = r['photo']; t = Image.open(path(s)); t.draft('RGB', (700, 700)); t = ImageOps.exif_transpose(t) if s.startswith('DSC') or s.endswith('(edit)') else t
    t = t.convert('RGB'); t = t.rotate(ROT.get(s, 0), expand=True) if ROT.get(s) else t
    t = ImageOps.pad(t, (280, 420), color=(20, 20, 20)); x, y = (i % 6) * 280, (i // 6) * 456; im.paste(t, (x, y))
    c = short(r['cov']); col = {'USED': (255, 110, 110), 'same moment': (255, 170, 90), 'earlier only': (120, 200, 255), 'same place': (230, 200, 90), 'NOT USED': (130, 230, 130)}[c]
    d.text((x + 4, y + 422), f"{i+1}. {s.split()[0]}  {r['score']}", fill=(255, 230, 150), font=fn); d.text((x + 4, y + 438), c, fill=col, font=fn)
im.save('best_24_contact_sheet.jpg', quality=90)
cnt = collections.Counter((r['shoot'].split(' (')[0], short(r['cov'])) for r in R)
L = ['# Ramya: every photo in the Drive folder, ranked', '',
 'The shared Drive folder holds five sub-folders. Every photo of Ramya in them was checked and ranked individually: **790 photos**.', '',
 '| Drive folder | What it is | Photos of Ramya |', '|---|---|---|',
 '| beach / jpeg | Camera originals, beach shoot (red dress) | 390 (252 alone, 131 with the kids, 7 with a bystander) |',
 '| french colony / jpeg | Camera originals, French colony shoot (indigo dress) | 370 |',
 '| Shree white town pic | Photographer\'s finished edits, White Town (indigo dress) | 27 |',
 '| Shree photo 123 | Photographer\'s edits | 3 (IMG_3383, 3384, 3387: beach close-ups; the other three files are Vaishnavi) |',
 '| Shree photo | Photographer\'s edit | 0 (Vaishnavi) |', '',
 'Not counted: frames of the kids alone (28), the one frame with a man, group frames with both women, frames of Vaishnavi or others, and the RAW (CR3) duplicates of the same camera frames. The Drive folders match the local read-only copies file for file.', '',
 '**New in this check: the 370 French colony camera photos of Ramya.** None of her earlier work used them: her Reels and carousels were built from the beach camera photos and the photographer\'s White Town edits.', '',
 '## How the ranking was done', '',
 '- **Moments first:** the camera frames form 253 moments (bursts: 154 beach, 99 French colony). Each moment was looked at on contact sheets and scored out of 10 for expression, eyes, light, composition and, as you asked, how flattering the angle is (three-quarter turns and portraits above straight-on full-length frames).',
 '- **Then every frame:** inside a moment, the technically best frame (measured face sharpness and exposure) keeps the score; the other frames rank just below it, by sharpness. So every one of the 790 photos has its own rank.',
 '- **Beach and White Town** keep the scores from the full reviews done for her two carousels (`Ramya_Beach_Carousel/RANKING.md`, `Ramya_White_Town_Carousel/RANKING.md`); the French colony photos were scored the same way.',
 '- **Face sharpness** only compares frames within the same scene, and the French colony values are on a different scale from the beach ones.',
 '- No face recognition was used; photos were sorted by outfit and reviewed by eye. The contact sheet shows the beach camera photos without the photographer grade.', '',
'## Coverage key', '',
 '- **USED**: in one of the current deliverables: her two 4K Reels ("By the Sea", "White Town"), the Beach carousel or the White Town carousel.',
 '- **same moment**: a near-identical frame from the same burst is used.',
 '- **same place**: a different moment, but at a place or set-up that a Reel or carousel already shows. For the French colony camera photos this is through the photographer\'s White Town frame of the same spot (one outing, two cameras).',
 '- **earlier only**: used only in her first beach / White Town edits, which were replaced.',
 '- **NOT USED**: in nothing delivered.', '',
 '| Shoot | USED | same moment | same place | earlier only | NOT USED |', '|---|---|---|---|---|---|']
for sh in ['Beach', 'French colony', 'White Town']:
    L.append(f"| {sh} | " + ' | '.join(str(sum(v for (a, b), v in cnt.items() if a == sh and b == k)) for k in ['USED', 'same moment', 'same place', 'earlier only', 'NOT USED']) + ' |')
L += ['', '(The beach row includes the three photographer edits.)', '',
 '**French colony:** the photographer\'s White Town edits and these camera photos are the same outing. Set-ups already shown through the White Town edits: the tree-lined avenue, the Buddha garden, the leafy street garden with the flower in her hair, the staircase and the yellow house. **Places only in the camera photos, so new for her:** the bougainvillea wall (her best new set: close three-quarter portraits with the flower in her hair), the mural, the pink wall, the shop street, the tree by the yellow wall, the old carved door and the door knocker details.', '',
 '## The 24 best photos (one per moment or set-up)', '', '`best_24_contact_sheet.jpg` shows them in this order, labelled by coverage.', '',
 '| # | Photo | Score | Shoot | What | Coverage |', '|---|---|---|---|---|---|']
for i, r in enumerate(best, 1):
    L.append(f"| {i} | {r['photo']} | {r['score']} | {r['shoot']} | {r['what']} | {cov(r['cov'])} |")
L += ['', '## Best photos not in any current Reel or carousel', '', 'Truly new ones have no note; the others repeat a place or set-up that is already used.', '']
for r in unused:
    L.append(f"- **{r['photo']}** ({r['score']}, {r['shoot']}): {r['what']}" + (f" ({nb})" if (nb := '; '.join(x for x in r['notes'].split('; ') if x and x != 'best of its burst')) else '') + ('; used in an earlier version only' if short(r['cov']) == 'earlier only' else '') + (f"; **{r['cov']}**" if short(r['cov']) == 'same place' else ''))
new, seen2 = [], set()
for r in R:
    if short(r['cov']) != 'NOT USED': continue
    k = GROUP.get(r['moment'], r['moment']) if not r['moment'].startswith('BE') else 'BE' + r['what']
    if k in seen2: continue
    seen2.add(k); new.append(r)
    if len(new) == 12: break
L += ['', '## Best photos at places not used anywhere yet (one per set-up)', '']
for r in new: L.append(f"- **{r['photo']}** ({r['score']}, {r['shoot']}): {r['what']}" + (f" ({nb})" if (nb := '; '.join(x for x in r['notes'].split('; ') if x and x != 'best of its burst')) else ''))
L += ['', f'## Full ranking: all {len(R)} photos', '', 'Also in `ranking.csv` (sortable).', '',
 '| Rank | Photo | Score | Shoot | Moment | What | Face sharpness | Coverage | Notes |', '|---|---|---|---|---|---|---|---|---|']
for r in R:
    L.append(f"| {r['rank']} | {r['photo']} | {r['score']} | {r['shoot'].split(' (')[0]} | {r['moment']} | {r['what']} | {r['face'] or ''} | {cov(r['cov'])} | {r['notes']} |")
open('RANKING.md', 'w').write('\n'.join(L) + '\n')
print(len(best), len(unused)); print('\n'.join(L[28:80]))
