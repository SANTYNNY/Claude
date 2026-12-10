# Amostra 01: cena curta com fala e boca sincronizada (estilo Ilha).
# Uso: python3 amostra.py <pasta_audio> <pasta_quadros>   → gera quadros + trilha.wav + decupagem impressa
import json, math, os, sys, wave
import numpy as np
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
T1 = os.path.join(D, '..', 'teste-01-neymar')
W, H, FPS = 1280, 720, 30
CV = json.load(open(f'{T1}/curvas.json'))
def cv(n, u):
    u = min(1, max(0, u)); t = CV[n]; x = u * 1000; i = int(x)
    return t[i] if i >= 1000 else t[i] + (t[i + 1] - t[i]) * (x - i)
def mov(n, f, f0, dur, a, b): return a + (b - a) * cv(n, (f - f0) / dur)
PLATE = Image.open(f'{T1}/plate.png').convert('RGBA')
A = {k: Image.open(f'{T1}/recortes/a_{k}.png') for k in ['frente', 'correndo', 'chute', 'comemora', 'caido']}
F = {k: Image.open(f'{T1}/recortes/f_{k}.png') for k in ['neutro', 'sorriso', 'convencido', 'grito', 'susto', 'dor', 'bM', 'bE', 'bA', 'bO', 'bS', 'bL']}
OL = (10, 5, 5, 255)

# ---------- boca pelo áudio (intensidade + timbre por quadro) ----------
def ler_wav(p):
    w = wave.open(p); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
    return x / 32768, sr
def bocas(p):
    x, sr = ler_wav(p); n = int(len(x) / sr * FPS) + 1; hop = sr / FPS
    rms, cen = [], []
    for i in range(n):
        s = x[int(i * hop): int(i * hop + hop * 1.5)]
        if len(s) < 32: rms.append(0); cen.append(0); continue
        rms.append(math.sqrt((s ** 2).mean()))
        sp = np.abs(np.fft.rfft(s * np.hanning(len(s)))); fr = np.fft.rfftfreq(len(s), 1 / sr)
        cen.append((sp * fr).sum() / (sp.sum() + 1e-9))
    mx = max(rms) or 1; out = []
    for r, c in zip(rms, cen):
        r /= mx
        if r < 0.07: m = 'bM'
        elif c > 3200 and r < 0.55: m = 'bS'
        elif r < 0.28: m = 'bE'
        elif c < 900: m = 'bO'
        else: m = 'bA'
        out.append(m)
    # segura cada boca no mínimo 2 quadros (o episódio troca a seco, sem tremedeira)
    for i in range(1, len(out) - 1):
        if out[i] != out[i - 1] and out[i] != out[i + 1]: out[i] = out[i - 1]
    return out, len(x) / sr

# ---------- desenho ----------
def camera(cx, cy, vw):
    vh = vw * 9 / 16; box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    return PLATE.transform((W, H), Image.EXTENT, box, Image.BILINEAR), (box[0], box[1], W / vw)
def colar(img, sp, X, Y):
    l, t = max(0, -X), max(0, -Y)
    if l >= sp.width or t >= sp.height or X + l >= W or Y + t >= H: return
    img.alpha_composite(sp.crop((l, t, sp.width, sp.height)), (X + l, Y + t))
def poe(img, cam, spr, x, pe, h, rot=0, sx=1.0, sy=1.0):
    ox, oy, s = cam; hh = h * s * sy; ww = spr.width * (h / spr.height) * s * sx
    sp = spr.resize((max(1, int(ww)), max(1, int(hh))), Image.LANCZOS)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    colar(img, sp, int((x - ox) * s - sp.width / 2), int((pe - oy) * s - sp.height))
def bola(img, cam, x, y, r, ang):
    ox, oy, s = cam; X, Y, R = (x - ox) * s, (y - oy) * s, r * s; d = ImageDraw.Draw(img)
    d.ellipse((X - R, Y - R, X + R, Y + R), fill=(255, 255, 255, 255), outline=OL, width=max(2, int(R * .12)))
    d.polygon([(X + R * .38 * math.cos(ang + k * 1.2566), Y + R * .38 * math.sin(ang + k * 1.2566)) for k in range(5)], fill=OL)
    for k in range(5):
        a = ang + k * 1.2566; d.line((X + R * .38 * math.cos(a), Y + R * .38 * math.sin(a), X + R * .92 * math.cos(a), Y + R * .92 * math.sin(a)), fill=OL, width=max(1, int(R * .08)))
def linhas(img, cam, x, y, r, dx, dy):
    ox, oy, s = cam; X, Y = (x - ox) * s, (y - oy) * s; n = math.hypot(dx, dy) or 1; ux, uy = -dx / n, -dy / n; d = ImageDraw.Draw(img)
    for off in (-0.7, 0, 0.7):
        px, py = X - uy * off * r * s, Y + ux * off * r * s; L = (110 - 25 * abs(off)) * s * 2.4
        d.line((px + ux * r * s * 1.2, py + uy * r * s * 1.2, px + ux * L, py + uy * L), fill=(255, 255, 255, 230), width=max(2, int(12 * s)))
