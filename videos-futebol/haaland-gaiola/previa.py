"""Prévia (0:00-1:03) do vídeo "Haaland: a gaiola de ouro" no padrão Canetando.
Uso: python3 previa.py <pasta_recortes> <saida.mp4> [lento=0]
Recortes (PNG com alpha) vêm de rembg: F01 F03 F04 F05 F06 F12.
"""
import sys, os, math, subprocess, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, 'imagens'); SRC = os.path.join(AQUI, 'fontes')
CUT = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1920, 1080, 30
DUR = 63.0
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
if not os.path.exists(FX): FX = FB
BRANCO, VERDE, VERMELHO, AMARELO, AZUL = (255,255,255), (59,224,59), (232,20,30), (255,212,0), (31,111,255)
rng = np.random.default_rng(7)

# ---------------- curvas ----------------
def cl(x): return max(0.0, min(1.0, x))
def io(x): x = cl(x); return x*x*(3-2*x)
def oexpo(x): x = cl(x); return 1 - 2**(-10*x) if x < 1 else 1
def oback(x, s=1.7): x = cl(x) - 1; return 1 + (s+1)*x**3 + s*x**2

# ---------------- imagens ----------------
def ler(p):
    im = Image.open(p).convert('RGBA'); return np.array(im)
def rgb(a): return a[..., :3].copy() if a.shape[2] == 4 else a

def cobrir(img, s, fx, fy, ang=0.0, ox=0, oy=0):
    """Ken Burns: imagem cobre o quadro, escala s, centrada no ponto (fx,fy) da imagem."""
    h, w = img.shape[:2]
    base = max(W / w, H / h) * s
    cx, cy = fx * w, fy * h
    # limita para não mostrar borda
    half_w, half_h = W / 2 / base, H / 2 / base
    cx = min(max(cx, half_w), w - half_w); cy = min(max(cy, half_h), h - half_h)
    M = cv2.getRotationMatrix2D((cx, cy), ang, base)
    M[0, 2] += W / 2 - cx + ox; M[1, 2] += H / 2 - cy + oy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def colar(dst, src, cx, cy, s=1.0, ang=0.0, a=1.0):
    """Cola RGBA src centrado em (cx,cy) com escala/rotação/alpha."""
    if a <= 0.003 or s <= 0.01: return dst
    h, w = src.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, s)
    M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    # recorte da área útil para acelerar
    corners = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    x0, y0 = np.floor(corners.min(0)).astype(int); x1, y1 = np.ceil(corners.max(0)).astype(int)
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return dst
    M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
    warped = cv2.warpAffine(src, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = warped[..., 3:4].astype(np.float32) / 255 * a
    reg = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (reg * (1 - al) + warped[..., :3].astype(np.float32) * al).astype(np.uint8)
    return dst

def contorno(rgba, esp=14, glow=True, cor=(255, 255, 255)):
    """Contorno branco grosso + brilho atrás do recorte."""
    pad = esp * 4
    a = np.pad(rgba, ((pad, pad), (pad, pad), (0, 0)))
    al = a[..., 3]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * esp + 1, 2 * esp + 1))
    dil = cv2.dilate((al > 100).astype(np.uint8) * 255, k)
    dil = cv2.GaussianBlur(dil, (0, 0), 1.2)
    out = np.zeros_like(a)
    if glow:
        g = cv2.GaussianBlur(dil, (0, 0), esp * 1.6).astype(np.float32) * 0.85
        out[..., :3] = cor; out[..., 3] = np.clip(g, 0, 255).astype(np.uint8)
    # camada contorno
    o2 = np.zeros_like(a); o2[..., :3] = cor; o2[..., 3] = dil
    out = alpha_over(out, o2); out = alpha_over(out, a)
    return out

def alpha_over(b, t):
    ab = b[..., 3:4].astype(np.float32) / 255; at = t[..., 3:4].astype(np.float32) / 255
    ao = at + ab * (1 - at)
    co = (t[..., :3] * at + b[..., :3] * ab * (1 - at)) / np.maximum(ao, 1e-4)
    return np.concatenate([co, ao * 255], 2).clip(0, 255).astype(np.uint8)

def pb(f, k=1.0):
    g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)[..., None].repeat(3, 2)
    return (f * (1 - k) + g * k).astype(np.uint8)
def escurecer(f, k): return (f.astype(np.float32) * k).astype(np.uint8)
def contraste(f, c=1.12, sat=1.1):
    x = f.astype(np.float32)
    g = x.mean(2, keepdims=True); x = g + (x - g) * sat
    x = (x - 128) * c + 128
    return x.clip(0, 255).astype(np.uint8)

def encolher(rgba, larg):
    h, w = rgba.shape[:2]; s = larg / w
    return cv2.resize(rgba, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)

