# N1-N3: capas novas do Haaland modeladas na pesquisa de capas virais (17/12/2026)
# Título: "Como o Guardiola PRENDEU o Haaland Num Time Que Pode Ser Rebaixado"
# N1 = rosto gigante + 2 linhas (Daily Dose/Gustavo), N2 = metáfora no jogador (correntes + cadeado, "PEP CREATED A MONSTER"),
# N3 = cena do fim (Victorando "FIM": escudo rachado, jogador abatido)
import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1280, 720
INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
rng = np.random.default_rng(9)

def ruido(esc, seed=0):
    r = np.random.default_rng(seed); n = np.zeros((H, W))
    for k, a in [(esc, 1), (esc / 3, .5), (esc / 9, .25)]:
        s = r.random((int(H / k) + 2, int(W / k) + 2)); n += a * cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)
    n -= n.min(); return n / n.max()

def cola(c, img, x, y, blur=26, off=(18, 12), op=0.75):
    lay = Image.new('RGBA', (W, H)); lay.paste(img, (int(x), int(y)), img)
    m = lay.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op)
    sh = Image.new('RGBA', (W, H)); sh.putalpha(m); sh2 = Image.new('RGBA', (W, H)); sh2.paste(sh, off)
    c.alpha_composite(sh2); c.alpha_composite(lay)

def recorte(nome, s, crop=None, cor=1.25):
    p = Image.open(f'../recortes/{nome}.png').convert('RGBA')
    if crop: p = p.crop(crop)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    rgb = p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 160, 2))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(cor)).enhance(1.12)
    rgb.putalpha(p.getchannel('A')); return rgb

def rim(p, cor_e, cor_d, forca=1.3):
    a = np.array(p.getchannel('A')).astype(float) / 255
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3)), iterations=12).astype(float)
    b = np.clip(a - cv2.GaussianBlur(er, (0, 0), 8), 0, 1)
    xs = np.linspace(0, 1, p.width)[None, :, None]
    arr = np.array(p.convert('RGB')).astype(float) + b[..., None] * ((1 - xs) * np.array(cor_e) + xs * np.array(cor_d)) * forca
    o = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); o.putalpha(p.getchannel('A')); return o

def contorno_luz(p, larg, cor, glow):
    a = np.array(p.getchannel('A'))
    d = cv2.dilate((a > 40).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (larg * 2 + 1,) * 2))
    g = cv2.GaussianBlur(d.astype(float), (0, 0), larg * 2.5)
    out = Image.new('RGBA', p.size)
    gl = Image.new('RGBA', p.size, glow + (0,)); gl.putalpha(Image.fromarray((np.clip(g * 1.6, 0, 1) * 255).astype(np.uint8)))
    br = Image.new('RGBA', p.size, cor + (0,)); br.putalpha(Image.fromarray(d * 255))
    out.alpha_composite(gl); out.alpha_composite(br); out.alpha_composite(p); return out

def txt(s, alt, cor, comp=0.86, borda=0):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(s, stroke_width=borda)
    im = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), s, font=f, fill=cor, stroke_width=borda, stroke_fill=(0, 0, 0))
    return im.resize((int(im.width * comp), im.height), Image.LANCZOS)

def sombra_txt(c, im, x, y, blur=14, op=0.9, off=(5, 9)):
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op))
    c.alpha_composite(sh, (int(x + off[0]), int(y + off[1]))); c.alpha_composite(im, (int(x), int(y)))

def linhas(c, ls, cx, y0, larg_max=600):
    y = y0
    for s, alt, cor in ls:
        t = txt(s, alt, cor)
        if t.width > larg_max: t = t.resize((larg_max, int(t.height * larg_max / t.width)), Image.LANCZOS)
        sombra_txt(c, t, cx - t.width / 2, y); y += t.height - 34

