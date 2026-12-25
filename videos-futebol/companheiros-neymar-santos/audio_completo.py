import os
"""Áudio do vídeo (companheiros do Neymar): narração comprimida + trilha sintetizada que muda de clima por bloco
(tensa / épica / suspense / emocional), com ducking e cortes de silêncio antes das viradas,
+ SFX baixos tirados dos eventos do vídeo (video_completo.py ... eventos). Final em -14 LUFS.
Uso: python3 audio_completo.py <eventos.json> <saida.wav>
"""
import sys, json, subprocess
import numpy as np
import pyloudnorm as pyln
from scipy.signal import butter, sosfilt
from audio_previa_v2 import tecla, papel, toque, carimbo, caneta, brilho
from audio_previa import whoosh, impacto, riser

SR = 48000; DUR = float(os.environ.get("DUR_AUDIO", 77.5)); N = int(SR * DUR)
rng = np.random.default_rng(21)
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)

BLOCOS = [(0, 43.15, 'agitada'), (43.15, 84.9, 'epica'), (92.6, 109.34, 'epica'), (109.6, 186.84, 'suspense'),
          (186.84, 257.27, 'epica'), (257.27, 343.48, 'tensa'), (343.48, 368.45, 'suspense'), (368.45, 399.02, 'epica'),
          (399.02, 436.59, 'emocional'), (436.59, 459.0, 'emocional')]
CORTES = [10.7, 32.55, 109.3, 257.2, 343.4]   # silêncio curto antes da virada
IMPACTOS = [(10.84, 0.45), (22.52, 0.5), (30.62, 0.4), (46.05, 0.4), (109.34, 0.5), (151.4, 0.4), (257.5, 0.45),
            (346.8, 0.5), (353.4, 0.4), (366.0, 0.4), (424.0, 0.4)]
LUZ = [5.5, 43.15, 103.1, 164.4]
RISERS = [25.7, 36.14, 109.34, 160.05, 257.27, 343.48, 399.02]
# som original do lance (pausa do roteiro): (tempo no vídeo, fonte, início na fonte, duração)
ORIG = [(85.2, 'V03', 61.5, 5.15), (90.35, 'V03', 46.5, 2.25)]
_EM = 'dados/emendas.json'
EMENDAS = json.load(open(_EM)) if os.path.exists(_EM) else []
def novo(x):  # tempo da narração original -> tempo da narração emendada (igual ao video.py)
    d = 0.0
    for a, b, n in EMENDAS:
        if x >= b: d += n - (b - a)
        elif x > a: return a + d + (x - a) * n / (b - a)
    return x + d
BLOCOS = [(novo(a), novo(b), k) for a, b, k in BLOCOS]; CORTES = [novo(c) for c in CORTES]
IMPACTOS = [(novo(a), g) for a, g in IMPACTOS]; LUZ = [novo(x) for x in LUZ]
BLOCOS = [(a, min(b, DUR), k) for a, b, k in BLOCOS if a < DUR - 1]
CORTES = [c for c in CORTES if c < DUR - 1]; IMPACTOS = [x for x in IMPACTOS if x[0] < DUR - 1]; LUZ = [x for x in LUZ if x < DUR - 1]

def nota(f, n, dec=1.2):
    tt = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * h * tt) for h, a in [(1, 1), (2, 0.45), (3, 0.2), (4, 0.1)]) * np.exp(-tt * dec)

def kick(n):
    tt = np.arange(n) / SR; f = 50 + 90 * np.exp(-tt * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)

