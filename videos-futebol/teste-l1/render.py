# Teste de estilo: recria L1 1:19,0–1:58,75 ("GRUPO 1 / OS ESTRAGA-FESTAS" + começo do Manchester United).
# Imagens de base (apresentador e lances) = as do vídeo original, porque não temos o material bruto.
# Tudo o que é gráfico ou transição é refeito aqui por cima, cobrindo o que já estava gravado:
#   CENA-03 + TXT-11 (tela de capítulo), FLT-10 (grade), TR-07 (mergulho no preto), TR-05 + TR-02 (brilho vermelho + flash),
#   MOV-01 (empurrão lento), TR-04 (glitch), MOV-10 (zoom de jump cut), GFX-49 (faíscas) + MOV-12 (pop do escudo),
#   TR-03 (luz vazada), TXT-08 (caixa amarela + sub-linha), FLT-01/02/04 (acabamento), GFX-45 (marca).
# Uso: python3 render.py <video_original.mp4> <saida.mp4>
import sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
T0, DUR, FPS, W, H = 79.0, 39.75, 30, 1920, 1080
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
MED = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
AMARELO_CAP = (36, 209, 225)    # #E1D124 (BGR)
AMARELO_CAIXA = (14, 231, 249)  # #F9E70E

def cl(x): return max(0.0, min(1.0, x))
def io(x): x = cl(x); return x * x * (3 - 2 * x)
def out_back(x, s=1.7): x = cl(x) - 1; return 1 + x * x * ((s + 1) * x + s)
def seg(t, a, b, f=io): return f((t - a) / (b - a))

# ---------- lê todos os quadros do trecho (30 q/s, 1080p) ----------
ESPECIAIS = [81.45, 85.0, 89.35, 89.75, 102.6, 104.8, 112.5, 114.9, 115.3, 118.15, 118.5]
CACHE = {}
for te in ESPECIAIS:  # quadros fixos usados em transições (lidos à parte, sem guardar o trecho inteiro na memória)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(te), '-i', SRC, '-frames:v', '1', '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    CACHE[te] = np.frombuffer(r, np.uint8).reshape(H, W, 3)
LEITOR = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(T0), '-t', str(DUR + 0.5), '-i', SRC, '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
ATUAL = [-1, None]
def src(t):  # quadro do original no tempo absoluto t
    if t in CACHE: return CACHE[t].copy()
    i = int(round((t - T0) * FPS))
    while ATUAL[0] < i:
        b = LEITOR.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        ATUAL[0] += 1; ATUAL[1] = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    return ATUAL[1].copy()

