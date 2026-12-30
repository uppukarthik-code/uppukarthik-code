"""Rank every photo of Vaishnavi in the shared Drive folder and check each against the delivered Reels and carousels.
Scores per moment (burst) are a visual read of the contact sheets (expression, eyes, light, composition, flattering angle).
Within a burst the technically best frame (face sharpness / exposure, tech_rel) keeps the moment score; the others rank below it.
No face recognition: frames were classified by outfit and reviewed by eye in the earlier project phases."""
import csv, json, re, os
R = '/home/user/uppukarthik-code/'; OUT = R + 'Vaishnavi_Drive_Ranking/'
# current (final) deliverables
REEL_B = 'IMG_2790 IMG_2857 IMG_2866 IMG_2913 IMG_2966 IMG_2989 IMG_3127 IMG_3139 IMG_3181 IMG_3270'.split()
REEL_F = 'DSC07926 DSC07962 DSC07970 DSC07989 DSC08038 DSC08048 DSC08126 DSC08138 DSC08160'.split()
CAR_B = 'IMG_3101 IMG_3041 IMG_2960 IMG_3154 IMG_2902 IMG_2956'.split()
CAR_W = 'DSC07984 DSC07903 DSC08222 DSC07908 DSC07901'.split()
NOW = {**{s: 'Beach Reel (4K)' for s in REEL_B}, **{s: 'French Town Reel (4K)' for s in REEL_F}}
for s in CAR_B: NOW[s] = (NOW[s] + ' + ' if s in NOW else '') + 'Beach carousel'
for s in CAR_W: NOW[s] = (NOW[s] + ' + ' if s in NOW else '') + 'White Town carousel'
# superseded earlier versions (1080p reels, first beach/French colony/White Town edits)
OLD = set()
for f in ['Instagram_Reels/scripts/beach_config.json', 'Instagram_Reels/scripts/french_town_config.json'] + \
         [p + '/REPORTS/' + x for p in ['VAISHNAVI_PROJECT', 'VAISHNAVI_BEACH_PROJECT', 'VAISHNAVI_BEACH_PRO_PROJECT', 'VAISHNAVI_WHITE_TOWN_PROJECT'] for x in ['reel_storyboard.json', 'carousel_plan.json']]:
    OLD |= set(re.findall(r'(IMG_\d{4}|DSC\d{5})', open(R + f).read()))
OLD -= set(NOW)
DISLIKE = {'IMG_2834'}  # Vaishnavi asked never to use it (seated, tummy)
SEATED_FRONT = {'IMG_2780', 'IMG_2804', 'IMG_2808', 'IMG_2815', 'IMG_2821', 'IMG_2829', 'IMG_2842', 'IMG_2845'}

