# Clipe de teste no estilo Ilha: Neymar (imagens do Gemini) em cenário 2D pintado.
# Todo movimento de personagem e câmera usa as curvas V01–V17 (tabelas exportadas de curvas.js).
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1280, 720, 30
CV = json.load(open(f'{D}/curvas.json'))
def cv(nome, u):
    u = min(1, max(0, u)); t = CV[nome]; x = u * 1000; i = int(x)
    return t[i] if i >= 1000 else t[i] + (t[i + 1] - t[i]) * (x - i)
def mov(nome, f, f0, dur, a, b):  # posição de a até b pela curva
    return a + (b - a) * cv(nome, (f - f0) / dur)
PLATE = Image.open(f'{D}/plate.png').convert('RGBA')
A = {k: Image.open(f'{D}/recortes/a_{k}.png') for k in ['frente', 'correndo', 'chute', 'comemora', 'caido']}
F = {k: Image.open(f'{D}/recortes/f_{k}.png') for k in ['neutro', 'sorriso', 'convencido', 'grito', 'susto', 'dor', 'bM', 'bE', 'bA', 'bO', 'bS', 'bL']}
OL = (10, 5, 5, 255)

def camera(cx, cy, vw):
    vh = vw * 9 / 16
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    img = PLATE.transform((W, H), Image.EXTENT, box, Image.BILINEAR)
    return img, (box[0], box[1], W / vw)

def poe(img, cam, spr, x, pe, h, rot=0, sx=1.0, sy=1.0, ancora='pe'):
    """sprite com os pés (ou centro) no ponto de mundo (x, pe), altura h em unidades de mundo"""
    ox, oy, s = cam
    hh = h * s * sy; ww = spr.width * (h / spr.height) * s * sx
    if ww < 2 or hh < 2: return
    sp = spr.resize((max(1, int(ww)), max(1, int(hh))), Image.LANCZOS)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    X = (x - ox) * s - sp.width / 2
    Y = (pe - oy) * s - (sp.height if ancora == 'pe' else sp.height / 2)
    img.alpha_composite(sp, (int(X), int(Y))) if X >= 0 and Y >= 0 else colar(img, sp, int(X), int(Y))

def colar(img, sp, X, Y):
    l, t = max(0, -X), max(0, -Y)
    if l >= sp.width or t >= sp.height: return
    sp = sp.crop((l, t, sp.width, sp.height)); img.alpha_composite(sp, (X + l, Y + t)) if X + l < W and Y + t < H else None

def bola(img, cam, x, y, r, ang):
    ox, oy, s = cam; X, Y, R = (x - ox) * s, (y - oy) * s, r * s
    d = ImageDraw.Draw(img)
    d.ellipse((X - R, Y - R, X + R, Y + R), fill=(255, 255, 255, 255), outline=OL, width=max(2, int(R * 0.12)))
    pts = [(X + R * .38 * math.cos(ang + k * 2 * math.pi / 5), Y + R * .38 * math.sin(ang + k * 2 * math.pi / 5)) for k in range(5)]
    d.polygon(pts, fill=OL)
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        d.line((X + R * .38 * math.cos(a), Y + R * .38 * math.sin(a), X + R * .92 * math.cos(a), Y + R * .92 * math.sin(a)), fill=OL, width=max(1, int(R * .08)))

def linhas_vel(img, cam, x, y, r, dx, dy):  # FX: linhas de velocidade atrás da bola
    ox, oy, s = cam; X, Y = (x - ox) * s, (y - oy) * s; n = math.hypot(dx, dy) or 1; ux, uy = -dx / n, -dy / n
    d = ImageDraw.Draw(img)
    for k, off in enumerate([-0.7, 0, 0.7]):
        px, py = X - uy * off * r * s, Y + ux * off * r * s
        L = (110 - 25 * abs(off)) * s * 2.4
        d.line((px + ux * r * s * 1.2, py + uy * r * s * 1.2, px + ux * L, py + uy * L), fill=(255, 255, 255, 230), width=max(2, int(6 * s * 2)))

def rosto(img, face, x_frac=0.38, h_frac=1.02, dy=0, dx=0):
    h = int(H * h_frac); w = int(face.width * h / face.height)
    sp = face.resize((w, h), Image.LANCZOS)
    colar(img, sp, int(W * x_frac - w / 2 + dx), int(H - h + dy))

def tremor(f, amp, f0, dur, seed=1):
    k = 1 - cv('V09', (f - f0) / dur) if f >= f0 else 0
    k = max(0.0, 1 - (f - f0) / dur) if f >= f0 else 0
    return amp * k * math.sin(f * 2.7 + seed), amp * k * math.cos(f * 3.3 + seed)

# ---------------- planos ----------------
def p1(f):  # CEN-I campo · plano geral · CI travelling lateral V17
    cx = mov('V17', f, 0, 80, 1500, 2350)
    img, cam = camera(cx, 1150, 2700); return img

def p2(f):  # MI corrida · personagem entra pela esquerda V05, ciclo de passada V06
    img, cam = camera(1800, 1350, 2400)
    if f < 66:
        x = mov('V05', f, 0, 66, -300, 1750)
        ciclo = (f % 10) / 10
        bob = -40 * math.sin(math.pi * cv('V06', ciclo))
        poe(img, cam, A['correndo'], x, 1950 + bob, 760, rot=-3 * math.sin(2 * math.pi * ciclo))
    else:  # troca de pose seca + assentar (V10)
        sq = 1 + 0.06 * (1 - cv('V10', (f - 66) / 8))
        poe(img, cam, A['frente'], 1750, 1950, 900, sx=sq, sy=2 - sq)
    return img

