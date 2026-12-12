"""Teste curto da Mansão dos Craques (estilo cerebro-futebol-2d).
Planos (códigos da biblioteca cerebro-futebol-2d):
 S1 FU-01b CN-01 abertura aérea · CA push-in V02 · narração
 S2 GR03 título dourado · entrada V04 · brilho
 S3 PO-T3 Tadeu EX bravo · boca BO por envelope (em 2s) · piscada OL · zoom de impacto V08 + tremor V10
 S4 PO-H confessionário CN · GR01 placa de nome · push V02
 S5 chicote TR (V08/V09) · PO-T5 FX01 tela vermelha · MV07 tremor · zoom de impacto V08
Uso: python3 render_teste.py <pasta_vozes> <saida.mp4>
"""
import sys, os, math, wave, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../cerebro-futebol-2d/7-producao/ferramentas'))
from curvas import f as cf, anim

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, '..', 'imagens')
VOZ = sys.argv[1]
SAIDA = sys.argv[2]
W, H, FPS = 1920, 1080, 24
SR = 48000

CONTORNO = (8, 22, 35)       # TR-CONTORNO #231608 (BGR)
BO_INT = (31, 31, 90)        # BO-INTERIOR #5A1F1F
BO_LINGUA = (138, 138, 229)  # #E58A8A
DENTE = (239, 246, 248)      # ES-BRANCO #F8F6EF

def load(n):
    return cv2.imread(os.path.join(IMG, n + '.jpg'))

def read_wav(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
        assert w.getframerate() == SR
    return a

# ---------------- linha do tempo ----------------
T = dict(S1=(0.0, 5.6), S2=(5.6, 7.2), S3=(7.2, 13.4), S4=(13.4, 18.1), S5=(18.1, 21.3), FIM=(21.3, 23.0))
FALAS = [  # (arquivo, início em s)
    ('narr1_f.wav', 0.30), ('tad1_f.wav', 7.45), ('hav1_f.wav', 13.70), ('tad2_f.wav', 18.30)]
DUR = T['FIM'][1]
NF = int(round(DUR * FPS))

vozes = {n: read_wav(os.path.join(VOZ, n)) for n, _ in FALAS}

def envelope(n):
    a = vozes[n]; hop = SR // FPS
    r = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2) + 1e-12) for i in range(0, len(a), hop)])
    return r / (np.percentile(r, 92) + 1e-9)
ENV = {n: envelope(n) for n, _ in FALAS}

def abertura(nome, t):
    """BO por envelope, trocado em 2s (segura 2 quadros) — 4 níveis: X fechada, E, A, O grande"""
    t0 = dict(FALAS)[nome]
    k = int((t - t0) * FPS)
    k -= k % 2
    e = ENV[nome]
    if k < 0 or k >= len(e): return 0.0
    v = max(e[k], e[k + 1] if k + 1 < len(e) else 0)
    if v < 0.18: return 0.0
    if v < 0.45: return 0.35
    if v < 0.75: return 0.65
    return 1.0

def fim_fala(nome):
    return dict(FALAS)[nome] + len(vozes[nome]) / SR

# ---------------- desenho ----------------
def cor_pele(img, cx, cy, rx, ry):
    m = np.zeros(img.shape[:2], np.uint8)
    cv2.ellipse(m, (cx, cy), (int(rx * 1.5), int(ry * 1.8)), 0, 0, 360, 255, -1)
    cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 0, -1)
    px = img[m > 0]
    g = px.mean(1)
    px = px[g > np.percentile(g, 35)]
    return tuple(int(c) for c in np.median(px, 0))

