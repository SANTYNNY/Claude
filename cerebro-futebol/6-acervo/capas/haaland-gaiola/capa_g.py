# G1/G2: capa do título "COMO O GUARDIOLA PRENDEU O MELHOR ATACANTE DO MUNDO NUM TIME QUE PODE CAIR"
# Guardiola (sério) + Haaland atrás de grades douradas, acabamento rico (capa_e.py)
exec(open('capa_e.py').read().split('# ---------- E1')[0])
PEP = Image.open('../recortes/F21.png').convert('RGBA'); PEP = PEP.crop(PEP.getchannel('A').getbbox())
def pep(alt, x, y, rim=(80, 160, 255)):
    p = PEP.resize((int(PEP.width * alt / PEP.height), alt), Image.LANCZOS)
    rgb = ImageEnhance.Contrast(p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 140, 2))).enhance(1.15)
    a = np.array(p.getchannel('A')).astype(float) / 255
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3)), iterations=10).astype(float)
    borda = np.clip(a - cv2.GaussianBlur(er, (0, 0), 7), 0, 1)
    arr = np.array(rgb).astype(float) + borda[..., None] * np.array(rim) * 1.3
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); out.putalpha(p.getchannel('A'))
    lay = Image.new('RGBA', (W, H)); lay.paste(out, (x, y), out); return lay
BARRAS = [700, 830, 1075, 1170, 1250]
def grades(c, x0, x1, n=6, larg=20, topo=0):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    xs = BARRAS
    for x in xs:
        for k in range(larg):
            t = k / (larg - 1); v = 1 - abs(t - 0.3) * 1.5
            d.line([(x + k, topo), (x + k, H)], fill=(int(120 + 135 * v), int(80 + 140 * v), int(10 + 70 * v), 255))
    for yb in (topo + 30, H - 70):
        for k in range(larg):
            t = k / (larg - 1); v = 1 - abs(t - 0.3) * 1.5
            d.line([(x0 - 20, yb + k), (x1 + larg + 20, yb + k)], fill=(int(120 + 135 * v), int(80 + 140 * v), int(10 + 70 * v), 255))
    sh = Image.new('RGBA', (W, H)); sh.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * .7))
    c.alpha_composite(ImageChops.offset(sh, 14, 10)); c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(16)).point(lambda v: v)); c.alpha_composite(lay)

def capa(saida, palavra, grad, extr):
    S = 1.42; ox, oy = lugar(S, 960, 335)
    c = fundo(S, ox, oy, [(20, 50, 120), (110, 70, 10), [(300, 300, (60, 140, 255), 480), (950, 260, (255, 170, 40), 600)]])
    p = pessoa(S, ox, oy, (255, 190, 80), (255, 190, 80)); sombra(c, p, off=(-16, 12), op=0.9); c.alpha_composite(p)
    grades(c, 700, 1250, larg=22, topo=150)
    g = pep(820, -40, 150); sombra(c, g, off=(22, 10), op=0.9); c.alpha_composite(g)
    t = texto(palavra, 160, grad, extr=extr, comp=0.84); cola(c, t, 30, 20)
    acabamento(c, 0.45).save(saida)
capa('capa_G1.png', 'ARMADILHA', [(255, 80, 80), (175, 10, 22)], (80, 0, 8))
capa('capa_G2.png', 'SEM SAÍDA', [(255, 236, 150), (200, 120, 20)], (110, 60, 5))
cel = Image.new('RGB', (320 * 2 + 30, 200), (255, 255, 255))
for i, n in enumerate(['G1', 'G2']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_G_celular.png')
s = Image.new('RGB', (W, H * 2 + 40), (30, 30, 30))
for i, n in enumerate(['G1', 'G2']): s.paste(Image.open(f'capa_{n}.png'), (0, i * (H + 40)))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/g_grande.jpg')
