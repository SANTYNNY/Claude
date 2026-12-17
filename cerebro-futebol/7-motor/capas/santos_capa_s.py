# Capas do vídeo Santos 2027. S1 = Victorando (modelo do vídeo), S2 = "HOW BAD?", S3 = Gustavo Marques (caixa preta).
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W, H = 1280, 720
INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
R = '../recortes/'; I = '../imagens/'
rng = np.random.default_rng(5)
FOTO = Image.open(I + 'F02_neymar_comemora.jpg').convert('RGB')
CUT = Image.open(R + 'F02_neymar_comemora.png').convert('RGBA')
_m = cv2.dilate((np.array(CUT.getchannel('A')) > 10).astype(np.uint8) * 255, np.ones((61, 61), np.uint8))
_p = cv2.inpaint(cv2.resize(np.array(FOTO), (500, 333)), cv2.resize(_m, (500, 333)), 10, cv2.INPAINT_TELEA)
FUNDO = Image.fromarray(cv2.resize(_p, (2000, 1333), interpolation=cv2.INTER_CUBIC))   # torcida sem o Neymar

def ruido(esc, seed=0):
    r = np.random.default_rng(seed); n = np.zeros((H, W))
    for k, a in [(esc, 1), (esc / 3, .5), (esc / 9, .25)]:
        s = r.random((int(H / k) + 2, int(W / k) + 2)); n += a * cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)
    n -= n.min(); return n / n.max()

def cola(c, img, x, y, blur=26, off=(18, 12), op=0.75):
    lay = Image.new('RGBA', (W, H)); lay.paste(img, (int(x), int(y)), img)
    m = lay.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op)
    sh = Image.new('RGBA', (W, H)); sh.putalpha(m); sh2 = Image.new('RGBA', (W, H)); sh2.paste(sh, off); c.alpha_composite(sh2); c.alpha_composite(lay)   # sem dar a volta na borda

def vivo(p):
    rgb = p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 150, 2))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(1.25)).enhance(1.12)
    rgb.putalpha(p.getchannel('A')); return rgb

def contorno_luz(p, larg, cor, glow):
    a = np.array(p.getchannel('A'))
    d = cv2.dilate((a > 40).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (larg * 2 + 1,) * 2))
    g = cv2.GaussianBlur(d.astype(float), (0, 0), larg * 2.5)
    out = Image.new('RGBA', p.size)
    gl = Image.new('RGBA', p.size, glow + (0,)); gl.putalpha(Image.fromarray((np.clip(g * 1.6, 0, 1) * 255).astype(np.uint8)))
    br = Image.new('RGBA', p.size, cor + (0,)); br.putalpha(Image.fromarray(d * 255))
    out.alpha_composite(gl); out.alpha_composite(br); out.alpha_composite(p); return out

def neymar(s, crop=None):
    p = CUT if crop is None else CUT.crop(crop)
    return vivo(p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS))

def txt(s, alt, cor, comp=0.86, borda=0, cor_b=(0, 0, 0)):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(s, stroke_width=borda)
    im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), s, font=f, fill=cor, stroke_width=borda, stroke_fill=cor_b)
    return im.resize((int(im.width * comp), im.height), Image.LANCZOS)

def sombra_txt(c, im, x, y, blur=14, op=0.85, off=(4, 8)):
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op))
    c.alpha_composite(sh, (int(x + off[0]), int(y + off[1]))); c.alpha_composite(im, (int(x), int(y)))

def acabar(c, sat=1.0):
    a = np.array(c.convert('RGB')).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    a *= (1 - 0.45 * np.clip(np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2) - .35, 0, 1))[..., None]
    a = 255 * (a / 255) ** 0.95 + rng.normal(0, 3.5, (H, W, 3))
    return ImageEnhance.Color(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))).enhance(sat)

def escudo(alt):
    e = Image.open(I + 'escudo_santos.png').convert('RGBA'); return e.resize((int(e.width * alt / e.height), alt), Image.LANCZOS)

