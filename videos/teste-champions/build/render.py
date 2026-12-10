"""Teste do estilo biblioteca-champions: trecho modelado no ep. 01 (33–63 s), elenco e falas originais.
1920x1080, 24 qps. Corpo animado a cada 2 quadros; boca a cada quadro (04-bocas: troca a cada 1–2 quadros).
Uso: python3 render.py [plano]   -> quadros em ../quadros/; depois montar.sh"""
import json, math, os, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from personagens import *

FPS = 24
W, H = 3840, 2160                       # desenhamos em 2x e reduzimos
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'quadros')
FALAS = {f['cod']: f for f in json.load(open(os.path.join(AQUI, '..', 'audio', 'falas.json')))}
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

# ------------------------------------------------------------------ curvas (nada em velocidade constante)
def clamp(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3                    # chegada
def in_out(x): x = clamp(x); return x * x * (3 - 2 * x)                    # deslocamento / push-in
def back(x): x = clamp(x); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2   # aparece com rebote
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def on_twos(t): return math.floor(t * FPS / 2) * 2 / FPS

# ------------------------------------------------------------------ boca: texto -> formas CH-B
def visemas(palavra):
    w = palavra.lower()
    seqs, vog = [], 'aáàâãeéêiíoóôõuú'
    tonica = max(range(len(w)), key=lambda i: (w[i] in 'áéíóúâêôãõ') * 2 + (w[i] in 'aeo') * 1) if w else 0
    for i, ch in enumerate(w):
        if ch in 'aáàâã': v = 'B04' if i == tonica else 'B03'
        elif ch in 'eéê': v = 'B04' if (i == tonica and ch == 'é') else 'B03'
        elif ch in 'ií': v = 'B07'
        elif ch in 'oóôõuú': v = 'B05'
        elif ch in 'mbp': v = 'B01'
        elif ch in 'sztdcçxjgq': v = 'B02'
        elif ch in 'lnr': v = 'B06'
        elif ch in 'fv': v = 'B07'
        else: continue
        if not seqs or seqs[-1] != v: seqs.append(v)
    return seqs or ['B03']

class Fala:
    def __init__(self, cod, inicio):
        self.f, self.t0 = FALAS[cod], inicio
        self.pal = [(p['s'] + inicio, p['e'] + inicio, visemas(p['w'])) for p in self.f['palavras']]
        self.fim = self.pal[-1][1]
    def boca(self, t):
        for i, (s, e, v) in enumerate(self.pal):
            if s <= t < e:
                k = min(len(v) - 1, int((t - s) / (e - s) * len(v)))
                return v[k]
            if i + 1 < len(self.pal) and e <= t < self.pal[i + 1][0]:
                return 'B01' if self.pal[i + 1][0] - e > 0.25 else 'B10'
        return None
    def palavra_t(self, idx): return self.pal[idx][0]

def boca_de(falas, t, repouso='B01'):
    for f in falas:
        b = f.boca(t)
        if b: return b
    return repouso

def piscada(t, tempos):
    for tb in tempos:
        dt = t - tb
        if 0 <= dt < 0.25:
            return 1.0 if 0.06 <= dt < 0.15 else 0.55
    return 0.0

# ------------------------------------------------------------------ cenários (CH-CEN: sala da mansão, confessionário)
PAREDE = (239, 231, 195); LAMBRI = (92, 52, 36); LAMBRI_E = (70, 38, 26); PISO = (84, 60, 44)
PORTA = (112, 66, 42); CORREDOR = (52, 38, 30); OUTRO = (95, 70, 50)
BG_OL = 5     # contorno do cenário: 2–3 px a 1080p

class T:
    def __init__(self, d, s, ox, oy): self.d, self.s, self.ox, self.oy = d, s, ox, oy
    def p(self, x, y): return (self.ox + x * self.s, self.oy + y * self.s)
    def rect(self, x0, y0, x1, y1, fill, ol=BG_OL, color=OUTRO):
        a, b = self.p(x0, y0), self.p(x1, y1)
        self.d.rectangle([a, b], fill=fill, outline=color if ol else None, width=ol)
    def poly(self, pts, fill, ol=BG_OL, color=OUTRO):
        q = [self.p(*a) for a in pts]
        self.d.polygon(q, fill=fill)
        if ol: self.d.line(q + [q[0]], fill=color, width=ol, joint='curve')
    def line(self, pts, w=3, color=OUTRO): self.d.line([self.p(*a) for a in pts], fill=color, width=w)
    def text(self, x, y, s, size, fill, anchor='mm'):
        self.d.text(self.p(x, y), s, fill=fill, font=ImageFont.truetype(BOLD, max(8, int(size * self.s))), anchor=anchor)

def recorta(a, b, x0, y0, x1, y1):
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    u0, u1 = 0.0, 1.0
    for p, q in ((-dx, ax - x0), (dx, x1 - ax), (-dy, ay - y0), (dy, y1 - ay)):
        if p == 0:
            if q < 0: return None
            continue
        r = q / p
        if p < 0: u0 = max(u0, r)
        else: u1 = min(u1, r)
    if u0 > u1: return None
    return [(ax + u0 * dx, ay + u0 * dy), (ax + u1 * dx, ay + u1 * dy)]

def xadrez(t, x0, y0, x1, y1):
    t.rect(x0, y0, x1, y1, (205, 200, 170), color=(60, 50, 40))
    for i in range(int(x0), int(x1), 120):
        t.rect(i, y0, i + 38, y1, (90, 110, 80), ol=0)
        t.rect(i + 60, y0, i + 72, y1, (110, 70, 90), ol=0)
    for j in range(int(y0), int(y1), 120):
        t.rect(x0, j, x1, j + 38, (120, 128, 96), ol=0)
        t.rect(x0, j + 60, x1, j + 72, (110, 70, 90), ol=0)
    t.rect(x0, y0, x1, y1, None, color=(60, 50, 40))

def sala(img, s, ox, oy, porta_aberta=0.0):
    d = ImageDraw.Draw(img); t = T(d, s, ox, oy)
    t.rect(-3000, -2000, 9000, 1350, PAREDE, ol=0)
    t.rect(-3000, 0, 9000, 40, LAMBRI_E, ol=0)
    t.rect(-3000, 1350, 9000, 1700, LAMBRI, ol=0)
    t.rect(-3000, 1340, 9000, 1370, LAMBRI_E, ol=0)
    for x in range(-3000, 9000, 260):
        t.rect(x + 25, 1400, x + 235, 1660, None, color=LAMBRI_E)
    t.rect(-3000, 1700, 9000, 4000, PISO, ol=0)
    for y in (1780, 1900, 2060):
        t.line([(-3000, y), (9000, y)], color=(66, 46, 34))
    # porta (CH-CEN: porta de madeira com almofadas) — abre girando na dobradiça esquerda
    t.rect(500, 400, 1040, 1705, (230, 222, 205), color=OUTRO)
    t.rect(530, 430, 1010, 1700, CORREDOR, ol=0)
    wd = (1010 - 530) * (1 - 0.85 * porta_aberta)
    if wd > 6:
        t.rect(530, 430, 530 + wd, 1700, PORTA, color=(70, 40, 25))
        for (a, b) in ((470, 950), (1050, 1640)):
            t.rect(530 + wd * 0.12, a, 530 + wd * 0.46, b, None, color=(70, 40, 25))
            t.rect(530 + wd * 0.54, a, 530 + wd * 0.88, b, None, color=(70, 40, 25))
        kx = 530 + wd * 0.9
        a = t.p(kx - 18, 1050); b = t.p(kx + 18, 1086)
        d.ellipse([a, b], fill=(206, 170, 70), outline=(70, 40, 25), width=3)
    # quadro com taça
    t.rect(1250, 430, 1650, 860, (60, 38, 26), color=(40, 25, 18))
    t.rect(1285, 465, 1615, 825, (70, 120, 70), ol=0)
    t.poly([(1380, 560), (1520, 560), (1500, 680), (1460, 700), (1460, 760), (1500, 790), (1400, 790), (1440, 760), (1440, 700), (1400, 680)], (226, 186, 60), color=(120, 90, 30))
    # janela com treliça e cortinas vermelhas
    t.rect(1900, 280, 2460, 1180, (185, 222, 228), color=(60, 45, 35))
    for k in range(-12, 14):
        for a, b in (((1900 + k * 90, 280), (1900 + k * 90 + 900, 1180)), ((2460 - k * 90, 280), (2460 - k * 90 - 900, 1180))):
            c = recorta(a, b, 1900, 280, 2460, 1180)
            if c: t.line(c, color=(70, 70, 70))
    t.rect(1900, 280, 2460, 1180, None, color=(60, 45, 35))
    for cx in (1830, 2530):
        t.poly([(cx - 90, 220), (cx + 90, 220), (cx + 110, 1280), (cx - 110, 1280)], (160, 22, 30), color=(90, 12, 18))
        for k in (-50, 0, 50): t.line([(cx + k, 240), (cx + k * 1.2, 1270)], color=(120, 16, 22))
    t.rect(1700, 190, 2700, 230, (190, 150, 60), color=(120, 90, 30))
    # placa-piada CH-PIADA-09
    t.rect(2620, 380, 3160, 800, (250, 250, 246), color=(40, 40, 40))
    for i, dg in enumerate('07'):
        t.rect(2660 + i * 130, 420, 2770 + i * 130, 590, (255, 255, 255), color=(30, 30, 30))
        t.text(2715 + i * 130, 505, dg, 130, (25, 25, 25))
    t.rect(2930, 440, 3120, 570, (40, 110, 60), ol=0)
    t.text(3025, 505, 'ANOS', 52, (255, 255, 255))
    t.text(2890, 680, 'SEM TÍTULO', 70, (30, 30, 30))
    # poltrona xadrez (CH-CEN sala com sofás)
    xadrez(t, 3300, 1150, 3820, 1760)
    t.rect(3250, 1350, 3360, 1760, (120, 128, 96), color=(60, 50, 40))
    # aparador
    t.rect(3200, 1720, 3900, 1760, (60, 35, 22), color=(40, 25, 18))
    return d

def confessionario(img):
    d = ImageDraw.Draw(img); t = T(d, 1, 0, 0)
    t.rect(0, 0, W, H, (240, 232, 196), ol=0)
    t.poly([(0, 0), (W, 0), (W, 160), (0, 160)], (110, 70, 40), color=(70, 45, 25))
    # vão em arco escuro
    t.poly([(1350, 2160), (1350, 900)] + [(1920 + 570 * math.cos(a), 900 - 520 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]] + [(2490, 900), (2490, 2160)],
           (96, 62, 40), color=(60, 40, 25))
    t.poly([(1420, 2160), (1420, 920)] + [(1920 + 500 * math.cos(a), 920 - 450 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]] + [(2420, 920), (2420, 2160)],
           (70, 46, 30), ol=0)
    # abajur branco à esquerda
    t.poly([(180, 560), (620, 560), (700, 1000), (100, 1000)], (250, 250, 250), color=(120, 120, 120))
    t.rect(370, 1000, 430, 1500, (230, 230, 235), color=(120, 120, 120))
    t.poly([(240, 1500), (560, 1500), (620, 2160), (180, 2160)], (236, 236, 240), color=(120, 120, 120))
    # malas à direita
    t.rect(3050, 1250, 3700, 2160, (176, 214, 216), color=(70, 90, 90))
    t.rect(3300, 1500, 3840, 2160, (190, 110, 60), color=(100, 55, 30))
    t.rect(3480, 1430, 3640, 1500, None, color=(100, 55, 30))
    t.poly([(3250, 1250), (3750, 1250), (3700, 1050), (3300, 1050)], (40, 70, 120), color=(20, 35, 70))
    return img.filter(ImageFilter.GaussianBlur(5))   # profundidade: fundo levemente desfocado

def sombra(img, cx, y, rx, ry=None):
    ov = Image.new('L', img.size, 0); dd = ImageDraw.Draw(ov)
    ry = ry or rx * 0.16
    dd.ellipse([cx - rx, y - ry, cx + rx, y + ry], fill=95)
    ov = ov.filter(ImageFilter.GaussianBlur(10))
    img.paste((30, 20, 14), (0, 0), ov)

# ------------------------------------------------------------------ livro do Juninho (capa com o técnico)
def livro(img, d, cx, cy, s):
    pen = Pen(d, cx, cy, s)
    pen.shape([(-0.62, -0.42), (-0.02, -0.38), (-0.02, 0.42), (-0.6, 0.46)], (58, 58, 62), smooth=False)
    pen.shape([(0.02, -0.38), (0.62, -0.42), (0.6, 0.46), (0.02, 0.42)], (58, 58, 62), smooth=False)
    CLOVIS.cabeca(Pen(d, cx + 0.32 * s, cy - 0.06 * s, 0.42 * s), {'face': -0.2, 'brow': (0.04, -0.02), 'lid': 0.3})
    pen.shape([(0.04, -0.37), (0.3, -0.39), (0.3, 0.2), (0.04, 0.2)], (20, 20, 22), smooth=False, ol=0)
    f = ImageFont.truetype(BOLD, int(0.075 * s))
    d.text(pen.P(0.32, 0.30), 'O MÉTODO', font=f, fill=(255, 255, 255), anchor='mm')
    d.text(pen.P(0.32, 0.38), 'CLÓVIS', font=f, fill=(240, 200, 60), anchor='mm')
    pen.line([(0.0, -0.4), (0.0, 0.44)], w=OL)

# ------------------------------------------------------------------ planos (decupagem com códigos da biblioteca)
PLANOS = []
def plano(nome, dur, **k): PLANOS.append(dict(nome=nome, dur=dur, **k))

F1 = FALAS['f1']['palavras'][-1]['e']; F2 = FALAS['f2']['palavras'][-1]['e']; F3 = FALAS['f3']['palavras'][-1]['e']
F4 = FALAS['f4']['palavras'][-1]['e']; F5 = FALAS['f5']['palavras'][-1]['e']; F6 = FALAS['f6']['palavras'][-1]['e']
F7 = FALAS['f7']['palavras'][-1]['e']; F8 = FALAS['f8']['palavras'][-1]['e']

# P1 · close do Juninho lendo (CH-CEN sala, CH-C afasta, CH-E surpresa, CH-PIADA-09 capa do livro)
plano('p1', 0.7 + F1 + 0.35, falas=[('f1', 0.7)])
# P2 · plano geral: porta abre, técnico entra (CH-M andar, chegada com ease-out), CH-PIADA-01
plano('p2', 1.75 + F2 + 0.35, falas=[('f2', 1.75)])
# P3 · plano médio a dois, massagem (CH-G mãos nos ombros), CH-PIADA-03 (zaga -> costas)
plano('p3', 2.55 + F4 + 0.35, falas=[('f3', 0.3), ('f4', 2.55)])
# P4 · técnico sozinho, push-in lento, CH-PIADA-02 (ato falho)
plano('p4', 0.3 + F5 + 0.75 + F6 + 0.3, falas=[('f5', 0.3), ('f6', 0.3 + F5 + 0.75)])
# P5 · reação muda sob a placa "07 ANOS SEM TÍTULO" (CH-T corte seco, CH-E inexpressivo)
plano('p5', 2.0, falas=[])
# P6 · confessionário (CH-CEN confessionário, CH-G dedo em riste, CH-E sorriso de canto)
plano('p6', 0.3 + F7 + 0.55 + F8 + 1.1, falas=[('f7', 0.3), ('f8', 0.3 + F7 + 0.55)])

def camera(img, zoom, cx=W / 2, cy=H / 2):
    zoom = max(1.0, zoom)
    w, h = W / zoom, H / zoom
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return img.resize((1920, 1080), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))

