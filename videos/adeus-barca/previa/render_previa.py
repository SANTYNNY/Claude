"""Prévia de "Adeus, Barça" (P31-P34 CT · P39-P43 Paris · P46-P49 botão). 16:9, 24 fps.
Códigos da biblioteca cerebro-futebol-2d citados em cada plano (EX, GE, MV, CA, FX, TR, GR) e curvas V01-V17.
Corpo dos personagens: rig leve sobre o recorte 2D (cabeça gira no pescoço, respiração, inclinação do tronco,
mandíbula abre pelo envelope da voz, braço/parte desloca por região, squash na troca de pose).
Uso: python3 render_previa.py <saida.mp4> [t:arquivo.jpg ...]   (t:arquivo grava só aquele quadro)
"""
import sys, os, math, wave, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '../../../cerebro-futebol-2d/7-producao/ferramentas'))
from curvas import f as cf, anim
import sons as S

IMG = os.path.join(AQUI, '..', 'imagens')
VOZ = os.path.join(AQUI, 'vozes')
W, H, FPS, SR = 1920, 1080, 24, 48000
C = np.array([W / 2, H / 2])
CONT = (25, 24, 35)                    # contorno quase preto (BGR)
BO_INT, LINGUA, DENTE = (31, 31, 90), (138, 138, 229), (239, 246, 248)
F_BOLD = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
F_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'


def ease(code, t, t0, t1):
    return cf(code, (t - t0) / (t1 - t0))


def sstep(e0, e1, x):
    u = np.clip((x - e0) / (e1 - e0), 0, 1)
    return u * u * (3 - 2 * u)


