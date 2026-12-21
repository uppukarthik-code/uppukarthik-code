# Music cue sheet: Ramya reels

## What is in the files

Both 4K MP4s carry a **silent AAC track (48 kHz stereo, encoder set to 320 kbps)** as a placeholder. No music was downloaded or embedded. Add the song in Instagram's music picker when posting (that keeps it licensed), or lay it in with the command at the end.

Digital silence compresses to about 2 kbps whatever the encoder setting. A real song will be encoded at the full 320 kbps.

## Beat grid

Both reels are cut on an **80 BPM grid (1 beat = 0.75 s)**, and every cut sits on a whole beat.

**The tempos and timestamps of the preferred songs were not measured.** No audio of them was available offline, and I won't state numbers I haven't verified. Choose the section by ear using the landmarks below. To lock the cuts to a specific song's tempo, set `bpm_grid` in the config and re-render; every cut moves with it.

`Music_Guides/` has a click track for each reel, the same length as the reel: a soft click on every beat and a louder one on every cut.

## 01 By the Sea: cut points

| Time (s) | Beat | Transition | Into |
|---|---|---|---|
| 0.00 | 1 | open | Opening portrait: reaching toward the camera |
| 2.25 | 4 | cut | Wind-blown close-up (0.8x) |
| 5.25–5.75 | 8 | dissolve 0.5 s | Mother and baby, cheek to cheek |
| 7.50 | 11 | cut | Baby close-up |
| 9.75 | 14 | cut | Wide: walking with both children |
| 12.75 | 18 | cut | Solo, eyes closed in the breeze (0.8x) |
| 15.00 | 21 | cut | Arms open in the surf |
| 17.25 | 24 | **match cut** | Splashing through the waves with her daughter |
| 20.25 | 28 | cut | **Closing: walking away hand in hand** |
| 21.60 | — | title | "BY THE SEA" fades in |
| 23.40–24.00 | — | hold | Final frame holds |

**Songs:**
1. **Theerame** (*Malik*): **preferred**
2. Pavizha Mazha (*Athiran*)
3. Anthaathi (*96*)
4. Aaromale (*Vinnaithaandi Varuvaayaa*)
5. The Life of Ram (*96*)

**Which section to use:** a 24 s stretch with a gradual build.

- **0–5 s (solo opening):** keep it sparse, an instrumental intro or the first quiet line.
- **5.25 s (dissolve into the baby):** the first real phrase or vocal entry should arrive here. That marks the emotional turn from her alone to her family.
- **17.25 s (match cut to play with her daughter):** the fullest, warmest part of the section, such as a chorus lift.
- **20.25–24 s (walking away):** let it resolve or trail off. Add a 1 s audio fade-out ending at 24.0 s.

In Instagram's picker, drag the start point until the first vocal entry falls on the 5.25 s dissolve.

## 02 White Town: cut points

| Time (s) | Beat | Transition | Into |
|---|---|---|---|
| 0.00 | 1 | open | Flower close-up |
| 2.25 | 4 | **match cut** | Pink blossoms to the floral dress: the street walk |
| 4.50–5.10 | 7 | **film dissolve 0.6 s** | Garden portrait by the stone Buddha |
| 6.75 | 10 | cut | Wooden door "16" |
| 9.00 | 13 | cut | Staircase (0.8x) |
| 12.00 | 17 | cut | **The warmest smile, flower in her hair** |
| 14.25 | 20 | cut | Behind the camera |
| 16.50 | 23 | cut | Side profile |
| 18.75 | 26 | cut | Doorway portrait (ending) |
| 20.25 | — | title | "WHITE TOWN / Pondicherry" fades in |
| 21.70 / 21.90–22.50 | — | hold / fade | Film hold, then a fade to 20 % |

**Songs:**
1. **Anthaathi** (*96*): **preferred**
2. Pookkal Pookkum (*Madrasapattinam*)
3. Malare (*Premam*)
4. Nenjukkul Peidhidum (*Vaaranam Aayiram*)
5. Aaromale (*Vinnaithaandi Varuvaayaa*)

**Which section to use:** a 22.5 s stretch that feels like memory, not momentum.

- Start on a soft instrumental or a gentle first line.
- Aim the most open phrase at **12.0 s** (the smile).
- Let a phrase end fall on the **21.9 s fade**, not a downbeat.
- Fade the audio over the last 1 s.

## Laying the audio in outside Instagram

Replace the silent track without re-encoding the picture:

```
ffmpeg -i 01_Ramya_By_The_Sea_Final_4K.mp4 -i song_section.wav -map 0:v -map 1:a -c:v copy \
  -af "afade=t=in:d=0.5,afade=t=out:st=23.0:d=1.0" -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart out.mp4
```

For White Town, use `st=21.5`. Use only audio you have the rights to.
