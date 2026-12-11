# Teste de estilo: recria E2 0:00–0:35,4 (quadro tático "Messi falso 9") com gráficos próprios.
# Códigos da biblioteca cerebro-futebol: CENA-19, PAL-03/PAL-04, GFX-23/24/25/26/27/03/38, TXT-19,
# MOV-07 (câmera virtual), MOV-12/16/17/18, TR-01, FLT-01/02/04/05.
# Uso: python3 render.py <pasta_saida_quadros> [q_ini q_fim]
import sys, os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 24
DUR = 35.4
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
Q0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
Q1 = int(sys.argv[3]) if len(sys.argv) > 3 else int(DUR * FPS)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'

# ---------- cores (tokens de 1-visual/03) ----------
def hx(h): h = h.lstrip('#'); return (int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16))  # BGR
CAMPO_AZUL, GRADE_AZUL = hx('#052C53'), hx('#0B3A6A')
CAMPO_VINHO, GRADE_VINHO = hx('#380607'), hx('#4A1012')
BRANCO = (255, 255, 255)
VERDE_GLOW, VERDE_SETA, VERDE_CONE = hx('#15D90E'), hx('#52B12D'), hx('#4DF610')
VERMELHO, AMARELO_LINHA, AMARELO_TRACO = hx('#FB0A0F'), hx('#F2B90F'), hx('#E1DC0F')
AMARELO_GLOW = hx('#F9D21A')

# ---------- curvas ----------
def cl(x): return max(0.0, min(1.0, x))
def io(x): x = cl(x); return x * x * (3 - 2 * x)                      # entra e sai suave
def out_expo(x): x = cl(x); return 1 - 2 ** (-8 * x) if x < 1 else 1.0  # freada (zoom-soco MOV-02)
def out_back(x, s=1.7): x = cl(x) - 1; return 1 + x * x * ((s + 1) * x + s)  # pop com rebote MOV-12
def seg(t, a, b, f=io): return f((t - a) / (b - a)) if b > a else float(t >= b)
def lerp(a, b, k): return a + (b - a) * k

# ---------- sprites (desenhados em 4x e reduzidos) ----------
def disco(time, num, glow=None):
    S = 256; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if time == 'bar':
        d.ellipse([6, 6, S - 6, S - 6], fill=(255, 255, 255, 255))
        m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse([22, 22, S - 22, S - 22], fill=255)
        fx = Image.new('RGBA', (S, S))
        fd = ImageDraw.Draw(fx)
        for i, x in enumerate(range(0, S, 43)):
            fd.rectangle([x, 0, x + 43, S], fill=(0, 77, 152, 255) if i % 2 == 0 else (165, 0, 68, 255))
        sh = Image.new('L', (S, S), 0); ImageDraw.Draw(sh).ellipse([10, -60, S - 10, S * 0.62], fill=70)
        fx = Image.composite(Image.new('RGBA', (S, S), (255, 255, 255, 255)), fx, sh.filter(ImageFilter.GaussianBlur(18)))
        im.paste(fx, (0, 0), m); cor_num = (255, 255, 255, 255); cont = (20, 20, 40, 255)
    else:
        d.ellipse([6, 6, S - 6, S - 6], fill=(255, 255, 255, 255))
        d.ellipse([22, 22, S - 22, S - 22], fill=(238, 238, 242, 255))
        d.ellipse([22, 22, S - 22, S - 22], outline=(201, 177, 42, 255), width=10)
        sh = Image.new('L', (S, S), 0); ImageDraw.Draw(sh).ellipse([30, S * 0.55, S - 30, S + 80], fill=60)
        im = Image.composite(Image.new('RGBA', (S, S), (150, 160, 185, 255)), im, sh.filter(ImageFilter.GaussianBlur(20)))
        m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse([6, 6, S - 6, S - 6], fill=255); im.putalpha(m)
        d = ImageDraw.Draw(im); cor_num = (12, 30, 80, 255); cont = (255, 255, 255, 255)
    f = ImageFont.truetype(FONT, 118)
    d.text((S / 2, S / 2 + 4), str(num), font=f, fill=cor_num, anchor='mm', stroke_width=6, stroke_fill=cont)
    a = np.array(im); return cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)

