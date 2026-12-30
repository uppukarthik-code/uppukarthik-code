# Vaishnavi: Instagram Reels (4K masters)

| File | What it is |
|---|---|
| `01_Vaishnavi_Wind_and_Red_Beach_4K.mp4` | 22.0 s. "Wind and Red": editorial, windswept beach portraiture. Red top against a steel-blue sea, 90 BPM pulse |
| `02_Vaishnavi_Pink_Bougainvillea_French_Town_4K.mp4` | 20.8 s. "Pink Bougainvillea": soft, pastel, dreamy French Town. Highlight bloom, 72 BPM pulse, fade to cream |
| `Shot_Selection_Report.md` | Which source videos were found and why these two, footage type, what was chosen and dropped, limitations |
| `Beach_Edit_Configuration.md` / `French_Town_Edit_Configuration.md` | Timeline, speeds, transitions, individual grade profile, resolution budget, export, captions |
| `Music_Cue_Sheet.md` | Five songs per reel (best plus four alternatives), which section to use, every cut time, three captions each |
| `Music_Guides/` | Click tracks on each reel's grid (accent on cuts) |
| `Contact_Sheets/` | Source and final sheets, plus the frames on either side of each cut |
| `analysis/qc_report.md` | Automated QC |

**Both files are a single master each:**
- 2160x3840, 30 fps
- HEVC Main 10 (yuv420p10le, `hvc1`), about 45 Mbps
- Rec.709 SDR
- AAC 48 kHz (silent placeholder; encoder set to 320 kbps)
- faststart

No other versions were made. The masters (about 120 MB each) are over GitHub's 100 MB file limit, so they are git-ignored and delivered directly.

**Sources:** her two FINAL sets, rendered from the full-resolution photographs (R8 4000x6000; Sony 5304x7952). No shot is upscaled.

**Rebuild** (about 8 minutes per reel on 4 cores):
```
python3 scripts/render_reel.py scripts/beach_config.json
python3 scripts/render_reel.py scripts/french_town_config.json
python3 scripts/qc.py
```