def logo_branco(rgba):
    """Logo roxo da Premier League sobre fundo branco -> logo branco com alpha."""
    x = rgba[..., :3].astype(np.float32).mean(2)
    al = np.clip((235 - x) / 140, 0, 1) * 255
    out = np.zeros_like(rgba); out[..., :3] = 255; out[..., 3] = al.astype(np.uint8)
    ys, xs = np.where(al > 40); out = out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return out

# ---------------- fundo da casa ----------------
def fundo_lousa():
    n = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 3); n = cv2.resize(n, (W, H))
    f = rng.normal(0, 1, (H, W)).astype(np.float32)
    base = 24 + n * 5 + f * 3
    # arranhões
    img = np.clip(base, 0, 255).astype(np.uint8)
    for _ in range(140):
        x, y = rng.integers(0, W), rng.integers(0, H); L = rng.integers(20, 120); a = rng.uniform(0, math.pi)
        cv2.line(img, (x, y), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), int(rng.integers(30, 44)), 1, cv2.LINE_AA)
    return cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
LOUSA = fundo_lousa()
yy, xx = np.mgrid[0:H, 0:W]
VIN = (1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.2).clip(0.25, 1).astype(np.float32)[..., None]
def vinheta(f, k=1.0): return (f.astype(np.float32) * (1 - k + k * VIN)).astype(np.uint8)

