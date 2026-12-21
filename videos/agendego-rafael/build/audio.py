#!/usr/bin/env python3
"""Trilha de 'AgendeGo: a prateleira do Rafael': narração (ElevenLabs) + efeitos sintetizados + música em Ré menor a -23 dB da voz
(biblioteca: som.md / 08-edicao). Nada copiado das referências."""
import json, subprocess, sys, wave, pathlib
import numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
NARR = sys.argv[1]
OUT = AQUI / 'trilha.wav'
SR = 48000
ROT = json.loads((AQUI / 'roteiro.json').read_text())
T = 70.4; N = int(T * SR)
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
def tom(f, d, dec=6, harm=(1, .4, .15)):
    tt = np.arange(int(d * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * (i + 1) * tt) for i, a in enumerate(harm)) * np.exp(-tt * dec) * np.minimum(1, tt / .004)
def snip():  # tesoura: dois estalos metálicos curtos
    n = int(.07 * SR); t = np.arange(n) / SR; x = bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t * 160)
    return x / np.abs(x).max()
def clique():
    n = int(.03 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 260)
def ding(): return tom(1568, .9, 5) + .7 * np.concatenate([np.zeros(int(.12 * SR)), tom(2093, .78, 5)])[:int(.9 * SR)]
def moeda(): return tom(2637, .5, 9, (1, .5, .3)) + .6 * np.concatenate([tom(3520, .4, 12), np.zeros(int(.1 * SR))])
def tique2(d, rate):
    out = np.zeros(int(d * SR))
    for i in range(int(d * rate)): put_i = int(i / rate * SR); c = clique() * .6; out[put_i:put_i + len(c)] += c[:len(out) - put_i]
    return out
# efeitos por plano (som.md: whoosh em todo movimento de câmera, pop em toda troca de expressão)
for k, s in enumerate(ROT):
    t0 = s['t0']; tr = s.get('trans'); fxs = s.get('fx', []); ft = s.get('ft', []); d = s['dur']
    if tr == 'chicote': put(fx, whoosh(.24, 900, 4200), t0 - .02, db(-12))
    elif tr == 'fusao': put(fx, whoosh(.7, 250, 900), t0 - .2, db(-20))
    elif tr == 'flash': put(fx, whoosh(.45, 600, 5000), t0 - .25, db(-14)); put(fx, brilho(.6), t0, db(-24))
    elif k: put(fx, whoosh(.32, 500, 2600), t0 - .1, db(-21))
    for a in s['acoes']:
        if a.get('t') and 'exp' in a: put(fx, pop(850), t0 + a['t'], db(-17))
    if any(a.get('vis') and 'exp' in a for a in s['acoes']): put(fx, pop(700), t0 + .05, db(-22))
    if any(a.get('prop') == 'tesoura' for a in s['acoes']):
        for i in range(int(d * 3)): put(fx, snip(), t0 + .2 + i / 3 + rng.random() * .05, db(-24))
    if any(a.get('walk') for a in s['acoes']):
        for i in range(int(d / .4)): put(fx, thud(140) * .3, t0 + i * .4, db(-30))
    if 'precos' in fxs:
        for i in range(3): put(fx, pop(900 + 150 * i), t0 + .15 + i * .18, db(-14))
    if 'itens' in fxs:
        for f in ft: put(fx, pop(1000), t0 + f, db(-13)); put(fx, brilho(.5), t0 + f, db(-26))
    if 'p3m' in fxs: put(fx, pop(600), t0 + .15, db(-12))
    if 'po' in fxs: put(fx, thud(160) * .5, t0 + 1.25, db(-18))
    if 'ficha' in fxs:
        f0 = t0 + ft[0]; put(fx, whoosh(.3, 1500, 6000), f0 - .32, db(-16)); put(fx, moeda(), f0, db(-8)); put(fx, thud(90), f0, db(-12))
        put(fx, moeda() * .5, f0 + .55, db(-14)); put(fx, tique2(.5, 14), f0 + .6, db(-26))
    if 'relogio' in fxs: put(fx, tique2(min(ft[0], 4), 12), t0, db(-18)); put(fx, thud(120), t0 + min(ft[0], 4), db(-12)); put(fx, ding() * .5, t0 + min(ft[0], 4), db(-20))
    if 'foneLogo' in fxs: put(fx, ding(), t0 + .3, db(-13))
    if 'bump' in fxs:
        for f in ft: put(fx, clique(), t0 + f, db(-12)); put(fx, tom(1318, .35, 9), t0 + f + .05, db(-18)); put(fx, moeda() * .4, t0 + f + .28, db(-22))
    if 'bumpTudo' in fxs: put(fx, clique(), t0 + ft[0], db(-12)); put(fx, ding(), t0 + ft[0] + .1, db(-15))
    if 'notif' in fxs: put(fx, ding(), t0 + .35, db(-10)); put(fx, tom(98, .25, 8, (1,)), t0 + .35, db(-18))
    if 'vendendo' in fxs:
        for n in range(6): put(fx, pop(800 + 80 * n), t0 + .3 + n * .32, db(-16)); put(fx, moeda() * .5, t0 + .5 + n * .32, db(-20))
    if 'cta' in fxs: put(fx, pop(700), t0 + ft[0], db(-12)); put(fx, pop(900), t0 + ft[1], db(-12)); put(fx, clique(), t0 + ft[2], db(-10)); put(fx, ding(), t0 + ft[2] + .1, db(-15))
    if s.get('tremor'): put(fx, thud(70), t0 + s['tremor'][0], db(-13))
    n = int(d * SR)
    if s['env'] == 'barbearia': put(fx, lp1(rng.standard_normal(n), 400) * .5, t0, db(-36))   # ambiente: rua ao longe
    if s['env'] == 'sala': put(fx, lp1(rng.standard_normal(n), 200) * .4, t0, db(-40))