def cobrir(img, cx, cy, rx, ry, cor):
    m = np.zeros(img.shape[:2], np.float32)
    cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    k = max(3, (min(rx, ry) // 3) * 2 + 1)
    m = cv2.GaussianBlur(m, (k, k), 0)[..., None]
    img[:] = (img * (1 - m) + np.array(cor, np.float32) * m).astype(np.uint8)

def boca(img, cx, cy, w, op, sorriso=0.0):
    """boca aberta no padrão da biblioteca (interior vinho, dentes, língua, contorno)"""
    S = 4  # supersample
    h = w * 0.55 * op
    pw, ph = int(w * 1.4), int(w * 1.4)
    x0, y0 = cx - pw // 2, cy - ph // 2
    patch = img[y0:y0 + ph, x0:x0 + pw].copy()
    big = cv2.resize(patch, (pw * S, ph * S), interpolation=cv2.INTER_LINEAR)
    c = np.array([pw * S / 2, ph * S / 2])
    n = 40
    sup, inf = [], []
    for i in range(n + 1):
        u = i / n; x = (u - 0.5) * w
        canto = (2 * abs(u - 0.5)) ** 2
        yb = -sorriso * w * 0.18 * canto
        sup.append((x, yb - h * 0.22 * math.sin(math.pi * u)))
        inf.append((x * (1 - 0.08 * op), yb + h * math.sin(math.pi * u) ** 0.8))
    pts = np.array(sup + inf[::-1]) * S + c
    pts = pts.astype(np.int32)
    mask = np.zeros(big.shape[:2], np.uint8)
    cv2.fillPoly(mask, [pts], 255, cv2.LINE_AA)
    inner = np.zeros_like(big); inner[:] = BO_INT
    # língua
    cv2.ellipse(inner, (int(c[0]), int(c[1] + h * 0.85 * S)), (int(w * 0.28 * S), int(h * 0.38 * S)), 0, 0, 360, BO_LINGUA, -1, cv2.LINE_AA)
    # dentes de cima
    if op >= 0.6:
        tb = np.array(sup + [(p[0], p[1] + h * 0.22) for p in sup[::-1]]) * S + c
        cv2.fillPoly(inner, [tb.astype(np.int32)], DENTE, cv2.LINE_AA)
    m = (mask.astype(np.float32) / 255)[..., None]
    big = (big * (1 - m) + inner * m).astype(np.uint8)
    esp = max(3, int(w * 0.05)) * S
    cv2.polylines(big, [pts], True, CONTORNO, esp, cv2.LINE_AA)
    img[y0:y0 + ph, x0:x0 + pw] = cv2.resize(big, (pw, ph), interpolation=cv2.INTER_AREA)

def mascara_bigode(img, x0, y0, x1, y1, lim=115):
    g = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
    m = (g < lim).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    m = (lab == big).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    return cv2.GaussianBlur(full, (3, 3), 0).astype(np.float32)[..., None] / 255

def bigode_por_cima(img, src, mask, dy):
    """recoloca o bigode original por cima da boca, levantado dy px (o bigode 'pula' quando ele fala)"""
    if dy <= 0:
        sh, ms = src, mask
    else:
        M = np.float32([[1, 0, 0], [0, 1, -dy]])
        sh = cv2.warpAffine(src, M, (src.shape[1], src.shape[0]), borderMode=cv2.BORDER_REPLICATE)
        ms = cv2.warpAffine(mask, M, (src.shape[1], src.shape[0]))[..., None]
    img[:] = (img * (1 - ms) + sh * ms).astype(np.uint8)

def piscar(img, olhos, nivel, cor):
    """OL: nivel 0.5 meio fechado, 1 fechado (pálpebra da cor da pele + traço de contorno)"""
    for (cx, cy, rx, ry) in olhos:
        rx2, ry2 = rx + 6, ry + 6
        m = np.zeros(img.shape[:2], np.uint8)
        cv2.ellipse(m, (cx, cy), (rx2, ry2), 0, 0, 360, 255, -1, cv2.LINE_AA)
        corte = int(cy - ry2 + 2 * ry2 * (0.55 if nivel < 1 else 1.0))
        m[corte:] = 0
        mf = (m.astype(np.float32) / 255)[..., None]
        img[:] = (img * (1 - mf) + np.array(cor, np.float32) * mf).astype(np.uint8)
        if nivel >= 1:
            cv2.ellipse(img, (cx, cy + int(ry * 0.25)), (rx, int(ry * 0.3)), 0, 10, 170, CONTORNO, 7, cv2.LINE_AA)
        else:
            cv2.line(img, (cx - rx2 + 4, corte), (cx + rx2 - 4, corte), CONTORNO, 7, cv2.LINE_AA)

def camera(src, cx, cy, z, dx=0, dy=0, rot=0.0):
    """enquadra src: z=1 mostra toda a largura da imagem"""
    s = W / src.shape[1] * z
    M = cv2.getRotationMatrix2D((cx, cy), rot, s)
    M[0, 2] += W / 2 - cx + dx
    M[1, 2] += H / 2 - cy + dy
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def balanco(t, amp=2.0):
    """balanço de mão leve (nunca velocidade constante: soma de senos lentos)"""
    return (amp * (math.sin(t * 1.3) * 0.6 + math.sin(t * 2.1 + 1) * 0.4),
            amp * (math.sin(t * 1.7 + 2) * 0.6 + math.sin(t * 0.9) * 0.4))

def tremor(t, t0, dur, amp):
    """MV07 tremor que decai pela curva V10"""
    u = (t - t0) / dur
    if u < 0 or u > 1: return 0, 0
    a = amp * math.exp(-6 * u)  # decaimento do estalo V10
    k = int(t * FPS)  # muda a cada quadro
    rng = np.random.default_rng(k)
    return rng.uniform(-a, a), rng.uniform(-a, a)

# ---------------- textos dourados ----------------
F_SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
F_ITAL = '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'
F_SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

def texto_dourado(txt, font, size, stroke=6):
    fnt = ImageFont.truetype(font, size)
    l, t_, r, b = fnt.getbbox(txt, stroke_width=stroke)
    w, h = r - l + 20, b - t_ + 20
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((10 - l, 10 - t_), txt, font=fnt, fill=255)
    ms = Image.new('L', (w, h), 0); ImageDraw.Draw(ms).text((10 - l, 10 - t_), txt, font=fnt, fill=255, stroke_width=stroke, stroke_fill=255)
    grad = np.zeros((h, w, 3), np.float32)
    ys = np.linspace(0, 1, h)[:, None]
    topo, meio, base = np.array([151, 238, 251]), np.array([45, 175, 238]), np.array([24, 100, 160])  # FBEE97 EEAF2D (BGR)
    for i, y in enumerate(ys[:, 0]):
        grad[i] = topo + (meio - topo) * (y / 0.5) if y < 0.5 else meio + (base - meio) * ((y - 0.5) / 0.5)
    a_fill = np.array(m, np.float32)[..., None] / 255
    a_str = np.array(ms, np.float32)[..., None] / 255
    rgb = np.array(CONTORNO, np.float32) * (1 - a_fill) + grad * a_fill
    return rgb, a_str

def cola(fr, rgb, a, x, y, escala=1.0, alpha=1.0):
    if escala != 1.0:
        rgb = cv2.resize(rgb, None, fx=escala, fy=escala); a = cv2.resize(a, None, fx=escala, fy=escala)
        if a.ndim == 2: a = a[..., None]
    h, w = a.shape[:2]
    x, y = int(x - w / 2), int(y - h / 2)
    xa, ya, xb, yb = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if xb <= xa or yb <= ya: return
    sub = fr[ya:yb, xa:xb].astype(np.float32)
    aa = a[ya - y:yb - y, xa - x:xb - x] * alpha
    fr[ya:yb, xa:xb] = (sub * (1 - aa) + rgb[ya - y:yb - y, xa - x:xb - x] * aa).astype(np.uint8)

TIT1 = texto_dourado('A MANSÃO', F_SERIF, 170, 8)
TIT2 = texto_dourado('DOS CRAQUES', F_SERIF, 150, 8)
TIT0 = texto_dourado('o reality', F_ITAL, 80, 5)
SUB = texto_dourado('EP. 01  ·  A DANCINHA', F_SANS, 46, 4)
CONT = texto_dourado('continua...', F_ITAL, 110, 6)

def fundo_cartela(t):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H / 2) / H) ** 2)
    c1, c2 = np.array([50, 108, 146]), np.array([20, 40, 70])  # 926C32 -> escuro (BGR)
    img = c1 * (1 - np.clip(d * 1.6, 0, 1))[..., None] + c2 * np.clip(d * 1.6, 0, 1)[..., None]
    ang = np.arctan2(y - H / 2, x - W / 2)
    raios = (np.sin(ang * 14 + t * 0.6) > 0.55).astype(np.float32) * 0.10 * (1 - np.clip(d * 1.4, 0, 1))
    img = img + np.array([45, 175, 238]) * raios[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)
