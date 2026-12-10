"""Episódio "O Adeus do Camisa 11" (estilo biblioteca-champions, códigos CH-). 1920x1080, 24 qps.
Recorte (cut-out) da arte de IA: bustos com 10 bocas (troca a cada quadro), corpos 3/4 e de frente.
Acabamento modelado nos originais: fundo desfocado em close/médio, gradação de cor por cena + vinheta,
sombra de contato, câmera parada ou em deriva lenta (CH-C01/C02), crash zoom nas reações, tarja dourada.
Uso: python3 ep.py [passo]  (passo = só alguns quadros para conferir)"""
import json, math, os, sys, random, subprocess, wave
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
import cenarios as C

FPS = 24
AQUI = os.path.dirname(os.path.abspath(__file__))
ARTE = os.path.join(AQUI, '..', 'arte')
ARTE0 = os.path.join(AQUI, '..', '..', 'teste-champions', 'arte', 'png')
AUD = os.path.join(AQUI, '..', 'audio')
SAIDA = os.path.join(AQUI, '..', 'quadros')
FALAS = {f['cod']: f for f in json.load(open(os.path.join(AUD, 'falas.json')))}
D = {k: v['palavras'][-1]['e'] for k, v in FALAS.items()}

# ------------------------------------------------------------------ curvas (CH-: nada em velocidade constante)
def cl(x): return max(0.0, min(1.0, x))
def inout(x): x = cl(x); return x * x * (3 - 2 * x)                       # V05 deslocamento / V02 push-in
def eout(x): x = cl(x); return 1 - (1 - x) ** 3                           # V04 chegada
def ein(x): x = cl(x); return x ** 3                                      # aceleração (impacto)
def back(x): x = cl(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2   # V11 aparece com rebote
def seg(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def dois(t): return math.floor(t * FPS / 2) * 2 / FPS                   # corpo "em 2s"

# ------------------------------------------------------------------ fala -> formas de boca CH-B
def visemas(p):
    w = p.lower(); seqs = []
    ton = max(range(len(w)), key=lambda i: (w[i] in 'áéíóúâêôãõ') * 2 + (w[i] in 'aeo')) if w else 0
    for i, ch in enumerate(w):
        if ch in 'aáàâã': v = 'B04' if i == ton else 'B03'
        elif ch in 'eéê': v = 'B04' if (i == ton and ch == 'é') else 'B03'
        elif ch in 'ií': v = 'B07'
        elif ch in 'oóôõuú': v = 'B05'
        elif ch in 'mbp': v = 'B01'
        elif ch in 'sztdcçxjgq': v = 'B02'
        elif ch in 'lnrñ': v = 'B06'
        elif ch in 'fv': v = 'B07'
        else: continue
        if not seqs or seqs[-1] != v: seqs.append(v)
    return seqs or ['B03']

class Fala:
    def __init__(self, cod, t0):
        self.cod, self.t0, self.quem = cod, t0, FALAS[cod]['quem']
        self.pal = [(p['s'] + t0, p['e'] + t0, visemas(p['w'])) for p in FALAS[cod]['palavras']]
        self.fim = self.pal[-1][1]
    def boca(self, t):
        if not (self.t0 <= t < self.fim): return None
        for i, (s, e, v) in enumerate(self.pal):
            if s <= t < e: return v[min(len(v) - 1, int((t - s) / (e - s) * len(v)))]
            if i + 1 < len(self.pal) and e <= t < self.pal[i + 1][0]:
                return 'B01' if self.pal[i + 1][0] - e > 0.25 else 'B10'
        return 'B01'
FALANDO = []
def boca(quem, T):
    for f in FALANDO:
        if f.quem == quem:
            b = f.boca(T)
            if b: return b
    return None
def falando(quem, T): return boca(quem, T) not in (None,)

# ------------------------------------------------------------------ arte
def png(n, pasta=ARTE): return Image.open(os.path.join(pasta, n + '.png')).convert('RGBA')
def nit(im): return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
IDX = {'B01': 0, 'B02': 1, 'B03': 2, 'B04': 3, 'B05': 4, 'B06': 9, 'B07': 6, 'SORRI': 7, 'B09': 8, 'B10': 9, 'B08': 2}
IDX_TONHO = {'B01': 0, 'B02': 1, 'B03': 2, 'B04': 3, 'B05': 4, 'B06': 5, 'B10': 6, 'B08': 2, 'B09': 8, 'B07': 9, 'SORRI': 7}
BUSTO = {}
for quem, kits in (('ney', ('barca', 'casual', 'psg')), ('messi', ('barca', 'casual'))):
    for kit in kits:
        BUSTO[(quem, kit)] = {'boca': {b: nit(png(f'{quem}_{kit}_boca_{i:02d}')) for b, i in IDX.items()},
                              'expr': [nit(png(f'{quem}_{kit}_expr_{i:02d}')) for i in range(6)]}
BUSTO[('tonho', 'barca')] = {'boca': {b: nit(png(f'tonho_barca_boca_{i:02d}')) for b, i in IDX_TONHO.items()}, 'expr': []}
CORPO = {'ney_barca': [png(f'ney_barca_corpo_{v:02d}') for v in (0, 1)],
         'ney_psg': [png(f'ney_psg_corpo_{v:02d}') for v in (0, 1)],
         'tonho': [png(f'tonho_barca_corpo_{v:02d}') for v in (0, 1)],
         'messi': [png(f'messi_corpo_barca_{v:02d}', ARTE0) for v in (0, 1)],
         'clovis': [png(f'ccorpo_{v:02d}', ARTE0) for v in (0, 1)]}
VOZ_DE = {'ney': 'neymar', 'messi': 'messi', 'tonho': 'tonho'}
# Clóvis (técnico): boca desenhada sobre a arte de frente (mesmo método do teste)
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'teste-champions', 'build'))
from render_arte import abre_boca, BOCA_CLF

# ------------------------------------------------------------------ composição
def cola(fr, fig, x, yb, esc, rot=0.0, flip=False, sombra=False, alpha=1.0, resp=0.0):
    """Cola a figura com a base (pés ou corte do busto) em (x, yb)."""
    if flip: fig = fig.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = fig.size; W2, H2 = max(1, int(w * esc)), max(1, int(h * esc * (1 + resp)))
    f = fig.resize((W2, H2), Image.LANCZOS)
    if abs(rot) > 0.01:
        f = f.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1: f.putalpha(f.getchannel('A').point(lambda a: int(a * alpha)))
    fw, fh = f.size
    if sombra:
        ov = Image.new('L', fr.size, 0); dd = ImageDraw.Draw(ov); rx = W2 * 0.5
        dd.ellipse([x - rx, yb - rx * 0.09, x + rx, yb + rx * 0.09], fill=110)
        fr.paste((25, 18, 14), (0, 0), ov.filter(ImageFilter.GaussianBlur(9)))
    fr.paste(f, (int(x - fw / 2), int(yb - fh + (fh - H2) / 2)), f)

