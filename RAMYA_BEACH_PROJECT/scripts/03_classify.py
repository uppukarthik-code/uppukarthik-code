"""Ramya beach classification from manual visual review of review sheets (no face recognition).
Ranges list frames verified on ANALYSIS/sheets/review_*.jpg and ANALYSIS/sheets/verify_*.jpg."""
import csv, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
pre = {r['filename']: r for r in csv.DictReader(open(ROOT/'ANALYSIS/presort.csv'))}
def rng(prefix, a, b): return [f'{prefix}{n}.JPG' for n in range(a, b+1)]
D, R = '369A', 'IMG_'
SOLO = (rng(D,1061,1101)+rng(D,1149,1154)+rng(D,1205,1208)+rng(R,3274,3300)+rng(R,3304,3305)
        +rng(R,3307,3389)+rng(R,3445,3542))
KIDS = ([f'{D}{n}.JPG' for n in (1109,1111,1112,1113,1114,1115,1139,1141,1143,1144,1145)]
        +rng(D,1155,1158)+rng(D,1160,1166)+rng(R,3238,3239)+rng(R,3244,3255)
        +rng(R,3406,3420)+rng(R,3422,3442)+[f'{R}3557.JPG']+rng(R,3560,3584)+rng(R,3612,3635)+rng(R,3688,3696))
# frames inside those ranges that review showed are NOT Ramya-only/Ramya+kids
EXCL = {f'{R}{n}.JPG': 'VAISHNAVI' for n in (3390,3391,3394,3395,3398,3399,3400,3401,3402,3403,3404,3405,3356,3357)}
EXCL.update({f'{R}3421.JPG': 'WITH_MAN'})
EXCL.update({f'{D}1076.JPG': 'RAMYA_SOLO_BG', f'{D}1078.JPG': 'RAMYA_SOLO_BG', f'{D}1149.JPG': 'RAMYA_SOLO_BG',
             f'{R}3513.JPG': 'RAMYA_SOLO_BG', f'{R}3514.JPG': 'RAMYA_SOLO_BG', f'{R}3516.JPG': 'RAMYA_SOLO_BG', f'{R}3515.JPG': 'RAMYA_SOLO_BG'})
KIDS_ONLY = [f'{D}{n}.JPG' for n in list(range(1102,1109))+[1129,1134]] + rng(R,3739,3757)
cls = {}
for f in pre:
    c = 'NOT_RAMYA'
    if f in SOLO: c = 'RAMYA_SOLO'
    if f in KIDS: c = 'RAMYA_WITH_KIDS'
    if f in KIDS_ONLY: c = 'KIDS_ONLY'
    if f in EXCL: c = EXCL[f]
    cls[f] = c
json.dump(cls, open(ROOT/'ANALYSIS/overrides.json','w'), indent=0)
with open(ROOT/'REPORTS/classification.csv','w',newline='') as fh:
    w = csv.writer(fh); w.writerow(['filename','class','presort_group'])
    for f in sorted(cls): w.writerow([f, cls[f], pre[f]['group']])
from collections import Counter
print(Counter(cls.values()))
# frames placed in Ramya classes that presort had flagged as containing the white-skirt outfit
sus = [f for f,c in cls.items() if c.startswith('RAMYA') and pre[f]['group']=='HAS_V']
print('HAS_V inside Ramya ranges:', len(sus), sus)
