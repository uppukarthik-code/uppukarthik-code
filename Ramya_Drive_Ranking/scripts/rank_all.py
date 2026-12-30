"""Rank every photo of Ramya in the shared Drive folder and check each against her delivered Reels and carousels.
Moment scores are a visual read of contact sheets (expression, eyes, light, composition, and - as asked - how flattering the angle is).
Within a burst the technically best frame keeps the moment score; the others rank just below it. No face recognition (outfit-based sorting, reviewed by eye)."""
import csv, json, re
R = '/home/user/uppukarthik-code/'; OUT = R + 'Ramya_Drive_Ranking/'
REEL_B = '369A1161 IMG_3239 IMG_3244 IMG_3354 IMG_3384 IMG_3442 IMG_3469 IMG_3535 IMG_3691'.split()
REEL_W = 'DSC07897 DSC07913 DSC07952 DSC07965 DSC07981 DSC08013 DSC08120 DSC08223 DSC08227'.split()
CAR_B = '369A1205 369A1065 369A1097 369A1114 IMG_3517 369A1087'.split()
CAR_W = 'DSC08225 DSC08114 DSC07979 DSC07900 DSC08018 DSC08123'.split()
NOW = {**{s: 'Beach Reel (4K)' for s in REEL_B}, **{s: 'White Town Reel (4K)' for s in REEL_W}, **{s: 'Beach carousel' for s in CAR_B}, **{s: 'White Town carousel' for s in CAR_W}}
OLD = set()
for f in [p + '/REPORTS/' + x for p in ['RAMYA_BEACH_PROJECT', 'RAMYA_WHITE_TOWN_PROJECT'] for x in ['reel_storyboard.json', 'carousel_plan.json']]:
    OLD |= set(re.findall(r'(IMG_\d{4}|369A\d{4}|DSC\d{5})', open(R + f).read()))
OLD -= set(NOW)
rows = []
# ---- Beach camera photos: scores from the full review in Ramya_Beach_Carousel/RANKING.md
B = json.load(open(R + 'RAMYA_BEACH_PROJECT/ANALYSIS/bursts.json'))
for line in open(R + 'Ramya_Beach_Carousel/RANKING.md'):
    m = re.match(r'\| \d+ \| (\S+) \| ([\d.]+) \| #(\d+)[^|]*\| ([^|]*) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| [^|]* \| ([^|]*) \|', line)
    if not m: continue
    s, sc, i, setup, wth, fs, chk, note = [x.strip() for x in m.groups()]; i = int(i)
    used = [f.rsplit('.', 1)[0] for f in B[i] if f.rsplit('.', 1)[0] in NOW and f.rsplit('.', 1)[0] != s]
    if s in NOW: cov = NOW[s]
    elif used: cov = f'same moment as {", ".join(used)} (used)'
    elif chk.startswith(('Reel set-up', 'Reel location', 'same motif', 'new (same spot')):
        ref = re.findall(r'(\d{4}|369A\d{4})', chk); cov = ('same set-up as Beach Reel ' if not chk.startswith('new') else 'same spot as Beach Reel ') + ', '.join(ref)
    else: cov = 'earlier version only' if s in OLD else 'not used'
    notes = '; '.join(x for x in [note, 'with the kids' if wth == 'with kids' else '', 'bystander in frame' if 'bystander' in chk else ''] if x)
    rows.append(dict(photo=s, score=float(sc), shoot='Beach (red dress)', moment=f'BE#{i}', what=setup, face=fs, cov=cov, notes=notes))
# ---- Photographer edits of beach frames in Drive "Shree photo 123"
for s, sc, w in [('IMG_3384', 9.0, 'Windswept close-up (photographer edit)'), ('IMG_3387', 8.5, 'Windswept close-up (photographer edit)'), ('IMG_3383', 7.5, 'Windswept close-up, eyes down (photographer edit)')]:
    rows.append(dict(photo=s + ' (edit)', score=sc, shoot='Beach (photographer edit)', moment='edit', what=w, face='',
                     cov=NOW.get(s) and f'{NOW[s]} (this frame)' or 'same set-up as Beach Reel 3384', notes='photographer\'s edit of the camera frame ' + s))