def bola():
    S = 200; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, S - 4, S - 4], fill=(250, 250, 250, 255), outline=(30, 30, 30, 255), width=5)
    def pent(cx, cy, r, rot=0):
        return [(cx + r * math.cos(rot + i * 2 * math.pi / 5 - math.pi / 2), cy + r * math.sin(rot + i * 2 * math.pi / 5 - math.pi / 2)) for i in range(5)]
    d.polygon(pent(100, 100, 34), fill=(25, 25, 25, 255))
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        d.polygon(pent(100 + 88 * math.cos(a), 100 + 88 * math.sin(a), 30, a + math.pi / 5), fill=(25, 25, 25, 255))
        d.line([(100 + 34 * math.cos(a), 100 + 34 * math.sin(a)), (100 + 62 * math.cos(a), 100 + 62 * math.sin(a))], fill=(60, 60, 60, 255), width=4)
    m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse([4, 4, S - 4, S - 4], fill=255)
    sh = Image.new('L', (S, S), 0); ImageDraw.Draw(sh).ellipse([40, 90, S + 40, S + 60], fill=110)
    im = Image.composite(Image.new('RGBA', (S, S), (60, 60, 70, 255)), im, sh.filter(ImageFilter.GaussianBlur(14)))
    im.putalpha(m); return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

def texto_sprite(txt, alt, cor, contorno=None):
    f = ImageFont.truetype(FONT, alt); bb = f.getbbox(txt)
    w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), txt, font=f, fill=cor, stroke_width=4 if contorno else 0, stroke_fill=contorno)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

# ---------- elenco (metros: x 0..68 de lado a lado, y 0..105 a partir do gol do Real, em cima) ----------
P = {  # nome: (time, número, posição inicial)
 'casillas': ('rm', 1, (34, 3)), 'metzelder': ('rm', 21, (27, 15)), 'cannavaro': ('rm', 5, (41, 15)),
 'heinze': ('rm', 6, (12, 18)), 'ramos': ('rm', 4, (56, 18)), 'gago': ('rm', 16, (29, 30)), 'diarra': ('rm', 24, (39, 30)),
 'robben': ('rm', 11, (14, 33)), 'marcelo': ('rm', 12, (54, 33)), 'raul': ('rm', 7, (29, 46)), 'higuain': ('rm', 20, (40, 46)),
 'henry': ('bar', 14, (13, 25)), 'etoo': ('bar', 9, (34, 22)), 'messi': ('bar', 10, (55, 27)),
 'xavi': ('bar', 6, (25, 45)), 'iniesta': ('bar', 8, (43, 45)), 'toure': ('bar', 24, (34, 56)),
 'abidal': ('bar', 22, (13, 68)), 'pique': ('bar', 3, (27, 74)), 'puyol': ('bar', 5, (41, 74)), 'alves': ('bar', 2, (55, 68)),
 'valdes': ('bar', 1, (34, 99)),
}
SPR = {n: disco(t, num) for n, (t, num, _) in P.items()}
BOLA = bola()
TXT_ESPACO = texto_sprite('ESPAÇO', 230, (250, 246, 30, 255), (120, 150, 0, 255))

def pos(n, t):
    x, y = P[n][2]
    if n == 'messi':
        # B: da ponta direita para o centro (5,2–6,6 s); C: espera na área (14–16,5) e recua para o meio (20,4–22,6)
        k = seg(t, 5.2, 6.6); x, y = lerp(55, 34, k), lerp(27, 30, k)
        if t >= 9.5:
            x, y = 34, 30
            k = seg(t, 15.0, 17.2); y = lerp(30, 19, k)
            k = seg(t, 20.4, 22.6); y = lerp(y, 41, k)
    if n == 'etoo':
        k = seg(t, 5.2, 6.6); x, y = lerp(34, 53, k), lerp(22, 25, k)
        if t >= 9.5: x, y = 53, 25
    if n in ('metzelder', 'cannavaro') and t >= 9.5:
        k = seg(t, 22.6, 24.8); y = lerp(15, 29, k); x = lerp(x, 30 if n == 'metzelder' else 38, k)
    if n in ('gago', 'diarra') and t >= 9.5:
        k = seg(t, 22.6, 24.8); y = lerp(30, 36, k)
    return x, y

