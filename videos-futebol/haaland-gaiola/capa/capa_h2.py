# H4-H6: mais variações do modelo "HOW BAD?"
exec(open('capa_h.py').read().split('def capa(')[0])
def capa(saida, l1, l2, face=(330, 300), S=1.75, tx=945, a1=175, a2=200, y0=175, brilho=None):
    c = base(S, *face)
    if brilho:  # brilho colorido atrás da cabeça
        yy, xx = np.mgrid[0:H, 0:W]; g = np.clip(1 - np.sqrt((xx - face[0]) ** 2 + (yy - face[1]) ** 2) / 520, 0, 1) ** 2
        a = np.array(c).astype(float); a[..., :3] += g[..., None] * np.array(brilho) * 0.55
        # recoloca a pessoa por cima do brilho
        c2 = base(S, *face); m = np.array(c2.convert('L')) * 0  # mantém base
        c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        ox, oy = lugar(S, *face); p = CUT.resize((int(CUT.width * S), int(CUT.height * S)), Image.LANCZOS)
        rgb = ImageEnhance.Contrast(ImageEnhance.Color(p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 150, 2))).enhance(1.3)).enhance(1.12); rgb.putalpha(p.getchannel('A'))
        c.paste(rgb, (int(ox), int(oy)), rgb)
    h1 = linha(c, l1, a1, (255, 255, 255), tx, y0)
    linha(c, l2, a2, (240, 22, 30), tx, y0 + h1 - 55)
    c = Image.fromarray(np.clip(np.array(c.convert('RGB')).astype(float) + rng.normal(0, 3.5, (H, W, 3)), 0, 255).astype(np.uint8))
    c.save(saida)
capa('capa_H4.png', 'TARDE', 'DEMAIS?', face=(950, 300), tx=340)                  # espelhado na composição (rosto à direita, sem inverter a foto)
capa('capa_H5.png', 'ELE ESTÁ', 'PRESO?', S=2.0, face=(330, 330), a1=120, a2=230, y0=200, brilho=(255, 40, 40))
capa('capa_H6.png', 'VALEU A', 'PENA?', face=(330, 300), brilho=(60, 140, 255))
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['H4', 'H5', 'H6']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_H2_celular.png')
