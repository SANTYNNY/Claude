"""Teste Messi (Inter Miami) x Neymar (Santos): arte de IA enviada pelo usuário, recortada e animada.
Bustos: 10 bocas (troca seca, a cada quadro) + expressões. Corpos 3/4 no plano geral.
Uso: python3 render_craques.py -> ../quadros_craques/ e ../audio/craques/mix.wav"""
import json, math, os, subprocess, wave
import numpy as np
from multiprocessing import Pool
from PIL import Image
import render
from render import Fala, in_out, ease_out, on_twos
from render_arte import cola, camera, nitidez, fundo_sala, png

FPS = 24
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'quadros_craques')
AUD = os.path.join(AQUI, '..', 'audio', 'craques')
render.FALAS.update({f['cod']: f for f in json.load(open(os.path.join(AUD, 'falas.json')))})
DUR = {c: render.FALAS[c]['palavras'][-1]['e'] for c in ('n1', 'm1', 'n2', 'm2')}

# folha de bocas (ordem da arte): fechada, dentes, média, larga, O, língua, dentes de cima, sorriso, triste, entreaberta
IDX = {'B01': 0, 'B02': 1, 'B03': 2, 'B04': 3, 'B05': 4, 'B06': 9, 'B07': 6, 'SORRI': 7, 'B09': 8, 'B10': 9, 'B08': 2}
def bocas(nome): return {b: nitidez(png(f'{nome}_bocas_{i:02d}')) for b, i in IDX.items()}
NB, MB = bocas('neymar'), bocas('messi')
NCHORO = nitidez(png('neymar_expressoes_05'))
MRISO = nitidez(png('messi_expressoes_04'))
NCORPO, MCORPO = png('neymar_corpo_santos_01'), png('messi_corpo_miami_00')   # de frente: espelhar inverteria o número 10

PLANOS = [
    dict(nome='geral', dur=1.7, falas=[]),
    dict(nome='ney1', dur=0.3 + DUR['n1'] + 0.35, falas=[('n1', 0.3)]),
    dict(nome='mes1', dur=0.35 + DUR['m1'] + 0.7, falas=[('m1', 0.35)]),
    dict(nome='ney2', dur=0.25 + DUR['n2'] + 1.4, falas=[('n2', 0.25)]),
    dict(nome='mes2', dur=0.3 + DUR['m2'] + 1.6, falas=[('m2', 0.3)]),
]
FUNDOS = {}
def fundo(n):
    if n not in FUNDOS:
        if n == 'geral': FUNDOS[n] = fundo_sala(1.0, 0, 0)
        elif n.startswith('ney'): FUNDOS[n] = fundo_sala(2.2, 1920 - 760 * 2.2, 1000 - 780 * 2.2, blur=5)
        else: FUNDOS[n] = fundo_sala(2.2, 1920 - 2700 * 2.2, 1000 - 760 * 2.2, blur=5)
    return FUNDOS[n].copy()

def quadro(pl, t):
    ta = on_twos(t); n = pl['nome']; im = fundo(n)
    falas = [Fala(c, s) for c, s in pl['falas']]
    b = next((x for x in (f.boca(t) for f in falas) if x), None)
    if n == 'geral':
        cola(im, MCORPO, 690, 1040, 0.95, resp=0.006 * math.sin(ta * 2.2), rot=0.5 * math.sin(ta * 1.6))
        cola(im, NCORPO, 1240, 1044, 0.95, resp=0.006 * math.sin(ta * 2.4 + 1), rot=0.6 * math.sin(ta * 1.9 + 2))
        return camera(im, 1.0 + 0.05 * in_out(t / pl['dur']), 960, 560)      # push-in lento
    fim = falas[0].fim
    if n.startswith('ney'):
        if b: cab = NB[b]
        elif t >= fim and n == 'ney2': cab = NCHORO                        # troca seca para o choro
        else: cab = NB['SORRI' if n == 'ney1' and t > 0.2 else 'B01']
        choro = n == 'ney2' and t >= fim
        bob = (5 * math.sin(ta * 5.5) if b else 2 * math.sin(ta * 2)) + (4 * math.sin(t * 38) * (1 - ease_out((t - fim) / 0.5)) if choro else 0)
        rot = 1.3 * math.sin(ta * 3.3) if b else (2.2 * math.sin(ta * 9) if choro else 0.4 * math.sin(ta * 1.5))
        cola(im, cab, 1150, 1080 + 70 + bob, 2.25, rot=rot, sombra=False)
        z = 1.0 + (0.06 if n == 'ney1' else 0.10) * in_out(t / pl['dur'])
        return camera(im, z, 1100, 500)
    # Messi: entra em cena virado para a direita (espelhado)
    if b: cab = MB[b]
    elif n == 'mes2' and t >= fim: cab = MRISO
    else: cab = MB['B01']
    riso = n == 'mes2' and t >= fim
    bob = (4 * math.sin(ta * 4.5) if b else 1.5 * math.sin(ta * 1.8)) + (7 * abs(math.sin((t - fim) * 11)) * (1 - 0.5 * in_out((t - fim) / 1.6)) if riso else 0)
    rot = 0.8 * math.sin(ta * 2.6) if b else (1.5 * math.sin(ta * 5.5) if riso else 0.3 * math.sin(ta * 1.3))
    cola(im, cab, 780, 1080 + 70 + bob, 2.25, rot=rot, flip=True, sombra=False)
    z = 1.0 + 0.05 * in_out(t / pl['dur'])
    return camera(im, z, 820, 500)

def trabalho(a):
    fi, pl, t = a
    quadro(pl, t).save(os.path.join(SAIDA, f'{fi:05d}.png'), compress_level=1)

def audio(linha, dur):
    SR = 48000; mix = np.zeros(int(dur * SR) + SR)
    def le(p):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    for ini, pl in linha:
        for c, s in pl['falas']:
            a = le(os.path.join(AUD, c + '.mp3')); i = int((ini + s) * SR); mix[i:i + len(a)] += a
    mix = mix[:int(dur * SR)]; mix *= 0.89 / max(1e-6, np.abs(mix).max())
    w = wave.open(os.path.join(AUD, 'mix.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    import sys
    os.makedirs(SAIDA, exist_ok=True)
    jobs, fi, linha = [], 0, []
    for pl in PLANOS:
        linha.append((fi / FPS, pl))
        for k in range(round(pl['dur'] * FPS)):
            jobs.append((fi, pl, k / FPS)); fi += 1
    print('quadros', fi, round(fi / FPS, 2), 's')
    if len(sys.argv) > 1:                         # teste: só alguns quadros
        for j in jobs[::int(sys.argv[1])]: trabalho(j)
        raise SystemExit
    audio(linha, fi / FPS)
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(trabalho, jobs, chunksize=4)):
            if k % 100 == 0: print(k, flush=True)