# ---- White Town photographer edits: scores from Ramya_White_Town_Carousel/RANKING.md
for line in open(R + 'Ramya_White_Town_Carousel/RANKING.md'):
    m = re.match(r'\| \d+ \| (DSC\d{5}) \| ([\d.]+) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| [^|]* \| ([^|]*) \|', line)
    if not m: continue
    s, sc, fs, loc, chk, note = [x.strip() for x in m.groups()]
    if s in NOW: cov = NOW[s]
    elif chk.startswith('same moment'): cov = chk.replace('Reel ', 'White Town Reel ') + ' (used)'
    elif chk.startswith('same'): cov = re.sub(r', different pose.*', '', chk).replace('Reel ', 'White Town Reel ')
    else: cov = 'earlier version only' if s in OLD else 'not used'
    rows.append(dict(photo=s, score=float(sc), shoot='White Town (photographer edits)', moment='WT', what=loc, face=fs, cov=cov, notes=note))
# ---- French colony camera photos (indigo dress; same outing as the White Town edits)
M = json.load(open(OUT + 'scripts/fc_metrics.json')); FB = json.load(open(OUT + 'scripts/fc_bursts.json'))
FC = {0:(6.0,'Mural, sunglasses, straight on'),1:(6.0,'Mural, sunglasses'),2:(5.5,'Mural, small (landscape)'),3:(5.5,'Mural, small (landscape)'),4:(7.0,'Mural, closer, hand in hair, smile'),5:(5.5,'Mural, small (landscape)'),
6:(6.5,'Lamp post by the pink building'),7:(6.0,'Lamp post by the pink building'),8:(6.0,'Wooden door by the mural, straight on'),9:(6.5,'Wooden door, hand at her sunglasses'),10:(6.5,'Pink wall and window, arm up'),
11:(6.5,'Pink wall and window, arm up'),12:(6.5,'Pink wall and window, arm up'),13:(6.0,'Shop street, sunglasses'),14:(6.0,'Shop street'),15:(6.0,'Shop street'),16:(6.0,'Shop street, lamp post'),
17:(7.0,'Hand shading her eyes, eyes closed, warm light'),18:(6.5,'Hand shading her eyes'),19:(6.5,'Sunlit railings'),20:(6.5,'Sunlit railings'),21:(6.0,'White railings'),22:(6.5,'Lamp post at the white railings'),
23:(6.0,'White railings, lamp post'),24:(6.0,'White railings'),25:(6.0,'White railings'),26:(6.0,'White railings'),27:(6.0,'White railings'),28:(6.5,'Tree by the yellow wall'),29:(7.5,'Tree by the yellow wall, three-quarter smile'),
30:(7.0,'Tree by the yellow wall'),31:(7.0,'Holding the tree, three-quarter'),32:(6.5,'Through the leaves, tree'),33:(6.5,'Through the leaves, tree'),34:(6.5,'Walking the tree-lined avenue'),35:(6.5,'By a car, close, sunglasses'),
36:(6.5,'Buddha garden'),37:(7.0,'Buddha garden, smile'),38:(5.0,'Back view, street'),39:(8.5,'Flower in hair, hand at her ear, smile'),40:(8.0,'Flower in hair, smile'),41:(7.5,'Flower in hair, eyes down'),
42:(8.0,'Flower in hair, close, three-quarter'),43:(6.5,'Flower in hair, straight on'),44:(7.0,'Flower in hair, looking away'),45:(6.5,'Flower in hair, looking away'),46:(6.5,'Flower in hair, mid'),
47:(6.0,'Detail: necklace and dress print'),48:(5.5,'Detail: smile and necklace'),49:(6.0,'Garden path, full length'),50:(6.5,'Garden path, walking'),51:(6.0,'Staircase, straight on'),52:(6.0,'Staircase'),
53:(7.0,'Staircase, looking away, three-quarter'),54:(5.5,'Staircase (landscape)'),55:(6.5,'Staircase rail'),56:(6.5,'Staircase rail'),57:(6.5,'Bougainvillea wall, walking, wide'),58:(6.5,'Bougainvillea wall, walking'),
59:(6.5,'Bougainvillea wall'),60:(6.5,'Bougainvillea wall'),61:(6.5,'Bougainvillea wall'),62:(6.0,'Bougainvillea wall, sunglasses'),63:(6.5,'Bougainvillea wall, sunglasses, hand in hair'),
64:(7.5,'Bougainvillea, flower in hair, smile'),65:(7.5,'Bougainvillea, flower in hair, smile'),66:(7.5,'Bougainvillea, flower in hair'),67:(8.5,'Bougainvillea, close three-quarter, flower in hair'),
68:(8.5,'Bougainvillea, close, hand in hair, smile'),69:(8.0,'Bougainvillea, close, hand at her ear'),70:(8.5,'Bougainvillea, profile with the flower'),71:(7.0,'Bougainvillea and lamp, hand in hair'),
72:(8.0,'Bougainvillea, close smile, hand at shoulder'),73:(7.5,'Bougainvillea, close, hand at shoulder'),74:(7.5,'Bougainvillea railing, three-quarter'),75:(7.5,'Bougainvillea railing, smile'),
76:(7.5,'Bougainvillea railing, looking back'),77:(7.0,'Bougainvillea, arms out'),78:(7.0,'Bougainvillea, arms out'),79:(7.0,'Bougainvillea, arms out'),80:(6.5,'Bougainvillea, walking'),81:(6.5,'Bougainvillea, walking'),
82:(7.0,'Bougainvillea, twirl'),83:(7.0,'Bougainvillea, twirl'),84:(6.0,'Bougainvillea, back view walking'),85:(6.0,'Yellow house, full length'),86:(6.0,'Yellow house'),87:(6.0,'Yellow house'),88:(6.5,'Yellow house, big pot'),
89:(7.5,'Yellow house, behind the leaves, smile'),90:(7.0,'Yellow house, behind the leaves'),91:(7.0,'Yellow house, behind the leaves'),92:(5.5,'Yellow house, back view'),93:(6.0,'Detail: hand on the old door knocker'),
94:(6.0,'Detail: hand on the door knocker'),95:(6.0,'Detail: hand on the door knocker'),96:(6.5,'Old carved door, full length'),97:(7.5,'Old carved door, portrait'),98:(7.5,'Old carved door, hand in hair')}
PLACE = {}
for rng, txt in [(range(19, 28), 'likely the same avenue as White Town Reel DSC07913 (white railings)'), ([34], 'same set-up as White Town Reel DSC07913 (tree-lined avenue)'),
                 (range(36, 38), 'same place as White Town Reel DSC07952 (Buddha garden)'), (range(39, 51), 'same place as White Town Reel DSC07981 / carousel DSC07979 (leafy street garden)'),
                 (range(51, 57), 'same place as White Town Reel DSC08013 / carousel DSC08018 (staircase)'), (range(85, 93), 'same place as White Town carousel DSC08114 (yellow house)')]:
    for i in rng: PLACE[i] = txt
