"""Teste com arte gerada por IA (enviada pelo usuário): recorte (cut-out) animado no motor.
Juninho: 10 cabeças = 10 bocas (troca seca, como no original). Clóvis: abre a boca sobre o desenho.
Uso: python3 render_arte.py  -> ../quadros_arte/ e ../audio/mix_arte.wav"""
import json, math, os, subprocess, wave
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
from render import Fala, FALAS, sala, seg, in_out, ease_out, back, on_twos

FPS = 24
AQUI = os.path.dirname(os.path.abspath(__file__))
ARTE = os.path.join(AQUI, '..', 'arte', 'png')
SAIDA = os.path.join(AQUI, '..', 'quadros_arte')
def png(n): return Image.open(os.path.join(ARTE, n + '.png')).convert('RGBA')

# cabeças do Juninho -> formas de boca CH-B
JCAB = {b: png(f'jcab_{i:02d}') for b, i in
        {'B01': 0, 'B02': 1, 'B03': 2, 'B04': 3, 'B05': 4, 'B06': 5, 'B10': 6, 'B08': 2, 'B09': 8, 'B07': 9, 'SORRI': 7}.items()}
J34, CL34, CLF = png('jcorpo_01'), png('ccorpo_01'), png('ccorpo_00')
# boca desenhada (pontos na arte original: canto esq., meio, canto dir.)
BOCA_CL34 = ((97, 192), (135, 202), (177, 191))
BOCA_CLF = ((157, 191), (181, 201), (212, 195))
TINTA, DENTRO, LINGUA = (45, 30, 25, 255), (78, 26, 26, 255), (196, 90, 96, 255)

def abre_boca(fig, pts, code):
    """Desenha a boca aberta por baixo da linha do sorriso, em 4x, só no trecho da boca."""
    if code in ('B01', 'B09', None):
        return fig
    alt = {'B02': 9, 'B03': 13, 'B04': 21, 'B05': 10, 'B06': 14, 'B07': 8, 'B08': 10, 'B10': 5}[code]
    (x0, y0), (xm, ym), (x1, y1) = pts
    bx0, by0, bx1, by1 = x0 - 12, min(y0, y1) - 12, x1 + 12, ym + alt + 16
    K = 4
    patch = fig.crop((bx0, by0, bx1, by1)).resize(((bx1 - bx0) * K, (by1 - by0) * K), Image.LANCZOS)
    d = ImageDraw.Draw(patch)
    def P(x, y): return ((x - bx0) * K, (y - by0) * K)
    def curva(t, desce):
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * xm + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ym + t * t * y1
        return x, y + desce * math.sin(math.pi * t) ** 0.8
    if code == 'B05':   # "O" pequeno no centro
        r = alt * 0.6
        d.ellipse([*P(xm - r, ym - 2), *P(xm + r, ym + alt)], fill=DENTRO, outline=TINTA, width=3 * K // 2)
    else:
        off = 6 if code == 'B08' else 0
        topo = [curva(i / 20, 0) for i in range(21)]
        fundo = [curva(1 - i / 20, alt) for i in range(21)]
        topo = [(x + off, y) for x, y in topo]; fundo = [(x + off, y) for x, y in fundo]
        poli = [P(*a) for a in topo + fundo]
        d.polygon(poli, fill=DENTRO)
        if code in ('B02',):
            d.polygon(poli, fill=(250, 250, 248, 255))
            d.line([P(*curva(t / 20, alt * 0.5)) for t in range(21)], fill=TINTA, width=K)
        else:
            dent = min(5.0, alt * 0.42)
            d.polygon([P(*a) for a in topo] + [P(x, y + dent) for x, y in reversed(topo[2:-2])], fill=(250, 250, 248, 255))
            if code in ('B03', 'B04', 'B06'):
                lx, ly = curva(0.5, alt)
                d.ellipse([*P(lx - alt * 0.9, ly - alt * 0.55), *P(lx + alt * 0.9, ly + 1)], fill=LINGUA)
        d.line(poli + [poli[0]], fill=TINTA, width=int(2.2 * K), joint='curve')
    patch = patch.resize((bx1 - bx0, by1 - by0), Image.LANCZOS)
    out = fig.copy(); out.paste(patch, (bx0, by0))
    return out

def cola(fundo, fig, x_pe, y_pe, esc, rot=0.0, resp=0.0, flip=False, sombra=True):
    """Cola a figura com o pé em (x_pe, y_pe). rot: balanço (graus) em torno dos pés; resp: respiração."""
    if flip: fig = fig.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = fig.size
    W2, H2 = max(1, int(w * esc)), max(1, int(h * esc * (1 + resp)))
    f = fig.resize((W2, H2), Image.LANCZOS)
    if abs(rot) > 0.01:
        f = f.rotate(rot, resample=Image.BICUBIC, expand=True, center=(W2 / 2, H2))
        # rotate com expand mantém o centro; recalcula a âncora aproximada
    fw, fh = f.size
    if sombra:
        ov = Image.new('L', fundo.size, 0); dd = ImageDraw.Draw(ov)
        rx = W2 * 0.55
        dd.ellipse([x_pe - rx, y_pe - rx * 0.1, x_pe + rx, y_pe + rx * 0.1], fill=90)
        fundo.paste((30, 20, 14), (0, 0), ov.filter(ImageFilter.GaussianBlur(8)))
    fundo.paste(f, (int(x_pe - fw / 2), int(y_pe - fh + (fh - H2) / 2)), f)

def nitidez(im): return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))

