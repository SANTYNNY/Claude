# Capas novas para o título publicado "O DESTINO CRUEL DO SANTOS DE 2011" (CTR 1,4% com a capa do elenco)
exec(open('capa_c.py').read().split('# ---------- C2')[0])

def pbk(im, k=0.0, con=1.2):
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(k)).enhance(con); rgb.putalpha(im.getchannel('A')); return rgb
def grades_img(w, h, passo=90, larg=22):
    g = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(g)
    for x in range(10, w, passo):
        d.rectangle([x, 0, x + larg, h], fill=(30, 30, 34, 255)); d.rectangle([x + 4, 0, x + 9, h], fill=(120, 120, 128, 255))
    d.rectangle([0, 90, w, 112], fill=(30, 30, 34, 255)); d.rectangle([0, 94, w, 99], fill=(120, 120, 128, 255))
    return g

# ---------- D1: DO TOPO / À PRISÃO (tela dividida cor x P&B com grade) ----------
def d1():
    c = Image.new('RGBA', (W, H))
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((xx - 330) / 520) ** 2 + ((yy - 380) / 480) ** 2), 0, 1)
    esq = np.dstack([30 + 200 * g, 18 + 150 * g, 4 + 30 * g])          # dourado (glória)
    dirp = cobrir(Image.open('../imagens/ia/P04_presidio.jpg').convert('L').convert('RGB'), W, H, 0.5, 0.5, 1.0)
    dirp = np.array(dirp).astype(float) * 0.55
    m = (xx > 640)[..., None]
    c = Image.fromarray(np.where(m, dirp, esq).astype(np.uint8)).convert('RGBA')
    nz = recorte('F02_neymar_ganso', 600)
    lay = Image.new('RGBA', (W, H)); lay.alpha_composite(nz, (int(330 - nz.width / 2), H - 600))
    a = np.array(lay); a[:, 634:, 3] = 0; lay = Image.fromarray(a); sombra(c, lay); c.alpha_composite(lay)
    rb = pbk(recorte('F07_robinho_santos', 560), 0.0, 1.25)
    lay = Image.new('RGBA', (W, H)); lay.alpha_composite(rb, (int(960 - rb.width / 2), H - 560))
    # recorte só no lado direito
    a = np.array(lay); a[:, :646, 3] = 0; lay = Image.fromarray(a); sombra(c, lay); c.alpha_composite(lay)
    gr = grades_img(640, H); c.alpha_composite(gr, (640, 0))
    ImageDraw.Draw(c).rectangle([634, 0, 646, H], fill=(240, 22, 30))
    t1 = texto('DO TOPO', 120, (255, 220, 60), st=7, maxw=560); t2 = texto('À PRISÃO', 120, (240, 22, 30), st=7, maxw=560)
    cola(c, t1, 330 - t1.width / 2, 20, False); cola(c, t2, 960 - t2.width / 2, 20, False)
    final(c, 'capa_D1.png')

# ---------- D2: QUEM VINGOU? com rostos redondos + check / X ----------
def rosto(n, fx, fy, z, tam, cor):
    im = cobrir(foto(n), tam, tam, fx, fy, z); im = vivo(im, 1.2, 1.1)
    if cor == 'x': im = ImageEnhance.Color(im).enhance(0.1)
    m = Image.new('L', (tam, tam)); ImageDraw.Draw(m).ellipse([0, 0, tam - 1, tam - 1], fill=255)
    out = Image.new('RGBA', (tam + 20, tam + 20)); d = ImageDraw.Draw(out)
    d.ellipse([0, 0, tam + 19, tam + 19], fill=(40, 200, 70) if cor == 'ok' else (230, 20, 30))
    im.putalpha(m); out.alpha_composite(im, (10, 10)); return out
def d2():
    c = estadio(640)
    t = texto('QUEM VINGOU?', 150, (255, 255, 255), st=8, maxw=1100); cola(c, t, W / 2 - t.width / 2, 14, False)
    lista = [('F03_neymar_2011', 0.515, 0.2, 3.2, 'ok'), ('F17_danilo_real_madrid', 0.5, 0.2, 4.5, 'ok'),
             ('F15_ganso_fluminense', 0.5, 0.3, 2.2, 'ok'), ('F29_andre_hoje', 0.55, 0.28, 3.0, 'x'), ('F34_ze_love_hoje', 0.53, 0.3, 2.4, 'x')]
    tam = 220
    for i, (n, fx, fy, z, k) in enumerate(lista):
        r = rosto(n, fx, fy, z, tam, k); x = 40 + i * 245; y = 300
        cola(c, r, x, y)
        cx, cy = x + 200, y + 220
        if k == 'ok': check(c, cx, cy, 40, w=20)
        else: xis(c, cx, cy, 34, w=20)
    final(c, 'capa_D2.png')

# ---------- D3: rosto gigante do Neymar jovem + "15 ANOS DEPOIS..." ----------
def d3():
    c = estadio(500)
    n = recorte('F03_neymar_2011', 1000); o, pad = contorno(n, 0, (255, 255, 255), (255, 200, 60))
    cola(c, n, 330 - n.width / 2, 30)
    for s, alt, cor, y in [('15 ANOS', 170, (255, 255, 255), 140), ('DEPOIS...', 170, (240, 22, 30), 320)]:
        t = texto(s, alt, cor, st=6, maxw=560); cola(c, t, 970 - t.width / 2, y, False)
    final(c, 'capa_D3.png')

d1(); d2(); d3()
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['D1', 'D2', 'D3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_D_celular.png')