def busto(fr, quem, kit, x, yb, esc, T, flip=False, estado=None, mexe=1.0, alpha=1.0):
    """estado: None = fala/repouso automático; ('expr', i); ('boca', 'B..')."""
    art = BUSTO[(quem, kit)]
    b = boca(VOZ_DE[quem], T)
    if estado is None:
        if b: img = art['boca'][b]
        else:
            img = art['boca']['B01']
            fase = (T + len(quem) * 0.37) % 3.4                                  # piscada
            if art['expr'] and 0 < fase < 0.13: img = art['expr'][0]
    elif estado[0] == 'expr': img = art['expr'][estado[1]] if art['expr'] else art['boca']['B04']
    else: img = art['boca'][estado[1]]
    td = dois(T)
    if b: bob, rot = 5 * math.sin(td * 5.2 + x) * mexe, 1.1 * math.sin(td * 3.1 + x) * mexe
    else: bob, rot = 2 * math.sin(td * 1.7 + x) * mexe, 0.35 * math.sin(td * 1.3 + x) * mexe
    cola(fr, img, x, yb + bob, esc, rot=rot if not flip else -rot, flip=flip, alpha=alpha)

def corpo(fr, nome, vista, x, yb, esc, T, flip=False, rot=0.0, sombra=True, resp=True):
    td = dois(T)
    cola(fr, CORPO[nome][vista], x, yb, esc, rot=rot + 0.4 * math.sin(td * 1.6 + x), flip=flip, sombra=sombra,
         resp=0.005 * math.sin(td * 2.2 + x) if resp else 0)

def clovis_fala(T):
    b = boca('ramirez', T)
    return abre_boca(CORPO['clovis'][0], BOCA_CLF, b if b else None)

# ------------------------------------------------------------------ fundos em cache
BG = {}
def prepara_fundos():
    BG['estadio'] = C.estadio(); BG['placar'] = C.placar(); BG['tunel'] = C.tunel()
    C.K = 6; red = C.reduz; C.reduz = lambda im, w=1920, h=1080: im
    t6 = C.tunel(); C.K = 2; C.reduz = red
    BG['cartaz'] = t6.crop((120 * 6, 300 * 6, 600 * 6, 570 * 6)).resize((1920, 1080), Image.LANCZOS)
    BG['vest'] = C.vestiario(); BG['casa'], BG['casa_fg'] = C.casa(); BG['conf'] = C.confessionario()
    BG['treino'] = C.treino(); BG['paris'] = C.paris(); BG['carro_fg'] = C.carro_interior()
    BG['carro'], BG['roda'] = C.carro_lateral()
    BG['colet'], BG['colet_fg'] = C.coletiva(); BG['guard'] = C.guardanapo(); BG['tv'] = C.tv_gameover()
    BG['cel1'] = C.celular(BG['vest'].crop((300, 0, 2220, 1080)), ['URGENTE!!!', 'o Ney quer sair\ndo Barça 😱'.replace(' 😱', '!!')], 'Grupo do Elenco')
    BG['cel2'] = C.celular(BG['casa'].crop((140, 0, 2060, 1080)), ['O jatinho está\naquecendo.', '$ $ $'], 'Cartola (Paris)')
    BG['cel3'] = C.celular(BG['colet'], ['Suerte, Ney.', 'Ah... y la tapa\nsigue siendo mía. ★'], 'Leo')
    BG['colete'] = C.colete(); BG['pr0'] = C.prancheta(0); BG['pr1'] = C.prancheta(1); BG['cheque'] = C.cheque()
CACHE = {}
def fundo(nome, ox=0, blur=0):
    k = (nome, blur)
    if k not in CACHE:
        im = BG[nome]
        CACHE[k] = im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
    im = CACHE[k]
    ox = int(max(0, min(im.width - 1920, ox)))
    return im.crop((ox, 0, ox + 1920, 1080)).copy()
def frente(fr, nome, ox=0, blur=0):
    k = (nome, blur)
    if k not in CACHE:
        im = BG[nome]
        CACHE[k] = im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
    im = CACHE[k]; ox = int(max(0, min(im.width - 1920, ox)))
    l = im.crop((ox, 0, ox + 1920, 1080)); fr.paste(l, (0, 0), l)

