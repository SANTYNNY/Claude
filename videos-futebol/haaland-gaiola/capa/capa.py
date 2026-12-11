# Capa "O City pode cair, e o Haaland vai junto?" - 2 versões 1280x720
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
P = sys.argv[1]            # pasta dos recortes (F01.png...)
IMG = '../imagens/'
W, H = 1280, 720
INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
LOGO = Image.open(IMG + 'LOGO_canetando_extraida.png').convert('RGBA')

def texto(txt, alt, cor, comp=0.8, contorno=10):
    f = ImageFont.truetype(INTER, alt)
    b = f.getbbox(txt)
    w, h = b[2] - b[0] + 2 * contorno + 20, b[3] - b[1] + 2 * contorno + 20
    im = Image.new('RGBA', (w, h))
    ImageDraw.Draw(im).text((contorno + 10 - b[0], contorno + 10 - b[1]), txt, font=f, fill=cor,
                            stroke_width=contorno, stroke_fill=(0, 0, 0))
    im = im.resize((int(w * comp), h), Image.LANCZOS)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(8)))
    out = Image.new('RGBA', (im.width + 16, im.height + 16)); out.alpha_composite(sh, (12, 12)); out.alpha_composite(im, (0, 0))
    return out

def recorte(nome, alt, crop=None):
    im = Image.open(P + '/' + nome).convert('RGBA')
    if crop: im = im.crop(crop)
    bb = im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox(); im = im.crop(bb)
    im = im.resize((int(im.width * alt / im.height), alt), Image.LANCZOS)
    rgb = im.convert('RGB').filter(ImageFilter.UnsharpMask(3, 110, 2))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(1.25)).enhance(1.12)
    rgb.putalpha(im.getchannel('A')); return rgb

def contorno_luz(im, larg, cor, glow):
    a = np.array(im.getchannel('A'))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * larg + 1, 2 * larg + 1))
    d = cv2.dilate(a, k)
    pad = 60
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad))
    g = np.zeros((out.height, out.width), np.uint8); g[pad:-pad, pad:-pad] = d
    gl = cv2.GaussianBlur(g, (0, 0), 22)
    out.alpha_composite(Image.fromarray(np.dstack([np.full_like(g, c) for c in glow] + [(gl * 0.9).astype(np.uint8)])))
    out.alpha_composite(Image.fromarray(np.dstack([np.full_like(g, c) for c in cor] + [g])))
    out.alpha_composite(im, (pad, pad)); return out, pad

