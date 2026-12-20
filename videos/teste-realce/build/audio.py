#!/usr/bin/env python3
"""Trilha de 'O Soldado que Não Sabia': narração (ElevenLabs) + efeitos sintetizados + música em Ré menor a -23 dB da voz
(biblioteca: som.md / 08-edicao). Nada copiado das referências."""
import json, subprocess, sys, wave, pathlib
import numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
NARR = sys.argv[1]
OUT = AQUI / 'trilha.wav'
SR = 48000
ROT = json.loads((AQUI / 'roteiro.json').read_text())
T = 62.4; N = int(T * SR)
rng = np.random.default_rng(11); db = lambda x: 10 ** (x / 20)

def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
voz = np.zeros(N); fx = np.zeros(N); mus = np.zeros(N)
def put(buf, x, t, g=1.0):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def lp1(x, cut):
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * cut / SR); return lfilter([1 - a], [1, -a], x)
def bp(x, lo, hi): return lp1(x, hi) - lp1(x, lo)
def whoosh(d=.4, lo=500, hi=2600):
    n = int(d * SR); t = np.linspace(0, 1, n); x = bp(rng.standard_normal(n), lo, hi) * np.sin(np.pi * t) ** 1.5
    return x / np.abs(x).max()
def pop(f=900):
    n = int(.09 * SR); t = np.arange(n) / SR; fr = f * np.exp(-t * 25) + f * .5
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 45)
def tlec():   # bandeirinha do taxímetro: clique metálico + mola
    n = int(.25 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2000, 8000) * np.exp(-t * 90) + .5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 30)
    return x / np.abs(x).max()
def thud(f=70):  # carimbo / pilha caindo
    n = int(.35 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t * (1 + .5 * np.exp(-t * 20))) * np.exp(-t * 14) + .4 * lp1(rng.standard_normal(n), 900) * np.exp(-t * 30)
    return x / np.abs(x).max()
def buzina(d=.5, f=330):  # buzina de pera de época: dois parciais desafinados, ataque de borracha
    n = int(d * SR); t = np.arange(n) / SR; e = np.minimum(1, t / .03) * np.minimum(1, (d - t) / .08)
    x = np.sign(np.sin(2 * np.pi * f * t)) * .5 + np.sin(2 * np.pi * f * 1.5 * t + .3 * np.sin(2 * np.pi * 7 * t))
    return lp1(x, 2500) * e
def motor(d, f=38):
    n = int(d * SR); t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * t)) * (.6 + .4 * np.sin(2 * np.pi * 3 * t)) + .4 * rng.standard_normal(n)
    return lp1(lp1(x, 300), 300) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .3)
def tique(d, rate=6):  # contador do taxímetro girando
    out = np.zeros(int(d * SR)); k = np.arange(int(.02 * SR)) / SR
    for i in range(int(d * rate)):
        put_i = int(i / rate * SR); c = np.sin(2 * np.pi * 3200 * k) * np.exp(-k * 300)
        out[put_i:put_i + len(c)] += c[:len(out) - put_i]
    return out
def brilho(d=1.4):
    out = np.zeros(int(d * SR))
    for _ in range(36):
        i = rng.integers(0, len(out) - 4000); f = rng.uniform(2500, 6000); t = np.arange(3500) / SR
        out[i:i + 3500] += np.sin(2 * np.pi * f * t) * np.exp(-t * 30) * rng.uniform(.2, 1)
    return out / np.abs(out).max()

