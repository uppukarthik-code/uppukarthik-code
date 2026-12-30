"""Phase 1 report (beach set): counts and frame runs per class, from REPORTS/classification.csv."""
import os, sys, csv, collections
P = sys.argv[1]
rows = list(csv.DictReader(open(os.path.join(P, 'REPORTS', 'classification.csv'))))
cnt = collections.Counter(r['cls'] for r in rows); man = sum(r['note'].startswith('MANUAL') for r in rows)
def runs(fs):
    ks = sorted((f[:4], int(f[4:8])) for f in fs); groups = []
    for k in ks:
        if groups and groups[-1][1][0] == k[0] and groups[-1][1][1] + 1 == k[1]: groups[-1][1] = k
        else: groups.append([k, k])
    return ', '.join(str(a[1]) if a == b else f'{a[1]}-{b[1]}' for a, b in groups)
L = ['# Phase 1 - Classification report (beach set)', '',
     'Source: Google Drive `beach` folder (shared link), downloaded read-only: **1122 JPEGs** - 989 from a Canon EOS R8 + RF50mm F1.8 STM '
     '(IMG_2779-3767) and 133 from a Canon EOS 5D Mark III (369A1052-1230, EF24-105mm f/4L and EF50mm f/1.8). The CR3 RAW files of the '
     f'{cnt["VAISHNAVI_SOLO"] + cnt["SOLO_WITH_BACKGROUND_PERSON"]} Vaishnavi frames were downloaded from the `raw` folder and used for the edits. '
     'The two camera clocks disagree (and do not look like local time), so no shooting times are claimed.', '',
     '## Method (no face recognition)',
     '1. **Orientation** - R8: Canon MakerNote `AutoRotate`; 5D Mark III: EXIF Orientation.',
     '2. **People** - YOLO11m-seg person segmentation and YOLO11s-pose keypoints (detection only, no identity model).',
     '3. **Outfit** - Vaishnavi wears a solid red top and a white floral skirt; the second woman on the shoot wears a red floral dress. '
     'Red and white pixel shares are measured inside each person\'s mask, in the upper (20-45 %) and lower (45-70 %) bands of the mask and over the whole body; '
     'a red top over a mostly white lower half = Vaishnavi, red top and bottom = the other woman.',
     f'4. **Visual review** of every class on contact sheets (`ANALYSIS/sheets`, `ANALYSIS/overview`); {man} manual overrides, each with its reason in the CSV `note` column '
     '(seated and back views, wind-blown skirts and the 5D frames needed most of them).', '',
     '## Counts', '| Class | Frames |', '|---|---|']
for c in ('VAISHNAVI_SOLO', 'SOLO_WITH_BACKGROUND_PERSON', 'WITH_OTHERS', 'OTHER_SUBJECT', 'NO_PERSON', 'UNSURE'):
    L.append(f'| {c} | {cnt.get(c, 0)} |')
L += ['', '## Frame runs (last 4 digits; 5D Mark III frames are 369Axxxx)']
for c, lab in (('VAISHNAVI_SOLO', 'VAISHNAVI_SOLO'), ('SOLO_WITH_BACKGROUND_PERSON', 'SOLO_WITH_BACKGROUND_PERSON (not used)'),
               ('WITH_OTHERS', 'WITH_OTHERS (never used)'), ('NO_PERSON', 'NO_PERSON'), ('OTHER_SUBJECT', 'OTHER_SUBJECT (excluded)')):
    fs = [r['filename'] for r in rows if r['cls'] == c]
    if fs: L.append(f'- **{lab}:** {runs(fs)}')
open(os.path.join(P, 'REPORTS', 'phase1_classification_report.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[-5:])[:1500])
