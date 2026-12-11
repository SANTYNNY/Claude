# Mais 3 estilos para o Musiala: P1 escudo rachado + ACABOU?, P2 colagem de papel com carimbo, P3 tela dividida com placa de saída
exec(open('capa.py').read().split('# ---------- N1')[0])
def bayern(tam):
    e = Image.open(IMG + 'escudo_bayern.webp').convert('RGBA').resize((tam, tam), Image.LANCZOS)
    m = Image.new('L', (tam * 4, tam * 4)); ImageDraw.Draw(m).ellipse([2, 2, tam * 4 - 3, tam * 4 - 3], fill=255)
    e.putalpha(m.resize((tam, tam), Image.LANCZOS)); return e
def rachar(e, seed=7):
    e = e.copy(); d = ImageDraw.Draw(e); t = e.width; rng = np.random.default_rng(seed)
    for x0, y0, dx, dy in [(0.52, 0.0, 0.03, 1), (0.53, 0.45, -1, 0.35), (0.55, 0.6, 1, 0.5)]:
        pts = [(x0 * t, y0 * t)]
        for k in range(9):
            px, py = pts[-1]; pts.append((px + dx * t / 9 + rng.normal(0, t * 0.025), py + dy * t / 9 + rng.normal(0, t * 0.02)))
        d.line(pts, fill=(15, 8, 8, 255), width=max(6, t // 45), joint='curve')
    return e

# ---------- P1: escudo gigante rachado e apagado, Musiala colorido, ACABOU? ----------
g = np.clip(1 - np.sqrt(((xx - 640) / 700) ** 2 + ((yy - 360) / 480) ** 2), 0, 1) ** 1.3
c = Image.fromarray(np.clip(np.dstack([12 + 60 * g, 12 + 20 * g, 20 + 30 * g]), 0, 255).astype(np.uint8)).convert('RGBA')
e = rachar(bayern(640)); a = e.getchannel('A'); e = e.convert('L').convert('RGBA'); e.putalpha(a.point(lambda v: v * 0.45))
c.alpha_composite(e.rotate(-10, Image.BICUBIC, expand=True), (-90, 80))
h = recorte('MU1.png', 900)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 60, 50))
c.alpha_composite(h2, (W - h2.width + 230, -pad + 70))
c = vinheta(c, 0.6)
t = texto('ACABOU?', 210, (255, 212, 0), comp=0.8, contorno=12)
c.alpha_composite(t, (30, 60))
c = grao(c, 6); c.convert('RGB').save('capa_P1.png')

