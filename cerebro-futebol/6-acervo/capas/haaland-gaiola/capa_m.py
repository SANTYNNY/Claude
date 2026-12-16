# M1/M2/M3: conjunto título + capa para troca de CTR (dez/2026). Base K (rosto grande, fundo vermelho escuro, tarja vermelha)
exec(open('capa_ghij.py').read().split('# ---------- G')[0])
def fundo(cor=(120, 18, 22)):
    yy, xx = np.mgrid[0:H, 0:W]
    gx = np.clip(1 - np.sqrt(((xx - 880) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1)[..., None]
    gx2 = np.clip(1 - np.sqrt(((xx - 330) / 500) ** 2 + ((yy - 330) / 420) ** 2), 0, 1)[..., None]
    return Image.fromarray(np.clip(np.array([14, 6, 8]) + gx * np.array(cor) + gx2 * np.array([70, 20, 20]), 0, 255).astype(np.uint8)).convert('RGBA')
def grades(c, x0, x1, ouro=True, n=7, larg=16, op=1.0):
    # barras de gaiola douradas com brilho
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    for i in range(n):
        x = int(x0 + (x1 - x0) * i / (n - 1))
        for k in range(larg):
            t = k / (larg - 1); v = 1 - abs(t - 0.35) * 1.4
            cor = (int(150 + 105 * v), int(105 + 115 * v), int(20 + 60 * v), int(255 * op))
            d.line([(x + k, 0), (x + k, H)], fill=cor)
    d.rectangle([x0 - 10, 40, x1 + larg + 10, 40 + larg], fill=(230, 180, 60, int(255 * op)))
    gl = lay.filter(ImageFilter.GaussianBlur(14)); c.alpha_composite(gl); c.alpha_composite(lay)
def tarja_txt(txt, alt, rot=-3, cor=(228, 22, 32), fg=(255, 255, 255)):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(txt)
    tj = Image.new('RGBA', (b[2] - b[0] + 70, b[3] - b[1] + 50), cor + (255,))
    ImageDraw.Draw(tj).text((35 - b[0], 25 - b[1]), txt, font=f, fill=fg)
    return tj.resize((int(tj.width * 0.8), tj.height), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
def ouro_txt(txt, alt):
    t = texto(txt, alt, (255, 255, 255), comp=0.8, contorno=0)
    a = np.array(t).astype(float); hh = a.shape[0]
    g = np.linspace(0, 1, hh)[:, None]
    cor = np.dstack([255 - 30 * g, 215 - 90 * g, 90 - 70 * g])  # dourado claro → escuro
    m = (a[..., 0] > 200) & (a[..., 3] > 0)
    for k in range(3): a[..., k] = np.where(m, cor[..., k] * (a[..., k] / 255), a[..., k])
    return Image.fromarray(a.astype(np.uint8))
def haaland(c, nome, alt, dx, dy):
    h = recorte(nome, alt); h2, pad = contorno_luz(h, 6, (255, 255, 255), (255, 70, 50))
    c.alpha_composite(h2, (dx - pad, H - h2.height + pad + dy))
# M1: PRESO ATÉ 2034
c = fundo(); grades(c, 640, 1240, op=0.28)
haaland(c, 'H1.png', 770, -60, 80); c = vinheta(c, 0.55)
t1 = texto('PRESO', 230, (255, 255, 255), comp=0.8, contorno=0); c.alpha_composite(t1, (W - t1.width - 60, 110))
tj = tarja_txt('ATÉ 2034', 140); sombra_em(c, tj, W - tj.width - 50, 110 + t1.height - 10, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_M1.png')
# M2: SEM SAÍDA (gaiola dourada forte atrás)
c = fundo(); grades(c, 560, 1250, n=8, larg=20, op=0.75)
haaland(c, 'H2.png', 760, -170, 30); c = vinheta(c, 0.5)
t1 = texto('SEM', 220, (255, 255, 255), comp=0.8, contorno=0); c.alpha_composite(t1, (W - t1.width - 80, 100))
tj = tarja_txt('SAÍDA', 175); sombra_em(c, tj, W - tj.width - 50, 100 + t1.height - 15, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_M2.png')
# M3: GAIOLA DE OURO (letras douradas)
c = fundo((110, 60, 10)); grades(c, 620, 1240, op=0.45)
haaland(c, 'H1.png', 770, -60, 80); c = vinheta(c, 0.55)
t1 = ouro_txt('GAIOLA', 200); c.alpha_composite(t1, (W - t1.width - 50, 120))
tj = tarja_txt('DE OURO', 130, cor=(20, 14, 10), fg=(255, 210, 70)); sombra_em(c, tj, W - tj.width - 50, 120 + t1.height - 5, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_M3.png')
# folha: grande + celular (320 px)
s = Image.new('RGB', (W, H * 3 + 40 * 2), (30, 30, 30))
for i, n in enumerate(['M1', 'M2', 'M3']): s.paste(Image.open(f'capa_{n}.png'), (0, i * (H + 40)))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/m_grande.jpg')
cel = Image.new('RGB', (320 * 3 + 40, 180 + 20), (255, 255, 255))
for i, n in enumerate(['M1', 'M2', 'M3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_M_celular.png')