CARTELA_BASE = None

def placa_nome(fr, t, t0, nome, clube):
    """GR01: retângulo #2A1A0E com borda dourada, nome caixa alta, clube cursiva; brilho varre 6 quadros"""
    if t < t0: return
    u = min(1, (t - t0) / 0.35)
    x0 = int(anim('V04', u, 0, 1, -520, 70))
    y0, w, h = 840, 470, 128
    ov = fr.copy()
    cv2.rectangle(ov, (x0, y0), (x0 + w, y0 + h), (14, 26, 42), -1)
    fr[:] = cv2.addWeighted(ov, 0.92, fr, 0.08, 0)
    cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (45, 175, 238), 3, cv2.LINE_AA)
    cv2.rectangle(fr, (x0 + 7, y0 + 7), (x0 + w - 7, y0 + h - 7), (45, 175, 238), 1, cv2.LINE_AA)
    pil = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
    fn = ImageFont.truetype(F_SANS, 46); fc = ImageFont.truetype(F_ITAL, 34)
    d.text((x0 + w / 2, y0 + 44), nome, font=fn, fill=(238, 175, 45), anchor='mm')
    d.text((x0 + w / 2, y0 + 95), '— ' + clube + ' —', font=fc, fill=(248, 246, 239), anchor='mm')
    fr[:] = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    tb = (t - t0 - 0.2) * FPS / 6  # brilho que varre em 6 quadros
    if 0 <= tb <= 1:
        bx = int(x0 + tb * w)
        ov = fr.copy(); cv2.rectangle(ov, (bx - 40, y0), (bx + 40, y0 + h), (200, 240, 255), -1)
        fr[:] = cv2.addWeighted(ov, 0.35, fr, 0.65, 0)

