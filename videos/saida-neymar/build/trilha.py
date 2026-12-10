"""Trilha sonora sintetizada por cena + ambientes (estilo sitcom animada).
Cada cena tem seu clima: drone e tímpanos na abertura, pizzicato tenso no túnel, cômico no vestiário,
piano na história do guardanapo, groove na casa, marcha cômica no treino, acordeão em Paris,
fanfarra na apresentação e vinheta no logo."""
import numpy as np
from scipy.signal import butter, lfilter, fftconvolve

SR = 48000
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def t_(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): b, a = butter(o, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f, o=2): b, a = butter(o, f / (SR / 2), 'high'); return lfilter(b, a, x)
def adsr(n, a=0.01, d=0.1, s=0.7, r=0.1):
    e = np.ones(n) * s; A = int(a * SR); D = int(d * SR); R = int(r * SR)
    e[:A] = np.linspace(0, 1, A) if A else 1
    e[A:A + D] = np.linspace(1, s, len(e[A:A + D]))
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e

# ------------------------------------------------------------------ instrumentos
def pluck(f, d, amp=0.3):
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * amp
def piano(f, d, amp=0.25):
    tt = t_(d); x = sum((1 / k ** 1.6) * np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * (2.2 + k * 0.9)) for k in range(1, 7))
    return x * amp * np.minimum(1, tt / 0.004)
def rhodes(f, d, amp=0.2):
    tt = t_(d); m = np.sin(2 * np.pi * f * tt + 1.2 * np.exp(-tt * 3) * np.sin(2 * np.pi * f * 2 * tt))
    return m * np.exp(-tt * 1.6) * amp * np.minimum(1, tt / 0.006)
def saw(f, tt): return 2 * ((f * tt) % 1) - 1
def pad(f, d, amp=0.08):
    tt = t_(d); x = sum(saw(f * (1 + dt), tt) for dt in (-0.006, 0, 0.007))
    return lp(x, 1200) * adsr(len(tt), 0.5, 0.2, 0.9, 0.6) * amp
def metal(f, d, amp=0.16, brilho=2200):
    tt = t_(d); vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt * 3)
    x = saw(f * vib, tt) + 0.5 * saw(f * 1.003 * vib, tt)
    return lp(x, brilho) * adsr(len(tt), 0.035, 0.12, 0.75, 0.12) * amp
def acordeao(f, d, amp=0.09):
    tt = t_(d); tr = 1 + 0.25 * np.sin(2 * np.pi * 5.8 * tt)
    x = np.sign(np.sin(2 * np.pi * f * tt)) * 0.6 + saw(f * 1.004, tt) * 0.5 + saw(f * 0.996, tt) * 0.5
    return lp(x, 2600) * tr * adsr(len(tt), 0.03, 0.1, 0.8, 0.08) * amp
def flauta(f, d, amp=0.09):
    tt = t_(d); vib = 1 + 0.006 * np.sin(2 * np.pi * 5 * tt)
    return (np.sin(2 * np.pi * f * vib * tt) + 0.2 * np.sin(4 * np.pi * f * tt)) * adsr(len(tt), 0.04, 0.05, 0.85, 0.06) * amp
def baixo(f, d, amp=0.35):
    tt = t_(d); return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 3.5) * amp * np.minimum(1, tt / 0.005)
def bumbo(amp=0.6):
    tt = t_(0.35); return np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9) * amp
def caixa(amp=0.3):
    tt = t_(0.22); return (hp(rng.standard_normal(len(tt)), 1500) * 0.7 + np.sin(2 * np.pi * 190 * tt) * 0.4) * np.exp(-tt * 18) * amp
def chimbal(amp=0.08):
    tt = t_(0.06); return hp(rng.standard_normal(len(tt)), 7000) * np.exp(-tt * 60) * amp
def timpano(f=55, amp=0.5):
    tt = t_(1.6); return (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 1.5 * tt)) * np.exp(-tt * 2.2) * amp
def prato(amp=0.15):
    tt = t_(2.2); return hp(rng.standard_normal(len(tt)), 5000) * np.exp(-tt * 2.0) * amp

