"""Trilhas e efeitos sonoros sintetizados (originais, no clima das referências: sitcom de futebol).
Tudo em numpy, 48 kHz mono. Nada é copiado das trilhas dos vídeos de referência."""
import numpy as np
from scipy import signal

SR = 48000
RNG = np.random.default_rng(7)


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=0.1, sus=1.0):
    e = np.ones(n) * sus
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, sus, na)
    if nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def decay(n, tau):
    return np.exp(-np.arange(n) / SR / tau)


def bp(x, lo, hi, o=2):
    b, a = signal.butter(o, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], 'band')
    return signal.lfilter(b, a, x)


def lp(x, f, o=2):
    b, a = signal.butter(o, min(f / (SR / 2), 0.99))
    return signal.lfilter(b, a, x)


def hp(x, f, o=2):
    b, a = signal.butter(o, f / (SR / 2), 'high')
    return signal.lfilter(b, a, x)


def nota(n):  # número MIDI -> Hz
    return 440 * 2 ** ((n - 69) / 12)


def ruido(d):
    return RNG.standard_normal(int(d * SR))


def rosa(d):
    w = ruido(d)
    b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]
    a = [1, -2.494956002, 2.017265875, -0.522189400]
    return signal.lfilter(b, a, w) * 4


def norm(x, pk=0.9):
    m = np.abs(x).max()
    return x * (pk / m) if m > 0 else x


def mix(dst, src, t0, g=1.0):
    i = int(t0 * SR)
    if i >= len(dst): return
    s = src[: len(dst) - i]
    dst[i:i + len(s)] += s * g


def reverb(x, wet=0.25, tam=1.2):
    n = int(tam * SR)
    ir = rosa(tam) * decay(n, tam / 5)
    ir = lp(ir, 5000)
    ir /= np.abs(ir).sum() / 8
    y = signal.fftconvolve(x, ir)[: len(x)]
    return x * (1 - wet) + norm(y, np.abs(x).max() + 1e-9) * wet


# ---------------------------------------------------------------- instrumentos
def pizz(f, d=0.35):
    t = t_(d)
    x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t))
    return lp(x * decay(len(t), 0.09) * env(len(t), 0.002, 0.03), 3500)


def fagote(f, d):
    t = t_(d)
    ph = 2 * np.pi * f * t
    x = signal.sawtooth(ph) * 0.6 + signal.square(ph, 0.3) * 0.3
    return lp(x, 900) * env(len(t), 0.03, 0.05)


def acordeao(f, d):
    t = t_(d)
    trem = 1 + 0.25 * np.sin(2 * np.pi * 6.2 * t)
    x = sum(signal.sawtooth(2 * np.pi * f * k * t) * g for k, g in ((1, .5), (1.004, .5), (0.996, .4), (2, .15)))
    return bp(x, 200, 4000) * trem * env(len(t), 0.03, 0.06)


def metal(fs, d, brilho=2500):
    t = t_(d)
    x = sum(signal.sawtooth(2 * np.pi * f * t * (1 + 0.002 * np.sin(2 * np.pi * 5 * t))) for f in fs)
    e = env(len(t), 0.04, 0.2)
    return lp(x, brilho) * e / len(fs)


def bumbo(d=0.5, f0=110, f1=45):
    t = t_(d)
    fr = f1 + (f0 - f1) * np.exp(-t * 18)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * decay(len(t), 0.18)


def tambor(d=0.4, f=180):
    t = t_(d)
    return (np.sin(2 * np.pi * f * t * (1 - 0.3 * t)) * 0.7 + bp(ruido(d), 150, 1200) * 0.5) * decay(len(t), 0.12)


def caixa(d=0.25):
    t = t_(d)
    return (bp(ruido(d), 800, 8000) * 0.8 + np.sin(2 * np.pi * 200 * t) * 0.4) * decay(len(t), 0.07)


def chimbal(d=0.08):
    return hp(ruido(d), 7000) * decay(int(d * SR), 0.02)


def timpano(f=60, d=1.5):
    t = t_(d)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 1.5 * t)) * decay(len(t), 0.5) * env(len(t), 0.004, 0.2)


