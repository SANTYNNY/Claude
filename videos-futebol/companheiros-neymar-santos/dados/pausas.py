"""Alonga só as pausas nas trocas de assunto/bloco (pedido do usuário: narração menos corrida).
Gera narracao/narracao.wav e dados/palavras.json (tempos já deslocados)."""
import json, subprocess, numpy as np
SR = 44100
W = json.load(open('dados/palavras_bruta.json'))
raw = subprocess.run(['ffmpeg','-v','error','-i','narracao/bruta.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
a = np.frombuffer(raw, np.float32).copy()
# (fim da frase, pausa desejada em s)
ALVO = [('2027.', 32.0, 0.95), ('canal.', 41.0, 1.0), ('placar.', 85.0, 7.0), ('América.', 96.0, 0.95), ('assim.', 102.0, 1.15),
        ('história.', 176.0, 1.15), ('Mundo.', 203.0, 0.85), ('seleção.', 231.0, 0.85), ('Internacional.', 245.0, 0.95),
        ('começou.', 277.5, 0.85), ('semana.', 320.5, 0.85), ('Unidos.', 330.0, 1.15), ('grades.', 354.0, 1.25),
        ('2027.', 384.0, 1.05), ('Belmiro.', 421.0, 1.15)]
ins = []  # (amostra, n amostras)
for txt, perto, alvo in ALVO:
    i = min((k for k, w in enumerate(W) if w[0].endswith(txt) and abs(w[2] - perto) < 3), key=lambda k: abs(W[k][2] - perto))
    e, s2 = W[i][2], W[i + 1][1]
    falta = alvo - (s2 - e)
    if falta <= 0.02: continue
    mid = int((e + s2) / 2 * SR)
    ins.append((mid, int(falta * SR), W[i][0], round(s2 - e, 2), alvo))
out, prev = [], 0
for mid, n, *_ in ins:
    out.append(a[prev:mid])
    base = a[max(0, mid - 1100):mid + 1100]  # trecho da própria pausa (ruído de sala)
    fill = np.resize(base, n) * 0.6
    f = min(220, n // 2); r = np.linspace(0, 1, f)
    fill[:f] *= r; fill[-f:] *= r[::-1]
    out.append(fill.astype(np.float32)); prev = mid
out.append(a[prev:])
b = np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le','narracao/narracao.wav'],input=b.tobytes())
def desl(t):
    return t + sum(n for mid, n, *_ in ins if mid / SR < t) / SR
json.dump([(w, round(desl(s), 2), round(desl(e), 2)) for w, s, e in W], open('dados/palavras.json', 'w'), ensure_ascii=False)
for mid, n, w, g, alvo in ins: print(f'{mid/SR:7.1f}s depois de "{w}": {g:.2f} -> {alvo:.2f} s')
print('duração: %.1f -> %.1f s' % (len(a) / SR, len(b) / SR))
