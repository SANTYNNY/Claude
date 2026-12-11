# G/H: modelo Muniz Fut (frase minúscula + seta à mão) | I/J: modelo Gustavo Marques (rosto perto, texto grosso, tela dividida com caixa preta)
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

def nunito(alt):
    f = ImageFont.truetype(TIPO + 'Nunito.ttf', alt)
    try: f.set_variation_by_axes([1000])
    except Exception: pass
    return f
def foto(nome, crop, tam):
    im = Image.open(IMG + nome).convert('RGB').crop(crop).resize(tam, Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 90, 2))
def texto_sombra(c, txt, fonte, cx, y, cor=(255, 255, 255), sombra=(0, 0, 0), blur=10, op=200):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    d.text((cx + 4, y + 6), txt, font=fonte, fill=sombra + (op,), anchor='mt')
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(c).text((cx, y), txt, font=fonte, fill=cor, anchor='mt')
def seta_mao(c, pts, cor, larg=9, cab=34):
    # curva suave tremida + ponta em V, como desenhada à mão
    p = np.array(pts, float); t = np.linspace(0, 1, 40)[:, None]
    curva = (1 - t) ** 2 * p[0] + 2 * (1 - t) * t * p[1] + t ** 2 * p[2]
    rng = np.random.default_rng(2); curva += rng.normal(0, 0.8, curva.shape)
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    d.line([tuple(q) for q in curva], fill=cor, width=larg, joint='curve')
    v = curva[-1] - curva[-6]; v /= np.linalg.norm(v); n = np.array([-v[1], v[0]])
    for s in (1, -1):
        q = curva[-1] - v * cab + n * s * cab * 0.75
        d.line([tuple(curva[-1]), tuple(q)], fill=cor, width=larg)
    for q in [curva[0], curva[-1]]: d.ellipse([q[0] - larg / 2, q[1] - larg / 2, q[0] + larg / 2, q[1] + larg / 2], fill=cor)
    sh = Image.new('RGBA', (W, H)); sh.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda a: a * 0.5))
    c.alpha_composite(sh, (3, 4)); c.alpha_composite(lay)