def fundo_liso(cor_centro, cor_borda, cx=420, cy=330, glow=None):
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.clip(np.sqrt(((xx - cx) / 900) ** 2 + ((yy - cy) / 600) ** 2), 0, 1)
    a = np.array(cor_centro) * (1 - r[..., None]) + np.array(cor_borda) * r[..., None]
    if glow:
        for gx, gy, gc, gr in glow: a += (np.clip(1 - np.sqrt((xx - gx) ** 2 + (yy - gy) ** 2) / gr, 0, 1) ** 2)[..., None] * np.array(gc)
    a *= (0.85 + 0.25 * ruido(40, 4))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def acabar(c, sat=1.0):
    a = np.array(c.convert('RGB')).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    a *= (1 - 0.45 * np.clip(np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2) - .35, 0, 1))[..., None]
    a += rng.normal(0, 3.5, (H, W, 3))
    return ImageEnhance.Color(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))).enhance(sat)

# ---------- corrente e cadeado desenhados (N2)
def elo(w, h, vertical):
    s = 4; im = Image.new('RGBA', (w * s, h * s)); d = ImageDraw.Draw(im); t = int(min(w, h) * s * 0.26)
    d.rounded_rectangle((t // 2, t // 2, w * s - t // 2, h * s - t // 2), radius=min(w, h) * s // 2, outline=(70, 72, 78, 255), width=t)
    d.rounded_rectangle((t // 2 + t // 4, t // 2 + t // 5, w * s - t // 2 - t // 4, h * s - t // 2 - t // 3), radius=min(w, h) * s // 2, outline=(205, 208, 215, 255), width=max(2, t // 3))
    d.rounded_rectangle((t // 2 + t // 3, t // 2 + t // 3, w * s - t // 2 - t // 3, h * s // 2), radius=min(w, h) * s // 2, outline=(250, 250, 255, 200), width=max(2, t // 6))
    im = im.resize((w, h), Image.LANCZOS)
    return im if not vertical else im
def corrente(c, p0, p1, tam=74):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); dist = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    n = int(dist / (tam * 0.62)); lay = Image.new('RGBA', (W, H))
    for k in range(n + 1):
        x = p0[0] + (p1[0] - p0[0]) * k / n; y = p0[1] + (p1[1] - p0[1]) * k / n
        e = elo(tam, int(tam * 0.58), False) if k % 2 == 0 else elo(tam, int(tam * 0.26), False)
        e = e.rotate(-math.degrees(ang), expand=True, resample=Image.BICUBIC)
        lay.alpha_composite(e, (int(x - e.width / 2), int(y - e.height / 2)))
    cola(c, lay, 0, 0, blur=10, off=(8, 12), op=.85)
def cadeado(c, cx, cy, tam=190):
    s = 3; w, h = tam, int(tam * 1.25); im = Image.new('RGBA', (w * s, h * s)); d = ImageDraw.Draw(im)
    t = int(w * s * 0.13)
    d.arc((int(w * s * .2), 0, int(w * s * .8), int(h * s * .62)), 180, 360, fill=(170, 172, 180, 255), width=t)
    d.line((int(w * s * .2) + t // 2, int(h * s * .31), int(w * s * .2) + t // 2, int(h * s * .5)), fill=(170, 172, 180, 255), width=t)
    d.line((int(w * s * .8) - t // 2, int(h * s * .31), int(w * s * .8) - t // 2, int(h * s * .5)), fill=(170, 172, 180, 255), width=t)
    body = (0, int(h * s * .42), w * s, h * s)
    d.rounded_rectangle(body, radius=int(w * s * .12), fill=(214, 168, 40, 255))
    grad = Image.new('RGBA', im.size); gd = ImageDraw.Draw(grad)
    for yy in range(body[1], body[3]):
        k = (yy - body[1]) / (body[3] - body[1]); gd.line((0, yy, w * s, yy), fill=(255, 240, 160, int(120 * (1 - k) ** 2)) if k < .5 else (60, 30, 0, int(140 * (k - .5) * 2)))
    m = Image.new('L', im.size); ImageDraw.Draw(m).rounded_rectangle(body, radius=int(w * s * .12), fill=255)
    im.paste(Image.alpha_composite(im, grad), (0, 0), m)
    kx, ky = w * s // 2, int(h * s * .68)
    d.ellipse((kx - t * .55, ky - t * .55, kx + t * .55, ky + t * .55), fill=(25, 15, 5, 255)); d.polygon([(kx - t * .3, ky), (kx + t * .3, ky), (kx + t * .18, ky + t * 1.4), (kx - t * .18, ky + t * 1.4)], fill=(25, 15, 5, 255))
    im = im.resize((w, h), Image.LANCZOS).rotate(-8, expand=True, resample=Image.BICUBIC)
    cola(c, im, cx - im.width / 2, cy - im.height / 2, blur=14, off=(10, 14), op=.85)

def escudo_rachado(tam, ang):
    e = Image.open('../imagens/E01_city.png').convert('RGBA').resize((tam, tam), Image.LANCZOS)
    e = ImageEnhance.Brightness(e).enhance(.8); d = ImageDraw.Draw(e); r = np.random.default_rng(7)
    for x0, y0, dx, dy in [(0.52, 0.0, 0.03, 1), (0.53, 0.45, -1, 0.35), (0.55, 0.6, 1, 0.5), (0.5, 0.3, 0.6, -0.5)]:
        pts = [(x0 * tam, y0 * tam)]
        for k in range(9):
            px, py = pts[-1]; pts.append((px + dx * tam / 9 + r.normal(0, tam * .025), py + dy * tam / 9 + r.normal(0, tam * .02)))
        d.line(pts, fill=(12, 6, 6, 255), width=max(6, tam // 40), joint='curve'); d.line([(p[0] + 3, p[1] + 2) for p in pts], fill=(255, 255, 255, 90), width=2)
    e.putalpha(Image.open('../imagens/E01_city.png').convert('RGBA').resize((tam, tam), Image.LANCZOS).getchannel('A'))
    return e.rotate(ang, Image.BICUBIC, expand=True)

def N1(saida):
    c = fundo_liso((40, 44, 56), (8, 9, 14), cx=380, glow=[(360, 300, (60, 110, 170), 620)])
    p = rim(recorte('H3', 1.5, (330, 0, 900, 608), cor=1.1), (120, 190, 255), (255, 60, 50))
    cola(c, p, -60, H - p.height + 150, blur=30, off=(24, 0), op=.75)
    linhas(c, [('SEM SAÍDA', 170, (255, 255, 255)), ('ATÉ 2034', 200, (240, 22, 30))], 950, 170, 640)
    acabar(c, 1.05).save(saida)

def N2(saida):
    c = fundo_liso((34, 30, 32), (6, 6, 8), cx=420, glow=[(420, 280, (90, 40, 30), 600)])
    p = rim(recorte('H3', 1.5, (330, 0, 900, 608), cor=1.1), (255, 200, 120), (255, 60, 50))
    cola(c, p, -40, H - p.height + 150, blur=30, off=(24, 0), op=.75)
    corrente(c, (-20, 590), (760, 760), 100); corrente(c, (-20, 780), (760, 560), 100)
    cadeado(c, 370, 640, 190)
    linhas(c, [('OBRA', 160, (255, 255, 255)), ('DO PEP', 190, (240, 22, 30))], 960, 170)
    acabar(c, 1.05).save(saida)

def N3(saida):
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3)) + np.array([20, 4, 6])
    gl = np.clip(1 - np.sqrt(((xx - 820) / 720) ** 2 + ((yy - 330) / 470) ** 2), 0, 1) ** 1.5
    a += gl[..., None] * np.array([200, 18, 24]); a *= (0.78 + 0.35 * ruido(50, 3))[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    e = escudo_rachado(430, 14); cola(c, e, 10, 280, blur=22, off=(14, 18))
    t = txt('ACABOU?', 180, (255, 255, 255), comp=.78)
    tt = np.array(t).astype(float); tt[..., :3] *= np.linspace(1, .75, t.height)[:, None, None]; t = Image.fromarray(tt.astype(np.uint8))
    sombra_txt(c, t, 20, 6, blur=20)
    p = contorno_luz(recorte('H2', 1.1, None, cor=1.15), 9, (255, 255, 255), (255, 50, 40))
    cola(c, p, W - p.width + 330, H - p.height + 20, blur=30, off=(-20, 10))
    acabar(c, 1.0).save(saida)

N1('capa_N1.png'); N2('capa_N2.png'); N3('capa_N3.png')
cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['N1', 'N2', 'N3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_N_celular.png')
