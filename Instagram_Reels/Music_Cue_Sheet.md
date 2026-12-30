# Music cue sheet

## What is in the files now

Both MP4s carry a **silent AAC 48 kHz stereo placeholder track**, so Instagram and editors treat them as normal video with audio. No music was downloaded or embedded, as the brief requires for copyrighted songs. Add the song in Instagram's music picker when posting; that keeps it licensed.

## Beat grid

Both reels are cut on an **80 BPM grid (1 beat = 0.75 s)**, and every cut sits on a whole beat. **The tempos of the preferred songs were not measured.** No audio was available offline, and I won't state BPMs or timestamps I haven't verified. 80 BPM is a calm, mid-slow pulse that suits all the songs listed. If the chosen section is at a different tempo, the cuts will still feel deliberate. To lock them exactly, change `bpm_grid` in the config and re-render; every cut moves with it.

`Music_Guides/` has a click track for each reel (48 kHz WAV, same length as the reel):
- a soft 1 kHz click on every beat;
- a louder 1.5 kHz click on every cut.

To check a song section against the edit, play it over the click in any editor.

## 01 Beach: cut points

| Cut | Time (s) | Beat | Into |
|---|---|---|---|
| — | 0.00 | 1 | Hook: walking out of the waves |
| cut | 2.25 | 4 | Hair close-up (0.8x) |
| match cut | 5.25 | 8 | Walking away |
| cut | 7.50 | 11 | Portrait at the boat |
| cut | 9.75 | 14 | Shoreline walk |
| cut | 12.00 | 17 | Kick through the water (0.75x) |
| dissolve 0.50 s | 15.00–15.50 | 21 | Wide against the sea |
| cut | 17.25 | 24 | Reaching toward the camera: **start the musical lift here** |
| cut | 18.75 | 26 | Closing smile |
| end | 21.00 | — | Holds from 20.50 s |

**Song preferences (from the brief, in order):**
1. **Theerame** (*Malik*)
2. **Pavizha Mazha** (*Athiran*)
3. **Anthaathi** (*96*)

**Which section to use:** a 21 s stretch that starts quietly and has its first strong vocal phrase or swell about 17 s in, so it lifts as she reaches toward the camera and carries into the closing smile. A soft instrumental intro going into the first vocal line usually does this. In Instagram's picker, drag the start point until the swell hits the 17.25 s cut. Keep the waves-and-hair opening (0–5 s) gentle, with no heavy downbeat.

## 02 French Town: cut points

| Cut | Time (s) | Beat | Into |
|---|---|---|---|
| — | 0.00 | 1 | Flower close-up |
| match cut | 2.25 | 4 | Street walk |
| film dissolve 0.60 s | 4.50–5.10 | 7 | Bougainvillea wall |
| match cut | 6.75 | 10 | Full length, dress swing (0.85x) |
| cut | 9.00 | 13 | Bracelet insert |
| cut | 10.50 | 15 | Railing |
| cut | 12.75 | 18 | Standing portrait (0.8x) |
| cut | 15.00 | 21 | **Flower in hair: the emotional high point** |
| cut | 18.00 | 25 | Final walk; "Pondichéry" fades in at 18.25 |
| hold / fade | 19.45 / 19.65–20.25 | — | Film hold, then a fade to 20 % |

**Song preferences (from the brief):**
1. **Anthaathi** (*96*): preferred
2. **Pookkal Pookkum** (*Madrasapattinam*)
3. **Malare** (*Premam*)
4. **Aaromale** (*Vinnaithaandi Varuvaayaa*)

**Which section to use:** a 20 s stretch whose most open phrase arrives around 15 s, on the flower-in-hair close-up, and resolves or trails off by 20 s, so the music lets go as the picture fades. A phrase ending is better than a hard downbeat for the fade.

## If the audio is laid in outside Instagram

Replace the silent track; don't re-encode the video:

```
ffmpeg -i 02_French_Town_Vintage_Reel.mp4 -i song_section.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out.mp4
```

Use only audio you have the rights to. Add a 0.5–1.0 s audio fade-out at the end to match the picture fade.