def secao(kind, a, b):
    n = int((b - a) * SR); t = a + np.arange(n) / SR; x = np.zeros(n)
    def saw(f): return 2 * ((t * f) % 1) - 1
    if kind == 'tensa':
        x += lp(saw(55) + 0.7 * saw(82.41) + 0.5 * saw(55.3), 260, 4) * (0.55 + 0.25 * np.sin(2 * np.pi * 0.11 * t)) * 0.5
        for k in np.arange(np.ceil(a / 0.6) * 0.6, b, 0.6):
            i = int((k - a) * SR); L = min(int(0.45 * SR), n - i)
            if L > 0: x[i:i + L] += kick(L) * (0.8 if int(k / 0.6) % 4 == 0 else 0.5)
        x += lp(sum(np.sin(2 * np.pi * f * t + p) for f, p in [(440, 0), (523.25, 1), (659.25, 2)]), 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 4.2 * t)) * 0.07
        hat = hp(rng.normal(0, 1, n), 7000, 4); env = np.zeros(n)
        for k in np.arange(np.ceil(a / 0.3) * 0.3, b, 0.3):
            i = int((k - a) * SR); L = min(int(0.05 * SR), n - i)
            if L > 0: env[i:i + L] += np.exp(-np.arange(L) / SR * 60)
        x += hat * env * 0.18
    elif kind == 'epica':
        prog = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (261.63, 329.63, 392.0), (196.0, 246.94, 293.66)]
        for c in range(int(np.ceil((b - a) / 2.0))):
            i = c * int(2.0 * SR); L = min(int(2.0 * SR), n - i)
            if L <= 0: break
            ch = prog[int((a + c * 2.0) / 2.0) % 4]; tt = t[i:i + L]
            pad = sum(2 * ((tt * f) % 1) - 1 for f in ch) + 0.8 * (2 * ((tt * ch[0] / 2) % 1) - 1)
            x[i:i + L] += lp(pad, 1400, 2) * 0.22 * np.minimum(1, np.arange(L) / (0.05 * SR))
        for k in np.arange(np.ceil(a / 0.5) * 0.5, b, 0.5):
            i = int((k - a) * SR); L = min(int(0.4 * SR), n - i)
            if L <= 0: continue
            x[i:i + L] += kick(L) * 0.9
            if int(k / 0.5) % 2 == 1:
                x[i:i + L] += bp(rng.normal(0, 1, L), 1500, 6000) * np.exp(-np.arange(L) / SR * 18) * 0.45
        x += lp(sum(np.sin(2 * np.pi * f * t) for f in (880, 1046.5)), 3000) * 0.05 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t))
    elif kind == 'suspense':
        x += np.sin(2 * np.pi * 73.4 * t) * 0.35 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.75 * t)) ** 2
        x += (np.sin(2 * np.pi * 622.25 * t) + np.sin(2 * np.pi * 659.25 * t)) * 0.03
        tick = hp(rng.normal(0, 1, n), 5000, 4); env = np.zeros(n)
        for k in np.arange(np.ceil(a / (1 / 3)) / 3, b, 1 / 3):
            i = int((k - a) * SR); L = min(int(0.03 * SR), n - i)
            if L > 0: env[i:i + L] += np.exp(-np.arange(L) / SR * 120)
        x += tick * env * 0.25
        for k in np.arange(np.ceil(a / (4 / 3)) * 4 / 3, b, 4 / 3):
            i = int((k - a) * SR); L = min(int(0.5 * SR), n - i)
            if L > 0: x[i:i + L] += kick(L) * 0.6
    elif kind == 'agitada':  # ~140 bpm: bumbo em todo tempo, palma no 2 e 4, chimbal no contratempo, baixo em colcheias e arpejo
        bt = 60 / 140; prog = [(110.0, 130.81, 164.81), (87.31, 110.0, 130.81), (130.81, 164.81, 196.0), (98.0, 123.47, 146.83)]
        for j, k in enumerate(np.arange(np.ceil(a / bt) * bt, b, bt)):
            i = int((k - a) * SR); L = min(int(0.35 * SR), n - i)
            if L <= 0: continue
            nb = int(round(k / bt))
            x[i:i + L] += kick(L) * 1.0
            if nb % 2 == 1:
                x[i:i + L] += bp(rng.normal(0, 1, L), 900, 4000) * np.exp(-np.arange(L) / SR * 22) * 0.6
            ih = i + int(bt / 2 * SR); Lh = min(int(0.06 * SR), n - ih)
            if Lh > 0: x[ih:ih + Lh] += hp(rng.normal(0, 1, Lh), 7000, 4) * np.exp(-np.arange(Lh) / SR * 70) * 0.35
            ch = prog[(nb // 8) % 4]
            for h in range(2):
                ib = i + int(h * bt / 2 * SR); Lb = min(int(bt / 2 * SR), n - ib)
                if Lb <= 0: continue
                tb = np.arange(Lb) / SR
                x[ib:ib + Lb] += lp(2 * ((tb * ch[0] / 2) % 1) - 1, 380, 2) * 0.35 * np.exp(-tb * 5)
            for h in range(4):
                ia_ = i + int(h * bt / 4 * SR); La = min(int(bt / 4 * SR), n - ia_)
                if La <= 0: continue
                ta = np.arange(La) / SR
                x[ia_:ia_ + La] += np.sin(2 * np.pi * ch[h % 3] * 4 * ta) * np.exp(-ta * 18) * 0.06
        x += lp(sum(2 * ((t * f) % 1) - 1 for f in (220.0, 261.63, 329.63)), 900, 2) * 0.06
    elif kind == 'emocional':
        acordes = [(220.0, 261.63, 329.63, 440.0), (174.61, 220.0, 261.63, 349.23), (130.81, 196.0, 261.63, 329.63), (196.0, 246.94, 293.66, 392.0)]
        passo = 0.43
        for j, k in enumerate(np.arange(np.ceil(a / passo) * passo, b, passo)):
            i = int((k - a) * SR); L = min(int(2.2 * SR), n - i)
            if L <= 0: continue
            ch = acordes[int(k / (passo * 8)) % 4]
            x[i:i + L] += nota(ch[int(k / passo) % 4], L, 1.6) * 0.22
        x += lp(sum(np.sin(2 * np.pi * f * t) for f in (110, 164.8)), 600) * 0.12
    return x

def trilha():
    m = np.zeros(N); fade = int(0.6 * SR)
    for a, b, kind in BLOCOS:
        a2 = max(0, a - 0.6); s = secao(kind, a2, b)
        s /= np.max(np.abs(s)) + 1e-9
        if kind == 'emocional': s *= 0.8
        i0 = int(a2 * SR); s = s[:N - i0]
        if a2 > 0: s[:fade] *= np.linspace(0, 1, fade)
        j = min(N, i0 + len(s))
        # sai em fade no fim do bloco
        out = s.copy(); fe = min(fade, len(out)); out[-fe:] *= np.linspace(1, 0, fe)
        m[i0:j] += out[:j - i0]
    g = np.ones(N)
    for c in CORTES:
        ia, ib = int((c - 0.45) * SR), int(c * SR); g[ia:ib] = 0
        g[ia - 2400:ia] = np.minimum(g[ia - 2400:ia], np.linspace(1, 0, 2400))
    for a, src, ini, d in ORIG:  # música baixa durante o som original
        ia, ib = int((a - 0.3) * SR), int((a + d + 0.3) * SR); g[ia:ib] *= 0.15
    fim = int((DUR - 1.5) * SR); g[fim:] *= np.linspace(1, 0, N - fim)
    return m * g

def sfx(eventos):
    s = np.zeros(N)
    def put(x, tt, gv):
        i = int(tt * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(N, i + len(x))
        if j > i: s[i:j] += x[:j - i] * gv
    for kind, t0, ex in eventos:
        if kind == 'maquina':
            for k in range(int(ex)): put(tecla(), t0 + k / 34, 0.09)
        elif kind == 'gigante': put(whoosh(0.3), t0 - 0.08, 0.07)
        elif kind == 'cair': put(papel(0.18), t0 - 0.05, 0.15); put(toque(), t0 + 0.18, 0.2)
        elif kind == 'subir': put(whoosh(0.35, 200, 1800), t0 - 0.12, 0.10); put(toque(), t0 + 0.25, 0.2)
        elif kind == 'papel': put(papel(0.25), t0 - 0.03, 0.14)
        elif kind == 'carimbo': put(carimbo(), t0 + 0.1, 0.42)
        elif kind == 'caneta': put(caneta(max(0.1, ex)), t0, 0.12)
        elif kind == 'postit': put(papel(0.25), t0, 0.14); put(caneta(max(0.2, ex / 13)), t0 + 0.25, 0.08)
        elif kind == 'tracos':
            for k in range(int(ex)): put(caneta(0.08), t0 + k * 0.07, 0.12)
        elif kind == 'contador':
            for tt in np.arange(t0, t0 + ex, 0.035): put(tecla(), tt, 0.05)
    for tt, gv in IMPACTOS: put(impacto(), tt, gv)
    for c in RISERS: put(riser(1.4), c - 1.4 - 0.45, 0.11)
    for tt in LUZ: put(brilho(0.6), tt, 0.10)
    return s

def rms_env(x, win=0.08):
    n = int(win * SR); k = np.ones(n) / n
    return lp(np.sqrt(np.convolve(x ** 2, k, 'same')), 6, 1)

if __name__ == '__main__':
    eventos = json.load(open(sys.argv[1]))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', ('narracao/narracao_final.mp3' if os.path.exists('narracao/narracao_final.mp3') else 'narracao/narracao.mp3'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32).astype(np.float64); v = np.pad(v, (0, max(0, N - len(v))))[:N]
    env = rms_env(v) + 1e-4; alvo = np.percentile(env[env > 0.01], 70)
    v = np.tanh(v * np.clip((alvo / env) ** 0.45, 0.6, 2.2) * 1.1) * 0.9
    m = trilha()
    duck = 1 - 0.6 * lp(np.clip(rms_env(v) / (alvo * 1.2), 0, 1), 3, 1).clip(0, 1)
    meter = pyln.Meter(SR); lv = meter.integrated_loudness(v)
    m = m * (10 ** ((lv - 17 - meter.integrated_loudness(m)) / 20)) * duck
    s = sfx(eventos); s = s / (np.max(np.abs(s)) + 1e-9) * 0.5
    o = np.zeros(N)
    for a, src, ini, d in ORIG:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ini), '-t', str(d), '-i', f'fontes/{src}.mp4', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        x = np.frombuffer(r, np.float32).astype(np.float64)
        if not len(x): continue
        fd = int(0.12 * SR); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
        x = x * 10 ** ((lv - 2 - meter.integrated_loudness(np.pad(x, (0, SR)))) / 20)
        i0 = int(a * SR); o[i0:i0 + len(x)] += x[:N - i0]
    mix = v + m + s + o
    mix = mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20)
    if np.max(np.abs(mix)) > 0.89: mix = np.tanh(mix / 0.89) * 0.89
    mix = np.clip(mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20), -0.95, 0.95)
    print('LUFS', round(meter.integrated_loudness(mix), 2))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[2]],
                   input=np.stack([mix, mix], 1).astype(np.float32).tobytes())