for i, b in enumerate(FB):
    base, what = FC[i]; best = max(b, key=lambda f: M[f]['tech_rel'])
    for f in b:
        s = f[:-4]; tr = M[f]['tech_rel']; sc = base - (0 if f == best else 0.5 + round((1 - tr) * 3) / 2)
        cov = PLACE.get(i) or ('earlier version only' if s in OLD else 'not used')
        n = ['best of its burst'] if f == best and len(b) > 1 else []
        if M[f]['fs'] is None: n.append('face not measurable')
        rows.append(dict(photo=s, score=round(max(sc, 3.5), 1), shoot='French colony (indigo dress)', moment=f'FR#{i}', what=what,
                         face=round(M[f]['fs'], 1) if M[f]['fs'] else '', cov=cov, notes='; '.join(n)))
# beach set-ups that a carousel slide already shows (same set-up string as the slide)
CSET = {r['what']: r['photo'] for r in rows if r['shoot'].startswith('Beach (red') and r['photo'] in CAR_B}
for r in rows:
    if r['shoot'].startswith('Beach (red') and r['cov'] in ('not used', 'earlier version only') and r['what'] in CSET:
        if r['cov'] == 'earlier version only': r['notes'] = '; '.join(x for x in [r['notes'], 'used in an earlier version only'] if x)
        r['cov'] = f"same set-up as Beach carousel {CSET[r['what']]}"
rows.sort(key=lambda r: (-r['score'], r['shoot'], r['photo']))
for k, r in enumerate(rows, 1): r['rank'] = k
json.dump(rows, open(OUT + 'ranking.json', 'w'), indent=1)
with open(OUT + 'ranking.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, ['rank', 'photo', 'score', 'shoot', 'what', 'cov', 'notes', 'face', 'moment']); w.writeheader(); w.writerows(rows)
import collections; print(len(rows), collections.Counter(r['shoot'] for r in rows))