# ---------------------------------------------------------------- trilhas
def trilha_ct(d, bpm=116):
    """Pizzicato de comédia com fagote: clima de treino/sacanagem."""
    out = np.zeros(int(d * SR)); b = 60 / bpm
    mel = [72, None, 76, 79, None, 76, 74, None, 71, None, 74, 77, None, 74, 72, None]
    bas = [48, 55, 52, 55, 47, 55, 50, 55]
    k = 0; tt = 0
    while tt < d:
        n = mel[k % len(mel)]
        if n: mix(out, pizz(nota(n)), tt, 0.35)
        if k % 2 == 0:
            mix(out, fagote(nota(bas[(k // 2) % len(bas)]), b * 0.8), tt, 0.28)
        if k % 4 == 2: mix(out, chimbal(), tt, 0.08)
        tt += b / 2; k += 1
    return reverb(out, 0.18, 0.8)


def trilha_paris(d, bpm=168):
    """Valsa musette no acordeão (3/4)."""
    out = np.zeros(int(d * SR)); b = 60 / bpm
    mel = [76, 77, 79, 84, 83, 81, 79, 77, 76, 74, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 74, 72, None, None]
    acordes = [(48, (60, 64, 67)), (43, (59, 62, 67)), (45, (57, 60, 64)), (41, (57, 60, 65))]
    i = 0; tt = 0
    while tt < d:
        bas, ac = acordes[(i // 6) % 4]
        if i % 3 == 0: mix(out, fagote(nota(bas - 12), b * 0.9), tt, 0.25)
        else: mix(out, sum(acordeao(nota(n), b * 0.6) for n in ac) / 3, tt, 0.18)
        n = mel[i % len(mel)]
        if n: mix(out, acordeao(nota(n), b * 0.95), tt, 0.3)
        tt += b; i += 1
    return reverb(out, 0.25, 1.4)


def trilha_estadio(d, bpm=96):
    """Épico: bumbos, caixa e metais em quintas."""
    out = np.zeros(int(d * SR)); b = 60 / bpm
    prog = [(50, 57, 62), (46, 53, 58), (48, 55, 60), (45, 52, 57)]
    i = 0; tt = 0
    while tt < d:
        if i % 4 in (0, 2): mix(out, bumbo(0.6), tt, 0.7)
        if i % 4 in (1, 3): mix(out, caixa(), tt, 0.35)
        mix(out, chimbal(), tt + b / 2, 0.08)
        if i % 4 == 0:
            ac = prog[(i // 4) % 4]
            mix(out, metal([nota(n) for n in ac] + [nota(ac[0] + 12)], b * 3.6, 2200), tt, 0.32)
            mix(out, timpano(nota(ac[0] - 12), 1.2), tt, 0.4)
        tt += b; i += 1
    return reverb(out, 0.3, 1.8)


def trilha_coletiva(d, bpm=92):
    """Pizz discreto e suspeito (pulso + notas cromáticas)."""
    out = np.zeros(int(d * SR)); b = 60 / bpm
    mel = [62, None, 61, None, 62, None, 65, 64, None, 62, None, 61, 58, None, None, None]
    i = 0; tt = 0
    while tt < d:
        if i % 2 == 0: mix(out, pizz(nota(38), 0.4), tt, 0.4)
        n = mel[i % len(mel)]
        if n: mix(out, pizz(nota(n + 12), 0.3), tt, 0.25)
        tt += b / 2; i += 1
    return reverb(out, 0.2, 1.0)


def trilha_vestiario(d, bpm=100):
    """Assobio relaxado + violão leve."""
    out = np.zeros(int(d * SR)); b = 60 / bpm
    mel = [79, 81, 79, 76, None, 74, 76, 79, None, None, 81, 83, 81, 79, None, None]
    i = 0; tt = 0
    while tt < d:
        n = mel[i % len(mel)]
        if n:
            t = t_(b * 0.48)
            fr = nota(n) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t))
            x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(len(t), 0.03, 0.08) + 0.03 * bp(ruido(b * 0.48), 1500, 4000)
            mix(out, x, tt, 0.18)
        if i % 4 == 0:
            for k, m in enumerate((55, 59, 62, 67)):
                mix(out, pizz(nota(m), 0.8), tt + k * 0.025, 0.12)
        tt += b / 2; i += 1
    return reverb(out, 0.25, 1.2)


# ---------------------------------------------------------------- efeitos
def apito(d=0.9):
    t = t_(d)
    trill = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 34 * t))
    fr = 2950 + 60 * np.sin(2 * np.pi * 34 * t)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * trill + 0.15 * bp(ruido(d), 2500, 4000)
    return x * env(len(t), 0.01, 0.12)


def passaros(d):
    out = np.zeros(int(d * SR)); tt = 0.1
    while tt < d - 0.5:
        n = RNG.integers(2, 6); f0 = RNG.uniform(2800, 4800)
        for k in range(n):
            ch = t_(RNG.uniform(0.05, 0.11))
            fr = f0 * (1 + 0.35 * np.sin(np.pi * ch / ch[-1])) * RNG.uniform(.9, 1.1)
            x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * np.arange(len(ch)) / len(ch))
            mix(out, x, tt + k * 0.13, RNG.uniform(0.05, 0.12))
        tt += RNG.uniform(0.6, 1.8)
    return out + 0.012 * lp(rosa(d), 600)  # vento leve


def torcida(d, nivel=1.0):
    base = bp(rosa(d), 250, 3500)
    t = t_(d)
    mod = 0.75 + 0.25 * np.sin(2 * np.pi * 0.13 * t + 1) * np.sin(2 * np.pi * 0.31 * t)
    out = base * mod * 0.25
    for _ in range(int(d * 3)):  # gritos isolados
        c = t_(RNG.uniform(0.3, 0.8)); f = RNG.uniform(250, 600)
        x = signal.sawtooth(2 * np.pi * f * c * (1 + 0.1 * c)) * np.sin(np.pi * np.arange(len(c)) / len(c))
        mix(out, bp(x, 400, 2500), RNG.uniform(0, d), 0.04)
    return out * nivel


def apitos_torcida(d):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 1.5)):
        mix(out, apito(RNG.uniform(.2, .5)) * 0.5, RNG.uniform(0, d - .5), RNG.uniform(.02, .06))
    return out


def fogos(d=1.6):
    t = t_(d)
    estouro = lp(ruido(d), 900) * decay(len(t), 0.25) * 1.2
    estalos = np.zeros(len(t))
    for _ in range(40):
        i = int(RNG.uniform(0.15, d - 0.1) * SR)
        n = int(0.006 * SR); estalos[i:i + n] += hp(ruido(0.006), 3000) * RNG.uniform(.2, .6)
    return estouro + estalos * decay(len(t), 0.6)


def obturador():
    a = hp(ruido(0.012), 2000) * decay(int(0.012 * SR), 0.003)
    b = bp(ruido(0.03), 1500, 6000) * decay(int(0.03 * SR), 0.008)
    out = np.zeros(int(0.12 * SR)); mix(out, a, 0, 1); mix(out, b, 0.055, 0.8)
    return out


def chicote(d=0.45, sobe=True):
    t = t_(d); n = len(t)
    x = ruido(d); y = np.zeros(n)
    fs = np.linspace(300, 4000, n) if sobe else np.linspace(4000, 300, n)
    for k in range(0, n, 512):  # varredura de filtro em blocos
        f = fs[k]; y[k:k + 512] = bp(x[k:k + 512 + 256], max(f * .6, 60), f * 1.6)[:len(y[k:k + 512])]
    return y * np.sin(np.pi * np.arange(n) / n) ** 2


def impacto():
    return bumbo(0.9, 90, 32) * 1.2 + lp(ruido(0.9), 300) * decay(int(0.9 * SR), 0.2) * 0.5


def brilho():
    t = t_(0.7)
    return sum(np.sin(2 * np.pi * f * t) * decay(len(t), 0.25) for f in (2093, 2637, 3136, 4186)) / 4


def ding():
    t = t_(0.8)
    return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1975 * t)) * decay(len(t), 0.2)