def vinheta(fr, forca=0.35):
    global _VIN
    if '_VIN' not in globals():
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        _VIN = np.clip(1 - (d - 0.75) * 0.9, 0, 1)[..., None]
    return (fr * (1 - forca + forca * _VIN)).astype(np.uint8)

# ---------------- preparação das imagens ----------------
FU01 = load('FU-01b')
T3 = load('PO-T3'); T5 = load('PO-T5'); HAV = load('PO-H-confessionario')
T3_BIG = mascara_bigode(T3, 660, 555, 950, 655)
T5_BIG = mascara_bigode(T5, 120, 1170, 1420, 1600, 125)
T3_PELE = cor_pele(T3, 800, 664, 40, 10)
T3_PELE_TESTA = tuple(int(c) for c in np.median(T3[395:420, 780:830].reshape(-1, 3), 0))
T5_PELE = cor_pele(T5, 745, 1600, 230, 40)
HAV_PELE = cor_pele(HAV, 755, 768, 105, 40)
T3_OLHOS = [(718, 471, 50, 48), (878, 467, 53, 48)]
PISCADAS_T3 = [8.5, 11.4]

def nivel_piscada(t, lista):
    for p in lista:
        k = int((t - p) * FPS)
        if 0 <= k < 2 or 4 <= k < 6: return 0.5
        if 2 <= k < 4: return 1.0
    return 0

