"""Ramya, beach: automatic pre-sort of every beach frame from the beach-set detections (YOLO seg, outfit colours, no identity model).
Per person: V = Vaishnavi's outfit (red top over white floral skirt), R = red floral dress (Ramya), ? = other.
Kid-sized = person box height < 0.62 x the tallest adult in the frame. Output is only a pre-sort; the visual review decides."""
import os, sys, json, csv, collections
P = sys.argv[1]; B = '/home/user/uppukarthik-code/VAISHNAVI_BEACH_PROJECT'
D = json.load(open(f'{B}/ANALYSIS/detections.json'))
def outfit(p):
    tr, br, bw = p.get('top_red', 0), p.get('bot_red', 0), p.get('bot_white', 0); r, w = p.get('red', 0), p.get('white', 0); wr = w / (r + 1e-3)
    if tr >= 0.20 and bw >= 0.18 and br < 0.6 * tr: return 'V'
    if r >= 0.10 and w >= 0.06 and 0.25 <= wr <= 3.0: return 'V'
    if r >= 0.10 and wr < 0.20: return 'R'
    return '?'
rows = []
for f, d in sorted(D.items()):
    ps = [p for p in d['persons'] if p['conf'] >= 0.4 and p['area'] >= 0.002]
    rot = d['rot']; H = lambda p: (p['box'][3] - p['box'][1]) if rot in (0, 180) else (p['box'][2] - p['box'][0])
    labs = [outfit(p) for p in ps]; hs = [H(p) for p in ps]; hmax = max(hs) if hs else 0
    kid = [h < 0.62 * hmax for h in hs]
    adults_other = sum(1 for l, k in zip(labs, kid) if l == '?' and not k)
    g = ('NONE' if not ps else 'HAS_V' if 'V' in labs else 'R_ONLY' if labs == ['R'] else 'R_KIDS' if 'R' in labs and adults_other == 0 else 'R_ADULT' if 'R' in labs else 'NO_R')
    rows.append(dict(filename=f, group=g, persons=' '.join(l + ('k' if k else '') for l, k in zip(labs, kid))))
with open(os.path.join(P, 'ANALYSIS', 'presort.csv'), 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(collections.Counter(r['group'] for r in rows))