def bola_pos(t):
    if t < 9.5: return None
    keys = [(9.5, 'xavi'), (16.4, 'xavi'), (17.4, 'messi'), (19.6, 'messi'), (20.4, 'iniesta'), (21.0, 'iniesta'), (21.9, 'messi')]
    for (ta, a), (tb, b) in zip(keys, keys[1:]):
        if ta <= t < tb:
            pa, pb = pos(a, t), pos(b, t); k = seg(t, ta, tb)
            return (lerp(pa[0], pb[0], k) + 2.0, lerp(pa[1], pb[1], k) - 1.5)
    mx, my = pos('messi', t); return (mx + 2.0, my - 1.5)

# ---------- câmera virtual (MOV-07): centro em metros, px por metro, rotação ----------
CAM = [  # (t, cx, cy, ppm, rot, curva para chegar)
 (0.0, 34, 17, 46, 0, None), (1.5, 34, 18, 44, 0, io), (2.6, 34, 40, 15.5, 0, io),
 (2.667, 34, 52, 10.5, 0, None), (3.0, 34, 50, 11, 0, io), (3.6, 47, 33, 30, -2, out_expo), (5.1, 45, 33, 31, -2, io),
 (6.7, 37, 32, 33, 0, io), (9.5, 35, 30, 37, 1.5, io),
 (9.542, 34, 34, 40, 0, None), (11.0, 34, 40, 14.5, 0, out_expo), (14.4, 34, 41, 15.5, 0, io),
 (16.5, 34, 27, 30, 0, io), (19.8, 35, 29, 29, 0, io), (22.0, 34, 32, 27, 0, io), (25.0, 34, 27, 29, 0, io),
 (27.0, 34, 25, 32, 0, io), (31.5, 34, 26, 31, 0, io), (32.4, 34, 25, 28, 0, io), (34.4, 34, 27, 28, 0, io), (35.0, 34, 25, 34, 0, out_expo), (35.5, 34, 25, 34, 0, io),
]
def camera(t):
    for a, b in zip(CAM, CAM[1:]):
        if a[0] <= t < b[0]:
            if b[5] is None: return a[1:5]
            k = b[5]((t - a[0]) / (b[0] - a[0]))
            return tuple(lerp(a[i], b[i], k) for i in range(1, 5))
    return CAM[-1][1:5]

def fundo_de(t):
    return (CAMPO_VINHO, GRADE_VINHO) if 2.667 <= t < 9.542 else (CAMPO_AZUL, GRADE_AZUL)

# ---------- desenho ----------
def proj_fn(t):
    cx, cy, ppm, rot = camera(t)
    # balanço de mão leve (a câmera nunca para)
    jx = 2.2 * math.sin(t * 1.7) + 1.3 * math.sin(t * 3.1 + 1); jy = 1.8 * math.sin(t * 1.3 + 2) + 1.1 * math.sin(t * 2.7)
    # tremor de "caos começou" (MOV-06)
    if 25.9 <= t < 26.6:
        a = (1 - (t - 25.9) / 0.7) * 9; jx += a * math.sin(t * 90); jy += a * math.cos(t * 77)
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def p(x, y):
        dx, dy = (x - cx) * ppm, (y - cy) * ppm
        return (W / 2 + dx * c - dy * s + jx, H / 2 + dx * s + dy * c + jy)
    return p, ppm

def pts(p, lst): return np.array([p(*q) for q in lst], np.float32)