def motor(d):
    t = t_(d)
    x = signal.sawtooth(2 * np.pi * (42 + 2 * np.sin(2 * np.pi * .3 * t)) * t) * 0.5
    return lp(x + 0.6 * lp(rosa(d), 400), 250) * 0.5


def rangido(d=0.9):
    t = t_(d)
    fr = 380 + 140 * np.sin(2 * np.pi * 1.3 * t)
    x = signal.sawtooth(2 * np.pi * np.cumsum(fr) / SR) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * t)))
    return bp(x, 500, 3000) * np.sin(np.pi * t / d)


def disco_arranhado():
    t = t_(0.6)
    fr = 900 * np.abs(np.sin(2 * np.pi * 2.8 * t)) + 100
    x = bp(ruido(0.6), 300, 3000) * 0.6 + signal.sawtooth(2 * np.pi * np.cumsum(fr) / SR) * 0.4
    return x * env(len(t), 0.005, 0.1)


def estocada_comica():
    """'dun dun': dois metais descendo (sting de sitcom)."""
    out = np.zeros(int(1.6 * SR))
    mix(out, metal([nota(55), nota(62)], 0.35, 1800), 0, 0.6)
    mix(out, metal([nota(54), nota(61)], 1.0, 1500), 0.4, 0.6)
    mix(out, timpano(nota(30), 1.2), 0.4, 0.6)
    return out


def orquestra_hit():
    out = metal([nota(n) for n in (50, 57, 62, 65, 69)], 1.2, 3000) * 0.8
    out[: int(1.2 * SR)] += timpano(nota(26), 1.2) * 0.8
    return out


def tremolo_tensao(d):
    t = t_(d)
    x = sum(signal.sawtooth(2 * np.pi * nota(n) * t) for n in (50, 51, 57))
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 14 * t)
    return lp(x, 2000) * trem * np.linspace(0.2, 1, len(t)) / 3


def sting_final():
    out = np.zeros(int(2.2 * SR))
    for k, n in enumerate((62, 65, 69, 74)):
        mix(out, metal([nota(n), nota(n - 12)], 0.12, 2600), k * 0.09, 0.4)
    mix(out, metal([nota(n) for n in (50, 57, 62, 66, 69)], 1.6, 3000), 0.4, 0.7)
    mix(out, timpano(nota(26), 1.6), 0.4, 0.7)
    mix(out, caixa(), 0.4, 0.5)
    return reverb(out, 0.3, 1.5)
