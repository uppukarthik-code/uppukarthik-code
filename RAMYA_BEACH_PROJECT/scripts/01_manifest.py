"""Source manifest for Ramya beach frames: rows of the shared beach manifest (read-only SOURCE_ROOT) + class."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; V = ROOT.parent/'VAISHNAVI_BEACH_PROJECT'
cls = json.load(open(ROOT/'ANALYSIS/overrides.json'))
rows = [r for r in csv.DictReader(open(V/'REPORTS/source_manifest.csv'))]
keep = [dict(r, cls=cls[r['filename']]) for r in rows if cls.get(r['filename'], '').startswith('RAMYA')]
with open(ROOT/'REPORTS/source_manifest.csv', 'w', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(keep[0])); w.writeheader(); w.writerows(keep)
print(len(keep), 'Ramya frames in manifest of', len(rows))
