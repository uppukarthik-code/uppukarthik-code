# Ramya: every photo in the Drive, ranked and checked against her Reels and carousels

- `RANKING.md`: the summary, the 24 best photos, the best ones not used yet (including the best at places not used anywhere), and the full ranking of all 790 photos of her, each with its coverage.
- `ranking.csv`: the same table, sortable.
- `best_24_contact_sheet.jpg`: the 24 best, labelled USED / same moment / same place / earlier only / NOT USED.
- `scripts/fc_metrics.py`: capture times, bursts and face sharpness for her 370 French colony camera photos (new in this check).
- `scripts/rank_all.py`, `scripts/write_report.py`: rebuild the ranking from the read-only originals and the earlier review data.

Nothing in the Drive or in SOURCE_ROOT was changed. No face recognition was used.