def campo(img, p, ppm, t):
    fundo, grade = fundo_de(t); img[:] = fundo
    for gx in np.arange(-30, 100, 3.0):
        cv2.line(img, tuple(map(int, p(gx, -40))), tuple(map(int, p(gx, 150))), grade, 1, cv2.LINE_AA)
    for gy in np.arange(-40, 150, 3.0):
        cv2.line(img, tuple(map(int, p(-30, gy))), tuple(map(int, p(100, gy))), grade, 1, cv2.LINE_AA)
    lw = max(2, int(round(0.22 * ppm)))
    def pl(lst, closed=False):
        cv2.polylines(img, [np.int32(pts(p, lst) * 4)], closed, BRANCO, lw, cv2.LINE_AA, shift=2)
    pl([(0, 0), (68, 0), (68, 105), (0, 105)], True); pl([(0, 52.5), (68, 52.5)])
    for y0, sgn in ((0, 1), (105, -1)):
        pl([(13.85, y0), (13.85, y0 + sgn * 16.5), (54.15, y0 + sgn * 16.5), (54.15, y0)])
        pl([(24.85, y0), (24.85, y0 + sgn * 5.5), (43.15, y0 + sgn * 5.5), (43.15, y0)])
        arc = [(34 + 9.15 * math.cos(a), y0 + 11 * sgn + 9.15 * math.sin(a) * sgn) for a in np.linspace(0.93, math.pi - 0.93, 30)]
        pl(arc)
    pl([(34 + 9.15 * math.cos(a), 52.5 + 9.15 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 80)], True)
    cx, cy = p(34, 52.5); cv2.circle(img, (int(cx), int(cy)), max(3, int(0.35 * ppm)), BRANCO, -1, cv2.LINE_AA)

def colar(img, spr, x, y, tam, alpha=1.0):
    if tam < 4: return
    sp = cv2.resize(spr, (int(tam), int(tam * spr.shape[0] / spr.shape[1])), interpolation=cv2.INTER_AREA)
    h, w = sp.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    s = sp[ya - y0:yb - y0, xa - x0:xb - x0]; a = (s[:, :, 3:4] / 255.0) * alpha
    img[ya:yb, xa:xb] = (img[ya:yb, xa:xb] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)

def misturar(img, cam, cor, alpha):
    """camada `cam` (máscara 0..1, float) pintada com cor e opacidade."""
    a = cam[:, :, None] * alpha
    img[:] = (img * (1 - a) + np.array(cor, np.float32) * a).astype(np.uint8)

