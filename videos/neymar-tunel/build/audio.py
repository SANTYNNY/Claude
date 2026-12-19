#!/usr/bin/env python3
"""Trilha sintetizada: torcida, whoosh nos cortes, cliques e flashes, passos com eco no túnel, música em Ré menor."""
import math, pathlib, subprocess, wave
import numpy as np
from scipy.signal import lfilter
import animar as AN
SR = 48000; T = AN.TOTAL; N = int(T * SR); rng = np.random.default_rng(3)
db = lambda x: 10 ** (x / 20)
def lp(x, c): a = math.exp(-2 * math.pi * c / SR); return lfilter([1 - a], [1, -a], x)
def bp(x, lo, hi): return lp(x, hi) - lp(x, lo)
def put(buf, x, t, g=1.0):
    i = int(t * SR); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
tt = np.arange(N) / SR
amb, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N)
# torcida: ruído em banda com ondas de canto; abafa no túnel
cr = bp(rng.standard_normal(N), 250, 2500) * (1 + .35 * np.sin(2 * np.pi * .23 * tt) + .2 * np.sin(2 * np.pi * .71 * tt))
cr /= np.abs(cr).max()
abaf = lp(rng.standard_normal(N), 350); abaf /= np.abs(abaf).max()
env = np.interp(tt, [0, .6, 10, 14.2, 15, 15.3, 30], [0, 1, 1, .9, .9, 0, 0])
envb = np.interp(tt, [0, 15, 15.3, 24, 29, 30], [0, 0, .5, .35, .2, 0])
amb = cr * env * db(-14) + abaf * envb * db(-20)
def whoosh(d=.5, lo=400, hi=3000):
    n = int(d * SR); u = np.linspace(0, 1, n); x = bp(rng.standard_normal(n), lo, hi) * np.sin(np.pi * u) ** 1.6
    return x / np.abs(x).max()
for t in [4.75, 9.75, 20.4, 23.9]: put(fx, whoosh(.5), t, db(-10))
put(fx, whoosh(1.1, 200, 1800), 13.9, db(-7))   # mergulho no túnel
def clique():
    n = int(.12 * SR); k = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 9000) * (np.exp(-k * 120) + .6 * np.exp(-((k - .05) * 400) ** 2)); return x / np.abs(x).max()
for (t0, x, y) in AN.FL3: put(fx, clique(), 10 + t0, db(-14))
for (t0, *_r) in AN.FL2[::6]: put(fx, clique(), 5 + t0, db(-26))
# passos com eco (sincronizados com a fase do ciclo de caminhada)
def passo():
    n = int(.18 * SR); k = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 1800) * np.exp(-k * 60) + .5 * np.sin(2 * np.pi * 90 * k) * np.exp(-k * 40); return x / np.abs(x).max()
def passos(t0, dur, fasef):
    ult = None
    for i in range(int(dur * 300)):
        t = i / 300; n = math.floor(fasef(t) / math.pi)
        if ult is not None and n > ult: 
            p = passo()
            for j, (dt, g) in enumerate([(0, 1), (.11, .35), (.23, .18), (.37, .08)]): put(fx, p, t0 + t + dt, db(-12) * g)
        ult = n
passos(15, 5.5, lambda t: AN.CV['V05'](t / 5.5) * 380 * AN.FASE_K * 3.2)
passos(24, 5.4, lambda t: (AN.CV['V05'](t / 4) * 720 if t < 4 else 720 + AN.CV['V05']((t - 4) / 1.4) * 130) * AN.FASE_K * 1.9)
# música: Ré menor lenta (Dm - Bb - Gm - A), pad + piano simples, entra forte no túnel
def nota(f, d, a=.02, r=1.2):
    n = int((d + r) * SR); k = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * m * k) / m ** 1.6 for m in (1, 2, 3)) 
    e = np.minimum(1, k / a) * np.where(k < d, 1, np.exp(-(k - d) * 3)); return x * e
def piano(f):
    n = int(2.5 * SR); k = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * k) + .3 * np.sin(4 * np.pi * f * k)) * np.exp(-k * 1.8) * np.minimum(1, k / .005)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
acordes = [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]]
mel = [69, 65, 64, 62, 65, 62, 60, 58, 62, 58, 57, 55, 57, 61, 64, 62]
dur = 3.75
for b in range(8):
    t0 = b * dur
    for m in acordes[b % 4]: put(mus, nota(hz(m), dur, .6, 1.5), t0, .12)
    for j in range(4):
        if t0 + j * dur / 4 > 14.5: put(mus, piano(hz(mel[(b * 4 + j) % 16] + 12)), t0 + j * dur / 4, .22)
mus = lp(mus, 3000)
menv = np.interp(tt, [0, 1, 14, 15.3, 28.5, 30], [.35, .45, .5, 1, 1, 0])
mus = mus * menv; mus /= np.abs(mus).max()
# eco simples na música
ec = np.zeros(N); d = int(.32 * SR); ec[d:] = mus[:-d] * .3; mus = mus + ec
mix = amb + fx + mus * db(-11)
mix *= np.interp(tt, [0, .4, 29.2, 30], [0, 1, 1, 0])
mix = mix / np.abs(mix).max() * db(-1.5)
st = np.stack([mix, mix], 1)
with wave.open(str(pathlib.Path(__file__).parent / 'trilha.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('ok trilha')