def estrela(img, X, Y, R, cor=(255, 240, 120, 255)):  # FX de impacto: estrela chapada com contorno
    pts = [(X + (R if k % 2 == 0 else R * .45) * math.cos(k * math.pi / 6), Y + (R if k % 2 == 0 else R * .45) * math.sin(k * math.pi / 6)) for k in range(12)]
    ImageDraw.Draw(img).polygon(pts, fill=cor, outline=OL, width=4)
def busto(img, face, f, falando, x_frac=0.36, h_frac=1.03):
    # cabeça e ombros: nas falas, a cabeça balança em pequenos acenos (ciclo V06), como o rig do episódio
    ciclo = (f % 26) / 26
    rot = (1.6 * math.sin(2 * math.pi * cv('V06', ciclo))) if falando else 0
    dy = (-6 * math.sin(math.pi * cv('V06', ciclo))) if falando else 0
    h = int(H * h_frac); w = int(face.width * h / face.height)
    sp = face.resize((w, h), Image.LANCZOS)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, center=(w / 2, h))
    colar(img, sp, int(W * x_frac - w / 2), int(H - h + dy + 4))
def tremor(f, amp, f0, dur):
    if f < f0 or f >= f0 + dur: return 0, 0
    k = 1 - cv('V09', (f - f0) / dur); return amp * k * math.sin(f * 2.7), amp * k * math.cos(f * 3.3)

# ---------- planos (decupagem com códigos da biblioteca Ilha) ----------
def plano_fala(fundo, bocas_seq, final, x_frac=0.36):
    """close falando: bocas pelo áudio; no fim segura a expressão final (troca seca)"""
    def fn(f):
        img, cam = camera(*fundo)
        if f < len(bocas_seq): busto(img, F[bocas_seq[f]], f, True, x_frac)
        else: busto(img, F[final], f, False, x_frac)
        return img
    return fn
def p_geral(f):  # CEN-I campo · plano geral · CI travelling lateral V17
    img, cam = camera(mov('V17', f, 0, 70, 1450, 2300), 1150, 2700); return img
BOLA = (2350, 1880)
def p_corre(f):  # MI corrida · entra pela esquerda V05, passada V06, freia na bola
    img, cam = camera(1900, 1380, 2400)
    bola(img, cam, *BOLA, 34, 0)
    if f < 48:
        x = mov('V05', f, 0, 48, 300, 2120); c = (f % 10) / 10
        poe(img, cam, A['correndo'], x, 1950 - 40 * math.sin(math.pi * cv('V06', c)), 760, rot=-3 * math.sin(2 * math.pi * c))
    else:
        poe(img, cam, A['chute'], 2120 - 30 * (1 - cv('V10', (f - 48) / 8)), 1960, 780)
    return img
def p_chute(f):  # chute · bola sai V09 · câmera acompanha V02
    img, cam = camera(mov('V02', f, 2, 20, 1900, 2700), 1380, 2400)
    poe(img, cam, A['chute'], 2120, 1960, 780)
    u = f / 18; x = BOLA[0] + (3550 - BOLA[0]) * cv('V09', u); y = BOLA[1] + (950 - BOLA[1]) * cv('V09', u) - 200 * math.sin(math.pi * min(1, u))
    if u < 1: linhas(img, cam, x, y, 34, 1200, -930); bola(img, cam, x, y, 34, f * .9)
    return img
def p_comemora(f, bola_volta=False):  # comemora antes da hora · aparece V11 · push-in V02
    vw = mov('V02', f, 0, 60, 1700, 1500); dx, dy = tremor(f, 22, 16, 10) if bola_volta else (0, 0)
    img, cam = camera(1800 + dx, 1500 + dy, vw)
    sc = (0.84 + 0.16 * cv('V11', f / 9)) if not bola_volta else 1
    pulo = -50 * math.sin(math.pi * cv('V06', (f % 24) / 24))
    if bola_volta and f >= 16: pulo = 0
    poe(img, cam, A['comemora'], 1800, 2280 + pulo, 1000 * sc, rot=(-8 * cv('V09', (f - 16) / 10) if bola_volta and f >= 16 else 0))
    if bola_volta:
        if f < 16:  # bola volta acelerando até o impacto (V08)
            u = f / 16; x = 2700 - (2700 - 1830) * cv('V08', u); y = 1150 + (1270 - 1150) * cv('V08', u)
            linhas(img, cam, x, y, 40, -1, 0.1); bola(img, cam, x, y, 40, -f)
        elif f < 22:
            ox, oy, s = cam; estrela(img, int((1830 - ox) * s), int((1270 - oy) * s), int(150 - 12 * (f - 16)))
            if f < 18: img = Image.blend(img, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.6)  # FX flash branco 3 q
    return img
