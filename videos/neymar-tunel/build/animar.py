#!/usr/bin/env python3
"""Neymar no túnel: anima as imagens enviadas pelo usuário (estádio aéreo, placar, entrada do túnel, túnel)
com câmera nas curvas V01–V17 do cérebro, efeitos (FX) e o Neymar recortado da ficha andando triste até o vestiário.
Uso: python3 animar.py [saida.mp4] [--quadros i0,i1] [--escala 0.5]"""
import sys, math, pathlib, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

A = pathlib.Path(__file__).resolve().parent.parent
FPS = 30
W, H = 1920, 1080
SW, SH = 2000, 1125
args = sys.argv[1:]
saida = args[0] if args and not args[0].startswith('--') else str(A / 'build/video_sem_som.mp4')
ESC = float(args[args.index('--escala') + 1]) if '--escala' in args else 1.0
QUADROS = [int(x) for x in args[args.index('--quadros') + 1].split(',')] if '--quadros' in args else None
OW, OH = int(W * ESC) // 2 * 2, int(H * ESC) // 2 * 2

# ---------- curvas de velocidade (mesma definição de cerebro/7-motor/ferramentas/curvas.js) ----------
lor = lambda t, c, w: 1 / (1 + ((t - c) / w) ** 2)
gau = lambda t, c, w: np.exp(-(((t - c) / w) ** 2))
def zero(v):
    a, b = v(0.0), v(1.0)
    return lambda t: np.maximum(0, v(t) - ((1 - t) * a + t * b))
VEL = {
    'V02': zero(lambda t: lor(t, .5, .1)),
    'V04': zero(lambda t: np.where(t < .22, lor(t, .22, .06), lor(t, .22, .16))),
    'V05': lambda t: np.where(t < .33, np.sin(np.pi / 2 * t / .33), .5 + .5 * np.cos(np.pi * (t - .33) / .67)),
    'V07': zero(lambda t: np.where(t < .26, gau(t, .26, .1), lor(t, .26, .15))),
    'V08': lambda t: t,
    'V17': zero(lambda t: lor(t, .28, .05) + .1 * gau(t, .7, .1)),
}
CV = {}
for k, v in VEL.items():
    u = np.linspace(0, 1, 2049); vv = v(u); P = np.concatenate([[0], np.cumsum((vv[:-1] + vv[1:]) / 2)]); P /= P[-1]
    CV[k] = (lambda P: (lambda x: float(np.interp(min(1, max(0, x)), np.linspace(0, 1, 2049), P))))(P)
def lerp(a, b, k): return a + (b - a) * k

# ---------- imagens ----------
def ler(n): return cv2.imread(str(A / 'imagens' / n))
IMG = {'aereo': ler('estadio-aereo.jpg'), 'placar': ler('placar.jpg'), 'entrada': ler('entrada-tunel.jpg'), 'tunel': ler('tunel.jpg')}
def rgba(n): return cv2.imread(str(A / 'recortes' / n), cv2.IMREAD_UNCHANGED)
FRENTE, COSTAS, BUSTO = rgba('frente.png'), rgba('costas.png'), rgba('busto_triste.png')

# ---------- utilidades de desenho ----------
def glow_sprite(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]; d = np.sqrt(x * x + y * y) / r
    return np.clip(1 - d, 0, 1) ** 2.2
GLOWS = {}
def glow(img, x, y, r, cor, k):
    """brilho aditivo (FX luz) centrado em x,y, raio r, cor BGR 0-255, intensidade k"""
    r = int(r)
    if r < 2 or k <= 0: return
    g = GLOWS.setdefault(r, glow_sprite(r))
    x0, y0 = int(x) - r, int(y) - r; x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    gx0, gy0 = max(0, -x0), max(0, -y0); x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(img.shape[1], x1), min(img.shape[0], y1)
    if x1 <= x0 or y1 <= y0: return
    gg = g[gy0:gy0 + (y1 - y0), gx0:gx0 + (x1 - x0), None] * k
    roi = img[y0:y1, x0:x1].astype(np.float32)
    img[y0:y1, x0:x1] = np.clip(roi + gg * np.array(cor, np.float32), 0, 255).astype(np.uint8)

