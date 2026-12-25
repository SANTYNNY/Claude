# Capas "O QUE ACONTECEU COM OS COMPANHEIROS DO NEYMAR NO SANTOS?" (1280x720, sem logo)
# C1: tela dividida 2010 | HOJE (Gustavo Marques)   C2: "QUEM VINGOU?" (modelo HOW BAD?)   C3: "15 DESTINOS" (Victorando, elenco)
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H = 1280, 720
INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FOT = '../imagens/fotos/'; CUT = '../recortes/3d/'
rng = np.random.default_rng(5)

def foto(n): return Image.open(FOT + n + '.jpg').convert('RGB')
def vivo(im, sat=1.3, con=1.12):
    im = im.filter(ImageFilter.UnsharpMask(3, 140, 2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(con)
def cobrir(im, w, h, fx=0.5, fy=0.4, z=1.0):
    s = max(w / im.width, h / im.height) * z
    r = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int(min(max(fx * r.width - w / 2, 0), r.width - w)); y = int(min(max(fy * r.height - h / 2, 0), r.height - h))
    return r.crop((x, y, x + w, y + h))
def recorte(n, alt):
    im = Image.open(CUT + n + '.png').convert('RGBA')
    im = im.crop(im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox())
    im = im.resize((int(im.width * alt / im.height), alt), Image.LANCZOS)
    rgb = vivo(im.convert('RGB')); rgb.putalpha(im.getchannel('A')); return rgb
def contorno(im, larg=9, cor=(255, 255, 255), glow=(255, 40, 40)):
    a = np.array(im.getchannel('A')); pad = 60
    d = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * larg + 1, 2 * larg + 1)))
    g = np.zeros((im.height + 2 * pad, im.width + 2 * pad), np.uint8); g[pad:-pad, pad:-pad] = d
    out = Image.new('RGBA', g.shape[::-1])
    gl = cv2.GaussianBlur(g, (0, 0), 24)
    out.alpha_composite(Image.fromarray(np.dstack([np.full_like(g, c) for c in glow] + [(gl * 0.85).astype(np.uint8)])))
    out.alpha_composite(Image.fromarray(np.dstack([np.full_like(g, c) for c in cor] + [g])))
    out.alpha_composite(im, (pad, pad)); return out, pad
def sombra(c, lay, blur=26, off=(18, 10), op=0.7):
    a = lay.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sh.putalpha(a)
    tmp = Image.new('RGBA', c.size); tmp.alpha_composite(sh, (max(0, off[0]), max(0, off[1])))
    c.alpha_composite(tmp)
def cola(c, im, x, y, sh=True):
    lay = Image.new('RGBA', c.size); lay.alpha_composite(im, (int(x), int(y)))
    if sh: sombra(c, lay)
    c.alpha_composite(lay)
def texto(s, alt, cor, comp=0.82, st=0, maxw=None):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(s, stroke_width=st)
    im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), s, font=f, fill=cor, stroke_width=st, stroke_fill=(0, 0, 0))
    im = im.resize((int(im.width * comp), im.height), Image.LANCZOS)
    if maxw and im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.9)))
    out = Image.new('RGBA', (im.width + 14, im.height + 14)); out.alpha_composite(sh, (8, 10)); out.alpha_composite(im); return out
def final(c, nome):
    a = np.array(c.convert('RGB')).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= np.clip(1 - (r - 0.7) * 0.6, 0.55, 1)[..., None]
    a += rng.normal(0, 3.5, a.shape)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(nome)
def tag(s, alt, fundo, cor):
    t = texto(s, alt, cor, st=0); im = Image.new('RGBA', (t.width + 30, t.height + 6), fundo + (255,)); im.alpha_composite(t, (15, 0)); return im
def xis(c, cx, cy, r, cor=(235, 20, 30), w=16):
    d = ImageDraw.Draw(c); d.line([cx - r, cy - r, cx + r, cy + r], fill=cor, width=w); d.line([cx - r, cy + r, cx + r, cy - r], fill=cor, width=w)
def check(c, cx, cy, r, cor=(40, 210, 70), w=16):
    ImageDraw.Draw(c).line([cx - r, cy, cx - r * 0.3, cy + r * 0.7, cx + r, cy - r * 0.8], fill=cor, width=w, joint='curve')

