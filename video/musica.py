"""Música de fondo sintetizada (sin samples con licencia): pad cálido + arpegio suave, 53 s → out/musica.wav"""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from pathlib import Path
OUT = Path(__file__).parent / "out"; SR = 48000; DUR = 53.0; N = int(SR * DUR)
t = np.arange(N) / SR; rng = np.random.default_rng(3)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
# Progresión I–vi–IV–V en Re mayor, acordes abiertos; 2 compases a 76 bpm por acorde
CH = [[50, 57, 62, 66, 69], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62], [45, 52, 57, 61, 64]]
BAR = 4 * 60 / 76; SEG = 2 * BAR
pad = np.zeros(N); arp = np.zeros(N)
k = 0; s0 = 0.0
while s0 < DUR:
    ch = CH[k % 4]; a = int(s0 * SR); b = min(N, int((s0 + SEG + 1.2) * SR)); tt = np.arange(b - a) / SR
    env = np.minimum(1, tt / 1.4) * np.minimum(1, np.maximum(0, (SEG + 1.2 - tt) / 1.6))
    for m in ch:
        for det in (-0.06, 0.06):
            ph = rng.uniform(0, 6.28)
            w = np.sin(2 * np.pi * f(m + det) * tt + ph) + 0.25 * np.sin(2 * np.pi * 2 * f(m + det) * tt + ph)
            pad[a:b] += w * env / len(ch)
    # arpegio: corcheas suaves sobre notas altas del acorde
    notas = [m + 12 for m in ch[2:]] + [ch[3] + 12]
    step = BAR / 4
    for j in range(8):
        if rng.random() < 0.3: continue
        st = s0 + j * step * 2; i = int(st * SR)
        if i >= N: break
        L = int(1.6 * SR); u = np.arange(min(L, N - i)) / SR; m = notas[j % len(notas)]
        arp[i:i + len(u)] += (np.sin(2 * np.pi * f(m) * u) + 0.15 * np.sin(2 * np.pi * 3 * f(m) * u)) * np.exp(-u * 3.2) * np.minimum(1, u / 0.01) * 0.5
    k += 1; s0 += SEG
lp = lambda x, c: sosfilt(butter(2, c, "lowpass", fs=SR, output="sos"), x)
pad = lp(pad, 1800); arp = lp(arp, 3500)
mono = pad * 0.55 + arp * 0.35
# eco suave estéreo
d1, d2 = int(0.33 * SR), int(0.47 * SR)
L = mono.copy(); R = mono.copy(); L[d1:] += 0.25 * mono[:-d1]; R[d2:] += 0.25 * mono[:-d2]
mix = np.stack([L, R], 1)
fade = np.minimum(1, t / 2.5) * np.minimum(1, (DUR - t) / 3.5); mix *= fade[:, None]
mix = mix / np.abs(mix).max() * 0.9
wavfile.write(OUT / "musica.wav", SR, (mix * 32767).astype(np.int16)); print("ok musica.wav")
