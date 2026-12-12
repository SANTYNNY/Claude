#!/usr/bin/env python3
"""Trilha do "lipedema-cartoes": voz (out/voz.wav) + cama musical original gerada aqui.
Como no vídeo de referência 07: música contínua com grave forte por baixo da voz, abaixada
quando há fala (ducking), e sozinha no cartão final. Nada copiado de nenhuma faixa.
Saída: out/mix.wav (48 kHz estéreo, -14 LUFS)."""
import json, subprocess, pathlib
import numpy as np
from scipy.signal import lfilter, butter, sosfilt
AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / 'out'
SR = 48000
TL = json.loads((AQUI / 'timeline.json').read_text())
T = TL['frames'] / TL['fps']; N = int(round(T * SR)); VEND = TL['vid_frames'] / TL['fps']
rng = np.random.default_rng(7); db = lambda x: 10 ** (x / 20)

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(OUT / 'voz.wav'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                     capture_output=True, check=True).stdout
voz = np.zeros(N); v = np.frombuffer(raw, np.float32)[:N]; voz[:len(v)] = v

# ---------- cama: 92 bpm, Lá menor (Am - F - C - G), 4 tempos por acorde ----------
BPM = 92; beat = 60 / BPM; t = np.arange(N) / SR
CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]       # notas MIDI
BASS = [45, 41, 36, 43]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
bar = (t / (4 * beat)).astype(int) % 4
pad = np.zeros(N); bass = np.zeros(N)
for i in range(4):
    m = bar == i
    for n in CH[i]:
        for det in (-0.08, 0.08):  # dois osciladores levemente desafinados
            ph = 2 * np.pi * f(n + det) * t
            pad[m] += (np.sin(ph) + 0.3 * np.sin(2 * ph)) [m]
    bass[m] = np.sin(2 * np.pi * f(BASS[i]) * t[m]) + 0.25 * np.sin(2 * np.pi * 2 * f(BASS[i]) * t[m])
# envelope do pad suave em cada compasso (sem estalos)
pb = (t % (4 * beat)) / (4 * beat); pad *= np.minimum(1, pb / .08) * np.minimum(1, (1 - pb) / .08) * .5 + .5
pad = sosfilt(butter(2, 1800, 'low', fs=SR, output='sos'), pad) / 6
# grave pulsado em cada tempo (dá o peso de 30-90 Hz medido na referência)
bp = (t % beat) / beat
bass *= np.exp(-bp * 3.2) * .9 + .1
# bumbo nos tempos 1 e 3, chimbal em contratempo
kick = np.zeros(N); hat = np.zeros(N)
kn = int(.3 * SR); kt = np.arange(kn) / SR
K = np.sin(2 * np.pi * (48 * kt + 60 * (1 - np.exp(-kt * 30)) / 30)) * np.exp(-kt * 9)
hn = int(.05 * SR); H = sosfilt(butter(2, 7000, 'high', fs=SR, output='sos'), rng.standard_normal(hn)) * np.exp(-np.arange(hn) / SR * 90)
nb = int(T / beat) + 1
for b in range(nb):
    i = int(b * beat * SR)
    if b % 2 == 0 and i < N: kick[i:i + kn] += K[:N - i]
    j = int((b + .5) * beat * SR)
    if j < N: hat[j:j + hn] += H[:N - j]
mus = pad * 0.45 + bass * 1.1 + kick * 0.6 + hat * 0.10
mus /= np.abs(mus).max()

# ---------- ducking pela voz ----------
env = np.sqrt(lfilter([1 - np.exp(-1 / (.12 * SR))], [1, -np.exp(-1 / (.12 * SR))], voz ** 2))
ref = np.percentile(env[env > 1e-4], 70)
duck = 1 - 0.55 * np.clip(env / ref, 0, 1)                        # até -7 dB quando fala
g = np.where(t < VEND, db(-5), db(-1))                           # cama baixa sob a voz, cheia no cartão final
g = lfilter([1 - np.exp(-1 / (.25 * SR))], [1, -np.exp(-1 / (.25 * SR))], g * duck)
g *= np.minimum(1, t / .3) * np.minimum(1, (T - t) / .8)         # entra suave, sai em fade
bed = mus * g * np.abs(voz).max()
lo = butter(4, 90, 'low', fs=SR, output='sos'); r = lambda x: 20*np.log10(np.sqrt(np.mean(x[int(20*SR):int(80*SR)]**2))+1e-12)
print('voz', round(r(voz),1), 'cama', round(r(bed),1), '| grave voz', round(r(sosfilt(lo,voz)),1), 'grave cama', round(r(sosfilt(lo,bed)),1))
mix = voz * db(-1) + bed

np.clip(mix / max(1e-9, np.abs(mix).max()) * .9, -1, 1).astype(np.float32).tofile(OUT / 'mix.raw')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', str(OUT / 'mix.raw'),
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', str(OUT / 'mix.wav')], check=True)
(OUT / 'mix.raw').unlink()
print('mix.wav', round(T, 2), 's')
