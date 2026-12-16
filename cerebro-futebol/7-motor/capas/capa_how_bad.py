# H1-H3: modelo "HOW BAD?" (foto real, rosto grande à esquerda, estádio escuro desfocado, 2 linhas: branco + vermelho com "?")
# Título: "Como o City PRENDEU o Melhor Atacante do Mundo Até 2034"
exec(open('capa_e.py').read().split('# ---------- E1')[0])
def base(S, cx, cy):
    ox, oy = lugar(S, cx, cy)
    # fundo: estádio da própria foto (sem a pessoa), ampliado para cobrir, levemente desfocado, escurecido e frio
    fs = max(W / FOTO.width, H / FOTO.height) * 1.15
    f = FOTO.resize((int(FOTO.width * fs), int(FOTO.height * fs)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
    c = Image.new('RGB', (W, H)); c.paste(f, ((W - f.width) // 2, (H - f.height) // 2))
    a = np.array(c).astype(float) * np.array([0.55, 0.68, 0.85]) * 0.85
    yy, xx = np.mgrid[0:H, 0:W]
    a *= (1 - 0.55 * np.clip(np.sqrt(((xx - 760) / 900) ** 2 + ((yy - 330) / 520) ** 2), 0, 1))[..., None]
    # luzes do estádio desfocadas (bokeh) e arquibancada
    r = np.random.default_rng(3); bk = np.zeros((H, W))
    for _ in range(140):
        x, y = r.integers(0, W), int(abs(r.normal(0, 170)))
        bk[min(y, H - 1), x] = r.uniform(0.4, 1)
    bk = cv2.GaussianBlur(bk, (0, 0), 3.5) * 9 + cv2.GaussianBlur(bk, (0, 0), 12) * 25
    a += bk[..., None] * np.array([255, 235, 200])
    a += (ruido(3, 9)[..., None] - 0.5) * 22 * np.clip((yy - 380) / 300, 0, 1)[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    p = CUT.resize((int(CUT.width * S), int(CUT.height * S)), Image.LANCZOS)
    rgb = p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 150, 2))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(1.3)).enhance(1.12)
    pa = np.array(rgb).astype(float); pa[..., 0] *= 1.04; pa[..., 2] *= 0.97     # pele mais quente
    rgb = Image.fromarray(np.clip(pa, 0, 255).astype(np.uint8)); rgb.putalpha(p.getchannel('A'))
    lay = Image.new('RGBA', (W, H)); lay.paste(rgb, (int(ox), int(oy)), rgb)
    sombra(c, lay, blur=30, off=(24, 0), op=0.7); c.alpha_composite(lay)
    return c
def linha(c, s, alt, cor, cx, y):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(s)
    im = Image.new('RGBA', (b[2] - b[0] + 60, b[3] - b[1] + 60)); ImageDraw.Draw(im).text((30 - b[0], 30 - b[1]), s, font=f, fill=cor)
    im = im.resize((int(im.width * 0.9), im.height), Image.LANCZOS)
    if im.width > 600: im = im.resize((600, int(im.height * 600 / im.width)), Image.LANCZOS)
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.85))
    x = int(cx - im.width / 2); c.alpha_composite(sh, (x + 4, y + 8)); c.alpha_composite(im, (x, y)); return im.height
def capa(saida, l1, l2, a1=175, a2=200):
    c = base(1.75, 330, 300)
    h1 = linha(c, l1, a1, (255, 255, 255), 945, 175)
    linha(c, l2, a2, (240, 22, 30), 945, 175 + h1 - 55)
    c = Image.fromarray(np.clip(np.array(c.convert('RGB')).astype(float) + rng.normal(0, 3.5, (H, W, 3)), 0, 255).astype(np.uint8))
    c.save(saida)
capa('capa_H1.png', 'SEM', 'SAÍDA?')
capa('capa_H2.png', 'PRA', 'SEMPRE?')
capa('capa_H3.png', 'ERRO', 'FATAL?')
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['H1', 'H2', 'H3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_H_celular.png')
s = Image.new('RGB', (W, H * 2 + 40), (30, 30, 30))
s.paste(Image.open('capa_H1.png'), (0, 0)); s.paste(Image.open('../imagens/ref_how_bad.jpg').convert('RGB').resize((W, H)), (0, H + 40))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/h_cmp.jpg')