def grao(c, forca=10):
    n = np.random.default_rng(3).normal(0, forca, (H, W, 1))
    a = np.clip(np.array(c.convert('RGB')).astype(float) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(a).convert('RGBA')

def vinheta(c, f=0.75):
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    m = np.clip(1 - (r - 0.55) * f, 0.25, 1)[..., None]
    return Image.fromarray((np.array(c.convert('RGB')) * m).astype(np.uint8)).convert('RGBA')

def logo(c):
    l = LOGO.copy(); l.thumbnail((150, 90)); c.alpha_composite(l, (W - l.width - 22, 18))

def fundo_vermelho():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W * 0.62) / 700) ** 2 + ((y - H * 0.45) / 500) ** 2)
    g = np.clip(1 - r, 0, 1) ** 1.4
    base = np.dstack([25 + 205 * g, 4 + 18 * g, 6 + 16 * g])
    rng = np.random.default_rng(1); fumo = cv2.GaussianBlur(rng.random((H // 8, W // 8)), (0, 0), 3)
    fumo = cv2.resize(fumo, (W, H))[..., None]
    base = base * (0.75 + 0.5 * fumo)
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

def escudo_rachado(tam, ang):
    e = Image.open(IMG + 'E01_city.png').convert('RGBA').resize((tam, tam), Image.LANCZOS)
    e = Image.fromarray(np.dstack([np.array(e.convert('L').convert('RGB')) * 0.85, np.array(e)[..., 3:]]).astype(np.uint8), 'RGBA') \
        if False else e
    d = ImageDraw.Draw(e)
    rng = np.random.default_rng(7)
    for x0, y0, dx, dy in [(0.52, 0.0, 0.03, 1), (0.53, 0.45, -1, 0.35), (0.55, 0.6, 1, 0.5)]:
        pts = [(x0 * tam, y0 * tam)]
        for k in range(9):
            px, py = pts[-1]
            pts.append((px + dx * tam / 9 + rng.normal(0, tam * 0.025), py + dy * tam / 9 + rng.normal(0, tam * 0.02)))
        d.line(pts, fill=(15, 8, 8, 255), width=max(6, tam // 45), joint='curve')
        d.line([(p[0] + 3, p[1] + 2) for p in pts], fill=(255, 255, 255, 90), width=2)
    a = e.getchannel('A'); e = e.rotate(ang, Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', e.size, (0, 0, 0, 0)); sh.putalpha(e.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.8))
    out = Image.new('RGBA', (e.width + 40, e.height + 40)); out.alpha_composite(sh, (24, 30)); out.alpha_composite(e, (0, 0))
    return out

# ---------- A: fundo vermelho, rosto grande, escudo rachado caindo ----------
c = fundo_vermelho()
esc = escudo_rachado(400, -24)
# riscos de queda acima do escudo
d = ImageDraw.Draw(c)
c.alpha_composite(esc, (60, 400))
h = recorte('F01.png', 760)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 60, 40))
c.alpha_composite(h2, (W - h2.width + 150, H - h2.height + pad + 70))
c = vinheta(c)
t1 = texto('ELE AFUNDA', 120, (255, 255, 255)); t2 = texto('JUNTO?', 175, (255, 212, 0))
c.alpha_composite(t1, (34, 30)); c.alpha_composite(t2, (40, 30 + t1.height - 28))
logo(c); c = grao(c, 7); c.convert('RGB').save('capa_A.png')

# ---------- B: estádio escuro, camisa 2034, grades douradas, tarja amarela ----------
st = Image.open(IMG + 'F24_real_x_city_2025.jpg').convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
st = ImageEnhance.Brightness(ImageEnhance.Color(st).enhance(0.5)).enhance(0.45)
azul = Image.new('RGB', (W, H), (20, 60, 120)); st = Image.blend(st, azul, 0.35)
c = st.convert('RGBA')
h = recorte('F02b.png', 1250)
h2, pad = contorno_luz(h, 8, (255, 255, 255), (110, 200, 255))
c.alpha_composite(h2, (W - h2.width + 90, -pad + 20))
# grades douradas na frente
gr = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(gr)
for x in [40, 165, 290, 415, 540, 650, 1180]:
    for k, (cc, ww) in enumerate([((90, 60, 10, 255), 26), ((220, 170, 50, 255), 18), ((255, 235, 150, 255), 5)]):
        d.line([(x + k * 2, 0), (x + k * 2, H)], fill=cc, width=ww)
d.rectangle([0, H - 40, W, H - 14], fill=(200, 150, 40, 255)); d.rectangle([0, H - 36, W, H - 30], fill=(255, 230, 140, 255))
sh = Image.new('RGBA', (W, H)); sh.putalpha(gr.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.6))
c.alpha_composite(sh, (10, 8)); c.alpha_composite(gr)
c = vinheta(c, 0.9)
t1 = texto('PRESO', 190, (255, 255, 255))
c.alpha_composite(t1, (30, 60))
ft = ImageFont.truetype(INTER, 110); tj = 'ATÉ 2034'; b = ft.getbbox(tj)
tar = Image.new('RGBA', (b[2] - b[0] + 60, b[3] - b[1] + 44), (255, 212, 0, 255))
ImageDraw.Draw(tar).text((30 - b[0], 22 - b[1]), tj, font=ft, fill=(0, 0, 0))
tar = tar.resize((int(tar.width * 0.8), tar.height), Image.LANCZOS).rotate(3, Image.BICUBIC, expand=True)
shd = Image.new('RGBA', tar.size, (0, 0, 0, 0)); shd.putalpha(tar.getchannel('A').filter(ImageFilter.GaussianBlur(8)))
c.alpha_composite(shd, (52, 60 + t1.height + 2)); c.alpha_composite(tar, (40, 60 + t1.height - 12))
logo(c); c = grao(c, 6); c.convert('RGB').save('capa_B.png')

for n in 'AB':
    Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS).save(f'capa_{n}_celular.png')