def quadro(pl, t):
    ta = on_twos(t)                                  # corpo e cenário a cada 2 quadros
    falas = [Fala(c, s) for c, s in pl['falas']]
    n = pl['nome']
    img = Image.new('RGB', (W, H), PAREDE)

    if n == 'p1':
        sala(img, 2.6, 1920 - 3560 * 2.6, 1150 - 1200 * 2.6)
        d = ImageDraw.Draw(img)
        h, cx, cy = 560, 1920, 800
        baixa = back(seg(ta, 0.3, 0.55))
        alarme = seg(ta, 0.42, 0.5)
        pose = {'face': -0.25 * alarme, 'legs': False, 'boca': boca_de(falas, t) if t > 0.6 else 'B01',
                'lid': 0.35 * (1 - alarme), 'look': (-1 * alarme, 0.6 * (1 - alarme)), 'brow': (-0.05 * alarme, -0.01 * alarme),
                'blink': piscada(ta, [2.6])}
        by = -0.12 + 1.75 * baixa
        bob = 0.02 * math.sin(ta * 9) * (1 - alarme)
        bd = -1 if by < 0.6 else 1
        pose['mao_e'] = ((-0.7, by + 0.05 + bob), bd, 'segura'); pose['mao_d'] = ((0.7, by + 0.05 + bob), -bd, 'segura')
        pen = JUNINHO.desenhar(d, cx, cy, h, dict(pose, bracos=False))
        livro(img, d, cx, cy + (by + bob) * h, h * 1.25)
        JUNINHO.bracos(pen, pose)
        z = 1.08 - 0.08 * in_out(t / pl['dur'])
        return camera(img, z, 1920, 1000)

    if n == 'p2':
        porta = ease_out(seg(ta, 0.1, 0.45))
        sala(img, 1, 0, 0, porta)
        d = ImageDraw.Draw(img)
        h = 190; fy = 1950; cy = fy - 5.0 * h
        # coadjuvantes
        for c, x, tb in ((DUDU, 2700, [1.2, 4.4]), (TIQUINHO, 3080, [2.3])):
            sombra(img, x, fy, 0.75 * h)
            c.desenhar(d, x, cy, h, {'face': -0.35, 'lid': 0.3, 'look': (-1, 0), 'blink': piscada(ta, tb)})
        # Juninho em pânico ao lado da porta (CH-G mãos no rosto)
        sombra(img, 1220, fy, 0.75 * h)
        jb = 0.012 * math.sin(ta * 30)
        JUNINHO.desenhar(d, 1220, cy - 0.15 * h, h, {'face': -0.4, 'look': (-1, 0), 'brow': (-0.05, -0.02), 'boca': 'B05', 'bob': jb,
                                                     'mao_e': ((-0.42, 0.12), 1, 'aberta'), 'mao_d': ((0.42, 0.12), -1, 'aberta')})
        # técnico entra (CH-M andar, V05; chega com ease-out)
        k = ease_out(seg(ta, 0.35, 1.6))
        x = 770 + (1760 - 770) * k
        andando = 0.35 <= ta < 1.6
        fase = ta * 7.5
        bob = -0.03 * abs(math.sin(fase)) if andando else 0
        fala = falas[0]
        resp = ta >= fala.t0 and ta < fala.t0 + 1.1          # "Respeito." com a mão erguida
        pose = {'face': 0.45 if andando else 0.15, 'walk': fase if andando else None, 'bob': bob, 'lid': 0.3, 'brow': (0.035, -0.02),
                'boca': boca_de(falas, t), 'look': (0.3, 0) if andando else (0, 0), 'blink': piscada(ta, [2.4, 5.2])}
        if resp: pose['mao_d'] = ((0.75, 0.55), 1, 'aberta')
        if ta >= 0.35:
            sombra(img, x, fy, 0.75 * h)
            CLOVIS.desenhar(d, x, cy, h, pose)
        return camera(img, 1.015 + 0.015 * math.sin(t * 0.8))

    if n == 'p3':
        sala(img, 1.9, 1700 - 760 * 1.9, 1000 - 860 * 1.9)
        d = ImageDraw.Draw(img)
        f3, f4 = falas
        aperto = 0.03 * math.sin(ta * 10)
        jpose = {'face': 0.45, 'look': (1, 0.2), 'brow': (-0.06, -0.01), 'lid': 0.1, 'boca': boca_de([f3], t),
                 'blink': piscada(ta, [3.0, 6.0]), 'legs': False}
        jx, jy, jh = 1420, 820, 540
        cx_, cy_, ch = 2150, 950, 560
        alvo = lambda X, Y: ((X - jx) / jh, (Y - jy) / jh)
        jpose['mao_e'] = (alvo(cx_ - 0.50 * ch, cy_ + (0.74 + aperto) * ch), 1, 'segura')
        jpose['mao_d'] = (alvo(cx_ + 0.40 * ch, cy_ + (0.70 - aperto) * ch), 1, 'segura')
        pen = JUNINHO.desenhar(d, jx, jy, jh, jpose)
        olhar = seg(ta, f4.t0 + 1.4, f4.t0 + 1.55)
        cpose = {'face': 0.1 - 0.35 * olhar, 'legs': False, 'lid': 0.35, 'brow': (0.04, -0.02), 'boca': boca_de([f4], t),
                 'look': (-1 * olhar, 0), 'blink': piscada(ta, [1.4, 5.1]), 'body': 0.1,
                 'mao_e': ((-0.75, 2.4), 1, 'relaxada'), 'mao_d': ((0.75, 2.4), -1, 'relaxada')}
        CLOVIS.desenhar(d, cx_, cy_, ch, cpose)
        # mãos do Juninho nos ombros do técnico (só as mãos por cima; braços ficam atrás)
        JUNINHO.bracos(pen, jpose, so_maos=True)
        return camera(img, 1.02 + 0.01 * math.sin(t * 0.6))

    if n == 'p4':
        sala(img, 1.7, 1920 - 1620 * 1.7, 1150 - 900 * 1.7)
        d = ImageDraw.Draw(img)
        f5, f6 = falas
        fim5 = f5.fim
        perc = seg(ta, fim5 - 0.35, fim5 - 0.25)       # percebe o que disse (troca seca de expressão)
        dard = seg(ta, fim5 + 0.15, fim5 + 0.6)          # olhar para os lados (V07)
        look_x = 0 if dard == 0 else (-1 if dard < 0.5 else 1) * (1 if dard < 1 else 0)
        cin = ta >= f6.t0
        pose = {'face': -0.1, 'legs': False, 'boca': boca_de(falas, t), 'blink': piscada(ta, [1.6, 3.2]),
                'lid': 0.3 if not perc or cin else 0.0, 'brow': (0.035, -0.02) if (not perc or cin) else (-0.07, -0.05),
                'look': (look_x, 0)}
        if cin:
            pose['lid'] = 0.35; pose['brow_r'] = (-0.03, -0.06); pose['look'] = (0.4, 0)
        if ta < f5.t0 + 1.4:
            pose['mao_d'] = ((0.85, 1.0 - 0.15 * back(seg(ta, f5.t0, f5.t0 + 0.3))), 1, 'aberta')
        CLOVIS.desenhar(d, 1920, 870, 600, pose)
        z = 1.0 + 0.12 * in_out(t / pl['dur'])            # push-in lento (CH-C push-in)
        return camera(img, z, 1920, 900)

    if n == 'p5':
        sala(img, 1.7, 1920 - 2890 * 1.7, 560 - 590 * 1.7)
        d = ImageDraw.Draw(img)
        d1 = seg(ta, 0.45, 0.55); d2 = seg(ta, 0.9, 1.0); sob = seg(ta, 1.3, 1.36)
        DUDU.desenhar(d, 1380, 1120, 560, {'legs': False, 'face': 0.05 + 0.2 * d1, 'lid': 0.4, 'look': (d1, 0), 'boca': 'B01',
                                           'brow': (0.0, 0.0), 'brow_r': (-0.06 * sob, -0.08 * sob)})
        TIQUINHO.desenhar(d, 2480, 1140, 540, {'legs': False, 'face': -0.05 - 0.2 * d2, 'lid': 0.4, 'look': (-d2, 0), 'boca': 'B09',
                                               'blink': piscada(ta, [1.55])})
        return camera(img, 1.0 + 0.012 * in_out(t / pl['dur']))

    if n == 'p6':
        img.paste(FUNDO_CONF)
        d = ImageDraw.Draw(img)
        f7, f8 = falas
        mentira = f7.pal[-1][0]
        dedo = seg(ta, mentira - 0.25, mentira - 0.1) * (1 - seg(ta, mentira + 0.9, mentira + 1.05))
        final = ta > f8.fim + 0.05
        pose = {'face': 0.15, 'legs': False, 'boca': 'B08' if final else boca_de(falas, t, 'B01'), 'lid': 0.3,
                'brow': (0.04, -0.02), 'blink': piscada(ta, [2.2, 6.0, 9.0]), 'look': (0, 0)}
        if dedo > 0:
            pose['mao_d'] = ((0.78, 0.55 + 0.5 * (1 - back(dedo))), 1, 'aponta')
        if final:
            pose['lid'] = 0.4; pose['brow_r'] = (-0.03, -0.07); pose['look'] = (0.3, 0)
        CLOVIS.desenhar(d, 1920, 760, 820, pose)
        z = 1.04 - 0.04 * in_out(t / pl['dur'])
        return camera(img, z, 1920, 1080 + 40 * in_out(t / pl['dur']))

FUNDO_CONF = None

def trabalho(args):
    global FUNDO_CONF
    i, fi, pl, t = args
    if pl['nome'] == 'p6' and FUNDO_CONF is None:
        FUNDO_CONF = confessionario(Image.new('RGB', (W, H)))
    quadro(pl, t).save(os.path.join(SAIDA, f'{fi:05d}.png'), compress_level=1)
    return fi

if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    so = sys.argv[1] if len(sys.argv) > 1 else None
    jobs, fi, linha = [], 0, []
    for pl in PLANOS:
        n = round(pl['dur'] * FPS)
        linha.append({'plano': pl['nome'], 'inicio': fi / FPS, 'quadros': n, 'falas': pl['falas']})
        for k in range(n):
            if so is None or so == pl['nome']:
                jobs.append((0, fi, pl, k / FPS))
            fi += 1
    json.dump(linha, open(os.path.join(AQUI, '..', 'audio', 'linha_do_tempo.json'), 'w'), indent=1)
    print('quadros totais', fi, '=', round(fi / FPS, 2), 's; renderizando', len(jobs))
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(trabalho, jobs, chunksize=4)):
            if k % 100 == 0: print(k, flush=True)