# ---------------- quadro ----------------
def quadro(i):
    t = i / FPS
    s0, s1 = T['S1']
    if t < s1:
        u = (t - s0) / (s1 - s0)
        z = 1.0 + 0.16 * cf('V02', u)
        cy = 562 - 70 * cf('V02', u)
        bx, by = balanco(t, 1.5)
        fr = camera(FU01, 1000 + bx, cy + by, z)
        return vinheta(fr, 0.3)
    s0, s1 = T['S2']
    if t < s1:
        global CARTELA_BASE
        fr = fundo_cartela(t)
        u = (t - s0) / 0.45
        e = anim('V04', min(1, u), 0, 1, 0.55, 1.0) if u < 1 else 1.0
        a = min(1, u * 2)
        cola(fr, *TIT0, W / 2, 300, e, a)
        cola(fr, *TIT1, W / 2, 470, e, a)
        cola(fr, *TIT2, W / 2, 640, e, a)
        if t - s0 > 0.5:
            cola(fr, *SUB, W / 2, 800, 1.0, min(1, (t - s0 - 0.5) * 4))
        cv2.line(fr, (int(W / 2 - 560 * e), 735), (int(W / 2 + 560 * e), 735), (45, 175, 238), 4, cv2.LINE_AA)
        if t - s0 < 2 / FPS:  # flash branco de 2 quadros (TR)
            fr = cv2.addWeighted(fr, 0.3, np.full_like(fr, 255), 0.7, 0)
        return vinheta(fr, 0.4)
    s0, s1 = T['S3']
    if t < s1:
        img = T3.copy()
        op = abertura('tad1_f.wav', t)
        if op > 0:
            cobrir(img, 800, 666, 46, 14, T3_PELE)
            boca(img, 800, 662, 74, op)
            bigode_por_cima(img, T3, T3_BIG, int(op * 9))
        pn = nivel_piscada(t, PISCADAS_T3)
        if pn: piscar(img, T3_OLHOS, pn, T3_PELE_TESTA)
        u = (t - s0) / (s1 - s0)
        z = 1.0 + 0.08 * cf('V02', min(1, u * 1.6))
        cx, cy = 760, 600
        timp = fim_fala('tad1_f.wav') - 1.15  # "E vai ter pênalti!"
        if t > timp:
            ui = min(1, (t - timp) / (4 / FPS))
            z += 0.28 * cf('V08', ui) if ui < 1 else 0.28
            cx += (800 - cx) * cf('V08', ui); cy += (520 - cy) * cf('V08', ui)
        bx, by = balanco(t, 1.5)
        tx, ty = tremor(t, timp, 0.5, 14)
        return vinheta(camera(img, cx + bx, cy + by, z, tx, ty), 0.3)
    s0, s1 = T['S4']
    if t < s1:
        img = HAV.copy()
        op = abertura('hav1_f.wav', t)
        if op > 0:
            cobrir(img, 755, 768, 108, 42, HAV_PELE)
            boca(img, 755, 752, 150, op * 0.85, sorriso=0.6)
        u = (t - s0) / (s1 - s0)
        z = 1.0 + 0.12 * cf('V02', u)
        cx, cy = 760, 640
        # chicote de saída (V08) nos últimos 5 quadros
        tw = s1 - 5 / FPS
        dx = 0
        if t > tw:
            dx = -450 * cf('V08', (t - tw) / (5 / FPS))
        bx, by = balanco(t, 1.5)
        fr = camera(img, cx + bx, cy + by, z, dx)
        if dx: fr = cv2.blur(fr, (int(1 + abs(dx) / 2.5), 1))
        fr = vinheta(fr, 0.3)
        placa_nome(fr, t, 13.75, '???', 'o novo morador')
        return fr
    s0, s1 = T['S5']
    if t < s1:
        img = T5.copy()
        op = abertura('tad2_f.wav', t)
        if op > 0:
            cobrir(img, 745, 1590, 235, 55, T5_PELE)
            boca(img, 745, 1540, 320, op * 0.72, sorriso=-0.6)
            bigode_por_cima(img, T5, T5_BIG, int(op * 36))
        cx, cy, z = 650, 1190, 0.88
        dx = 0
        tin = s0 + 5 / FPS
        if t < tin:  # chegada do chicote (V09)
            dx = 450 * (1 - cf('V09', (t - s0) / (5 / FPS)))
        ti = 18.30
        if t > ti:
            ui = min(1, (t - ti) / (4 / FPS))
            z += 0.05 * cf('V08', ui); cy += 10 * cf('V08', ui)
        tx, ty = tremor(t, ti, 2.6, 16)
        k = int(t * FPS); tx2 = (2.5 if k % 2 else -2.5) if ti < t < fim_fala('tad2_f.wav') else 0  # MV07
        fr = camera(img, cx, cy, z, dx + tx + tx2, ty)
        if dx: fr = cv2.blur(fr, (int(1 + abs(dx) / 2.5), 1))
        # FX01 tela vermelha
        pulso = 0.55 + 0.12 * math.sin((t - ti) * 9)
        ver = np.zeros_like(fr); ver[:] = (43, 57, 192)  # C0392B
        mult = (fr.astype(np.float32) * ver.astype(np.float32) / 255)
        a = min(1, max(0, (t - s0) * 3)) * pulso
        fr = (fr * (1 - a) + (mult * 0.5 + np.array([80, 112, 224]) * 0.5) * a).astype(np.uint8)
        return vinheta(fr, 0.5)
    # FIM
    s0, s1 = T['FIM']
    u = (t - s0) / (s1 - s0)
    fr = np.zeros((H, W, 3), np.uint8)
    if u > 0.25:
        cola(fr, *CONT, W / 2, H / 2, 1.0, min(1, (u - 0.25) * 4))
    return fr