# ---------------------------------------------------------------- fundos (cenário da sala, já usado no teste)
def fundo_sala(s, ox, oy, blur=0):
    big = Image.new('RGB', (3840, 2160), (239, 231, 195))
    sala(big, s, ox, oy)
    im = big.resize((1920, 1080), Image.LANCZOS)
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im

F1 = FALAS['f1']['palavras'][-1]['e']; F2 = FALAS['f2']['palavras'][-1]['e']
F5 = FALAS['f5']['palavras'][-1]['e']; F6 = FALAS['f6']['palavras'][-1]['e']
PLANOS = [
    dict(nome='a1', dur=0.4 + F1 + 0.35, falas=[('f1', 0.4)]),                       # close do Juninho
    dict(nome='a2', dur=0.5 + F2 + 0.45, falas=[('f2', 0.5)]),                       # plano geral a dois
    dict(nome='a3', dur=0.3 + F5 + 0.7 + F6 + 0.45, falas=[('f5', 0.3), ('f6', 0.3 + F5 + 0.7)]),  # médio do Clóvis
    dict(nome='a4', dur=1.9, falas=[]),                                              # reação muda
]
FUNDOS = {}

def fundo(n):
    if n not in FUNDOS:
        FUNDOS[n] = {'a1': lambda: fundo_sala(2.2, 1920 - 760 * 2.2, 1000 - 780 * 2.2, blur=5),
                     'a2': lambda: fundo_sala(1.0, 0, 0),
                     'a3': lambda: fundo_sala(1.7, 1920 - 1620 * 1.7, 1150 - 900 * 1.7, blur=2),
                     'a4': lambda: fundo_sala(2.2, 1920 - 760 * 2.2, 1000 - 780 * 2.2, blur=5)}[n]()
    return FUNDOS[n].copy()

def camera(im, z, cx=960, cy=540):
    z = max(1.0, z); w, h = 1920 / z, 1080 / z
    x0 = min(max(cx - w / 2, 0), 1920 - w); y0 = min(max(cy - h / 2, 0), 1080 - h)
    return im.resize((1920, 1080), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))

def quadro(pl, t):
    ta = on_twos(t)
    falas = [Fala(c, s) for c, s in pl['falas']]
    n = pl['nome']
    im = fundo(n)
    def boca():
        for f in falas:
            b = f.boca(t)
            if b: return b
        return None
    if n in ('a1', 'a4'):
        if n == 'a1':
            b = boca() or ('B01' if t > 0.4 else 'B10')
        else:
            b = 'B09' if ta < 0.9 else 'SORRI'          # troca seca de expressão (03-expressoes)
        cab = JCAB[b]
        bob = 6 * math.sin(ta * 5.0) * (1 if n == 'a1' else 0.3)
        rot = 1.2 * math.sin(ta * 3.1) if n == 'a1' else 0
        cola(im, nitidez(cab), 960, 1080 + 90 + bob, 2.15, rot=rot, sombra=False)
        z = 1.05 - 0.05 * in_out(t / pl['dur']) if n == 'a1' else 1.0 + 0.04 * in_out(t / pl['dur'])
        return camera(im, z, 960, 520)
    if n == 'a2':
        b = boca()
        fala_on = b is not None and b != 'B01'
        resp = 0.006 * math.sin(ta * 2.2)
        cola(im, J34, 640, 1005, 0.78, flip=True, resp=resp, rot=0.6 * math.sin(ta * 1.7))
        fig = abre_boca(CL34, BOCA_CL34, b)
        sway = 0.9 * math.sin(ta * 2.6) if falas[0].t0 < t < falas[0].fim else 0.3 * math.sin(ta * 1.3)
        cola(im, fig, 1090, 1010, 0.80, rot=sway, resp=0.005 * math.sin(ta * 2.0 + 1))
        return camera(im, 1.02 + 0.01 * math.sin(t * 0.7))
    if n == 'a3':
        b = boca()
        fig = abre_boca(CLF, BOCA_CLF, b).crop((0, 0, CLF.size[0], 560))
        sway = 0.7 * math.sin(ta * 2.4)
        cola(im, nitidez(fig), 960, 1080 + 30, 2.0, rot=sway, sombra=False)
        z = 1.0 + 0.10 * in_out(t / pl['dur'])
        return camera(im, z, 960, 430)

def trabalho(a):
    fi, pl, t = a
    quadro(pl, t).save(os.path.join(SAIDA, f'{fi:05d}.png'), compress_level=1)

def audio(linha, dur):
    SR = 48000
    mix = np.zeros(int(dur * SR) + SR)
    def le(p):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    for ini, pl in linha:
        for c, s in pl['falas']:
            a = le(os.path.join(AQUI, '..', 'audio', c + '.mp3')); i = int((ini + s) * SR); mix[i:i + len(a)] += a
    mix = mix[:int(dur * SR)]; mix *= 0.89 / max(1e-6, np.abs(mix).max())
    w = wave.open(os.path.join(AQUI, '..', 'audio', 'mix_arte.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    jobs, fi, linha = [], 0, []
    for pl in PLANOS:
        linha.append((fi / FPS, pl))
        for k in range(round(pl['dur'] * FPS)):
            jobs.append((fi, pl, k / FPS)); fi += 1
    print('quadros', fi, round(fi / FPS, 2), 's')
    audio(linha, fi / FPS)
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(trabalho, jobs, chunksize=4)):
            if k % 100 == 0: print(k, flush=True)
