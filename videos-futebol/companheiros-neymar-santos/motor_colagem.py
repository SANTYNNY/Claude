"""Prévia v2 (0:00-1:03) de "Haaland: a gaiola de ouro" no estilo COLAGEM (modelo: REF3,
"A La Liga acabou e eu te convenço em 13 min e 25 segundos"), adaptado ao Canetando.

Linguagem copiada do modelo (não o material):
  - mesa de colagem: papel creme manchado, papel kraft amassado, cortiça, lousa, tapete de corte, jeans
  - câmera que desliza devagar pela colagem até o próximo elemento
  - escudos/recortes como ADESIVO (borda branca + sombra) caindo de cima com desfoque
  - título pequeno de máquina de escrever no topo, letra por letra
  - números/palavras gigantes condensados pretos, letra por letra
  - post-it amarelo com letra de mão vermelha escrita na hora, polaroid com legenda à mão
  - carimbo vermelho batendo, marca-texto amarelo, tarja preta rasgada, risco vermelho + seta
  - vídeo de terceiro colado com fita no papel (borda branca, marca d'água inteira)
  - imagem quente, saturada, com brilho (bloom) e vinheta; transições de luz vazada, desfoque e flash
Uso: python3 previa_v2.py <pasta_recortes> <saida.mp4> [t1,t2,...]  (ou  ... <saida> parte:i:n)
"""
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, 'imagens'); SRC = os.path.join(AQUI, 'fontes')
TIPO = os.path.join(AQUI, '..', 'tipografia')
CUT = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1920, 1080, 30
DUR = 63.0
F_COND = os.path.join(TIPO, 'Anton-Regular.ttf')          # números e palavras gigantes
F_BEBAS = os.path.join(TIPO, 'BebasNeue-Regular.ttf')     # rótulos
F_MAQ = os.path.join(TIPO, 'CourierPrime-Bold.ttf')       # título de máquina de escrever
F_MAO = os.path.join(TIPO, 'PermanentMarker-Regular.ttf') # letra de mão (post-it)
F_CAV = os.path.join(TIPO, 'Caveat.ttf')                  # legenda de polaroid
F_INTER = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
PRETO, BRANCO, VERM, AMAR, CREME = (22, 20, 20), (255, 255, 255), (214, 30, 30), (255, 214, 10), (244, 238, 222)
TINTA = (200, 24, 30)
rng = np.random.default_rng(7)

# ---------------- curvas ----------------
def cl(x): return max(0.0, min(1.0, x))
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def oexpo(x): x = cl(x); return 1 - 2 ** (-10 * x) if x < 1 else 1
def ocub(x): x = cl(x); return 1 - (1 - x) ** 3
def oback(x, s=1.7): x = cl(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

# ---------------- imagem ----------------
def ler(p): return np.array(Image.open(p).convert('RGBA'))
def rgb(a): return a[..., :3].copy() if a.shape[2] == 4 else a
def encolher(rgba, larg):
    h, w = rgba.shape[:2]; s = larg / w
    return cv2.resize(rgba, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA)

def alpha_over(b, t):
    ab = b[..., 3:4].astype(np.float32) / 255; at = t[..., 3:4].astype(np.float32) / 255
    ao = at + ab * (1 - at)
    co = (t[..., :3] * at + b[..., :3] * ab * (1 - at)) / np.maximum(ao, 1e-4)
    return np.concatenate([co, ao * 255], 2).clip(0, 255).astype(np.uint8)

def colar(dst, src, cx, cy, s=1.0, ang=0.0, a=1.0, blur=0.0):
    if a <= 0.003 or s <= 0.01: return dst
    if blur > 0.6:
        k = max(1, int(blur)); src = cv2.GaussianBlur(src, (0, 0), k)
    h, w = src.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, s)
    M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    c = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    x0, y0 = np.floor(c.min(0)).astype(int); x1, y1 = np.ceil(c.max(0)).astype(int)
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return dst
    M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
    wp = cv2.warpAffine(src, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = wp[..., 3:4].astype(np.float32) / 255 * a
    reg = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (reg * (1 - al) + wp[..., :3].astype(np.float32) * al).astype(np.uint8)
    return dst

def com_sombra(rgba, blur=9, dx=7, dy=12, op=0.5):
    """Sombra projetada no papel (o elemento está colado em cima da mesa)."""
    p = blur * 3 + max(abs(dx), abs(dy))
    a = np.pad(rgba, ((p, p), (p, p), (0, 0)))
    sh = np.zeros_like(a); al = cv2.GaussianBlur(a[..., 3], (0, 0), blur).astype(np.float32) * op
    sh[..., 3] = np.roll(np.roll(al, dy, 0), dx, 1).clip(0, 255).astype(np.uint8)
    return alpha_over(sh, a)

def adesivo(rgba, borda=12, sombra=True):
    """Recorte -> adesivo com borda branca (do jeito dos escudos do modelo)."""
    p = borda * 2
    a = np.pad(rgba, ((p, p), (p, p), (0, 0)))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * borda + 1, 2 * borda + 1))
    dil = cv2.GaussianBlur(cv2.dilate((a[..., 3] > 90).astype(np.uint8) * 255, k), (0, 0), 1.0)
    base = np.zeros_like(a); base[..., :3] = 252; base[..., 3] = dil
    out = alpha_over(base, a)
    return com_sombra(out) if sombra else out

def logo_sobre_branco(rgba):
    """Logo em fundo branco (Premier League) -> recorte com alpha."""
    if (rgba[..., 3] < 20).mean() > 0.05:
        al = rgba[..., 3].astype(np.float32); out = rgba.copy()
    else:
        x = rgba[..., :3].astype(np.float32).mean(2)
        al = np.clip((240 - x) / 60, 0, 1) * 255
        out = rgba.copy(); out[..., 3] = al.astype(np.uint8)
    ys, xs = np.where(al > 40); return out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

def pb(f, k=1.0):
    g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)[..., None].repeat(3, 2)
    return (f * (1 - k) + g * k).astype(np.uint8)

# ---------------- grade de cor do modelo: quente, saturada, com brilho ----------------
yy, xx = np.mgrid[0:H, 0:W]
RAD = ((((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)).astype(np.float32)
VIN = (1 - 0.42 * RAD ** 1.3).clip(0.35, 1)[..., None]
BORDA_DESF = (np.clip((np.sqrt(RAD) - 0.45) / 0.75, 0, 1) ** 1.3 * 0.75)[..., None]
VIN_PAPEL = (1 - 0.30 * RAD ** 1.6).clip(0.5, 1)[..., None]
def grade(f, sat=1.32, c=1.10, quente=1.0, bloom=0.32, vin=True):
    x = f.astype(np.float32)
    g = x.mean(2, keepdims=True); x = g + (x - g) * sat
    x = (x - 128) * c + 128
    x[..., 0] *= 1 + 0.05 * quente; x[..., 2] *= 1 - 0.08 * quente
    if bloom:
        hi = np.clip(x - 170, 0, 255)
        sm = cv2.resize(hi, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), 4)
        x += cv2.resize(sm, (W, H)) * bloom * 1.6
    if vin:
        x *= VIN
        # vinheta de desfoque fraco nas bordas (como no modelo): centro nítido, bordas levemente desfocadas
        sm = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 1.6), (W, H))
        x = x * (1 - BORDA_DESF) + sm * BORDA_DESF
    return x.clip(0, 255).astype(np.uint8)

