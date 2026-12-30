"""Ramya (White Town): reuse the outfit-based classification of the shared Sony folder (YOLO seg masks, blue print dress vs pink
tie-dye dress, plus manual overrides; no face recognition) from VAISHNAVI_WHITE_TOWN_PROJECT and relabel it for Ramya.
All 28 blue-dress frames were re-checked by eye on ANALYSIS/ramya_candidates.jpg: every one is Ramya alone. No kids in this set."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; V = ROOT.parent/'VAISHNAVI_WHITE_TOWN_PROJECT'
MAP = {'OTHER_SUBJECT': 'RAMYA_SOLO', 'WITH_OTHERS': 'WITH_OTHERS (excluded)', 'VAISHNAVI_SOLO': 'VAISHNAVI (excluded)',
       'SOLO_WITH_BACKGROUND_PERSON': 'VAISHNAVI (excluded)'}
rows = []
for r in csv.DictReader(open(V/'REPORTS/classification.csv')):
    rows.append(dict(filename=r['filename'], cls=MAP.get(r['cls'], r['cls'] + ' (excluded)'), source_cls=r['cls'], main_blue=r['main_blue'], main_pink=r['main_pink'], note=r['note']))
with open(ROOT/'REPORTS/classification.csv', 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections; print(collections.Counter(r['cls'] for r in rows))