def reverb(x, tempo=1.4, mix=0.22):
    tt = t_(tempo); ir = rng.standard_normal(len(tt)) * np.exp(-tt * 5 / tempo); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 4
    w = fftconvolve(x, ir)[:len(x)]
    return x * (1 - mix) + w * mix * 3

def soma(*xs):
    out = np.zeros(max(len(x) for x in xs))
    for x in xs: out[:len(x)] += x
    return out

def poe(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    buf[i:i + len(x)] += x[:len(buf) - i] * g

ACORDES = {'C': (60, 64, 67), 'Dm': (62, 65, 69), 'Em': (64, 67, 71), 'F': (65, 69, 72), 'G': (67, 71, 74), 'Am': (69, 72, 76),
           'G7': (67, 71, 74, 77), 'Am7': (69, 72, 76, 79), 'D7': (62, 66, 69, 72), 'Gmaj7': (67, 71, 74, 78), 'Cmaj7': (60, 64, 67, 71),
           'E7': (64, 68, 71, 74), 'Bb': (70, 74, 77), 'A': (69, 73, 76), 'Fmaj7': (65, 69, 72, 76), 'Gm': (67, 70, 74), 'Dm7': (62, 65, 69, 72)}

# ------------------------------------------------------------------ cenas
def abertura(b, a, z):
    d = z - a
    for m in (38, 45, 50):
        poe(b, pad(hz(m), d + 1, 0.07), a)
    for k, tk in enumerate(np.arange(a + 0.3, z - 0.5, 2.4)):
        poe(b, timpano(hz(38 if k % 2 == 0 else 33), 0.35), tk)
    poe(b, soma(metal(hz(50), 1.2, 0.1, 1200), metal(hz(57), 1.2, 0.08, 1200)), z - 1.3)
    poe(b, soma(timpano(hz(38), 0.6), prato(0.18)), z - 0.05)

def tenso(b, a, z, bpm=104):
    be = 60 / bpm; seq = [50, 53, 50, 57, 50, 53, 56, 53]; k = 0; t = a
    while t < z:
        poe(b, pluck(hz(seq[k % 8]), be * 0.9, 0.22), t); k += 1; t += be / 2
    poe(b, pad(hz(38), z - a + 0.5, 0.05), a)

def comico(b, a, z, bpm=118):
    be = 60 / bpm; prog = ['F', 'Dm', 'Bb', 'C']; mel = [72, 74, 76, 72, 77, 76, 74, 72]; k = 0; t = a
    while t < z:
        ch = ACORDES[prog[(k // 4) % 4]]
        poe(b, pluck(hz(ch[0] - 24), be, 0.3), t)
        poe(b, pluck(hz(ch[(k % 2) + 1] - 12), be * 0.5, 0.18), t + be / 2)
        if k % 2 == 0: poe(b, metal(hz(mel[(k // 2) % 8] - 12), be * 0.8, 0.05, 900), t)
        k += 1; t += be

def ternura(b, a, z, bpm=72):
    be = 60 / bpm; prog = ['C', 'Am', 'F', 'G']; k = 0; t = a
    while t < z:
        ch = ACORDES[prog[(k // 4) % 4]]
        poe(b, piano(hz(ch[k % 3] + (12 if k % 4 == 3 else 0)), be * 2, 0.16), t)
        if k % 4 == 0:
            poe(b, piano(hz(ch[0] - 12), be * 4, 0.14), t); poe(b, pad(hz(ch[0]), be * 4, 0.03), t)
        k += 1; t += be

def groove(b, a, z, bpm=86):
    be = 60 / bpm; prog = ['Am7', 'D7', 'Gmaj7', 'Cmaj7']; k = 0; t = a
    while t < z:
        ch = ACORDES[prog[(k // 4) % 4]]
        if k % 4 == 0:
            for m in ch: poe(b, rhodes(hz(m), be * 3.5, 0.07), t)
            poe(b, baixo(hz(ch[0] - 24), be * 1.5, 0.35), t)
        if k % 4 == 2: poe(b, baixo(hz(ch[0] - 24 + 7), be, 0.3), t + be * 0.5)
        poe(b, bumbo(0.45) if k % 2 == 0 else caixa(0.22), t)
        poe(b, chimbal(0.06), t); poe(b, chimbal(0.04), t + be / 2)
        k += 1; t += be

def marcha(b, a, z, bpm=124):
    be = 60 / bpm; prog = ['G', 'C', 'G', 'D7']; mel = [79, 81, 83, 79, 84, 83, 81, 79, 78, 79, 81, 74]; k = 0; t = a
    while t < z:
        ch = ACORDES[prog[(k // 4) % 4]]
        poe(b, metal(hz(ch[0] - 24), be * 0.45, 0.12, 700), t) if k % 2 == 0 else poe(b, metal(hz(ch[1] - 12), be * 0.4, 0.07, 1200), t)
        poe(b, caixa(0.14), t + be / 2); poe(b, caixa(0.08), t + be * 0.75)
        poe(b, flauta(hz(mel[k % 12]), be * 0.9, 0.06), t)
        k += 1; t += be

def valsa(b, a, z, bpm=96):
    be = 60 / bpm; prog = ['Am', 'Dm', 'E7', 'Am', 'F', 'Dm', 'E7', 'Am']; mel = [76, 77, 76, 74, 72, 71, 72, 74, 76, 81, 80, 76]; k = 0; t = a
    while t < z:
        ch = ACORDES[prog[(k // 3) % 8]]
        if k % 3 == 0: poe(b, baixo(hz(ch[0] - 24), be, 0.28), t)
        else:
            for m in ch: poe(b, acordeao(hz(m - 12), be * 0.6, 0.03), t)
        poe(b, acordeao(hz(mel[k % 12]), be * 0.95, 0.05), t)
        k += 1; t += be
    poe(b, pad(hz(57), z - a, 0.03), a)

def fanfarra(b, a, z, bpm=108):
    be = 60 / bpm; prog = ['C', 'F', 'G', 'C']; mel = [72, 76, 79, 84, 79, 76, 77, 81, 79, 76, 74, 72]; k = 0; t = a
    poe(b, soma(timpano(hz(36), 0.6), prato(0.2)), a)
    while t < z:
        ch = ACORDES[prog[(k // 4) % 4]]
        if k % 4 == 0:
            for m in ch: poe(b, metal(hz(m - 12), be * 3.6, 0.05, 1800), t)
            poe(b, timpano(hz(ch[0] - 24), 0.25), t)
        poe(b, metal(hz(mel[k % 12]), be * 0.9, 0.07, 3000), t)
        poe(b, bumbo(0.35) if k % 2 == 0 else caixa(0.18), t)
        k += 1; t += be

def ferrao(b, t, tipo):
    """Efeitos musicais curtos (stings)."""
    if tipo == 'impacto':
        for m in (48, 55, 60, 63): poe(b, metal(hz(m), 0.9, 0.08, 2500), t)
        poe(b, soma(timpano(hz(36), 0.5), prato(0.14)), t)
    elif tipo == 'trombone':
        for k, m in enumerate((58, 57, 56)): poe(b, metal(hz(m - 12), 0.45, 0.14, 900), t + k * 0.45)
        tt = t_(1.2); f = hz(43) * (1 + 0.03 * np.sin(2 * np.pi * 6 * tt)); poe(b, lp(saw(f, tt), 900) * np.exp(-tt * 1.5) * 0.14, t + 1.35)
    elif tipo == 'dundun':
        for k, (m, d) in enumerate(((43, 0.35), (42, 0.35), (41, 1.4))):
            poe(b, metal(hz(m), d, 0.16, 1100) + metal(hz(m + 12), d, 0.08, 1500), t + k * 0.4)
        poe(b, timpano(hz(31), 0.5), t + 0.8)
    elif tipo == 'vinheta':
        for k, m in enumerate((72, 76, 79, 84)): poe(b, soma(piano(hz(m), 1.8, 0.14), metal(hz(m - 12), 0.6, 0.05, 2500)), t + k * 0.13)
        for m in (60, 64, 67, 72): poe(b, pad(hz(m), 2.6, 0.04), t + 0.5)
        poe(b, prato(0.12), t + 0.5)
    elif tipo == 'apito_deslizante':
        tt = t_(0.7); f = 600 + 1400 * (tt / 0.7) ** 1.5; poe(b, np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.12 * adsr(len(tt), 0.02, 0.1, 0.9, 0.1), t)
    elif tipo == 'boing':
        tt = t_(0.6); f = 180 + 120 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt * 4); poe(b, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5) * 0.25, t)

# ------------------------------------------------------------------ ambientes
def ambiente(b, a, z, tipo):
    n = int((z - a) * SR)
    if n <= 0: return
    tt = np.arange(n) / SR; ruido = rng.standard_normal(n)
    fade = np.minimum(1, tt / 0.3) * np.minimum(1, (z - a - tt) / 0.3)
    if tipo == 'torcida':
        x = lp(ruido, 900) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * tt)) * 0.25
    elif tipo == 'tunel':
        x = lp(ruido, 200) * 0.18 + np.sin(2 * np.pi * 60 * tt) * 0.01
    elif tipo == 'vest':
        x = lp(hp(ruido, 300), 1500) * 0.05
        for k in np.arange(0.7, z - a, 2.3): poe(b, (np.sin(2 * np.pi * 1700 * t_(0.12)) * np.exp(-t_(0.12) * 40) * 0.05), a + k)
    elif tipo == 'casa':
        x = lp(ruido, 500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * tt) ** 2) * 0.16
    elif tipo == 'treino':
        x = lp(hp(ruido, 400), 2000) * 0.04
        for k in np.arange(0.4, z - a, 1.7):
            tc = t_(0.18); f = 3200 + 1200 * np.sin(2 * np.pi * 14 * tc); poe(b, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tc * 12) * 0.035, a + k + rng.uniform(0, 0.6))
    elif tipo == 'paris':
        x = lp(ruido, 350) * 0.2
        poe(b, (np.sign(np.sin(2 * np.pi * 420 * t_(0.35))) * 0.03 * adsr(int(0.35 * SR), 0.01, 0.05, 0.8, 0.05)), a + 1.8)
    elif tipo == 'colet':
        x = lp(hp(ruido, 250), 1200) * 0.07
    else: return
    poe(b, reverb(x * fade, 0.8, 0.15) if tipo in ('tunel', 'vest') else x * fade, a)

# ------------------------------------------------------------------ mapa de cenas -> trilha
def gera(planos, dur):
    """planos: lista de dicts com nome, ini, dur."""
    n = int(dur * SR) + SR
    mus = np.zeros(n); amb = np.zeros(n)
    P = {p['nome']: (p['ini'], p['ini'] + p['dur']) for p in planos}
    def ini(nm): return P[nm][0]
    def fim(nm): return P[nm][1]
    abertura(mus, 0, fim('placar'))
    tenso(mus, ini('tunel'), fim('sombra'))
    comico(mus, ini('vest_dois'), ini('messi_m3'))
    ternura(mus, ini('messi_m3'), fim('messi_m5'))
    ferrao(mus, ini('ney_olhos') + 0.05, 'impacto')
    groove(mus, ini('casa'), ini('tv'))
    ferrao(mus, ini('tv') + 0.1, 'trombone')
    groove(mus, ini('sofa_riso'), fim('cel2'))
    marcha(mus, ini('treino'), ini('carrinho'))
    ferrao(mus, ini('carrinho') + 0.05, 'apito_deslizante')
    ferrao(mus, ini('carrinho') + 1.3, 'boing')
    marcha(mus, ini('treta'), fim('tres'))
    ferrao(mus, ini('clovis_grito'), 'impacto')
    valsa(mus, ini('estrada'), fim('janela'))
    fanfarra(mus, ini('coletiva'), ini('cel3'))
    ternura(mus, ini('cel3'), fim('cel3'))
    ferrao(mus, ini('final') + 0.1, 'dundun')
    ferrao(mus, ini('logo'), 'vinheta')
    for a, z, tipo in ((0, fim('placar'), 'torcida'), (ini('tunel'), fim('sombra'), 'tunel'), (ini('vest_dois'), fim('cel1'), 'vest'),
                       (ini('casa'), fim('cel2'), 'casa'), (ini('treino'), fim('clovis_grito'), 'treino'), (ini('estrada'), fim('janela'), 'paris'),
                       (ini('coletiva'), fim('final'), 'colet')):
        ambiente(amb, a, z, tipo)
    mus = reverb(mus, 1.6, 0.25)
    return mus[:int(dur * SR)], amb[:int(dur * SR)]