FC = {0:(7.0,'Cafe counter, glasses, broad smile','bystander at the left edge; tight crop only'),1:(5.0,'Mural, far (landscape)',''),2:(7.0,'Mural, looking away',''),3:(7.5,'Mural, hand in hair',''),
4:(8.5,'Mural, laughing, hand in hair','genuine laugh'),5:(5.5,'Mural, small in frame',''),6:(6.0,'Walking the shop street, sunglasses',''),7:(6.0,'Walking the shop street',''),8:(6.0,'Street lamp, sunglasses',''),
9:(7.5,'Close, hand in hair, sunglasses',''),10:(7.0,'Looking back, sunglasses',''),11:(7.0,'Looking back over the shoulder',''),12:(6.0,'Street, leaves in the foreground',''),13:(7.0,'Hand on head, sunglasses',''),
14:(6.0,'Lamp post, far',''),15:(6.0,'Lamp post, far',''),16:(6.0,'Lamp post',''),17:(7.0,'Lamp post, smile',''),18:(6.5,'Lamp post, looking away',''),19:(7.0,'Detail: rings and bracelets on the blue lamp post',''),
20:(6.5,'Detail: hand on the lamp post, her face soft behind',''),21:(7.5,'Lamp post, smile',''),22:(7.0,'White railings, full length',''),23:(6.5,'White railings',''),24:(6.5,'White railings',''),25:(7.0,'White railings',''),
26:(7.5,'White railings and lamp post, hem in motion',''),27:(7.0,'White railings',''),28:(5.5,'Seated on a bench, far (landscape)','seated'),29:(5.5,'Seated on a bench, far (landscape)','seated'),30:(7.5,'Carved door no. 16, full figure',''),
31:(7.5,'Carved door no. 16, closer, smile',''),32:(6.5,'Tree by the yellow wall',''),33:(6.5,'Looking up at the tree',''),34:(6.5,'Tree, yellow wall',''),35:(6.5,'Tree, yellow wall',''),36:(7.0,'Tree, smile',''),37:(7.0,'Tree, smile',''),
38:(6.5,'Tree',''),39:(6.5,'Tree',''),40:(5.5,'Detail: hands on the tree',''),41:(4.5,'Far, blocked by the foreground',''),42:(7.0,'Eyes closed, golden light on the yellow wall',''),43:(7.0,'Eyes closed, golden light',''),
44:(7.5,'Door no. 16, smile',''),45:(7.0,'Door no. 16, walking, looking away',''),46:(7.0,'Door no. 16, eyes down',''),47:(7.5,'Door no. 16, quiet portrait, eyes lowered',''),48:(6.5,'Yellow wall, looking away',''),
49:(6.0,'Walking the street, far',''),50:(6.0,'Walking the street',''),51:(6.5,'Saraf House',''),52:(7.5,'Saraf House, smile',''),53:(7.5,'Saraf House, hand in hair',''),54:(6.5,'Saraf House',''),
55:(6.5,'Walking the street',''),56:(7.0,'Walking, smiling',''),57:(6.0,'Walking, van behind',''),58:(7.5,'Street, hand in hair',''),59:(8.0,'Close, hand in hair, big smile',''),60:(7.0,'Close smile (landscape)',''),
61:(5.0,'Back of her head (landscape)',''),62:(6.0,'Walking, far',''),63:(7.0,'Green trees, walking',''),64:(7.5,'Smile, green street',''),65:(7.5,'Close smile, green street',''),66:(6.5,'Green gate',''),
67:(6.5,'Dress twirl (landscape)',''),68:(6.5,'Dress twirl (landscape)',''),69:(6.0,'Dress twirl (landscape)',''),70:(8.0,'Smelling the flowers',''),71:(8.5,'Smelling the flowers, close',''),72:(9.0,'Smelling the flowers, eyes closed','most nostalgic frame of the shoot'),
73:(8.5,'Flowers, close',''),74:(8.5,'Flower in hair, hand at her ear',''),75:(9.0,'Flower in hair, hand at her ear, eyes lowered',''),76:(9.0,'Flower in hair, sideways glance and smile','sharpest eyes of the garden set'),
77:(7.5,'Garden, eyes closed among the grasses',''),78:(8.0,'Garden, full length, hand in curls',''),79:(7.5,'Garden, holding a flower',''),80:(7.0,'Garden, holding a flower',''),81:(7.0,'Garden, holding a flower',''),82:(6.5,'Red-and-white staircase (tilted)','')}
BC = {0:(7.5,'At the surf, hand on head, smiling',''),1:(6.0,'Surf, wind across her face',''),2:(6.0,'Seated on a log','seated'),3:(7.5,'Leaning on the painted fishing boat',''),4:(7.0,'At the fishing boat',''),5:(6.0,'At the boat (landscape)',''),
6:(5.5,'Seated on the boat edge','seated'),7:(5.5,'Seated on the boat edge','seated'),8:(5.0,'Detail: legs and sandals',''),9:(5.0,'Detail: legs and sandals',''),10:(5.5,'Seated on the boat edge','seated'),11:(6.5,'Seated, sunglasses, close','seated'),
12:(5.0,'Seated on the boat hull, front view','seated front view'),13:(4.5,'Seated on the boat hull, front view','seated front view'),14:(5.0,'Seated on the boat hull','seated front view'),15:(5.0,'Seated on the boat hull','seated front view'),
16:(7.5,'Sunglasses, hand in hair, boats behind','seated, but cropped above the waist'),17:(8.5,'Looking back over her shoulder, sandals in hand','one of her four reference picks'),18:(7.0,'Walking the shore, sandals in hand',''),
19:(8.5,'Laughing in the surf','one of her reference picks'),20:(6.5,'Walking the shore',''),21:(6.5,'Walking the shore',''),22:(6.0,'Shore, far',''),23:(6.0,'Shore, far',''),24:(7.5,'Profile to the sea, sandals in hand','one of her reference picks'),
25:(6.5,'In the foam',''),26:(7.0,'Kicking the foam',''),27:(7.0,'Kicking the foam',''),28:(6.5,'Detail: sandals on the sand, her behind',''),29:(7.5,'Detail: sandals on the sand, her behind',''),30:(7.0,'Detail: sandals on the sand',''),
31:(6.5,'Detail: sandals, her soft behind',''),32:(6.0,'Sandals, her blurred',''),33:(6.5,'Walking toward the sandals',''),34:(7.0,'Walking the shore',''),35:(8.5,'Windswept, sunglasses, big smile, hand in hair',''),
36:(8.0,'Windswept, sunglasses, smile',''),37:(8.0,'Windswept, sunglasses',''),38:(7.0,'Hands in hair, looking away',''),39:(7.0,'Hands in hair, looking away',''),40:(8.0,'Sunglasses, smile, hand in hair',''),41:(8.0,'Sunglasses, smile',''),
42:(5.5,'Detail: feet in the sand',''),43:(5.0,'Detail: feet',''),44:(5.0,'Detail: legs',''),45:(5.0,'Detail: legs',''),46:(6.5,'Seated, back view to the sea',''),47:(8.0,'Seated on the sand looking out to sea','one of her reference picks'),
48:(7.5,'Arms crossed, looking away, surf',''),49:(7.0,'Close, arm across',''),50:(7.0,'Close, smile through her hair',''),51:(9.0,'Eyes closed, wind through her curls','most intimate frame'),52:(8.0,'Wind in her curls, eyes down',''),
53:(6.5,'Kick through the foam (no face)',''),54:(5.0,'Legs in the foam',''),55:(5.0,'Legs in the foam',''),56:(5.0,'Legs walking',''),57:(5.5,'Hair over her face',''),58:(5.5,'Hair over her face',''),59:(5.5,'Walking, hair over face',''),
60:(6.5,'Standing in the surf',''),61:(5.5,'Surf, small',''),62:(5.5,'Surf, small',''),63:(6.5,'Surf, small',''),64:(5.5,'Surf, small',''),65:(5.0,'Bending in the surf',''),66:(5.5,'Splashing',''),67:(5.5,'Splashing',''),
68:(5.0,'Splashing',''),69:(5.5,'Splashing',''),70:(6.5,'Walking out of the surf, smile',''),71:(5.0,'Dune grass, tiny',''),72:(4.5,'Dune grass, tiny (landscape)',''),73:(4.5,'Dune grass, tiny (landscape)',''),74:(4.5,'Dune grass, tiny (landscape)',''),
75:(6.0,'Dune grass',''),76:(6.0,'Dune grass',''),77:(6.0,'Dune grass',''),78:(7.0,'Dune grass under a wide sky',''),79:(6.0,'Dune grass',''),80:(6.0,'Dune grass',''),81:(6.0,'Dune grass',''),
82:(5.5,'Walking the shore, far',''),83:(5.0,'Shore, far',''),84:(5.0,'Shore, far',''),85:(5.0,'Shore, far',''),86:(6.0,'Walking toward the camera',''),87:(6.5,'Walking, looking away',''),
88:(8.5,'Windswept close-up, smile',''),89:(8.0,'Windswept close-up',''),90:(6.0,'Hair over her face',''),91:(6.0,'Hair over her face',''),92:(6.0,'Hair over her face',''),93:(6.0,'Hair over her face',''),94:(7.0,'Close, hair across',''),
95:(8.0,'Smile, hand in hair',''),96:(8.0,'Smile through her curls',''),97:(8.5,'Hand in hair, soft smile to camera',''),98:(7.5,'Hand in hair, eyes half closed',''),99:(7.0,'Twirl on the shore',''),100:(6.5,'Walking the shore',''),
101:(6.0,'Walking the shore',''),102:(7.5,'Reaching toward the camera, smile',''),103:(7.0,'Reaching toward the camera',''),104:(7.0,'Looking back on the shore',''),105:(8.5,'Reaching toward the camera, big smile',''),
106:(7.5,'Reaching toward the camera',''),107:(7.0,'Reaching toward the camera',''),108:(5.0,'Hand sharp, face blurred',''),109:(7.0,'Kick in the surf',''),110:(6.0,'Kick, far',''),111:(6.0,'Kick, far',''),
112:(8.0,'Arms open at the water line',''),113:(6.5,'Kick on the shore',''),114:(5.5,'Kick, far',''),115:(5.5,'Kick, far',''),116:(5.5,'Shore, far',''),117:(6.0,'Running, far',''),118:(6.0,'In the surf, far',''),
119:(7.5,'Running out of the surf, skirt flying',''),120:(8.0,'Laughing in the surf, hair flying',''),121:(5.5,'Surf, back view (landscape)',''),122:(5.5,'Surf, back view (landscape)',''),123:(6.5,'Back view, hand on head',''),
124:(6.5,'Back view, hand on head',''),125:(6.5,'Back view, hand on head',''),126:(5.5,'Detail: hands and rings',''),127:(4.5,'Detail: legs',''),128:(4.5,'Torso only, no face',''),129:(4.5,'Torso only',''),130:(6.5,'Walking in the surf',''),
131:(6.5,'Looking back in the surf',''),132:(6.0,'Seated on the sand, far (landscape)','seated'),133:(6.5,'Seated on the sand, glance over shoulder (landscape)','seated'),134:(6.0,'Seated, back view',''),135:(5.5,'Detail: hand at her ear, face cut',''),
136:(9.0,'Close, wind-blown curls, big smile',''),137:(9.5,'Closest, warmest smile of the shoot','sharp eyes'),138:(7.5,'Holding a hand, looking back, smiling','another person\'s hand in frame'),139:(7.5,'Holding a hand, smiling','another person\'s hand in frame'),
140:(5.0,'Detail: legs in the splash',''),141:(5.0,'Shore, far',''),142:(5.0,'Shore, far',''),143:(4.5,'Shore, tiny (landscape)',''),144:(4.5,'Surf, tiny (landscape)',''),145:(4.5,'Surf, tiny (landscape)',''),
146:(5.0,'Surf, small (landscape)',''),147:(5.0,'Surf, small (landscape)',''),148:(6.0,'Surf, looking back (landscape)',''),149:(5.0,'Surf, small (landscape)',''),150:(5.0,'Surf, small (landscape)',''),151:(5.0,'Surf (landscape)',''),152:(4.5,'Surf, small (landscape)','')}
ADJ = {'IMG_3790':.5,'IMG_3977':.5,'IMG_3975':0,'IMG_3974':-.5,'IMG_4020':0,'IMG_4029':.5,'IMG_3882':0,'IMG_3881':-.5,'IMG_2857':0,'IMG_2853':-.5,'IMG_2866':0,'IMG_2888':0,'IMG_2956':0,'IMG_3270':0,'IMG_3265':0,'IMG_3127':0,'IMG_3101':0,'IMG_3041':.5,'IMG_3154':0,'IMG_2902':0}
# The French colony camera photos and the White Town edits are the same outing (same pink dress, two cameras).
# Set-ups of the camera photos that are already used through the photographer's frames of the same place:
SETUP_FC = {}
for rng, txt in [(range(70, 74), 'same set-up as French Town Reel DSC07962 (smelling the flowers)'),
                 (range(74, 77), 'same set-up as French Town Reel DSC07970 (flower in hair)'),
                 (range(77, 82), 'same place as White Town carousel DSC07984 (leafy street garden)'),
                 (list(range(30, 32)) + list(range(44, 48)), 'same place as White Town carousel DSC07901/07903/07908 (door no. 16)'),
                 (range(82, 83), 'same place as French Town Reel DSC08038/08048 (staircase)'),
                 (range(22, 28), 'likely the same avenue as French Town Reel DSC07926 (white railings, lamp posts)')]:
    for i in rng: SETUP_FC[i] = txt