# ---------- S1: Victorando (fundo vermelho escuro com brilho, recorte com contorno branco + glow, palavra gigante atrás)
def S1(saida, palavra, emb):
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3)) + np.array([22, 4, 6])
    gl = np.clip(1 - np.sqrt(((xx - 700) / 700) ** 2 + ((yy - 300) / 460) ** 2), 0, 1) ** 1.6
    a += gl[..., None] * np.array([210, 20, 26])
    ang = np.arctan2(yy + 200, xx - 700); a += ((np.sin(ang * 30) * .5 + .5) ** 8 * gl)[..., None] * np.array([90, 20, 10])
    a *= (0.78 + 0.35 * ruido(50, 3))[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    g = txt(palavra, 280, (255, 255, 255), comp=0.8)                      # palavra gigante atrás, cortada pelo jogador
    gr = np.array(g).astype(float); hh = np.linspace(1, .72, g.height)[:, None]
    gr[..., :3] *= hh[..., None]; g = Image.fromarray(gr.astype(np.uint8))
    sombra_txt(c, g, 20, 20, blur=22, op=.9)
    p = contorno_luz(neymar(0.95, (330, 70, 1780, 830)), 10, (255, 255, 255), (255, 60, 50))
    cola(c, p, 1520 - p.width, H - p.height + 30, blur=30, off=(0, 14))
    e = contorno_luz(vivo(escudo(190)), 6, (255, 255, 255), (255, 40, 40)); cola(c, e.rotate(-8, expand=True, resample=Image.BICUBIC), 40, 470)
    if emb:
        t = txt(emb, 84, (255, 255, 255), comp=.86); tb = Image.new('RGBA', (t.width + 30, t.height - 6), (225, 18, 28, 255))
        tb.alpha_composite(t, (15, -3)); tb = tb.rotate(4, expand=True, resample=Image.BICUBIC); cola(c, tb, 300, 300, blur=12, off=(8, 8))
    acabar(c, 1.05).save(saida)

# ---------- S2: "HOW BAD?" (foto real, torcida escura desfocada, rosto enorme, 2 linhas branco + vermelho)
def S2(saida, l1, l2):
    fs = 1.05; f = FUNDO.resize((int(2000 * fs * .64), int(1333 * fs * .64)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(7))
    c = Image.new('RGB', (W, H)); c.paste(f, ((W - f.width) // 2, -20))
    a = np.array(c).astype(float) * np.array([0.55, 0.62, 0.78]) * 0.8
    yy, xx = np.mgrid[0:H, 0:W]
    a *= (1 - 0.5 * np.clip(np.sqrt(((xx - 880) / 900) ** 2 + ((yy - 300) / 520) ** 2), 0, 1))[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    p = neymar(1.25, (880, 80, 1500, 700))        # do peito para cima, braço esquerdo dele cortado
    pa = np.array(p).astype(float); pa[..., 0] *= 1.04; p = Image.fromarray(np.clip(pa, 0, 255).astype(np.uint8))
    cola(c, p, W - p.width + 40, H - p.height + 60, blur=30, off=(-24, 0), op=.7)
    y = 170
    for s, alt, cor in [(l1, 170, (255, 255, 255)), (l2, 190, (240, 22, 30))]:
        t = txt(s, alt, cor, comp=.9)
        if t.width > 620: t = t.resize((620, int(t.height * 620 / t.width)), Image.LANCZOS)
        sombra_txt(c, t, 330 - t.width / 2, y); y += t.height - 30
    acabar(c).save(saida)

# ---------- S3: Gustavo Marques (rosto perto + caixa preta com linha amarela e linha branca)
def S3(saida, amarela, branca):
    fs = .66; f = FUNDO.resize((int(2000 * fs), int(1333 * fs)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
    c = Image.new('RGB', (W, H)); c.paste(f, (-30, -60))
    a = np.array(ImageEnhance.Color(c).enhance(.25)).astype(float) * .5
    c = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    p = neymar(1.45, (840, 90, 1400, 640))
    cola(c, p, -20, H - p.height + 120, blur=30, off=(24, 0), op=.7)
    l1 = txt(amarela, 78, (255, 214, 0), comp=.84); l2 = txt(branca, 88, (255, 255, 255), comp=.84)
    bw = max(l1.width, l2.width) + 50; bh = l1.height + l2.height - 10
    bx, by = W - bw - 40, 330
    cx = Image.new('RGBA', (bw, bh), (0, 0, 0, 235)); cola(c, cx, bx, by, blur=18, off=(10, 10))
    c.alpha_composite(l1, (bx + (bw - l1.width) // 2, by - 2)); c.alpha_composite(l2, (bx + (bw - l2.width) // 2, by + l1.height - 16))
    e = vivo(escudo(150)); cola(c, e, bx + bw - e.width - 10, by - e.height - 30)
    acabar(c, 1.05).save(saida)

S1('capa_S1.png', 'MEDO', '2027')
S2('capa_S2.png', 'AGORA', 'É SÉRIO?')
S3('capa_S3.png', 'QUASE CAIU...', 'AGORA ASSUSTA')
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['S1', 'S2', 'S3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_S_celular.png')
