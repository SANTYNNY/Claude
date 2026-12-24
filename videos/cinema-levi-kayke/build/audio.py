#!/usr/bin/env python3
"""Trilha: duas falas (vozes sintéticas Piper pt-BR: faber = Levi, cadu = Kayke), murmúrio da plateia, som do filme ao fundo e efeitos.
Também grava build/voz.json (volume de cada voz, 60/s) para a boca dos personagens."""
import json, subprocess, wave, pathlib
import numpy as np
from scipy.signal import butter, sosfilt
A = pathlib.Path(__file__).resolve().parent; SR = 48000; T = 14.4; N = int(T * SR)
rng = np.random.default_rng(4); db = lambda x: 10 ** (x / 20)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def nz(x): return x / np.abs(x).max()
def put(b, x, t, g=1.): i = int(t * SR); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
def corta(x, a, b):
    x = x[int(a * SR):int(b * SR)].copy(); n = int(.015 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
vl = np.zeros(N); vk = np.zeros(N); L = nz(load(A.parent / 'audio/fala-levi.wav')); K = nz(load(A.parent / 'audio/fala-kayke.wav'))
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > .03] ** 2)); K = K * rms(L) / rms(K) * 1.12
put(vl, corta(L, .2, 1.62), 4.65); put(vk, corta(K, .2, 2.8), 7.5); put(vk, corta(K, 3.2, 4.65), 10.4)
def env(x):
    q = SR // 60; e = np.array([np.sqrt(np.mean(x[i:i + q] ** 2)) for i in range(0, N, q)]); e = np.convolve(e, [.2, .6, .2], 'same'); e = np.clip(e / np.percentile(e[e > .02], 88), 0, 1); return [round(float(v), 2) for v in e]
(A / 'voz.json').write_text(json.dumps(dict(levi=env(vl), kayke=env(vk))))
fx = np.zeros(N); t = np.arange(N) / SR
# murmúrio da plateia: some depois da bronca
mur = sum(bp(rng.standard_normal(N), f, f * 1.5) * (.6 + .4 * np.sin(2 * np.pi * r * t + p)) for f, r, p in [(260, 2.3, 0), (420, 3.1, 1), (700, 2.7, 2), (1100, 3.7, 3)])
g = np.interp(t, [0, .3, 7.3, 8.9, 10.3, 14.4], [0, 1, 1, .35, .08, .05]); fx += nz(mur) * g * db(-25)
# filme ao fundo (abafado): cordas e tambor grave, original
mus = np.zeros(N); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
for b in range(8):
    n = int(2 * SR); q = np.arange(n) / SR; e = np.minimum(1, q / .3) * np.minimum(1, (2 - q) / .4)
    put(mus, sum(np.sin(2 * np.pi * hz(m) * q) + .4 * np.sin(4 * np.pi * hz(m) * q) for m in [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 61]][b % 4]) * e, b * 2)
    for d in (0, .75, 1): put(mus, 5 * np.sin(2 * np.pi * 55 * q) * np.exp(-q * 9), b * 2 + d)
fx += nz(bp(mus, 50, 900)) * np.interp(t, [0, .4, 4.4, 4.8, 6.4, 7.3, 12.2, 12.4], [0, 1, 1, .5, .5, .4, .4, .12]) * db(-19)
def whoosh(d, lo, hi): n = int(d * SR); return nz(bp(rng.standard_normal(n), lo, hi) * np.sin(np.linspace(0, np.pi, n)) ** 1.5)
def pop(f): q = np.arange(int(.09 * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(f * np.exp(-q * 25) + f * .5) / SR) * np.exp(-q * 45)
put(fx, whoosh(1.8, 200, 1200), .4, db(-24)); put(fx, pop(800), 3.55, db(-18))
for i in range(3): put(fx, bp(rng.standard_normal(int(.05 * SR)), 1500, 6000) * np.exp(-np.arange(int(.05 * SR)) / SR * 60), 2.75 + i * .22, db(-22))   # mastigando pipoca
q = np.arange(int(.7 * SR)) / SR; put(fx, np.sin(2 * np.pi * 70 * q * (1 + .4 * np.exp(-q * 20))) * np.exp(-q * 7), 6.5, db(-8)); put(fx, pop(1000), 6.52, db(-14))
put(fx, whoosh(.35, 500, 3000), 8.88, db(-14))
for i in range(26): put(fx, pop(rng.uniform(1200, 2400)), 9.0 + rng.uniform(0, 1.0), db(-25))
put(fx, whoosh(.25, 700, 3500), 10.35, db(-15))
n = int(.6 * SR); put(fx, nz(sum(bp(rng.standard_normal(n), f, f * 1.3) for f in (400, 800, 1500))) * np.sin(np.linspace(0, np.pi, n)), 11.95, db(-19))   # "oh" da plateia
for i in range(2): put(fx, np.sin(2 * np.pi * 2300 * q[:9000]) * np.sin(2 * np.pi * 33 * q[:9000]) ** 8 * np.sin(np.linspace(0, np.pi, 9000)), 12.9 + i * .55, db(-29))   # grilo
m = (vl + vk) * db(-3) + fx; m *= db(-1) / max(np.abs(m).max(), 1e-6); n = int(.25 * SR); m[-n:] *= np.linspace(1, 0, n)
with wave.open(str(A / 'trilha.wav'), 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
print('trilha ok')
