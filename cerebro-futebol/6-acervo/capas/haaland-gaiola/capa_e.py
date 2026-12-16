# E1/E2/E3: foto frontal nova (H3) com mais textura, cor e sombra. Modelo Daily Dose + acabamento rico.
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W, H = 1280, 720
INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FOTO = Image.open('../imagens/H3_frontal.webp').convert('RGB')
CUT = Image.open('../recortes/H3.png').convert('RGBA')
_m = (np.array(CUT.getchannel('A')) > 10).astype(np.uint8) * 255
_m = cv2.dilate(_m, np.ones((41, 41), np.uint8)); _f = np.array(FOTO)
_p = cv2.inpaint(cv2.resize(_f, (540, 304)), cv2.resize(_m, (540, 304)), 12, cv2.INPAINT_TELEA)
FOTO = Image.fromarray(cv2.resize(_p, (1080, 608), interpolation=cv2.INTER_CUBIC))   # fundo sem a pessoa (sem rosto fantasma)
OLHO_E, OLHO_D = (500, 216), (576, 214)   # na foto original 1080x608
rng = np.random.default_rng(7)

def ruido(esc, seed=0):
    r = np.random.default_rng(seed); n = np.zeros((H, W))
    for k, a in [(esc, 1), (esc / 3, .5), (esc / 9, .25)]:
        s = r.random((int(H / k) + 2, int(W / k) + 2)); n += a * cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)
    n -= n.min(); return n / n.max()
GRUNGE = ruido(60, 1); POEIRA = (ruido(4, 2) > 0.78).astype(float)

def fundo(s, ox, oy, tons):
    # foto ampliada, desfocada e pintada em duas cores (esquerda/direita) + raios de luz + textura de concreto
    f = FOTO.resize((int(FOTO.width * s), int(FOTO.height * s)), Image.LANCZOS)
    c = Image.new('RGB', (W, H)); c.paste(f, (int(ox), int(oy)))
    if f.width + ox < W or ox > 0: c = Image.fromarray(cv2.resize(np.array(f), (W, H)))
    c = c.filter(ImageFilter.GaussianBlur(10))
    g = np.array(c.convert('L')).astype(float)[..., None] / 255
    xx = np.linspace(0, 1, W)[None, :, None]
    cor = np.array(tons[0]) * (1 - xx) + np.array(tons[1]) * xx
    a = g * cor * 1.6
    yy, xg = np.mgrid[0:H, 0:W]
    for cx, cy, cc, r in tons[2]:
        gl = np.clip(1 - np.sqrt((xg - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1) ** 2
        a += gl[..., None] * np.array(cc)
    ang = np.arctan2(yy - 0, xg - W / 2); raios = (np.sin(ang * 26) * 0.5 + 0.5) ** 6 * np.clip(1 - yy / H, 0, 1)
    a += raios[..., None] * 38
    a *= (0.82 + 0.3 * GRUNGE[..., None]); a += POEIRA[..., None] * 18
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def pessoa(s, ox, oy, rim_e, rim_d):
    p = CUT.resize((int(CUT.width * s), int(CUT.height * s)), Image.LANCZOS)
    rgb = p.convert('RGB').filter(ImageFilter.UnsharpMask(3, 140, 2))
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(1.25)).enhance(1.15)
    a = np.array(p.getchannel('A')).astype(float) / 255
    # luz de recorte colorida nas bordas (rim light)
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3)), iterations=14).astype(float)
    borda = np.clip(a - cv2.GaussianBlur(er, (0, 0), 9), 0, 1)
    xs = np.linspace(0, 1, p.width)[None, :]
    arr = np.array(rgb).astype(float)
    arr += borda[..., None] * ((1 - xs)[..., None] * np.array(rim_e) + xs[..., None] * np.array(rim_d)) * 1.2
    # sombra de contato embaixo/lado
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); out.putalpha(p.getchannel('A'))
    lay = Image.new('RGBA', (W, H)); lay.alpha_composite(out, (int(ox), int(oy))) if ox >= 0 and oy >= 0 else lay.paste(out, (int(ox), int(oy)), out)
    return lay