def blob(img, x, y, r, cor, a):
    """fumaça: mancha macia por alfa"""
    r = int(r)
    if r < 2 or a <= 0: return
    g = GLOWS.setdefault(('b', r), glow_sprite(r) ** .6)
    x0, y0 = int(x) - r, int(y) - r; x1, y1 = x0 + 2 * r + 1, y0 + 2 * r + 1
    gx0, gy0 = max(0, -x0), max(0, -y0); x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(img.shape[1], x1), min(img.shape[0], y1)
    if x1 <= x0 or y1 <= y0: return
    m = g[gy0:gy0 + (y1 - y0), gx0:gx0 + (x1 - x0), None] * a
    roi = img[y0:y1, x0:x1].astype(np.float32)
    img[y0:y1, x0:x1] = (roi * (1 - m) + np.array(cor, np.float32) * m).astype(np.uint8)

def cola(img, spr, x, y, mask_rect=None):
    """compõe sprite BGRA em img com canto superior esquerdo em x,y (recorte opcional em retângulo x0,y0,x1,y1)"""
    h, w = spr.shape[:2]; x, y = int(round(x)), int(round(y))
    X0, Y0, X1, Y1 = 0, 0, img.shape[1], img.shape[0]
    if mask_rect: X0, Y0, X1, Y1 = mask_rect
    x0, y0, x1, y1 = max(X0, x), max(Y0, y), min(X1, x + w), min(Y1, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); a = s[..., 3:4] / 255
    roi = img[y0:y1, x0:x1].astype(np.float32)
    img[y0:y1, x0:x1] = (roi * (1 - a) + s[..., :3] * a).astype(np.uint8)

