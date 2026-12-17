"""Corta pedaços da narração sem regravar (cada corte vira uma pausa curta) e anota o deslocamento.
Uso: python3 emendar.py
Gera narracao/narracao_final.mp3 e dados/emendas.json; o video.py e o áudio leem esse arquivo e
deslocam sozinhos todos os planos depois de cada corte."""
import json, subprocess, numpy as np
SR = 48000
# (início aproximado, fim aproximado, pausa que fica no lugar), em segundos da narração original
CORTES = [(136.08, 138.06, 0.30),   # "e já deu o passe para o gol da virada" (o passe não foi dele)
          (312.04, 312.68, 0.06)]   # "Hoje," (a eleição já aconteceu; o resultado entra na tela)

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'narracao/narracao.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.float32).copy()
def vale(t, r=0.12):
    """Ponto mais silencioso perto de t."""
    n = int(0.01 * SR); a = int((t - r) * SR); b = int((t + r) * SR)
    e = [np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(a, b, n)]
    return (a + int(np.argmin(e)) * n) / SR

partes, emendas, pos = [], [], 0
for a, b, p in CORTES:
    a, b = vale(a), vale(b)
    ia, ib = int(a * SR), int(b * SR)
    fade = int(0.01 * SR); seg = x[pos:ia].copy(); seg[-fade:] *= np.linspace(1, 0, fade)
    partes += [seg, np.zeros(int(p * SR), np.float32)]
    pos = ib; emendas.append([round(a, 3), round(b, 3), p])
partes.append(x[pos:])
y = np.concatenate(partes)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k',
                'narracao/narracao_final.mp3'], input=y.astype(np.float32).tobytes())
json.dump(emendas, open('dados/emendas.json', 'w'))
print('emendas', emendas, 'duração final', round(len(y) / SR, 2))