def sombra(c, lay, blur=28, off=(18, 14), op=0.75):
    m = lay.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(m)
    sh = ImageChops.offset(sh, *off); c.alpha_composite(sh)

def texto(s, alt, grad, comp=0.86, st=None, extr=(150, 10, 18), prof=10):
    # letra com degradê + textura arranhada + contorno preto + extrusão 3D + sombra
    f = ImageFont.truetype(INTER, alt); st = st or max(7, alt // 16)
    b = f.getbbox(s, stroke_width=st); w, h = b[2] - b[0] + 60, b[3] - b[1] + 60
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((30 - b[0], 30 - b[1]), s, font=f, fill=255)
    ms = Image.new('L', (w, h)); ImageDraw.Draw(ms).text((30 - b[0], 30 - b[1]), s, font=f, fill=255, stroke_width=st, stroke_fill=255)
    g = np.linspace(0, 1, h)[:, None, None]
    fill = np.array(grad[0]) * (1 - g) + np.array(grad[1]) * g
    fill = np.repeat(fill, w, 1)
    tex = cv2.resize(GRUNGE, (w, h))[..., None]; risco = (cv2.resize(ruido(2, 5), (w, h)) > .83)[..., None]
    fill = fill * (0.85 + 0.25 * tex) - risco * 45
    brilho = np.clip(1 - np.abs(g - 0.18) * 6, 0, 1) * 40; fill += brilho
    letra = Image.fromarray(np.clip(fill, 0, 255).astype(np.uint8)); letra.putalpha(m)
    tot = Image.new('RGBA', (w + prof + 30, h + prof + 30))
    for k in range(prof, 0, -1):
        e = Image.new('RGBA', (w, h), tuple(int(v * (0.55 + 0.45 * (1 - k / prof))) for v in extr) + (255,)); e.putalpha(ms); tot.alpha_composite(e, (k, k))
    con = Image.new('RGBA', (w, h), (12, 10, 12, 255)); con.putalpha(ms); tot.alpha_composite(con, (0, 0))
    tot.alpha_composite(letra, (0, 0))
    tot = tot.resize((int(tot.width * comp), tot.height), Image.LANCZOS)
    return tot

def cola(c, im, x, y, ancora='l', blur=16, op=0.8):
    if ancora == 'r': x -= im.width
    if ancora == 'm': x -= im.width // 2
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * op))
    c.alpha_composite(sh, (int(x) + 10, int(y) + 14)); c.alpha_composite(im, (int(x), int(y)))

def x_mao(c, cx, cy, r, larg=30):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    segs = [((cx - r, cy - r * .8), (cx + r, cy + r * .8)), ((cx + r, cy - r * .8), (cx - r, cy + r * .8))]
    for p0, p1 in segs: d.line([p0, p1], fill=(10, 8, 10, 255), width=larg + 12)
    for p0, p1 in segs: d.line([p0, p1], fill=(240, 22, 34, 255), width=larg)
    gl = lay.filter(ImageFilter.GaussianBlur(12)); c.alpha_composite(gl); c.alpha_composite(lay)

def acabamento(c, vin=0.55):
    a = np.array(c.convert('RGB')).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]; v = 1 - vin * np.clip(np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2) - .35, 0, 1)
    a *= v[..., None]
    a = 255 * (a / 255) ** 0.95                      # leve curva de contraste
    a += rng.normal(0, 5, a.shape)                   # grão
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def lugar(s, cx, cy):  # posição para o meio dos olhos cair em (cx, cy)
    mx, my = (OLHO_E[0] + OLHO_D[0]) / 2, (OLHO_E[1] + OLHO_D[1]) / 2
    return cx - mx * s, cy - my * s