# =============================================================== fundos
def ler(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    assert im is not None, p
    return im


FUNDO = {k: ler(f'{IMG}/fundos/{k}.jpg') for k in ['FU-12', 'FU-14', 'FU-15', 'FU-16', 'FU-17', 'FU-18', 'FU-20']}


def mapa_fundo(img):
    hb, wb = img.shape[:2]
    sb = max(W / wb, H / hb)
    return sb, (W - wb * sb) / 2, (H - hb * sb) / 2


def desenha_fundo(img, cam, prof=0.85):
    """Camera: foco f (cena) e zoom z. Fundo com profundidade < 1 = paralaxe (mexe menos que o personagem)."""
    z, fx, fy = cam
    zb = 1 + (z - 1) * prof
    fxb, fyb = C[0] + (fx - C[0]) * prof, C[1] + (fy - C[1]) * prof
    sb, ox, oy = mapa_fundo(img)
    M = np.float32([[sb * zb, 0, (ox - fxb) * zb + W / 2], [0, sb * zb, (oy - fyb) * zb + H / 2]])
    fl = cv2.INTER_CUBIC if sb * zb > 1.2 else cv2.INTER_LINEAR
    return cv2.warpAffine(img, M, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE).astype(np.float32), M


def chave_verde(img):
    f = img.astype(int)
    return ((f[:, :, 1] > 140) & (f[:, :, 1] > f[:, :, 2] + 60) & (f[:, :, 1] > f[:, :, 0] + 60)).astype(np.uint8)


def chave_azul(img):
    f = img.astype(int)
    return ((f[:, :, 0] > 170) & (f[:, :, 0] > f[:, :, 2] + 90) & (f[:, :, 0] > f[:, :, 1] + 60)).astype(np.uint8)


def texto_img(linhas, w, h, fundo, cores, tams, fonte=F_XB, alinhar='c'):
    im = Image.new('RGB', (w, h), fundo)
    d = ImageDraw.Draw(im)
    y = 0
    tot = sum(int(t * 1.15) for t in tams)
    y = (h - tot) // 2
    for ln, cor, tm in zip(linhas, cores, tams):
        ft = ImageFont.truetype(fonte, tm)
        bw = d.textbbox((0, 0), ln, font=ft)[2]
        d.text(((w - bw) // 2 if alinhar == 'c' else 20, y), ln, fill=cor, font=ft)
        y += int(tm * 1.15)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


# FU-17: telão azul recebe o rosto do Ney (recorte da pose N21) com "10"
def prepara_telao():
    bg = FUNDO['FU-17'].copy()
    m = chave_azul(bg)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)      # só o telão (a fumaça azul fica de fora)
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    tw, th = x1 - x0 + 1, y1 - y0 + 1
    tela = np.zeros((th, tw, 3), np.uint8)
    tela[:] = (90, 30, 14)
    g = np.linspace(0, 1, th)[:, None, None]
    tela = (tela * (1 - g * .5) + np.array([40, 20, 120]) * g * .5).astype(np.uint8)
    rosto = ler(f'{IMG}/poses/PO-N21.png')[:250, 20:280]
    s = th * 0.95 / rosto.shape[0]
    rosto = cv2.resize(rosto, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    rx = int(tw * 0.12)
    a = rosto[:, :, 3:] / 255.
    reg = tela[th - rosto.shape[0]:, rx:rx + rosto.shape[1]]
    reg[:] = (rosto[:, :, :3] * a + reg * (1 - a)).astype(np.uint8)
    txt = texto_img(['10'], int(tw * 0.4), th, (0, 0, 0), [(255, 214, 120)], [int(th * 0.62)])
    msk = txt.max(2) > 30
    reg2 = tela[:, int(tw * 0.55):int(tw * 0.55) + txt.shape[1]]
    reg2[msk[:, :reg2.shape[1]]] = (120, 214, 255)
    tela[::3] = (tela[::3] * 0.85).astype(np.uint8)   # linhas do telão
    mm = cv2.GaussianBlur(m[y0:y1 + 1, x0:x1 + 1].astype(np.float32), (3, 3), 0)[:, :, None]
    bg[y0:y1 + 1, x0:x1 + 1] = (tela * mm + bg[y0:y1 + 1, x0:x1 + 1] * (1 - mm)).astype(np.uint8)
    return bg


FUNDO['FU-17T'] = prepara_telao()
JANELA = chave_verde(FUNDO['FU-14'])
JANELA_F = cv2.GaussianBlur(cv2.dilate(JANELA, np.ones((3, 3), np.uint8)).astype(np.float32), (5, 5), 0)[:, :, None]
# Paris enquadrada na janela: faixa dos prédios e da Torre (10%-75% da altura) cobre a área verde
_jy = np.where(JANELA.max(1) > 0)[0]
_sb15 = (_jy.max() - _jy.min()) / (0.62 * FUNDO['FU-15'].shape[0])
PARIS = cv2.resize(FUNDO['FU-15'], None, fx=_sb15, fy=_sb15, interpolation=cv2.INTER_AREA)
_top = int(_jy.min() - 0.08 * PARIS.shape[0])
_ph = FUNDO['FU-14'].shape[0]
_can = np.zeros((_ph, PARIS.shape[1], 3), np.uint8)
_y0 = max(0, _top); _can[_y0:_y0 + PARIS.shape[0] - (_y0 - _top)] = PARIS[_y0 - _top:_y0 - _top + _ph - _y0]
if _top > 0: _can[:_top] = PARIS[0]
PARIS2 = np.hstack([_can, cv2.flip(_can, 1), _can, cv2.flip(_can, 1)])


def fundo_carro(t):
    """Paris passa atrás do vidro (fundo que passa: V12 permitido só aqui) + reflexo no vidro."""
    bg = FUNDO['FU-14'].astype(np.float32)
    hb, wb = bg.shape[:2]
    off = int(40 + t * 95) % (PARIS2.shape[1] - wb)
    p = PARIS2[:hb, off:off + wb].astype(np.float32)
    p = cv2.blur(p, (9, 1))                                  # borrão de movimento
    p = p * np.array([1.0, 0.97, 1.03]) * 0.92 + 8           # vidro levemente azulado
    xs = np.arange(wb)[None, :, None]
    refl = np.clip(1 - np.abs(((xs - (t * 160) % (wb * 1.6)) / 90.0)), 0, 1) * 40  # brilho passando no vidro
    p = p + refl
    return (p * JANELA_F + bg * (1 - JANELA_F))


# FU-18: tampa da mesa (fica na frente dos personagens)
FU18_SB, FU18_OX, FU18_OY = mapa_fundo(FUNDO['FU-18'])


# =============================================================== personagens
POSES = {
    # nome: pescoço y, boca (x, y, largura), linha da mesa (para sentados) — em px do recorte
    'LE01': dict(pesc=232, boca=None),
    'LE02': dict(pesc=228, boca=(265, 178, 40)),
    'LE03': dict(pesc=232, boca=(128, 187, 38)),
    'LE04': dict(pesc=236, boca=(228, 188, 36)),
    'LE05': dict(pesc=232, boca=(134, 183, 40)),
    'LE06': dict(pesc=238, boca=(163, 191, 40)),
    'N13': dict(pesc=178, boca=(180, 157, 30)),
    'N15': dict(pesc=150, boca=(103, 135, 20)),
    'N18': dict(pesc=230, boca=(222, 186, 34), mesa=405),
    'N19': dict(pesc=168, boca=(189, 133, 32)),
    'N20': dict(pesc=178, boca=(263, 147, 36)),
    'N21': dict(pesc=228, boca=(144, 186, 40), mesa=377),
    'N22': dict(pesc=242, boca=(130, 190, 40)),
    'N23': dict(pesc=222, boca=None),
    'N24': dict(pesc=232, boca=(156, 197, 50)),
    'PRES01': dict(pesc=368, boca=(341, 297, 70), mesa=793),
    'PRES02': dict(pesc=372, boca=(497, 294, 75), mesa=795),
}
PAD = 70
SPR = {}
for k in POSES:
    im = ler(f'{IMG}/poses/PO-{k}.png')
    im = cv2.copyMakeBorder(im, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    SPR[k] = im


def tela_celular():
    """LE04: a tela verde do celular recebe a manchete."""
    im = SPR['LE04']
    m = chave_verde(im[:, :, :3]) & (im[:, :, 3] > 200)
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    w, h = x1 - x0 + 1, y1 - y0 + 1
    big = texto_img(['URGENTE', 'NEY', 'NO PSG:', 'ACERTADO'], w * 6, h * 6, (250, 250, 250),
                    [(220, 30, 40), (20, 20, 30), (20, 20, 30), (200, 40, 40)], [w * 6 // 6, w * 6 // 4, w * 6 // 6, w * 6 // 6])
    big = cv2.cvtColor(big, cv2.COLOR_BGR2RGB)
    big = cv2.cvtColor(big, cv2.COLOR_RGB2BGR)
    tel = cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA)
    mm = m[y0:y1 + 1, x0:x1 + 1].astype(bool)
    im[y0:y1 + 1, x0:x1 + 1, :3][mm] = tel[mm]
    POSES['LE04']['tela'] = ((x0 + x1) / 2 - PAD, (y0 + y1) / 2 - PAD)


tela_celular()


def cheque_pres():
    """PRES02: o papel em branco vira um cheque de 222 milhões (quad do papel na folha)."""
    im = SPR['PRES02']
    q = np.float32([[149, 882], [299, 897], [154, 1042], [1, 990]]) + PAD
    txt = texto_img(['PAGUE-SE', '€ 222.000.000,00', 'PSG ~~~~~'], 600, 300, (236, 246, 236),
                    [(60, 90, 60), (20, 60, 20), (90, 90, 90)], [46, 74, 40], fonte=F_BOLD)
    cv2.rectangle(txt, (6, 6), (594, 294), (70, 110, 70), 6)
    src = np.float32([[0, 0], [600, 0], [600, 300], [0, 300]])
    Mq = cv2.getPerspectiveTransform(src, q)
    war = cv2.warpPerspective(txt, Mq, (im.shape[1], im.shape[0]))
    mw = cv2.warpPerspective(np.full((300, 600), 255, np.uint8), Mq, (im.shape[1], im.shape[0]))
    mw = cv2.erode(mw, np.ones((5, 5), np.uint8))
    sel = mw > 128
    im[:, :, :3][sel] = war[sel]


cheque_pres()

# âncora padrão: centro dos pés (base do recorte)
for k, im in SPR.items():
    a = im[:, :, 3]
    ys = np.where(a.max(1) > 0)[0]
    base = ys.max()
    faixa = a[max(0, base - 40):base + 1]
    xs = np.where(faixa.max(0) > 0)[0]
    POSES[k]['pe'] = ((xs.min() + xs.max()) / 2 - PAD, base - PAD)
    POSES[k]['h'] = base - ys.min()

_GRADE = {}


def grade(h, w):
    if (h, w) not in _GRADE:
        _GRADE[(h, w)] = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return _GRADE[(h, w)]


def rig(nome, cabeca=0.0, aceno=(0.0, 0.0), resp=0.0, incl=0.0, squash=1.0, mand=0.0, partes=()):
    """Deforma o recorte (corpo controlável).
    cabeca: giro em graus no pescoço · aceno: deslocamento da cabeça (px) · resp: respiração (escala do tronco)
    incl: inclinação do corpo em graus (pivô nos pés) · squash: achata/estica (troca de pose, impacto)
    mand: abertura da mandíbula 0..1 (lip-sync) · partes: [(x0,y0,x1,y1,dx,dy)] desloca uma região (braço, mão)."""
    P = POSES[nome]
    im = SPR[nome]
    h, w = im.shape[:2]
    X, Y = grade(h, w)
    px, py = P['pe'][0] + PAD, P['pe'][1] + PAD
    # 1) corpo inteiro: inclinação + squash (inverso)
    sy = squash * (1 + resp)
    sx = 1 / math.sqrt(squash)
    yr = (py - Y) / max(P['h'], 1)
    ang = math.radians(incl)
    x1 = px + (X - px) / sx + np.sin(ang * yr) * (py - Y) * 0.0 + ang * (py - Y) * yr * 0.9
    y1 = py + (Y - py) / sy
    # 2) cabeça (acima do pescoço), giro e aceno
    ny = P['pesc'] + PAD
    nx = (P['boca'][0] + PAD) if P['boca'] else px
    wgt = sstep(ny + 22, ny - 22, y1)
    th = math.radians(cabeca) * wgt
    dx, dy = x1 - nx - aceno[0] * wgt, y1 - ny - aceno[1] * wgt
    c, s = np.cos(th), np.sin(th)
    x2 = nx + c * dx + s * dy
    y2 = ny - s * dx + c * dy
    # 3) partes (braço/mão): deslocamento por região com borda suave
    for (a0, b0, a1, b1, ddx, ddy) in partes:
        r = sstep(a0 + PAD - 30, a0 + PAD + 10, x2) * sstep(a1 + PAD + 30, a1 + PAD - 10, x2) * \
            sstep(b0 + PAD - 30, b0 + PAD + 10, y2) * sstep(b1 + PAD + 30, b1 + PAD - 10, y2)
        x2 = x2 - ddx * r
        y2 = y2 - ddy * r
    # 4) mandíbula: a parte de baixo da boca desce e abre a boca (preserva barba e queixo)
    gap = None
    if P['boca'] and mand > 0.02:
        mx, my, mw = P['boca'][0] + PAD, P['boca'][1] + PAD, P['boca'][2]
        d = mand * mw * 0.38
        Hq = mw * 1.25
        wx = np.clip(1 - ((x2 - mx) / (mw * 0.75)) ** 2, 0, 1) ** 0.6
        dd = d * wx
        rel = y2 - my
        dentro = (rel >= 0) & (rel < Hq)
        gap = dentro & (rel < dd) & (wx > 0.05)
        ysrc = my + (rel - dd) * Hq / np.maximum(Hq - dd, 1)
        y2 = np.where(dentro & ~gap, ysrc, y2)
        y2 = np.where(gap, my - 1, y2)
    out = cv2.remap(im, x2.astype(np.float32), y2.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    if gap is not None and gap.any():
        g8 = gap.astype(np.uint8)
        ys, xs = np.where(g8)
        y0, y1b, x0, x1b = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        reg = out[y0:y1b, x0:x1b]
        gg = g8[y0:y1b, x0:x1b].astype(bool)
        boca = np.zeros_like(reg[:, :, :3]); boca[:] = BO_INT
        hh = y1b - y0
        lin = np.zeros_like(gg); lin[int(hh * 0.62):] = True
        boca[lin] = LINGUA
        if hh > 6:
            boca[:max(2, int(hh * 0.22))] = DENTE
        reg[:, :, :3][gg] = boca[gg]
        reg[:, :, 3][gg] = 255
        cont = cv2.morphologyEx(g8[y0:y1b, x0:x1b], cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).astype(bool)
        reg[:, :, :3][cont] = CONT
    return out


# =============================================================== composição de sprite
def cena_para_tela(p, cam):
    z, fx, fy = cam
    return ((p[0] - fx) * z + W / 2, (p[1] - fy) * z + H / 2)


def ponto_cena(nome, local, X, Y, s, ancora=None):
    ax, ay = ancora if ancora else POSES[nome]['pe']
    return (X + (local[0] - ax) * s, Y + (local[1] - ay) * s)


def cola(frame, spr, nome, X, Y, s, cam, ancora=None, luz=None, k_luz=0.0, sombra=0.35, sdx=18, sdy=10,
         alfa=1.0, contraluz=False, nitidez=True):
    """Põe o recorte deformado na tela. Sombra projetada no cenário + tinta da luz da cena."""
    z, fx, fy = cam
    ax, ay = ancora if ancora else POSES[nome]['pe']
    ax, ay = ax + PAD, ay + PAD
    A = s * z
    tx = (X - ax * s - fx) * z + W / 2
    ty = (Y - ay * s - fy) * z + H / 2
    h, w = spr.shape[:2]
    x0, y0 = max(0, int(tx) - 2), max(0, int(ty) - 2)
    x1, y1 = min(W, int(tx + w * A) + 3), min(H, int(ty + h * A) + 3)
    if x1 <= x0 or y1 <= y0:
        return
    M = np.float32([[A, 0, tx - x0], [0, A, ty - y0]])
    fl = cv2.INTER_CUBIC if A > 1.15 else cv2.INTER_AREA if A < 0.8 else cv2.INTER_LINEAR
    roi = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=fl, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    rgb, a = roi[:, :, :3], np.clip(roi[:, :, 3:] / 255., 0, 1) * alfa
    if nitidez and A > 1.3:
        bl = cv2.GaussianBlur(rgb, (0, 0), 1.2)
        rgb = np.clip(rgb * 1.6 - bl * 0.6, 0, 255)
    if luz is not None and k_luz > 0:
        rgb = rgb * (1 - k_luz + k_luz * np.array(luz, np.float32))
    if contraluz:
        borda = np.clip(a[:, :, 0] - cv2.erode(a[:, :, 0], np.ones((int(5 + A * 3),) * 2, np.uint8)), 0, 1)[:, :, None]
        rgb = rgb * 0.38 + borda * np.array([200, 235, 255]) * 1.1
    # sombra projetada (deslocada e borrada) sobre o cenário
    if sombra > 0:
        sh = a[:, :, 0]
        kk = int(9 + A * 10) | 1
        sh = cv2.GaussianBlur(sh, (kk, kk), 0)
        Ms = np.float32([[1, 0, sdx * z], [0, 1, sdy * z]])
        sh = cv2.warpAffine(sh, Ms, (sh.shape[1], sh.shape[0]))[:, :, None]
        frame[y0:y1, x0:x1] *= (1 - sombra * sh)
    reg = frame[y0:y1, x0:x1]
    reg[:] = rgb * a + reg * (1 - a)


# =============================================================== vozes e lip-sync
def ler_wav(p):
    with wave.open(p) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1, p
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


FALAS = [  # id, início (s), quem
    ('lu1', 1.80, 'LU'), ('lu2', 3.95, 'LU'), ('ne1', 5.75, 'NE'), ('lu3', 8.40, 'LU'),
    ('ne2', 15.00, 'NE_OFF'), ('lu4', 17.00, 'LU'), ('ne3', 21.00, 'NE'), ('na1', 30.40, 'NA'),
    ('pr1', 35.70, 'PR'), ('jo1', 39.40, 'JO'), ('ne4', 41.60, 'NE'), ('na2', 47.80, 'NA'),
    ('ne0', 50.60, 'NE_HUM'), ('lu5', 53.60, 'LU'), ('lu6', 55.00, 'LU'), ('ne5', 56.30, 'NE'),
]
VOZES = {i: ler_wav(f'{VOZ}/{i}.wav') for i, _, _ in FALAS}
VOZES['co1'] = ler_wav(f'{VOZ}/co1.wav'); VOZES['co2'] = ler_wav(f'{VOZ}/co2.wav')


def envelope(x):
    n = int(len(x) / SR * FPS) + 1
    hop = SR // FPS
    r = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    r = r / (np.percentile(r, 92) + 1e-9)
    q = np.digitize(r, [0.12, 0.4, 0.75]) / 3.0   # 4 níveis de boca
    q[1::2] = q[0::2][:len(q[1::2])]              # boca "em 2s" (segura 2 quadros)
    return q


ENV = {i: envelope(VOZES[i]) for i, _, _ in FALAS}


def boca(quem, t):
    v = 0.0
    for i, t0, q in FALAS:
        if q == quem and t0 <= t < t0 + len(VOZES[i]) / SR:
            k = int((t - t0) * FPS)
            if k < len(ENV[i]):
                v = max(v, ENV[i][k])
    return v


def falando(quem, t, sus=0.25):
    return any(q == quem and t0 - 0.05 <= t < t0 + len(VOZES[i]) / SR + sus for i, t0, q in FALAS)


# =============================================================== movimento vivo
def vivo(t, fase, quem=None, base_cab=0.0, amp=1.0):
    """Respiração (V06, ciclo), balanço de cabeça e inclinação lentos; ao falar, a cabeça acompanha."""
    resp = 0.007 * math.sin(2 * math.pi * t / 3.1 + fase)
    cab = base_cab + 1.3 * amp * math.sin(2 * math.pi * t / 4.3 + fase * 2)
    incl = 0.5 * amp * math.sin(2 * math.pi * t / 5.7 + fase)
    ac = (0.0, 0.0)
    md = 0.0
    if quem:
        md = boca(quem, t)
        if falando(quem, t):
            cab += 2.2 * math.sin(2 * math.pi * t * 1.6 + fase) * amp
            ac = (0.0, -3.0 * md)
    return dict(resp=resp, cabeca=cab, incl=incl, aceno=ac, mand=md)


def troca(t, ts, dur=0.3):
    """Troca de pose V10: squash curto que decai (6-8 quadros)."""
    if ts is None or t < ts or t > ts + dur:
        return 1.0
    u = (t - ts) / dur
    return 1 + 0.07 * S_V10(u) * math.cos(math.pi * u * 2.2)


def S_V10(u):
    return math.exp(-6 * u)


def mao(t, seed=0.0, z=1.0):
    """Balanço de mão da câmera (a câmera nunca fica parada)."""
    return (3.2 * math.sin(2 * math.pi * .21 * t + seed) + 1.6 * math.sin(2 * math.pi * .47 * t + 1 + seed)) / z, \
           (2.4 * math.sin(2 * math.pi * .27 * t + 2 + seed) + 1.2 * math.sin(2 * math.pi * .53 * t + seed)) / z


def tremor(t, t0, dur=0.6, amp=14.0):
    if t < t0 or t > t0 + dur:
        return 0.0, 0.0
    u = (t - t0) / dur
    e = math.exp(-5 * u) * amp
    return e * math.sin(t * 97), e * math.cos(t * 83)


# =============================================================== efeitos visuais
VIN = None


def vinheta(fr, forca=0.35):
    global VIN
    if VIN is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        VIN = np.clip(1 - sstep(0.55, 1.45, r), 0, 1)[:, :, None]
    return fr * (1 - forca + forca * VIN)


def granulado(fr, i, k=4.0):
    rng = np.random.default_rng(i)
    n = rng.standard_normal((H // 2, W // 2, 1)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)[:, :, None]
    return fr + n * k


def bloom(fr, limiar=200, forca=0.55, raio=31):
    b = np.clip(fr - limiar, 0, None)
    b = cv2.GaussianBlur(b, (0, 0), raio)
    return fr + b * forca


def grade_cor(fr, mult=(1, 1, 1), soma=(0, 0, 0), contraste=1.0):
    fr = fr * np.array(mult, np.float32) + np.array(soma, np.float32)
    if contraste != 1.0:
        fr = (fr - 128) * contraste + 128
    return fr


def flash(fr, forca):
    return fr + (255 - fr) * forca


FOGOS = []
_rf = np.random.default_rng(3)
for tt in (24.3, 25.9, 27.4, 30.25, 31.6, 33.2):
    FOGOS.append((tt, _rf.uniform(300, 1650), _rf.uniform(80, 330), [(80, 80, 255), (255, 200, 90), (255, 255, 255), (80, 220, 255)][int(_rf.integers(4))]))


def fogos_vis(fr, t, cam, prof=0.8):
    for (t0, x, y, cor) in FOGOS:
        u = t - t0
        if 0 <= u < 1.4:
            sx, sy = cena_para_tela((C[0] + (x - C[0]) * 1, y), (1 + (cam[0] - 1) * prof, C[0] + (cam[1] - C[0]) * prof, C[1] + (cam[2] - C[1]) * prof))
            r = 160 * cf('V02', min(u / 1.0, 1)) * (1 + (cam[0] - 1) * prof)
            al = max(0, 1 - u / 1.4)
            lay = np.zeros((H, W, 3), np.float32)
            for k in range(36):
                ang = 2 * math.pi * k / 36
                px, py = int(sx + r * math.cos(ang)), int(sy + r * math.sin(ang) + 40 * u * u)
                cv2.circle(lay, (px, py), 4, cor, -1)
                px2, py2 = int(sx + r * 0.8 * math.cos(ang)), int(sy + r * 0.8 * math.sin(ang) + 40 * u * u)
                cv2.line(lay, (px, py), (px2, py2), cor, 2)
            lay = cv2.GaussianBlur(lay, (0, 0), 2) * 1.6 + cv2.GaussianBlur(lay, (0, 0), 14) * 1.2
            fr += lay * al
    return fr


CONF = _rf.uniform(0, 1, (220, 5))


def confete(fr, t, t0):
    u = t - t0
    if u < 0: return fr
    cores = [(60, 60, 230), (230, 120, 40), (255, 255, 255), (60, 200, 255), (200, 60, 200)]
    for k, (a, b, c, d, e) in enumerate(CONF):
        x = (a * W + 60 * math.sin(u * 2 + k)) % W
        y = (-100 + b * 400 + u * (140 + c * 120)) % (H + 100) - 50
        ang = u * (3 + d * 5) + k
        w2, h2 = 9, 4 + 3 * abs(math.sin(ang))
        box = cv2.boxPoints(((x, y), (w2 * 2, h2 * 2), math.degrees(ang)))
        cv2.fillPoly(fr, [box.astype(np.int32)], cores[k % 5])
    return fr


LUZES_EST = _rf.uniform(0, 1, (260, 3))


def flashes_arquibancada(fr, t, cam, i):
    rng = np.random.default_rng(i)
    for k in rng.choice(len(LUZES_EST), 22, replace=False):
        a, b, c = LUZES_EST[k]
        x, y = a * W, 420 + b * 560
        sx, sy = cena_para_tela((x, y), (1 + (cam[0] - 1) * .85, C[0] + (cam[1] - C[0]) * .85, C[1] + (cam[2] - C[1]) * .85))
        if 0 <= sx < W and 0 <= sy < H:
            cv2.circle(fr, (int(sx), int(sy)), 3, (255, 255, 255), -1)
    return fr


def raios(fr, x, y, cor=(200, 230, 255), forca=0.25, t=0.0):
    lay = np.zeros((H // 4, W // 4, 3), np.float32)
    for k in range(9):
        ang = math.radians(-160 + k * 15 + 3 * math.sin(t + k))
        p2 = (int(x / 4 + 900 * math.cos(ang)), int(y / 4 - 900 * math.sin(ang) * -1))
        cv2.line(lay, (int(x / 4), int(y / 4)), p2, cor, 10)
    lay = cv2.GaussianBlur(lay, (0, 0), 9)
    fr += cv2.resize(lay, (W, H)) * forca
    return fr


def texto_tela(fr, linhas, cy, tams, cores, alfa=1.0, sombra=True, fonte=F_XB, esp=1.1, escala=1.0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = cy - sum(int(t * esp * escala) for t in tams) / 2
    for ln, tm, cor in zip(linhas, tams, cores):
        ft = ImageFont.truetype(fonte, max(8, int(tm * escala)))
        bb = d.textbbox((0, 0), ln, font=ft)
        x = (W - (bb[2] - bb[0])) / 2
        if sombra:
            d.text((x + 5, y + 6), ln, font=ft, fill=(0, 0, 0, 170))
        d.text((x, y), ln, font=ft, fill=cor + (255,), stroke_width=int(3 * escala), stroke_fill=(35, 24, 25, 255))
        y += int(tm * esp * escala)
    a = np.array(im).astype(np.float32)
    rgb = a[:, :, 2::-1]
    al = a[:, :, 3:] / 255. * alfa
    return fr * (1 - al) + rgb * al


def placa(fr, t, t0, titulo, sub, dur=3.0):
    """GR01 placa de lugar/tempo: entra V04, sai V05."""
    u = t - t0
    if u < 0 or u > dur: return fr
    x = anim('V04', u, 0, 0.5, -700, 0) if u < 0.5 else anim('V05', u, dur - 0.5, dur, 0, -700) if u > dur - 0.5 else 0
    x0 = int(70 + x); y0 = 860
    ov = fr.copy()
    cv2.rectangle(ov, (x0, y0), (x0 + 620, y0 + 120), (40, 25, 20), -1)
    cv2.rectangle(ov, (x0, y0), (x0 + 12, y0 + 120), (60, 190, 240), -1)
    fr = fr * 0.25 + ov * 0.75
    im = Image.fromarray(np.zeros((H, W, 4), np.uint8))
    d = ImageDraw.Draw(im)
    d.text((x0 + 36, y0 + 14), titulo, font=ImageFont.truetype(F_XB, 52), fill=(240, 214, 140, 255))
    d.text((x0 + 38, y0 + 74), sub, font=ImageFont.truetype(F_BOLD, 30), fill=(235, 235, 235, 255))
    a = np.array(im).astype(np.float32)
    al = a[:, :, 3:] / 255.
    return fr * (1 - al) + a[:, :, 2::-1] * al


# =============================================================== planos
SHOTS = []


def plano(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn)); return fn
    return deco


LUZ_DIA = (1.0, 1.0, 1.02)


# P31 · FU-12 · PO-LE01 apito · CA07 zoom de impacto (V08) · FX07 brilho na careca
@plano(0.0, 1.6)
def p31(t, i):
    z = 1.08 if t < 0.32 else anim('V08', t, 0.32, 0.55, 1.08, 1.9) if t < 0.55 else 1.9 + 0.04 * cf('V02', min((t - .55) / 1, 1))
    fx = 960 if t < 0.32 else anim('V08', t, 0.32, 0.55, 960, 850)
    fy = 560 if t < 0.32 else anim('V08', t, 0.32, 0.55, 560, 400)
    hx, hy = mao(t, 0, z)
    tx, ty = tremor(t, 0.55, 0.5, 10)
    cam = (z, fx + hx + tx / z, fy + hy + ty / z)
    fr, _ = desenha_fundo(FUNDO['FU-12'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 1.5 + 2.5 * (z - 1))                 # profundidade de campo
    v = vivo(t, 0.3)
    v['incl'] += 1.5 * math.sin(min(t / 0.5, 1) * math.pi)                 # sopra o apito: tronco vai pra frente
    spr = rig('LE01', **v)
    cola(fr, spr, 'LE01', 860, 1400, 1150 / POSES['LE01']['h'], cam, sombra=0.22, sdx=30, sdy=6)
    if 0.65 < t < 1.3:                                                      # brilho na careca
        u = (t - 0.65) / 0.65
        p = cena_para_tela(ponto_cena('LE01', (150, 30), 860, 1400, 1150 / POSES['LE01']['h']), cam)
        r = int(30 + 40 * math.sin(math.pi * u))
        cv2.line(fr, (int(p[0] - r), int(p[1])), (int(p[0] + r), int(p[1])), (255, 255, 255), 5)
        cv2.line(fr, (int(p[0]), int(p[1] - r)), (int(p[0]), int(p[1] + r)), (255, 255, 255), 5)
        fr = bloom(fr, 230, 0.8, 9)
    return fr


# P31b/P32a · close no Lucho: PO-LE02 chama com o dedo (GE "vem cá") → PO-LE03 "Sábado... banco"
@plano(1.6, 5.6)
def p31b(t, i):
    z = anim('V02', t, 1.6, 4.0, 1.75, 1.55)
    hx, hy = mao(t, 1, z)
    cam = (z, 900 + hx, 470 + hy)
    fr, _ = desenha_fundo(FUNDO['FU-12'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 3.0)
    nome = 'LE02' if t < 3.7 else 'LE03'
    v = vivo(t, 0.3, 'LU')
    v['squash'] = troca(t, 1.6 if t < 3.7 else 3.7)
    if nome == 'LE02':  # o dedo chama: mão sobe e desce (V06 em ciclo)
        k = math.sin(2 * math.pi * (t - 1.6) * 2.4) if 1.8 < t < 3.5 else 0
        v['partes'] = [(0, 230, 150, 360, 0, -10 * k)]
    else:
        v['cabeca'] += anim('V07', t, 3.7, 4.0, 0, -4)          # olhar de lado (V07)
    spr = rig(nome, **v)
    cola(fr, spr, nome, 900, 1400, 1150 / POSES[nome]['h'], cam, sombra=0.22, sdx=30, sdy=6)
    return fr


# P32 · plano a dois: PO-N13 (EX choque) → PO-N15 "eu sou o Neymar!" · PO-LE03 → PO-LE05 (sorrisinho)
@plano(5.6, 13.2)
def p32(t, i):
    z = anim('V02', t, 5.6, 13.2, 1.06, 1.2)
    hx, hy = mao(t, 2, z)
    tx, ty = tremor(t, 5.6, 0.45, 9)
    cam = (z, 960 + hx + tx, 520 + hy + ty)
    fr, _ = desenha_fundo(FUNDO['FU-12'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 1.6)
    # Ney (esquerda)
    nn = 'N13' if t < 6.8 else 'N15'
    v = vivo(t, 1.1, 'NE')
    v['squash'] = troca(t, 5.6 if t < 6.8 else 6.8) * (1 + 0.05 * math.exp(-8 * max(t - 5.6, 0)))
    if nn == 'N15':
        v['partes'] = [(0, 160, 169, 260, 0, -4 * math.sin(2 * math.pi * (t - 6.8) * 3) if t < 8.0 else 0)]  # bate no peito
    cola(fr, rig(nn, **v), nn, 610, 1390, 1060 / POSES[nn]['h'], cam, sombra=0.2, sdx=26, sdy=6)
    # Lucho (direita)
    ln = 'LE03' if t < 8.2 else 'LE05'
    v = vivo(t, 0.4, 'LU')
    v['squash'] = troca(t, 8.2)
    if 8.4 < t < 8.9: v['cabeca'] += 5 * math.sin(math.pi * (t - 8.4) / 0.5)   # aceno de "por eso"
    cola(fr, rig(ln, **v), ln, 1330, 1390, 1080 / POSES[ln]['h'], cam, sombra=0.2, sdx=26, sdy=6)
    return fr


# P33 · PO-LE04 vira o celular · CA02 push-in na tela (V02) · depois volta ao rosto (V07) · "Tu mamá."
@plano(13.2, 18.6)
def p33(t, i):
    X, Y, s = 960, 1420, 1250 / POSES['LE04']['h']
    tela = ponto_cena('LE04', POSES['LE04']['tela'], X, Y, s)
    rosto = ponto_cena('LE04', (228, 150), X, Y, s)
    if t < 14.9:
        z = anim('V02', t, 13.3, 14.9, 1.3, 2.6); fx = anim('V02', t, 13.3, 14.9, 960, tela[0]); fy = anim('V02', t, 13.3, 14.9, 520, tela[1])
    elif t < 16.1:
        z, fx, fy = 2.6 + 0.05 * (t - 14.9), tela[0], tela[1]
    else:
        z = anim('V07', t, 16.1, 16.8, 2.66, 2.1); fx = anim('V07', t, 16.1, 16.8, tela[0], rosto[0]); fy = anim('V07', t, 16.1, 16.8, tela[1], rosto[1])
    hx, hy = mao(t, 3, z)
    cam = (z, fx + hx, fy + hy)
    fr, _ = desenha_fundo(FUNDO['FU-12'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 4.0)
    v = vivo(t, 0.7, 'LU', amp=0.6)
    v['squash'] = troca(t, 13.2)
    if t > 17.95: v['cabeca'] += anim('V04', t, 17.95, 18.3, 0, 3)            # pausa cômica, cabeça inclina
    cola(fr, rig('LE04', **v), 'LE04', X, Y, s, cam, sombra=0.2, sdx=26, sdy=6)
    return fr


# P39 · FU-14 + FU-15 atrás do vidro · PO-N18 olhando Paris · balanço de carro (V06) · GR01 placa
@plano(18.6, 24.0)
def p39(t, i):
    u = t - 18.6
    z = anim('V02', t, 18.6, 24.0, 1.12, 1.24)
    bump = 3.0 * math.sin(2 * math.pi * u * 1.7) * abs(math.sin(2 * math.pi * u * 0.37))
    hx, hy = mao(t, 4, z)
    cam = (z, 990 + hx, 520 + hy + bump)
    bg = fundo_carro(u).astype(np.uint8)
    fr, _ = desenha_fundo(bg, cam, prof=0.92)
    fr = grade_cor(fr, (0.92, 0.97, 1.06))
    v = vivo(t, 2.0, 'NE', amp=0.6)
    v['aceno'] = (v['aceno'][0], v['aceno'][1] + bump * 0.6)
    if t > 20.4: v['cabeca'] += anim('V07', t, 20.4, 20.8, 0, -3)
    cola(fr, rig('N18', **v), 'N18', 640, 1150, 980 / POSES['N18']['h'], cam, luz=(0.85, 0.95, 1.12), k_luz=0.25, sombra=0.25, sdx=-24, sdy=10)
    # luz do pôr do sol entrando pela janela
    fr = raios(fr, 1650, 120, (120, 190, 255), 0.18, u)
    fr = placa(fr, t, 19.1, 'PARIS', 'agosto de 2017 · 222 milhões depois', 3.4)
    return fr


# P40 · FU-16 Parc à noite · CA06 aéreo descendo (V02) · FX10 luzes, fogos, flashes
@plano(24.0, 28.4)
def p40(t, i):
    z = anim('V02', t, 24.0, 28.4, 1.05, 1.42)
    fy = anim('V02', t, 24.0, 28.4, 430, 600)
    hx, hy = mao(t, 5, z)
    cam = (z, 990 + hx, fy + hy)
    fr, _ = desenha_fundo(FUNDO['FU-16'], cam, prof=1.0)
    fr = flashes_arquibancada(fr, t, cam, i)
    fr = fogos_vis(fr, t, cam, 1.0)
    fr = bloom(fr, 190, 0.6, 25)
    fr = grade_cor(fr, (1.05, 0.98, 0.98), contraste=1.05)
    return fr


# P41 · FU-17 telão com o Ney · PO-N19 entra acenando (MV andar V05) → PO-N20 braços abertos (GE13, V10) · confete
@plano(28.4, 35.2)
def p41(t, i):
    z = anim('V02', t, 28.4, 35.2, 1.18, 1.06)
    hx, hy = mao(t, 6, z)
    tx, ty = tremor(t, 30.2, 0.5, 8)
    cam = (z, 960 + hx + tx, 520 + hy + ty)
    fr, _ = desenha_fundo(FUNDO['FU-17T'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 1.2)
    fr = fogos_vis(fr, t, cam)
    if t < 30.2:
        X = anim('V05', t, 28.4, 30.0, 380, 960)
        passo = abs(math.sin(math.pi * (t - 28.4) * 2.6)) if t < 30.0 else 0
        v = vivo(t, 3.0, 'NE')
        v['aceno'] = (0, 0)
        v['squash'] = 1 + 0.02 * passo
        k = math.sin(2 * math.pi * (t - 28.4) * 2.2)
        v['partes'] = [(0, 0, 120, 200, 6 * k, -4 * abs(k))]                  # tchau: a mão balança
        cola(fr, rig('N19', **v), 'N19', X, 1390 - 18 * passo, 1100 / POSES['N19']['h'], cam, luz=(1.05, 0.95, 1.08), k_luz=0.2, sombra=0.18, sdx=0, sdy=16)
    else:
        v = vivo(t, 3.0, 'NE')
        v['squash'] = troca(t, 30.2, 0.35)
        abre = math.sin(2 * math.pi * (t - 30.2) * 0.5) * 0.5 + 0.5
        v['partes'] = [(0, 50, 150, 200, 0, -8 * abre), (380, 50, 532, 200, 0, -8 * abre)]
        cola(fr, rig('N20', **v), 'N20', 960, 1395, 1110 / POSES['N20']['h'], cam, luz=(1.05, 0.95, 1.08), k_luz=0.2, sombra=0.18, sdx=0, sdy=16)
        fr = confete(fr, t, 30.2)
    fr = bloom(fr, 205, 0.45, 21)
    return fr


# P42-P43 · FU-18 coletiva · PO-N21 + PO-PRES01 → PO-N22 (mão no peito, GE03) + PO-PRES02 empurra o cheque · flashes
MESA_Y = FU18_OY + 0.522 * FUNDO['FU-18'].shape[0] * FU18_SB
FLASHES = sorted(np.random.default_rng(11).uniform(35.3, 47.2, 26))


@plano(35.2, 47.4)
def p42(t, i):
    z = anim('V02', t, 35.2, 47.4, 2.45, 2.75)
    hx, hy = mao(t, 7, z)
    cam = (z, 962 + hx, 468 + hy)
    fr, M = desenha_fundo(FUNDO['FU-18'], cam, prof=0.9)
    fr = cv2.GaussianBlur(fr, (0, 0), 1.3)
    fundo_limpo = fr.copy()
    xN, xP = 840, 1088
    nn = 'N21' if t < 41.5 else 'N22'
    v = vivo(t, 1.7, 'NE', amp=0.8)
    v['squash'] = troca(t, 41.5)
    sN = 0.6
    if nn == 'N21':
        cola(fr, rig(nn, **v), nn, xN, MESA_Y + 4, sN, cam, ancora=(POSES['N21']['boca'][0], POSES['N21']['mesa']), sombra=0.3, sdx=14, sdy=-6)
    else:
        top21 = MESA_Y + 4 - POSES['N21']['mesa'] * sN
        cola(fr, rig(nn, **v), nn, xN, top21 + POSES['N22']['h'] * sN, sN, cam, ancora=(POSES['N22']['boca'][0], POSES['N22']['h']), sombra=0.3, sdx=14, sdy=-6)
    pn = 'PRES01' if t < 43.0 else 'PRES02'
    v = vivo(t, 0.2, 'PR', amp=0.7)
    v['squash'] = troca(t, 43.0)
    sP = 0.37
    if pn == 'PRES02':
        # o cheque aparece em cima da mesa e escorrega pra baixo dela (V05)
        desce = -190 if t < 43.9 else anim('V05', t, 43.9, 45.6, -190, 230)
        v['partes'] = [(-20, 760, 360, 1060, -30 * (desce + 190) / 420, desce)]
        v['cabeca'] += anim('V07', t, 43.1, 43.5, 0, 4)                    # olha pro lado, disfarçando
    cola(fr, rig(pn, **v), pn, xP, MESA_Y + 2, sP, cam, ancora=(POSES[pn]['boca'][0], POSES[pn]['mesa']), sombra=0.3, sdx=14, sdy=-6)
    # tampa da mesa na frente (personagens ficam atrás da toalha)
    ym = int(cena_para_tela((0, MESA_Y + 26), cam)[1])
    ym = max(0, min(H, ym))
    fr[ym:] = fundo_limpo[ym:]
    # flashes dos fotógrafos
    for tf in FLASHES:
        if 0 <= t - tf < 0.12:
            fr = flash(fr, 0.55 * (1 - (t - tf) / 0.12))
    return fr


# P46 · cartela "SEIS ANOS DEPOIS..." · TR05 · letras entram (V04)
@plano(47.4, 50.2)
def p46(t, i):
    fr = np.zeros((H, W, 3), np.float32)
    fr[:] = (30, 18, 14)
    u = t - 47.4
    esc = anim('V04', u, 0, 0.6, 0.6, 1.0) if u < 0.6 else 1.0 + 0.02 * (u - 0.6)
    al = min(1, u / 0.25) * (1 if u < 2.5 else max(0, 1 - (u - 2.5) / 0.3))
    fr = raios(fr, W / 2, H / 2 + 400, (60, 140, 220), 0.25, u)
    fr = texto_tela(fr, ['SEIS ANOS', 'DEPOIS...'], H / 2, [150, 110], [(240, 214, 140), (255, 255, 255)], al, escala=esc)
    return fr


# P47-P48 · FU-20 vestiário PSG · PO-N23 relaxado (cantarola) · porta abre: PO-LE06 em contraluz (V11) · CA07 (V08)
@plano(50.2, 56.2)
def p47(t, i):
    porta_pe = (1690, 958)
    sL = 470 / POSES['LE06']['h']
    cabeca_L = ponto_cena('LE06', (163, 140), porta_pe[0], porta_pe[1], sL)
    if t < 53.2:
        z, fx, fy = anim('V02', t, 50.2, 53.2, 1.15, 1.22), 1010, 600
    elif t < 53.45:
        z = anim('V08', t, 53.2, 53.45, 1.22, 3.0); fx = anim('V08', t, 53.2, 53.45, 1010, cabeca_L[0]); fy = anim('V08', t, 53.2, 53.45, 600, cabeca_L[1])
    else:
        z, fx, fy = 3.0 + 0.04 * (t - 53.45), cabeca_L[0], cabeca_L[1]
    hx, hy = mao(t, 8, z)
    tx, ty = tremor(t, 53.45, 0.5, 12)
    cam = (z, fx + hx + tx / z, fy + hy + ty / z)
    fr, _ = desenha_fundo(FUNDO['FU-20'], cam)
    fr = grade_cor(fr, (1.06, 1.0, 0.94))
    if z > 1.5: fr = cv2.GaussianBlur(fr, (0, 0), 3)
    # porta abrindo: luz forte
    luz_p = 0 if t < 52.2 else min(1, (t - 52.2) / 0.5)
    if luz_p > 0:
        p = cena_para_tela((1700, 690), cam)
        fr = raios(fr, p[0], p[1], (230, 245, 255), 0.35 * luz_p, t)
        fr = bloom(fr, 200, 0.5 * luz_p, 30)
    # Ney relaxado no banco, cabeça no ritmo (V06)
    v = vivo(t, 0.9, None)
    if t < 52.3:
        v['cabeca'] += 3 * math.sin(2 * math.pi * (t - 50.2) * 0.85)
    else:
        v['cabeca'] += anim('V07', t, 52.3, 52.7, 0, -6)
    cola(fr, rig('N23', **v), 'N23', 860, 1010, 0.98, cam, luz=(1.06, 1.0, 0.92), k_luz=0.2, sombra=0.32, sdx=-30, sdy=8)
    # Lucho aparece na porta (V11)
    if t > 52.4:
        al = cf('V02', min((t - 52.4) / 0.6, 1))   # aparece suave (V02)
        v = vivo(t, 0.5, 'LU', amp=0.6)
        cola(fr, rig('LE06', **v), 'LE06', porta_pe[0], porta_pe[1], sL, cam, alfa=al, contraluz=True, sombra=0.0)
    return fr


# P49 · close do Ney em pânico · PO-N24 (EX15) · CA07 (V08) + CA08 tremor · FX09 · TR07 corte p/ preto
@plano(56.2, 58.1)
def p49(t, i):
    X, Y, s = 900, 1180, 1.0
    rosto = ponto_cena('N24', (156, 170), X, Y, s)
    z = anim('V08', t, 56.2, 56.42, 1.6, 3.0) if t < 56.42 else 3.0 + 0.1 * (t - 56.42)
    tx, ty = tremor(t, 56.42, 1.2, 18)
    hx, hy = mao(t, 9, z)
    cam = (z, rosto[0] + hx + tx / z, rosto[1] + hy + ty / z)
    fr, _ = desenha_fundo(FUNDO['FU-20'], cam)
    fr = cv2.GaussianBlur(fr, (0, 0), 6)
    fr = grade_cor(fr, (1.0, 0.85, 1.25)) if t > 56.3 else fr      # FX09 fundo avermelha no pânico
    v = vivo(t, 0.1, 'NE')
    v['squash'] = troca(t, 56.2, 0.35)
    v['cabeca'] += 2.5 * math.sin(t * 40) * math.exp(-2 * max(t - 56.4, 0))
    cola(fr, rig('N24', **v), 'N24', X, Y, s, cam, luz=(1.0, 0.9, 1.15), k_luz=0.2, sombra=0.3, sdx=-20, sdy=10)
    return fr


# Créditos · GR06 · "CONTINUA..."
@plano(58.1, 60.6)
def fim(t, i):
    u = t - 58.1
    fr = np.zeros((H, W, 3), np.float32)
    if u > 0.35:
        esc = anim('V04', u, 0.35, 0.85, 0.7, 1.0) if u < 0.85 else 1.0
        fr = texto_tela(fr, ['ADEUS, BARÇA', 'continua...'], H / 2, [120, 60], [(240, 214, 140), (230, 230, 230)], min(1, (u - .35) / .2), escala=esc)
    return fr


# =============================================================== áudio
DUR = 60.6


def montar_audio():
    n = int(DUR * SR)
    mus = np.zeros(n); amb = np.zeros(n); sfx = np.zeros(n); voz = np.zeros(n)
    S.mix(mus, S.trilha_ct(18.8), 0.0, 0.5)
    S.mix(mus, S.trilha_paris(5.8) * np.r_[np.linspace(0, 1, SR // 2), np.ones(int(5.8 * SR) - SR // 2)], 18.5, 0.55)
    S.mix(mus, S.trilha_estadio(11.4), 23.9, 0.6)
    S.mix(mus, S.trilha_coletiva(12.2), 35.2, 0.45)
    S.mix(mus, S.trilha_vestiario(2.2), 50.2, 0.5)
    # ambiências
    S.mix(amb, S.passaros(18.6), 0, 0.6)
    S.mix(amb, S.motor(5.4), 18.6, 0.55)
    tor = S.torcida(11.3, 1.0)
    tor *= np.r_[np.linspace(0.3, 1, SR), np.ones(len(tor) - SR)]
    S.mix(amb, tor, 24.0, 0.9)
    S.mix(amb, S.apitos_torcida(11.0), 24.0, 0.5)
    S.mix(amb, S.torcida(12.0, 0.25) * 0.25, 35.2, 0.4)            # burburinho da sala
    S.mix(amb, S.lp(S.rosa(8.0), 300) * 0.02, 50.2, 1)               # zumbido do vestiário
    # coro "NEY-MAR!" (camadas da voz com tom e atraso variados)
    for tt in (24.4, 25.7, 27.0, 31.0, 32.3):
        for k in range(14):
            base = VOZES['co1' if k % 2 else 'co2']
            r = S.RNG.uniform(0.86, 1.18)
            idx = np.arange(0, len(base) - 1, r)
            x = np.interp(idx, np.arange(len(base)), base)
            S.mix(amb, S.reverb(x, 0.4, 1.0), tt + S.RNG.uniform(0, 0.09), 0.16)
    # efeitos
    S.mix(sfx, S.apito(0.9), 0.25, 0.5)
    S.mix(sfx, S.impacto(), 0.32, 0.5)
    S.mix(sfx, S.brilho(), 0.65, 0.3)
    S.mix(sfx, S.chicote(0.3), 1.45, 0.25)
    S.mix(sfx, S.orquestra_hit(), 5.6, 0.55)
    S.mix(sfx, S.ding(), 13.3, 0.35)
    S.mix(sfx, S.estocada_comica(), 18.0, 0.5)
    S.mix(sfx, S.chicote(0.5), 18.3, 0.5)
    for tt in (24.3, 25.9, 27.4, 30.25, 31.6, 33.2):
        S.mix(sfx, S.fogos(), tt, 0.5)
    S.mix(sfx, S.orquestra_hit(), 30.2, 0.45)
    for tf in FLASHES:
        S.mix(sfx, S.obturador(), tf, 0.45)
    S.mix(sfx, S.estocada_comica(), 45.95, 0.35)
    S.mix(sfx, S.chicote(0.5), 47.2, 0.4)
    S.mix(sfx, S.rangido(0.8), 52.1, 0.4)
    S.mix(sfx, S.tremolo_tensao(1.1), 52.3, 0.3)
    S.mix(sfx, S.impacto(), 53.2, 0.6)
    S.mix(sfx, S.disco_arranhado(), 56.15, 0.55)
    S.mix(sfx, S.impacto(), 56.2, 0.6)
    S.mix(sfx, S.sting_final(), 58.1, 0.6)
    # vozes
    for idd, t0, q in FALAS:
        S.mix(voz, VOZES[idd], t0, 0.62 if q == 'NE_HUM' else 1.0)
    # duck: música e ambiência baixam quando alguém fala
    e = np.abs(voz)
    e = S.lp(e, 6) * 4
    duck = 1 - 0.55 * np.clip(e / 0.15, 0, 1)
    final = mus * duck + amb * (0.6 + 0.4 * duck) + sfx + voz
    final = np.tanh(final * 1.1) * 0.9
    return final


def gravar_wav(p, x):
    with wave.open(p, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


# =============================================================== render
def quadro(i):
    t = i / FPS
    for t0, t1, fn in SHOTS:
        if t0 <= t < t1:
            fr = fn(t, i).astype(np.float32)
            break
    else:
        fr = np.zeros((H, W, 3), np.float32)
    fr = vinheta(fr, 0.32)
    fr = granulado(fr, i, 3.5)
    return np.clip(fr, 0, 255).astype(np.uint8)


def main():
    saida = sys.argv[1]
    stills = [a for a in sys.argv[2:] if ':' in a]
    if stills:
        for a in stills:
            tt, p = a.split(':', 1)
            cv2.imwrite(p, quadro(int(round(float(tt) * FPS))))
        return
    wav = saida.replace('.mp4', '.wav')
    gravar_wav(wav, montar_audio())
    n = int(DUR * FPS)
    pr = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', saida], stdin=subprocess.PIPE)
    for i in range(n):
        pr.stdin.write(quadro(i).tobytes())
        if i % 120 == 0:
            print(f'{i}/{n}', flush=True)
    pr.stdin.close(); pr.wait()
    os.remove(wav)
    print('ok', saida)


if __name__ == '__main__':
    main()