# ---------- G: Muniz escuro, foto de jogo cheia, "ele está preso!?" ----------
fo = foto('F16_juiz.jpg', (0, 0, 739, 415), (1280, 719))
base = Image.new('RGB', (W, H))
desce = 120
topo = fo.crop((0, 0, W, desce)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
base.paste(topo, (0, 0)); base.paste(fo, (0, desce))
mk = Image.fromarray(np.tile(np.clip((np.arange(H) - desce + 40) / 80, 0, 1)[:, None], (1, W)).astype(np.float32) * 255).convert('L')
base = Image.composite(base, Image.fromarray(np.zeros((H, W, 3), np.uint8)), Image.new('L', (W, H), 255))
blur_full = base.filter(ImageFilter.GaussianBlur(14)); base = Image.composite(base, blur_full, mk)
a = np.array(base).astype(float); a = a * np.array([0.78, 0.88, 1.05]) * 0.85; a = np.clip(a * 1.12 - 10, 0, 255)
y = np.arange(H)[:, None, None]; a *= np.clip(0.55 + y / H, 0, 1)
c = Image.fromarray(a.astype(np.uint8)).convert('RGBA'); c = vinheta(c, 0.7)
texto_sombra(c, 'ele está preso!?', nunito(92), W // 2, 14)
seta_mao(c, [(700, 120), (640, 190), (470, 205)], (255, 214, 0))
c = grao(c, 5); c.convert('RGB').save('capa_G.png')

# ---------- H: Muniz fundo branco, frase serifada, seta vermelha, escudos com X e check ----------
yy, xx = np.mgrid[0:H, 0:W]
g = 255 - 22 * np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
c = Image.fromarray(np.dstack([g, g, g]).astype(np.uint8)).convert('RGBA')
pep = recorte('F21.png', 560).transpose(Image.FLIP_LEFT_RIGHT)
pa = np.array(pep.getchannel('A')).astype(float); cols = np.where(pa.max(0) > 20)[0]; xr = cols.max()
pa *= np.clip((xr - np.arange(pa.shape[1])) / 90.0, 0, 1)[None, :]; pep.putalpha(Image.fromarray(pa.astype(np.uint8)))
sombra_em(c, pep, 560, H - pep.height + 10, blur=18, off=(10, 10), op=0.35)
h = recorte('F02b.png', 1150)
sombra_em(c, h, 120, 150, blur=18, off=(10, 10), op=0.35)
fs = ImageFont.truetype(TIPO + 'DMSerifDisplay-Regular.ttf', 108)
ImageDraw.Draw(c).text((W // 2 - 40, 8), 'ele não pode sair.', font=fs, fill=(18, 18, 18), anchor='mt')
seta_mao(c, [(330, 150), (330, 250), (520, 285)], (215, 25, 30))
def marca(e, ok):
    e = e.copy(); d = ImageDraw.Draw(e); w, hh = e.size
    if ok:
        d.line([(w * 0.18, hh * 0.55), (w * 0.42, hh * 0.8), (w * 0.88, hh * 0.18)], fill=(40, 190, 60), width=w // 9, joint='curve')
    else:
        d.ellipse([w * 0.04, hh * 0.04, w * 0.96, hh * 0.96], outline=(225, 25, 30), width=w // 12)
        d.line([(w * 0.18, hh * 0.18), (w * 0.82, hh * 0.82)], fill=(225, 25, 30), width=w // 12)
        d.line([(w * 0.82, hh * 0.18), (w * 0.18, hh * 0.82)], fill=(225, 25, 30), width=w // 12)
    return e
for i, (nome, ok) in enumerate([('E05_real.png', False), ('E06_barcelona.webp', False), ('E01_city.png', True)]):
    e = marca(escudo(nome, 150), ok)
    sombra_em(c, e, W - 200 + (150 - e.width) // 2, 160 + i * 180, blur=8, off=(5, 6), op=0.4)
c = grao(c, 3); c.convert('RGB').save('capa_H.png')

# ---------- I: Gustavo, rosto bem perto + texto grosso ----------
rosto = foto('F10_messi_haaland.webp', (1270, 40, 1920, 771), (641, 720))
gx = np.clip(1 - np.sqrt(((xx - 300) / 700) ** 2 + ((yy - 360) / 500) ** 2), 0, 1)[..., None]
fundo = Image.fromarray(np.clip(np.array([8, 10, 18]) + gx * np.array([20, 30, 60]), 0, 255).astype(np.uint8))
c = fundo.convert('RGBA')
mk = Image.fromarray(np.tile(np.clip((np.arange(641) - 0) / 200, 0, 1)[None, :], (720, 1)).astype(np.float32) * 255).convert('L')
c.paste(ImageEnhance.Contrast(ImageEnhance.Color(rosto).enhance(1.15)).enhance(1.12), (W - 641, 0), mk)
c = vinheta(c, 0.5)
t1 = texto('O FIM', 190, (255, 255, 255), comp=0.82, contorno=0); t2 = texto('DO CITY?', 165, (235, 28, 36), comp=0.76, contorno=0)
c.alpha_composite(t1, (50, 150)); c.alpha_composite(t2, (36, 150 + t1.height - 40))
c = grao(c, 4); c.convert('RGB').save('capa_I.png')

# ---------- J: Gustavo tela dividida + caixa preta com frase amarela/branca ----------
esq = foto('F22_assinando.webp', (40, 0, 520, 540), (640, 720))
dir_ = foto('F16_juiz.jpg', (0, 0, 370, 415), (640, 720))
c = Image.new('RGBA', (W, H)); c.paste(esq, (0, 0)); c.paste(ImageEnhance.Color(dir_).enhance(1.1), (640, 0))
ImageDraw.Draw(c).rectangle([637, 0, 643, H], fill=(255, 255, 255))
c = vinheta(c, 0.45)
f = ImageFont.truetype(INTER, 62)
l1, l2 = 'ASSINOU ATÉ 2034...', 'E AGORA?'
w1 = f.getlength(l1); bw = int(w1 * 0.86) + 70
caixa = Image.new('RGBA', (int(w1) + 70, 170), (10, 10, 10, 235)); dc = ImageDraw.Draw(caixa)
dc.text((caixa.width // 2, 45), l1, font=f, fill=(255, 212, 0), anchor='mm')
dc.text((caixa.width // 2, 120), l2, font=f, fill=(255, 255, 255), anchor='mm')
caixa = caixa.resize((bw, 170), Image.LANCZOS)
sombra_em(c, caixa, (W - bw) // 2, H - 170 - 40, blur=12, off=(0, 8), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_J.png')

s = Image.new('RGB', (W, H * 4))
for i, k in enumerate('GHIJ'): s.paste(Image.open(f'capa_{k}.png'), (0, H * i))
s.resize((W // 2, H * 2)).save('/tmp/claude-0/s/807960410864/scratchpad/ghij.jpg')