def p_trave(f):  # close do gol · bola acerta a TRAVE (V04) · tremor · volta (V09)
    dx, dy = tremor(f, 18, 10, 10); img, cam = camera(3190 + dx, 1190 + dy, 1300)
    if f <= 10:
        x = mov('V04', f, 0, 10, 2500, 3270); y = mov('V04', f, 0, 10, 1150, 958)
        linhas(img, cam, x, y, 40, 1, -0.2); bola(img, cam, x, y, 40, f)
    else:
        u = (f - 10) / 14; x = 3270 - 900 * cv('V09', u); y = 958 + 260 * cv('V09', u)
        bola(img, cam, x, y, 40 + 30 * u, -f)
    return img
def p_caido(f):  # gag · caído rolando (ciclo V06)
    img, cam = camera(1900, 1720, 1500); c = (f % 16) / 16
    poe(img, cam, A['caido'], 1900 + 25 * math.sin(2 * math.pi * c), 1960, 430, rot=5 * math.sin(2 * math.pi * cv('V06', c)))
    return img
def p_dor(n):
    def fn(f):  # close de dor: grita junto com a fala, tremendo
        img, cam = camera(1500, 900, 1000); colar_face = F['dor'] if (f // 5) % 3 else F['grito']
        busto(img, colar_face, f, True, 0.55); return img
    return fn

def montar(pa, saida):
    os.makedirs(saida, exist_ok=True)
    b1, d1 = bocas(f'{pa}/l1.wav'); b3, d3 = bocas(f'{pa}/l3.wav'); _, d2 = bocas(f'{pa}/l2.wav')
    n1 = len(b1) + 14; n3 = len(b3) + 34; n2 = int(d2 * FPS) + 8
    fundo_close = (1900, 830, 1000)
    planos = [  # (nome, função, quadros, transição, códigos)
        ('P1 geral do campo', p_geral, 72, ('dissolve', 6), 'CEN campo · CI travelling · V17'),
        ('P2 close fala 1', plano_fala(fundo_close, b1, 'sorriso'), n1, ('corte', 0), 'close · EI01 falando → EI02 · aceno V06'),
        ('P3 corre até a bola', p_corre, 60, ('corte', 0), 'PG · MI corrida V05/V06 · troca de pose V10'),
        ('P4 chute', p_chute, 24, ('corte', 0), 'PG · CI acompanha V02 · bola V09 · FX linhas'),
        ('P5 comemora antes', lambda f: p_comemora(f), 34, ('corte', 0), 'PM · aparece V11 · push-in V02 · EI20'),
        ('P6 trave', p_trave, 26, ('corte', 0), 'close do gol · chegada V04 · tremor V09'),
        ('P7 bola volta na cara', lambda f: p_comemora(f, True), 30, ('corte', 0), 'PM · impacto V08 · FX estrela + flash'),
        ('P8 caído', p_caido, 40, ('corte', 0), 'PG · gag rolando V06'),
        ('P9 close dor + fala 2', p_dor(n2), n2, ('corte', 0), 'close · EI12/EI07 alternando'),
        ('P10 close fala 3', plano_fala((1500, 880, 1000), b3, 'convencido', 0.6), n3, ('fade', 14), 'close · falando → EI04 convencido · fade'),
    ]
    q = 0; inicio = {}
    for i, (nome, fn, dur, (tr, k), cod) in enumerate(planos):
        inicio[nome] = q; print(f'{nome:24s} {q / FPS:5.2f}s  {dur / FPS:4.2f}s  {cod}')
        for f in range(dur):
            img = fn(f)
            if tr == 'dissolve' and f >= dur - k: img = Image.blend(img, planos[i + 1][1](0), (f - (dur - k) + 1) / (k + 1))
            if tr == 'fade' and f >= dur - k: img = Image.blend(img, Image.new('RGBA', (W, H), (0, 0, 0, 255)), (f - (dur - k) + 1) / k)
            img.convert('RGB').save(f'{saida}/q{q:05d}.png'); q += 1
    total = q / FPS
    # trilha: falas no início dos planos de close, efeitos nos eventos
    ev = [('l1', inicio['P2 close fala 1'] + 0), ('l2', inicio['P9 close dor + fala 2'] + 2), ('l3', inicio['P10 close fala 3'] + 0),
          ('chute', inicio['P4 chute'] + 0), ('apito', inicio['P5 comemora antes'] + 4), ('trave', inicio['P6 trave'] + 10), ('pancada', inicio['P7 bola volta na cara'] + 16)]
    sr = 44100; trilha = np.zeros(int(total * sr) + sr)
    for nome, qi in ev:
        x, _ = ler_wav(f'{pa}/{nome}.wav'); a = int(qi / FPS * sr); trilha[a:a + len(x)] += x[:len(trilha) - a]
    trilha = np.clip(trilha, -1, 1)
    w = wave.open(f'{saida}/trilha.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((trilha * 32767).astype(np.int16).tobytes()); w.close()
    print(q, 'quadros', f'{total:.2f}s')

if __name__ == '__main__':
    montar(sys.argv[1], sys.argv[2])
