#!/usr/bin/env python3
"""Compara um vídeo novo com os VÍDEOS DE INSPIRAÇÃO ORIGINAIS (nunca com vídeos nossos).

Gera:
  1. uma folha lado a lado: em cima os quadros-chave dos originais, embaixo quadros do vídeo novo;
  2. uma tabela de medidas (brilho, saturação, contraste, nitidez, cortes por minuto) com a faixa
     dos originais e um aviso para cada medida fora da faixa.

Uso: python3 cerebro/7-motor/ferramentas/comparar_referencia.py VIDEO.mp4 SAIDA.jpg [01-astronautas 02-arvore-1guerra ...]
Sem lista, usa os 5 originais do cartoon. Para o estilo motion-criativo, passe: motion-criativo Requer ffmpeg, Pillow e numpy.
"""
import sys, subprocess, tempfile, pathlib, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CER = pathlib.Path(__file__).resolve().parents[2]
QK = CER / '5-referencias' / 'quadros-chave'
if len(sys.argv) < 3:
    sys.exit(__doc__)
video, saida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
refs = sys.argv[3:] or sorted(d.name for d in QK.iterdir() if d.is_dir() and not d.name.startswith('motion'))  # motion-criativo é outro estilo: passe-o explicitamente

def medir(im):
    im = im.convert('RGB').resize((360, 640))
    a = np.asarray(im).astype(np.float32) / 255
    mx, mn = a.max(2), a.min(2)
    luma = a @ np.array([.299, .587, .114], np.float32)
    lap = np.asarray(im.convert('L').filter(ImageFilter.FIND_EDGES)).astype(np.float32) / 255
    return {'brilho': float(luma.mean()), 'saturacao': float(((mx - mn) / (mx + 1e-4)).mean()),
            'contraste': float(luma.std()), 'nitidez': float(lap.mean())}

# originais
ref_ims = []
for r in refs:
    ref_ims += [Image.open(f) for f in sorted((QK / r).glob('*.jpg'))]
ref_m = [medir(i) for i in ref_ims]

# vídeo novo: 1 quadro a cada 1,5 s + cortes por minuto (detecção de cena do ffmpeg)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(video)],
                           capture_output=True, text=True, check=True).stdout)
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(video), '-vf', 'fps=2/3,scale=360:640', f'{tmp}/q%04d.jpg'], check=True)
    nos_ims = [Image.open(f).copy() for f in sorted(pathlib.Path(tmp).glob('q*.jpg'))]
    cen = subprocess.run(['ffmpeg', '-i', str(video), '-vf', "select='gt(scene,0.3)',showinfo", '-f', 'null', '-'],
                         capture_output=True, text=True).stderr.count('pts_time')
nos_m = [medir(i) for i in nos_ims]

# tabela
linhas, avisos = [], []
for k in ('brilho', 'saturacao', 'contraste', 'nitidez'):
    rv = np.array([m[k] for m in ref_m]); nv = np.mean([m[k] for m in nos_m])
    lo, hi = np.percentile(rv, 20), np.percentile(rv, 80)
    ok = lo * .9 <= nv <= hi * 1.1
    linhas.append(f'{k:10s} originais {rv.mean():.3f} (faixa {lo:.3f}–{hi:.3f})  nosso {nv:.3f}  {"ok" if ok else "FORA"}')
    if not ok:
        avisos.append(f'{k} {"abaixo" if nv < lo else "acima"} dos originais')
cpm = cen / dur * 60
# originais: plano mediano de 1,3 a 3,1 s (08-edicao) => cerca de 20 a 45 cortes por minuto
ok = 20 <= cpm <= 50
linhas.append(f'cortes/min  originais 20–45 (tolerância até 50)  nosso {cpm:.0f}  {"ok" if ok else "FORA"}')
if not ok:
    avisos.append('ritmo de cortes fora do padrão')

# folha lado a lado
N = 10
pick = lambda L: [L[int(i * (len(L) - 1) / (N - 1))] for i in range(N)]
W, H = 180, 320
o = Image.new('RGB', (N * W, 2 * H + 90 + 18 * (len(linhas) + 2)), '#111')
d = ImageDraw.Draw(o)
d.text((6, 4), 'ORIGINAIS (referência principal): ' + ', '.join(refs), fill='#ffd36a')
for i, im in enumerate(pick(ref_ims)):
    o.paste(im.convert('RGB').resize((W, H)), (i * W, 20))
d.text((6, H + 26), f'NOSSO: {video.name}', fill='#8fd3f4')
for i, im in enumerate(pick(nos_ims)):
    o.paste(im.resize((W, H)), (i * W, H + 44))
y = 2 * H + 54
for ln in linhas + ['', 'AVISOS: ' + ('; '.join(avisos) if avisos else 'nenhum')]:
    d.text((8, y), ln, fill='#ff7b7b' if 'FORA' in ln or (ln.startswith('AVISOS') and avisos) else '#e8e8e8'); y += 18
o.save(saida, quality=88)
print('\n'.join(linhas)); print('AVISOS:', avisos or 'nenhum'); print('folha:', saida)