# ---------------- texto ----------------
_fc = {}
def fonte(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
_tc = {}
def texto(linhas, tam=110, fonte_p=FB, esp_linha=1.08, sombra=True, ouro=False, contorno_px=0):
    """linhas = [[(txt, cor), ...], ...] -> RGBA recortado."""
    key = (str(linhas), tam, fonte_p, ouro, contorno_px)
    if key in _tc: return _tc[key]
    f = fonte(fonte_p, tam)
    larg = [sum(f.getlength(t) for t, c in ln) for ln in linhas]
    lh = int(tam * esp_linha)
    Wt, Ht = int(max(larg)) + 80, lh * len(linhas) + 80
    im = Image.new('RGBA', (Wt, Ht), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(linhas):
        x = (Wt - larg[i]) / 2; y = 40 + i * lh
        for t, c in ln:
            if c == 'ouro':
                m = Image.new('L', (Wt, Ht), 0); ImageDraw.Draw(m).text((x, y), t, font=f, fill=255)
                grad = np.zeros((Ht, Wt, 3), np.uint8)
                g = np.linspace(0, 1, Ht)[:, None]
                top, mid, bot = np.array([255, 244, 170]), np.array([232, 170, 30]), np.array([140, 85, 0])
                col = np.where(g < 0.5, top + (mid - top) * (g / 0.5)[..., None][:, :, 0:1].squeeze(-1), mid + (bot - mid) * ((g - 0.5) / 0.5))
                grad[:] = col[:, None, :].astype(np.uint8)
                lay = Image.fromarray(np.dstack([grad, np.array(m)]))
                im = Image.alpha_composite(im, lay); d = ImageDraw.Draw(im)
            else:
                if contorno_px: d.text((x, y), t, font=f, fill=c, stroke_width=contorno_px, stroke_fill=(0, 0, 0))
                else: d.text((x, y), t, font=f, fill=c)
            x += f.getlength(t)
    if sombra:
        s = im.split()[3].filter(ImageFilter.GaussianBlur(10))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(s.point(lambda v: int(v * 0.85)))
        im = Image.alpha_composite(sh, im)
    a = np.array(im); _tc[key] = a
    return a

def pop(f, t, t0, rgba, cx=W / 2, cy=H / 2, dur=0.22, ang=0.0, s1=1.0):
    """Entrada em pop: 30% -> 100% com rebote (V04/V09)."""
    if t < t0: return f
    k = (t - t0) / dur
    s = (0.3 + 0.7 * oback(k)) * s1 if k < 1 else s1 * (1 + 0.025 * min((t - t0 - dur) / 2, 1))
    return colar(f, rgba, cx, cy, s, ang, a=cl(k * 3))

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
    cap.release()
    _clips[key] = (fr, fps); return _clips[key]

def quadro_clip(nome, ini, dur, tl):
    fr, fps = clip(nome, ini, dur)
    return fr[min(int(tl * fps), len(fr) - 1)]

def card(f, q, tl, esc=0.80, ang=0.0, borda=10):
    """Vídeo de terceiro dentro de card com borda branca arredondada (marca d'água preservada)."""
    bg = cv2.resize(cv2.GaussianBlur(cv2.resize(q, (W // 8, H // 8)), (0, 0), 3), (W, H))
    f[:] = escurecer(pb(bg, 0.5), 0.45)
    s = esc * (1 + 0.035 * io(tl / 2.5))
    w = int(W * s); h = int(w * q.shape[0] / q.shape[1])
    im = cv2.resize(q, (w, h))
    r = 26
    rgba = np.zeros((h + 2 * borda, w + 2 * borda, 4), np.uint8)
    m = np.zeros(rgba.shape[:2], np.uint8)
    cv2.rectangle(m, (r, 0), (m.shape[1] - r, m.shape[0]), 255, -1); cv2.rectangle(m, (0, r), (m.shape[1], m.shape[0] - r), 255, -1)
    for cx_, cy_ in [(r, r), (m.shape[1] - r, r), (r, m.shape[0] - r), (m.shape[1] - r, m.shape[0] - r)]:
        cv2.circle(m, (cx_, cy_), r, 255, -1, cv2.LINE_AA)
    rgba[..., :3] = 255; rgba[..., 3] = m
    mi = np.zeros((h, w), np.uint8); r2 = r - borda // 2
    cv2.rectangle(mi, (r2, 0), (w - r2, h), 255, -1); cv2.rectangle(mi, (0, r2), (w, h - r2), 255, -1)
    for cx_, cy_ in [(r2, r2), (w - r2, r2), (r2, h - r2), (w - r2, h - r2)]:
        cv2.circle(mi, (cx_, cy_), r2, 255, -1, cv2.LINE_AA)
    inner = rgba[borda:borda + h, borda:borda + w]
    a = mi[..., None].astype(np.float32) / 255
    inner[..., :3] = (im * a + inner[..., :3] * (1 - a)).astype(np.uint8)
    # sombra
    sh = np.zeros_like(rgba); sh[..., 3] = cv2.GaussianBlur(m, (0, 0), 18) // 2
    colar(f, sh, W / 2 + 10, H / 2 + 18, 1.0, ang)
    colar(f, rgba, W / 2, H / 2, 1.0, ang)
    return f

# ---------------- efeitos ----------------
def flash(f, t, tc, dur=0.28, forca=1.0):
    if tc <= t < tc + dur:
        k = (1 - (t - tc) / dur) ** 2 * forca
        f[:] = (f.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8)
    return f

def zoom_blur(f, forca):
    if forca <= 0.01: return f
    acc = f.astype(np.float32); n = 5
    for i in range(1, n):
        s = 1 + forca * 0.06 * i
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        acc += cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return (acc / n).astype(np.uint8)

def glitch(f, forca, seed):
    if forca <= 0.01: return f
    r = np.random.default_rng(seed)
    out = f.copy(); d = int(18 * forca)
    out[..., 0] = np.roll(f[..., 0], d, 1); out[..., 2] = np.roll(f[..., 2], -d, 1)
    for _ in range(int(10 * forca)):
        y = r.integers(0, H - 40); hh = r.integers(8, 60); dx = r.integers(-90, 90)
        out[y:y + hh] = np.roll(out[y:y + hh], int(dx * forca), 1)
    noise = r.integers(0, 60, (H, W, 1), dtype=np.uint8)
    return np.clip(out.astype(np.int16) + (noise * forca * 0.6).astype(np.int16) - 15, 0, 255).astype(np.uint8)

def tremer(t, t0, forca=22, dur=0.35):
    if not (t0 <= t < t0 + dur): return 0, 0
    k = 1 - (t - t0) / dur
    return forca * k * math.sin(t * 90), forca * k * math.cos(t * 77)

def deslocar(f, dx, dy):
    if abs(dx) < 0.5 and abs(dy) < 0.5: return f
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)

def mao(t, amp=4):
    """balanço de mão contínuo (câmera nunca parada)."""
    return amp * math.sin(t * 1.3) + amp * 0.6 * math.sin(t * 2.7 + 1), amp * math.cos(t * 1.1) + amp * 0.5 * math.sin(t * 3.1)

# ---------------- elementos da casa ----------------
def etiqueta(f, t, t0, nome, funcao, x=120, y=820, cor=VERMELHO):
    """Nome estilo documentário: barra que cresce + texto revelado + linha fina."""
    if t < t0: return f
    k = oexpo((t - t0) / 0.35)
    fb = fonte(FB, 64); fm = fonte(FM, 34)
    wn = int(fb.getlength(nome)) + 60
    ov = Image.fromarray(f); d = ImageDraw.Draw(ov, 'RGBA')
    d.rectangle([x, y, x + 12, y + 128], fill=cor + (255,))
    rev = int(wn * k)
    lay = Image.new('RGBA', (wn, 90), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((20, 0), nome, font=fb, fill=(255, 255, 255, 255))
    lay = lay.crop((0, 0, max(rev, 1), 90)); ov.paste(lay, (x + 20, y - 4), lay)
    d.line([x + 32, y + 84, x + 32 + int((wn - 20) * k), y + 84], fill=(255, 255, 255, 200), width=2)
    k2 = oexpo((t - t0 - 0.2) / 0.35)
    if k2 > 0: d.text((x + 34, y + 92), funcao, font=fm, fill=(230, 230, 230, int(255 * k2)))
    return np.array(ov)

def carimbo(f, t, t0, txt, cx, cy, ang=-8, tam=120):
    if t < t0: return f
    k = (t - t0) / 0.14
    s = 2.2 - 1.2 * oexpo(k) if k < 1 else 1.0
    key = ('car', txt, tam)
    if key not in _tc:
        fb = fonte(FB, tam); wt = int(fb.getlength(txt)) + 80; ht = int(tam * 1.4)
        im = Image.new('RGBA', (wt, ht), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([6, 6, wt - 6, ht - 6], outline=VERMELHO + (255,), width=12)
        d.text((40, (ht - tam * 1.2) / 2), txt, font=fb, fill=VERMELHO + (255,))
        a = np.array(im)
        # textura de estêncil gasto
        n = (np.random.default_rng(3).random(a.shape[:2]) > 0.08).astype(np.uint8)
        n = cv2.erode(n, np.ones((2, 2), np.uint8))
        a[..., 3] = (a[..., 3] * n).astype(np.uint8); _tc[key] = a
    return colar(f, _tc[key], cx, cy, s, ang, a=cl(k * 2))

def digitos(f, t, t0, txt, cx, cy, tam=260, cor=BRANCO, passo=0.12, cursor=False):
    """Dígitos entram um por um subindo com quique."""
    if t < t0: return f
    fb = fonte(FB, tam)
    tot = fb.getlength(txt); x = cx - tot / 2
    for i, ch in enumerate(txt):
        ti = t0 + i * passo
        if t >= ti:
            k = (t - ti) / 0.22
            dy = (1 - oback(k)) * 120 if k < 1 else 0
            g = texto([[(ch, cor)]], tam)
            colar(f, g, x + fb.getlength(ch) / 2, cy + dy, 1.0, 0, a=cl(k * 3))
        x += fb.getlength(ch)
    if cursor and int(t * 2.5) % 2 == 0:
        ov = Image.fromarray(f); ImageDraw.Draw(ov).rectangle([x + 10, cy - tam * 0.38, x + 26, cy + tam * 0.42], fill=cor); f[:] = np.array(ov)
    return f

def linha_tracejada(f, pts, k, cor=(255, 255, 255), esp=5, traco=26, vao=16):
    """Desenha a polilinha tracejada até a fração k."""
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(math.dist(a, b) for a, b in seg); alvo = tot * cl(k); per = 0.0
    for a, b in seg:
        L = math.dist(a, b); d = 0.0
        while d < L and per + d < alvo:
            d2 = min(d + traco, L, alvo - per)
            p1 = (a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L)
            p2 = (a[0] + (b[0] - a[0]) * d2 / L, a[1] + (b[1] - a[1]) * d2 / L)
            cv2.line(f, tuple(map(int, p1)), tuple(map(int, p2)), cor, esp, cv2.LINE_AA)
            d += traco + vao
        per += L
    return f

def x_vermelho(f, t, t0, cx, cy, tam=300, esp=34):
    if t < t0: return f
    k1 = oexpo((t - t0) / 0.18); k2 = oexpo((t - t0 - 0.12) / 0.18)
    ov = f.copy()
    a = (cx - tam, cy - tam); b = (cx + tam, cy + tam)
    cv2.line(ov, a, (int(a[0] + (b[0] - a[0]) * k1), int(a[1] + (b[1] - a[1]) * k1)), VERMELHO, esp, cv2.LINE_AA)
    if k2 > 0:
        c = (cx + tam, cy - tam); e = (cx - tam, cy + tam)
        cv2.line(ov, c, (int(c[0] + (e[0] - c[0]) * k2), int(c[1] + (e[1] - c[1]) * k2)), VERMELHO, esp, cv2.LINE_AA)
    return ov

def particulas(f, t, n=70, cor=(255, 170, 60), seed=1):
    r = np.random.default_rng(seed)
    px = r.uniform(0, W, n); py0 = r.uniform(0, H, n); vel = r.uniform(30, 90, n); sz = r.uniform(1.5, 4, n)
    py = (py0 - vel * t) % H
    lay = np.zeros((H, W), np.float32)
    for x, y, s in zip(px, py, sz): cv2.circle(lay, (int(x), int(y)), int(s), 1.0, -1, cv2.LINE_AA)
    lay = lay + cv2.GaussianBlur(lay, (0, 0), 6) * 2
    add = lay[..., None] * np.array(cor, np.float32)[None, None] * 0.8
    return np.clip(f.astype(np.float32) + add, 0, 255).astype(np.uint8)

def botao(f, t, t0, txt, cx, cy, cor, cor_txt=BRANCO, tam=58, clique=None, txt2=None, cor2=None):
    if t < t0: return f
    fb = fonte(FB, tam); wt = int(fb.getlength(txt2 if (clique and t >= clique and txt2) else txt)) + 100; ht = int(tam * 1.9)
    c = cor2 if (clique and t >= clique and cor2) else cor
    tx = txt2 if (clique and t >= clique and txt2) else txt
    im = Image.new('RGBA', (wt, ht), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, wt - 1, ht - 1], radius=ht // 2, fill=c + (255,))
    d.text((50, (ht - tam * 1.22) / 2), tx, font=fb, fill=cor_txt + (255,))
    k = (t - t0) / 0.22; s = 0.3 + 0.7 * oback(k) if k < 1 else 1.0
    if clique and clique <= t < clique + 0.18: s *= 0.9
    return colar(f, np.array(im), cx, cy, s, 0, a=cl(k * 3))

def cursor(f, x, y):
    pts = np.array([[0, 0], [0, 46], [12, 35], [21, 56], [29, 52], [20, 32], [36, 32]], np.int32) + [int(x), int(y)]
    cv2.fillPoly(f, [pts], (255, 255, 255), cv2.LINE_AA); cv2.polylines(f, [pts], True, (0, 0, 0), 2, cv2.LINE_AA)
    return f

# ---------------- carregar material ----------------
def cutout(nome, larg):
    return contorno(encolher(ler(os.path.join(CUT, nome + '.png')), larg), esp=12)
def foto(nome): return rgb(ler(os.path.join(IMG, nome)))
def escudo(nome, larg): return encolher(ler(os.path.join(IMG, nome)), larg)

G01 = foto('G01_gaiola.jpg'); G02 = foto('G02_porta.jpg'); G04 = foto('G04_contrato.jpg')
F02 = foto('F02_2034.webp'); F03 = foto('F03_molde.jpg'); F04 = foto('F04_salzburg.jpg')
F06 = foto('F06_raiola.jpg'); F22 = foto('F22_assinando.webp')
C01 = cutout('F01', 760); C05 = cutout('F05', 700); C12 = cutout('F12', 620)
E01 = escudo('E01_city.png', 420); E05 = escudo('E05_real.png', 300); E06 = escudo('E06_barcelona.webp', 320)
EM = escudo('E04_molde.png', 250); ES = escudo('E03_salzburg.png', 220); ED = escudo('E02_dortmund.webp', 230); EC = escudo('E01_city.png', 240)
EPL = encolher(logo_branco(ler(os.path.join(IMG, 'E07_premier.webp'))), 420)

# ---------------- planos (início, fim, função) ----------------
def P_escuta(t, tl):  # 0.00-1.05 "Escuta isso"
    f = cobrir(G01, 1.06 + 0.05 * io(tl / 1.05), 0.5, 0.45)
    f = vinheta(escurecer(pb(f, 0.6), 0.45))
    f = pop(f, t, 0.0, texto([[('ESCUTA ', BRANCO), ('ISSO.', AMARELO)]], 150))
    return f

def P_maior(t, tl):  # 1.05-2.80 gols do City em card
    cortes = [('V03', 887.0), ('V03', 75.0), ('V03', 253.0)]
    i = min(int(tl / 0.58), 2); sub = tl - i * 0.58
    q = quadro_clip(cortes[i][0], cortes[i][1], 0.7, sub)
    f = np.zeros((H, W, 3), np.uint8); f = card(f, contraste(q, 1.12, 1.15), sub, 0.78)
    f = pop(f, t, 1.22, texto([[('O MAIOR ', BRANCO), ('CENTROAVANTE', VERDE), (' DO MUNDO', BRANCO)]], 70), cy=H - 50)
    return f

def P_preso(t, tl):  # 2.80-3.90 "está preso"
    f = cobrir(G01, 1.25 - 0.17 * oexpo(tl / 0.5), 0.5, 0.5)
    f = vinheta(contraste(f, 1.1, 1.1))
    f = zoom_blur(f, max(0, 1 - tl / 0.2) * 3)
    if t >= 3.06:
        g = texto([[('PRESO', VERMELHO)]], 330, contorno_px=4)
        f = pop(f, t, 3.06, g, cy=H / 2 + 20, dur=0.16)
    dx, dy = tremer(t, 3.06, 26); return deslocar(f, dx, dy)

def P_proposta(t, tl):  # 3.90-5.72
    f = vinheta(LOUSA.copy())
    f = pop(f, t, 3.95, E05, W * 0.24, H * 0.42, ang=6)
    f = pop(f, t, 4.15, E06, W * 0.76, H * 0.42, ang=-6)
    f = pop(f, t, 4.36, texto([[('NÃO', VERMELHO), (' POR FALTA DE', BRANCO)], [('PROPOSTA', VERDE)]], 104), cy=H * 0.72)
    return f

def P_lesao(t, tl):  # 5.72-6.86
    f = vinheta(LOUSA.copy())
    f = pop(f, t, 5.75, texto([[('NÃO', VERMELHO), (' POR', BRANCO)], [('LESÃO', BRANCO)]], 150))
    return x_vermelho(f, t, 6.15, W // 2, int(H * 0.6), 120, 22) if False else f

def P_papel(t, tl):  # 6.86-8.90 contrato
    f = cobrir(G04, 1.05 + 0.18 * io(tl / 2.04), 0.42, 0.7)
    f = vinheta(escurecer(f, 0.85))
    f = pop(f, t, 7.52, texto([[('UM ', BRANCO), ('PAPEL', AMARELO)]], 120), cy=H * 0.2)
    return f

def P_assinou(t, tl):  # 8.90-9.90 assinatura (foto)
    f = cobrir(F22, 1.04 + 0.08 * io(tl / 1.0), 0.32, 0.36)
    f = vinheta(contraste(f))
    f = flash(f, t, 8.9, 0.2, 0.7)
    return f

def P_2025(t, tl):  # 9.90-12.18
    f = vinheta(LOUSA.copy())
    f = pop(f, t, 10.04, texto([[('JANEIRO', BRANCO)]], 80), cy=H * 0.3)
    f = digitos(f, t, 10.5, '2025', W / 2, H * 0.56, 300, AMARELO, 0.12, cursor=t < 11.2)
    return f

def P_renovou(t, tl):  # 12.18-14.50
    bg = cobrir(G01, 1.1 + 0.04 * io(tl / 2.3), 0.5, 0.55)
    f = vinheta(escurecer(pb(bg, 1.0), 0.32))
    f = particulas(f, t, 60, (255, 200, 90))
    f = pop(f, t, 13.55, E01, W * 0.25, H * 0.48, ang=-5)
    k = (t - 12.18) / 0.25; s = 0.3 + 0.7 * oback(k) if k < 1 else 1 + 0.03 * io((t - 12.43) / 2)
    f = colar(f, C01, W * 0.62, H * 0.5 + 60, s * 1.0, 0, a=cl(k * 3))
    return f

def P_2034(t, tl):  # 14.50-16.72
    f = cobrir(F02, 1.05 + 0.10 * io(tl / 2.2), 0.5, 0.3)
    f = vinheta(contraste(f))
    f = flash(f, t, 14.5, 0.18, 0.6)
    f = pop(f, t, 14.86, texto([[('ATÉ ', BRANCO), ('2034', AMARELO)]], 120), W * 0.18, H * 0.16)
    return f

def P_9anos(t, tl):  # 16.72-18.32
    f = vinheta(LOUSA.copy())
    n = min(9.5, 9.5 * oexpo((t - 16.72) / 0.7))
    s = f'{n:.1f}'.replace('.', ',')
    g = texto([[(s, AMARELO), (' ANOS', BRANCO)]], 230)
    f = colar(f, g, W / 2, H / 2, 1 + 0.03 * io(tl / 1.6))
    return f

def P_longos(t, tl):  # 18.32-21.56
    f = cobrir(G04, 1.12 + 0.06 * io(tl / 3.2), 0.5, 0.5)
    f = vinheta(escurecer(pb(f, 1.0), 0.28))
    if t < 19.5:
        f = pop(f, t, 18.32, texto([[('UM DOS ', BRANCO), ('CONTRATOS', BRANCO)]], 120))
    else:
        f = pop(f, t, 19.5, texto([[('MAIS ', BRANCO), ('LONGOS', VERDE)], [('DA HISTÓRIA', BRANCO)]], 120))
    return f

def P_porta(t, tl):  # 21.56-25.70 porta + X
    f = cobrir(G02, 1.05 + 0.15 * io(tl / 4.1), 0.47, 0.48)
    f = vinheta(escurecer(f, 0.9 if t < 23.48 else 0.55))
    if t >= 23.48:
        f = x_vermelho(f, t, 23.5, int(W * 0.47 / 1.0) + 40, int(H * 0.45), 230, 30)
        f = pop(f, t, 23.64, texto([[('SEM ', BRANCO), ('CLÁUSULA', BRANCO)], [('DE ', BRANCO), ('RESCISÃO', VERMELHO)]], 104), W * 0.5, H * 0.8)
    return f

def P_soque(t, tl):  # 25.70-27.42 glitch + volta do Guardiola
    q = quadro_clip('V10', 38.0, 1.8, tl)
    f = np.zeros((H, W, 3), np.uint8); f = card(f, pb(q, 0.25), tl, 0.84)
    f = glitch(f, max(0, 1 - tl / 0.32), int(t * 30))
    return f

def P_tecnico(t, tl):  # 27.42-28.88
    f = vinheta(escurecer(pb(LOUSA, 1), 1.0))
    k = (t - 27.42) / 0.25; s = 0.3 + 0.7 * oback(k) if k < 1 else 1 + 0.03 * io((t - 27.67) / 1.5)
    f = colar(f, C12, W * 0.32, H * 0.55 + 40, s, 0, a=cl(k * 3))
    f = pop(f, t, 27.6, texto([[('O TÉCNICO', BRANCO)], [('FOI ', BRANCO), ('EMBORA', VERMELHO)]], 110), W * 0.68, H * 0.5)
    return f

def P_metade(t, tl):  # 28.88-30.74
    q = quadro_clip('V10', 29.0, 2.0, tl)
    f = np.zeros((H, W, 3), np.uint8); f = card(f, pb(q, 0.85), tl, 0.78)
    f = pop(f, t, 29.0, texto([[('METADE', AMARELO), (' DO TIME', BRANCO)]], 70), cy=H - 50)
    return f

def P_condenado(t, tl):  # 30.74-36.14
    f = vinheta(LOUSA.copy())
    e = E01.copy(); e[..., :3] = pb(e[..., :3], 1.0)
    f = pop(f, t, 30.76, e, W * 0.27, H * 0.5)
    f = carimbo(f, t, 31.54, 'CONDENADO', W * 0.27, H * 0.52, -10, 118)
    if t >= 32.26:
        n = int(min(114, 114 * oexpo((t - 32.26) / 0.45)))
        g = texto([[(str(n), AMARELO)]], 300)
        f = colar(f, g, W * 0.68, H * 0.38, 1 + 0.02 * io((t - 32.26) / 3))
    f = pop(f, t, 33.08, texto([[('DAS ', BRANCO), ('115', BRANCO)], [('ACUSAÇÕES', BRANCO)]], 84), W * 0.68, H * 0.66)
    f = pop(f, t, 35.0, EPL, W * 0.68, H * 0.88, s1=0.62)
    dx, dy = tremer(t, 31.54, 20); dx2, dy2 = tremer(t, 32.26, 10)
    return deslocar(f, dx + dx2, dy + dy2)

def P_carreira(t, tl):  # 36.14-40.70
    if t < 37.3:
        q = quadro_clip('V01', 405.0, 1.3, t - 36.14); f = np.zeros((H, W, 3), np.uint8); f = card(f, contraste(q), t - 36.14, 0.84)
        f = flash(f, t, 36.14, 0.25, 0.9)
    elif t < 38.42:
        q = quadro_clip('V02', 151.6, 1.3, t - 37.3); f = np.zeros((H, W, 3), np.uint8); f = card(f, contraste(q), t - 37.3, 0.84, ang=0)
    else:
        bg = cobrir(G01, 1.12, 0.5, 0.5); f = vinheta(escurecer(pb(bg, 1), 0.25))
        k = (t - 38.42) / 0.25; s = 0.3 + 0.7 * oback(k) if k < 1 else 1 + 0.03 * io((t - 38.67) / 2)
        f = colar(f, C05, W * 0.5, H * 0.42, s, 0, a=cl(k * 3))
        f = pop(f, t, 39.26, texto([[('DONO DA ', BRANCO), ('PRÓPRIA CARREIRA', VERDE)]], 92), cy=H * 0.86)
    return f

def P_gaiola(t, tl):  # 40.70-42.72
    f = cobrir(G01, 1.0 + 0.16 * io(tl / 2.0), 0.5, 0.42)
    f = vinheta(contraste(f, 1.08, 1.15))
    f = particulas(f, t, 50, (255, 210, 120), 4)
    f = pop(f, t, 41.42, texto([[('GAIOLA DE ', BRANCO), ('OURO', 'ouro')]], 150), cy=H * 0.2)
    return f

def P_saida(t, tl):  # 42.72-45.18
    f = cobrir(G02, 1.02 + 0.25 * io(tl / 2.46), 0.5, 0.45)
    f = vinheta(f)
    f = pop(f, t, 43.9, texto([[('PORTA DE SAÍDA', BRANCO), ('?', AMARELO)]], 128), cy=H * 0.82)
    return f

def chroma(q):
    """Fundo verde do vídeo de inscreva-se -> RGBA."""
    x = q.astype(np.int16); r, g, b = x[..., 0], x[..., 1], x[..., 2]
    d = g - np.maximum(r, b)
    a = np.clip(255 - (d - 40) * 4, 0, 255).astype(np.uint8)
    a = cv2.GaussianBlur(a, (0, 0), 0.8)
    out = np.dstack([q, a]); sp = d > 20
    out[..., 1][sp] = np.maximum(out[..., 0], out[..., 2])[sp]  # tira o vazamento verde
    return out

def P_inscreve(t, tl):  # 45.18-48.44  animação do usuário (like 46.44 / inscreve 47.12)
    f = vinheta(LOUSA.copy())
    f = pop(f, t, 45.2, C01, W * 0.5, H * 0.36, s1=0.85)
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    f = colar(f, chroma(q), W / 2, H / 2 + 300, 1.15)
    return f

_mini = {}
def cobrir_mini(c):
    if id(c) not in _mini: _mini[id(c)] = c
    return _mini[id(c)]

def P_timeline(t, tl):  # 48.44-52.98
    f = vinheta(LOUSA.copy())
    pts = [(W * 0.14, H * 0.55), (W * 0.38, H * 0.45), (W * 0.62, H * 0.55), (W * 0.86, H * 0.45)]
    f = linha_tracejada(f, pts, (t - 50.4) / 2.2)
    for (x, y), e, t0, nm in zip(pts, [EM, ES, ED, EC], [50.56, 51.04, 51.58, 52.26], ['MOLDE', 'SALZBURG', 'DORTMUND', 'CITY']):
        f = pop(f, t, t0, e, x, y, s1=0.8)
        f = pop(f, t, t0 + 0.08, texto([[(nm, BRANCO)]], 44, FX), x, y + 150)
    f = pop(f, t, 48.6, texto([[('A CARREIRA ', BRANCO), ('INTEIRA', AMARELO)]], 86), cy=H * 0.16)
    return f

def P_molde(t, tl):  # 52.98-54.36
    f = cobrir(F03, 1.05 + 0.08 * io(tl / 1.4), 0.48, 0.2)
    return vinheta(contraste(f))

def P_salzburg(t, tl):  # 54.36-57.16
    f = cobrir(F04, 1.05 + 0.1 * io(tl / 2.8), 0.5, 0.25)
    f = vinheta(contraste(f))
    if t >= 54.88:
        f = (f.astype(np.float32) * (1 - 0.35 * cl((t - 54.88) / 0.2))).astype(np.uint8)
        f = pop(f, t, 54.88, texto([[('NUNCA', VERMELHO), (' TINHA SE', BRANCO)], [('PRENDIDO', BRANCO)]], 112), cy=H * 0.78)
    return f

def P_responsavel(t, tl):  # 57.16-59.22
    f = cobrir(F06, 1.25 - 0.05 * io(tl / 2.06), 0.62, 0.3)
    f = cv2.GaussianBlur(f, (0, 0), 14 * (1 - io(tl / 2.06)) + 2)
    f = vinheta(escurecer(pb(f, 1), 0.35))
    f = pop(f, t, 57.3, texto([[('O ', BRANCO), ('RESPONSÁVEL', AMARELO)]], 120))
    return f

def P_raiola(t, tl):  # 59.22-63.0
    f = cobrir(F06, 1.12 + 0.12 * io(tl / 3.8), 0.68, 0.22)
    f = vinheta(contraste(f, 1.1, 1.05))
    f = flash(f, t, 59.22, 0.2, 0.6)
    f = etiqueta(f, t, 59.4, 'MINO RAIOLA', 'EMPRESÁRIO', 110, 800)
    f = pop(f, t, 61.0, texto([[('O MAIS ', BRANCO), ('TEMIDO', VERMELHO)]], 92), W * 0.72, H * 0.14)
    return f

PLANOS = [
    (0.00, 1.05, P_escuta), (1.05, 2.80, P_maior), (2.80, 3.90, P_preso), (3.90, 5.72, P_proposta),
    (5.72, 6.86, P_lesao), (6.86, 8.90, P_papel), (8.90, 9.90, P_assinou), (9.90, 12.18, P_2025),
    (12.18, 14.50, P_renovou), (14.50, 16.72, P_2034), (16.72, 18.32, P_9anos), (18.32, 21.56, P_longos),
    (21.56, 25.70, P_porta), (25.70, 27.42, P_soque), (27.42, 28.88, P_tecnico), (28.88, 30.74, P_metade),
    (30.74, 36.14, P_condenado), (36.14, 40.70, P_carreira), (40.70, 42.72, P_gaiola), (42.72, 45.18, P_saida),
    (45.18, 48.44, P_inscreve), (48.44, 52.98, P_timeline), (52.98, 54.36, P_molde), (54.36, 57.16, P_salzburg),
    (57.16, 59.22, P_responsavel), (59.22, 63.0, P_raiola),
]

# ---------------- acabamento ----------------
MARCA = texto([[('Canetando', BRANCO)]], 38, FB)
def acabar(f, t):
    dx, dy = mao(t, 3); f = deslocar(f, dx, dy)
    g = rng.normal(0, 5, (H // 2, W // 2, 1)).astype(np.float32)
    g = cv2.resize(g, (W, H))[..., None]
    f = np.clip(f.astype(np.float32) + g, 0, 255).astype(np.uint8)
    f = colar(f, MARCA, W - 150, 52, 0.9, 0, a=0.85)
    return f

def quadro(t):
    for a, b, fn in PLANOS:
        if a <= t < b: return acabar(fn(t, t - a), t)
    return acabar(PLANOS[-1][2](t, t - PLANOS[-1][0]), t)

if __name__ == '__main__':
    so = sys.argv[3] if len(sys.argv) > 3 else None
    if so:  # quadros soltos para conferência
        for ts in so.split(','):
            Image.fromarray(quadro(float(ts))).save(f'{OUT}_{ts}.jpg', quality=88)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        # passos inteiros 33/33/34 ms
        t = (i // 3) * 0.1 + [0, 0.033, 0.066][i % 3]
        p.stdin.write(quadro(t).tobytes())
        if i % 150 == 0: print(f'{i}/{n}', flush=True)
    p.stdin.close(); p.wait()