# ---------- C1: 2010 | HOJE ----------
def c1():
    c = Image.new('RGBA', (W, H), (10, 10, 10, 255))
    esq = vivo(cobrir(foto('F02_neymar_ganso'), 640, 720, 0.5, 0.42, 1.0), 1.25, 1.1)
    c.paste(esq, (0, 0))
    hoje = [('F23_alex_sandro_danilo_selecao', 640, 300, 0.5, 0.33, 1.0, 0, 0, True),
            ('F29_andre_hoje', 320, 420, 0.52, 0.32, 1.25, 0, 300, False), ('F34_ze_love_hoje', 320, 420, 0.5, 0.3, 1.2, 320, 300, False)]
    for n, w, h, fx, fy, z, x, y, ok in hoje:
        im = cobrir(foto(n), w, h, fx, fy, z)
        im = vivo(im, 1.2, 1.08) if ok else ImageEnhance.Color(vivo(im, 1.0, 1.15)).enhance(0.15)
        c.paste(im, (640 + x, y))
    d = ImageDraw.Draw(c)
    d.rectangle([636, 0, 644, H], fill=(255, 210, 0)); d.rectangle([640, 296, W, 304], fill=(255, 210, 0)); d.rectangle([956, 300, 964, H], fill=(255, 210, 0))
    check(c, 1215, 70, 34); xis(c, 920, 360, 28); xis(c, 1240, 360, 28)
    cola(c, tag('2010', 70, (255, 210, 0), (0, 0, 0)), 30, 26)
    cola(c, tag('HOJE', 70, (230, 20, 30), (255, 255, 255)), 668, 26)
    # caixa preta embaixo (linha amarela + linha branca)
    l1 = texto('15 ANOS DEPOIS...', 78, (255, 210, 0), maxw=560); l2 = texto('O QUE SOBROU?', 78, (255, 255, 255), maxw=560)
    bw = max(l1.width, l2.width) + 50; bh = l1.height + l2.height - 10
    box = Image.new('RGBA', (bw, bh), (8, 8, 8, 238)); box.alpha_composite(l1, ((bw - l1.width) // 2, 0)); box.alpha_composite(l2, ((bw - l2.width) // 2, l1.height - 22))
    cola(c, box, 20, H - bh - 22)
    final(c, 'capa_C1.png')

# ---------- fundo de estádio à noite ----------
def estadio(cx=760):
    f = cobrir(Image.open('../imagens/ia/P01_vila_noite.jpg').convert('RGB'), W, H, 0.5, 0.45, 1.1).filter(ImageFilter.GaussianBlur(7))
    a = np.array(f).astype(float) * np.array([0.55, 0.66, 0.85]) * 0.8
    yy, xx = np.mgrid[0:H, 0:W]
    a *= (1 - 0.55 * np.clip(np.sqrt(((xx - cx) / 900) ** 2 + ((yy - 330) / 520) ** 2), 0, 1))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

# ---------- C2: QUEM VINGOU? ----------
def c2():
    c = estadio(900)
    p = recorte('F02_neymar_ganso', 770)
    cola(c, p, W / 2 - p.width / 2 - 10, H - 735)
    t1 = texto('QUEM', 165, (255, 255, 255), st=7); t2 = texto('VINGOU?', 165, (240, 22, 30), st=7)
    tw = t1.width + t2.width - 20; x = W / 2 - tw / 2
    cola(c, t1, x, H - t1.height - 10, False); cola(c, t2, x + t1.width - 20, H - t2.height - 10, False)
    final(c, 'capa_C2.png')

# ---------- C3: 15 DESTINOS (elenco sobre vermelho) ----------
def c3():
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((xx - W / 2) / 760) ** 2 + ((yy - H * 0.42) / 520) ** 2), 0, 1) ** 1.3
    c = Image.fromarray(np.dstack([20 + 210 * g, 3 + 20 * g, 5 + 18 * g]).astype(np.uint8)).convert('RGBA')
    lados = [('F29_andre_hoje', 470, -40, H - 470, True), ('F34_ze_love_hoje', 470, W - 470, H - 470, True)]
    for n, alt, x, y, pbk in lados:
        r = recorte(n, alt)
        if pbk: rgb = ImageEnhance.Color(r.convert('RGB')).enhance(0.1); rgb.putalpha(r.getchannel('A')); r = rgb
        o, pad = contorno(r, 6, (235, 235, 235), (120, 0, 0)); cola(c, o, x - pad, y - pad)
    n, pad = contorno(recorte('F03_neymar_2011', 660), 9)
    cola(c, n, W / 2 - n.width / 2 + 40, H - 660 - pad + 40)
    t = texto('15 DESTINOS', 150, (255, 255, 255), st=8, maxw=900); cola(c, t, W / 2 - t.width / 2, 18, False)
    final(c, 'capa_C3.png')

c1(); c2(); c3()
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['C1', 'C2', 'C3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_C_celular.png')
