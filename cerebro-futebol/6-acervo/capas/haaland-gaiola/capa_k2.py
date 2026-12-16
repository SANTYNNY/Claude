# K2-A/B/C: título do Guardiola no estilo aprovado da capa K (fundo vermelho escuro, recorte com contorno branco + brilho, texto branco + tarja vermelha)
exec(open('capa_ghij.py').read().split('# ---------- G')[0])
def fundo_k():
    yy, xx = np.mgrid[0:H, 0:W]
    gx = np.clip(1 - np.sqrt(((xx - 640) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1)[..., None]
    gx2 = np.clip(1 - np.sqrt(((xx - 1000) / 500) ** 2 + ((yy - 330) / 420) ** 2), 0, 1)[..., None]
    c = Image.fromarray(np.clip(np.array([14, 6, 8]) + gx * np.array([120, 18, 22]) + gx2 * np.array([70, 20, 20]), 0, 255).astype(np.uint8)).convert('RGBA')
    esc = escudo_rachado(520, 12); cz = esc.convert('LA').convert('RGBA'); cz.putalpha(esc.getchannel('A').point(lambda v: v * 0.2))
    c.alpha_composite(cz, (380, 120)); return c
def poe(c, nome, alt, x, ybase, glow=(255, 70, 50)):
    h = recorte(nome, alt); h2, pad = contorno_luz(h, 6, (255, 255, 255), glow)
    c.alpha_composite(h2, (x - pad, H - h2.height + pad + ybase))
def tarja_txt(txt, alt, rot=-3):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(txt)
    tj = Image.new('RGBA', (b[2] - b[0] + 70, b[3] - b[1] + 50), (228, 22, 32, 255))
    ImageDraw.Draw(tj).text((35 - b[0], 25 - b[1]), txt, font=f, fill=(255, 255, 255))
    return tj.resize((int(tj.width * 0.8), tj.height), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
def capa(saida, l1, l2, haaland, alt_h, xh, yh):
    c = fundo_k()
    poe(c, haaland, alt_h, xh, yh)
    poe(c, 'F21.png', 780, -105, 110, glow=(80, 150, 255))
    c = vinheta(c, 0.5)
    t1 = texto(l1, 150, (255, 255, 255), comp=0.8, contorno=0); x1 = 330; c.alpha_composite(t1, (x1, 30))
    tj = tarja_txt(l2, 110); sombra_em(c, tj, x1 + 20, 30 + t1.height - 12, blur=12, off=(10, 12), op=0.6)
    c = grao(c, 4); c.convert('RGB').save(saida)
capa('capa_K2A.png', 'ARMADILHA', 'DO PEP', 'H2.png', 700, 560, 30)
capa('capa_K2B.png', 'PRESO', 'PELO PEP', 'H2.png', 700, 560, 30)
capa('capa_K2C.png', 'ARMADILHA', 'DO PEP', 'H3.png', 700, 560, 90)
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['K2A', 'K2B', 'K2C']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_K2_celular.png')
s = Image.new('RGB', (W, H * 3 + 80), (30, 30, 30))
for i, n in enumerate(['K2A', 'K2B', 'K2C']): s.paste(Image.open(f'capa_{n}.png'), (0, i * (H + 40)))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/k2.jpg')