# ---------------- som ----------------
def trilha():
    n = int(DUR * SR); mix = np.zeros(n, np.float32)
    for nome, t0 in FALAS:
        a = vozes[nome]; k = int(t0 * SR); mix[k:k + len(a)] += a * 0.95
    t = np.arange(n) / SR
    # cama suave na abertura (S1-S2): acorde em senos com tremolo
    cama = sum(np.sin(2 * np.pi * fq * t) for fq in (130.8, 196.0, 246.9, 329.6)) * 0.03
    env = np.clip(t / 1.0, 0, 1) * np.clip((T['S2'][1] + 0.4 - t) / 0.6, 0, 1)
    mix += cama * env * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * t))
    def impacto(t0, g=0.6):
        k = int(t0 * SR); m = int(0.6 * SR); tt = np.arange(m) / SR
        s = np.sin(2 * np.pi * (90 * np.exp(-tt * 6) + 40) * tt) * np.exp(-tt * 7)
        s[:400] += np.random.default_rng(1).uniform(-1, 1, 400) * np.linspace(1, 0, 400)
        mix[k:k + m] += s[:max(0, min(m, n - k))] * g
    def whoosh(t0, d=0.35, g=0.35):
        k = int(t0 * SR); m = int(d * SR)
        r = np.random.default_rng(2).uniform(-1, 1, m)
        r = np.convolve(r, np.ones(12) / 12, 'same')
        mix[k:k + m] += r * np.sin(np.linspace(0, np.pi, m)) * g
    impacto(T['S2'][0], 0.5)
    impacto(fim_fala('tad1_f.wav') - 1.15, 0.45)
    whoosh(T['S4'][1] - 0.25)
    impacto(18.30, 0.7)
    mix = mix / max(1, np.abs(mix).max() / 0.95)
    return (mix * 32767).astype(np.int16)

if __name__ == '__main__':
    wav = SAIDA + '.wav'
    with wave.open(wav, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(trilha().tobytes())
    so = [a for a in sys.argv[3:]]
    if so:  # só quadros para conferência
        for s in so:
            cv2.imwrite(s.split(':')[1], quadro(int(float(s.split(':')[0]) * FPS)))
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', SAIDA], stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(quadro(i).tobytes())
        if i % 48 == 0: print(i, '/', NF, flush=True)
    p.stdin.close(); p.wait()
    os.remove(wav)
    print('ok', SAIDA)