# voz
v = load(NARR); put(voz, v, 0); voz /= np.abs(voz).max(); voz *= db(-3)
# efeitos por plano
for k, s in enumerate(ROT):
    t0 = s['t0']; tr = s.get('trans'); fxs = s.get('fx', [])
    if tr == 'chicote': put(fx, whoosh(.24, 900, 4200), t0 - .02, db(-12))
    elif tr == 'fusao': put(fx, whoosh(.7, 250, 900), t0 - .2, db(-20))
    elif k: put(fx, whoosh(.32, 500, 2600), t0 - .1, db(-21))
    for j, a in enumerate(a for a in s['acoes'] if a.get('t')):
        if 'exp' in a: put(fx, pop(850), t0 + a['t'], db(-17))
    if any(a.get('vis') and 'exp' in a for a in s['acoes']): put(fx, pop(700), t0 + .05, db(-22))
    if 'p29' in fxs: put(fx, whoosh(.3, 400, 2000), t0 + .1, db(-18)); put(fx, thud(70), t0 + .4, db(-8))
    if 'p44' in fxs: put(fx, pop(600), t0 + .15, db(-12))
    if 'p74' in fxs: put(fx, pop(600), t0 + .4, db(-12))
    if 'ordem' in fxs: put(fx, pop(560), t0 + .1, db(-13)); put(fx, thud(85), t0 + .84, db(-7))
    if 'anos' in fxs:
        for i in range(3): put(fx, pop(700 + 120 * i), t0 + i * .5, db(-13))
    if any(k in fxs for k in ('voo', 'voo2', 'voo45', 'vooPanf')): put(fx, motor(s['dur'], 46), t0, db(-17))
    if 'voo45' in fxs: put(fx, pop(520), t0 + .4, db(-12)); put(fx, brilho(1.0), t0 + .5, db(-22))
    if 'vooPanf' in fxs or 'panfletos' in fxs:
        n = int(s['dur'] * SR); put(fx, bp(rng.standard_normal(n), 1500, 6000) * (.5 + .5 * np.sin(np.arange(n) / SR * 40) ** 2) * .5, t0 + .2, db(-24))
    if 'janelas' in fxs:
        for i in range(4):
            tt = np.arange(int(.6 * SR)) / SR; put(fx, np.sin(2 * np.pi * 220 * tt) * np.exp(-tt * 5), t0 + .5 + i * .4, db(-26))
    if s.get('tremor') and 'p29' not in fxs: put(fx, thud(70), t0 + s['tremor'][0], db(-13))
    if s['env'] == 'selva':  # mata: insetos e pássaros ao longe
        n = int(s['dur'] * SR); tt = np.arange(n) / SR
        put(fx, bp(rng.standard_normal(n), 4000, 7000) * (.6 + .4 * np.sin(2 * np.pi * 9 * tt)), t0, db(-34))
        for _ in range(int(s['dur'])):
            k2 = np.arange(int(.12 * SR)) / SR; f = rng.uniform(2200, 3600)
            put(fx, np.sin(2 * np.pi * (f + 900 * np.sin(2 * np.pi * 14 * k2)) * k2) * np.exp(-k2 * 18), t0 + rng.random() * s['dur'], db(-30))
    if s['env'] == 'fazenda':
        tt = np.arange(int(1.1 * SR)) / SR; mu = lp1(np.sign(np.sin(2 * np.pi * (130 - 30 * tt) * tt)), 900) * np.minimum(1, tt / .1) * np.minimum(1, (1.1 - tt) / .3)
        put(fx, mu, t0 + .6, db(-24))
# música: pad em Ré menor (Dm–Bb–F–C), 76 bpm, pulso de marimba; some no 'Mas tinha um problema' (a virada)
bpm = 76; bar = 4 * 60 / bpm; ch = [[62, 65, 69], [58, 62, 65], [57, 60, 65], [55, 60, 64]]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
t = 0; ci = 0
while t < T:
    n = int(bar * SR); tt = np.arange(n) / SR; c = ch[ci % 4]
    e = np.minimum(1, tt / .4) * np.minimum(1, (bar - tt) / .6)
    x = sum(np.sin(2 * np.pi * hz(m) * tt) + .3 * np.sin(4 * np.pi * hz(m) * tt) for m in c) + .8 * np.sin(2 * np.pi * hz(c[0] - 12) * tt)
    for b in range(8):
        i = int(b * bar / 8 * SR); kk = np.arange(int(.25 * SR)); m = c[(b * 2) % 3] + 12
        if i + len(kk) < n: x[i:i + len(kk)] += .9 * np.sin(2 * np.pi * hz(m) * kk / SR) * np.exp(-kk / SR * 14)
    put(mus, x * e, t); t += bar; ci += 1
mus /= np.abs(mus).max(); mus *= db(-3 - 23)
k36 = next(i for i, s in enumerate(ROT) if s['cap'] and s['cap'][0][1].lower().startswith('mas'))
a, b = ROT[k36]['t0'], ROT[k36]['t0'] + ROT[k36]['dur']
g = np.ones(N); ia, ib = int(a * SR), int(b * SR); g[ia:ib] = .08; g[ib:ib + int(.4 * SR)] = np.linspace(.08, 1, int(.4 * SR))[:N - ib]
mus *= g
mix = voz + fx + mus; mix /= max(1, np.abs(mix).max() / db(-1))
with wave.open(str(OUT), 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', OUT, T, 's')