def p3(f):  # PM · push-in V02 · respiração
    vw = mov('V02', f, 0, 60, 1500, 1250)
    img, cam = camera(1750, 1985 - 0.44 * vw * 9 / 16, vw)
    b = 1 + 0.008 * math.sin(f / 30 * 2 * math.pi * 0.5)
    poe(img, cam, A['frente'], 1750, 1985, 0.86 * vw * 9 / 16, sy=b)
    return img

FALA = ['bM', 'bE', 'bA', 'bA', 'bO', 'bE', 'bS', 'bM', 'bA', 'bL', 'bE', 'bO', 'bA', 'bS', 'bM']
def p4(f):  # close · fala (bocas trocam a seco a cada 3–4 quadros) → sorriso maroto
    img, cam = camera(1900, 820, 1000)
    if f < 54: face = F[FALA[(f // 4) % len(FALA)]]
    elif f < 60: face = F['neutro']
    else: face = F['sorriso']
    rosto(img, face)
    return img

BOLA_INI = (1395, 1915)
def p5(f):  # chute · antecipação V10 · bola sai V09 · câmera acompanha V02
    cx = mov('V02', f, 10, 24, 1700, 2500)
    img, cam = camera(cx, 1400, 2400)
    ant = -30 * (1 - cv('V10', f / 8)) if f < 8 else 0
    poe(img, cam, A['chute'], 1150 + ant, 1960, 780)
    if f < 9:
        bola(img, cam, *BOLA_INI, 34, 0)
    else:
        u = (f - 9) / 20
        x = BOLA_INI[0] + (3900 - BOLA_INI[0]) * cv('V09', u)
        y = BOLA_INI[1] + (1150 - BOLA_INI[1]) * cv('V09', u) - 260 * math.sin(math.pi * min(1, u))
        if u < 1:
            linhas_vel(img, cam, x, y, 34, 3900 - BOLA_INI[0], 1150 - BOLA_INI[1])
            bola(img, cam, x, y, 34, f * 0.9)
    return img

def p6(f):  # close do gol · bola chega V04 · impacto: tremor de câmera V09
    dx, dy = tremor(f, 18, 11, 10)
    img, cam = camera(3190 + dx, 1190 + dy, 1300)
    if f <= 11:
        x = mov('V04', f, 0, 11, 2480, 3260); y = mov('V04', f, 0, 11, 1080, 1260); r = mov('V04', f, 0, 11, 60, 38)
        linhas_vel(img, cam, x, y, r, 1, 0.25) if f < 9 else None
        bola(img, cam, x, y, r, f * 0.9)
    else:
        y = mov('V07', f, 11, 14, 1260, 1330)
        bola(img, cam, 3260, y, 38, 9.9)
    return img

def p7(f):  # comemoração · aparece com estalo que passa e volta V11 · push-in V02
    vw = mov('V02', f, 0, 70, 1700, 1450)
    img, cam = camera(1800, 1500, vw)
    sc = 0.82 + 0.18 * cv('V11', f / 9)
    pulo = -50 * math.sin(math.pi * cv('V06', ((f - 12) % 24) / 24)) if f > 12 else 0
    poe(img, cam, A['comemora'], 1800, 2160 + 120 + pulo, 1000 * sc)
    return img

def p8(f):  # gag · caído no gramado rolando (ciclo V06)
    img, cam = camera(1900, 1720, 1500)
    ciclo = (f % 16) / 16
    rot = 5 * math.sin(2 * math.pi * cv('V06', ciclo))
    poe(img, cam, A['caido'], 1900 + 25 * math.sin(2 * math.pi * ciclo), 1960, 430, rot=rot)
    return img

def p9(f):  # close · dor (expressão segura parada, tremendo de choro)
    img, cam = camera(1500, 900, 1000)
    t = 4 * math.sin(f * 1.9)
    rosto(img, F['dor'], x_frac=0.55, dx=t)
    return img

# linha do tempo: (função, quadros, transição para o próximo: ('corte',0) ou ('dissolve',n))
PLANOS = [(p1, 96, ('dissolve', 6)), (p2, 90, ('corte', 0)), (p3, 66, ('corte', 0)), (p4, 84, ('corte', 0)),
          (p5, 34, ('corte', 0)), (p6, 32, ('corte', 0)), (p7, 74, ('dissolve', 8)), (p8, 72, ('corte', 0)), (p9, 60, ('fade', 14))]

def main(saida):
    os.makedirs(saida, exist_ok=True)
    n = 0
    for i, (fn, dur, (tr, k)) in enumerate(PLANOS):
        for f in range(dur):
            img = fn(f)
            if tr == 'dissolve' and f >= dur - k:
                nxt = PLANOS[i + 1][0](f - (dur - k) - k)  # o próximo plano já anda durante a fusão
                img = Image.blend(img, nxt, (f - (dur - k) + 1) / (k + 1))
            if tr == 'fade' and f >= dur - k:
                img = Image.blend(img, Image.new('RGBA', (W, H), (0, 0, 0, 255)), (f - (dur - k) + 1) / k)
            img.convert('RGB').save(f'{saida}/q{n:05d}.png'); n += 1
    print(n, 'quadros')

if __name__ == '__main__':
    main(sys.argv[1])
