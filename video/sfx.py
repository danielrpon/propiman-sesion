"""Sonido de tecleo sintetizado (sin samples con licencia) en los instantes de out/keys.json → out/sfx.wav"""
import json
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from pathlib import Path
OUT = Path(__file__).parent / "out"
d = json.loads((OUT / "keys.json").read_text())
SR = 48000; N = int(SR * d["dur"]); rng = np.random.default_rng(11)
mix = np.zeros((N, 2))
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def key():
    t = np.arange(int(0.045 * SR)) / SR
    s = bp(rng.standard_normal(len(t)), 1500, 6500) * np.exp(-t * 260)          # clic
    s += 0.5 * bp(rng.standard_normal(len(t)), 150, 600) * np.exp(-t * 120)      # cuerpo de la tecla
    return s * rng.uniform(0.6, 1.0)
for k in d["keys"]:
    i = int((k + rng.uniform(-0.012, 0.012)) * SR); s = key(); s = s[: max(0, N - i)]; pan = rng.uniform(-0.15, 0.15)
    mix[i:i + len(s), 0] += s * (1 - pan); mix[i:i + len(s), 1] += s * (1 + pan)
mix = mix / np.abs(mix).max() * 0.35
wavfile.write(OUT / "sfx.wav", SR, (mix * 32767).astype(np.int16)); print("ok sfx.wav")