def seta_3d(img, glow, p0, pc, p1, larg, cor, prog, prof=14):
    """seta curva com volume (GFX-24), desenhada do início até `prog` (MOV-16)."""
    if prog <= 0.01: return
    ts = np.linspace(0, prog, 40)
    cur = [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * pc[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * pc[1] + u * u * p1[1]) for u in ts]
    cur = np.array(cur)
    d = np.gradient(cur, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= (np.linalg.norm(n, axis=1, keepdims=True) + 1e-6)
    wv = np.linspace(0.55, 1.0, len(cur))[:, None] * larg / 2
    body_end = max(2, int(len(cur) * 0.82)) if prog > 0.85 else len(cur)
    L = cur[:body_end] + n[:body_end] * wv[:body_end]; R = cur[:body_end] - n[:body_end] * wv[:body_end]
    poly = np.vstack([L, R[::-1]])
    if prog > 0.85:
        tip, base, nn = cur[-1], cur[body_end - 1], n[body_end - 1]
        head = np.array([base + nn * larg * 1.05, tip + (tip - base) * 0.25, base - nn * larg * 1.05])
        poly = np.vstack([L, head, R[::-1]])
    escuro = tuple(int(c * 0.45) for c in cor); claro = tuple(min(255, int(c * 0.6 + 255 * 0.4)) for c in cor)
    cv2.fillPoly(img, [np.int32((poly + [0, prof]) * 4)], escuro, cv2.LINE_AA, shift=2)
    cv2.fillPoly(img, [np.int32(poly * 4)], cor, cv2.LINE_AA, shift=2)
    hl = np.vstack([cur[:body_end] + n[:body_end] * wv[:body_end] * 0.85, (cur[:body_end] + n[:body_end] * wv[:body_end] * 0.2)[::-1]])
    ov = img.copy(); cv2.fillPoly(ov, [np.int32(hl * 4)], claro, cv2.LINE_AA, shift=2); cv2.addWeighted(ov, 0.5, img, 0.5, 0, img)
    cv2.fillPoly(glow, [np.int32(poly * 4)], cor, cv2.LINE_AA, shift=2)

def anel_glow(glow, x, y, r, cor, forca):
    if forca <= 0: return
    c = tuple(int(v * forca) for v in cor)
    cv2.circle(glow, (int(x), int(y)), int(r * 1.12), c, max(4, int(r * 0.35)), cv2.LINE_AA)

def vinheta():
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    return (1 - 0.33 * np.clip((d - 0.55) / 0.85, 0, 1) ** 1.6)[:, :, None].astype(np.float32)
VIN = vinheta()
rng = np.random.default_rng(7)
MARCA = texto_sprite('Canetando', 34, (255, 255, 255, 170))

def quadro(q):
    t = q / FPS
    img = np.zeros((H, W, 3), np.uint8); glow = np.zeros((H, W, 3), np.uint8)
    p, ppm = proj_fn(t); campo(img, p, ppm, t)
    r = min(2.6 * ppm, 105)  # raio do disco na tela (no original ≈ 3 px por px/m)

    # cone de visão + linhas amarelas (B: 6,7–9,54)  GFX-25 / GFX-26
    if 6.7 <= t < 9.542:
        m = p(*pos('messi', t)); a1 = p(*pos('henry', t)); a2 = p(*pos('etoo', t))
        k1 = seg(t, 6.7, 7.1)
        for a in (a1, a2):
            e = (lerp(m[0], a[0], k1), lerp(m[1], a[1], k1))
            cv2.line(img, (int(m[0]), int(m[1])), (int(e[0]), int(e[1])), AMARELO_LINHA, max(4, int(0.22 * ppm)), cv2.LINE_AA)
            cv2.line(glow, (int(m[0]), int(m[1])), (int(e[0]), int(e[1])), tuple(int(c*0.55) for c in AMARELO_GLOW), max(8, int(0.5 * ppm)), cv2.LINE_AA)
        k2 = seg(t, 7.1, 7.6)
        if k2 > 0:
            cam = np.zeros((H, W), np.float32)
            top1 = (lerp(m[0], a1[0], 1.0), lerp(m[1], a1[1], 1.0)); top2 = a2
            topo = [(top1[0] + (top1[0] - m[0]) * 0.12, top1[1] - 5.5 * ppm), (top2[0] + (top2[0] - m[0]) * 0.12, top2[1] - 5.5 * ppm)]
            poly = np.array([m, a1, topo[0], topo[1], a2], np.float32)
            cv2.fillPoly(cam, [np.int32(poly * 4)], 1.0, cv2.LINE_AA, shift=2)
            cam = cv2.GaussianBlur(cam, (0, 0), 10)
            yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
            ytop, ybot = min(q[1] for q in topo), m[1]
            grad = np.clip((ybot - yy * H) / max(1, ybot - ytop), 0, 1) ** 0.7
            cam = cam * (0.25 + 0.75 * grad)
            misturar(img, cam, VERDE_CONE, 0.85 * k2)
            g = (cam[:, :, None] * np.array(VERDE_CONE, np.float32) * 0.35 * k2).astype(np.uint8); glow[:] = np.maximum(glow, g)

    # brilho vermelho atrás dos zagueiros puxados (C: 22,6–24,8) e radar vermelho (24,6–26,4)  MOV-18
    for n in ('metzelder', 'cannavaro'):
        x, y = p(*pos(n, t))
        if 22.4 <= t < 25.2:
            f = seg(t, 22.4, 22.8) * (1 - seg(t, 24.8, 25.2))
            cv2.ellipse(glow, (int(x), int(y + r * 0.9)), (int(r * 0.9), int(r * 1.6)), 0, 0, 360, tuple(int(c * f) for c in VERMELHO), -1, cv2.LINE_AA)
            for k in range(2):  # chevrons subindo
                yy = y + r * (2.2 + k * 1.1) - ((t * 2.2) % 1) * r
                ch = np.array([(x - r * 0.5, yy + r * 0.3), (x, yy - r * 0.2), (x + r * 0.5, yy + r * 0.3)])
                cv2.polylines(img, [np.int32(ch * 4)], False, tuple(int(c * f + 0) for c in VERMELHO), max(4, int(r * 0.22)), cv2.LINE_AA, shift=2)
        if 24.6 <= t < 26.6:
            for k in range(3):
                ph = ((t - 24.6) * 1.2 + k / 3) % 1
                rr = r * (1.1 + ph * 1.6); a = (1 - ph) * seg(t, 24.6, 24.9) * (1 - seg(t, 26.2, 26.6))
                cv2.circle(glow, (int(x), int(y)), int(rr), tuple(int(c * a) for c in VERMELHO), max(3, int(r * 0.12)), cv2.LINE_AA)

    # ESPAÇO (C: 32,2–35,4) GFX-27 / TXT-19
    if t >= 32.2:
        k = seg(t, 32.2, 32.5, out_back)
        c0, c1 = p(22, 10), p(46, 22.5)
        cxr, cyr = (c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2
        hw, hh = (c1[0] - c0[0]) / 2 * k, (c1[1] - c0[1]) / 2 * k
        cam = np.zeros((H, W), np.float32)
        cv2.rectangle(cam, (int(cxr - hw), int(cyr - hh)), (int(cxr + hw), int(cyr + hh)), 1.0, -1)
        misturar(img, cam, hx('#3EBA07'), 0.62); glow[:] = np.maximum(glow, (cam[:, :, None] * np.array(hx('#3EBA07')) * 0.5).astype(np.uint8))
        per = 2 * (2 * hw + 2 * hh); dash = max(18, ppm * 1.1)
        cantos = [(cxr - hw, cyr - hh), (cxr + hw, cyr - hh), (cxr + hw, cyr + hh), (cxr - hw, cyr + hh), (cxr - hw, cyr - hh)]
        off = (t * 60) % (2 * dash)
        for (xa, ya), (xb, yb) in zip(cantos, cantos[1:]):
            L = math.hypot(xb - xa, yb - ya); s = -off
            while s < L:
                s0, s1 = max(0, s), min(L, s + dash)
                if s1 > s0:
                    cv2.line(img, (int(xa + (xb - xa) * s0 / L), int(ya + (yb - ya) * s0 / L)), (int(xa + (xb - xa) * s1 / L), int(ya + (yb - ya) * s1 / L)), AMARELO_TRACO, max(4, int(0.3 * ppm)), cv2.LINE_AA)
                s += 2 * dash
        colar(img, TXT_ESPACO, cxr, cyr, 2 * hw * 0.9, 0.95)
        g = np.zeros_like(glow); colar(g, TXT_ESPACO, cxr, cyr, 2 * hw * 0.9); glow[:] = np.maximum(glow, (g * 0.45).astype(np.uint8))

    # setas (B: 4,2–5,15) GFX-24
    if 4.15 <= t < 5.25:
        fade = 1 - seg(t, 5.0, 5.25)
        m0 = p(*pos('messi', t)); m1 = p(37, 31); cc = p(46, 36)
        e0 = p(36, 23); e1 = p(50, 24.5); ec = p(43, 28.5)
        ov = img.copy(); gl = np.zeros_like(glow)
        seta_3d(ov, gl, (m0[0] - r * 1.1, m0[1] + r * 0.6), cc, m1, 1.25 * ppm, hx('#3FD12E'), seg(t, 4.15, 4.6, out_expo), prof=0.45 * ppm)
        seta_3d(ov, gl, (e0[0] + r * 0.9, e0[1] + r * 0.2), ec, (e1[0] - r * 0.6, e1[1] - r * 0.2), 1.15 * ppm, hx('#FF1418'), seg(t, 4.3, 4.75, out_expo), prof=0.45 * ppm)
        cv2.addWeighted(ov, fade, img, 1 - fade, 0, img); glow[:] = np.maximum(glow, (gl * fade).astype(np.uint8))

    # jogadores
    for n in sorted(P, key=lambda k: k == 'messi'):
        x, y = p(*pos(n, t)); esc = 1.0
        if n == 'messi' and 11.0 <= t < 14.2:      # foco no Messi (pop com rebote, MOV-12)
            esc = 1 + 2.4 * seg(t, 11.0, 11.45, out_back) * (1 - seg(t, 13.6, 14.1))
        if n in ('metzelder', 'cannavaro'):
            if t < 1.6: anel_glow(glow, x, y, r, VERDE_GLOW, 0.75 + 0.25 * math.sin(t * 7))
            if 27.0 <= t < 30.2:                    # MOV-17 pulso verde quando o nome é dito
                ini = 27.0 if n == 'metzelder' else 27.7
                anel_glow(glow, x, y, r, VERDE_GLOW, seg(t, ini, ini + 0.2) * (0.75 + 0.25 * math.sin(t * 8)) * (1 - seg(t, 29.8, 30.2)))
            if 30.6 <= t < 32.2:
                anel_glow(glow, x, y, r, VERMELHO, seg(t, 30.6, 30.8) * (0.8 + 0.2 * math.sin(t * 9)) * (1 - seg(t, 31.9, 32.2)))
                cv2.circle(img, (int(x), int(y)), int(r * 1.05), VERMELHO, -1, cv2.LINE_AA)
        if n == 'messi' and 3.5 <= t < 5.3:
            anel_glow(glow, x, y, r, AMARELO_GLOW, seg(t, 3.5, 3.7) * (0.8 + 0.2 * math.sin(t * 7)))
        if n == 'messi' and t >= 9.542 and 11.0 <= t < 14.2:
            anel_glow(glow, x, y, r * esc, BRANCO, 0.35)
        sombra = np.zeros((H, W), np.float32)
        cv2.circle(sombra, (int(x + r * 0.08), int(y + r * 0.18)), int(r * esc * 1.02), 1.0, -1, cv2.LINE_AA) if r > 0 else None
        colar(img, SPR[n], x, y, 2 * r * esc, 0.97 if not (n in ('metzelder', 'cannavaro') and 30.6 <= t < 32.2) else 0.55)

    # bola 3D (GFX-38)
    bp = bola_pos(t)
    if bp:
        x, y = p(*bp)
        cv2.ellipse(img, (int(x + r * 0.15), int(y + r * 0.45)), (int(r * 0.42), int(r * 0.18)), 0, 0, 360, (8, 20, 35), -1, cv2.LINE_AA)
        colar(img, BOLA, x, y, r * 1.05)

    # brilho (FLT-05): camada somada depois de desfocada em 1/4 da resolução
    small = cv2.resize(glow, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 7)
    g = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * 1.9
    out = np.clip(img.astype(np.float32) + g, 0, 255)

    # acabamento: saturação alta (FLT-01), vinheta (FLT-02), grão leve (FLT-04)
    hsv = cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.12, 0, 255)
    out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) * VIN
    out += rng.normal(0, 2.2, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    out = np.clip(out, 0, 255).astype(np.uint8)
    colar(out, MARCA, W - 140, 46, MARCA.shape[1], 0.8)
    return out

for q in range(Q0, Q1):
    cv2.imwrite(f'{OUT}/q{q:05d}.jpg', quadro(q), [cv2.IMWRITE_JPEG_QUALITY, 93])
print('ok', Q0, Q1)
