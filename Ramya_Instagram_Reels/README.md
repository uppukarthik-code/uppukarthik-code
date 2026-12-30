# Ramya: Instagram Reels (4K masters)

| File | What it is |
|---|---|
| `01_Ramya_By_The_Sea_Final_4K.mp4` | 24.0 s. A cinematic family beach diary: her solo portraits, the baby, both children, play in the surf, walking away together |
| `02_Ramya_White_Town_Final_4K.mp4` | 22.5 s. A 1990s French travel postcard: flower, street, garden, doorway, staircase, camera, profile, doorway ending |
| `Shot_Selection_Report.md` | Source analysis, the resolution question, what was chosen and dropped and why, limitations |
| `Beach_Edit_Configuration.md` / `White_Town_Edit_Configuration.md` | Timeline, speeds, transitions, grade and protections, resolution budget, export, captions |
| `Music_Cue_Sheet.md` | Song preferences, which section to use, every cut time, how to lay the song in |
| `Music_Guides/` | Click tracks on the 80 BPM grid (accent on each cut) |
| `Contact_Sheets/` | Source and final sheets (every 0.5 s, plus the frames on either side of each cut) |
| `analysis/qc_report.md` | Automated QC: **Overall PASS** for both |

**Both files are a single master each:**
- 2160x3840, 30 fps
- H.265/HEVC Main 10 (yuv420p10le, `hvc1`), about 45 Mbps
- Rec.709 SDR
- AAC 48 kHz (silent placeholder; encoder set to 320 kbps)
- faststart

No other resolutions were made.

**Built from the full-resolution finished photographs** (4000x6000 and 5304x7952), not by upscaling the source reels. Every shot has at least 1.06 source pixels per output pixel.

**Rebuild** (about 8 minutes per reel on 4 cores):
```
python3 scripts/render_reel.py scripts/beach_config.json
python3 scripts/render_reel.py scripts/white_town_config.json
python3 scripts/qc.py
```

**Note:** the two 4K masters (125–136 MB each) are over GitHub's 100 MB file limit, so they are git-ignored and delivered directly rather than committed.
