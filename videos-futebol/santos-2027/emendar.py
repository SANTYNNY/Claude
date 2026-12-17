"""Encaixa os trechos regravados na narração.
Uso: python3 emendar.py narracao/regravar_1.mp3 narracao/regravar_2.mp3 narracao/regravar_3.mp3
Gera narracao/narracao_final.mp3 e dados/emendas.json (o video.py e o áudio leem esse arquivo
e deslocam sozinhos todos os planos depois de cada trecho)."""
import sys, json, subprocess, numpy as np
SR = 48000
TRECHOS = [(132.3, 138.1), (312.1, 329.2), (297.9, 307.5)]   # Coutinho, eleição, reforços: tempos na narração original (início da frase trocada, início da seguinte)

def ler(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def aparar(x, lim=0.02, folga=0.12):
    n = int(0.02 * SR); e = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x) - n, n)])
    v = np.where(e > lim * e.max())[0]
    a = max(0, v[0] * n - int(folga * SR)); b = min(len(x), (v[-1] + 1) * n + int(folga * SR))
    return x[a:b]

orig = ler('narracao/narracao.mp3'); novos = [aparar(ler(p)) for p in sys.argv[1:4]]
pares = sorted(zip(TRECHOS, novos), key=lambda z: z[0][0])
partes, emendas, pos = [], [], 0
for (a, b), x in pares:
    ia, ib = int((a - 0.06) * SR), int((b - 0.06) * SR)
    partes += [orig[pos:ia], x]; pos = ib
    emendas.append([round(a - 0.06, 3), round(b - 0.06, 3), round(len(x) / SR, 3)])
partes.append(orig[pos:])
y = np.concatenate(partes)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k',
                'narracao/narracao_final.mp3'], input=y.astype(np.float32).tobytes())
json.dump(emendas, open('dados/emendas.json', 'w'))
print('emendas', emendas, 'duração final', round(len(y) / SR, 2))