# música: pad suave + marimba, 92 bpm, baixa; Ré menor na história, cai na "ficha" e volta em Fá maior (luminosa) no AgendeGo
bpm = 92; bar = 4 * 60 / bpm; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CHm = [[62, 65, 69], [58, 62, 65], [57, 60, 65], [55, 60, 64]]
CHM = [[53, 57, 60], [55, 60, 64], [50, 57, 62], [58, 62, 65]]
kf = next(i for i, s in enumerate(ROT) if 'ficha' in s.get('fx', [])); ka = next(i for i, s in enumerate(ROT) if 'foneLogo' in s.get('fx', []))
tA = ROT[ka]['t0']
t = 0; ci = 0
while t < T:
    n = int(bar * SR); tt = np.arange(n) / SR; c = (CHM if t >= tA - .05 else CHm)[ci % 4]
    e = np.minimum(1, tt / .4) * np.minimum(1, (bar - tt) / .6)
    x = sum(np.sin(2 * np.pi * hz(m) * tt) + .3 * np.sin(4 * np.pi * hz(m) * tt) for m in c) + .8 * np.sin(2 * np.pi * hz(c[0] - 12) * tt)
    for b in range(8):
        i = int(b * bar / 8 * SR); kk = np.arange(int(.25 * SR)); m = c[(b * 2) % 3] + 12
        if i + len(kk) < n: x[i:i + len(kk)] += .9 * np.sin(2 * np.pi * hz(m) * kk / SR) * np.exp(-kk / SR * 14)
    put(mus, x * e, t); t += bar; ci += 1
    if t < tA and t + bar > tA: t = tA - .05
mus /= np.abs(mus).max(); mus *= db(-3 - 23)
a, b = ROT[kf]['t0'], tA
g = np.ones(N); ia, ib = int(a * SR), int(b * SR); g[ia:ib] = .1; g[ib:ib + int(.6 * SR)] = np.linspace(.1, 1, int(.6 * SR))[:N - ib]
mus *= g
mix = voz + fx + mus; mix /= max(1, np.abs(mix).max() / db(-1))
with wave.open(str(OUT), 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', OUT, T, 's')
