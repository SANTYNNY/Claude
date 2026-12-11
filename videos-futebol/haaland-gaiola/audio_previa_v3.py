"""Áudio da prévia v3: mesma trilha/narração, SFX nos novos tempos (vídeo + colagem). -14 LUFS.
Uso: python3 audio_previa_v3.py <saida.wav>
"""
import sys, subprocess
import numpy as np
import pyloudnorm as pyln
from audio_previa import SR, N, ler_narr, trilha, whoosh, impacto, riser, rms_env, lp
from audio_previa_v2 import tecla, papel, toque, carimbo, caneta, brilho

def sfx():
    s = np.zeros(N)
    def put(x, tt, g):
        i = int(tt * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(N, i + len(x))
        if j > i: s[i:j] += x[:j - i] * g
    for t0, txt in [(3.92, 'POR QUE ELE NÃO SAI?'), (9.92, 'HAALAND · RENOVAÇÃO'), (14.52, 'ERLING HAALAND · CONTRATO'),
                    (16.74, 'TEMPO DE CONTRATO'), (27.44, 'PEP GUARDIOLA · 2016-2026'), (30.76, 'MANCHESTER CITY · JULGAMENTO'),
                    (38.44, 'HOJE'), (45.2, 'ANTES DE CONTINUAR'), (48.46, 'A CARREIRA INTEIRA · 2017-2026'),
                    (57.2, 'O HOMEM POR TRÁS DE TUDO')]:
        for k, ch in enumerate(txt):
            if ch != ' ': put(tecla(), t0 + k / 34, 0.10)
    for k, ch in enumerate('O MAIOR CENTROAVANTE DO MUNDO ESTÁ'):
        if ch != ' ': put(tecla(), 2.82 + k / 70, 0.08)
    for tt in [3.95, 4.15, 30.76, 35.0, 50.56, 51.04, 51.58, 52.26]:          # adesivos
        put(papel(0.18), tt - 0.05, 0.16); put(toque(), tt + 0.18, 0.22)
    for tt in [2.80, 14.5, 27.42, 38.42, 45.18, 57.16]:                        # recortes gigantes subindo
        put(whoosh(0.35, 200, 1800), tt - 0.12, 0.10); put(toque(), tt + 0.25, 0.2)
    for tt in [5.05, 27.6, 1.25, 12.4, 18.4, 19.5, 29.0, 39.26, 53.1, 54.88]:   # post-it e rótulos
        put(papel(0.25), tt - 0.03, 0.15)
    for tt in [23.5, 23.9, 31.54, 61.0]: put(carimbo(), tt + 0.1, 0.45)
    for tt, L in [(4.95, 0.22), (6.2, 0.2), (32.9, 0.35), (50.4, 2.2)]: put(caneta(L), tt, 0.12)
    for k in range(9): put(caneta(0.08), 16.75 + k * 0.07, 0.12)
    for tt, n in [(5.3, 14), (27.85, 9)]: put(caneta(n / 13), tt, 0.08)
    for tt in [4.36, 5.75, 14.86, 17.45, 43.9, 48.6, 57.3]: put(whoosh(0.3), tt - 0.08, 0.07)
    for a, b in [(10.3, 10.95), (32.26, 32.75)]:
        for tt in np.arange(a, b, 0.035): put(tecla(), tt, 0.06)
    for tt in [8.75, 40.55]: put(brilho(0.6), tt, 0.10)
    for tt, g in [(3.06, 0.55), (36.14, 0.35), (59.22, 0.25), (25.7, 0.3), (41.42, 0.2), (1.05, 0.15)]: put(impacto(), tt, g)
    put(riser(1.5), 25.7 - 1.5 - 0.45, 0.12); put(riser(1.4), 36.14 - 1.4 - 0.4, 0.12)
    return s

if __name__ == '__main__':
    v = ler_narr()
    env = rms_env(v) + 1e-4
    alvo = np.percentile(env[env > 0.01], 70)
    v = np.tanh(v * np.clip((alvo / env) ** 0.45, 0.6, 2.2) * 1.1) * 0.9
    m = trilha(); m /= np.max(np.abs(m)) + 1e-9
    duck = 1 - 0.6 * lp(np.clip(rms_env(v) / (alvo * 1.2), 0, 1), 3, 1).clip(0, 1)
    meter = pyln.Meter(SR); lv = meter.integrated_loudness(v)
    m = m * (10 ** ((lv - 17 - meter.integrated_loudness(m)) / 20)) * duck
    s = sfx(); s = s / (np.max(np.abs(s)) + 1e-9) * 0.5
    mix = v + m + s
    mix = mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20)
    if np.max(np.abs(mix)) > 0.89: mix = np.tanh(mix / 0.89) * 0.89
    mix = np.clip(mix * 10 ** ((-14 - meter.integrated_loudness(mix)) / 20), -0.95, 0.95)
    print('LUFS', round(meter.integrated_loudness(mix), 2))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1]],
                   input=np.stack([mix, mix], 1).astype(np.float32).tobytes())
