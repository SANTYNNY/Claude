# Variações D (tela dividida), E (colagem de papel), F (2034 dourado gigante)
import sys
exec(open('capa.py').read().split('# ---------- A')[0])
TIPO = '../../tipografia/'
def sombra_em(c, im, x, y, blur=12, off=(14, 16), op=0.75):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op))
    c.alpha_composite(sh, (x + off[0], y + off[1])); c.alpha_composite(im, (x, y))
def escudo(nome, tam, cinza=False):
    e = Image.open(IMG + nome).convert('RGBA'); e.thumbnail((tam, tam), Image.LANCZOS)
    if cinza:
        a = e.getchannel('A'); e = e.convert('L').convert('RGBA'); e.putalpha(a)
    return e

# ---------- D: tela dividida azul x vermelho, FICA | OU SAI? ----------
y, x = np.mgrid[0:H, 0:W]
corte = 640 + (y - H / 2) * 0.18
az = np.dstack([10 + 0 * x, 50 + 0 * x, 110 + 0 * x]); vm = np.dstack([120 + 0 * x, 8 + 0 * x, 14 + 0 * x])
g = np.clip(1 - np.sqrt(((x - 320) / 600) ** 2 + ((y - 360) / 450) ** 2), 0, 1)[..., None]
g2 = np.clip(1 - np.sqrt(((x - 980) / 600) ** 2 + ((y - 360) / 450) ** 2), 0, 1)[..., None]
az = az + g * np.array([40, 110, 150]); vm = vm + g2 * np.array([130, 20, 20])
m = (x < corte)[..., None]
c = Image.fromarray(np.clip(np.where(m, az, vm), 0, 255).astype(np.uint8)).convert('RGBA')
e1 = escudo('E01_city.png', 300); e1.putalpha(e1.getchannel('A').point(lambda v: v * 0.35)); c.alpha_composite(e1, (60, 330))
e2 = escudo('E05_real.png', 300); e2.putalpha(e2.getchannel('A').point(lambda v: v * 0.35)); c.alpha_composite(e2, (W - e2.width - 50, 330))
d = ImageDraw.Draw(c)
d.line([(640 - 360 * 0.18 - 5, 0), (640 + 360 * 0.18 + 5, H)], fill=(255, 255, 255), width=10)
h = recorte('F01.png', 700)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 255, 255))
c.alpha_composite(h2, ((W - h2.width) // 2 + 60, H - h2.height + pad + 60))
c = vinheta(c, 0.6)
t1 = texto('FICA', 170, (255, 255, 255)); t2 = texto('OU SAI?', 150, (255, 212, 0))
c.alpha_composite(t1, (40, 40)); c.alpha_composite(t2, (W - t2.width - 30, 50))
c = grao(c, 6); c.convert('RGB').save('capa_D.png')

# ---------- E: colagem de papel (estilo do vídeo) ----------
rng = np.random.default_rng(5)
n = cv2.resize(cv2.GaussianBlur(rng.random((H // 6, W // 6)), (0, 0), 2), (W, H))[..., None]
kraft = np.array([168, 128, 84]) * (0.85 + 0.3 * n) + rng.normal(0, 6, (H, W, 1))
c = Image.fromarray(np.clip(kraft, 0, 255).astype(np.uint8)).convert('RGBA')
# polaroid do Haaland
foto = Image.open(IMG + 'F01_city_serio.jpg').convert('RGB')
fw, fh = foto.size; foto = foto.crop((int(fw * 0.25), 0, int(fw * 0.8), int(fh * 0.95)))
foto = ImageEnhance.Contrast(foto.resize((560, int(560 * foto.height / foto.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 100, 2))).enhance(1.1)
pol = Image.new('RGBA', (foto.width + 40, foto.height + 120), (248, 246, 240, 255)); pol.paste(foto, (20, 20))
ImageDraw.Draw(pol).text((pol.width // 2, foto.height + 70), 'Erling, 2034', font=ImageFont.truetype(TIPO + 'PermanentMarker-Regular.ttf', 44), fill=(30, 30, 40), anchor='mm')
pol = pol.rotate(-6, Image.BICUBIC, expand=True)
sombra_em(c, pol, W - pol.width - 30, 45)
# fita adesiva
fita = Image.new('RGBA', (180, 50), (235, 228, 200, 170)).rotate(12, expand=True); c.alpha_composite(fita, (W - pol.width // 2 - 120, 30))
# escudo do City em papel recortado com carimbo
e = escudo('E01_city.png', 290)
borda = Image.new('RGBA', (e.width + 30, e.height + 30)); a = np.array(e.getchannel('A'))
a = cv2.dilate(np.pad(a, 15), np.ones((25, 25), np.uint8)); borda.putalpha(Image.fromarray(a))
bb = Image.new('RGBA', borda.size, (250, 250, 250, 255)); bb.putalpha(borda.getchannel('A')); bb.alpha_composite(e, (15, 15))
bb = bb.rotate(8, Image.BICUBIC, expand=True); sombra_em(c, bb, 120, 330)
# carimbo vermelho
fc = ImageFont.truetype(INTER, 78); txt = 'REBAIXADO?'; b = fc.getbbox(txt)
cb = Image.new('RGBA', (b[2] - b[0] + 60, b[3] - b[1] + 50))
dc = ImageDraw.Draw(cb); dc.rectangle([4, 4, cb.width - 5, cb.height - 5], outline=(200, 20, 30, 235), width=9)
dc.text((30 - b[0], 25 - b[1]), txt, font=fc, fill=(200, 20, 30, 235))
ruido = Image.fromarray((rng.random((cb.height, cb.width)) > 0.18).astype(np.uint8) * 255)
cb.putalpha(ImageChops.multiply(cb.getchannel('A'), ruido))
cb = cb.resize((int(cb.width * 0.85), cb.height)).rotate(-14, Image.BICUBIC, expand=True); c.alpha_composite(cb, (40, 470))
# texto: marca-texto
t1 = texto('E O HAALAND?', 120, (255, 255, 255))
mk = Image.new('RGBA', (t1.width - 10, 80), (255, 220, 0, 230)); c.alpha_composite(mk.rotate(-1.5, expand=True), (30, 160))
c.alpha_composite(t1, (30, 90))

c = vinheta(c, 0.5); c = grao(c, 6); c.convert('RGB').save('capa_E.png')

# ---------- F: 2034 dourado gigante atrás, SEM SAÍDA ----------
c = Image.fromarray(np.clip(np.dstack([8 + 30 * g2[..., 0], 10 + 25 * g2[..., 0], 16 + 30 * g2[..., 0]]) * 1.0, 0, 255).astype(np.uint8)).convert('RGBA')
fn = ImageFont.truetype(TIPO + 'Anton-Regular.ttf', 620); b = fn.getbbox('2034')
num = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40)); ImageDraw.Draw(num).text((20 - b[0], 20 - b[1]), '2034', font=fn, fill=255)
num = num.resize((W + 40, int(num.height * (W + 40) / num.width)))
gy = np.linspace(0, 1, num.height)[:, None, None]
ouro = (np.array([255, 225, 130]) * (1 - gy) + np.array([150, 95, 20]) * gy) * np.ones((1, num.width, 1))
brilho = np.exp(-((np.arange(num.width)[None, :] - num.width * 0.35) / 120.0) ** 2)[..., None] * 60
ouro = np.clip(ouro + brilho, 0, 255)
nim = Image.fromarray(ouro.astype(np.uint8)).convert('RGBA'); nim.putalpha(num.point(lambda v: v * 0.9))
glow = Image.new('RGBA', nim.size, (255, 180, 40, 0)); glow.putalpha(num.filter(ImageFilter.GaussianBlur(25)).point(lambda v: v * 0.5))
c.alpha_composite(glow, (-20, (H - nim.height) // 2 - 30)); c.alpha_composite(nim, (-20, (H - nim.height) // 2 - 30))
h = recorte('F02b.png', 1250)
h2, pad = contorno_luz(h, 8, (255, 255, 255), (255, 200, 80))
c.alpha_composite(h2, ((W - h2.width) // 2 + 40, -pad + 60))
c = vinheta(c, 0.8)
fs = texto('SEM SAÍDA', 150, (255, 255, 255), contorno=12)
tj = Image.new('RGBA', (fs.width + 30, fs.height - 20), (220, 20, 30, 255)).rotate(-2, expand=True)
sombra_em(c, tj, (W - tj.width) // 2, H - tj.height - 25)
c.alpha_composite(fs, ((W - fs.width) // 2 + 10, H - fs.height - 25))
c = grao(c, 6); c.convert('RGB').save('capa_F.png')

s = Image.new('RGB', (W, H * 3))
for i, k in enumerate('DEF'): s.paste(Image.open(f'capa_{k}.png'), (0, H * i))
s.resize((W // 2, H * 3 // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/def.jpg')