rows = []
for proj, scores, shoot, src in [('VAISHNAVI_PROJECT', FC, 'French colony (pink dress)', 'Drive "french colony" / jpeg'), ('VAISHNAVI_BEACH_PROJECT', BC, 'Beach (red top)', 'Drive "beach" / jpeg')]:
    B = json.load(open(R + proj + '/ANALYSIS/bursts.json')); Q = {r['filename']: r for r in csv.DictReader(open(R + proj + '/REPORTS/quality_metrics.csv'))}
    C = {r['filename']: r['cls'] for r in csv.DictReader(open(R + proj + '/REPORTS/classification.csv'))}
    for i, b in enumerate(B):
        base, what, note = scores[i]; tr = {f: float(Q[f]['tech_rel'] or 0) for f in b}; best = max(b, key=tr.get)
        used = [f[:-4] for f in b if f[:-4] in NOW]
        for f in b:
            s = f[:-4]; sc = base + ADJ.get(s, 0) - (0 if f == best else 0.5 + round((1 - tr[f]) * 3) / 2)
            n = [note] if note else []
            if C[f] == 'SOLO_WITH_BACKGROUND_PERSON': n.append('bystander in frame')
            if s in DISLIKE: sc = min(sc, 4.0); n.append('she asked never to use this one')
            elif s in SEATED_FRONT: n.append('seated front view: she prefers to avoid')
            if f == best and len(b) > 1: n.append('best of its burst')
            cov = NOW.get(s) or (f'same moment as {", ".join(used)} (used)' if used else ('earlier version only' if s in OLD else 'not used'))
            if proj == 'VAISHNAVI_PROJECT' and i in SETUP_FC and cov in ('not used', 'earlier version only'):
                if cov == 'earlier version only': n.append('used in an earlier version only')
                cov = SETUP_FC[i]
            rows.append(dict(photo=s, score=round(max(sc, 3.5), 1), shoot=shoot, src=src, moment=f'{shoot.split()[0][:2].upper()}#{i}', what=what,
                             face=Q[f]['face_sharp'], cov=cov, notes='; '.join(x for x in n if x)))
