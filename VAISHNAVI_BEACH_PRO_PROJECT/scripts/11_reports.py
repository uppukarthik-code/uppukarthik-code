"""Source/classification report, selection table, selected contact sheet (beach, photographer edits)."""
import os, sys, json, csv, hashlib, collections
sys.path.insert(0, os.path.dirname(__file__)); from contact_sheet import sheet
P = sys.argv[1]; A = os.path.join(P, 'ANALYSIS'); SR = '/home/user/SOURCE_ROOT/set3/photo123'
rows = list(csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv')))); cl = {r['filename']: r['cls'] for r in rows}; cnt = collections.Counter(cl.values())
SEL = json.load(open(os.path.join(A, 'selects.json')))
L = ['# Sources and classification (beach, photographer edits)', '',
     'Source: Drive folder **"Shree photo 123"** (shortcut inside "Photos"), downloaded read-only and MD5-verified: **122 JPEGs**, Canon EOS R8 + RF50mm F1.8 STM, '
     'edited by the photographer in Lightroom Classic. They are edits of frames from the same beach shoot as the RAW beach set (same IMG numbers). '
     'The 40 files in "Shree photo" have the same names and are exports of the same edits: 12 are pixel-identical, the other 28 differ by a mean of under 0.01 levels (99.9% of pixels within 2 of 255, no colour shift) - a re-export, not a different edit. "Shree photo 123" is therefore the single source.', '',
     '**Her references:** the 4 beach photos Vaishnavi sent are these photographer edits (IMG_2857, 2866, 2888, 2956 - mean difference under 1 level of 255 after resizing, '
     'against 12-32 for every other candidate, including the camera originals). The three she sent later match IMG_2989, 3139 and 3167 the same way (0.5-0.9 vs 5.9+).', '',
     '**Classification:** each file carries the class of its camera original from the reviewed beach classification (outfit-based, no face recognition, 230 manual overrides). '
     'The photographer\'s crops do not add people.', '', '| Class | Frames |', '|---|---|'] + [f'| {c} | {cnt.get(c, 0)} |' for c in ('VAISHNAVI_SOLO', 'WITH_OTHERS', 'OTHER_SUBJECT', 'NO_PERSON')]
L += ['', 'Two creative variants were not used because they break the set\'s look: IMG_3082 (black and white) and IMG_3085 (lilac tint).']
open(os.path.join(P, 'REPORTS', 'phase1_classification_report.md'), 'w').write('\n'.join(L) + '\n')
car = {l['source']: l['slide'] for l in json.load(open(os.path.join(P, 'REPORTS', 'carousel_plan.json')))}
reel = {s['source']: s['shot'] for s in json.load(open(os.path.join(P, 'REPORTS', 'reel_storyboard.json')))['shots']}
REF = {'IMG_2857.jpg', 'IMG_2866.jpg', 'IMG_2888.jpg', 'IMG_2956.jpg', 'IMG_2989.jpg', 'IMG_3139.jpg', 'IMG_3167.jpg'}
SWAP = {'IMG_2845.jpg': '2847 (sunglasses at the boats)', 'IMG_2913.jpg': '2905 (sandals still-life)', 'IMG_3139.jpg': '2971 (kick through the foam)', 'IMG_3167.jpg': '3154 (arms open at the water line)', 'IMG_2989.jpg': 'new: her pick, added',
        'IMG_3181.jpg': '3180 (running out of the surf)', 'IMG_3127.jpg': '3128 (reaching to camera)', 'IMG_3031.jpg': '3039 (dune grass)', 'IMG_3270.jpg': '3265 (carousel close-up; 3270 was already the cover)'}
M = ['# Selection', '', 'Same story as the RAW beach set. All seven beach photos Vaishnavi picked (her first four references plus 2989, 3139 and 3167, sent later) are in both the carousel and the Reel; they replaced my own picks 3101, 3154 and 2902 in the carousel. Where the photographer did not edit a frame I had picked, the nearest edited frame of the same moment replaces it.', '',
     '| Frame | Her pick | Replaces (RAW set) | Carousel | Reel |', '|---|---|---|---|---|']
M += [f"| {f} | {'yes' if f in REF else '-'} | {SWAP.get(f, '-')} | {car.get(f, '-')} | {reel.get(f, '-')} |" for f in SEL]
open(os.path.join(P, 'REPORTS', 'selection.md'), 'w').write('\n'.join(M) + '\n')
sheet(SEL, os.path.join(A, 'thumbs_raw'), os.path.join(P, 'SELECTED', 'selected_contact_sheet.jpg'), cols=9, cell=280, title=f'Selected frames ({len(SEL)}) - photographer edits as delivered')
with open(os.path.join(P, 'SELECTED', 'selected.csv'), 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['filename', 'class', 'her_pick', 'carousel_slide', 'reel_shot', 'md5_source'])
    for f in SEL: w.writerow([f, cl[f], f in REF, car.get(f, ''), reel.get(f, ''), hashlib.md5(open(os.path.join(SR, f), 'rb').read()).hexdigest()])
bad = [f for f in SEL if hashlib.md5(open(os.path.join(P, 'EDITED_PHOTOS', '_natural_no_reshape', f.replace('.jpg', '_edit.jpg')), 'rb').read()).digest() != hashlib.md5(open(os.path.join(SR, f), 'rb').read()).digest()]
print('natural copies identical to source:', not bad, bad, '| classes of selects:', collections.Counter(cl[f] for f in SEL))
