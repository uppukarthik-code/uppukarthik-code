"""Duplicate/rejection report, ranking with reasons, selected contact sheet."""
import os, sys, json, csv
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS')
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
B = json.load(open(os.path.join(A, 'bursts.json'))); best = set(json.load(open(os.path.join(A, 'burst_best.json'))))
SEL = json.load(open(os.path.join(A, 'selects.json'))); rot = json.load(open(os.path.join(A, 'rotation.json')))
cls = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))}
L = ['# Near-duplicates and rejections', '', f'{len(Q)} Vaishnavi frames (solo + background-person) grouped into {len(B)} bursts by perceptual hash '
     '(pHash distance <= 14 between consecutive frames, < 20 s apart). Within each burst the technically best frame (face sharpness from '
     'pose-keypoint face box, penalised for clipped highlights / clipped dress) is kept; variants with a genuinely different expression or pose '
     'were kept by eye (see "kept variant").', '',
     '| Burst | Frames | Technical best | Rejected (rel. face sharpness) |', '|---|---|---|---|']
for i, b in enumerate(B, 1):
    keep = [f for f in b if f in best]; rej = [f for f in b if f not in best]
    L.append(f"| {i} | {b[0][4:8]}-{b[-1][4:8]} ({len(b)}) | {', '.join(k[4:8] for k in keep)} | " +
             (', '.join(f"{f[4:8]}{' (kept variant)' if f in SEL else ''} ({Q[f]['tech_rel']})" for f in rej) or '-') + ' |')
L += ['', '## Other exclusions', '- **OTHER_SUBJECT (370):** second woman (indigo printed dress) - never used.',
      '- **WITH_OTHERS (4):** 3918, 3947, 3948, 3964 - never used.',
      '- **SOLO_WITH_BACKGROUND_PERSON (24):** usable only if the person can be cropped out. Only IMG_3768 is used, as a head-and-shoulders crop starting right of the bystander; '
      'the cup could not be kept without including him.',
      '- **3872/3873/3874** (lamp-post hand, soft focus on face) - focus on hand, face soft: rejected for portraits, 3871 used as the detail.',
      '- **3805/3806** (face sharpness 0.13-0.15 of burst best) - motion/focus miss.',
      '- **3896** - face turned away into hair.']
open(os.path.join(P, 'REPORTS', 'duplicates_and_rejections.md'), 'w').write('\n'.join(L) + '\n')
RANK = [
 ('Hero portrait', 'IMG_3977.JPG', 'Sharpest eyes in the garden set, flower in hair, warm sideways glance and smile; clean bokeh of palms and the colony behind.'),
 ('Best close-up (climax)', 'IMG_3975.JPG', 'Same gesture as the hero with eyes lowered - intimate, ideal for the slow push at the Reel climax.'),
 ('Best close-up (flower)', 'IMG_3969.JPG', 'Smelling the frangipani: eyes closed, soft background, the most "nostalgic" frame of the shoot.'),
 ('Best full length', 'IMG_4029.JPG', 'Whole dress and sandals, hand in curls, grasses framing the foreground - the editorial garden image.'),
 ('Best full length (street)', 'IMG_3882.JPG', 'Lamp post and white railings, dress hem in motion, open smile.'),
 ('Best candid', 'IMG_3790.JPG', 'Genuine laugh against the mural, hand in hair.'),
 ('Best cafe moment', 'IMG_3768.JPG', 'Only cafe frame of the shoot; glasses and a broad smile under the fairy lights. Usable only as a tight crop (bystander).'),
 ('Best environmental', 'IMG_3889.JPG', 'Carved door no. 16 - architecture, colour and full figure.'),
 ('Best detail', 'IMG_3871.JPG', 'Rings and the amber + black bead bracelets on the blue lamp post.'),
 ('Best detail (hands)', 'IMG_4041.JPG', 'Hands holding a flower, eyes down - quiet and candid.'),
 ('Best calm closing', 'IMG_4020.JPG', 'Eyes closed in the garden, small in the frame among the grasses - lets the Reel breathe out.'),
 ('Supporting', 'IMG_3974.JPG', 'Match cut partner for the hero (same hand-at-ear pose).'),
 ('Supporting', 'IMG_4015.JPG', 'Atmosphere: palms and grasses, she is small in the frame - Reel establishing shot.'),
 ('Supporting', 'IMG_4033.JPG', 'Flower in hair, hand in curls - medium beat between full-length and street.'),
 ('Supporting', 'IMG_3942.JPG', 'Walking the street, hand in hair - match cut from the mural laugh.'),
 ('Supporting', 'IMG_3925.JPG', 'Quiet portrait at the carved door - eyes lowered.'),
]
M = ['# Ranking and selection', '', 'Ranking combines the technical metrics (REPORTS/quality_metrics.csv: face sharpness, exposure, clipping) with a visual read of expression, gesture, light and background on the review sheets.', '',
     '| Role | Frame | Face sharpness (rel. in burst) | Why |', '|---|---|---|---|']
M += [f"| {r} | {f} | {Q[f]['tech_rel']} | {w} |" for r, f, w in RANK]
M += ['', '**Strong alternates (not used):** 3791 (laugh, eyes squinted), 3881 (lamp post, mid-blink risk), 3936-3937 (Saraf House street), 3956-3957 (landscape, dress twirl), 3968/3970-3972 (flower burst variants), 4019/4021/4022 (eyes-closed variants), 4040/4043 (flower in hands variants), 4065-4074 (red-and-white staircase, tilted framing).',
      '', '**No person-free B-roll exists** in the Vaishnavi set; architecture is carried by environmental portraits.']
open(os.path.join(P, 'REPORTS', 'ranking.md'), 'w').write('\n'.join(M) + '\n')
os.makedirs(os.path.join(P, 'SELECTED'), exist_ok=True)
sheet(SEL, os.path.join(A, 'thumbs_raw'), os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=8, cell=300, rot=rot, title='Selected frames (16) - originals, upright')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'role'])
    for r, f, _ in RANK: w.writerow([f, cls[f]['cls'], r])
print('ok')
