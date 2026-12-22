# Music cue sheet: Vaishnavi reels

## What is in the files

Both 4K MP4s carry a **silent AAC track (48 kHz stereo, encoder set to 320 kbps)** as a placeholder. No music was downloaded or embedded. Add the song from Instagram's music library when posting (that keeps it licensed), or lay it in with the command at the end.

**Tempos and timestamps of these songs were not measured.** No audio was available offline. Each "section" below is described by the song's structure (intro, first vocal line, chorus lift), so you can find it by ear in seconds. The cut grid can then be re-timed to the song's real BPM by changing `bpm_grid` in the config.

`Music_Guides/` has a click track per reel: a soft click on every beat and a louder one on every cut.

Each reel has its own pulse:
- **Beach:** 90 BPM grid (one beat every 0.667 s), brisker and wind-driven.
- **French Town:** 72 BPM grid (one beat every 0.833 s), slow and drifting.

## 01 Wind and Red: beach (22.0 s, 90 BPM grid)

| Time (s) | Beat | Transition | Into |
|---|---|---|---|
| 0.00 | 1 | open | Looking back over her shoulder (hook) |
| 2.00 | 4 | cut | Wind through her curls (0.8x) |
| 4.67 | 8 | **match cut** | Walking away, looking back |
| 6.67 | 11 | cut | Portrait at the fishing boat |
| 8.67 | 14 | cut | Laughing in the surf |
| 10.67 | 17 | cut | The kick through the water (0.75x) |
| 13.33 | 21 | cut | Along the water line, looking back |
| 15.33–15.78 | 24 | dissolve 0.45 s | Widest frame, alone against the sea |
| 17.33 | 27 | cut | Reaching toward the camera |
| 18.67 | 29 | cut | **Closing smile** |
| 21.00–22.00 | — | hold (from 21.5) + fade | Slow fade down to 20 % |

**Best song: "Parayuvaan" (*Ishq*, Malayalam; music by Jakes Bejoy).** It's airy and romantic, with the light, wind-blown feel the red-and-sea frames have.
- **Section:** start a beat or two before the first vocal line. The quiet guitar intro should cover the first 4–5 s (the hook and the hair), with the voice entering around the 4.67 s match cut.
- **Lift:** aim the chorus lift at **17.33–18.67 s** (reaching toward the camera, then the smile).
- **Ending:** fade the audio with the picture from 21.0 s.

**Alternatives:**
1. **"cold/mess" (Prateek Kuhad, Hindi/English indie):** intimate and unhurried. Start at the first verse; let the "cold/mess" hook land on the closing smile.
2. **"Kho Gaye Hum Kahan" (Jasleen Royal and Prateek Kuhad, *Baar Baar Dekho*):** warm and nostalgic. Start at the opening guitar.
3. **"Thalli Pogathey" (*Achcham Yenbadhu Madamaiyada*, Tamil; A. R. Rahman):** use the slow opening only. It's strongly atmospheric, but its later sections are too dense for a reel.
4. **"Darshana" (*Hridayam*, Malayalam; Hesham Abdul Wahab):** a brighter, more upbeat choice if she wants energy over mood. Start at the chorus.

**Captions:**
1. "Red, wind and a little bit of salt."
2. "Let the sea do the talking."
3. "Windswept and wonderfully unbothered."

## 02 Pink Bougainvillea: French Town (20.83 s, 72 BPM grid)

| Time (s) | Beat | Transition | Into |
|---|---|---|---|
| 0.00 | 1 | open | Frangipani at her face (hook) |
| 1.67 | 3 | **match cut** | Pink flowers to the pink dress swinging (0.85x) |
| 4.17 | 6 | cut | Walking down the tree-lined street |
| 6.67–7.17 | 9 | dissolve 0.5 s | Garden wall, hand in her curls |
| 8.33 | 11 | cut | Flower in her hair, smiling to camera |
| 10.00 | 13 | cut | On the steps, facing the camera |
| 12.50 | 16 | cut | Close over-the-shoulder look, flower in her hair |
| 14.17 | 18 | cut | At the white wall |
| 16.67 | 21 | cut | **Flower in her hair, the warmest smile** |
| 19.17 | 24 | cut | Walking past the bougainvillea (short ending) |
| 20.13–20.83 | — | hold (from 20.53) + fade | Fade into a 75 % cream wash |

**Best song: "Mizhiyil Ninnum" (*Mayaanadhi*, Malayalam; music by Rex Vijayan).** It's dreamy and unhurried, and it matches the soft pastel bloom of this edit.
- **Section:** start at the opening phrase. The voice should be present by the 1.67 s match cut.
- **High point:** the most open phrase should land at **16.67 s** (the flower-in-hair smile).
- **Ending:** let a line end on the cream fade, which starts at 20.1 s.

**Alternatives:**
1. **"Alag Aasmaan" (Anuv Jain, Hindi indie):** gentle, acoustic, conversational. Start at the first verse.
2. **"Iktara" (*Wake Up Sid*, Hindi; Amit Trivedi, sung by Kavita Seth):** the slow, floating opening fits the steps and the white wall.
3. **"Kannazhaga" (*3*, Tamil; Anirudh Ravichander):** soft and tender. Use the opening verse, not the full chorus.
4. **"Baarishein" (Anuv Jain, Hindi indie):** wistful. Start at the first line.

**Captions:**
1. "Pink skies, painted walls, slow afternoons."
2. "Wandering where the bougainvillea grows."
3. "A soft little postcard from Pondichéry."

## Laying the audio in outside Instagram

Replace the silent track without re-encoding the picture:

```
ffmpeg -i 01_Vaishnavi_Wind_and_Red_Beach_4K.mp4 -i song_section.wav -map 0:v -map 1:a -c:v copy \
  -af "afade=t=in:d=0.3,afade=t=out:st=21.0:d=1.0" -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart out.mp4
```

For the French Town reel, use `st=20.1:d=0.7`. Use only audio you have the rights to.
