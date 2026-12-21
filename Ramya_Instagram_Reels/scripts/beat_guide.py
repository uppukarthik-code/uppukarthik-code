"""Beat-guide click track for laying in music: a soft 1 kHz click on every beat of the config's grid, a louder 1.5 kHz
click on every cut / transition start. 48 kHz stereo WAV, same length as the reel. Usage: beat_guide.py config.json out.wav"""
import sys, json, wave, numpy as np
C = json.load(open(sys.argv[1])); SR = 48000; B = 60 / C['bpm_grid']
cuts, t = set(), 0.0
for s in C['shots']: cuts.add(round(t, 4)); t += s['beats'] * B
T = t; x = np.zeros(int(round(T * SR)), np.float32); n = 0
while n * B < T - 1e-6:
    b = n * B; acc = round(b, 4) in cuts; f, amp = (1500, 0.5) if acc else (1000, 0.25)
    tt = np.arange(int(0.03 * SR)) / SR; c = amp * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 120); i = int(round(b * SR)); x[i:i + len(c)] += c[:len(x) - i]; n += 1
y = np.repeat((np.clip(x, -1, 1) * 32767).astype('<i2')[:, None], 2, 1)
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
print(sys.argv[2], f'{T:.2f} s', len(cuts), 'cuts', C['bpm_grid'], 'BPM')
