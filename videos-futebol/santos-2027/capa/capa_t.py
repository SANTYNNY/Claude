# T1-T3: capas do Santos 2027 modeladas na pesquisa de capas virais de Santos/Neymar (17/12/2026)
# Título: "O SANTOS QUASE CAIU… E AGORA PODE ASSUSTAR O BRASIL EM 2027"
# T1 = elenco junto sobre fogo (Victorando "Yes, I'm afraid of Santos 2027", 7x), T2 = gráfico da subida (SoccerJM "Pior temporada", seta),
# T3 = rosto gigante + 2 linhas (Daily Dose / Gustavo)
exec(open('capa_santos.py').read().split("S1('capa_S1.png'")[0])
import math

# ---- qualidade: fotos ampliadas com IA (recortes_hd/, ferramenta 7-motor/ferramentas/ampliar.py), nitidez leve e borda do recorte suavizada
import os
HD = '../recortes_hd/'
def carregar(nome):
    o = Image.open(R + nome + '.png').convert('RGBA')
    if not os.path.exists(HD + nome + '.png'): return o, 1
    h = Image.open(HD + nome + '.png').convert('RGBA'); return h, h.width / o.width
def borda_suave(p):
    a = np.array(p.getchannel('A')).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), max(1.0, p.width / 900))
    a = np.clip((a - 60) * 255 / 150, 0, 255).astype(np.uint8); p = p.copy(); p.putalpha(Image.fromarray(a)); return p
def vivo(p):
    rgb = p.convert('RGB').filter(ImageFilter.UnsharpMask(2, 45, 3))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(1.1)).enhance(1.05)
    rgb.putalpha(p.getchannel('A')); return rgb
CUT_HD, FX = carregar('F02_neymar_comemora')
def neymar(s, crop=None):
    p = CUT_HD if crop is None else CUT_HD.crop(tuple(int(v * FX) for v in crop))
    p = borda_suave(p); return vivo(p.resize((int(p.width * s / FX), int(p.height * s / FX)), Image.LANCZOS))

def fogo():
    yy, xx = np.mgrid[0:H, 0:W]; r = np.random.default_rng(11)
    def camada(k, sx, sy):
        q = r.random((int(H / k / sy) + 2, int(W / k / sx) + 2)); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
    n = camada(40, 1, 3) * .6 + camada(14, 1, 3.5) * .3 + camada(5, 1, 4) * .1
    n = cv2.GaussianBlur((n - n.min()) / (n.max() - n.min()), (0, 0), 3)
    alt = np.clip(1.05 - yy / (H * 0.85), 0, 1) ** 1.3
    f = np.clip((n - 0.45) * 3.2, 0, 1) * alt
    a = np.zeros((H, W, 3)) + np.array([18, 4, 3])
    a += (np.clip(1 - np.sqrt(((xx - W / 2) / 760) ** 2 + ((yy - 240) / 420) ** 2), 0, 1) ** 1.6)[..., None] * np.array([150, 28, 6])
    a += f[..., None] * np.array([255, 110, 20]) + (f ** 3)[..., None] * np.array([0, 110, 60])
    brasa = (r.random((H, W)) > .9985).astype(float) * alt; brasa = cv2.GaussianBlur(brasa, (0, 0), 1.6) * 6
    a += brasa[..., None] * np.array([255, 170, 60])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def rec(nome, alt_px, crop=None):
    p, f = carregar(nome)
    if crop: p = p.crop(tuple(int(v * f) for v in crop))
    p = borda_suave(p)
    ys, xs = np.where(np.array(p.getchannel('A')) > 10); p = p.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    s = alt_px / p.height
    return vivo(p.resize((int(p.width * s), alt_px), Image.LANCZOS))

def rim(p, cor, forca=1.4):
    a = np.array(p.getchannel('A')).astype(float) / 255
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3)), iterations=10).astype(float)
    b = np.clip(a - cv2.GaussianBlur(er, (0, 0), 7), 0, 1)
    arr = np.array(p.convert('RGB')).astype(float) + b[..., None] * np.array(cor) * forca
    o = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); o.putalpha(p.getchannel('A')); return o

def T1(saida):
    c = fogo()
    laranja = (255, 120, 30)
    for nome, alt, cx, crop, br in [('F03_gabigol', 560, 360, (60, 0, 640, 433), .8), ('F05_arthur', 540, 930, (130, 0, 640, 574), .8),
                                    ('F06_cebolinha', 540, 150, None, 1), ('F04_coutinho', 470, 1150, None, 1)]:
        p = rim(rec(nome, alt, crop), laranja); p = ImageEnhance.Brightness(p).enhance(br)
        cola(c, p, cx - p.width / 2, H - p.height + (110 if br < 1 else 50), blur=24, off=(0, 10))
    n = rim(neymar(1.02, (700, 90, 1560, 760)), laranja, 1.6)
    cola(c, n, (W - n.width) / 2 + 10, H - n.height + 10, blur=30, off=(0, 12), op=.85)
    t = txt('2027', 120, (255, 255, 255), comp=.9); tb = Image.new('RGBA', (t.width + 20, t.height - 10), (225, 18, 28, 255))
    tb.alpha_composite(t, (10, -5)); tb = tb.rotate(-5, expand=True, resample=Image.BICUBIC); cola(c, tb, 40, 30, blur=12, off=(8, 8))
    acabar(c, 1.08).save(saida)