# ---------- E1: "É O [XX] FIM": fundo azul-City x vermelho, luz vermelha e ciano no contorno ----------
S = 1.75; ox, oy = lugar(S, 640, 290)
c = fundo(S, ox, oy, [(20, 60, 140), (150, 20, 30), [(260, 330, (40, 110, 255), 520), (1040, 330, (255, 40, 40), 520)]])
p = pessoa(S, ox, oy, (60, 150, 255), (255, 60, 50))
t1 = texto('É O', 190, [(255, 255, 255), (200, 205, 215)], extr=(20, 50, 120)); cola(c, t1, 395, 215, 'r')
t2 = texto('FIM', 225, [(255, 70, 70), (170, 10, 20)], extr=(80, 0, 8)); cola(c, t2, 845, 190)
sombra(c, p); c.alpha_composite(p)
for o in (OLHO_E, OLHO_D): x_mao(c, ox + o[0] * S, oy + o[1] * S, 50, 28)
acabamento(c).save('capa_E1.png')

# ---------- E2: "2034" gigante dourado ATRÁS dele + tarja "PRESO" na frente ----------
S = 1.55; ox, oy = lugar(S, 940, 300)
c = fundo(S, ox, oy, [(30, 70, 150), (40, 60, 130), [(420, 260, (255, 170, 40), 620), (1000, 300, (60, 140, 255), 420)]])
t = texto('2034', 300, [(255, 236, 150), (200, 120, 20)], comp=0.9, extr=(110, 60, 5), prof=14); cola(c, t, 30, 70, blur=24)
p = pessoa(S, ox, oy, (255, 190, 80), (80, 160, 255)); sombra(c, p, off=(-20, 14), op=0.9); c.alpha_composite(p)
f = ImageFont.truetype(INTER, 140); b = f.getbbox('PRESO'); tj = Image.new('RGBA', (b[2] - b[0] + 80, b[3] - b[1] + 54), (228, 18, 30, 255))
arr = np.array(tj).astype(float); arr[..., :3] *= (0.85 + 0.25 * cv2.resize(GRUNGE, (tj.width, tj.height)))[..., None]; tj = Image.fromarray(arr.astype(np.uint8))
ImageDraw.Draw(tj).text((40 - b[0], 27 - b[1]), 'PRESO', font=f, fill=(255, 255, 255))
tj = tj.resize((int(tj.width * .85), tj.height), Image.LANCZOS).rotate(-4, Image.BICUBIC, expand=True)
cola(c, tj, 50, 420, blur=14, op=0.9)
acabamento(c).save('capa_E2.png')

# ---------- E3: rosto à esquerda, frase à direita com textura (Daily Dose "0€ WONDERKID") ----------
S = 1.6; ox, oy = lugar(S, 400, 300)
c = fundo(S, ox, oy, [(15, 40, 110), (90, 10, 20), [(380, 260, (60, 140, 255), 480), (1000, 380, (255, 40, 40), 560)]])
p = pessoa(S, ox, oy, (80, 170, 255), (255, 70, 60)); sombra(c, p, off=(22, 10)); c.alpha_composite(p)
t1 = texto('PRESO', 205, [(255, 80, 80), (175, 10, 22)], extr=(80, 0, 8)); cola(c, t1, 1250, 90, 'r')
t2 = texto('ATÉ 2034', 165, [(255, 255, 255), (195, 200, 212)], extr=(20, 40, 100)); cola(c, t2, 1250, 330, 'r')
acabamento(c).save('capa_E3.png')

cel = Image.new('RGB', (320 * 3 + 40, 200), (255, 255, 255))
for i, n in enumerate(['E1', 'E2', 'E3']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_E_celular.png')
s = Image.new('RGB', (W, H * 3 + 80), (30, 30, 30))
for i, n in enumerate(['E1', 'E2', 'E3']): s.paste(Image.open(f'capa_{n}.png'), (0, i * (H + 40)))
s.resize((W // 2, s.height // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/e_grande.jpg')
