"""Duplicate/rejection report, ranking with reasons, selected contact sheet."""
import os, sys, json, csv
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS')
Q = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'quality_metrics.csv')))}
B = json.load(open(os.path.join(A, 'bursts.json'))); best = set(json.load(open(os.path.join(A, 'burst_best.json'))))
SEL = json.load(open(os.path.join(A, 'selects.json'))); rot = json.load(open(os.path.join(A, 'rotation.json')))
cls = {r['filename']: r for r in csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))}
L = ['# Near-duplicates and rejections', '', f'{len(Q)} Vaishnavi frames (solo + background-person, with quality metrics) grouped into {len(B)} bursts by perceptual hash '
     '(pHash distance <= 14 between consecutive frames, < 20 s apart). Within each burst the technically best frame (face sharpness from '
     'pose-keypoint face box, penalised for clipped highlights / clipped dress) is kept; variants with a genuinely different expression or pose '
     'were kept by eye (see "kept variant").', '',
     '| Burst | Frames | Technical best | Rejected (rel. face sharpness) |', '|---|---|---|---|']
for i, b in enumerate(B, 1):
    keep = [f for f in b if f in best]; rej = [f for f in b if f not in best]
    L.append(f"| {i} | {b[0][4:8]}-{b[-1][4:8]} ({len(b)}) | {', '.join(k[4:8] for k in keep)} | " +
             (', '.join(f"{f[4:8]}{' (kept variant)' if f in SEL else ''} ({Q[f]['tech_rel']})" for f in rej) or '-') + ' |')
L += ['', '## Other exclusions', '- **OTHER_SUBJECT (513):** other people on the beach, mainly the second woman (red floral dress) - never used.',
      '- **WITH_OTHERS (107):** Vaishnavi together with other people - never used.',
      '- **SOLO_WITH_BACKGROUND_PERSON (6):** 3594-3599 (a hand / person entering at the left edge) - not used.',
      '- **NO_PERSON (13):** scene frames (5D Mark III) - not needed; the sandals still-life and the dune shot carry the atmosphere.',
      '- Burst variants were rejected for soft focus on the face, blinks, hair across the eyes, or a weaker expression than the kept frame.']
open(os.path.join(P, 'REPORTS', 'duplicates_and_rejections.md'), 'w').write('\n'.join(L) + '\n')
RANK = [
 ('Hero (carousel slide 1)', 'IMG_2857.JPG', 'Looking back over her shoulder with sandals in hand, surf behind - one of the four reference frames she chose.'),
 ('Climax / Reel cover', 'IMG_3270.JPG', 'Closest, warmest smile of the shoot, curls in the wind, sharp eyes; the face sits safely inside the 4:5 grid crop.'),
 ('Best candid', 'IMG_2866.JPG', 'Laughing in the surf - one of her reference frames; Reel hook.'),
 ('Best close-up', 'IMG_2966.JPG', 'Eyes closed, wind through her curls - the most intimate frame.'),
 ('Best close-up (alt)', 'IMG_3265.JPG', 'Wind-blown curls and a big smile, three seconds before the cover frame.'),
 ('Best environmental', 'IMG_2834.JPG', 'Seated on the painted fishing-boat hull, direct smile - colour and place.'),
 ('Establishing', 'IMG_2790.JPG', 'Leaning on the fishing boat, full figure - opens the location.'),
 ('Environmental (alt)', 'IMG_2847.JPG', 'Sunglasses and hand in hair against the boats.'),
 ('Best detail', 'IMG_2905.JPG', 'Her sandals left on the sand with her as a soft shape behind - a still-life with a person in it.'),
 ('Detail (motion)', 'IMG_2971.JPG', 'A kick through the foam - energy beat for the Reel.'),
 ('Movement', 'IMG_3180.JPG', 'Running out of the surf, skirt flying - match cut from the kick.'),
 ('Full length', 'IMG_3154.JPG', 'Arms open at the water line - freedom, full outfit.'),
 ('Candid', 'IMG_3128.JPG', 'Reaching toward the camera, playful.'),
 ('Portrait', 'IMG_3101.JPG', 'Hand in her hair, soft smile to camera.'),
 ('Breath / space', 'IMG_3039.JPG', 'Alone on the dune grass under a wide sky - lets the Reel breathe.'),
 ('Quiet', 'IMG_2956.JPG', 'Seated on the sand looking out to sea, back view - one of her reference frames.'),
 ('Closing', 'IMG_2888.JPG', 'Profile to the sea with sandals in hand - one of her reference frames; closes carousel and Reel.'),
 ('Alternate (edited, not placed)', 'IMG_3223.JPG', 'Seated on the sand glancing over her shoulder, wide sky - edited as a spare; overlaps with 2956 in mood.'),
]
M = ['# Ranking and selection', '', 'Ranking combines the technical metrics (REPORTS/quality_metrics.csv: face sharpness, exposure, clipping) with a visual read of expression, gesture, light and background on the review sheets.', '',
     '| Role | Frame | Face sharpness (rel. in burst) | Why |', '|---|---|---|---|']
M += [f"| {r} | {f} | {Q[f]['tech_rel']} | {w} |" for r, f, w in RANK]
M += ['', '**Reference frames:** the four beach photos Vaishnavi chose were matched to IMG_2857, 2866, 2888 and 2956 (perceptual hash, confirmed visually); all four are in the carousel and the Reel, and the grade was matched to her reference edits (see README).']
open(os.path.join(P, 'REPORTS', 'ranking.md'), 'w').write('\n'.join(M) + '\n')
os.makedirs(os.path.join(P, 'SELECTED'), exist_ok=True)
sheet(SEL, os.path.join(A, 'thumbs_raw'), os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=8, cell=300, rot=rot, title=f'Selected frames ({len(SEL)}) - originals, upright')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'role'])
    for r, f, _ in RANK: w.writerow([f, cls[f]['cls'], r])
print('ok')