def T2(saida):
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3)) + np.array([14, 16, 20]); a *= (0.8 + 0.45 * ruido(40, 6))[..., None]
    a += (np.clip(1 - np.sqrt(((xx - 300) / 600) ** 2 + ((yy - 120) / 400) ** 2), 0, 1) ** 2)[..., None] * np.array([20, 90, 40])
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(c)
    for k in range(6): d.line((50, 200 + k * 80, 560, 200 + k * 80), fill=(255, 255, 255, 22), width=2)   # grade da tabela
    # curva da campanha: cai até perto do Z-4 e dispara
    pts = []
    for i in range(60):
        u = i / 59; x = 60 + u * 470
        y = 300 + 210 * math.sin(min(u / .35, 1) * math.pi / 2) if u < .35 else 510 - 330 * ((u - .35) / .65) ** 1.4
        pts.append((x, y))
    lay = Image.new('RGBA', (W, H)); dl = ImageDraw.Draw(lay)
    dl.line(pts[:22], fill=(235, 30, 36, 255), width=20, joint='curve'); dl.line(pts[21:], fill=(40, 225, 70, 255), width=20, joint='curve')
    x1, y1 = pts[-1]; x0, y0 = pts[-5]; ang = math.atan2(y1 - y0, x1 - x0)
    pnt = lambda r, a2: (x1 + r * math.cos(ang + a2), y1 + r * math.sin(ang + a2))
    dl.polygon([pnt(40, 0), pnt(44, 2.4), pnt(44, -2.4)], fill=(40, 225, 70, 255))
    glow = Image.new('RGBA', (W, H)); glow.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(16)))
    g2 = Image.new('RGBA', (W, H), (40, 255, 90, 0)); g2.putalpha(glow.getchannel('A')); c.alpha_composite(g2)
    cola(c, lay, 0, 0, blur=8, off=(6, 8))
    z = txt('Z-4', 96, (255, 255, 255), comp=.9); zb = Image.new('RGBA', (z.width + 24, z.height - 8), (225, 18, 28, 255)); zb.alpha_composite(z, (12, -4))
    cola(c, zb, pts[21][0] - zb.width / 2, pts[21][1] + 26, blur=10, off=(6, 6))
    lib = Image.open(I + 'logo_libertadores.webp').convert('RGBA'); ys, xs = np.where(np.array(lib.getchannel('A')) > 10)
    lib = lib.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); lib = lib.resize((int(lib.width * 150 / lib.height), 150), Image.LANCZOS)
    cola(c, contorno_luz(lib, 5, (255, 255, 255), (60, 255, 100)), x1 + 20, y1 - 120, blur=14)
    t = txt('EM 6 MESES', 104, (255, 255, 255), comp=.86); sombra_txt(c, t, 30, 24)
    n = rim(neymar(0.74, (880, 90, 1830, 1000)), (80, 255, 120), 1.2)
    cola(c, n, 700, H - n.height + 30, blur=30, off=(-16, 8), op=.85)
    acabar(c, 1.05).save(saida)

def T3(saida):
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.clip(np.sqrt(((xx - 420) / 900) ** 2 + ((yy - 330) / 600) ** 2), 0, 1)
    a = np.array([44, 40, 42]) * (1 - r[..., None]) + np.array([8, 8, 10]) * r[..., None]
    a += (np.clip(1 - np.sqrt((xx - 400) ** 2 + (yy - 300) ** 2) / 600, 0, 1) ** 2)[..., None] * np.array([90, 20, 20])
    a *= (0.85 + 0.25 * ruido(40, 4))[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    n = rim(neymar(1.35, (900, 80, 1420, 640)), (255, 80, 60), 1.3)
    cola(c, n, 120, H - n.height + 70, blur=30, off=(24, 0), op=.75)
    y = 160
    for s, alt, cor in [('CUIDADO,', 160, (255, 255, 255)), ('BRASIL', 200, (240, 22, 30))]:
        t = txt(s, alt, cor, comp=.88)
        if t.width > 560: t = t.resize((560, int(t.height * 560 / t.width)), Image.LANCZOS)
        sombra_txt(c, t, 960 - t.width / 2, y); y += t.height - 34
    acabar(c, 1.05).save(saida)

T1('capa_T1.png'); T2('capa_T2.png'); T3('capa_T3.png')
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['T1', 'T2', 'T3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_T_celular.png')
