"""Áudio da prévia v2 (estilo colagem): narração + trilha tensa + SFX de papelaria
(máquina de escrever, papel, carimbo, caneta), tudo baixo; final em -14 LUFS.
Uso: python3 audio_previa_v2.py <saida.wav>
"""
import sys, subprocess
import numpy as np
import pyloudnorm as pyln
from audio_previa import (SR, N, DUR, rng, ler_narr, trilha, whoosh, impacto, riser, rms_env, lp, hp, bp)

def tecla():
    n = int(0.045 * SR); tt = np.arange(n) / SR
    x = hp(rng.normal(0, 1, n), 1500) * np.exp(-tt * 140)
    x += np.sin(2 * np.pi * 180 * tt) * np.exp(-tt * 90) * 0.5
    return x
def papel(L=0.22):
    n = int(L * SR); x = bp(rng.normal(0, 1, n), 1500, 9000)
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 0.7 * np.exp(-np.linspace(0, 3, n))
    return x * env
def toque():  # adesivo/cartão encostando na mesa
    n = int(0.12 * SR); tt = np.arange(n) / SR
    return lp(rng.normal(0, 1, n), 900) * np.exp(-tt * 45) + np.sin(2 * np.pi * 120 * tt) * np.exp(-tt * 50) * 0.6
def carimbo():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * (70 + 80 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 14)
    x += lp(rng.normal(0, 1, n), 2500) * np.exp(-tt * 35) * 0.8
    return x
def caneta(L=0.3):
    n = int(L * SR); x = bp(rng.normal(0, 1, n), 2500, 7000)
    mod = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 11 * np.arange(n) / SR))
    return x * mod * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.5
def brilho(L=0.6):  # vazamento de luz
    n = int(L * SR); tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * tt) for f in (1760, 2217, 2637, 3520)) * np.sin(np.pi * tt / L) ** 2
    return x * 0.3 + bp(rng.normal(0, 1, n), 4000, 12000) * np.sin(np.pi * tt / L) ** 2 * 0.5

def sfx():
    s = np.zeros(N)
    def put(x, tt, g):
        i = int(tt * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(N, i + len(x));
        if j > i: s[i:j] += x[:j - i] * g
    # títulos de máquina de escrever (34 letras/s, espaços sem som)
    for t0, txt in [(1.05, 'MANCHESTER CITY · 2022-2026'), (3.92, 'POR QUE ELE NÃO SAI?'), (9.92, 'HAALAND · RENOVAÇÃO'),
                    (12.2, 'ERLING HAALAND · 25 ANOS'), (16.74, 'TEMPO DE CONTRATO'), (18.34, 'PREMIER LEAGUE · CONTRATOS'),
                    (25.72, 'SÓ QUE...'), (27.44, 'PEP GUARDIOLA · 2016-2026'), (30.76, 'MANCHESTER CITY · JULGAMENTO'),
                    (36.16, 'HOJE'), (45.2, 'ANTES DE CONTINUAR'), (48.46, 'A CARREIRA INTEIRA · 2017-2026'),
                    (53.0, 'ONDE TUDO COMEÇOU'), (57.2, 'O HOMEM POR TRÁS DE TUDO')]:
        for k, ch in enumerate(txt):
            if ch != ' ': put(tecla(), t0 + k / 34, 0.10)
    for k, ch in enumerate('O MAIOR CENTROAVANTE DO MUNDO ESTÁ'):
        if ch != ' ': put(tecla(), 2.82 + k / 70, 0.08)
    # adesivos caindo / cartões deslizando
    for tt in [3.95, 4.15, 12.18, 13.55, 27.42, 30.76, 35.0, 38.42, 45.2, 50.56, 51.04, 51.58, 52.26]:
        put(papel(0.18), tt - 0.05, 0.16); put(toque(), tt + 0.18, 0.22)
    for tt in [1.05, 14.5, 28.88, 36.14, 52.98, 54.36, 57.16, 5.05, 13.75, 27.65]:
        put(papel(0.3), tt - 0.05, 0.2)
    # carimbos
    for tt in [23.5, 23.9, 31.54, 54.88, 61.0]: put(carimbo(), tt + 0.1, 0.45)
    # caneta: riscos, círculos, contagem, tracejado, post-its
    for tt, L in [(4.95, 0.22), (6.2, 0.2), (20.1, 0.4), (32.9, 0.35), (50.4, 2.2)]: put(caneta(L), tt, 0.12)
    for k in range(9): put(caneta(0.08), 16.75 + k * 0.07, 0.12)
    for tt, n in [(5.3, 14), (13.99, 11), (27.9, 9)]: put(caneta(n / 13), tt, 0.08)
    # palavras gigantes: whoosh baixo
    for tt in [0.12, 4.36, 5.75, 14.86, 17.45, 18.32, 19.5, 43.9, 48.6, 57.3]: put(whoosh(0.3), tt - 0.08, 0.07)
    # contadores girando
    for a, b in [(10.3, 10.95), (32.26, 32.75)]:
        for tt in np.arange(a, b, 0.035): put(tecla(), tt, 0.06)
    # luz vazada
    for tt in [8.75, 14.35, 40.55]: put(brilho(0.6), tt, 0.10)
    # impactos e viradas
    for tt, g in [(3.06, 0.55), (2.8, 0.2), (36.14, 0.35), (59.22, 0.25), (25.7, 0.3), (41.42, 0.2)]: put(impacto(), tt, g)
    put(riser(1.5), 25.7 - 1.5 - 0.45, 0.12); put(riser(1.4), 36.14 - 1.4 - 0.4, 0.12)
    return s

if __name__ == '__main__':
    v = ler_narr()
    env = rms_env(v) + 1e-4
    alvo = np.percentile(env[env > 0.01], 70)
    v = np.tanh(v * np.clip((alvo / env) ** 0.45, 0.6, 2.2) * 1.1) * 0.9
    m = trilha(); m /= np.max(np.abs(m)) + 1e-9
    voz = np.clip(rms_env(v) / (alvo * 1.2), 0, 1)
    duck = 1 - 0.6 * lp(voz, 3, 1).clip(0, 1)
    meter = pyln.Meter(SR); lv = meter.integrated_loudness(v)
    m = m * (10 ** ((lv - 17 - meter.integrated_loudness(m)) / 20)) * duck
    s = sfx(); s = s / (np.max(np.abs(s)) + 1e-9) * 0.5
    mix = v + m + s
    mix = mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20)
    if np.max(np.abs(mix)) > 0.89: mix = np.tanh(mix / 0.89) * 0.89
    mix = np.clip(mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20), -0.95, 0.95)
    print('LUFS', round(meter.integrated_loudness(mix), 2))
    st = np.stack([mix, mix], 1).astype(np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1]], input=st.tobytes())
