"""Cenários 2D chapados (estilo CH-: traço castanho fino, cores menos saturadas que os personagens,
leve degradê em céu e parede, perspectiva frontal). Desenhados em 2x e reduzidos.
Cada função devolve PIL RGB (fundo) e, quando há, uma camada de frente RGBA (fg)."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

K = 2                                  # escala de desenho
OL = (58, 40, 30)                      # traço do cenário: castanho escuro, nunca preto
LW = 2 * K
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FI = '/usr/share/fonts/truetype/crosextra/Caladea-BoldItalic.ttf'
AQUI = os.path.dirname(os.path.abspath(__file__))
ARTE = os.path.join(AQUI, '..', 'arte')

def fonte(p, s): return ImageFont.truetype(p, int(s * K))
def tela(w=1920, h=1080, cor=(0, 0, 0)): return Image.new('RGB', (w * K, h * K), cor)
def camada(w=1920, h=1080): return Image.new('RGBA', (w * K, h * K), (0, 0, 0, 0))
def reduz(im, w=1920, h=1080): return im.resize((w, h), Image.LANCZOS)
def S(v): return v * K
def B(b): return [x * K for x in b]
def PP(pts): return [(x * K, y * K) for x, y in pts]

def grad(im, box, c1, c2, horiz=False):
    x0, y0, x1, y1 = [int(v * K) for v in box]
    n = (x1 - x0) if horiz else (y1 - y0)
    d = ImageDraw.Draw(im)
    for i in range(max(1, n)):
        t = i / max(1, n - 1)
        c = tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
        if horiz: d.line([(x0 + i, y0), (x0 + i, y1)], fill=c)
        else: d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)

def ret(d, b, fill, w=LW, ol=OL, r=0):
    if r: d.rounded_rectangle(B(b), radius=S(r), fill=fill, outline=ol, width=w)
    else: d.rectangle(B(b), fill=fill, outline=ol, width=w)
def poli(d, pts, fill, w=LW, ol=OL):
    d.polygon(PP(pts), fill=fill)
    if w: d.line(PP(pts) + [PP(pts)[0]], fill=ol, width=w, joint='curve')
def elip(d, b, fill, w=LW, ol=OL): d.ellipse(B(b), fill=fill, outline=ol if w else None, width=w)
def linha(d, pts, cor=OL, w=LW): d.line(PP(pts), fill=cor, width=w, joint='curve')
def texto(d, xy, s, f, cor, anc='mm', **k): d.text((xy[0] * K, xy[1] * K), s, font=f, fill=cor, anchor=anc, **k)

# ------------------------------------------------------------------ texturas desenhadas (CH 09-C: padrões em traço, nunca foto)
def tom(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def veios(d, box, cor, n=7, seed=0, amp=6):
    """Veio de madeira: linhas onduladas finas, um tom abaixo da madeira."""
    x0, y0, x1, y1 = box; rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5 + rnd.uniform(-0.3, 0.3)) / n; f = rnd.uniform(0.012, 0.03); ph = rnd.uniform(0, 6)
        pts = [(x + amp * math.sin(y * f + ph) + amp * 0.4 * math.sin(y * f * 3.1), y) for y in range(int(y0), int(y1), 6)]
        if len(pts) > 1: linha(d, pts, cor, w=max(1, K // 2 + 1))
        if rnd.random() < 0.5:                                               # nó da madeira
            yn = rnd.uniform(y0 + 20, y1 - 20); elip(d, (x - 5, yn - 10, x + 5, yn + 10), None, w=K, ol=cor)
def papel_parede(d, box, cor, passo=90):
    """Papel de parede com arabescos (losangos e flor de lis estilizada), como na mansão da série."""
    x0, y0, x1, y1 = box
    for j, y in enumerate(range(int(y0) - passo, int(y1) + passo, passo)):
        for x in range(int(x0) - passo, int(x1) + passo, passo):
            cx = x + (passo / 2 if j % 2 else 0); cy = y
            linha(d, [(cx, cy - passo * 0.5), (cx + passo * 0.5, cy), (cx, cy + passo * 0.5), (cx - passo * 0.5, cy), (cx, cy - passo * 0.5)], cor, w=K)
            poli(d, [(cx, cy - 16), (cx + 7, cy - 2), (cx, cy + 4), (cx - 7, cy - 2)], cor, w=0)
            elip(d, (cx - 14, cy + 2, cx - 6, cy + 10), cor, w=0); elip(d, (cx + 6, cy + 2, cx + 14, cy + 10), cor, w=0)
def piso(d, W, y0, y1, cx, cor, n=9, ladrilho=True, abre=1.6):
    """Piso em perspectiva: juntas horizontais que se afastam perto da câmera e juntas que fogem para o centro."""
    for i in range(1, n + 1):
        y = y0 + (y1 - y0) * (i / n) ** abre
        linha(d, [(-10, y), (W + 10, y)], cor, w=K)
    if ladrilho:
        for x in range(-W, 2 * W, 160):
            linha(d, [(cx + (x - cx) * 0.55, y0), (x, y1)], cor, w=K)
def ruido(im, forca=6, seed=0, escala=3):
    """Granulado finíssimo de pintura (variação de 2–3% no tom), só em paredes grandes e pisos."""
    import numpy as np
    w, h = im.size; r = np.random.default_rng(seed).normal(0, forca, (h // escala + 1, w // escala + 1))
    r = np.asarray(Image.fromarray(r.astype(np.float32)).resize((w, h), Image.BILINEAR))
    a = np.asarray(im).astype(np.float32); a += r[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def brilho(im, centro, raio, cor, forca=0.6):
    """Halo aditivo (lâmpada, refletor)."""
    w, h = im.size
    g = Image.new('RGB', (w, h), (0, 0, 0)); dg = ImageDraw.Draw(g)
    x, y = centro[0] * K, centro[1] * K; r = raio * K
    dg.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(c * forca) for c in cor))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.45))
    from PIL import ImageChops
    return ImageChops.add(im, g)

def raios(im, origem, alvos, cor, forca=0.35, blur=40):
    """Feixes de luz (god rays) aditivos, saindo de 'origem' para cada par de pontos em 'alvos'."""
    from PIL import ImageChops
    g = Image.new('RGB', im.size, (0, 0, 0)); dg = ImageDraw.Draw(g)
    for a, b in alvos:
        dg.polygon(PP([origem, a, b]), fill=tuple(int(c * forca) for c in cor))
    return ImageChops.add(im, g.filter(ImageFilter.GaussianBlur(blur * K)))

def png(n): return Image.open(os.path.join(ARTE, n + '.png')).convert('RGBA')

# ------------------------------------------------------------------ 0. estádio à noite (CH-CEN-01 variação)
def estadio():
    im = tela(); grad(im, (0, 0, 1920, 760), (14, 18, 52), (78, 52, 112))
    d = ImageDraw.Draw(im); random.seed(3)
    for _ in range(90):
        x, y = random.uniform(0, 1920), random.uniform(0, 420); r = random.choice((1, 1, 1.5, 2))
        elip(d, (x - r, y - r, x + r, y + r), (235, 232, 210), w=0)
    # cidade ao longe
    for i in range(40):
        x = i * 50 + random.uniform(-10, 10); hh = random.uniform(40, 130)
        ret(d, (x, 760 - hh, x + 46, 760), (38, 34, 70), w=0)
        for _ in range(4):
            wx, wy = x + random.uniform(6, 36), 760 - random.uniform(8, hh - 8)
            ret(d, (wx, wy, wx + 5, wy + 7), (230, 190, 90), w=0)
    # brilho das arquibancadas acima da tigela
    im = brilho(im, (960, 520), 620, (255, 210, 140), 0.55); d = ImageDraw.Draw(im)
    # tigela do estádio
    poli(d, [(180, 760), (260, 470), (1660, 470), (1740, 760)], (70, 74, 104))
    poli(d, [(260, 470), (1660, 470), (1640, 430), (280, 430)], (180, 186, 205))           # cobertura
    for i in range(24):                                                                    # arcos
        x = 290 + i * 57
        d.rounded_rectangle(B((x, 560, x + 34, 700)), radius=S(16), fill=(255, 214, 120), outline=OL, width=LW)
    for i in range(30):
        x = 230 + i * 50
        linha(d, [(x, 470), (x - 20 + i * 1.4, 760)], (52, 56, 84), w=K)
    ret(d, (180, 740, 1740, 790), (48, 50, 72))
    # faixas azul e grená na fachada
    for i in range(14):
        x = 300 + i * 95
        ret(d, (x, 485, x + 46, 545), (150, 40, 70) if i % 2 else (50, 66, 140), w=K)
    # torres de refletor
    for x in (330, 1590):
        linha(d, [(x, 760), (x, 250)], (90, 92, 110), w=S(5))
        ret(d, (x - 70, 210, x + 70, 262), (200, 200, 210))
        for k in range(4):
            elip(d, (x - 62 + k * 34, 218, x - 34 + k * 34, 254), (255, 250, 220), w=K)
        im = brilho(im, (x, 236), 170, (255, 245, 200), 0.75); d = ImageDraw.Draw(im)
    # placar gigante sobre a cobertura
    ret(d, (700, 250, 1220, 410), (22, 20, 26), r=6)
    ret(d, (712, 262, 1208, 398), (12, 10, 14), w=K, r=4)
    texto(d, (960, 304), 'BARÇA  1  ×  3  REAL MADRID', fonte(FB, 42), (255, 200, 60))
    texto(d, (960, 362), 'FIM DE JOGO', fonte(FX, 28), (230, 90, 60))
    linha(d, [(800, 410), (800, 432)], (90, 90, 100), w=S(4)); linha(d, [(1120, 410), (1120, 432)], (90, 90, 100), w=S(4))
    im = brilho(im, (960, 330), 260, (255, 170, 60), 0.25); d = ImageDraw.Draw(im)
    # praça e palmeiras
    grad(im, (0, 790, 1920, 1080), (40, 36, 60), (22, 20, 34)); d = ImageDraw.Draw(im)
    for x in (90, 1830, 620, 1300):
        linha(d, [(x, 1080), (x + 12, 830)], (40, 30, 40), w=S(9))
        for a in range(7):
            ang = math.radians(-160 + a * 25)
            linha(d, [(x + 12, 830), (x + 12 + 110 * math.cos(ang), 830 + 60 * math.sin(ang) + 40)], (30, 46, 40), w=S(8))
    return reduz(im)

# ------------------------------------------------------------------ 1. túnel dos vestiários (perspectiva frontal)
TUNEL_CARTAZ = (190, 300, 520, 610)          # posição do cartaz (coordenadas 1080p), para o inserto
def tunel():
    im = tela(cor=(96, 100, 112)); d = ImageDraw.Draw(im)
    cx, cy = 960, 470; fx0, fy0, fx1, fy1 = 760, 300, 1160, 640              # parede do fundo (saída)
    grad(im, (0, 0, 1920, 1080), (112, 116, 128), (84, 88, 100)); d = ImageDraw.Draw(im)
    poli(d, [(0, 0), (fx0, fy0), (fx0, fy1), (0, 1080)], (124, 128, 140))                # parede esquerda
    poli(d, [(1920, 0), (fx1, fy0), (fx1, fy1), (1920, 1080)], (116, 120, 133))          # direita
    poli(d, [(0, 0), (1920, 0), (fx1, fy0), (fx0, fy0)], (70, 72, 82))                   # teto
    poli(d, [(0, 1080), (1920, 1080), (fx1, fy1), (fx0, fy1)], (52, 78, 66))             # piso emborrachado
    for xa in (-400, 300, 960, 1620, 2320):
        linha(d, [(xa, 1080), (cx + (xa - cx) * 0.21, fy1)], (64, 92, 78), w=S(3))
    for i in range(1, 9):                                                    # juntas do piso emborrachado
        f = (i / 9) ** 1.7; y = fy1 + (1080 - fy1) * f; hw = 200 + (960 - 200) * f
        linha(d, [(cx - hw - 40 * f, y), (cx + hw + 40 * f, y)], (60, 88, 74), w=K)
    for i in range(1, 7):                                                    # placas de concreto nas paredes
        f = i / 7; xl = fx0 * (1 - (1 - f) ** 1.6)
        linha(d, [(xl, fy0 * (xl / fx0)), (xl, 1080 - (1080 - fy1) * (xl / fx0))], (112, 116, 128), w=K)
        xr = 1920 - (1920 - fx1) * (1 - (1 - f) ** 1.6)
        linha(d, [(xr, fy0 * ((1920 - xr) / (1920 - fx1))), (xr, 1080 - (1080 - fy1) * ((1920 - xr) / (1920 - fx1)))], (104, 108, 121), w=K)
    for k in (0.3, 0.62):
        linha(d, [(0, 1080 * k), (fx0, fy0 + (fy1 - fy0) * k)], (112, 116, 128), w=K)
        linha(d, [(1920, 1080 * k), (fx1, fy0 + (fy1 - fy0) * k)], (104, 108, 121), w=K)
    for i in range(1, 6):                                                    # painéis do teto
        f = (i / 6) ** 1.5; y = fy0 * (1 - f); hw = 200 + 760 * f
        linha(d, [(cx - hw, y), (cx + hw, y)], (62, 64, 74), w=K)
    # faixa azul e grená nas paredes
    poli(d, [(0, 640), (fx0, 560), (fx0, 590), (0, 720)], (60, 70, 140), w=K)
    poli(d, [(0, 720), (fx0, 590), (fx0, 615), (0, 790)], (150, 40, 72), w=K)
    poli(d, [(1920, 640), (fx1, 560), (fx1, 590), (1920, 720)], (60, 70, 140), w=K)
    poli(d, [(1920, 720), (fx1, 590), (fx1, 615), (1920, 790)], (150, 40, 72), w=K)
    # saída para o campo, estourada de luz
    grad(im, (fx0, fy0, fx1, fy1), (236, 240, 220), (180, 214, 170)); d = ImageDraw.Draw(im)
    ret(d, (fx0, fy0, fx1, fy1), None, w=S(3))
    im = brilho(im, (cx, 500), 330, (255, 250, 220), 0.6); d = ImageDraw.Draw(im)
    im = raios(im, (960, 470), [((0, 1080), (420, 1080)), ((1500, 1080), (1920, 1080)), ((700, 1080), (1150, 1080))], (255, 250, 215), 0.22, 30)
    d = ImageDraw.Draw(im)
    # lâmpadas no teto
    for t in (0.25, 0.55, 0.8):
        y = fy0 * t; hw = 360 * (1 - t) + 70
        ret(d, (cx - hw * 0.35, y - 10 * (1 - t) - 4, cx + hw * 0.35, y + 6), (250, 248, 232), w=K)
        im = brilho(im, (cx, y), 140 * (1 - t) + 50, (255, 252, 230), 0.35); d = ImageDraw.Draw(im)
    # cartaz (piada CH-PIADA-09)
    x0, y0, x1, y1 = TUNEL_CARTAZ
    poli(d, [(x0, y0), (x1, y0 + 26), (x1, y1 - 26), (x0, y1)], (246, 242, 230), w=S(3))
    texto(d, (355, 360), 'DIAS SEM', fonte(FB, 30), (40, 40, 60))
    texto(d, (355, 398), 'PERDER PRO', fonte(FB, 30), (40, 40, 60))
    texto(d, (355, 436), 'REAL', fonte(FB, 34), (150, 30, 60))
    texto(d, (300, 520), '12', fonte(FB, 84), (40, 40, 60))
    linha(d, [(250, 555), (352, 486)], (210, 30, 30), w=S(8))
    texto(d, (430, 525), '0', fonte(FI, 96), (210, 30, 30))
    # extintor e porta lateral à direita
    poli(d, [(1500, 180), (1680, 120), (1680, 860), (1500, 780)], (150, 112, 82), w=S(3))
    veios(d, (1515, 190, 1665, 800), (134, 98, 70), n=5, seed=3, amp=3)
    elip(d, (1640, 480, 1656, 500), (210, 180, 90))
    ret(d, (1380, 640, 1418, 760), (200, 40, 40), r=10)
    return reduz(ruido(im, 3, 1))

# ------------------------------------------------------------------ 2. vestiário
def vestiario():
    W = 2400
    im = tela(W, 1080, cor=(140, 96, 60)); d = ImageDraw.Draw(im)
    grad(im, (0, 0, W, 300), (226, 232, 236), (206, 214, 220)); d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        linha(d, [(x, 0), (x, 300)], (190, 198, 206), w=K)
    for y in range(0, 300, 60):
        linha(d, [(0, y), (W, y)], (190, 198, 206), w=K)
    ret(d, (-10, 290, W + 10, 312), (110, 70, 44))
    nums = ['3', '5', '8', '10', '11', '14', '18', '20', '22', '23', '24']
    for i in range(11):                                                          # armários de madeira
        x = 40 + i * 214
        ret(d, (x, 312, x + 200, 860), (164, 112, 70), w=S(3))
        veios(d, (x + 8, 356, x + 192, 856), (150, 101, 62), n=6, seed=i, amp=4)
        ret(d, (x + 12, 324, x + 188, 352), (140, 92, 56), w=K)
        texto(d, (x + 100, 339), nums[i], fonte(FX, 20), (250, 230, 190))
        linha(d, [(x + 30, 400), (x + 170, 400)], (110, 76, 48), w=S(4))
        # camisa listrada pendurada
        sx = x + 100
        poli(d, [(sx - 52, 420), (sx - 20, 404), (sx + 20, 404), (sx + 52, 420), (sx + 70, 470), (sx + 46, 482),
                 (sx + 42, 600), (sx - 42, 600), (sx - 46, 482), (sx - 70, 470)], (150, 40, 70))
        for k in range(-3, 4, 2):
            poli(d, [(sx + k * 12 - 6, 412), (sx + k * 12 + 6, 412), (sx + k * 12 + 6, 598), (sx + k * 12 - 6, 598)], (52, 64, 136), w=0)
        poli(d, [(sx - 52, 420), (sx - 20, 404), (sx + 20, 404), (sx + 52, 420), (sx + 70, 470), (sx + 46, 482),
                 (sx + 42, 600), (sx - 42, 600), (sx - 46, 482), (sx - 70, 470)], None)
        poli(d, [(sx - 20, 404), (sx, 424), (sx + 20, 404)], (40, 44, 90), w=K)
        ret(d, (x + 40, 640, x + 160, 700), (150, 100, 62), w=K)              # bolsa
        for k in range(5):
            linha(d, [(x + 20, 720 + k * 24), (x + 180, 720 + k * 24)], (146, 98, 60), w=K)
    grad(im, (0, 860, W, 1080), (176, 184, 194), (150, 160, 172)); d = ImageDraw.Draw(im)
    for x in range(-600, W + 600, 90):
        linha(d, [(x, 1080), (W / 2 + (x - W / 2) * 0.8, 860)], (160, 168, 178), w=K)
    for i in range(1, 7):
        y = 860 + 220 * (i / 7) ** 1.5; linha(d, [(0, y), (W, y)], (160, 168, 178), w=K)
    ret(d, (0, 852, W, 870), (120, 80, 50))
    # banco comprido
    ret(d, (120, 880, W - 120, 912), (180, 128, 80), w=S(3), r=4)
    for x in range(260, W - 200, 520):
        ret(d, (x, 912, x + 26, 1000), (130, 90, 56))
    # toalhas e chuteiras no banco
    ret(d, (700, 862, 820, 884), (236, 236, 236), r=6)
    elip(d, (1500, 856, 1560, 884), (30, 30, 34)); elip(d, (1566, 858, 1626, 884), (30, 30, 34))
    im = raios(im, (1200, -400), [((300, 1080), (700, 1080)), ((1500, 1080), (1900, 1080))], (230, 240, 255), 0.15, 30)
    d = ImageDraw.Draw(im)
    for x in (300, 900, 1500, 2100):                                             # luminárias
        ret(d, (x - 90, 10, x + 90, 26), (250, 252, 255), w=K)
        im = brilho(im, (x, 30), 160, (230, 240, 255), 0.25); d = ImageDraw.Draw(im)
    return reduz(ruido(im, 3, 2), W, 1080)

# ------------------------------------------------------------------ 3. casa de luxo à noite (sala) + sofá na frente
def casa():
    W = 2200
    im = tela(W, 1080); d = ImageDraw.Draw(im)
    grad(im, (0, 0, W, 1080), (62, 50, 58), (44, 36, 44)); d = ImageDraw.Draw(im)
    for x in range(0, W, 110): linha(d, [(x, 0), (x, 760)], (54, 43, 51), w=K)          # ripas da parede
    # parede de vidro com mar à noite
    gx0, gx1, gy0, gy1 = 520, 1880, 90, 760
    grad(im, (gx0, gy0, gx1, 470), (24, 30, 70), (70, 66, 120)); d = ImageDraw.Draw(im)
    grad(im, (gx0, 470, gx1, gy1), (34, 52, 96), (16, 24, 52)); d = ImageDraw.Draw(im)
    elip(d, (1540, 150, 1620, 230), (250, 244, 214), w=0)
    im = brilho(im, (1580, 190), 120, (240, 236, 210), 0.35); d = ImageDraw.Draw(im)
    random.seed(5)
    for _ in range(60):
        x = random.uniform(gx0, gx1); y = random.uniform(gy0, 420)
        elip(d, (x - 1.5, y - 1.5, x + 1.5, y + 1.5), (220, 220, 240), w=0)
    for i in range(30):                                                        # orla iluminada ao longe
        x = gx0 + i * 46; hh = random.uniform(10, 50)
        ret(d, (x, 470 - hh, x + 40, 470), (40, 40, 80), w=0)
        elip(d, (x + 18, 466 - hh * 0.5, x + 24, 472 - hh * 0.5), (250, 210, 120), w=0)
    for k in range(8):                                                         # reflexo da lua
        y = 500 + k * 26
        ret(d, (1560 - 40 + k * 3, y, 1600 + 40 - k * 3, y + 6), (200, 200, 220), w=0)
    for x in range(gx0, gx1 + 1, 340):                                         # caixilhos
        ret(d, (x - 8, gy0, x + 8, gy1), (210, 206, 200), w=K)
    ret(d, (gx0 - 8, gy0 - 12, gx1 + 8, gy0 + 4), (210, 206, 200), w=K)
    # parede esquerda com o quadro gigante do próprio Neymar (piada)
    ret(d, (60, 120, 470, 560), (176, 140, 60), w=S(3))
    ret(d, (82, 142, 448, 538), (240, 214, 120), w=K)
    q2 = png('ney_casual_expr_01'); q2 = q2.resize((int(366 * K), int(366 * K * q2.height / q2.width)), Image.LANCZOS)
    quadro = Image.new('RGBA', (int(366 * K), int(396 * K)), (236, 210, 120, 255)); quadro.paste(q2, (0, int(40 * K)), q2)
    im.paste(quadro.convert('RGB'), (int(82 * K), int(142 * K)))
    ret(d, (82, 142, 448, 538), None, w=K)
    texto(d, (265, 580), 'O CARA DA CAPA', fonte(FX, 22), (232, 196, 90))
    # TV e console à direita
    ret(d, (1920, 300, 2160, 560), (20, 20, 24), r=6)
    grad(im, (1932, 312, 2148, 548), (60, 30, 110), (20, 80, 140)); d = ImageDraw.Draw(im)
    texto(d, (2040, 430), 'PLAYER 1  vs  PLAYER 2', fonte(FX, 16), (255, 255, 255))
    ret(d, (1900, 640, 2180, 700), (60, 44, 40))
    im = brilho(im, (2040, 430), 220, (120, 90, 220), 0.35); d = ImageDraw.Draw(im)
    # piso de mármore e luminária quente
    grad(im, (0, 760, W, 1080), (196, 178, 160), (150, 132, 118)); d = ImageDraw.Draw(im)
    linha(d, [(0, 760), (W, 760)], OL, w=S(3))
    piso(d, W, 760, 1080, W / 2, (180, 164, 148), n=6)
    rnd = random.Random(21)
    for _ in range(14):                                                    # veios do mármore
        x = rnd.uniform(0, W); y = rnd.uniform(780, 1060); pts = [(x, y)]
        for _ in range(6): x += rnd.uniform(20, 60); y += rnd.uniform(-14, 14); pts.append((x, y))
        linha(d, pts, (172, 154, 140), w=K)
    linha(d, [(380, 760), (380, 300)], (200, 170, 90), w=S(4))
    poli(d, [(320, 300), (440, 300), (420, 230), (340, 230)], (250, 236, 200))
    im = brilho(im, (380, 280), 220, (255, 200, 120), 0.45)
    bg = reduz(im, W, 1080)
    # sofá (camada da frente): encosto branco enorme
    fg = camada(W, 1080); d = ImageDraw.Draw(fg)
    ret(d, (160, 820, 2040, 1100), (238, 234, 226), w=S(4), r=40)
    for x in (640, 1100, 1560):
        linha(d, [(x, 836), (x, 1080)], (210, 204, 196), w=S(3))
    ret(d, (120, 760, 300, 1100), (232, 228, 220), w=S(4), r=50)
    ret(d, (1900, 760, 2080, 1100), (232, 228, 220), w=S(4), r=50)
    ret(d, (1180, 790, 1330, 870), (60, 100, 160), w=S(3), r=22)             # almofada azul
    fg = fg.resize((W, 1080), Image.LANCZOS)
    return bg, fg

# ------------------------------------------------------------------ 4. confessionário (CH-CEN-09)
def confessionario():
    im = tela(); d = ImageDraw.Draw(im)
    grad(im, (0, 0, 1920, 1080), (238, 230, 206), (220, 210, 184)); d = ImageDraw.Draw(im)
    papel_parede(d, (0, 104, 1920, 820), (226, 214, 186), 96)                   # papel de parede (mansão, 09-C)
    ret(d, (-10, 820, 1930, 1090), (150, 104, 66), w=S(3))                       # lambri de madeira
    ret(d, (-10, 808, 1930, 826), (122, 84, 52), w=K)
    for x in range(40, 1920, 240):
        ret(d, (x, 850, x + 200, 1060), (160, 112, 72), w=K); veios(d, (x + 6, 854, x + 194, 1056), (146, 100, 63), n=4, seed=x, amp=3)
    ret(d, (-10, 70, 1930, 104), (122, 84, 52))                                  # viga
    d.rounded_rectangle(B((1220, 180, 1560, 1100)), radius=S(170), fill=(92, 60, 42), outline=OL, width=S(3))
    d.rounded_rectangle(B((1250, 210, 1530, 1100)), radius=S(140), fill=(60, 38, 28), outline=OL, width=K)
    veios(d, (1262, 300, 1518, 1080), (70, 46, 34), n=6, seed=8, amp=5)
    # abajur branco com halo
    ret(d, (220, 740, 420, 1100), (120, 86, 60))
    linha(d, [(320, 740), (320, 520)], (60, 50, 40), w=S(4))
    poli(d, [(230, 520), (410, 520), (380, 400), (260, 400)], (250, 250, 246))
    im = brilho(im, (320, 470), 300, (255, 230, 170), 0.35); d = ImageDraw.Draw(im)
    im = raios(im, (-300, -200), [((500, 1080), (1150, 1080)), ((1350, 1080), (1700, 1080))], (255, 236, 190), 0.22, 30)
    d = ImageDraw.Draw(im)
    # malas e bola na estante
    ret(d, (1640, 640, 1900, 760), (150, 40, 70), r=10); ret(d, (1660, 560, 1880, 640), (52, 64, 136), r=10)
    elip(d, (1720, 470, 1810, 560), (250, 250, 250))
    poli(d, [(1755, 495), (1775, 495), (1782, 515), (1765, 528), (1748, 515)], (40, 40, 44), w=K)
    texto(d, (380, 300), '★', fonte(FB, 60), (200, 160, 60))
    return reduz(ruido(im, 3, 4))

# ------------------------------------------------------------------ 5. campo de treino (largo, para travelling)
def treino():
    W = 3000
    im = tela(W, 1080); d = ImageDraw.Draw(im)
    grad(im, (0, 0, W, 560), (120, 182, 232), (214, 232, 240)); d = ImageDraw.Draw(im)
    random.seed(9)
    for _ in range(8):                                                       # nuvens
        x, y = random.uniform(0, W), random.uniform(60, 240)
        for k in range(4):
            elip(d, (x + k * 50 - 60, y - 30 + (k % 2) * 16, x + k * 50 + 40, y + 34), (250, 252, 255), w=0)
    for i in range(60):                                                      # árvores
        x = i * 52 + random.uniform(-10, 10); r = random.uniform(48, 80)
        cf = (58 + random.randint(0, 20), 110 + random.randint(0, 20), 62)
        elip(d, (x - r, 430 - r * 1.2, x + r, 560), cf, w=K)
        elip(d, (x - r * 0.55, 430 - r * 0.95, x + r * 0.1, 430 - r * 0.35), tom(cf, 1.18), w=0)     # luz na copa
    ret(d, (-10, 470, W + 10, 600), None, w=0)
    for x in range(0, W, 80):                                                # alambrado verde
        linha(d, [(x, 380), (x, 600)], (60, 90, 70), w=S(3))
    for y in range(390, 600, 26):
        linha(d, [(0, y), (W, y)], (80, 120, 92), w=K)
    # placa do CT
    ret(d, (1200, 420, 1800, 500), (40, 60, 130), w=S(3))
    texto(d, (1500, 460), 'CENTRO DE TREINAMENTO', fonte(FB, 32), (250, 240, 200))
    # gramado com faixas
    for k in range(12):
        y0 = 600 + k * 40
        ret(d, (-10, y0, W + 10, y0 + 40), (92, 160, 72) if k % 2 else (104, 172, 80), w=0)
    rnd = random.Random(31)
    for _ in range(900):                                                     # tufos de grama desenhados
        x = rnd.uniform(0, W); y = rnd.uniform(612, 1076); s_ = 3 + (y - 600) / 60
        c = (82, 146, 62) if rnd.random() < 0.6 else (118, 184, 92)
        linha(d, [(x - s_, y), (x, y - s_ * 1.6), (x + s_, y)], c, w=K)
    linha(d, [(0, 600), (W, 600)], OL, w=S(2))
    linha(d, [(0, 990), (W, 990)], (240, 244, 236), w=S(5))
    # gol pequeno e cones
    ret(d, (2300, 520, 2560, 640), None, w=S(5), ol=(244, 244, 244))
    for x in range(2310, 2560, 22): linha(d, [(x, 524), (x, 636)], (220, 220, 220), w=K)
    for x in (300, 520, 740, 960, 1680, 1900, 2120):
        poli(d, [(x - 22, 730), (x + 22, 730), (x + 6, 680), (x - 6, 680)], (245, 120, 40))
        ret(d, (x - 30, 728, x + 30, 738), (230, 100, 30), w=K)
    for x in (600, 1400, 2700):
        elip(d, (x, 760, x + 34, 794), (250, 250, 250))
    return reduz(im, W, 1080)

# ------------------------------------------------------------------ 6. Paris pela janela / rua ao entardecer (faixa larga)
def paris(W=4800, H=1080):
    im = tela(W, H); d = ImageDraw.Draw(im)
    grad(im, (0, 0, W, 700), (250, 170, 110), (180, 110, 160)); d = ImageDraw.Draw(im)
    grad(im, (0, 0, W, 300), (110, 80, 150), (220, 140, 130)); d = ImageDraw.Draw(im)
    # torre Eiffel
    def eiffel(x, base, h):
        poli(d, [(x - h * 0.28, base), (x - h * 0.05, base - h * 0.62), (x, base - h), (x + h * 0.05, base - h * 0.62), (x + h * 0.28, base),
                 (x + h * 0.14, base), (x, base - h * 0.3), (x - h * 0.14, base)], (90, 70, 96))
        for f in (0.3, 0.62):
            ret(d, (x - h * 0.28 * (1 - f) - 14, base - h * f - 8, x + h * 0.28 * (1 - f) + 14, base - h * f + 6), (90, 70, 96), w=K)
        elip(d, (x - 6, base - h - 14, x + 6, base - h - 2), (255, 230, 150), w=0)
    eiffel(1500, 640, 520); eiffel(3900, 640, 520)
    im = brilho(im, (1500, 140), 80, (255, 220, 160), 0.4); d = ImageDraw.Draw(im)
    random.seed(11)
    x = 0
    while x < W:                                                       # prédios Haussmann
        w = random.uniform(220, 340); h = random.uniform(330, 430)
        y0 = H - 150 - h
        ret(d, (x, y0, x + w, H - 150), (236, 222, 196), w=S(2))
        poli(d, [(x - 6, y0), (x + w + 6, y0), (x + w - 20, y0 - 70), (x + 20, y0 - 70)], (110, 120, 150))
        for wy in range(int(y0 + 40), int(H - 190), 70):
            for wx in range(int(x + 24), int(x + w - 40), 52):
                acesa = random.random() < 0.45
                ret(d, (wx, wy, wx + 26, wy + 40), (255, 212, 120) if acesa else (120, 132, 160), w=K)
                ret(d, (wx - 4, wy + 40, wx + 30, wy + 46), (60, 50, 50), w=0)
        x += w + random.uniform(0, 8)
    ret(d, (-10, H - 150, W + 10, H), (80, 74, 90), w=S(2))
    for i, y in enumerate(range(H - 140, H, 22)):                           # paralelepípedos
        linha(d, [(0, y), (W, y)], (70, 64, 80), w=K)
        for x in range(-40 + (i % 2) * 22, W, 44): linha(d, [(x, y), (x, y + 22)], (70, 64, 80), w=K)
    for xx in range(0, W, 280):                                        # postes
        linha(d, [(xx, H - 150), (xx, H - 520)], (40, 36, 44), w=S(5))
        elip(d, (xx - 18, H - 560, xx + 18, H - 520), (255, 230, 160))
    for xx in range(0, W, 280):
        im = brilho(im, (xx, H - 540), 70, (255, 220, 150), 0.5)
    return reduz(im, W, H)

def carro_lateral():
    """Carro preto de lado (RGBA) e roda separada (para girar, V12)."""
    c = camada(900, 320); d = ImageDraw.Draw(c)
    poli(d, [(20, 230), (40, 170), (200, 150), (300, 70), (600, 66), (720, 150), (870, 170), (884, 232), (860, 262), (30, 262)], (26, 26, 32), w=S(3))
    poli(d, [(318, 86), (590, 84), (680, 152), (250, 152)], (90, 120, 150), w=S(2))
    linha(d, [(460, 84), (460, 152)], (26, 26, 32), w=S(5))
    ret(d, (840, 186, 880, 206), (255, 240, 180), w=K)
    c = c.resize((900, 320), Image.LANCZOS)
    r = camada(130, 130); dr = ImageDraw.Draw(r)
    elip(dr, (4, 4, 126, 126), (20, 20, 22), w=S(3)); elip(dr, (30, 30, 100, 100), (150, 150, 160), w=S(2))
    for a in range(5):
        ang = a * 2 * math.pi / 5
        linha(dr, [(65, 65), (65 + 32 * math.cos(ang), 65 + 32 * math.sin(ang))], (80, 80, 90), w=S(4))
    return c, r.resize((130, 130), Image.LANCZOS)

def carro_interior():
    """Camada da frente do interior do carro, com a janela vazada (o fundo de Paris passa por trás)."""
    fg = camada(); d = ImageDraw.Draw(fg)
    ret(d, (-10, -10, 1930, 1090), (32, 28, 34), w=0)
    d.rounded_rectangle(B((90, 110, 1250, 700)), radius=S(60), fill=(0, 0, 0, 0), outline=(20, 18, 22), width=S(6))
    ret(d, (90, 700, 1250, 760), (60, 52, 58))
    poli(d, [(1250, 80), (1930, 0), (1930, 1090), (1250, 1090)], (48, 40, 44))       # encosto do banco
    for y in (260, 520, 780):
        linha(d, [(1300, y), (1930, y - 60)], (36, 30, 34), w=S(3))
    ret(d, (90, 760, 1250, 1090), (44, 38, 42))
    ret(d, (160, 800, 560, 830), (170, 150, 120), w=K)                            # maçaneta
    fg = fg.resize((1920, 1080), Image.LANCZOS)
    return fg

# ------------------------------------------------------------------ 7. coletiva de apresentação + mesa na frente
def coletiva():
    im = tela(); d = ImageDraw.Draw(im)
    grad(im, (0, 0, 1920, 1080), (30, 40, 96), (18, 24, 60)); d = ImageDraw.Draw(im)
    for i in range(9):
        for j in range(6):
            x = 110 + i * 220 + (j % 2) * 110; y = 90 + j * 150
            poli(d, [(x - 34, y - 36), (x + 34, y - 36), (x + 34, y + 10), (x, y + 40), (x - 34, y + 10)], (200, 40, 54), w=K)
            poli(d, [(x - 8, y - 36), (x + 8, y - 36), (x + 8, y + 30), (x - 8, y + 30)], (240, 240, 240), w=0)
            texto(d, (x, y + 64), 'PARIS', fonte(FX, 14), (190, 200, 230))
    im = brilho(im, (960, 380), 700, (120, 140, 230), 0.25); d = ImageDraw.Draw(im)
    bg = reduz(im)
    fg = camada(); d = ImageDraw.Draw(fg)
    ret(d, (-20, 820, 1940, 1100), (236, 236, 240), w=S(3))
    ret(d, (-20, 870, 1940, 1100), (30, 40, 96), w=S(2))
    for x, a in ((780, -12), (900, 0), (1030, 10), (1140, 18)):
        ang = math.radians(a)
        linha(d, [(x, 822), (x + 140 * math.sin(ang), 822 - 140 * math.cos(ang))], (40, 40, 44), w=S(5))
        cx, cy = x + 150 * math.sin(ang), 822 - 150 * math.cos(ang)
        elip(d, (cx - 22, cy - 34, cx + 22, cy + 10), (60, 60, 66))
    ret(d, (840, 900, 1080, 960), (200, 40, 54), w=S(2))
    texto(d, (960, 930), 'NEYMAR JR', fonte(FB, 22), (250, 250, 250))
    fg = fg.resize((1920, 1080), Image.LANCZOS)
    return bg, fg

# ------------------------------------------------------------------ insertos (CH-C11 / CH-T08 / CH-C09)
def guardanapo():
    im = tela(cor=(200, 60, 50)); d = ImageDraw.Draw(im)
    for x in range(0, 1920, 120):                                    # toalha xadrez
        for y in range(0, 1080, 120):
            if (x // 120 + y // 120) % 2: ret(d, (x, y, x + 120, y + 120), (240, 210, 120), w=0)
    poli(d, [(520, 170), (1440, 130), (1480, 930), (480, 960)], (252, 250, 242), w=S(3))
    for k in range(8):
        linha(d, [(540, 200 + k * 100), (1450, 170 + k * 100)], (236, 232, 222), w=K)
    f = fonte(FI, 54)
    texto(d, (980, 300), 'Contrato', fonte(FI, 70), (40, 60, 150))
    texto(d, (980, 420), 'O clube contrata', f, (40, 60, 150))
    texto(d, (980, 500), 'o menino Lionel,', f, (40, 60, 150))
    texto(d, (980, 580), '13 anos.', f, (40, 60, 150))
    linha(d, [(640, 760), (900, 740)], (40, 60, 150), w=S(3)); texto(d, (770, 800), 'assinatura', fonte(FI, 30), (40, 60, 150))
    elip(d, (1180, 640, 1300, 740), None, w=S(5), ol=(180, 120, 60))                 # mancha de café
    # seta de comentário (CH-T08)
    linha(d, [(1460, 300), (1640, 200)], (250, 250, 250), w=S(6))
    poli(d, [(1460, 300), (1470, 262), (1496, 290)], (250, 250, 250), w=0)
    ret(d, (1500, 80, 1900, 200), (250, 250, 250), w=S(3), r=14)
    texto(d, (1700, 120), 'o contrato mais', fonte(FX, 30), (40, 40, 40))
    texto(d, (1700, 162), 'barato da história', fonte(FX, 30), (40, 40, 40))
    return reduz(im)

def tv_gameover():
    im = tela(cor=(30, 24, 30)); d = ImageDraw.Draw(im)
    ret(d, (180, 90, 1740, 990), (16, 16, 18), r=20)
    grad(im, (230, 140, 1690, 940), (40, 20, 90), (10, 60, 120)); d = ImageDraw.Draw(im)
    for k in range(0, 800, 8):
        linha(d, [(230, 140 + k), (1690, 140 + k)], (0, 0, 0), w=K)
    texto(d, (960, 420), 'GAME OVER', fonte(FB, 170), (255, 60, 80))
    texto(d, (960, 600), 'PLAYER 1 (LEO) VENCEU', fonte(FX, 56), (255, 230, 90))
    texto(d, (960, 700), 'NEYMAR  0  ×  7  LEO', fonte(FX, 48), (240, 240, 250))
    return reduz(brilho(im, (960, 520), 600, (120, 60, 200), 0.3))

def celular(fundo, msgs, nome):
    """POV do celular na mão (CH-C09): fundo desfocado + mão + tela com mensagens."""
    im = fundo.filter(ImageFilter.GaussianBlur(12)).resize((1920 * K, 1080 * K))
    d = ImageDraw.Draw(im)
    poli(d, [(700, 1100), (760, 820), (1180, 820), (1250, 1100)], (190, 130, 100), w=S(3))       # mão
    ret(d, (720, 120, 1200, 1000), (20, 20, 24), r=50, w=S(4))
    ret(d, (740, 150, 1180, 970), (236, 240, 246), r=36, w=0)
    ret(d, (740, 150, 1180, 260), (60, 70, 90), r=36, w=0); ret(d, (740, 220, 1180, 260), (60, 70, 90), w=0)
    texto(d, (960, 214), nome, fonte(FX, 32), (255, 255, 255))
    y = 300
    for m in msgs:
        linhas = m.split('\n'); hh = 26 + 46 * len(linhas)
        ret(d, (770, y, 1150, y + hh), (255, 255, 255), w=S(2), r=24)
        for i, l in enumerate(linhas):
            texto(d, (790, y + 36 + i * 46), l, fonte(FR, 32), (30, 30, 36), anc='lm')
        y += hh + 24
    poli(d, [(640, 1100), (700, 760), (780, 700), (800, 1100)], (196, 136, 104), w=S(3))     # polegar
    return reduz(im)

def colete():
    im = tela(cor=(98, 166, 76)); d = ImageDraw.Draw(im)
    for k in range(14):
        ret(d, (-10, k * 80, 1930, k * 80 + 40), (108, 176, 84), w=0)
    poli(d, [(700, 160), (860, 120), (960, 220), (1060, 120), (1220, 160), (1260, 900), (660, 900)], (250, 240, 40), w=S(4))
    texto(d, (960, 560), 'EX', fonte(FB, 300), (40, 40, 40))
    return reduz(im)

def prancheta(quebrada):
    im = tela(cor=(104, 172, 80)); d = ImageDraw.Draw(im)
    for k in range(14):
        ret(d, (-10, k * 80, 1930, k * 80 + 40), (96, 164, 74), w=0)
    if not quebrada:
        ret(d, (640, 140, 1280, 980), (160, 110, 66), r=20, w=S(4)); ret(d, (700, 230, 1220, 930), (250, 250, 250), w=S(2))
        ret(d, (860, 110, 1060, 180), (170, 170, 180), r=10, w=S(3))
        for k in range(6): elip(d, (780 + (k % 3) * 140, 380 + (k // 3) * 260, 840 + (k % 3) * 140, 440 + (k // 3) * 260), None, w=S(5), ol=(40, 60, 160))
        linha(d, [(820, 450), (980, 640), (1110, 420)], (200, 40, 40), w=S(5))
    else:
        poli(d, [(560, 160), (1180, 130), (1040, 520), (940, 470), (900, 560), (600, 520)], (160, 110, 66), w=S(4))
        poli(d, [(700, 620), (960, 600), (1010, 660), (1090, 590), (1340, 640), (1300, 1000), (720, 980)], (160, 110, 66), w=S(4))
        for k in range(10):
            x, y = 600 + k * 80, 560 + (k % 3) * 20
            poli(d, [(x, y), (x + 30, y - 10), (x + 20, y + 20)], (200, 150, 96), w=K)
    return reduz(im)

def cheque():
    im = tela(cor=(24, 32, 80)); d = ImageDraw.Draw(im)
    linha(d, [(700, 900), (620, 1080)], (110, 80, 50), w=S(10)); linha(d, [(1220, 900), (1300, 1080)], (110, 80, 50), w=S(10))
    ret(d, (220, 200, 1700, 900), (246, 240, 220), w=S(4), r=10)
    ret(d, (220, 200, 1700, 300), (200, 40, 54), w=S(4), r=10); ret(d, (220, 270, 1700, 300), (200, 40, 54), w=0)
    texto(d, (300, 250), 'BANCO DE PARIS', fonte(FB, 48), (255, 255, 255), anc='lm')
    texto(d, (300, 400), 'PAGUE A:', fonte(FX, 40), (60, 60, 70), anc='lm')
    texto(d, (560, 400), 'FC BARCELONA', fonte(FI, 64), (30, 40, 120), anc='lm')
    ret(d, (980, 500, 1640, 620), (255, 255, 255), w=S(3))
    texto(d, (1310, 560), '€ 222.000.000,00', fonte(FB, 60), (30, 40, 120))
    texto(d, (300, 560), 'VALOR:', fonte(FX, 40), (60, 60, 70), anc='lm')
    linha(d, [(1100, 800), (1600, 780)], (30, 40, 120), w=S(3))
    texto(d, (1350, 830), 'o Cartola', fonte(FI, 40), (30, 40, 120))
    texto(d, (300, 760), 'referente a: multa rescisória', fonte(FR, 32), (60, 60, 70), anc='lm')
    return reduz(im)

def placar():
    im = tela(cor=(10, 10, 16)); d = ImageDraw.Draw(im)
    grad(im, (0, 0, 1920, 1080), (16, 18, 50), (50, 36, 80)); d = ImageDraw.Draw(im)
    ret(d, (120, 180, 1800, 900), (24, 22, 28), w=S(5), r=16)
    ret(d, (160, 220, 1760, 860), (6, 6, 10), w=S(2), r=8)
    for x in range(170, 1760, 16):
        for y in range(230, 860, 16):
            d.point((x * K, y * K), fill=(30, 26, 30))
    texto(d, (520, 400), 'BARÇA', fonte(FB, 130), (255, 196, 60))
    texto(d, (1400, 400), 'R. MADRID', fonte(FB, 120), (255, 196, 60))
    texto(d, (520, 640), '1', fonte(FB, 260), (255, 120, 50))
    texto(d, (960, 640), '×', fonte(FB, 160), (255, 196, 60))
    texto(d, (1400, 640), '3', fonte(FB, 260), (255, 120, 50))
    texto(d, (960, 800), 'FIM DE JOGO', fonte(FX, 52), (230, 230, 240))
    im = brilho(im, (960, 540), 700, (255, 150, 60), 0.2)
    return reduz(im)

def logo(t):
    """Cartão final dourado (CH-CEN-26a) com partículas; t em segundos para o brilho."""
    im = tela(cor=(19, 14, 9)); d = ImageDraw.Draw(im)
    grad(im, (0, 0, 1920, 1080), (19, 14, 9), (40, 30, 18)); d = ImageDraw.Draw(im)
    im = brilho(im, (960, 520), 700, (200, 150, 60), 0.35); d = ImageDraw.Draw(im)
    random.seed(21)
    for _ in range(120):
        x, y = random.uniform(0, 1920), random.uniform(0, 1080); r = random.uniform(1, 4)
        a = 0.5 + 0.5 * math.sin(t * 4 + x)
        elip(d, (x - r, y - r, x + r, y + r), (int(255 * a), int(214 * a), int(120 * a)), w=0)
    ouro = (238, 196, 98)
    texto(d, (960, 330), 'Os', fonte(FI, 110), ouro)
    texto(d, (960, 470), 'CRAQUES', fonte(FX, 190), ouro)
    linha(d, [(420, 590), (1500, 590)], ouro, w=S(3))
    texto(d, (960, 680), 'O Adeus do Camisa 11', fonte(FI, 80), (250, 230, 180))
    return reduz(im)