def sombra(img, cx, cy, w, alfa):
    m = np.zeros((int(w * .3) + 40, int(w * 1.4) + 40), np.float32)
    cv2.ellipse(m, (m.shape[1] // 2, m.shape[0] // 2), (int(w * .62), int(w * .09)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(2, w * .05)) * alfa
    x0, y0 = int(cx - m.shape[1] / 2), int(cy - m.shape[0] / 2)
    x1, y1 = min(img.shape[1], x0 + m.shape[1]), min(img.shape[0], y0 + m.shape[0])
    mx0, my0 = max(0, -x0), max(0, -y0); x0, y0 = max(0, x0), max(0, y0)
    if x1 <= x0 or y1 <= y0: return
    mm = m[my0:my0 + (y1 - y0), mx0:mx0 + (x1 - x0), None]
    img[y0:y1, x0:x1] = (img[y0:y1, x0:x1].astype(np.float32) * (1 - mm) + np.array([18, 20, 26]) * mm).astype(np.uint8)

def tinge(spr, mult, add=(0, 0, 0)):
    s = spr.copy().astype(np.float32)
    s[..., :3] = np.clip(s[..., :3] * np.array(mult, np.float32) + np.array(add, np.float32), 0, 255)
    return s.astype(np.uint8)

# ---------- personagem: ciclo de caminhada (M02 andar, ciclo V06) ----------
def pose_andar(spr, fase, quadril, triste=True):
    """Divide o recorte em tronco e duas pernas; a perna que sobe encurta (joelho/ calcanhar), o corpo balança.
    fase em radianos (um passo = pi)."""
    h, w = spr.shape[:2]; cx = w // 2
    tronco = spr[:quadril + 30].copy()
    pernas = [spr[quadril:, :cx + 2].copy(), spr[quadril:, cx - 2:].copy()]
    out = np.zeros((h + 10, w + 10, 4), np.uint8)
    bob = int(round(.016 * h * abs(math.sin(fase))))   # corpo sobe no meio do passo
    for i, p in enumerate(pernas):
        lift = max(0.0, math.sin(fase + i * math.pi))
        ph = p.shape[0]; nh = max(10, int(ph * (1 - .17 * lift)))
        pr = cv2.resize(p, (p.shape[1], nh), interpolation=cv2.INTER_AREA)
        dx = int(round((1 if i else -1) * 6 * lift))
        x0 = 5 + (0 if i == 0 else cx - 2) + dx; y0 = 5 + quadril - bob
        cola_rgba(out, pr, x0, y0)
    caida = 4 if triste else 0   # ombros caídos: tronco desce um pouco sobre os quadris
    cola_rgba(out, tronco, 5, 5 - bob + caida)
    ang = 2.2 * math.sin(fase)   # balanço lateral do tronco
    M = cv2.getRotationMatrix2D((w / 2 + 5, h), ang, 1.0)
    return cv2.warpAffine(out, M, (out.shape[1], out.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))

def cola_rgba(dst, src, x, y):
    h, w = src.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); d = dst[y0:y1, x0:x1].astype(np.float32)
    sa, da = s[..., 3:4] / 255, d[..., 3:4] / 255
    oa = sa + da * (1 - sa)
    oc = (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    dst[y0:y1, x0:x1] = np.dstack([oc, oa * 255]).astype(np.uint8)

def neymar_em(img, spr, quadril, xpe, ype, altura, fase, mult, sombra_a=.5, rect=None, extra_add=(0, 0, 0)):
    p = pose_andar(spr, fase, quadril)
    k = altura / spr.shape[0]
    p = cv2.resize(p, (max(2, int(p.shape[1] * k)), max(2, int(p.shape[0] * k))), interpolation=cv2.INTER_AREA)
    p = tinge(p, mult, extra_add)
    if sombra_a: sombra(img, xpe, ype, p.shape[1] * .8, sombra_a)
    cola(img, p, xpe - p.shape[1] / 2, ype - (spr.shape[0] + 5) * k, rect)

# ---------- câmera ----------
ZM = [1.0]   # punch-in dos cortes dentro da cena (C01 corte seco)
def camera(src, cx, cy, z, t):
    z = z * ZM[0]
    # câmera nunca parada: balanço de mão depois da curva
    cx += 2.2 * (math.sin(2 * math.pi * .31 * t) + .6 * math.sin(2 * math.pi * .53 * t + 1)) / z
    cy += 1.6 * (math.sin(2 * math.pi * .27 * t + 2) + .5 * math.sin(2 * math.pi * .61 * t)) / z
    hw, hh = SW / 2 / z, SH / 2 / z
    cx = min(max(cx, hw), SW - hw); cy = min(max(cy, hh), SH - hh)
    s = W / SW * z * ESC
    M = np.array([[s, 0, OW / 2 - cx * s], [0, s, OH / 2 - cy * s]], np.float32)
    return cv2.warpAffine(src, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

rng = np.random.default_rng(7)
def flashes_lista(n, area, dur):
    x0, y0, x1, y1 = area
    return [(rng.uniform(0, dur), rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(.5, 1)) for _ in range(n)]

# ---------- cenas ----------
# S1  estádio aéreo (exterior grande, noite): C10 push-in V02 até o gramado, refletores pulsam, sinalizadores soltam fumaça, flashes na torcida
FL1 = flashes_lista(170, (420, 430, 1720, 920), 5.0)
def S1(t):
    img = IMG['aereo'].copy()
    for (x, y, r) in [(1110, 355, 46), (1652, 432, 40), (362, 460, 40), (1132, 690, 52)]:
        glow(img, x, y, r * 2.2, (255, 245, 235), .32 + .06 * math.sin(t * 9 + x))
    for i, (x, y) in enumerate([(1180, 470), (1700, 505), (500, 690), (1240, 560)]):  # fumaça dos sinalizadores (FX)
        for j in range(6):
            u = ((t * .22 + j / 6 + i * .13) % 1)
            blob(img, x + 30 * math.sin(u * 5 + i) + 40 * u, y - 140 * u, 10 + 38 * u, (175, 160, 220), .22 * (1 - u))
        glow(img, x, y + 6, 16, (60, 90, 255), .6 + .3 * math.sin(t * 23 + i))
    for (t0, x, y, k) in FL1:
        d = t - t0
        if 0 <= d < .12: glow(img, x, y, 7, (255, 255, 255), k * (1 - d / .12) * 1.6)
    if t < 1.9:
        k = CV['V02'](t / 1.9); out = camera(img, lerp(1000, 1010, k), lerp(562, 590, k), lerp(1.0, 1.3, k), t)
    elif t < 3.4:   # corte: mosaico da torcida (C07 V07)
        k = CV['V07']((t - 1.9) / 1.5); out = camera(img, lerp(660, 700, k), lerp(480, 485, k), lerp(2.6, 2.85, k), t)
    else:   # corte: mais perto do gramado (C01 V02)
        k = CV['V02']((t - 3.4) / 1.6); out = camera(img, lerp(1000, 1040, k), lerp(640, 660, k), lerp(2.3, 2.9, k), t)
    return out

# S2  placar (C01 push-in V02): relógio corre 82:14 -> 82:18, flashes e fumaça
FONTE = str(pathlib.Path('/usr/share/fonts/opentype/inter/Inter-Bold.otf'))
def relogio(img, seg):
    x0, y0, x1, y1 = 887, 409, 919, 439
    fundo = np.median(img[y0:y1, 920:928].reshape(-1, 3), axis=0)
    img[y0:y1, x0:x1] = fundo
    pad = Image.new('RGBA', (60, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(pad)
    f = ImageFont.truetype(FONTE, 28)
    d.text((6, 4), f'{seg:02d}', font=f, fill=(255, 214, 110, 255))
    pad = pad.rotate(-4, resample=Image.BICUBIC)
    a = np.array(pad).astype(np.float32)
    g = cv2.GaussianBlur(a[..., 3], (0, 0), 3) / 255 * .55   # brilho de LED
    yy, xx = 404, 884
    roi = img[yy:yy + 46, xx:xx + 60].astype(np.float32)
    roi += g[..., None] * np.array([60, 150, 255], np.float32)
    al = a[..., 3:4] / 255
    roi = roi * (1 - al) + a[..., [2, 1, 0]] * al
    # grade de pontos do painel de LED
    grid = np.ones((46, 60, 1), np.float32); grid[::3] = .78; grid[:, ::3] = .78
    roi = roi * np.where(al > .1, grid, 1)
    img[yy:yy + 46, xx:xx + 60] = np.clip(roi, 0, 255).astype(np.uint8)
FL2 = flashes_lista(150, (0, 480, 2000, 870), 5.0)
def S2(t):
    img = IMG['placar'].copy()
    relogio(img, 14 + int(t))
    for (x, y) in [(420, 70), (230, 380), (1590, 405), (1795, 300), (880, 120)]:
        glow(img, x, y, 70, (255, 248, 240), .18 + .05 * math.sin(t * 7 + x))
    for i, (x, y) in enumerate([(800, 690), (1000, 805)]):
        for j in range(6):
            u = ((t * .25 + j / 6 + i * .3) % 1)
            blob(img, x + 25 * math.sin(u * 6 + i) + 20 * u, y - 170 * u, 8 + 34 * u, (190, 175, 215), .25 * (1 - u))
        glow(img, x, y + 4, 14, (60, 90, 255), .7 + .3 * math.sin(t * 19 + i))
    for (t0, x, y, k) in FL2:
        d = t - t0
        if 0 <= d < .12: glow(img, x, y, 8, (255, 255, 255), k * (1 - d / .12) * 1.6)
    if t < 1.7:
        k = CV['V02'](t / 1.7); return camera(img, lerp(1000, 950, k), lerp(540, 480, k), lerp(1.05, 1.4, k), t)
    if t < 3.1:   # corte: torcida com sinalizadores (C05 V17)
        k = CV['V17']((t - 1.7) / 1.4); return camera(img, lerp(820, 900, k), lerp(700, 705, k), lerp(2.5, 2.6, k), t)
    k = CV['V07']((t - 3.1) / 1.9)   # corte: placar fechado (C07 V07), relógio correndo
    return camera(img, lerp(870, 880, k), lerp(392, 398, k), lerp(2.4, 2.85, k), t)

# S3  jogadores entram no túnel: C05 travelling V17 até a boca do túnel, depois mergulho (V08) com clarão (transição por objeto)
FOT = [(147, 770), (207, 770), (1440, 800)]   # lentes dos fotógrafos
FL3 = [(rng.uniform(0, 3.9), *FOT[rng.integers(0, 3)]) for _ in range(9)]
def S3(t):
    img = IMG['entrada'].copy()
    for (x, y) in [(305, 330), (420, 300), (900, 190), (1000, 160)]:
        glow(img, x, y, 60, (255, 250, 240), .15 + .04 * math.sin(t * 6 + x))
    glow(img, 1185, 800, 120, (120, 200, 255), .25 + .05 * math.sin(t * 3))
    for (t0, x, y) in FL3:
        d = t - t0
        if 0 <= d < .15:
            glow(img, x, y, 70, (255, 255, 255), 1.4 * (1 - d / .15)); glow(img, x, y, 14, (255, 255, 255), 2.5 * (1 - d / .15))
    if t < 2.0:
        k = CV['V17'](t / 2.0); cx, cy, z = lerp(560, 760, k), lerp(640, 700, k), lerp(1.35, 1.5, k)
    elif t < 3.9:   # corte: jogadores descendo para o túnel (C05 V17)
        k = CV['V17']((t - 2.0) / 1.9); cx, cy, z = lerp(1050, 1150, k), lerp(760, 785, k), lerp(2.3, 2.5, k)
    else:
        k = CV['V08']((t - 3.9) / 1.1); cx, cy, z = lerp(1150, 1185, k), lerp(785, 815, k), lerp(2.5, 7.0, k)
    out = camera(img, cx, cy, z, t)
    if t > 4.55:   # clarão quente do túnel (FX clarão)
        a = min(1, (t - 4.55) / .45) ** 1.5
        out = (out.astype(np.float32) * (1 - a) + np.array([200, 235, 255], np.float32) * a).astype(np.uint8)
    return out

# Poeira no feixe das luminárias do túnel
POEIRA = [(rng.uniform(250, 1350), rng.uniform(120, 900), rng.uniform(1, 2.6), rng.uniform(0, 6.28)) for _ in range(70)]
LAMP = [(535, 70), (1210, 168), (512, 372), (930, 402), (490, 480), (813, 492)]
def tunel_base(t):
    img = IMG['tunel'].copy()
    for i, (x, y) in enumerate(LAMP):
        pis = .2 * (1 if i != 2 else (.3 if (int(t * 7) % 13 == 0) else 1))   # uma luminária pisca (FX)
        glow(img, x, y + 10, 70 if i < 2 else 40, (200, 235, 255), pis + .03 * math.sin(t * 5 + i))
    for (x, y, r, ph) in POEIRA:
        xx = x + 18 * math.sin(t * .4 + ph); yy = y + 12 * math.sin(t * .3 + ph * 2) - 6 * t
        glow(img, xx, yy, r * 2, (190, 225, 255), .35 + .2 * math.sin(t * 2 + ph))
    return img

FASE_K = 2 * math.pi / 230   # radianos por pixel de deslocamento (passo coerente com o chão)

# S4a  túnel geral: Neymar vem do fundo do corredor andando de cabeça baixa (M02, V05), câmera C10 push-in V02
def S4a(t):
    img = tunel_base(t)
    k = CV['V05'](t / 5.5)
    ype = lerp(770, 1012, k); xpe = lerp(585, 860, k); alt = (ype - 600) * 1.2
    dist = k * 380 * (1 + 0)   # comprimento do caminho em "passos de tela"
    claro = lerp(.62, .86, k)
    neymar_em(img, FRENTE, 470, xpe, ype, alt, dist * FASE_K * 3.2, (claro * .86, claro * .92, claro), .45)
    if t < .5:   # sai do clarão
        img = img
    if t < 2.8:
        kc = CV['V02'](t / 2.8); out = camera(img, lerp(1000, 930, kc), lerp(562, 610, kc), lerp(1.0, 1.15, kc), t + 20)
    else:   # corte: plano médio acompanhando o Neymar (C04 V05)
        kc = CV['V07']((t - 2.8) / 2.7)
        out = camera(img, xpe + 120, ype - alt * .55, lerp(2.0, 2.2, kc), t + 20)
    if t < .5:
        a = (1 - t / .5) ** 1.5
        out = (out.astype(np.float32) * (1 - a) + np.array([200, 235, 255], np.float32) * a).astype(np.uint8)
    return out

# S4b  close no rosto triste (C07 close V07): fundo do túnel desfocado passando, cabeça baixa balança no passo
FUNDO_B = None
def S4b(t):
    global FUNDO_B
    if FUNDO_B is None:
        FUNDO_B = cv2.GaussianBlur(IMG['tunel'], (0, 0), 9)
    img = FUNDO_B
    kc = CV['V07'](t / 3.5)
    bg = camera(img, lerp(760, 690, t / 3.5), 560, 2.0, t + 30)   # fundo passa devagar (paralaxe)
    bg = (bg.astype(np.float32) * .78).astype(np.uint8)
    z = lerp(1.0, 1.14, kc) * ESC
    fase = t * 2 * math.pi * .9
    alt = 700 * z
    spr = cv2.resize(BUSTO, (int(BUSTO.shape[1] * alt / BUSTO.shape[0]), int(alt)), interpolation=cv2.INTER_CUBIC)
    # nitidez leve depois de ampliar
    bl = cv2.GaussianBlur(spr[..., :3], (0, 0), 2); spr[..., :3] = cv2.addWeighted(spr[..., :3], 1.5, bl, -.5, 0)
    spr = tinge(spr, (.74, .80, .88))
    ang = -7 + 1.3 * math.sin(fase)          # cabeça baixa (olhar triste) e balanço do passo
    M = cv2.getRotationMatrix2D((spr.shape[1] / 2, spr.shape[0]), ang, 1.0)
    pad = cv2.warpAffine(spr, M, (spr.shape[1], spr.shape[0]), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0))
    by = OH - spr.shape[0] * .82 + 10 * ESC * abs(math.sin(fase))
    cola(bg, pad, OW * .52 - spr.shape[1] / 2, by)
    # vinheta
    yy, xx = np.mgrid[0:OH, 0:OW]; v = 1 - .45 * (((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2) * .55
    return np.clip(bg * v[..., None], 0, 255).astype(np.uint8)

# S4c  de costas, ele segue até a porta do vestiário e entra na luz (M02, V05); câmera C05 V17 acompanha; fade
PORTA = (1412, 395, 1692, 958)
def S4c(t):
    img = tunel_base(t + 6)
    T1 = 4.0
    if t < T1:
        k = CV['V05'](t / T1)
        xpe, ype = lerp(760, 1470, k), lerp(1060, 958, k); rect = None
        dist = k * 720
    else:
        k = CV['V05'](min(1, (t - T1) / 1.4))
        xpe, ype = lerp(1470, 1575, k), lerp(958, 930, k); rect = PORTA if k > .12 else None
        dist = 720 + k * 130
    alt = (ype - 600) * 1.2
    luz = min(1, max(0, (xpe - 1150) / 400))
    mult = (lerp(.66, .80, luz), lerp(.72, .92, luz), lerp(.80, 1.08, luz))
    neymar_em(img, COSTAS, 470, xpe, ype, alt, dist * FASE_K * 1.9, mult, .45 if t < T1 + .3 else .25, rect, (0, lerp(0, 8, luz), lerp(0, 18, luz)))
    glow(img, 1550, 700, 260, (90, 170, 255), .12 + .1 * luz)   # luz quente do vestiário
    if t < 3.0:
        kc = CV['V17'](t / 3.0); out = camera(img, lerp(980, 1150, kc), lerp(640, 650, kc), lerp(1.18, 1.3, kc), t + 40)
    else:   # corte: de perto, ele entra na luz do vestiário (C07 V07)
        kc = CV['V07']((t - 3.0) / 3.0); out = camera(img, lerp(1450, 1520, kc), lerp(700, 690, kc), lerp(2.0, 2.3, kc), t + 40)
    if t > 5.2:
        a = min(1, (t - 5.2) / .8)
        out = (out.astype(np.float32) * (1 - a)).astype(np.uint8)
    return out

CENAS = [(S1, 5.0), (S2, 5.0), (S3, 5.0), (S4a, 5.5), (S4b, 3.5), (S4c, 6.0)]
TOTAL = sum(d for _, d in CENAS)

# cortes de aproximação dentro da cena: (tempo local, fator de zoom) — ritmo de cortes dos originais (08-edicao)
CORTES = {}
# gradação: contraste em S com pivô no brilho médio (07-paleta, acabamento)
_x = np.arange(256) / 255; _d = _x - .34
LUT = np.clip(.36 + np.where(_d > 0, .62 * np.tanh(1.7 * _d / .62), .36 * np.tanh(1.7 * _d / .36)), 0, 1)
LUT = (LUT * 255).astype(np.uint8)
def quadro(i):
    """passos inteiros de 33/33/34 ms (regra do motor)"""
    ms = (i // 3) * 100 + [0, 33, 66][i % 3]
    t = ms / 1000; acc = 0
    for f, d in CENAS:
        if t < acc + d:
            c = CORTES.get(f.__name__); ZM[0] = c[1] if c and t - acc >= c[0] else 1.0
            return cv2.GaussianBlur(cv2.LUT(f(t - acc), LUT), (0, 0), .8 * ESC), f.__name__, t - acc
        acc += d
    return CENAS[-1][0](CENAS[-1][1] - .001), 'fim', 0

if __name__ == '__main__':
    N = int(round(TOTAL * FPS))
    if QUADROS:
        for i in QUADROS:
            fr, nome, tl = quadro(i); cv2.imwrite(str(pathlib.Path(saida).with_suffix('')) + f'_{i:04d}.jpg', fr)
        sys.exit()
    # S1 abre do preto
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
    for i in range(N):
        fr, nome, tl = quadro(i)
        if i < 12: fr = (fr.astype(np.float32) * (i / 12)).astype(np.uint8)
        ff.stdin.write(fr.tobytes())
        if i % 90 == 0: print(i, '/', N, nome, flush=True)
    ff.stdin.close(); ff.wait(); print('ok', saida, N / FPS, 's')
