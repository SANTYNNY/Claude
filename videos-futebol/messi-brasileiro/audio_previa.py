"""Áudio da prévia: narração + trilha tensa sintetizada (com ducking) + SFX baixos, final em -14 LUFS.
Uso: python3 audio_previa.py <saida.wav>
"""
import sys, os, subprocess
import numpy as np
import pyloudnorm as pyln
from scipy.signal import butter, sosfilt

AQUI = os.path.dirname(os.path.abspath(__file__))
SR = 48000; DUR = 63.0; N = int(SR * DUR)
rng = np.random.default_rng(11)

def ler_narr():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(AQUI, 'narracao', 'narracao.mp3'), '-t', str(DUR),
                          '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32).copy()
    v = np.pad(v, (0, max(0, N - len(v))))[:N]
    fim = int(SR * 62.75); v[fim:] *= np.linspace(1, 0, N - fim) ** 2
    return v

def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
t = np.arange(N) / SR

# ---------------- trilha (tensa / dark) ----------------
def saw(f): return 2 * ((t * f) % 1) - 1
def trilha():
    m = np.zeros(N)
    # drone grave A1 + E2, filtrado, com LFO lento
    dr = saw(55) + 0.7 * saw(82.41) + 0.5 * saw(55.3)
    dr = lp(dr, 260, 4) * (0.55 + 0.25 * np.sin(2 * np.pi * 0.11 * t))
    m += dr * 0.5
    # pulso de sub a 100 bpm (tum ... tum)
    beat = 0.6
    for k in np.arange(0, DUR, beat):
        i = int(k * SR); L = int(0.45 * SR)
        if i + L > N: break
        tt = np.arange(L) / SR
        f = 48 + 60 * np.exp(-tt * 30)
        m[i:i + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7) * (0.9 if int(k / beat) % 4 == 0 else 0.55)
    # pad agudo (cordas) A4/C5/E5 com tremolo
    pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in [(440, 0), (523.25, 1), (659.25, 2), (220, 0.5)])
    pad = lp(pad, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 4.2 * t)) * 0.08
    m += pad * np.clip((t - 8) / 6, 0, 1)
    # hats a partir de 36 s (mais urgência)
    hat = hp(rng.normal(0, 1, N), 7000, 4)
    env = np.zeros(N)
    for k in np.arange(36.14, DUR, beat / 2):
        i = int(k * SR); L = int(0.06 * SR)
        if i + L > N: break
        env[i:i + L] += np.exp(-np.arange(L) / SR * 60)
    m += hat * env * 0.25
    # corte antes das viradas ("Só que..." 25.7 / "Hoje" 36.14)
    g = np.ones(N)
    for a, b in [(25.25, 25.70), (35.75, 36.14)]:
        ia, ib = int(a * SR), int(b * SR); g[ia:ib] = 0.0
        g[ia - 2400:ia] = np.linspace(1, 0, 2400)
    m *= g
    return m

# ---------------- SFX ----------------
def whoosh(L=0.35, a=300, b=3000):
    n = int(L * SR); x = rng.normal(0, 1, n)
    out = np.zeros(n); seg = 256
    for i in range(0, n, seg):
        k = i / n; fc = a + (b - a) * (k if k < 0.6 else 0.6 - (k - 0.6))
        out[i:i + seg] = bp(x[i:i + seg], max(fc * 0.7, 50), fc * 1.3, 1)
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return out * env
def impacto(L=1.2):
    n = int(L * SR); tt = np.arange(n) / SR
    f = 40 + 90 * np.exp(-tt * 18)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.5)
    x += lp(rng.normal(0, 1, n), 1200) * np.exp(-tt * 12) * 0.6
    return x
def clique():
    n = int(0.03 * SR); return hp(rng.normal(0, 1, n), 2000) * np.exp(-np.arange(n) / SR * 200)
def riser(L=1.6):
    n = int(L * SR); tt = np.arange(n) / SR
    x = bp(rng.normal(0, 1, n), 800, 6000, 2) * (tt / L) ** 2
    x += np.sin(2 * np.pi * (200 + 600 * (tt / L) ** 2) * tt) * (tt / L) ** 2 * 0.3
    return x
def glitch_som(L=0.35):
    n = int(L * SR); x = np.sign(np.sin(2 * np.pi * 70 * np.arange(n) / SR)) * rng.normal(0.6, 0.4, n)
    x *= (rng.random(n // 400 + 1) > 0.4).repeat(400)[:n]
    return bp(x, 200, 5000) * np.linspace(1, 0.2, n)

def sfx():
    s = np.zeros(N)
    def put(x, tt, g):
        i = int(tt * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(N, i + len(x)); s[i:j] += x[:j - i] * g
    W = whoosh()
    for tt in [0.0, 1.22, 3.95, 4.36, 5.75, 7.52, 10.04, 12.18, 13.55, 14.86, 16.72, 18.32, 19.5, 23.64, 27.42, 27.6,
               29.0, 33.08, 38.42, 39.26, 41.42, 43.9, 45.2, 48.6, 50.56, 51.04, 51.58, 52.26, 54.88, 57.3, 59.4, 61.0]:
        put(W, tt - 0.1, 0.10)
    for tt, g in [(3.06, 0.55), (31.54, 0.5), (32.26, 0.3), (23.5, 0.3), (2.8, 0.25), (36.14, 0.35), (59.22, 0.25)]:
        put(impacto(), tt, g)
    for k in range(4): put(clique(), 10.5 + k * 0.12, 0.2)
    put(riser(1.5), 25.7 - 1.5 - 0.45, 0.12); put(riser(1.4), 36.14 - 1.4 - 0.4, 0.12)
    put(glitch_som(), 25.7, 0.18)
    return s

def rms_env(x, win=0.08):
    n = int(win * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same'))
    return lp(e, 6, 1)

if __name__ == '__main__':
    v = ler_narr()
    # compressão simples da voz (LRA baixo)
    env = rms_env(v) + 1e-4
    alvo = np.percentile(env[env > 0.01], 70)
    gv = np.clip((alvo / env) ** 0.45, 0.6, 2.2)
    v = np.tanh(v * gv * 1.1) * 0.9
    m = trilha(); m /= np.max(np.abs(m)) + 1e-9
    # ducking: trilha cai ~8 dB quando há voz
    voz = np.clip(rms_env(v) / (alvo * 1.2), 0, 1)
    duck = 1 - 0.6 * lp(voz, 3, 1).clip(0, 1)
    meter = pyln.Meter(SR)
    lv = meter.integrated_loudness(v)
    m = m * (10 ** ((lv - 17 - meter.integrated_loudness(m)) / 20)) * duck
    s = sfx(); s = s / (np.max(np.abs(s)) + 1e-9) * 0.5
    mix = v + m + s
    mix = mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20)
    pk = np.max(np.abs(mix))
    if pk > 0.89: mix = np.tanh(mix / 0.89) * 0.89
    mix = mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20)
    mix = np.clip(mix, -0.95, 0.95)
    print('LUFS', round(meter.integrated_loudness(mix), 2), 'pico', round(float(np.max(np.abs(mix))), 3))
    st = np.stack([mix, mix], 1).astype(np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1]], input=st.tobytes())
