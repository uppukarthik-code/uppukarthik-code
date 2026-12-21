# Vaishnavi: Instagram Reels (Beach and French Town)

| File | What it is |
|---|---|
| `01_Beach_Cinematic_Reel.mp4` | 21.00 s, muted coastal film look, 9 shots |
| `02_French_Town_Vintage_Reel.mp4` | 20.27 s, 1990s French postcard look, 9 shots, "Pondichéry" end caption |
| `Shot_Selection_Report.md` | Source analysis, what was chosen and dropped and why, limitations |
| `Beach_Edit_Configuration.md` / `French_Town_Edit_Configuration.md` | Timeline, speeds, transitions, grade, protections, export, captions |
| `Music_Cue_Sheet.md` | Silent placeholder, cut points on the 80 BPM grid, song preferences and which section to use |
| `Music_Guides/` | Click tracks: every beat, with an accent on every cut |
| `Contact_Sheets/` | Source and final sheets, every 0.5 s, plus the frames on either side of each cut |
| `analysis/qc_report.md` | Automated QC: **Overall PASS** for both reels |

Both reels are 1080x1920, 30 fps, H.264 High yuv420p, about 16 Mbps, with Rec.709 tags, a silent AAC 48 kHz track and faststart.

**Sources:**
- They are the finished stills behind the earlier reels, rendered fresh from full resolution:
  - `VAISHNAVI_BEACH_PRO_PROJECT/EDITED_PHOTOS`
  - `VAISHNAVI_WHITE_TOWN_PROJECT/EDITED_PHOTOS`
- The two videos named in the brief were not found. The sources are stills, so "slow motion" is a slower camera move, not interpolated frames.

**What was not done:** no generative fill, no face or body reshaping beyond the waist adjustment already in her approved edits, no music downloaded, and no name on screen.

**Rebuild:**
```
python3 scripts/render_reel.py scripts/beach_config.json
python3 scripts/render_reel.py scripts/french_town_config.json
python3 scripts/qc.py
```