# ------------------------------------------------------------------ câmera, gradação, efeitos
def camera(fr, z=1.0, cx=960, cy=540, dx=0, dy=0):
    z = max(1.0, z); w, h = 1920 / z, 1080 / z
    x0 = min(max(cx - w / 2 + dx, 0), 1920 - w); y0 = min(max(cy - h / 2 + dy, 0), 1080 - h)
    return fr.resize((1920, 1080), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
def treme(T, t0, dur=0.4, amp=8):
    if not (t0 <= T < t0 + dur): return 0, 0
    k = int(T * FPS); r = random.Random(k); f = 1 - (T - t0) / dur
    return r.uniform(-amp, amp) * f, r.uniform(-amp, amp) * f

GRADE = {'noite': ((0.80, 0.78, 1.0), (8, 0, 18), 0.40), 'tunel': ((0.94, 0.97, 1.04), (0, 0, 4), 0.30),
         'vest': ((0.98, 1.0, 1.03), (0, 0, 0), 0.18), 'casa': ((1.0, 0.93, 0.93), (8, 0, 12), 0.32),
         'conf': ((1.0, 1.0, 1.0), (0, 0, 0), 0.12), 'treino': ((1.03, 1.01, 0.96), (0, 0, 0), 0.10),
         'paris': ((1.02, 0.9, 0.96), (12, 0, 10), 0.32), 'colet': ((0.95, 0.97, 1.05), (0, 0, 6), 0.22),
         'insert': ((1.0, 1.0, 1.0), (0, 0, 0), 0.16), 'logo': ((1.0, 1.0, 1.0), (0, 0, 0), 0.0)}
VIN = {}
def vinheta(forca):
    if forca not in VIN:
        y, x = np.mgrid[0:1080, 0:1920]
        r = np.sqrt(((x - 960) / 960) ** 2 + ((y - 540) / 540) ** 2) / math.sqrt(2)
        VIN[forca] = (1 - forca * np.clip((r - 0.45) / 0.55, 0, 1) ** 1.6)[..., None].astype(np.float32)
    return VIN[forca]
def gradua(fr, chave):
    mul, add, vin = GRADE[chave]
    a = np.asarray(fr).astype(np.float32) * np.array(mul, np.float32) + np.array(add, np.float32)
    if vin: a *= vinheta(vin)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def zoom_radial(fr, forca):
    """CH-T03: o quadro "explode" em borrão radial."""
    if forca <= 0.01: return fr
    acc = np.zeros((1080, 1920, 3), np.float32); n = 7
    for i in range(n):
        z = 1 + forca * 0.5 * i / (n - 1)
        acc += np.asarray(camera(fr, z)).astype(np.float32)
    return Image.fromarray((acc / n).astype(np.uint8))
def chicote(fr, forca, dirx=1):
    """CH-T02: borrão de movimento horizontal."""
    if forca <= 0.01: return fr
    k = int(8 + 90 * forca)
    a = np.asarray(fr).astype(np.float32); acc = np.zeros_like(a)
    for i in range(9):
        acc += np.roll(a, int(dirx * k * (i - 4) / 4), axis=1)
    return Image.fromarray((acc / 9).astype(np.uint8))
def flash(fr, forca, cor=(255, 255, 255)):
    if forca <= 0.01: return fr
    return Image.blend(fr, Image.new('RGB', fr.size, cor), cl(forca))

F_NOME = ImageFont.truetype(C.FX, 46); F_SUB = ImageFont.truetype(C.FI, 38)
def tarja(fr, nome, sub, t, dur=3.2, lado='esq'):
    """Tarja dourada (lower third) que entra deslizando (V04) e sai."""
    if t < 0 or t > dur: return
    p = eout(t / 0.35) * (1 - inout((t - dur + 0.3) / 0.3))
    w, h = 620, 132
    x = (90 if lado == 'esq' else 1920 - 90 - w) + (-(w + 100) if lado == 'esq' else (w + 100)) * (1 - p)
    y = 840
    lay = Image.new('RGBA', fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([x, y, x + w, y + h], fill=(26, 17, 4, 235), outline=(177, 144, 68, 255), width=3)
    d.text((x + w / 2, y + 44), nome, font=F_NOME, fill=(240, 206, 120, 255), anchor='mm')
    d.line([(x + 60, y + 82), (x + w - 60, y + 82)], fill=(177, 144, 68, 255), width=2)
    d.text((x + w / 2, y + 108), sub, font=F_SUB, fill=(226, 190, 110, 255), anchor='mm')
    fr.paste(lay, (0, 0), lay)

def garrafa(fr, x, y, ang):
    g = Image.new('RGBA', (60, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.rounded_rectangle([12, 40, 48, 136], radius=10, fill=(90, 170, 220, 255), outline=(40, 30, 24, 255), width=3)
    d.rectangle([22, 10, 38, 42], fill=(90, 170, 220, 255), outline=(40, 30, 24, 255), width=3)
    d.rectangle([20, 2, 40, 12], fill=(240, 240, 240, 255), outline=(40, 30, 24, 255), width=3)
    d.rectangle([12, 70, 48, 100], fill=(240, 240, 250, 255))
    g = g.rotate(ang, expand=True, resample=Image.BICUBIC)
    fr.paste(g, (int(x - g.width / 2), int(y - g.height / 2)), g)

def poeira(fr, cx, cy, t, n=7):
    if t < 0 or t > 0.9: return
    d = ImageDraw.Draw(fr, 'RGBA'); r = random.Random(int(cx))
    for i in range(n):
        a = r.uniform(math.pi, 2 * math.pi); v = r.uniform(80, 220)
        x = cx + math.cos(a) * v * eout(t / 0.9); y = cy + math.sin(a) * v * 0.4 * eout(t / 0.9)
        rr = 24 + 50 * eout(t / 0.9); al = int(200 * (1 - t / 0.9))
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(214, 200, 170, al), outline=(120, 100, 80, al), width=3)
def estrelas(fr, cx, cy, t):
    d = ImageDraw.Draw(fr)
    for k in range(4):
        a = t * 6 + k * math.pi / 2; x, y = cx + 70 * math.cos(a), cy + 22 * math.sin(a)
        pts = [(x + 18 * math.cos(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else 0.45),
                y - 18 * math.sin(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else 0.45)) for i in range(10)]
        d.polygon(pts, fill=(255, 220, 60), outline=(60, 40, 20))

def flashes_foto(fr, T, dens=1.0):
    d = ImageDraw.Draw(fr, 'RGBA'); k = int(T * FPS)
    r = random.Random(k // 2)
    for _ in range(int(3 * dens)):
        if r.random() < 0.5:
            x, y = r.uniform(80, 1840), r.uniform(500, 1000); rr = r.uniform(30, 70)
            for s, a in ((rr * 3, 60), (rr * 1.6, 120), (rr * 0.6, 255)):
                d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, a))

# ------------------------------------------------------------------ linha do tempo (decupagem com códigos CH-)
PLANOS = []; SFX = []; T0 = [0.0]
def diz(cod, quando): FALANDO.append(Fala(cod, T0[0] + quando))
def som(tipo, quando): SFX.append((tipo, T0[0] + quando))
def plano(nome, dur, grade, fn, **k):
    PLANOS.append(dict(nome=nome, ini=T0[0], dur=dur, grade=grade, fn=fn, **k)); T0[0] += dur

def monta():
    # 0 · ABERTURA — CH-CEN-01 var. (estádio à noite), CH-C03 sobrevoo com aproximação; narrador
    diz('nar1', 0.6)
    def p_estadio(t, T, P):
        fr = fundo('estadio')
        return camera(fr, 1.0 + 0.16 * inout(t / P['dur']), 960, 470)
    plano('estadio', 5.0, 'noite', p_estadio)
    som('torcida', -5.0)
    def p_placar(t, T, P):                                                 # CH-C11 inserto do placar, CH-C02 deriva
        fr = fundo('placar'); return camera(fr, 1.02 + 0.06 * inout(t / P['dur']))
    plano('placar', 0.6 + D['nar1'] - 5.0 + 0.5, 'noite', p_placar, saida='radial')
    som('whoosh', -0.25)

    # 1 · SAÍDA DO ESTÁDIO — túnel; Neymar entra bravo (CH-M andar, V05), chuta a garrafa (CH-FX)
    def p_tunel(t, T, P):
        fr = fundo('tunel')
        u = inout(seg(t, 0.0, 2.1)); x = 1250 - 300 * u; yb = 830 + 190 * u; e = 0.5 + 0.32 * u
        passo = abs(math.sin(dois(t) * 6.5)) * 14 * (1 - seg(t, 2.0, 2.3))
        if t < 2.35: garrafa(fr, x - 70 * e, yb - 14, 0)
        else:
            k = seg(t, 2.35, 3.05); gx = (x - 70 * e) + (355 - (x - 70 * e)) * eout(k); gy = yb - 14 - 520 * math.sin(math.pi * k * 0.85) * 0.8 - (yb - 14 - 470) * k
            garrafa(fr, gx, gy, -720 * k)
        corpo(fr, 'ney_barca', 1, x, yb - passo, e, T, rot=-2.0 * u)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']), 960, 560)
    plano('tunel', 3.2, 'tunel', p_tunel, entrada='radial')
    som('chute', 2.35)
    def p_cartaz(t, T, P):                                                 # CH-PIADA-09 placa-piada, CH-C12 tremor
        fr = fundo('cartaz')
        k = seg(t, 0.0, 0.25)
        if t < 0.25: garrafa(fr, 1300 - 500 * k, 300 + 300 * k, -200 * k)
        else:
            k2 = seg(t, 0.25, 1.1); garrafa(fr, 800 + 260 * k2, 600 + 500 * ein(k2) - 200 * math.sin(math.pi * k2), -200 - 500 * k2)
        dx, dy = treme(t, 0.25, 0.35, 10)
        return camera(fr, 1.04 + 0.03 * inout(t / P['dur']), dx=dx, dy=dy)
    plano('cartaz', 1.9, 'tunel', p_cartaz)
    som('lata', 0.25)

    # plano e contraplano (CH-C01): Messi (esq., espelhado) e Neymar (dir.)
    diz('m1', 0.35)
    def p_tunel_dois(t, T, P):
        fr = fundo('tunel', blur=6)
        busto(fr, 'messi', 'barca', 600, 1110, 1.9, T, flip=True)
        busto(fr, 'ney', 'barca', 1380, 1120, 1.9, T, estado=('expr', 2))
        tarja(fr, 'LIONEL MESSI', 'Barcelona', t - 0.4)
        return camera(fr, 1.0 + 0.025 * inout(t / P['dur']))
    plano('tunel_dois', 0.35 + D['m1'] + 0.3, 'tunel', p_tunel_dois)
    diz('n1', 0.15)
    def p_ney_n1(t, T, P):
        fr = fundo('tunel', ox=0, blur=8)
        busto(fr, 'ney', 'barca', 1180, 1140, 2.3, T)
        tarja(fr, 'NEYMAR JR', 'Barcelona', t - 0.3, lado='esq')
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']), 1150, 520)
    plano('ney_n1', 0.15 + D['n1'] + 0.3, 'tunel', p_ney_n1)
    def p_sombra(t, T, P):                                                # CH-PIADA-04: a "sombra do Messi", literal
        fr = fundo('tunel')
        u = inout(seg(t, 0.5, 1.1)); u2 = inout(seg(t, 0.75, 1.45))
        nx = 980 + 260 * u; mx = 620
        corpo(fr, 'ney_barca', 1, nx, 1040, 0.86, T)
        m = CORPO['messi'][0]; esc = 0.74 * 1.5
        s = m.resize((int(m.width * esc), int(m.height * esc)), Image.LANCZOS).getchannel('A').filter(ImageFilter.GaussianBlur(5))
        sx = int(1000 + 260 * u2 - s.width / 2); sy = 1080 - s.height + 40
        mask = Image.new('L', fr.size, 0); mask.paste(s, (sx, sy))
        escuro = Image.new('RGB', fr.size, (20, 22, 40))
        fr = Image.composite(escuro, fr, mask.point(lambda a: int(a * 0.55)))
        corpo(fr, 'messi', 0, mx, 900, 0.62, T)
        return camera(fr, 1.0 + 0.02 * inout(t / P['dur']))
    plano('sombra', 2.9, 'tunel', p_sombra)
    som('passo', 0.5); som('passo', 0.8)

    # 2 · VESTIÁRIO — CH-CEN novo; dois em médio, Tonho ao fundo
    diz('n2', 0.45)
    def p_vest_dois(t, T, P):
        fr = fundo('vest', ox=240, blur=5)
        cola(fr, CORPO['tonho'][1].filter(ImageFilter.GaussianBlur(2)), 1650, 900, 0.62, flip=False, sombra=True)
        busto(fr, 'messi', 'barca', 640, 1110, 1.85, T, flip=True)
        busto(fr, 'ney', 'barca', 1330, 1120, 1.85, T)
        return camera(fr, 1.0 + 0.02 * inout(t / P['dur']))
    plano('vest_dois', 0.45 + D['n2'] + 0.3, 'vest', p_vest_dois)
    diz('m2', 0.2)
    def p_messi_m2(t, T, P):
        fr = fundo('vest', ox=0, blur=8)
        busto(fr, 'messi', 'barca', 760, 1140, 2.3, T, flip=True)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']), 760, 520)
    plano('messi_m2', 0.2 + D['m2'] + 0.25, 'vest', p_messi_m2)
    diz('n3', 0.1)
    def p_ney_n3(t, T, P):
        fr = fundo('vest', ox=480, blur=8)
        busto(fr, 'ney', 'barca', 1180, 1140, 2.3, T, estado=None if t < 0.1 + D['n3'] else ('expr', 2))
        return camera(fr, 1.0)
    plano('ney_n3', 0.1 + D['n3'] + 0.35, 'vest', p_ney_n3)
    diz('t1', 0.45)
    def p_tonho_t1(t, T, P):                                                # CH-C08 crash zoom na reação
        fr = fundo('vest', ox=360, blur=8)
        busto(fr, 'tonho', 'barca', 960, 1100, 1.75, T, estado=('boca', 'B04') if t < 0.45 else None)
        z = 1.0 + 0.45 * eout(seg(t, 0.0, 0.3))
        tarja(fr, 'TONHO', 'lateral novato', t - 0.6)
        return camera(fr, z, 960, 430)
    plano('tonho_t1', 0.45 + D['t1'] + 0.4, 'vest', p_tonho_t1)
    som('zoom', 0.0)

    # história do guardanapo: close do Messi -> inserto CH-T08 -> close
    pal = FALAS['m3']['palavras']; corte = next(p['s'] for p in pal if p['w'].lower().startswith('entonces'))
    diz('m3', 0.3)
    def p_messi_m3(t, T, P):
        fr = fundo('vest', ox=0, blur=8)
        busto(fr, 'messi', 'barca', 760, 1140, 2.3, T, flip=True)
        return camera(fr, 1.0 + 0.06 * inout(t / P['dur']), 760, 500)
    plano('messi_m3', 0.3 + corte, 'vest', p_messi_m3)
    def p_guard(t, T, P):
        fr = fundo('guard'); return camera(fr, 1.0 + 0.07 * inout(t / P['dur']), 900, 520)
    plano('guardanapo', D['m3'] - corte + 0.9, 'insert', p_guard, entrada='chicote')
    som('whoosh', -0.1)
    diz('m4', 0.2)
    def p_messi_m4(t, T, P):
        fr = fundo('vest', ox=0, blur=8)
        busto(fr, 'messi', 'barca', 760, 1140, 2.3, T, flip=True)
        return camera(fr, 1.04 - 0.04 * inout(t / P['dur']), 760, 500)
    plano('messi_m4', 0.2 + D['m4'] + 0.3, 'vest', p_messi_m4, entrada='chicote')
    som('whoosh', -0.1)
    diz('n4', 0.15)
    def p_ney_n4(t, T, P):
        fr = fundo('vest', ox=480, blur=8)
        busto(fr, 'ney', 'barca', 1180, 1140, 2.3, T)
        return camera(fr, 1.0)
    plano('ney_n4', 0.15 + D['n4'] + 0.35, 'vest', p_ney_n4)
    diz('m5', 0.2)
    def p_messi_m5(t, T, P):
        fr = fundo('vest', ox=0, blur=8)
        busto(fr, 'messi', 'barca', 760, 1140, 2.3, T, flip=True, estado=None if t < 0.2 + D['m5'] else ('expr', 5))
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']), 760, 500)
    plano('messi_m5', 0.2 + D['m5'] + 0.5, 'vest', p_messi_m5)
    def p_ney_olhos(t, T, P):                                               # reação (CH-E surpresa) + crash zoom
        fr = fundo('vest', ox=480, blur=8)
        busto(fr, 'ney', 'barca', 1180, 1140, 2.3, T, estado=('expr', 3))
        return camera(fr, 1.0 + 0.35 * eout(seg(t, 0.05, 0.35)), 1180, 420)
    plano('ney_olhos', 1.3, 'vest', p_ney_olhos)
    som('zoom', 0.05)
    def p_cel1(t, T, P):                                                    # CH-C09 POV celular do Tonho
        fr = fundo('cel1'); return camera(fr, 1.0 + 0.05 * inout(t / P['dur']), 960, 500, dy=3 * math.sin(t * 3))
    plano('cel1', 2.0, 'vest', p_cel1)
    som('plim', 0.3)

    # 3 · CASA DO NEYMAR — sala de luxo à noite (CH-CEN-08 var.), roupa normal; plano de estabelecimento
    def p_casa(t, T, P):
        ox = 140 + 60 * inout(t / P['dur'])
        fr = fundo('casa', ox=ox)
        busto(fr, 'messi', 'casual', 860 - ox + 140, 960, 0.95, T, flip=True)
        busto(fr, 'ney', 'casual', 1260 - ox + 140, 960, 0.95, T)
        frente(fr, 'casa_fg', ox=ox)
        return camera(fr, 1.0 + 0.05 * inout(t / P['dur']))
    plano('casa', 2.6, 'casa', p_casa, entrada='radial')
    som('whoosh', -0.25)
    # confessionário (CH-CEN-09) com tarja; corte de enquadramento no meio (CH-C02 deriva)
    pal = FALAS['n5']['palavras']; c5 = next(p['s'] for p in pal if p['w'] == 'E')
    diz('n5', 0.4)
    def p_conf(t, T, P):
        fr = fundo('conf', blur=4)
        perto = t > 0.4 + c5 - 0.05
        busto(fr, 'ney', 'casual', 960, 1130, 2.05, T)
        tarja(fr, 'NEYMAR JR', 'quer ser o protagonista', t - 0.5, dur=3.4)
        z = (1.22 + 0.04 * inout((t - c5) / 5)) if perto else (1.0 + 0.04 * inout(t / (c5 + 0.4)))
        return camera(fr, z, 960, 470)
    plano('confessionario', 0.4 + D['n5'] + 0.5, 'conf', p_conf)
    # no sofá: plano e contraplano
    diz('n6', 0.3); diz('m6', 0.3 + D['n6'] + 0.25)
    def p_sofa_dois(t, T, P):
        fr = fundo('casa', ox=140, blur=4)
        busto(fr, 'messi', 'casual', 620, 1030, 1.6, T, flip=True)
        busto(fr, 'ney', 'casual', 1320, 1040, 1.6, T)
        frente(fr, 'casa_fg', ox=140, blur=1)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']))
    plano('sofa_dois', 0.3 + D['n6'] + 0.25 + D['m6'] + 0.3, 'casa', p_sofa_dois)
    diz('n7', 0.15)
    def p_ney_n7(t, T, P):
        fr = fundo('casa', ox=240, blur=8)
        busto(fr, 'ney', 'casual', 1200, 1140, 2.3, T, estado=None if t < 0.15 + D['n7'] else ('expr', 1))
        return camera(fr, 1.0)
    plano('ney_n7', 0.15 + D['n7'] + 0.4, 'casa', p_ney_n7)
    diz('m7', 0.2)
    def p_messi_m7(t, T, P):
        fr = fundo('casa', ox=0, blur=8)
        busto(fr, 'messi', 'casual', 760, 1140, 2.3, T, flip=True)
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']), 760, 500)
    plano('messi_m7', 0.2 + D['m7'] + 0.4, 'casa', p_messi_m7)
    def p_tv(t, T, P):                                                       # inserto da TV
        fr = fundo('tv'); return camera(fr, 1.0 + 0.05 * inout(t / P['dur']))
    plano('tv', 1.6, 'casa', p_tv)
    som('gameover', 0.1)
    diz('m8', 0.2)
    def p_sofa_riso(t, T, P):
        fr = fundo('casa', ox=140, blur=4)
        fim = 0.2 + D['m8']
        busto(fr, 'messi', 'casual', 620, 1030, 1.6, T, flip=True, estado=None if t < fim else ('expr', 4))
        rindo = t >= fim
        busto(fr, 'ney', 'casual', 1320, 1040 + (6 * abs(math.sin(t * 12)) if rindo else 0), 1.6, T, estado=('expr', 4) if rindo else ('expr', 1))
        frente(fr, 'casa_fg', ox=140, blur=1)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']))
    plano('sofa_riso', 0.2 + D['m8'] + 1.6, 'casa', p_sofa_riso)
    def p_cel2(t, T, P):
        fr = fundo('cel2'); return camera(fr, 1.0 + 0.05 * inout(t / P['dur']), 960, 500, dy=3 * math.sin(t * 3))
    plano('cel2', 2.3, 'casa', p_cel2)
    som('plim', 0.3)

    # 4 · TREINO — estabelecimento; travelling lateral (CH-C07, V17) e os colegas virando a cara
    def p_treino(t, T, P):
        fr = fundo('treino', ox=200 + 120 * inout(t / P['dur'])); return fr
    plano('treino', 2.0, 'treino', p_treino, entrada='chicote')
    som('whoosh', -0.1); som('apito_curto', 0.6)
    def p_travel(t, T, P):
        u = inout(t / P['dur']); ox = 200 + 700 * u
        fr = fundo('treino', ox=ox)
        nx = 520 + 1250 * u                                                  # Neymar anda para a direita
        for nome, wx, vista0 in (('tonho', 1150, 0), ('messi', 1600, 0), ('clovis', 2200, 0)):
            passou = nx > wx - 120
            vista = 1 if (passou and nome != 'messi') else 0
            corpo(fr, nome, vista, wx - ox, 1000, 0.74, T, flip=(vista == 1))
        passo = abs(math.sin(dois(t) * 6.5)) * 12
        corpo(fr, 'ney_barca', 1, nx - ox, 1010 - passo, 0.78, T, flip=True)
        return fr
    plano('travelling', 3.6, 'treino', p_travel)
    diz('t2', 0.3); diz('t3', 0.3 + D['t2'] + 0.45)
    def p_cochicho(t, T, P):
        fr = fundo('treino', ox=700, blur=6)
        busto(fr, 'messi', 'barca', 640, 1110, 1.85, T, flip=True, estado=('expr', 5))
        busto(fr, 'tonho', 'barca', 1300, 1100, 1.6, T)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']))
    plano('cochicho', 0.3 + D['t2'] + 0.45 + D['t3'] + 0.35, 'treino', p_cochicho)
    def p_messi_olha(t, T, P):
        fr = fundo('treino', ox=300, blur=8)
        busto(fr, 'messi', 'barca', 760, 1140, 2.3, T, flip=True, estado=('expr', 5))
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']), 760, 500)
    plano('messi_olha', 1.2, 'treino', p_messi_olha)
    diz('r1', 0.55)
    def p_clovis(t, T, P):                                                  # técnico de cara feia, apito (CH-C02)
        fr = fundo('treino', ox=1000, blur=6)
        fig = clovis_fala(T).crop((0, 0, CORPO['clovis'][0].width, 560))
        cola(fr, nit(fig), 960, 1110, 2.0, rot=0.5 * math.sin(dois(t) * 2.4))
        tarja(fr, 'SEU CLÓVIS', 'técnico', t - 0.7)
        return camera(fr, 1.0 + 0.08 * inout(t / P['dur']), 960, 430)
    plano('clovis', 0.55 + D['r1'] + 0.35, 'treino', p_clovis)
    som('apito', 0.0)
    def p_colete(t, T, P):                                                  # colete "EX" cai (V04 + rebote)
        fr = Image.new('RGB', (1920, 1080)); bg = fundo('colete')
        k = seg(t, 0.0, 0.45)
        fr.paste(fundo('pr0').resize((1920, 1080)).filter(ImageFilter.GaussianBlur(40)) if False else bg)
        if t < 0.45:
            g = bg.resize((1920, 1080)); fr = fundo('treino', ox=400, blur=10)
            lay = bg.crop((640, 100, 1280, 920)).resize((320, 410))
            fr.paste(lay, (800, int(-420 + 700 * eout(k))))
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']))
    plano('colete', 1.6, 'treino', p_colete)
    som('pano', 0.4)
    def p_carrinho(t, T, P):                                                # CH-M carrinho + rolamento, CH-FX poeira e estrelas
        fr = fundo('treino', ox=700)
        imp = 0.55
        if t < imp:
            tx = -300 + (980 - -300) * ein(t / imp)
            cola(fr, CORPO['tonho'][1], tx, 1000, 0.74, rot=-78, sombra=True)
            corpo(fr, 'ney_barca', 0, 1080, 1000, 0.78, T)
        else:
            k = seg(t, imp, imp + 1.3)
            cola(fr, CORPO['tonho'][1], 980 + 60 * eout(seg(t, imp, imp + 0.3)), 1000, 0.74, rot=-78, sombra=True)
            nx = 1080 + 520 * eout(k); ny = 1000 - 260 * math.sin(math.pi * min(1, k * 1.6)) * (k < 0.62)
            rot = -720 * eout(k) - 90 * (k >= 0.62)
            cola(fr, CORPO['ney_barca'][0], nx, ny if k < 0.62 else 1050, 0.78, rot=rot if k < 0.62 else 90, sombra=False)
            poeira(fr, 1040, 1000, t - imp)
            if k >= 0.62: estrelas(fr, nx, 860, t)
        dx, dy = treme(t, imp, 0.4, 14)
        return camera(fr, 1.0, dx=dx, dy=dy)
    plano('carrinho', 2.6, 'treino', p_carrinho)
    som('carrinho', 0.0); som('pancada', 0.55); som('pancada', 1.35)
    diz('n8', 0.25); diz('t4', 0.25 + D['n8'] + 0.25)
    def p_treta(t, T, P):
        fr = fundo('treino', ox=900, blur=6)
        empurra = 18 * math.sin(t * 9) * (t < 0.25 + D['n8'] + 0.3)
        busto(fr, 'ney', 'barca', 640 + empurra, 1120, 1.9, T, flip=True, estado=None if falando('neymar', T) else ('expr', 2))
        busto(fr, 'tonho', 'barca', 1300 - empurra, 1100, 1.65, T)
        dx, dy = treme(t, 0.25, 0.35, 8)
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']), dx=dx, dy=dy)
    plano('treta', 0.25 + D['n8'] + 0.25 + D['t4'] + 0.35, 'treino', p_treta)
    diz('m9', 0.3)
    def p_tres(t, T, P):                                                     # Messi separa (CH-G mão em cada peito)
        fr = fundo('treino', ox=900, blur=6)
        busto(fr, 'ney', 'barca', 430, 1130, 1.75, T, flip=True, estado=('expr', 2))
        busto(fr, 'tonho', 'barca', 1520, 1110, 1.55, T)
        busto(fr, 'messi', 'barca', 960, 1100, 1.85, T)
        return camera(fr, 1.0 + 0.03 * inout(t / P['dur']))
    plano('tres', 0.3 + D['m9'] + 0.4, 'treino', p_tres)
    def p_prancheta(t, T, P):
        fr = fundo('pr0' if t < 0.45 else 'pr1')
        dx, dy = treme(t, 0.45, 0.4, 16)
        return camera(fr, 1.05, dx=dx, dy=dy)
    plano('prancheta', 1.3, 'treino', p_prancheta)
    som('quebra', 0.45)
    def p_clovis_grito(t, T, P):
        fr = fundo('treino', ox=1000, blur=8)
        fig = abre_boca(CORPO['clovis'][0], BOCA_CLF, 'B04').crop((0, 0, CORPO['clovis'][0].width, 420))
        cola(fr, nit(fig), 960, 1160, 2.6, rot=1.5 * math.sin(t * 30) * (1 - t))
        return camera(fr, 1.0 + 0.4 * eout(seg(t, 0, 0.3)), 960, 420)
    plano('clovis_grito', 1.2, 'treino', p_clovis_grito)
    som('zoom', 0.0)

    # 5 · VIAGEM — carro na rua de Paris (rodas e fundo em V12: permitido), janela com reflexo
    diz('nar2', 0.5)
    def p_estrada(t, T, P):
        fr = fundo('paris', ox=(t * 520) % (BG['paris'].width - 1920))
        car, roda = BG['carro'], BG['roda']
        bob = 3 * math.sin(t * 13)
        cola(fr, car, 960, 990 + bob, 1.0, sombra=True)
        for wx in (960 - 260, 960 + 280):
            r = roda.rotate(-t * 720, resample=Image.BICUBIC)
            fr.paste(r, (int(wx - 65), int(990 - 120 + bob)), r)
        return camera(fr, 1.0 + 0.05 * inout(t / P['dur']))
    plano('estrada', 3.0, 'paris', p_estrada, entrada='radial')
    som('whoosh', -0.25); som('motor', 0.0)
    pal = FALAS['nar2']['palavras']
    def p_janela(t, T, P):
        fr = fundo('paris', ox=1400 + t * 260)
        a = seg(t, 0.8, 1.4) * (1 - seg(t, 2.4, 3.0))
        if a > 0: busto(fr, 'messi', 'casual', 620, 900, 1.25, T, flip=True, estado=('expr', 5), mexe=0.3, alpha=0.32 * a)
        frente(fr, 'carro_fg')
        b = boca('motorista', T)
        tri = t > 0.5 + D['nar2'] - 3.0 + 0.4 + D['mo1'] - 0.1
        busto(fr, 'ney', 'casual', 1480, 1140, 2.0, T, estado=('boca', 'B09') if tri else ('expr', 0) if t < 0.6 else ('boca', 'B01'), mexe=0.6)
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']), 1100, 520, dy=2 * math.sin(t * 11))
    diz('mo1', 0.5 + D['nar2'] - 3.0 + 0.4)
    plano('janela', 0.5 + D['nar2'] - 3.0 + 0.4 + D['mo1'] + 1.2, 'paris', p_janela)

    # 6 · APRESENTAÇÃO NO PSG — flash branco (CH-T04), coletiva, cheque, OTS dos repórteres (CH-C10)
    def p_colet(t, T, P):
        fr = fundo('colet')
        busto(fr, 'ney', 'psg', 960, 920, 1.25, T, estado=('expr', 4) if t > 0.6 else ('boca', 'SORRI'))
        frente(fr, 'colet_fg')
        flashes_foto(fr, T, 1.4)
        tarja(fr, 'NEYMAR JR', 'Paris', t - 0.8)
        return camera(fr, 1.0 + 0.05 * inout(t / P['dur']), 960, 600)
    plano('coletiva', 3.0, 'colet', p_colet, entrada='flash')
    som('flash', 0.0); som('fotos', 0.1)
    diz('c1', 0.3)
    def p_cheque(t, T, P):
        fr = fundo('cheque'); flashes_foto(fr, T, 0.6)
        return camera(fr, 1.0 + 0.08 * inout(t / P['dur']), 1100, 560)
    plano('cheque', 0.3 + D['c1'] + 0.35, 'colet', p_cheque)
    som('fotos', 0.2)
    diz('re1', 0.2)
    def p_ots(t, T, P):
        fr = fundo('colet', blur=3)
        busto(fr, 'ney', 'psg', 960, 920, 1.25, T, estado=('boca', 'SORRI'))
        frente(fr, 'colet_fg', blur=3)
        d = ImageDraw.Draw(fr)                                                 # nucas dos repórteres desfocadas
        lay = Image.new('RGBA', fr.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for x, c in ((260, (40, 30, 30)), (700, (90, 60, 40)), (1500, (30, 24, 24)), (1800, (60, 40, 30))):
            dl.ellipse([x - 170, 760, x + 170, 1160], fill=c + (255,)); dl.rectangle([x - 260, 1000, x + 260, 1100], fill=(50, 56, 80, 255))
        dl.line([(1240, 1080), (1120, 820)], fill=(30, 30, 30, 255), width=22); dl.ellipse([1080, 760, 1170, 850], fill=(40, 40, 46, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(14)); fr.paste(lay, (0, 0), lay)
        return camera(fr, 1.0)
    plano('ots', 0.2 + D['re1'] + 0.3, 'colet', p_ots)
    diz('n9', 0.2)
    def p_ney_n9(t, T, P):
        fr = fundo('colet', blur=8)
        busto(fr, 'ney', 'psg', 1180, 1140, 2.3, T)
        flashes_foto(fr, T, 0.5)
        return camera(fr, 1.0 + 0.04 * inout(t / P['dur']), 1150, 520)
    plano('ney_n9', 0.2 + D['n9'] + 0.4, 'colet', p_ney_n9)
    som('fotos', 0.5)
    diz('m10', 0.6)
    def p_cel3(t, T, P):
        fr = fundo('cel3'); return camera(fr, 1.0 + 0.06 * inout(t / P['dur']), 960, 500, dy=3 * math.sin(t * 3))
    plano('cel3', 0.6 + D['m10'] + 0.4, 'colet', p_cel3)
    som('plim', 0.2)
    def p_final(t, T, P):                                                    # botão: reação parada + crash zoom
        fr = fundo('colet', blur=8)
        busto(fr, 'ney', 'psg', 1180, 1140, 2.3, T, estado=('expr', 3), mexe=0.2)
        return camera(fr, 1.0 + 0.3 * eout(seg(t, 0.1, 0.35)), 1180, 420)
    plano('final', 2.0, 'colet', p_final)
    som('zoom', 0.1)
    def p_logo(t, T, P):
        fr = C.logo(t); return flash(fr, 1 - seg(t, 0, 0.35))
    plano('logo', 4.0, 'logo', p_logo)
    som('logo', 0.0)
monta()
DUR = T0[0]

# ------------------------------------------------------------------ quadro
def quadro(fi):
    T = fi / FPS
    P = next(p for p in PLANOS if p['ini'] <= T < p['ini'] + p['dur'] - 1e-9) if T < DUR else PLANOS[-1]
    t = T - P['ini']
    fr = P['fn'](t, T, P)
    if P['nome'] not in ('logo',): fr = fr.filter(ImageFilter.UnsharpMask(radius=1.0, percent=35, threshold=2))
    fr = gradua(fr, P['grade'])
    ent, sai = P.get('entrada'), P.get('saida')
    if ent == 'radial': fr = zoom_radial(fr, 1 - seg(t, 0, 0.2))
    if ent == 'chicote': fr = chicote(fr, 1 - seg(t, 0, 0.17), -1)
    if ent == 'flash': fr = flash(fr, 1 - seg(t, 0, 0.3))
    nxt = PLANOS[PLANOS.index(P) + 1] if P is not PLANOS[-1] else None
    if nxt:
        rest = P['dur'] - t
        if nxt.get('entrada') == 'radial': fr = zoom_radial(fr, 1 - seg(rest, 0, 0.2))
        if nxt.get('entrada') == 'chicote': fr = chicote(fr, 1 - seg(rest, 0, 0.13), -1)
        if nxt.get('entrada') == 'flash': fr = flash(fr, 1 - seg(rest, 0, 0.1))
    return fr

def trabalho(fi):
    quadro(fi).save(os.path.join(SAIDA, f'{fi:05d}.png'), compress_level=1)

# ------------------------------------------------------------------ som: falas + trilha + efeitos
def audio():
    SR = 48000; n = int(DUR * SR) + SR; mix = np.zeros(n)
    def le(p):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    voz = np.zeros(n)
    for f in FALANDO:
        a = le(os.path.join(AUD, f.cod + '.mp3')); i = int(f.t0 * SR); voz[i:i + len(a)] += a[:n - i]
    mix += voz
    rng = np.random.default_rng(1)
    def env(m, a, d): tt = np.arange(m) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt * d)
    def ruido(m): return rng.standard_normal(m)
    def tom(f, m): return np.sin(2 * np.pi * f * np.arange(m) / SR)
    def filtro(x, k): return np.convolve(x, np.ones(k) / k, 'same')
    for tipo, q in SFX:
        i = int(max(0, q) * SR)
        if tipo == 'whoosh':
            m = int(0.35 * SR); x = filtro(ruido(m), 12) * np.sin(np.linspace(0, np.pi, m)) * 0.35
        elif tipo == 'zoom':
            m = int(0.25 * SR); x = filtro(ruido(m), 6) * np.linspace(1, 0, m) * 0.25
        elif tipo == 'chute':
            m = int(0.12 * SR); x = filtro(ruido(m), 30) * env(m, 0.002, 30) * 0.8
        elif tipo == 'lata':
            m = int(0.4 * SR); x = (tom(1800, m) + tom(2650, m) * 0.6) * env(m, 0.001, 12) * 0.22
        elif tipo == 'passo':
            m = int(0.1 * SR); x = filtro(ruido(m), 40) * env(m, 0.002, 40) * 0.5
        elif tipo == 'plim':
            m = int(0.5 * SR); x = (tom(1320, m) * env(m, 0.002, 8) + tom(1760, m) * np.r_[np.zeros(int(0.09 * SR)), env(m - int(0.09 * SR), 0.002, 8)]) * 0.18
        elif tipo == 'gameover':
            m = int(1.0 * SR); tt = np.arange(m) / SR; f = 440 * 2 ** (-np.floor(tt / 0.2) / 3)
            x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.07 * np.exp(-tt * 1.5)
        elif tipo in ('apito', 'apito_curto'):
            m = int((0.7 if tipo == 'apito' else 0.35) * SR); tt = np.arange(m) / SR
            x = np.sin(2 * np.pi * (2900 + 120 * np.sign(np.sin(2 * np.pi * 28 * tt))) * tt) * env(m, 0.01, 2) * 0.16
        elif tipo == 'pano':
            m = int(0.3 * SR); x = filtro(ruido(m), 20) * env(m, 0.02, 12) * 0.4
        elif tipo == 'carrinho':
            m = int(0.55 * SR); x = filtro(ruido(m), 4) * np.linspace(0.2, 1, m) * 0.25
        elif tipo == 'pancada':
            m = int(0.3 * SR); x = (filtro(ruido(m), 60) * 1.4 + tom(70, m)) * env(m, 0.002, 14) * 0.7
        elif tipo == 'quebra':
            m = int(0.35 * SR); x = (filtro(ruido(m), 3) * 0.8 + filtro(ruido(m), 50)) * env(m, 0.001, 16) * 0.6
        elif tipo == 'motor':
            m = int(2.9 * SR); tt = np.arange(m) / SR; x = filtro(ruido(m), 120) * 0.5 * np.minimum(1, tt * 3) * np.minimum(1, (2.9 - tt) * 3)
        elif tipo == 'flash':
            m = int(0.3 * SR); x = filtro(ruido(m), 2) * env(m, 0.001, 25) * 0.35
        elif tipo == 'fotos':
            x = np.zeros(int(2.4 * SR))
            for k in range(9):
                j = int(rng.uniform(0, 2.2) * SR); mm = int(0.06 * SR); x[j:j + mm] += filtro(ruido(mm), 2) * env(mm, 0.001, 60) * 0.3
        elif tipo == 'torcida':
            m = int(10 * SR); tt = np.arange(m) / SR
            x = filtro(ruido(m), 40) * 0.35 * (0.6 + 0.4 * np.sin(tt * 0.7)) * np.minimum(1, tt) * np.clip((10 - tt) / 2, 0, 1)
        elif tipo == 'logo':
            m = int(2.5 * SR); x = sum(tom(f, m) for f in (523, 659, 784, 1047)) * env(m, 0.01, 1.4) * 0.05
        else: continue
        mix[i:i + len(x)] += x[:n - i]
    # trilha leve de comédia (pizzicato, -24 dB), abaixa sob as falas
    bpm = 116; beat = 60 / bpm; mus = np.zeros(n)
    prog = [(53, [65, 69, 72]), (50, [62, 65, 69]), (46, [58, 62, 65]), (48, [60, 64, 67])]
    def nota(m_, d, amp, dec):
        k = int(d * SR); tt = np.arange(k) / SR; f = 440 * 2 ** ((m_ - 69) / 12)
        return amp * np.exp(-tt * dec) * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
    b = int(10 / beat)
    while b * beat < DUR - 4:
        root, ch = prog[(b // 4) % 4]; i = int(b * beat * SR)
        s_ = nota(root - 12 if b % 2 == 0 else root, beat, 0.5, 5); mus[i:i + len(s_)] += s_[:n - i]
        for k, m_ in enumerate(ch if b % 2 else ch[::-1]):
            j = int((b * beat + k * beat / 3) * SR)
            if j < n: s2 = nota(m_, beat / 2, 0.22, 14); mus[j:j + len(s2)] += s2[:n - j]
        b += 1
    mus *= 10 ** (-22 / 20) / max(1e-6, np.abs(mus).max())
    lvl = filtro(np.abs(voz), 4800); duck = 1 - 0.45 * np.clip(lvl / 0.05, 0, 1)
    mix += mus * duck
    mix = mix[:int(DUR * SR)]; mix *= 0.89 / max(1e-6, np.abs(mix).max())
    w = wave.open(os.path.join(AUD, 'mix.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    N = int(round(DUR * FPS))
    print('planos', len(PLANOS), 'duração', round(DUR, 2), 's', 'quadros', N)
    json.dump([{'plano': p['nome'], 'inicio': round(p['ini'], 3), 'dur': round(p['dur'], 3)} for p in PLANOS],
              open(os.path.join(AUD, 'linha_do_tempo.json'), 'w'), ensure_ascii=False, indent=1)
    prepara_fundos()
    if len(sys.argv) > 1:
        alvo = [int(p['ini'] * FPS + p['dur'] * FPS * 0.6) for p in PLANOS] if sys.argv[1] == 'planos' else range(0, N, int(sys.argv[1]))
        with Pool(4) as p: p.map(trabalho, list(alvo))
        print('amostras', len(list(alvo))); raise SystemExit
    audio()
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(trabalho, range(N), chunksize=6)):
            if k % 200 == 0: print(k, '/', N, flush=True)