# White Town: scores from the earlier full review (Vaishnavi_White_Town_Carousel/RANKING.md)
for line in open(R + 'Vaishnavi_White_Town_Carousel/RANKING.md'):
    m = re.match(r'\| \d+ \| (DSC\d{5}) \| ([\d.]+) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| [^|]* \| ([^|]*) \|', line)
    if not m: continue
    s, sc, fs, loc, chk, note = [x.strip() for x in m.groups()]
    cov = NOW.get(s) or ({'DSC07983': 'same moment as DSC07984 (used)', 'DSC07985': 'same moment as DSC07984 (used)', 'DSC07958': 'same moment as DSC07962 (used)',
                          'DSC08127': 'same moment as DSC08126 (used)', 'DSC07967': 'same set-up as DSC07970 (used)', 'DSC07968': 'same set-up as DSC07970 (used)',
                          'DSC07966': 'same set-up as DSC07970 (used)'}.get(s) or ('earlier version only' if s in OLD else 'not used'))
    rows.append(dict(photo=s, score=float(sc), shoot='White Town (photographer edits)', src='Drive "Shree white town pic"', moment='WT', what=loc, face=fs, cov=cov, notes=note))
rows.append(dict(photo='IMG_2853 (edit)', score=7.5, shoot='Beach (photographer edit)', src='Drive "Shree photo"', moment='BE#17', what='Looking back over her shoulder, sandals in hand',
                 face='', cov='same moment as IMG_2857 (used)', notes='photographer\'s edit of camera frame IMG_2853; a small figure at the right edge needs cropping'))
rows.sort(key=lambda r: (-r['score'], r['shoot'], r['photo']))
for k, r in enumerate(rows, 1): r['rank'] = k
json.dump(rows, open(OUT + 'ranking.json', 'w'), indent=1)
with open(OUT + 'ranking.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, ['rank', 'photo', 'score', 'shoot', 'what', 'cov', 'notes', 'face', 'moment', 'src']); w.writeheader(); w.writerows(rows)
print(len(rows)); import collections; print(collections.Counter(r['shoot'] for r in rows))
