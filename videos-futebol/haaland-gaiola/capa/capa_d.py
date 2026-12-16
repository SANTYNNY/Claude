# D1/D2/D3: modelo Daily Dose Of Football ("IT'S [XX] OVER", "0€ WONDERKID", "HATED BECAUSE...")
# rosto frontal grande, texto branco grosso com contorno preto, palavra vermelha, X vermelho nos olhos
exec(open('capa_ghij.py').read().split('# ---------- G')[0])
def fundo(c0, c1, cx=640, cy=330):
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((xx - cx) / 900) ** 2 + ((yy - cy) / 600) ** 2), 0, 1)[..., None]
    return Image.fromarray(np.clip(np.array(c0) + g * (np.array(c1) - np.array(c0)), 0, 255).astype(np.uint8)).convert('RGBA')
def bbox(nome):
    im = Image.open(P + '/' + nome).convert('RGBA'); return im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox()
def por(c, nome, alt, x, y, sombra=True):
    h = recorte(nome, alt); h.putalpha(h.getchannel('A').point(lambda v: 0 if v < 40 else v))
    if sombra:
        m = Image.new('L', (h.width + 160, h.height + 160)); m.paste(h.getchannel('A').point(lambda v: 255 if v > 220 else 0), (80, 80))
        sh = Image.new('RGBA', m.size, (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(25)).point(lambda v: v * 0.6))
        c.alpha_composite(sh, (x + 12 - 80, y + 10 - 80))
    c.alpha_composite(h, (x, y)); return h
def ponto(nome, alt, px, py):  # converte ponto da imagem original para o recorte ampliado
    b = bbox(nome); s = alt / (b[3] - b[1]); return (px - b[0]) * s, (py - b[1]) * s
def txt(c, s, alt, x, y, cor=(255, 255, 255), st=None, ancora='la', comp=0.92, fonte=INTER):
    f = ImageFont.truetype(fonte, alt); st = st or max(6, alt // 14)
    b = f.getbbox(s, stroke_width=st); im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), s, font=f, fill=cor, stroke_width=st, stroke_fill=(10, 10, 10))
    im = im.resize((int(im.width * comp), im.height), Image.LANCZOS)
    if ancora[0] == 'r': x -= im.width
    if ancora[0] == 'm': x -= im.width // 2
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.7))
    c.alpha_composite(sh, (int(x) + 6, int(y) + 9)); c.alpha_composite(im, (int(x), int(y))); return im
def x_mao(c, cx, cy, r, larg=26):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay); rng = np.random.default_rng(int(cx))
    for (a, b) in [((-1, -1), (1, 1)), ((1, -1), (-1, 1))]:
        p0 = (cx + a[0] * r + rng.normal(0, 3), cy + a[1] * r * 0.85); p1 = (cx + b[0] * r, cy + b[1] * r * 0.85 + rng.normal(0, 3))
        d.line([p0, p1], fill=(10, 10, 10, 255), width=larg + 10)
    for (a, b) in [((-1, -1), (1, 1)), ((1, -1), (-1, 1))]:
        p0 = (cx + a[0] * r, cy + a[1] * r * 0.85); p1 = (cx + b[0] * r, cy + b[1] * r * 0.85)
        d.line([p0, p1], fill=(235, 20, 30, 255), width=larg)
    c.alpha_composite(lay)
# ---------- D1: "É O [XX] FIM" (modelo IT'S OVER) ----------
c = fundo((18, 22, 30), (70, 82, 98))
A1 = 860; ex1, ey1 = ponto('H2.png', A1, 608, 230); ex2, ey2 = ponto('H2.png', A1, 695, 228)
fx = 640 - (ex1 + ex2) / 2; fy = 335 - (ey1 + ey2) / 2
por(c, 'H2.png', A1, int(fx), int(fy))
x_mao(c, fx + ex1, fy + ey1, 58, 30); x_mao(c, fx + ex2, fy + ey2, 58, 30)
txt(c, 'É O', 190, 410, 230, ancora='ra', comp=0.85)
txt(c, 'FIM', 230, 870, 200, comp=0.85)
c = vinheta(c, 0.35); c = grao(c, 3); c.convert('RGB').save('capa_D1.png')
# ---------- D2: "2034 / PRESO" (modelo 0€ WONDERKID) ----------
c = fundo((14, 14, 16), (62, 64, 70), cx=420)
A2 = 900; e1 = ponto('H2.png', A2, 650, 230)
por(c, 'H2.png', A2, int(380 - e1[0]), int(300 - e1[1]))
txt(c, '2034', 260, 1255, 80, ancora='ra', comp=0.85)
txt(c, 'PRESO', 200, 1250, 370, cor=(235, 20, 30), ancora='ra', comp=0.85)
c = vinheta(c, 0.3); c = grao(c, 3); c.convert('RGB').save('capa_D2.png')
# ---------- D3: fundo claro, frase empilhada (modelo HATED BECAUSE...) ----------
c = fundo((150, 152, 156), (240, 240, 242), cx=380)
por(c, 'H1.png', 820, -120, 40)
y = 70
for s, a, cor in [('PRESO', 175, (235, 20, 30)), ('NUM TIME', 120, (255, 255, 255)), ('QUE PODE', 120, (235, 20, 30)), ('CAIR', 160, (255, 255, 255))]:
    im = txt(c, s, a, 1250, y, cor=cor, ancora='ra', comp=0.86); y += im.height - 34
c = grao(c, 3); c.convert('RGB').save('capa_D3.png')
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['D1', 'D2', 'D3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_D_celular.png')
s = Image.new('RGB', (W, H * 3 + 80), (30, 30, 30))
for i, n in enumerate(['D1', 'D2', 'D3']): s.paste(Image.open(f'capa_{n}.png'), (0, i * (H + 40)))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/d_grande.jpg')