def cobrir(img, s, fx, fy, ox=0, oy=0):
    """Ken Burns com centro no rosto (fx, fy)."""
    h, w = img.shape[:2]
    base = max(W / w, H / h) * s
    cx, cy = fx * w, fy * h
    hw, hh = W / 2 / base, H / 2 / base
    cx = min(max(cx, hw), w - hw); cy = min(max(cy, hh), h - hh)
    M = np.float32([[base, 0, W / 2 - cx * base + ox], [0, base, H / 2 - cy * base + oy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- texturas da mesa (procedurais) ----------------
BW, BH = W + 900, H + 600
def ruido(sx, sy, oct=5, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((sy, sx), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        g = r.normal(0, 1, (max(2, sy // (256 >> o)), max(2, sx // (256 >> o)))).astype(np.float32)
        out += cv2.resize(g, (sx, sy), interpolation=cv2.INTER_CUBIC) * amp; tot += amp; amp *= 0.55
    return out / tot

def textura(nome):
    n1 = ruido(BW, BH, 5, hash(nome) % 1000)
    fino = np.random.default_rng(5).normal(0, 1, (BH, BW)).astype(np.float32)
    if nome == 'papel':   # papel creme manchado (fundo principal do modelo)
        base = np.array([231, 226, 216], np.float32)
        x = base + (n1 * 11)[..., None] + (fino * 2.5)[..., None]
        x -= (np.clip(ruido(BW, BH, 3, 9), 0, 9) * 9)[..., None] * np.array([1, 1.05, 1.2])
    elif nome == 'kraft':  # papel pardo amassado
        base = np.array([176, 132, 88], np.float32)
        dob = ruido(BW, BH, 6, 33); gx = cv2.Sobel(dob, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(dob, cv2.CV_32F, 0, 1, ksize=5)
        luz = (gx * 0.7 + gy * 0.7); luz = luz / (np.abs(luz).max() + 1e-6)
        x = base + (n1 * 12)[..., None] + (luz * 70)[..., None] + (fino * 4)[..., None]
    elif nome == 'cortica':
        base = np.array([190, 128, 80], np.float32)
        r = np.random.default_rng(12); pts = np.zeros((BH, BW), np.float32)
        ys = r.integers(0, BH, 60000); xs = r.integers(0, BW, 60000); pts[ys, xs] = r.normal(0, 1, 60000) * 3
        pts = cv2.GaussianBlur(pts, (0, 0), 1.6)
        x = base + (n1 * 14)[..., None] + (pts * 70)[..., None] * np.array([1, 0.8, 0.6]) + (fino * 6)[..., None]
    elif nome == 'lousa':
        base = np.array([38, 41, 43], np.float32)
        x = base + (n1 * 7)[..., None] + (fino * 3)[..., None]
        x = x.clip(0, 255).astype(np.uint8)
        r = np.random.default_rng(4)
        for _ in range(300):
            px, py = int(r.integers(0, BW)), int(r.integers(0, BH)); L = r.integers(20, 140); a = r.uniform(0, math.pi)
            c = int(r.integers(48, 62)); cv2.line(x, (px, py), (int(px + L * math.cos(a)), int(py + L * math.sin(a))), (c, c + 2, c + 3), 1, cv2.LINE_AA)
        x = x.astype(np.float32)
    elif nome == 'tapete':  # tapete de corte verde com grade
        base = np.array([38, 92, 72], np.float32)
        x = base + (n1 * 6)[..., None] + (fino * 2)[..., None]
        x = x.clip(0, 255).astype(np.uint8)
        for i in range(0, BW, 48):
            c = (92, 160, 130) if i % 240 == 0 else (60, 122, 98); cv2.line(x, (i, 0), (i, BH), c, 2 if i % 240 == 0 else 1)
        for j in range(0, BH, 48):
            c = (92, 160, 130) if j % 240 == 0 else (60, 122, 98); cv2.line(x, (0, j), (BW, j), c, 2 if j % 240 == 0 else 1)
        x = x.astype(np.float32)
    elif nome == 'jeans':
        base = np.array([30, 44, 78], np.float32)
        ii, jj = np.mgrid[0:BH, 0:BW]
        sarja = (((ii + jj) % 6) < 2).astype(np.float32)
        x = base + (n1 * 9)[..., None] + (sarja * 9)[..., None] + (fino * 7)[..., None] * np.array([0.6, 0.7, 1])
    elif nome == 'vermelho':
        x = np.array([196, 22, 28], np.float32) + (n1 * 10)[..., None] + (fino * 4)[..., None]
    elif nome == 'marinho':
        x = np.array([18, 30, 66], np.float32) + (n1 * 8)[..., None] + (fino * 4)[..., None]
    elif nome == 'preto':
        x = np.array([16, 16, 17], np.float32) + (n1 * 6)[..., None] + (fino * 4)[..., None]
    return x.clip(0, 255).astype(np.uint8)
TEX = {}
def tex(n):
    if n not in TEX: TEX[n] = textura(n)
    return TEX[n]

# câmera da mesa: (ox, oy) em coordenadas do mundo, z = zoom
CAM = [0.0, 0.0, 1.0]
def mesa(nome, ox, oy, z):
    CAM[0], CAM[1], CAM[2] = ox, oy, z
    t = tex(nome)
    M = np.float32([[z, 0, W / 2 - (BW / 2 + ox) * z], [0, z, H / 2 - (BH / 2 + oy) * z]])
    f = cv2.warpAffine(t, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (f.astype(np.float32) * (VIN_PAPEL if nome in ('papel', 'kraft', 'cortica', 'tapete') else VIN)).astype(np.uint8)

def tela(x, y):
    return W / 2 + (x - CAM[0]) * CAM[2], H / 2 + (y - CAM[1]) * CAM[2]

def por(f, rgba, x, y, s=1.0, ang=0.0, a=1.0, blur=0.0):
    sx, sy = tela(x, y); return colar(f, rgba, sx, sy, s * CAM[2], ang, a, blur)

def caminho(tl, kf):
    """Câmera com keyframes [(t, x, y, z), ...] e curva suave (V02/V05: io) entre eles."""
    if tl <= kf[0][0]: return kf[0][1:]
    for (t0, *a), (t1, *b) in zip(kf, kf[1:]):
        if tl <= t1:
            k = io((tl - t0) / (t1 - t0)); return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
    return kf[-1][1:]

# ---------------- tipografia ----------------
_fc = {}
def fonte(p, s, peso=None):
    key = (p, s, peso)
    if key not in _fc:
        f = ImageFont.truetype(p, s)
        if peso: f.set_variation_by_axes([peso])
        _fc[key] = f
    return _fc[key]

_tc = {}
def rotulo(txt, tam, fp, cor, sombra=False, stroke=0, stroke_cor=(0, 0, 0)):
    key = ('r', txt, tam, fp, cor, sombra, stroke)
    if key in _tc: return _tc[key]
    f = fonte(fp, tam, 700 if fp == F_CAV else None)
    l, tp, r, b = f.getbbox(txt, stroke_width=stroke)
    im = Image.new('RGBA', (r - l + 40, b - tp + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20 - l, 20 - tp), txt, font=f, fill=cor + (255,), stroke_width=stroke, stroke_fill=stroke_cor)
    if sombra:
        s = im.split()[3].filter(ImageFilter.GaussianBlur(8))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(s.point(lambda v: int(v * 0.8)))
        im = Image.alpha_composite(sh, im)
    a = np.array(im); _tc[key] = a; return a

def glifo(ch, tam, fp, cor, sombra=False, stroke=0):
    """Letra com linha de base fixa (ponto, vírgula e acento ficam no lugar)."""
    key = ('g', ch, tam, fp, cor, sombra, stroke)
    if key in _tc: return _tc[key]
    f = fonte(fp, tam); asc, desc = f.getmetrics()
    l, tp, r, b = f.getbbox(ch, stroke_width=stroke)
    wd = int(max(r, f.getlength(ch))) + 40
    im = Image.new('RGBA', (wd, asc + desc + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 20), ch, font=f, fill=cor + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0))
    if sombra:
        sa = im.split()[3].filter(ImageFilter.GaussianBlur(8))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(sa.point(lambda v: int(v * 0.8)))
        im = Image.alpha_composite(sh, im)
    a = np.array(im); _tc[key] = a; return a

def maquina(f, t, t0, txt, y=46, tam=26, cor=PRETO, cps=34):
    """Título pequeno de máquina de escrever, centralizado no topo, letra por letra (espaçado)."""
    if t < t0: return f
    n = min(len(txt), int((t - t0) * cps) + 1)
    esp = ' '.join(txt)  # espaçamento largo como no modelo
    full = rotulo(esp, tam, F_MAQ, cor)
    part = rotulo(' '.join(txt[:n]) + ' ' * 0, tam, F_MAQ, cor)
    x0 = W / 2 - full.shape[1] / 2
    return colar(f, part, x0 + part.shape[1] / 2, y, 1.0)

def gigante(f, t, t0, txt, x, y, tam=200, cor=PRETO, passo=0.05, fp=F_COND, mundo=True, sombra=False, stroke=0):
    """Palavra/número condensado gigante; cada letra entra com escala 1.35->1 e desfoque (V04)."""
    if t < t0: return f
    fn = fonte(fp, tam)
    tot = fn.getlength(txt); cx = x - tot / 2
    for i, ch in enumerate(txt):
        ti = t0 + i * passo; w_ = fn.getlength(ch)
        if t >= ti and ch != ' ':
            k = (t - ti) / 0.16
            s = 1.35 - 0.35 * oexpo(k); bl = (1 - cl(k)) * 6
            g = glifo(ch, tam, fp, cor, sombra, stroke)
            px, py = cx + g.shape[1] / 2 - 20, y
            if mundo: por(f, g, px, py - (1 - oexpo(k)) * 24, s, 0, cl(k * 2.5), bl)
            else: colar(f, g, px, py - (1 - oexpo(k)) * 24, s, 0, cl(k * 2.5), bl)
        cx += w_
    return f

def contador(f, t, t0, t1, v0, v1, x, y, tam, cor=PRETO, fmt='{:d}', caixa=False):
    """Número que gira até o valor (como os anos virando no modelo)."""
    if t < t0: return f
    k = oexpo((t - t0) / max(1e-3, t1 - t0))
    v = v0 + (v1 - v0) * k
    s = fmt.format(int(round(v)) if '{:d}' in fmt else v)
    g = rotulo(s, tam, F_COND, BRANCO if caixa else cor)
    if caixa:
        g = tarja_preta(g, rasgada=False, pad=22)
    return por(f, g, x, y, 1.0, 0, cl((t - t0) / 0.08))

# ---------------- elementos de papelaria ----------------
_el = {}
def tarja_preta(conteudo, rasgada=True, pad=26, cor=(12, 12, 12)):
    h, w = conteudo.shape[:2]
    Wt, Ht = w + 2 * pad, h + pad
    m = np.zeros((Ht, Wt), np.uint8); cv2.rectangle(m, (0, 0), (Wt, Ht), 255, -1)
    if rasgada:  # bordas rasgadas
        r = np.random.default_rng(w + h)
        for y in range(Ht):
            a = int(abs(r.normal(0, 5))) + 2; b = int(abs(r.normal(0, 5))) + 2
            m[y, :a] = 0; m[y, Wt - b:] = 0
        for x in range(Wt):
            a = int(abs(r.normal(0, 3))) + 1; b = int(abs(r.normal(0, 3))) + 1
            m[:a, x] = 0; m[Ht - b:, x] = 0
    out = np.zeros((Ht, Wt, 4), np.uint8); out[..., :3] = cor; out[..., 3] = m
    out = alpha_over(out, np.pad(conteudo, ((pad // 2, pad // 2 + (Ht - h - pad)), (pad, pad), (0, 0))))
    return com_sombra(out, 6, 4, 8, 0.45)

def marca_texto(txt, tam=58, cor=AMAR, txt_cor=PRETO):
    """Etiqueta de marca-texto amarelo com texto preto condensado (\"QUASE 100 ANOS\")."""
    key = ('mt', txt, tam, cor)
    if key in _el: return _el[key]
    g = rotulo(txt, tam, F_BEBAS, txt_cor)
    h, w = g.shape[:2]; pad = 18
    out = np.zeros((h + 4, w + 2 * pad, 4), np.uint8); out[..., :3] = cor; out[..., 3] = 245
    r = np.random.default_rng(len(txt))
    for y in range(out.shape[0]):  # borda irregular de pincel
        a = int(abs(r.normal(0, 3))); b = int(abs(r.normal(0, 3)))
        out[y, :a, 3] = 0; out[y, out.shape[1] - b:, 3] = 0
    out = alpha_over(out, np.pad(g, ((0, 4), (pad, pad), (0, 0))))
    _el[key] = com_sombra(out, 5, 3, 6, 0.35); return _el[key]

def nota(linhas, larg=520, tam=64, fp=F_BEBAS, cor_papel=(246, 240, 224), destaque=None):
    """Cartão de papel creme com sombra; linhas = [(txt, cor), ...]."""
    key = ('nota', str(linhas), larg, tam)
    if key in _el: return _el[key]
    fn = fonte(fp, tam); lh = int(tam * 1.05)
    Ht = lh * len(linhas) + 60
    im = Image.new('RGBA', (larg, Ht), cor_papel + (255,)); d = ImageDraw.Draw(im)
    for i, (txt, c) in enumerate(linhas):
        d.text((34, 30 + i * lh), txt, font=fn, fill=c)
    a = np.array(im).astype(np.float32)
    a[..., :3] += np.random.default_rng(2).normal(0, 3, a.shape[:2])[..., None]
    a = a.clip(0, 255).astype(np.uint8)
    _el[key] = com_sombra(a, 10, 6, 12, 0.45); return _el[key]

def postit_base(tam=280):
    key = ('pi', tam)
    if key in _el: return _el[key]
    a = np.zeros((tam, tam, 4), np.uint8); a[..., :3] = (250, 236, 110); a[..., 3] = 255
    g = np.linspace(0, 1, tam)[:, None]
    a[..., :3] = (a[..., :3].astype(np.float32) * (1 - 0.10 * g[..., None])).astype(np.uint8)
    a[:30, :, :3] = (a[:30, :, :3] * 0.93).astype(np.uint8)  # faixa da cola
    _el[key] = a; return a

def postit(f, t, t0, linhas, x, y, ang=4, tam=300, cps=13):
    """Post-it que cai e depois recebe a letra de mão vermelha, letra por letra."""
    if t < t0: return f
    k = (t - t0) / 0.2
    base = postit_base(tam).copy()
    total = sum(len(l) for l in linhas); n = int(max(0, t - t0 - 0.25) * cps)
    if n > 0:
        im = Image.fromarray(base); d = ImageDraw.Draw(im)
        sz = int(tam * 0.17); fn = fonte(F_MAO, sz)
        while sz > 12 and max(fn.getlength(l) for l in linhas) > tam * 0.8:
            sz -= 2; fn = fonte(F_MAO, sz)
        lh = int(sz * 1.4); rest = n
        y0 = (tam - lh * len(linhas)) / 2 + 8
        for i, l in enumerate(linhas):
            if rest <= 0: break
            d.text(((tam - fn.getlength(l)) / 2, y0 + i * lh), l[:rest], font=fn, fill=TINTA + (255,)); rest -= len(l)
        base = np.array(im)
    base = com_sombra(base, 9, 6, 12, 0.45)
    return por(f, base, x, y - (1 - oexpo(k)) * 40, 1.2 - 0.2 * oexpo(k), ang, cl(k * 3), (1 - cl(k)) * 5)

def polaroid(img, larg=520, legenda='', ang=0, fx=0.5, fy=0.4):
    key = ('pol', id(img), larg, legenda)
    if key in _el: return _el[key]
    lw = larg - 44; lh = int(lw * 0.82)
    h, w = img.shape[:2]; s = max(lw / w, lh / h)
    r = cv2.resize(img, (int(w * s) + 1, int(h * s) + 1), interpolation=cv2.INTER_AREA)
    cx = int(min(max(fx * r.shape[1] - lw / 2, 0), r.shape[1] - lw)); cy = int(min(max(fy * r.shape[0] - lh / 2, 0), r.shape[0] - lh))
    foto_ = r[cy:cy + lh, cx:cx + lw]
    Ht = lh + 22 + 120
    a = np.zeros((Ht, larg, 4), np.uint8); a[..., :3] = (250, 248, 242); a[..., 3] = 255
    a[22:22 + lh, 22:22 + lw, :3] = foto_
    if legenda:
        im = Image.fromarray(a); fn = fonte(F_CAV, 64, 700)
        d = ImageDraw.Draw(im); L = fn.getlength(legenda)
        d.text(((larg - L) / 2, lh + 36), legenda, font=fn, fill=(30, 30, 60))
        a = np.array(im)
    _el[key] = com_sombra(a, 12, 8, 14, 0.5); return _el[key]

def carimbo_img(txt, tam=120, cor=VERM):
    key = ('car', txt, tam)
    if key in _el: return _el[key]
    fn = fonte(F_COND, tam); l, tp, r, b = fn.getbbox(txt)
    wt, ht = r - l + 90, b - tp + 70
    im = Image.new('RGBA', (wt, ht), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, wt - 8, ht - 8], outline=cor + (255,), width=12)
    d.text((45 - l, 35 - tp), txt, font=fn, fill=cor + (255,))
    a = np.array(im)
    n = np.random.default_rng(3).random(a.shape[:2]).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 1.6); n = (n > np.percentile(n, 18)).astype(np.uint8)
    a[..., 3] = (a[..., 3] * n * 0.92).astype(np.uint8)
    _el[key] = a; return a

def carimbo(f, t, t0, txt, x, y, ang=-8, tam=120):
    if t < t0: return f
    k = (t - t0) / 0.12
    s = 1.9 - 0.9 * oexpo(k) if k < 1 else 1.0
    return por(f, carimbo_img(txt, tam), x, y, s, ang, cl(k * 2), (1 - cl(k)) * 4)

def cair(f, t, t0, rgba, x, y, ang=0, s1=1.0, dur=0.22):
    """Adesivo/elemento que cai de cima: escala 1.6 -> 1 com desfoque (como os escudos do modelo)."""
    if t < t0: return f
    k = (t - t0) / dur
    s = (1.6 - 0.6 * oexpo(k)) * s1
    return por(f, rgba, x, y, s, ang, cl(k * 2.2), (1 - cl(k)) * 8)

def deslizar(f, t, t0, rgba, x, y, ang=0, dx=0, dy=60, dur=0.28):
    """Cartão de papel que desliza para o lugar (V05)."""
    if t < t0: return f
    k = oexpo((t - t0) / dur)
    return por(f, rgba, x + dx * (1 - k), y + dy * (1 - k), 1.0, ang, cl((t - t0) / 0.1))

def tracar(f, t, t0, pts, dur=0.22, cor=VERM, esp=7, seta=False):
    """Risco vermelho de caneta desenhado (riscar número, seta)."""
    if t < t0: return f
    k = ocub((t - t0) / dur)
    P = [tela(*p) for p in pts]
    seg = list(zip(P, P[1:])); tot = sum(math.dist(a, b) for a, b in seg); alvo = tot * k; per = 0
    ult = None
    for a, b in seg:
        L = math.dist(a, b)
        if per + L <= alvo: e = b
        else: q = (alvo - per) / L; e = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
        cv2.line(f, tuple(map(int, a)), tuple(map(int, e)), cor, esp, cv2.LINE_AA); ult = (a, e)
        per += L
        if per >= alvo: break
    if seta and k >= 1 and ult:
        a, e = P[-2], P[-1]; ang = math.atan2(e[1] - a[1], e[0] - a[0])
        for d in (2.6, -2.6):
            p2 = (e[0] + 34 * math.cos(ang + d), e[1] + 34 * math.sin(ang + d))
            cv2.line(f, tuple(map(int, e)), tuple(map(int, p2)), cor, esp, cv2.LINE_AA)
    return f

def circulo(f, t, t0, x, y, rx, ry, dur=0.35, cor=VERM, esp=7):
    """Círculo de caneta desenhado à mão (passa um pouco do ponto de partida)."""
    if t < t0: return f
    k = ocub((t - t0) / dur); n = int(70 * k) + 1
    pts = []
    for i in range(n):
        a = -2.2 + i / 60 * 2 * math.pi
        r = 1 + 0.06 * math.sin(i * 0.3)
        pts.append(tela(x + rx * r * math.cos(a), y + ry * r * math.sin(a)))
    if len(pts) > 1: cv2.polylines(f, [np.int32(pts)], False, cor, esp, cv2.LINE_AA)
    return f

def tracos(f, t, t0, n, x, y, passo=0.09, alt=120, cor=PRETO):
    """Marcas de contagem desenhadas uma por uma (IIII cortado)."""
    for i in range(n):
        ti = t0 + i * passo
        if t < ti: break
        k = ocub((t - ti) / 0.08)
        g, j = divmod(i, 5)
        if j < 4:
            px = x + g * 150 + j * 26; a = tela(px, y - alt / 2); b = tela(px + 4, y - alt / 2 + alt * k)
        else:
            a = tela(x + g * 150 - 14, y + alt * 0.3); b = tela(x + g * 150 - 14 + 110 * k, y + alt * 0.3 - 80 * k)
        cv2.line(f, tuple(map(int, a)), tuple(map(int, b)), cor, 9, cv2.LINE_AA)
    return f

def fita(larg=140, ang=0):
    a = np.zeros((44, larg, 4), np.uint8); a[..., :3] = (236, 226, 196); a[..., 3] = 170
    r = np.random.default_rng(larg)
    for x in range(larg):
        a[:int(abs(r.normal(0, 2))), x, 3] = 0; a[44 - int(abs(r.normal(0, 2))):, x, 3] = 0
    return a

# ---------------- vídeos de fonte ----------------
_clips = {}
def clip(nome, ini, dur, larg=1280):
    key = (nome, ini, dur)
    if key in _clips: return _clips[key]
    cap = cv2.VideoCapture(os.path.join(SRC, nome + '.mp4'))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC, ini * 1000)
    fr = []
    for _ in range(int(dur * fps) + 3):
        ok, x = cap.read()
        if not ok: break
        x = cv2.cvtColor(x, cv2.COLOR_BGR2RGB)
        if x.shape[1] != larg: x = cv2.resize(x, (larg, int(x.shape[0] * larg / x.shape[1])))
        fr.append(x)
    cap.release(); _clips[key] = (fr, fps); return _clips[key]

def quadro_clip(nome, ini, dur, tl):
    fr, fps = clip(nome, ini, dur); return fr[min(int(max(tl, 0) * fps), len(fr) - 1)]

_somb = {}
def video_colado(f, q, x, y, larg=1180, ang=-1.5, a=1.0, s=1.0):
    """Vídeo de terceiro colado no papel: borda branca, sombra e fita. Sem cortar a marca d'água."""
    h = int(larg * q.shape[0] / q.shape[1]); b = 14
    v = cv2.resize(q, (larg, h), interpolation=cv2.INTER_AREA)
    x_ = v.astype(np.float32); g = x_.mean(2, keepdims=True); x_ = g + (x_ - g) * 1.25; x_ = (x_ - 128) * 1.08 + 128
    x_[..., 0] *= 1.04; x_[..., 2] *= 0.94; v = x_.clip(0, 255).astype(np.uint8)
    card = np.zeros((h + 2 * b, larg + 2 * b, 4), np.uint8); card[..., :3] = 250; card[..., 3] = 255
    card[b:b + h, b:b + larg, :3] = v
    key = card.shape
    if key not in _somb: _somb[key] = com_sombra(np.dstack([np.zeros(card.shape[:2] + (3,), np.uint8), card[..., 3]]), 14, 10, 16, 0.55)
    sh = _somb[key].copy(); sh[..., 3] = (sh[..., 3].astype(np.float32) * 1.0).astype(np.uint8)
    p = (sh.shape[0] - card.shape[0]) // 2
    full = sh.copy(); full[p:p + card.shape[0], p:p + card.shape[1]] = alpha_over(full[p:p + card.shape[0], p:p + card.shape[1]], card)
    por(f, full, x, y, s, ang, a)
    # fitas nos cantos superiores
    por(f, fita(170), x - larg / 2 * s + 30, y - (h / 2 + b) * s, 1.0, 38 + ang, 0.9 * a)
    por(f, fita(170), x + larg / 2 * s - 30, y - (h / 2 + b) * s, 1.0, -36 + ang, 0.9 * a)
    return f

# ---------------- transições ----------------
def luz_vazada(f, k, cor=(255, 170, 70)):
    """Vazamento de luz quente que atravessa o quadro (0..1)."""
    if k <= 0 or k >= 1: return f
    cx = -0.3 * W + 1.6 * W * k
    d = ((xx - cx) / (W * 0.45)) ** 2 + ((yy - H * 0.45) / (H * 0.9)) ** 2
    m = np.exp(-d * 2.2) * math.sin(math.pi * k) ** 1.2
    add = m[..., None] * (np.array(cor, np.float32) * 0.9 + 255 * 0.35 * m[..., None])
    return np.clip(f.astype(np.float32) + add, 0, 255).astype(np.uint8)

def flash(f, t, tc, dur=0.25, forca=0.9):
    if tc <= t < tc + dur:
        k = (1 - (t - tc) / dur) ** 2 * forca
        f = (f.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8)
    return f

def desfocar(f, s):
    if s < 0.6: return f
    sm = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), s / 4)
    return cv2.resize(sm, (W, H))

def zoom_blur(f, forca):
    if forca <= 0.02: return f
    acc = f.astype(np.float32); n = 6
    for i in range(1, n):
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + forca * 0.05 * i)
        acc += cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return (acc / n).astype(np.uint8)

def tremer(t, t0, forca=18, dur=0.3):
    if not (t0 <= t < t0 + dur): return 0, 0
    k = 1 - (t - t0) / dur
    return forca * k * math.sin(t * 90), forca * k * math.cos(t * 77)

def deslocar(f, dx, dy):
    if abs(dx) < 0.5 and abs(dy) < 0.5: return f
    return cv2.warpAffine(f, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REFLECT)

def mao(t, amp=3):
    return amp * math.sin(t * 1.3) + amp * 0.6 * math.sin(t * 2.7 + 1), amp * math.cos(t * 1.1) + amp * 0.5 * math.sin(t * 3.1)

# ---------------- material ----------------
def recorte(nome, larg): return encolher(ler(os.path.join(CUT, nome + '.png')), larg)
def foto(nome): return rgb(ler(os.path.join(IMG, nome)))
def escudo(nome, larg): return encolher(ler(os.path.join(IMG, nome)), larg)

if os.path.exists(os.path.join(IMG, 'G01_gaiola.jpg')):  # material do Haaland (só no projeto de origem)
    G01 = foto('G01_gaiola.jpg'); G02 = foto('G02_porta.jpg'); G04 = foto('G04_contrato.jpg')
    F02 = foto('F02_2034.webp'); F03 = foto('F03_molde.jpg'); F04 = foto('F04_salzburg.jpg')
    F06 = foto('F06_raiola.jpg'); F22 = foto('F22_assinando.webp')
    A_HAAL = adesivo(recorte('F01', 640), 14); A_MEDIT = adesivo(recorte('F05', 560), 14); A_PEP = adesivo(recorte('F12', 520), 14)
    A_CITY = adesivo(escudo('E01_city.png', 300)); A_REAL = adesivo(escudo('E05_real.png', 230)); A_BARCA = adesivo(escudo('E06_barcelona.webp', 240))
    A_MOLDE = adesivo(escudo('E04_molde.png', 190)); A_SALZ = adesivo(escudo('E03_salzburg.png', 170))
    A_BVB = adesivo(escudo('E02_dortmund.webp', 180)); A_CITY2 = adesivo(escudo('E01_city.png', 185))
    cinza = escudo('E01_city.png', 300).copy(); cinza[..., :3] = pb(cinza[..., :3], 1.0); A_CITY_PB = adesivo(cinza)
    A_PL = adesivo(encolher(logo_sobre_branco(ler(os.path.join(IMG, 'E07_premier.webp'))), 230), 12)
    POL_2034 = polaroid(F02, 560, 'renovou até 2034', fx=0.5, fy=0.3)
    POL_MOLDE = polaroid(F03, 520, 'Molde, 2017', fx=0.48, fy=0.25)
    POL_SALZ = polaroid(F04, 520, 'Salzburg, 2019', fx=0.5, fy=0.28)
    POL_RAIOLA = polaroid(pb(F06, 1.0), 500, '???', fx=0.66, fy=0.25)

# ---------------- planos ----------------
def P_escuta(t, tl):  # 0.00-1.05  gaiola, foco puxando
    f = grade(cobrir(G01, 1.08 + 0.05 * io(tl / 1.05), 0.5, 0.45), quente=1.3)
    f = desfocar(f, 22 * (1 - ocub(tl / 0.45)))
    f = gigante(f, t, 0.12, 'ESCUTA ISSO.', W / 2, H / 2, 210, BRANCO, 0.04, mundo=False, sombra=True)
    return f

def P_maior(t, tl):  # 1.05-2.80  gols do City colados no kraft
    ox, oy, z = caminho(tl, [(0, -40, 0, 1.0), (1.75, 30, -10, 1.04)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 1.05, 'MANCHESTER CITY · 2022-2026')
    cortes = [('V03', 887.0), ('V03', 75.0), ('V03', 253.0)]
    i = min(int(tl / 0.58), 2); q = quadro_clip(cortes[i][0], cortes[i][1], 0.7, tl - i * 0.58)
    k = (t - 1.05) / 0.22
    video_colado(f, q, 0, -40, 1180, -1.5, cl(k * 2.5), 1.25 - 0.25 * oexpo(k))
    if t >= 1.4:
        por(f, marca_texto('O MAIOR CENTROAVANTE DO MUNDO', 66), 40, 405, 1.0, -1.5, cl((t - 1.4) / 0.1))
    return f

def P_preso(t, tl):  # 2.80-3.90  cartela vermelha "PRESO."
    f = mesa('vermelho', 0, 0, 1.0 + 0.03 * io(tl / 1.1))
    f = zoom_blur(f, 0)
    f = maquina(f, t, 2.82, 'O MAIOR CENTROAVANTE DO MUNDO ESTÁ', 300, 30, (255, 225, 220), 70)
    f = gigante(f, t, 3.06, 'PRESO.', W / 2, H / 2 + 60, 330, BRANCO, 0.035, mundo=False, sombra=True)
    dx, dy = tremer(t, 3.06, 22); return deslocar(f, dx, dy)

def P_mesa1(t, tl):  # 3.90-6.86  propostas / lesão (câmera desliza para a direita)
    ox, oy, z = caminho(tl, [(0, -120, 0, 1.0), (1.6, -80, 0, 1.02), (2.0, 380, 20, 1.04), (2.96, 420, 20, 1.05)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 3.92, 'POR QUE ELE NÃO SAI?')
    f = cair(f, t, 3.95, A_REAL, -560, -60, -6)
    f = cair(f, t, 4.15, A_BARCA, -260, -60, 5)
    f = gigante(f, t, 4.36, 'FALTA DE PROPOSTA', -390, 210, 120, PRETO, 0.03)
    f = tracar(f, t, 4.95, [(-760, 205), (-10, 195)], 0.22)
    f = postit(f, t, 5.05, ['interesse', 'tem!'], 130, -40, 6, 280)
    f = gigante(f, t, 5.75, 'LESÃO', 620, 0, 250, PRETO, 0.05)
    f = tracar(f, t, 6.2, [(430, 10), (820, -10)], 0.2)
    f = por(f, marca_texto('TAMBÉM NÃO', 58), 620, 165, 1.0, 2, cl((t - 6.3) / 0.1)) if t >= 6.3 else f
    return f

def P_papel(t, tl):  # 6.86-8.90  contrato
    f = grade(cobrir(G04, 1.05 + 0.15 * io(tl / 2.04), 0.42, 0.7), quente=1.2)
    f = desfocar(f, 18 * (1 - ocub(tl / 0.35)))
    if t >= 7.52:
        colar(f, marca_texto('UM PAPEL', 110), W / 2, H * 0.22, 1.0, -2, cl((t - 7.52) / 0.1))
    return f

def P_assinou(t, tl):  # 8.90-9.90  assinatura
    f = grade(cobrir(F22, 1.04 + 0.08 * io(tl / 1.0), 0.32, 0.36), quente=1.1)
    return luz_vazada(f, (t - 8.75) / 0.5)

def P_2025(t, tl):  # 9.90-12.18  ano girando na tarja preta (como no modelo)
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (2.28, 0, 0, 1.05)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 9.92, 'HAALAND · RENOVAÇÃO')
    por(f, tarja_preta(rotulo('JANEIRO', 60, F_BEBAS, BRANCO)), 0, -250, 1.0, 0, cl((t - 10.0) / 0.1)) if t >= 10.0 else None
    if t >= 10.3:
        f = contador(f, t, 10.3, 10.95, 2017, 2025, 0, 10, 240, caixa=True)
    if t >= 11.05:
        f = por(f, marca_texto('9 ANOS E MEIO', 60), 330, 60, 1.0, 3, cl((t - 11.05) / 0.1))
    return f

def P_renovou(t, tl):  # 12.18-14.50  Haaland adesivo no kraft + City
    ox, oy, z = caminho(tl, [(0, -60, 0, 1.0), (2.32, 40, -10, 1.05)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 12.2, 'ERLING HAALAND · 25 ANOS')
    f = cair(f, t, 12.18, A_HAAL, 120, 60, 2, 1.0, 0.25)
    f = cair(f, t, 13.55, A_CITY, -470, -40, -8)
    f = postit(f, t, 13.75, ['até', 'quando?'], 610, -170, 7, 250)
    return f

def P_2034(t, tl):  # 14.50-16.72  jeans + polaroid + 2034
    ox, oy, z = caminho(tl, [(0, -30, 0, 1.0), (2.2, 30, 0, 1.05)])
    f = mesa('jeans', ox, oy, z)
    f = deslizar(f, t, 14.5, POL_2034, -380, 20, -5, -80, 40)
    f = gigante(f, t, 14.86, 'ATÉ', 380, -190, 120, BRANCO, 0.04, sombra=True)
    f = gigante(f, t, 15.0, '2034', 380, 30, 330, AMAR, 0.06, sombra=True)
    return luz_vazada(f, (t - 14.35) / 0.5)

def P_9anos(t, tl):  # 16.72-18.32  contagem riscada
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (1.6, 20, 0, 1.04)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 16.74, 'TEMPO DE CONTRATO')
    f = tracos(f, t, 16.75, 9, -230, -60, 0.07)
    f = gigante(f, t, 17.45, '9,5 ANOS', 0, 200, 190, PRETO, 0.04)
    return f

def P_longos(t, tl):  # 18.32-21.56
    ox, oy, z = caminho(tl, [(0, 0, -30, 1.0), (3.24, 0, 30, 1.06)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 18.34, 'PREMIER LEAGUE · CONTRATOS')
    f = gigante(f, t, 18.32, 'UM DOS CONTRATOS', 0, -170, 150, PRETO, 0.03)
    f = gigante(f, t, 19.5, 'MAIS LONGOS', 0, 40, 210, VERM, 0.04)
    f = circulo(f, t, 20.1, 0, 40, 470, 150, 0.4)
    if t >= 20.5: f = por(f, marca_texto('DA HISTÓRIA', 70), 0, 250, 1.0, -2, cl((t - 20.5) / 0.1))
    return f

def P_porta(t, tl):  # 21.56-25.70  porta trancada + carimbo
    f = grade(cobrir(G02, 1.05 + 0.15 * io(tl / 4.1), 0.47, 0.48), quente=1.1)
    if t >= 23.4: f = (f.astype(np.float32) * (1 - 0.35 * cl((t - 23.4) / 0.2))).astype(np.uint8)
    CAM[:] = [0, 0, 1.0]
    f = carimbo(f, t, 23.5, 'SEM CLÁUSULA', -80, -40, -9, 150)
    f = carimbo(f, t, 23.9, 'DE RESCISÃO', 120, 190, -9, 130)
    f = desfocar(f, 26 * io((t - 25.3) / 0.4))
    dx, dy = tremer(t, 23.5, 16); dx2, dy2 = tremer(t, 23.9, 10)
    return deslocar(f, dx + dx2, dy + dy2)

def P_soque(t, tl):  # 25.70-27.42  "Só que..." vídeo na lousa
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.08), (1.72, 0, 0, 1.0)])
    f = mesa('lousa', ox, oy, z)
    f = maquina(f, t, 25.72, 'SÓ QUE...', 46, 30, (235, 235, 235))
    q = quadro_clip('V10', 38.0, 1.8, tl)
    video_colado(f, pb(q, 0.2), 0, 30, 1240, 1.2)
    f = zoom_blur(f, max(0, 1 - tl / 0.3) * 3)
    return flash(f, t, 25.7, 0.2, 0.8)

def P_cortica(t, tl):  # 27.42-30.74  Guardiola no mural de cortiça
    ox, oy, z = caminho(tl, [(0, -260, 0, 1.0), (1.3, -230, 0, 1.02), (1.65, 330, 0, 1.02), (3.32, 360, -10, 1.05)])
    f = mesa('cortica', ox, oy, z)
    f = maquina(f, t, 27.44, 'PEP GUARDIOLA · 2016-2026', 46, 26, (30, 20, 14))
    f = cair(f, t, 27.42, A_PEP, -420, 60, -3, 1.0, 0.25)
    f = postit(f, t, 27.65, ['foi', 'embora'], -60, -170, -6, 270)
    if t >= 28.88:
        q = quadro_clip('V10', 29.0, 2.0, t - 28.88)
        video_colado(f, pb(q, 0.6), 420, 0, 980, 2, cl((t - 28.88) / 0.1), 1.2 - 0.2 * oexpo((t - 28.88) / 0.22))
    if t >= 29.0:
        f = por(f, marca_texto('METADE DO TIME FOI JUNTO', 60), 420, 330, 1.0, -2, cl((t - 29.0) / 0.1))
    return f

def P_condenado(t, tl):  # 30.74-36.14
    ox, oy, z = caminho(tl, [(0, -60, 0, 1.0), (1.3, -60, 0, 1.03), (1.75, 120, 0, 1.03), (5.4, 160, 10, 1.07)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 30.76, 'MANCHESTER CITY · JULGAMENTO')
    f = cair(f, t, 30.76, A_CITY_PB, -480, -10, -4)
    f = carimbo(f, t, 31.54, 'CONDENADO', -480, 30, -12, 120)
    if t >= 32.26:
        f = contador(f, t, 32.26, 32.75, 0, 114, 330, -110, 300, PRETO)
    f = circulo(f, t, 32.9, 330, -110, 240, 170, 0.35)
    if t >= 33.08:
        f = por(f, tarja_preta(rotulo('DAS 115 ACUSAÇÕES', 64, F_BEBAS, BRANCO)), 330, 130, 1.0, 1, cl((t - 33.08) / 0.1))
    f = cair(f, t, 35.0, A_PL, 330, 330, 6, 0.9)
    dx, dy = tremer(t, 31.54, 18); dx2, dy2 = tremer(t, 32.26, 8)
    f = deslocar(f, dx + dx2, dy + dy2)
    return f

def P_carreira(t, tl):  # 36.14-40.70  tapete de corte
    ox, oy, z = caminho(tl, [(0, -200, 0, 1.0), (2.2, -170, 0, 1.03), (2.6, 380, 0, 1.03), (4.56, 410, -10, 1.06)])
    f = mesa('tapete', ox, oy, z)
    f = maquina(f, t, 36.16, 'HOJE', 46, 30, (235, 245, 238))
    if t < 37.3: q = quadro_clip('V01', 405.0, 1.3, t - 36.14)
    else: q = quadro_clip('V02', 151.6, 1.3, t - 37.3)
    k = (t - 36.14) / 0.22
    video_colado(f, q, -220, 0, 1120, -2 if t < 37.3 else 1.5, 1, 1.2 - 0.2 * oexpo(k))
    f = cair(f, t, 38.42, A_MEDIT, 520, -40, 3, 1.0, 0.25)
    if t >= 39.26:
        f = por(f, marca_texto('DONO DA PRÓPRIA CARREIRA', 64), 470, 330, 1.0, -2, cl((t - 39.26) / 0.1))
    return flash(f, t, 36.14, 0.25, 0.9)

def P_gaiola(t, tl):  # 40.70-42.72
    f = grade(cobrir(G01, 1.0 + 0.16 * io(tl / 2.0), 0.5, 0.42), quente=1.5, bloom=0.45)
    f = luz_vazada(f, (t - 40.55) / 0.55)
    f = gigante(f, t, 41.42, 'GAIOLA DE OURO', W / 2, H * 0.2, 170, (255, 214, 90), 0.04, mundo=False, sombra=True)
    return f

def P_saida(t, tl):  # 42.72-45.18
    f = grade(cobrir(G02, 1.02 + 0.25 * io(tl / 2.46), 0.5, 0.45), quente=1.0)
    f = desfocar(f, 16 * (1 - ocub(tl / 0.35)))
    f = gigante(f, t, 43.9, 'PORTA DE SAÍDA?', W / 2, H * 0.8, 160, BRANCO, 0.035, mundo=False, sombra=True)
    return f

def chroma(q):
    x = q.astype(np.int16); r, g, b = x[..., 0], x[..., 1], x[..., 2]
    d = g - np.maximum(r, b)
    a = cv2.GaussianBlur(np.clip(255 - (d - 40) * 4, 0, 255).astype(np.uint8), (0, 0), 0.8)
    out = np.dstack([q, a]); sp = d > 20
    out[..., 1][sp] = np.maximum(out[..., 0], out[..., 2])[sp]
    return out

def P_inscreve(t, tl):  # 45.18-48.44  animação do usuário sobre o kraft
    ox, oy, z = caminho(tl, [(0, 0, -20, 1.0), (3.26, 0, 10, 1.04)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 45.2, 'ANTES DE CONTINUAR')
    f = cair(f, t, 45.2, A_HAAL, 0, -150, 0, 0.72, 0.25)
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    return colar(f, chroma(q), W / 2, H / 2 + 300, 1.15)

def P_timeline(t, tl):  # 48.44-52.98  linha do tempo com adesivos
    ox, oy, z = caminho(tl, [(0, -150, 0, 1.06), (2.0, -300, 0, 1.0), (4.54, 300, 0, 1.0)])
    f = mesa('papel', ox, oy, z)
    f = maquina(f, t, 48.46, 'A CARREIRA INTEIRA · 2017-2026')
    pts = [(-900, 60), (-300, -20), (300, 60), (900, -20)]
    k = (t - 50.4) / 2.2
    if k > 0:  # tracejado vermelho se desenhando
        P = [tela(*p) for p in pts]; seg = list(zip(P, P[1:])); tot = sum(math.dist(a, b) for a, b in seg); alvo = tot * cl(k); per = 0
        for a, b in seg:
            L = math.dist(a, b); d = 0
            while d < L and per + d < alvo:
                d2 = min(d + 28, L, alvo - per)
                p1 = (a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L); p2 = (a[0] + (b[0] - a[0]) * d2 / L, a[1] + (b[1] - a[1]) * d2 / L)
                cv2.line(f, tuple(map(int, p1)), tuple(map(int, p2)), VERM, 6, cv2.LINE_AA); d += 46
            per += L
    for (x, y), e, t0, nm in zip(pts, [A_MOLDE, A_SALZ, A_BVB, A_CITY2], [50.56, 51.04, 51.58, 52.26],
                                  ['MOLDE · 2017', 'SALZBURG · 2019', 'DORTMUND · 2020', 'CITY · 2022']):
        f = cair(f, t, t0, e, x, y)
        if t >= t0 + 0.1: por(f, tarja_preta(rotulo(nm, 40, F_BEBAS, BRANCO), pad=18), x, y + 150, 1.0, 0, cl((t - t0 - 0.1) / 0.1))
    f = gigante(f, t, 48.6, 'A CARREIRA INTEIRA', W / 2, 230, 120, PRETO, 0.03, mundo=False)
    return f

def P_fotos(t, tl):  # 52.98-57.16  polaroids Molde -> Salzburg no kraft
    ox, oy, z = caminho(tl, [(0, -330, 0, 1.0), (1.2, -300, 0, 1.02), (1.5, 280, 0, 1.02), (4.18, 320, 10, 1.06)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 53.0, 'ONDE TUDO COMEÇOU')
    f = deslizar(f, t, 52.98, POL_MOLDE, -330, 0, -6, -60, 60)
    f = deslizar(f, t, 54.36, POL_SALZ, 300, -20, 4, 60, 60)
    f = carimbo(f, t, 54.88, 'NUNCA SE PRENDEU', 520, 300, -7, 90)
    return f

def P_responsavel(t, tl):  # 57.16-59.22  cartela preta
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (2.06, 0, 0, 1.05)])
    f = mesa('preto', ox, oy, z)
    f = deslizar(f, t, 57.16, POL_RAIOLA, -560, 0, -5, -40, 40)
    f = maquina(f, t, 57.2, 'O HOMEM POR TRÁS DE TUDO', 46, 26, (220, 220, 220))
    f = gigante(f, t, 57.3, 'O RESPONSÁVEL', 300, 0, 160, BRANCO, 0.035)
    return f

def terco_inferior(f, t, t0, nome, funcao, x=110, y=860):
    """Lower third do modelo: caixa amarela com nome preto + linha branca em faixa preta."""
    if t < t0: return f
    k = oexpo((t - t0) / 0.3)
    g = rotulo(nome, 78, F_COND, PRETO); h, w = g.shape[:2]
    box = np.zeros((h + 6, w + 30, 4), np.uint8); box[..., :3] = AMAR; box[..., 3] = 255
    box = alpha_over(box, np.pad(g, ((0, 6), (15, 15), (0, 0))))
    rev = max(1, int(box.shape[1] * k)); b2 = box[:, :rev]
    colar(f, b2, x + rev / 2, y, 1.0)
    k2 = oexpo((t - t0 - 0.18) / 0.3)
    if k2 > 0:
        g2 = rotulo(funcao, 40, F_BEBAS, BRANCO); bar = np.zeros((g2.shape[0] + 4, g2.shape[1] + 24, 4), np.uint8); bar[..., 3] = 240
        bar = alpha_over(bar, np.pad(g2, ((0, 4), (12, 12), (0, 0))))
        rv = max(1, int(bar.shape[1] * k2)); colar(f, bar[:, :rv], x + rv / 2, y + h / 2 + 34, 1.0)
    return f

def P_raiola(t, tl):  # 59.22-63.0
    f = grade(cobrir(F06, 1.12 + 0.12 * io(tl / 3.8), 0.68, 0.22), quente=1.1)
    f = flash(f, t, 59.22, 0.22, 0.7)
    f = terco_inferior(f, t, 59.4, 'MINO RAIOLA', 'EMPRESÁRIO · 1967-2022')
    CAM[:] = [0, 0, 1.0]
    f = carimbo(f, t, 61.0, 'O MAIS TEMIDO', 450, -330, 6, 100)
    return f

PLANOS = [
    (0.00, 1.05, P_escuta), (1.05, 2.80, P_maior), (2.80, 3.90, P_preso), (3.90, 6.86, P_mesa1),
    (6.86, 8.90, P_papel), (8.90, 9.90, P_assinou), (9.90, 12.18, P_2025), (12.18, 14.50, P_renovou),
    (14.50, 16.72, P_2034), (16.72, 18.32, P_9anos), (18.32, 21.56, P_longos), (21.56, 25.70, P_porta),
    (25.70, 27.42, P_soque), (27.42, 30.74, P_cortica), (30.74, 36.14, P_condenado), (36.14, 40.70, P_carreira),
    (40.70, 42.72, P_gaiola), (42.72, 45.18, P_saida), (45.18, 48.44, P_inscreve), (48.44, 52.98, P_timeline),
    (52.98, 57.16, P_fotos), (57.16, 59.22, P_responsavel), (59.22, 63.0, P_raiola),
]

# ---------------- acabamento ----------------
MARCA = rotulo('Canetando', 38, F_INTER, BRANCO, sombra=True)
GRAO = [np.random.default_rng(100 + i).normal(0, 4.5, (H // 2, W // 2)).astype(np.float32) for i in range(6)]
def acabar(f, t, i):
    dx, dy = mao(t, 2.5); f = deslocar(f, dx, dy)
    g = cv2.resize(GRAO[i % 6], (W, H))[..., None]
    f = np.clip(f.astype(np.float32) + g, 0, 255).astype(np.uint8)
    return colar(f, MARCA, W - 150, 52, 0.9, 0, a=0.9)

def quadro(t, i=0):
    for a, b, fn in PLANOS:
        if a <= t < b: return acabar(fn(t, t - a), t, i)
    a, b, fn = PLANOS[-1]; return acabar(fn(t, t - a), t, i)

def tempo(i): return (i // 3) * 0.1 + [0, 0.033, 0.066][i % 3]

if __name__ == '__main__':
    arg = sys.argv[3] if len(sys.argv) > 3 else None
    n = int(DUR * FPS)
    if arg and arg.startswith('parte:'):
        _, a, b = arg.split(':'); idx = range(int(a), min(int(b), n))
    elif arg:
        for ts in arg.split(','):
            Image.fromarray(quadro(float(ts))).save(f'{OUT}_{ts}.jpg', quality=88)
        sys.exit()
    else: idx = range(n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for k, i in enumerate(idx):
        p.stdin.write(quadro(tempo(i), i).tobytes())
        if k % 150 == 0: print(f'{k}/{len(idx)}', flush=True)
    p.stdin.close(); p.wait()