# ---------- utilidades ----------
def zoom(img, s, cx=0.5, cy=0.5):
    if abs(s - 1) < 1e-3: return img
    M = np.float32([[s, 0, (1 - s) * cx * W], [0, s, (1 - s) * cy * H]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def pil_txt(txt, font, size, fill, stroke=0, sfill=None):
    f = ImageFont.truetype(font, size); bb = f.getbbox(txt)
    w, h = bb[2] - bb[0] + 2 * stroke + 4, bb[3] - bb[1] + 2 * stroke + 4
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((stroke + 2 - bb[0], stroke + 2 - bb[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

def colar(img, spr, cx, cy, esc=1.0, alpha=1.0):
    if esc <= 0.01 or alpha <= 0: return
    sp = spr if abs(esc - 1) < 1e-3 else cv2.resize(spr, (max(1, int(spr.shape[1] * esc)), max(1, int(spr.shape[0] * esc))), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR)
    h, w = sp.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    s = sp[ya - y0:yb - y0, xa - x0:xb - x0]; a = s[:, :, 3:4] / 255.0 * alpha
    img[ya:yb, xa:xb] = (img[ya:yb, xa:xb] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)

def grade_fundo():
    g = np.zeros((H, W, 3), np.uint8)
    for x in range(0, W, 48): cv2.line(g, (x, 0), (x, H), (28, 28, 28), 1)
    for y in range(0, H, 48): cv2.line(g, (0, y), (W, y), (28, 28, 28), 1)
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    return (g * np.clip(1.15 - d * 0.75, 0, 1)[:, :, None]).astype(np.uint8)
GRADE = grade_fundo()

# ---------- tela de capítulo (CENA-03 / TXT-11) ----------
TIT = 'GRUPO 1'; SUB = 'OS ESTRAGA-FESTAS'
F_TIT, F_SUB = ImageFont.truetype(BLACK, 100), ImageFont.truetype(BLACK, 46)
def capitulo(t, a):
    img = GRADE.copy()
    k = t - a
    # título: letras acendem em ordem com cintilação (~0,3 s); subtítulo digitado letra a letra
    n_t = int(cl(k / 0.32) * len(TIT) + 0.999)
    n_s = int(cl((k - 0.42) / 0.6) * len(SUB) + 0.999) if k > 0.42 else 0
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    wt = F_TIT.getlength(TIT); ws = F_SUB.getlength(SUB)
    x = W / 2 - wt / 2
    for i, ch in enumerate(TIT):
        if i < n_t:
            fl = 1.0 if (k - i * 0.32 / len(TIT)) > 0.12 else (0.35 if int(k * 60 + i) % 2 else 1.0)
            v = int(255 * fl); d.text((x, H / 2 - 20), ch, font=F_TIT, fill=(v, v, v), anchor='ls')
        x += F_TIT.getlength(ch)
    x = W / 2 - ws / 2
    for i, ch in enumerate(SUB):
        if i < n_s:
            novo = i >= n_s - 2
            c = (225, 209, 36) if not novo else (160, 150, 30)
            d.text((x, H / 2 + 50), ch, font=F_SUB, fill=c, anchor='ls')
        x += F_SUB.getlength(ch)
    img = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    return zoom(img, 1 + 0.035 * seg(t, a, a + 2.0))  # empurrão lento MOV-01

# ---------- escudo sobre faíscas (GFX-49 + MOV-12) ----------
fr = src(102.6); hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
m = ((hsv[:, :, 1] > 90) & (hsv[:, :, 2] > 70)).astype(np.uint8) * 255
m[:250] = 0; m[860:] = 0; m[:, :600] = 0; m[:, 1320:] = 0
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); x, y, w, h = st[big, :4]
pad = 12; crop = fr[y - pad:y + h + pad, x - pad:x + w + pad]
alpha = np.clip((crop.max(2).astype(np.float32) - 25) * 4, 0, 255).astype(np.uint8)
ESCUDO = np.dstack([crop, alpha]); ESC_C = (x + w / 2, y + h / 2)
rng = np.random.default_rng(3)
FAI = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), v=rng.uniform(25, 90), r=rng.uniform(1.2, 3.6), f=rng.uniform(0, 6.28), dx=rng.uniform(-15, 15)) for _ in range(170)]
def escudo(t, a):
    k = t - a; img = np.zeros((H, W, 3), np.uint8)
    for p in FAI:
        yy = (p['y'] - p['v'] * k) % H; xx = (p['x'] + p['dx'] * k + 6 * math.sin(k * 2 + p['f'])) % W
        b = 0.45 + 0.55 * abs(math.sin(k * 3 + p['f']))
        cv2.circle(img, (int(xx), int(yy)), max(1, int(p['r'])), (int(40 * b), int(110 * b), int(255 * b)), -1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(img, (0, 0), 4); img = cv2.add(img, glow)
    esc = out_back((k) / 0.22) * (1 + 0.08 * seg(t, a + 0.22, a + 2.3))
    colar(img, ESCUDO, W / 2, H / 2, esc)
    return img

# ---------- caixas amarelas (TXT-08) ----------
def caixa(l1, l2):
    f1, f2 = ImageFont.truetype(BLACK, 82), ImageFont.truetype(MED, 50)
    w1 = int(f1.getlength(l1)) + 56; w2 = int(f2.getlength(l2)) + 44
    h1, h2 = 100, 66; Wt = max(w1, w2); im = Image.new('RGBA', (Wt, h1 + h2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([(Wt - w1) // 2, 0, (Wt + w1) // 2, h1], fill=(249, 231, 14, 255))
    d.text((Wt / 2, h1 / 2 + 3), l1, font=f1, fill=(10, 10, 10, 255), anchor='mm')
    d.rectangle([(Wt - w2) // 2, h1, (Wt + w2) // 2, h1 + h2], fill=(8, 8, 8, 255))
    d.text((Wt / 2, h1 + h2 / 2 + 1), l2, font=f2, fill=(255, 255, 255, 255), anchor='mm')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
CX1 = caixa('17º LUGAR', 'Premier League 26/27')
CX2 = caixa('4 J | 6 PONTOS | 0 SG', 'Champions League 26/27')
def por_caixa(img, spr, t, a, b):
    if a <= t < b:
        e = out_back((t - a) / 0.18) if t < b - 0.12 else 1 - seg(t, b - 0.12, b)
        colar(img, spr, W / 2, 1040 - spr.shape[0] / 2, max(0.0, e))

# ---------- transições ----------
def flash(img, f):  # TR-02: estoura para branco
    return np.clip(img.astype(np.float32) + 255 * f, 0, 255).astype(np.uint8)

def luz_vazada(img, k, lado=1):  # TR-03: mancha quente que atravessa a tela
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
    cx = W * (0.5 - 0.9 * lado + 1.8 * lado * k); cy = H * (0.45 + 0.1 * math.sin(k * 3))
    d = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.3) ** 2) / (W * 0.45)
    a = np.clip(1 - d, 0, 1) ** 1.6 * math.sin(math.pi * cl(k)) * 1.25
    a = cv2.resize(a, (W, H))[:, :, None]
    cor = np.array([60, 150, 255], np.float32) * (1 - a) + np.array([210, 240, 255], np.float32) * a
    return np.clip(img * (1 - 0.15 * a) + cor * a, 0, 255).astype(np.uint8)

def glitch(a_img, b_img, k, seed):  # TR-04: blocos deslocados + separação RGB
    r = np.random.default_rng(seed)
    base = (a_img if k < 0.5 else b_img).copy()
    out = base.copy()
    for _ in range(14):
        y = r.integers(0, H - 40); h = r.integers(12, 90); dx = int(r.integers(-160, 160) * math.sin(math.pi * k))
        out[y:y + h] = np.roll(base[y:y + h], dx, axis=1)
    s = int(18 * math.sin(math.pi * k)) + 2
    out[:, :, 2] = np.roll(out[:, :, 2], s, axis=1); out[:, :, 0] = np.roll(out[:, :, 0], -s, axis=1)
    small = cv2.resize(out, (W // 24, H // 24), interpolation=cv2.INTER_NEAREST)
    blocos = cv2.resize(small, (W, H), interpolation=cv2.INTER_NEAREST)
    msk = (r.random((H // 24, W // 24)) < 0.18 * math.sin(math.pi * k)).astype(np.uint8)
    msk = cv2.resize(msk, (W, H), interpolation=cv2.INTER_NEAREST)[:, :, None]
    return np.where(msk > 0, blocos, out)

# ---------- acabamento ----------
yy, xx = np.mgrid[0:H, 0:W]; dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VIN = (1 - 0.22 * np.clip((dd - 0.6) / 0.8, 0, 1) ** 1.5)[:, :, None].astype(np.float32)
MARCA = pil_txt('Canetando', BLACK, 34, (255, 255, 255, 180), 0)
def acabar(img, t, lances):
    f = img.astype(np.float32)
    if lances:  # FLT-01 nos lances: contraste e saturação
        f = (f - 128) * 1.08 + 128
        hsv = cv2.cvtColor(np.clip(f, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] *= 1.12; f = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    f = f * VIN + rng.normal(0, 2.0, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    out = np.clip(f, 0, 255).astype(np.uint8)
    colar(out, MARCA, W - 130, 44, 1.0, 0.8)
    return out

# ---------- montagem quadro a quadro ----------
def quadro(t):
    lances = False
    if t < 81.45:                                   # apresentador
        img = src(t)
    elif t < 82.70:                                 # TR-07: zoom rápido + mergulho no preto
        k = seg(t, 81.45, 81.75)
        img = zoom(src(81.45), 1 + 0.25 * k, 0.5, 0.4)
        img = (img * (1 - k)).astype(np.uint8)
        if t > 82.35: img = np.maximum(img, (GRADE * seg(t, 82.35, 82.7)).astype(np.uint8))
    elif t < 84.70:                                 # capítulo
        img = capitulo(t, 82.70)
        if t >= 84.45:                              # TR-05: brilho vermelho entrando pela esquerda
            k = seg(t, 84.45, 84.70); g = np.zeros_like(img)
            cv2.circle(g, (int(-300 + 700 * k), H // 2), int(600 + 500 * k), (25, 20, 120), -1)
            g = cv2.GaussianBlur(g, (0, 0), 160); img = np.clip(img.astype(np.float32) + g * 0.55 * k, 0, 255).astype(np.uint8)
    elif t < 89.42:                                 # Mourinho / técnico: empurrão lento (MOV-01)
        lances = True
        if t < 85.0: img = flash(src(85.0), 1 - seg(t, 84.70, 85.0, lambda x: x))
        elif t < 87.22: img = zoom(src(t), 1 + 0.07 * seg(t, 85.0, 87.22), 0.5, 0.32)
        else: img = zoom(src(t), 1 + 0.05 * seg(t, 87.22, 89.42), 0.45, 0.45)
    elif t < 89.66:                                 # TR-04 glitch para o apresentador
        img = glitch(zoom(src(89.35), 1.05, 0.45, 0.45), src(89.75), seg(t, 89.42, 89.66, lambda x: x), int(t * 1000))
    elif t < 101.95:                                # apresentador, com zoom de jump cut na frase forte (MOV-10)
        img = src(t)
        if 96.2 <= t < 100.0: img = zoom(img, 1.15, 0.5, 0.36)
    elif t < 104.20:                                # escudo sobre faíscas
        img = escudo(t, 101.95)
    elif t < 104.75:                                # TR-03 luz vazada + flash
        if t < 104.5: img = luz_vazada(escudo(t, 101.95), seg(t, 104.2, 104.5, lambda x: x) * 0.8, 1)
        else: img = flash(src(104.8), 1 - seg(t, 104.5, 104.75, lambda x: x))
    elif t < 112.22:                                # lances do United + "17º LUGAR"
        lances = True; img = src(t)
        por_caixa(img, CX1, t, 110.55, 112.22)
    elif t < 112.48:                                # flash para o apresentador
        img = flash(src(112.5), 1 - seg(t, 112.22, 112.48, lambda x: x))
    elif t < 114.92:
        img = src(t)
    elif t < 115.25:                                # TR-03 luz vazada para os lances
        k = seg(t, 114.92, 115.25, lambda x: x)
        img = luz_vazada(src(114.9) if k < 0.5 else src(115.3), k, -1)
    elif t < 118.22:                                # lances + "4 J | 6 PONTOS | 0 SG"
        lances = True; img = src(t)
        por_caixa(img, CX2, t, 115.70, 118.22)
    elif t < 118.45:
        base = src(118.15); colar(base, CX2, W / 2, 1040 - CX2.shape[0] / 2)  # nossa caixa continua por cima no glitch
        img = glitch(base, src(118.5), seg(t, 118.22, 118.45, lambda x: x), int(t * 1000))
    else:
        img = src(t)
    return acabar(img, t, lances)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-ss', str(T0), '-t', str(DUR), '-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
N = int(round(DUR * FPS))
for q in range(N):
    enc.stdin.write(quadro(T0 + q / FPS).tobytes())
enc.stdin.close(); enc.wait(); print('ok', N)