# ---------- P2: colagem de papel, polaroid, escudo adesivo, carimbo ----------
rng = np.random.default_rng(5)
n = cv2.resize(cv2.GaussianBlur(rng.random((H // 6, W // 6)), (0, 0), 2), (W, H))[..., None]
c = Image.fromarray(np.clip(np.array([168, 128, 84]) * (0.85 + 0.3 * n) + rng.normal(0, 6, (H, W, 1)), 0, 255).astype(np.uint8)).convert('RGBA')
fo = Image.open(IMG + 'musiala_jogo.webp').convert('RGB').crop((400, 90, 900, 608))
fo = ImageEnhance.Contrast(fo.resize((540, int(540 * fo.height / fo.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))).enhance(1.1)
pol = Image.new('RGBA', (fo.width + 40, fo.height + 110), (248, 246, 240, 255)); pol.paste(fo, (20, 20))
ImageDraw.Draw(pol).text((pol.width // 2, fo.height + 62), 'Musiala', font=ImageFont.truetype(TIPO + 'PermanentMarker-Regular.ttf', 44), fill=(30, 30, 40), anchor='mm')
pol = pol.rotate(5, Image.BICUBIC, expand=True)
sombra_em(c, pol, W - pol.width - 30, 30)
c.alpha_composite(Image.new('RGBA', (180, 50), (235, 228, 200, 170)).rotate(-10, expand=True), (W - pol.width // 2 - 110, 20))
e = bayern(260); borda = Image.new('RGBA', (e.width + 30, e.height + 30), (250, 250, 250, 0))
mk = Image.new('L', borda.size); ImageDraw.Draw(mk).ellipse([0, 0, borda.width - 1, borda.height - 1], fill=255)
b2 = Image.new('RGBA', borda.size, (250, 250, 250, 255)); b2.putalpha(mk); b2.alpha_composite(e, (15, 15))
sombra_em(c, b2.rotate(-8, Image.BICUBIC, expand=True), 50, 290)
fc = ImageFont.truetype(INTER, 76); txt = 'DISPENSADO?'; b = fc.getbbox(txt)
cb = Image.new('RGBA', (b[2] - b[0] + 60, b[3] - b[1] + 50)); dc = ImageDraw.Draw(cb)
dc.rectangle([4, 4, cb.width - 5, cb.height - 5], outline=(200, 20, 30, 235), width=9)
dc.text((30 - b[0], 25 - b[1]), txt, font=fc, fill=(200, 20, 30, 235))
cb.putalpha(ImageChops.multiply(cb.getchannel('A'), Image.fromarray((rng.random((cb.height, cb.width)) > 0.18).astype(np.uint8) * 255)))
c.alpha_composite(cb.resize((int(cb.width * 0.85), cb.height)).rotate(12, Image.BICUBIC, expand=True), (215, 510))
t1 = texto('E AGORA,', 105, (255, 255, 255)); t2 = texto('MUSIALA?', 105, (255, 255, 255))
c.alpha_composite(Image.new('RGBA', (t2.width - 10, 74), (255, 220, 0, 230)).rotate(-1.5, expand=True), (30, 70 + t1.height + 10))
c.alpha_composite(t1, (30, 40)); c.alpha_composite(t2, (30, 40 + t1.height - 25))
c = vinheta(c, 0.5); c = grao(c, 6); c.convert('RGB').save('capa_P2.png')

# ---------- P3: tela dividida, Musiala x escudo com placa de SAÍDA, caixa preta ----------
esq = Image.open(IMG + 'musiala_jogo.webp').convert('RGB').crop((450, 110, 850, 560)).resize((640, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
c = Image.new('RGBA', (W, H)); c.paste(esq, (0, 0))
g = np.clip(1 - np.sqrt(((xx[:, :640] - 320) / 420) ** 2 + ((yy[:, :640] - 330) / 380) ** 2), 0, 1)[..., None]
dirf = Image.fromarray(np.clip(np.array([60, 6, 14]) + g * np.array([150, 20, 30]), 0, 255).astype(np.uint8))
c.paste(dirf, (640, 0))
sombra_em(c, bayern(330), 640 + 155, 70, blur=16, off=(10, 12), op=0.6)
# placa verde de saída
pl = Image.new('RGBA', (300, 110), (0, 150, 70, 255)); dp = ImageDraw.Draw(pl)
dp.rectangle([5, 5, 294, 104], outline=(255, 255, 255), width=6)
dp.text((110, 56), 'SAÍDA', font=ImageFont.truetype(INTER, 56), fill=(255, 255, 255), anchor='mm')
dp.polygon([(215, 30), (255, 55), (215, 80)], fill=(255, 255, 255)); dp.rectangle([200, 47, 220, 63], fill=(255, 255, 255))
sombra_em(c, pl.rotate(-6, Image.BICUBIC, expand=True), 640 + 170, 395, blur=10, off=(6, 8), op=0.6)
ImageDraw.Draw(c).rectangle([637, 0, 643, H], fill=(255, 255, 255))
c = vinheta(c, 0.45)
f = ImageFont.truetype(INTER, 62); l1, l2 = 'O BAYERN VAI', 'ABRIR A PORTA?'
w1 = max(f.getlength(l1), f.getlength(l2))
caixa = Image.new('RGBA', (int(w1) + 70, 170), (10, 10, 10, 235)); dc = ImageDraw.Draw(caixa)
dc.text((caixa.width // 2, 45), l1, font=f, fill=(255, 255, 255), anchor='mm')
dc.text((caixa.width // 2, 120), l2, font=f, fill=(255, 212, 0), anchor='mm')
bw = int(caixa.width * 0.86); caixa = caixa.resize((bw, 170), Image.LANCZOS)
sombra_em(c, caixa, (W - bw) // 2, H - 170 - 30, blur=12, off=(0, 8), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_P3.png')

s = Image.new('RGB', (W, H * 3))
for i, k in enumerate(['P1', 'P2', 'P3']): s.paste(Image.open(f'capa_{k}.png'), (0, H * i))
s.resize((W // 2, H * 3 // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/p.jpg')
