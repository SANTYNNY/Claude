"""Vídeo "O que aconteceu com os companheiros do Neymar no Santos?" (Canetando), estilo híbrido aprovado.
Vídeo completo (458 s). Vídeos sem moldura: inteiros sobre o próprio desfoque, com filtro.
Uso:
  python3 video.py recortes <saida.mp4> parte:i:j     (render de um trecho, em quadros)
  python3 video.py recortes <saida.json> eventos       (lista de SFX para o áudio)
  python3 video.py recortes <saida> t1,t2,...          (quadros soltos)
"""
import sys, json, subprocess
import motor_colagem as v2
import motor_hibrido as v3
from motor_colagem import *

DUR = 458.0

# ---------------- memória: cache de clipes pequeno, quadros na resolução original ----------------
_cl = {}
def clip_leve(nome, ini, dur, larg=None):
    key = (nome, ini, dur)
    if key in _cl: return _cl[key]
    if len(_cl) >= 3: _cl.pop(next(iter(_cl)))
    cap = cv2.VideoCapture(os.path.join(SRC, nome + '.mp4'))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC, ini * 1000)
    fr = []
    for _ in range(int(dur * fps) + 3):
        ok, x = cap.read()
        if not ok: break
        fr.append(x)
    cap.release(); _cl[key] = (fr, fps); return _cl[key]

def quadro_de(nome, ini, tl, dur):
    fr, fps = clip_leve(nome, ini, dur)
    return cv2.cvtColor(fr[min(int(max(tl, 0) * fps), len(fr) - 1)], cv2.COLOR_BGR2RGB)

def cobre(q):
    h, w = q.shape[:2]; s = max(W / w, H / h)
    r = cv2.resize(q, (int(round(w * s)), int(round(h * s))), interpolation=cv2.INTER_LINEAR)
    y0 = (r.shape[0] - H) // 2; x0 = (r.shape[1] - W) // 2
    return np.ascontiguousarray(r[y0:y0 + H, x0:x0 + W])

# vinheta de desfoque mais forte para os VÍDEOS (pedido do usuário): bordas desfocadas e um pouco mais escuras
_R = np.sqrt(RAD)
VIN_VID = (np.clip((_R - 0.38) / 0.62, 0, 1) ** 1.4)[..., None].astype(np.float32)
SOMBRA_T = np.array((-7, 2, 9), np.float32); LUZ_Q = np.array((9, 3, -9), np.float32)
def filtro_video(q):
    """Filtro próprio (diferente do original, mas natural): sombras levemente frias, luzes quentes, pouco mais de contraste."""
    x = q.astype(np.float32)
    g = x.mean(2, keepdims=True); x = g + (x - g) * 1.12
    x = (x - 128) * 1.06 + 128
    lum = g / 255.0
    x += SOMBRA_T * np.clip(1 - lum * 2, 0, 1) + LUZ_Q * np.clip(lum * 2 - 1, 0, 1)
    sm = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 5), (W, H))
    x = x * (1 - VIN_VID) + sm * 0.8 * VIN_VID
    return x.clip(0, 255).astype(np.uint8)

FIT = {'V02', 'V04', 'V05', 'V13', 'Rafael_1', 'Rafael_2'}
def inteiro(q):
    """Vídeo inteiro (nada cortado) sobre ele mesmo desfocado: sem moldura, com borda suave."""
    h, w = q.shape[:2]
    bg = cobre(cv2.resize(q, (w // 6, h // 6), interpolation=cv2.INTER_AREA))
    bg = (cv2.GaussianBlur(bg, (0, 0), 7).astype(np.float32) * 0.55)
    lw = int(round(w * H / h)); fg = cv2.resize(q, (lw, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    x0 = (W - lw) // 2
    m = np.ones((1, lw), np.float32); r = 60
    m[0, :r] = np.linspace(0, 1, r); m[0, -r:] = np.linspace(1, 0, r); m = m[..., None]
    bg[:, x0:x0 + lw] = bg[:, x0:x0 + lw] * (1 - m) + fg * m
    return bg.clip(0, 255).astype(np.uint8)
def cheio(nome, ini, tl, dur=3.0, quente=1.0, pbk=0.0):
    q = quadro_de(nome, ini, tl, dur + 0.3)
    q = inteiro(q) if nome in FIT else cobre(q)
    if pbk: q = pb(q, pbk)
    return filtro_video(grade(q, sat=1.15, c=1.04, quente=quente, bloom=0.2, vin=False))

def clip_compat(nome, ini, dur, larg=1280):
    if nome == 'inscreva': return _clip_orig(nome, ini, dur, larg)
    fr, fps = clip_leve(nome, ini, dur)
    return [cv2.cvtColor(x, cv2.COLOR_BGR2RGB) for x in fr], fps
_clip_orig = v2.clip

# ---------------- registro de eventos de som ----------------
EVENTOS = set()
def _instrumenta(nome, kind, extra=None, mods=(v2, v3)):
    orig = getattr(mods[-1], nome) if hasattr(mods[-1], nome) else getattr(mods[0], nome)
    def g(*a, **k):
        EVENTOS.add((kind, round(float(a[2]), 2), extra(a, k) if extra else 0))
        return orig(*a, **k)
    for m in mods:
        if hasattr(m, nome): setattr(m, nome, g)
    globals()[nome] = g
_instrumenta('maquina', 'maquina', lambda a, k: len(a[3]))
_instrumenta('gigante', 'gigante')
_instrumenta('cair', 'cair')
_instrumenta('carimbo', 'carimbo')
_instrumenta('postit', 'postit', lambda a, k: sum(len(l) for l in a[3]))
_instrumenta('tracar', 'caneta', lambda a, k: a[4] if len(a) > 4 else k.get('dur', 0.22))
_instrumenta('circulo', 'caneta', lambda a, k: 0.35)
_instrumenta('contador', 'contador', lambda a, k: a[3] - a[2])
_instrumenta('deslizar', 'papel')
_instrumenta('subir', 'subir', mods=(v3,))
for m in (v2, v3):
    m.clip = clip_compat
v3.cheio = cheio
subir = v3.subir; grande = v3.grande; chroma = v2.chroma

# ---------------- ajudantes ----------------
VERDE = (20, 150, 70)
def tela(): CAM[:] = [0, 0, 1.0]

_3D = {}
def matriz(w, h, s, fx, fy, ox=0, oy=0):
    base = max(W / w, H / h) * s
    cx, cy = fx * w, fy * h
    hw, hh = W / 2 / base, H / 2 / base
    cx = min(max(cx, hw), w - hw); cy = min(max(cy, hh), h - hh)
    return np.float32([[base, 0, W / 2 - cx * base + ox], [0, base, H / 2 - cy * base + oy]])

def foto3d(img, tl, dur, fx, fy, s0, s1):
    """Efeito 2.5D: o fundo (sem a pessoa) anda devagar para um lado e a pessoa recortada cresce e anda para o outro."""
    fundo, frente = _3D[id(img)]
    k = io(tl / max(dur, 0.1)); h, w = img.shape[:2]
    Mb = matriz(w, h, s0 + (s1 - s0) * k * 0.6, fx, fy, 28 - 56 * k, 0)
    bg = cv2.warpAffine(fundo, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    px, py = Mb @ np.float32([fx * w, fy * h, 1])
    z = 1.0 + 0.07 * k; dx = -22 + 44 * k
    A = np.float32([[z, 0, (1 - z) * px + dx], [0, z, (1 - z) * py]])
    Mf = np.vstack([A, [0, 0, 1]]) @ np.vstack([Mb, [0, 0, 1]])
    fg = cv2.warpAffine(frente, Mf[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = fg[..., 3:].astype(np.float32) / 255
    return (bg * (1 - a) + fg[..., :3] * a).astype(np.uint8)

def fcheia(img, tl, dur, fx, fy, s0=1.04, s1=1.14, pbk=0.0, quente=1.0):
    """Foto em tela cheia com zoom lento na direção do rosto (fx, fy); com efeito 3D quando há recorte."""
    tela()
    if id(img) in _3D: f = foto3d(img, tl, dur, fx, fy, s0, s1)
    else: f = cobrir(img, s0 + (s1 - s0) * io(tl / max(dur, 0.1)), fx, fy)
    if pbk: f = pb(f, pbk)
    return grade(f, quente=quente)

def cena(tl, fundo, kf):
    ox, oy, z = caminho(tl, kf); return mesa(fundo, ox, oy, z)

def texto_tela(f, t, t0, txt, y, tam=170, cor=BRANCO, x=W / 2, passo=0.035):
    return gigante(f, t, t0, txt, x, y, tam, cor, passo, mundo=False, sombra=True)

def vid(nome, ini, tl, dur, **k): tela(); return cheio(nome, ini, tl, dur, **k)
def escuro(f, k=0.55): return (f.astype(np.float32) * k).astype(np.uint8)

def seq(t0, t, lista, pbk=0.0):
    """Cortes secos: lista = [(dur, nome, ini), ...]."""
    tela(); tl = t - t0
    for d, nome, ini in lista:
        if tl < d: return cheio(nome, ini, tl, d + 0.2, pbk=pbk)
        tl -= d
    d, nome, ini = lista[-1]; return cheio(nome, ini, d, d + 0.2, pbk=pbk)

def card(nome, ini, tl, dur, larg=1500):
    """Vídeo de terceiro com marca d'água: card de borda branca sobre ele mesmo desfocado (nada é cortado)."""
    tela()
    q = quadro_de(nome, ini, tl, dur + 0.3)
    bg = cobre(cv2.resize(q, (q.shape[1] // 6, q.shape[0] // 6)))
    f = grade((cv2.GaussianBlur(bg, (0, 0), 6).astype(np.float32) * 0.4).astype(np.uint8), bloom=0)
    larg = min(larg, int(q.shape[1] / q.shape[0] * 960))
    hh = int(q.shape[0] * larg / q.shape[1])
    v = grade(cv2.resize(q, (larg, hh), interpolation=cv2.INTER_CUBIC), sat=1.2, c=1.05, bloom=0, vin=False)
    cd = np.zeros((hh + 20, larg + 20, 4), np.uint8); cd[..., :3] = 250; cd[..., 3] = 255; cd[10:10 + hh, 10:10 + larg, :3] = v
    return colar(f, com_sombra(cd, 14, 8, 14, 0.6), W / 2, H / 2, 1.0 + 0.03 * io(tl / max(dur, 0.1)))

_IA = None
def ia(f):
    """Selo fixo de imagem gerada por IA (canto inferior esquerdo)."""
    global _IA
    if _IA is None:
        g = rotulo('IMAGEM GERADA POR IA', 34, F_BEBAS, BRANCO)
        b = np.zeros((g.shape[0] + 14, g.shape[1] + 28, 4), np.uint8); b[..., 3] = 170
        _IA = alpha_over(b, np.pad(g, ((7, 7), (14, 14), (0, 0))))
    return colar(f, _IA, 40 + _IA.shape[1] / 2, H - 50, 1.0)

def alto(nome, h):
    a = ler(os.path.join(IMG, nome)); s = h / a.shape[0]
    return adesivo(cv2.resize(a, (max(1, int(a.shape[1] * s)), h), interpolation=cv2.INTER_AREA))

def fundo_br(tl, dur):
    """Fundo verde da seleção com brilho amarelo no centro (para o Messi de amarelo)."""
    tela()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W * 0.62) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    g = np.clip(1 - d * 1.6, 0, 1)[..., None]
    f = np.array(VERDE, np.float32) * (0.55 + 0.25 * (1 - g)) + np.array((255, 214, 10), np.float32) * g * 0.55
    return f.clip(0, 255).astype(np.uint8)

# ---------------- material ----------------
def _com3d(img, n):
    p = os.path.join(AQUI, 'recortes', '3d', n)
    if os.path.exists(p + '_frente.png'):
        _3D[id(img)] = (rgb(ler(p + '_fundo.jpg')), ler(p + '_frente.png'))
    return img
def ft(n):
    p = f'hd/{n}.jpg' if os.path.exists(os.path.join(IMG, 'hd', n + '.jpg')) else f'fotos/{n}.jpg'
    return _com3d(foto(p), n)
def ai(n): return _com3d(foto(f'ia/{n}.jpg'), n)

# Moldura amarela/preta SÓ em cidade, estádio ou jogo importante (pedido do usuário, 25/12/2026).
# Nomes de jogador e frases descritivas ficam sem moldura.
LEGENDA_OK = {'COPA DO MUNDO', 'BARCELONA', 'BARCELONA, ESPANHA', 'VILA BELMIRO', 'MUNDIAL SUB-20 2005',
              'PEQUIM 2008', 'QUARTAS DE FINAL, 2010', 'MINEIRÃO', 'MARACANÃ', 'MARACANÃ, 2021',
              'RÚSSIA 2018', 'QUARTAS, 2022', 'OITAVAS, 2026'}

def legenda(f, t, t0, txt, sub=None, x=None, y=880):
    """Rótulo caixa amarela + faixa preta, CENTRALIZADO na tela (pedido do usuário); abre do centro para os lados."""
    if t < t0 or txt not in LEGENDA_OK: return f
    EVENTOS.add(('papel', round(t0, 2), 0))
    k = oexpo((t - t0) / 0.25)
    g = rotulo(txt, 70, F_COND, PRETO); h, w = g.shape[:2]
    box = np.zeros((h + 6, w + 30, 4), np.uint8); box[..., :3] = AMAR; box[..., 3] = 255
    box = alpha_over(box, np.pad(g, ((0, 6), (15, 15), (0, 0))))
    bw = box.shape[1]; rev = max(2, int(bw * k)); a0 = (bw - rev) // 2
    colar(f, box[:, a0:a0 + rev], W / 2, y, 1.0)
    if sub:
        k2 = oexpo((t - t0 - 0.15) / 0.25)
        if k2 > 0:
            g2 = rotulo(sub, 40, F_BEBAS, BRANCO); bar = np.zeros((g2.shape[0] + 4, g2.shape[1] + 24, 4), np.uint8); bar[..., 3] = 235
            bar = alpha_over(bar, np.pad(g2, ((0, 4), (12, 12), (0, 0))))
            bb = bar.shape[1]; rv = max(2, int(bb * k2)); b0 = (bb - rv) // 2
            colar(f, bar[:, b0:b0 + rv], W / 2, y + h / 2 + 32, 1.0)
    return f

# logo do canal com ~20% de opacidade (pedido do usuário)
def acabar_logo(f, t, i):
    dx, dy = mao(t, 2.5); f = deslocar(f, dx, dy)
    g = cv2.resize(GRAO[i % 6], (W, H))[..., None]
    f = np.clip(f.astype(np.float32) + g, 0, 255).astype(np.uint8)
    return colar(f, v3.LOGO, W - 135, 78, 1.0, 0, a=0.2)
def rotulo_mundo(f, t, t0, rgba, x, y, ang=0):
    if t < t0: return f
    return por(f, rgba, x, y, 1.0, ang, cl((t - t0) / 0.1))

def cseq(t0, t, lista, larg=1500):
    """Cortes secos em card (vídeos com marca d'água grande de outro canal)."""
    tl = t - t0
    for d, nome, ini in lista:
        if tl < d: return card(nome, ini, tl, d + 0.2, larg)
        tl -= d
    d, nome, ini = lista[-1]; return card(nome, ini, d, d + 0.2, larg)


# ---------------- moldura só em cidade, estádio ou jogo importante ----------------
LEGENDA_OK = {'FINAL DA LIBERTADORES 2011', 'COPA DO MUNDO 2026', 'VILA BELMIRO', 'PACAEMBU'}

import unicodedata, re, functools
PAL = json.load(open(os.path.join(AQUI, 'dados', 'palavras.json')))
def _n(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))
@functools.lru_cache(None)
def Wt(w, apos):
    w = _n(w)
    c = [a for p, a, b in PAL if _n(p) == w and abs(a - apos) < 3.0]
    if not c: raise KeyError((w, apos))
    return round(min(c, key=lambda a: abs(a - apos)), 2)  # ocorrência mais perto do tempo aproximado

def esc(n, h=280): return alto(f'logos/{n}.png', h)
def papel(tl, dur): return cena(tl, 'papel', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])
def kraft(tl, dur): return cena(tl, 'kraft', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])
def cortica(tl, dur): return cena(tl, 'cortica', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])
def lousa(tl, dur): return cena(tl, 'lousa', [(0, 0, 0, 1.0), (dur, 0, 0, 1.04)])

def inscreva(f, tl):
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 0.6) * fps), len(fr) - 1)]
    return colar(f, chroma(q), W / 2, H / 2 + 240, 0.85)

# ---------------- material ----------------
F01, F02, F03, F07, F09, F15, F23, F28, F29, F30, F32, F34, F38, F44 = [ft(n) for n in (
    'F01_santos_taca_2011', 'F02_neymar_ganso', 'F03_neymar_2011', 'F07_robinho_santos', 'F09_ganso_santos_jovem',
    'F15_ganso_fluminense', 'F23_alex_sandro_danilo_selecao', 'F28_andre_neymar', 'F29_andre_hoje', 'F30_wesley_robinho_santos',
    'F32_arouca_santos', 'F34_ze_love_hoje', 'F38_robinho_entrevista', 'F44_neymar_ganso_selfie')]
P01 = ai('P01_vila_noite')
E_CABO = esc('E23_cabofriense', 220); E_FLU = esc('E02_fluminense', 300)
POL_F01 = polaroid(pb(F01, 1.0), 640, 'Libertadores, 2011', ang=-3, fx=0.5, fy=0.4)
POL_F29 = polaroid(F29, 520, 'André, hoje', ang=-4, fx=0.55, fy=0.3)
POL_F30 = polaroid(F30, 560, 'Wesley', ang=-5, fx=0.33, fy=0.28)
POL_F32 = polaroid(F32, 560, 'Arouca', ang=4, fx=0.5, fy=0.25)

# ================= bloco 1: gancho =================
def A_escuta(t, tl):  # "Escuta isso."
    f = vid('V03', 36.0, tl, 1.3, pbk=1.0)
    return desfocar(f, 18 * (1 - ocub(tl / 0.3)))
def B_2011(t, tl):  # "Em 2011, o Santos tinha o time mais falado do continente,"
    if tl < 1.36:
        f = lousa(tl, 1.4)
        return gigante(f, t, Wt('2011', 1.0), '2011', 0, 0, 380, BRANCO, 0.06)
    return fcheia(F01, tl - 1.36, 3.0, 0.5, 0.4)
def C_campeao(t, tl):  # "campeão da Libertadores"
    f = vid('V03', 20.0, tl, 1.8)
    return legenda(f, t, Wt('libertadores', 5.5), 'FINAL DA LIBERTADORES 2011', 'SANTOS TRICAMPEÃO')
def D_meninos(t, tl):  # "com dois meninos da vila que pareciam o futuro da seleção."
    f = fcheia(F02, tl, 3.6, 0.5, 0.32)
    f = texto_tela(f, t, Wt('meninos', 7.0), '2 MENINOS DA VILA', H * 0.80, 130, BRANCO)
    return f
def E_15anos(t, tl):  # "15 anos depois, olha o que sobrou daquele time."
    f = kraft(tl, 3.3)
    f = deslizar(f, t, 10.82, POL_F01, -330, 20, -3)
    f = contador(f, t, 10.84, 11.4, 0, 15, 470, -110, 330, VERM)
    f = gigante(f, t, Wt('depois', 11.0), 'ANOS DEPOIS', 470, 130, 100, PRETO, 0.03)
    return circulo(f, t, Wt('sobrou', 12.0), -330, 0, 380, 300, 0.35, VERM)
def F_copa(t, tl):  # "Um jogou a copa de 2026 com a camisa do Brasil."
    f = fcheia(F23, tl, 3.6, 0.45, 0.3)
    return legenda(f, t, Wt('copa', 14.3), 'COPA DO MUNDO 2026')
def G_reality(t, tl):  # "Um foi parar num reality show."
    f = fcheia(F34, tl, 2.0, 0.53, 0.3)
    return postit(f, t, Wt('reality', 18.0), ['REALITY', 'SHOW'], 600, 270, 5, 400)
def H_clube(t, tl):  # "Um largou o futebol para administrar um clube."
    f = papel(tl, 2.6)
    f = deslizar(f, t, 19.74, POL_F29, -330, 10, -4)
    f = cair(f, t, Wt('administrar', 20.5), E_CABO, 420, -90, 4, 1.2)
    return gigante(f, t, Wt('administrar', 20.5), 'VIROU DIRIGENTE', 420, 200, 100, PRETO, 0.03)
def I_preso(t, tl):  # "Um está preso."
    f = escuro(fcheia(F38, tl, 1.2, 0.55, 0.35, pbk=1.0), 0.6)
    f = texto_tela(f, t, Wt('preso', 22.4), 'PRESO', H * 0.5, 300, VERM, x=W * 0.7, passo=0.04)
    dx, dy = tremer(t, Wt('preso', 22.4), 18); return deslocar(f, dx, dy)
def J_ganso(t, tl):  # "E o parceiro mais famoso do Neymar acabou de sair do clube onde ficou 8 anos"
    if t < Wt('acabou', 25.0): return fcheia(F44, tl, 2.5, 0.42, 0.4)
    t0 = Wt('acabou', 25.0); f = fcheia(F15, t - t0, 3.0, 0.5, 0.32)
    f = subir(f, t, t0 + 0.1, E_FLU, W * 0.16, 300)
    return texto_tela(f, t, Wt('8', 27.0), '8 ANOS', H * 0.78, 170, BRANCO)
def K_vila(t, tl):  # "e pode voltar para a vila Belmiro em 2027."
    f = fcheia(P01, tl, 3.8, 0.5, 0.5)
    f = legenda(f, t, Wt('vila', 29.5), 'VILA BELMIRO')
    return texto_tela(f, t, Wt('2027', 30.4), '2027?', H * 0.38, 260, AMAR, passo=0.05)

# ================= bloco 2: promessa + CTA =================
def L_promessa(t, tl):  # "Hoje você vai descobrir quem vingou, quem flopou e quem sumiu ..."
    f = cortica(tl, 6.8)
    f = maquina(f, t, 32.73, 'O TIME QUE ENCANTOU O BRASIL', 46, 26, (30, 20, 14))
    f = postit(f, t, Wt('vingou', 33.8), ['VINGOU'], -600, 40, -5, 400)
    f = postit(f, t, Wt('flopou', 34.8), ['FLOPOU'], 0, 40, 3, 400)
    return postit(f, t, Wt('sumiu', 35.8), ['SUMIU'], 600, 40, -3, 400)
def M_inscreve(t, tl):  # like + inscrição: só o vídeo rodando + botão
    f = escuro(vid('V17', 62.0, tl, 3.8), 0.85)
    return inscreva(f, tl)

# ================= bloco 3: o time de 2010 =================
def N_volta(t, tl):  # "Para entender o tamanho dessa história, volta comigo para 2010."
    f = lousa(tl, 4.4)
    f = gigante(f, t, 43.17, 'VOLTA COMIGO', 0, -200, 140, BRANCO, 0.03)
    return contador(f, t, Wt('volta', 45.0), Wt('2010', 45.5) + 0.4, 2026, 2010, 0, 90, 300, AMAR)
def O_pelada(t, tl):  # "O Santos tinha um time de garotos que jogava como se estivesse numa pelada de rua."
    return seq(47.47, t, [(1.5, 'V04', 240.0), (1.5, 'V04', 288.0), (1.48, 'V04', 372.0)])
def P_neymar(t, tl):  # "Neymar com 18 anos,"
    f = fcheia(F03, tl, 1.5, 0.56, 0.25)
    return texto_tela(f, t, Wt('18', 52.4), '18 ANOS', H * 0.80, 150, BRANCO)
def Q_ganso(t, tl):  # "Paulo Henrique Ganso com 20,"
    f = fcheia(F09, tl, 2.3, 0.5, 0.3)
    return texto_tela(f, t, Wt('20', 54.8), '20 ANOS', H * 0.80, 150, BRANCO)
def R_andre(t, tl):  # "André no ataque,"
    return fcheia(F28, tl, 1.3, 0.7, 0.3)
def S_meio(t, tl):  # "Wesley e Arouca no meio."
    f = cortica(tl, 1.8)
    f = cair(f, t, 56.95, POL_F30, -330, 0, -5)
    return cair(f, t, Wt('aroca', 57.4), POL_F32, 330, 0, 4)
def T_robinho(t, tl):  # "E de quebra, o Robinho, que voltou emprestado para a vila no começo daquele ano."
    if t < Wt('voltou', 60.0): return fcheia(F07, tl, 1.6, 0.5, 0.3)
    return vid('V04', 360.0, t - Wt('voltou', 60.0), 3.5)

# ================= material do resto do vídeo =================
def _f(n): return ft(n)
F05, F06, F08, F10, F11, F12, F13, F14 = [_f(n) for n in (
    'F05_neymar_camisa_final', 'F06_danilo_santos', 'F08_santos_paulistao_2010', 'F10_ganso_machucado',
    'F11_ganso_sao_paulo', 'F12_ganso_sevilla', 'F13_ganso_amiens', 'F14_ganso_taca_2023')]
F16, F17, F18, F19, F20, F21, F22, F24, F25, F26, F27 = [_f(n) for n in (
    'F16_danilo_porto', 'F17_danilo_real_madrid', 'F18_danilo_juventus', 'F19_danilo_flamengo', 'F20_alex_sandro_santos',
    'F21_alex_sandro_juventus', 'F22_alex_sandro_flamengo', 'F24_felipe_anderson_santos', 'F25_felipe_anderson_hoje',
    'F26_alan_patrick_santos', 'F27_alan_patrick_inter')]
F31, F33, F35, F36, F37, F39, F40, F41, F42, F42b = [_f(n) for n in (
    'F31_wesley_werder', 'F33_ze_love_santos', 'F35_rafael_santos', 'F36_rafael_napoli', 'F37_rafael_real_salt_lake',
    'F39_neymar_barcelona', 'F40_neymar_psg', 'F41_neymar_al_hilal', 'F42_neymar_volta_vila_microfone', 'F42b_neymar_santos_beijo')]
P02 = ai('P02_vestiario'); P03 = ai('P03_contrato'); P04 = ai('P04_presidio')
E = {k: esc(n, h) for k, n, h in [
    ('santos', 'E00_santos', 260), ('penarol', 'E01_penarol', 260), ('flu', 'E02_fluminense', 260), ('porto', 'E03_porto', 260),
    ('juve', 'E04_juventus', 260), ('sevilla', 'E05_sevilla', 260), ('amiens', 'E06_amiens', 240), ('lazio', 'E07_lazio', 230),
    ('westham', 'E08_west_ham', 230), ('palmeiras', 'E09_palmeiras', 230), ('shakhtar', 'E10_shakhtar', 230),
    ('inter', 'E11_internacional', 230), ('dinamo', 'E12_dinamo_kiev', 260), ('bordeaux', 'E13_bordeaux', 170),
    ('atletico', 'E14_atletico_mg', 170), ('vasco', 'E15_vasco', 170), ('corinthians', 'E16_corinthians', 170),
    ('sport', 'E17_sport', 170), ('werder', 'E18_werder_bremen', 240), ('genoa', 'E19_genoa', 260), ('napoli', 'E20_napoli', 220),
    ('rsl', 'E22_real_salt_lake', 220), ('psg', 'E24_psg', 170), ('alhilal', 'E25_al_hilal', 170), ('paulistao', 'E26_paulistao_fpf', 260),
    ('copabr', 'E27_copa_do_brasil', 260), ('real', 'E30_real_madrid', 240), ('city', 'E31_man_city', 230),
    ('fla', 'E32_flamengo', 240), ('spfc', 'E33_sao_paulo', 240), ('barca', 'E34_barcelona', 170), ('cbf', 'E35_cbf', 240),
    ('liberta', 'E36_libertadores', 260), ('brasileirao', 'E37_brasileirao', 240), ('copa26', 'E38_copa_2026', 260)]}

def txt(f, t, t0, s, y=H * 0.80, tam=150, cor=BRANCO, x=W / 2): return texto_tela(f, t, t0, s, y, tam, cor, x)
def fotov(img, tl, dur, fx, fy, **k): return fcheia(img, tl, dur, fx, fy, **k)
def sombrio(img, tl, dur, fx, fy, k=0.55): return escuro(fcheia(img, tl, dur, fx, fy, pbk=1.0), k)
def grades(f, k):
    """Grades de cela descendo sobre a imagem."""
    y1 = int(H * oexpo(k))
    if y1 <= 0: return f
    for x in range(40, W, 150):
        cv2.rectangle(f, (x, 0), (x + 30, y1), (28, 28, 30), -1)
        cv2.rectangle(f, (x + 6, 0), (x + 12, y1), (95, 95, 100), -1)
    return f

# ---- bloco 3 (resto): títulos de 2010 e a final de 2011 ----
def U_goleada(t, tl):  # "Foi goleada atrás de goleada."
    return seq(63.21, t, [(0.8, 'V04', 216.0), (0.8, 'V04', 264.0), (0.8, 'V04', 330.0)])
def V_dez(t, tl):  # "Na Copa do Brasil teve um 10-0 em cima do Naviraiense."
    f = seq(65.61, t, [(1.4, 'V05', 603.0), (1.3, 'V05', 160.8), (1.2, 'V05', 67.0)])
    f = escuro(f, 0.8)
    return txt(f, t, Wt('10', 67.2), '10 X 0', H * 0.5, 300, AMAR)
def W_titulos(t, tl):  # "Naquele ano vieram o Paulistão e a Copa do Brasil."
    f = kraft(tl, 3.3)
    f = deslizar(f, t, 69.47, polaroid(F08, 560, 'Santos, 2010', -4, 0.5, 0.35), -380, 10, -4)
    f = cair(f, t, Wt('paulistao', 70.5), E['paulistao'], 180, -40, -6)
    return cair(f, t, Wt('copa', 71.5), E['copabr'], 520, 40, 5)
def X_2011(t, tl):  # "Aí, em 2011, veio a maior de todas."
    f = lousa(tl, 3.7)
    f = gigante(f, t, Wt('2011', 73.2), '2011', 0, -60, 360, BRANCO, 0.06)
    return gigante(f, t, Wt('maior', 75.0), 'A MAIOR DE TODAS', 0, 250, 110, AMAR, 0.03)
def Y_final(t, tl):  # "Final da Libertadores contra o Peñarol no Pacaembu."
    f = vid('V01', 0.0, tl, 3.5)
    f = subir(f, t, Wt('penharol', 78.0), E['penarol'], W * 0.85, 280)
    return legenda(f, t, Wt('pacaembu', 78.8), 'PACAEMBU')
def Z_ida(t, tl):  # "Depois de um 0-0 em Montevidéu,"
    f = papel(tl, 2.3)
    f = cair(f, t, 79.83, E['santos'], -520, -20, -4)
    f = cair(f, t, 80.1, E['penarol'], 520, -20, 4)
    f = gigante(f, t, Wt('0', 80.5), '0 X 0', 0, -20, 260, PRETO, 0.05)
    return maquina(f, t, Wt('montevideo', 81.0), 'JOGO DE IDA EM MONTEVIDÉU', 900, 34, PRETO)
def AA_casa(t, tl):  # "o Santos precisava vencer em casa."
    f = vid('V01', 57.0, tl, 2.4)
    return txt(f, t, Wt('vencer', 83.2), 'PRECISAVA VENCER', H * 0.80, 140)
def AB_gol(t, tl):  # "Neymar abriu o placar." + PAUSA com som original do gol
    return seq(84.35, t, [(6.0, 'V03', 60.65), (2.32, 'V03', 46.5)])
def AC_danilo(t, tl):  # "E o segundo gol ... lateral de 19 anos que quase ninguém conhecia."
    f = seq(92.67, t, [(4.0, 'V02', 9.0), (2.66, 'V02', 22.0)])
    return txt(f, t, Wt('19', 96.8), '19 ANOS', H * 0.80, 160, AMAR)
def AD_nome(t, tl):  # "Guarda o nome dele, Danilo."
    f = fotov(F06, tl, 2.2, 0.68, 0.25)
    return txt(f, t, Wt('danilo', 100.5), 'DANILO', H * 0.78, 220, BRANCO, x=W * 0.3)
def AE_tri(t, tl):  # "Santos 2-1, tricampeão da América."
    f = vid('V03', 120.0, tl, 3.7)
    f = txt(f, t, Wt('santos', 101.4), '2 X 1', H * 0.40, 260, BRANCO)
    return txt(f, t, Wt('tricampiao', 103.0), 'TRICAMPEÃO DA AMÉRICA', H * 0.78, 130, AMAR)
def AF_decada(t, tl):  # "Naquela noite, parecia que aquele time ia dominar o futebol por uma década."
    f = fotov(F01, tl, 4.2, 0.5, 0.45, s0=1.12, s1=1.22)
    return txt(f, t, Wt('decada', 108.3), 'POR UMA DÉCADA?', H * 0.80, 150)
def AG_soque(t, tl):  # "Só que não foi bem assim."
    f = escuro(vid('V03', 92.0, tl, 2.3, pbk=1.0), 0.45)
    f = txt(f, t, 109.34, 'SÓ QUE...', H * 0.45, 240, VERM)
    dx, dy = tremer(t, 109.34, 14); return deslocar(f, dx, dy)

# ---- bloco 4: Ganso ----
def BA_cara(t, tl):  # "Começa pelo cara que muita gente achava melhor que o próprio Neymar,"
    f = seq(111.59, t, [(2.2, 'V06', 10.6), (1.8, 'V06', 63.6)])
    return txt(f, t, Wt('melhor', 113.8), 'MELHOR QUE O NEYMAR?', H * 0.80, 130)
def BB_ganso(t, tl):  # "Paulo Henrique Ganso."
    f = cortica(tl, 1.8)
    f = gigante(f, t, 115.57, 'GANSO', 0, -40, 420, VERM, 0.05)
    return subir(f, t, 115.7, grande('3d/F09_ganso_santos_jovem', 820), W / 2, 820)
def BC_lesao(t, tl):  # "Em agosto de 2010, no auge, ele machucou o joelho esquerdo e precisou operar."
    f = fotov(F10, tl, 5.5, 0.18, 0.6, pbk=0.6)
    f = maquina(f, t, 117.33, 'AGOSTO DE 2010', 60, 40, BRANCO)
    return carimbo(f, t, Wt('machucou', 119.9), 'JOELHO OPERADO', W * 0.2, H * 0.25, -8, 110)
def BD_meses(t, tl):  # "Foram cerca de seis meses parado."
    f = papel(tl, 2.4)
    f = tracos(f, t, Wt('seis', 123.4), 6, -260, -40, 0.09, 160, PRETO)
    return gigante(f, t, Wt('meses', 123.8), '6 MESES PARADO', 0, 220, 120, VERM, 0.03)
def BE_briga(t, tl):  # "pediu aumento, recusou o plano de carreira ... a relação com a diretoria azedou."
    f = fotov(P03, tl, 7.4, 0.5, 0.5)
    f = postit(f, t, Wt('aumento', 126.5), ['PEDIU', 'AUMENTO'], 420, 300, -5, 340)
    f = carimbo(f, t, Wt('recusou', 127.4), 'PLANO RECUSADO', W * 0.12, H * 0.12, -6, 100)
    return txt(f, t, Wt('acedou', 131.5), 'A RELAÇÃO AZEDOU', H * 0.88, 120, VERM)
def BF_milan(t, tl):  # "Em 2011, a imprensa italiana colocava o nome dele no Milan quase toda semana."
    f = kraft(tl, 5.3)
    f = deslizar(f, t, 132.47, polaroid(F09, 540, 'Ganso, 2011', 4, 0.5, 0.3), -380, 0, 4)
    f = maquina(f, t, Wt('imprensa', 134.0), 'IMPRENSA ITALIANA', 120, 34, PRETO)
    f = postit(f, t, Wt('milan', 135.6), ['MILAN?'], 360, -40, -4, 380)
    return tracos(f, t, Wt('semana', 136.9), 7, 220, 260, 0.06, 110, VERM)
def BG_nunca(t, tl):  # "Só que a transferência nunca aconteceu."
    f = sombrio(F09, tl, 2.4, 0.5, 0.3)
    return carimbo(f, t, Wt('nunca', 138.8), 'NUNCA ACONTECEU', 0, 0, -8, 140)
def BH_spfc(t, tl):  # "Em 2012, ele saiu brigado do Santos para o São Paulo."
    f = fotov(F11, tl, 3.7, 0.6, 0.3)
    f = txt(f, t, 140.05, '2012', H * 0.2, 150, BRANCO, x=W * 0.25)
    return subir(f, t, Wt('paulo', 142.8), E['spfc'], W * 0.14, 280)
def BI_europa(t, tl):  # "Em 2016, finalmente chegou à Europa."
    f = fotov(F12, tl, 3.5, 0.55, 0.3)
    f = txt(f, t, 143.77, '2016', H * 0.2, 150, BRANCO, x=W * 0.25)
    return txt(f, t, Wt('europa', 146.2), 'CHEGOU À EUROPA', H * 0.82, 140)
def BJ_sevilla(t, tl):  # "O Sevilha pagou perto de 10 milhões de euros."
    f = papel(tl, 3.0)
    f = cair(f, t, 147.21, E['sevilla'], -480, -20, -5)
    f = contador(f, t, Wt('10', 148.3), Wt('10', 148.3) + 0.6, 0, 10, 260, -60, 300, VERM)
    return gigante(f, t, Wt('milhoes', 148.6), 'MILHÕES DE EUROS', 260, 160, 100, PRETO, 0.03)
def BK_travou(t, tl):  # "E foi lá que a carreira travou."
    f = sombrio(F12, tl, 2.0, 0.55, 0.3)
    f = txt(f, t, Wt('travou', 151.4), 'TRAVOU', H * 0.5, 280, VERM)
    dx, dy = tremer(t, Wt('travou', 151.4), 14); return deslocar(f, dx, dy)
def BL_motivos(t, tl):  # "Pouco espaço, lesão, briga com treinador."
    f = cortica(tl, 3.3)
    f = postit(f, t, 152.15, ['POUCO', 'ESPAÇO'], -560, 0, -5, 380)
    f = postit(f, t, Wt('lesao', 153.1), ['LESÃO'], 0, 0, 3, 380)
    return postit(f, t, Wt('briga', 154.0), ['BRIGA COM', 'TREINADOR'], 560, 0, -3, 380)
def BM_amiens(t, tl):  # "Emprestado para o Amiens na França, ele mal entrou em campo."
    f = fotov(F13, tl, 3.4, 0.5, 0.3)
    f = subir(f, t, Wt('amiens', 156.3), E['amiens'], W * 0.85, 260)
    return txt(f, t, Wt('mal', 157.8), 'MAL ENTROU EM CAMPO', H * 0.85, 120)
def BN_fim(t, tl):  # "Parecia o fim."
    f = sombrio(F13, tl, 1.3, 0.5, 0.3, 0.45)
    return txt(f, t, Wt('fim', 159.4), 'O FIM?', H * 0.5, 280, BRANCO)
def BO_flu(t, tl):  # "Só que em 2019, ele foi para o Fluminense e lá ele renasceu."
    f = seq(160.05, t, [(2.6, 'V07', 13.1), (2.64, 'V07', 39.3)])
    f = txt(f, t, Wt('2019', 161.0), '2019', H * 0.2, 150, BRANCO, x=W * 0.2)
    f = subir(f, t, Wt('fluminense', 162.6), E['flu'], W * 0.86, 280)
    return txt(f, t, Wt('renasceu', 164.4), 'RENASCEU', H * 0.80, 200, AMAR)
def BP_idolo(t, tl):  # "Virou ídolo, foi campeão da Libertadores de 2023 e jogou mais de 300 partidas pelo clube."
    t1 = Wt('libertadores', 167.0)
    if t < t1: return txt(vid('V07', 262.0, tl, 2.2), t, 165.29, 'ÍDOLO', H * 0.80, 200, BRANCO)
    f = fotov(F14, t - t1, 5.0, 0.55, 0.35)
    f = txt(f, t, t1, 'LIBERTADORES 2023', H * 0.15, 120, AMAR)
    t2 = Wt('300', 169.0)
    f = contador(f, t, t2, t2 + 0.8, 0, 300, 0, H * 0.30, 190, BRANCO, '+{:d} JOGOS') if t >= t2 else f
    return f
def BQ_susto(t, tl):  # "Em janeiro de 2025, veio outro susto."
    f = lousa(tl, 3.4)
    f = maquina(f, t, 172.03, 'JANEIRO DE 2025', 380, 44, BRANCO)
    return gigante(f, t, Wt('susto', 174.6), 'OUTRO SUSTO', 0, 0, 220, VERM, 0.04)
def BR_coracao(t, tl):  # "O Fluminense descobriu uma miocardite, uma inflamação no coração."
    f = sombrio(F15, tl, 4.2, 0.5, 0.32, 0.6)
    f = txt(f, t, Wt('miocardite', 176.5), 'MIOCARDITE', H * 0.45, 200, VERM)
    return txt(f, t, Wt('inflamacao', 177.8), 'INFLAMAÇÃO NO CORAÇÃO', H * 0.80, 110, BRANCO)
def BS_voltou(t, tl):  # "Ele ficou quase quatro meses fora. E voltou."
    t1 = Wt('voltou', 182.0)
    if t < t1:
        f = papel(tl, 2.5)
        f = tracos(f, t, Wt('quatro', 180.5), 4, -200, -40, 0.1, 160, PRETO)
        return gigante(f, t, Wt('meses', 181.0), '4 MESES FORA', 0, 220, 120, VERM, 0.03)
    f = vid('V07', 52.4, t - t1, 1.2)
    return txt(f, t, t1, 'E VOLTOU', H * 0.5, 240, AMAR)
def BT_guarda(t, tl):  # "Guarda o Ganso porque ele volta no final dessa história."
    f = fotov(F15, tl, 4.1, 0.5, 0.32, s0=1.1, s1=1.25)
    return txt(f, t, Wt('guarda', 182.9), 'GUARDA ESSE NOME', H * 0.82, 140, AMAR)

# ---- bloco 5: quem deu certo ----
def CA_lembra(t, tl):  # "Agora, lembra do lateral que fez o gol do título?"
    return seq(186.84, t, [(1.6, 'V02', 11.0), (1.4, 'V02', 24.0)])
def CB_porto(t, tl):  # "Em janeiro de 2012, o Danilo foi vendido para o Porto por 13 milhões de euros."
    t1 = Wt('porto', 192.5)
    if t < t1: return txt(vid('V08', 9.4, tl, 2.8), t, 189.76, 'JANEIRO DE 2012', H * 0.15, 110)
    f = fotov(F16, t - t1, 2.4, 0.5, 0.3)
    f = subir(f, t, t1, E['porto'], W * 0.14, 280)
    return txt(f, t, Wt('13', 193.2), '13 MILHÕES DE EUROS', H * 0.85, 120, AMAR)
def CC_real(t, tl):  # "Três anos depois, o Real Madrid pagou 31 milhões e meio por ele."
    f = fotov(F17, tl, 4.5, 0.5, 0.3)
    f = subir(f, t, Wt('real', 196.2), E['real'], W * 0.86, 280)
    return txt(f, t, Wt('31', 197.3), '31,5 MILHÕES DE EUROS', H * 0.85, 120, AMAR)
def CD_juve(t, tl):  # "Depois, vieram o Manchester City e a Juventus, onde ele virou capitão."
    f = kraft(tl, 4.6)
    f = cair(f, t, Wt('manchester', 200.0), E['city'], -580, -150, -5)
    f = cair(f, t, Wt('juventus', 201.0), E['juve'], -580, 180, 4)
    f = deslizar(f, t, Wt('juventus', 201.0) + 0.1, polaroid(F18, 560, 'Danilo, Juventus', 3, 0.5, 0.4), 260, 0, 3)
    return carimbo(f, t, Wt('capitao', 202.9), 'CAPITÃO', 330, 300, -8, 110)
def CE_fla(t, tl):  # "Em 2025, voltou para o Brasil para jogar no Flamengo."
    f = fotov(F19, tl, 3.7, 0.55, 0.35)
    f = txt(f, t, 203.86, '2025', H * 0.18, 150, BRANCO, x=W * 0.2)
    return subir(f, t, Wt('flamengo', 206.3), E['fla'], W * 0.85, 280)
def CF_copa(t, tl):  # "E em 2026, aos 34 anos, foi convocado para sua terceira Copa do Mundo."
    f = fotov(F23, tl, 6.4, 0.62, 0.3)
    f = txt(f, t, Wt('34', 209.6), '34 ANOS', H * 0.18, 130, BRANCO, x=W * 0.8)
    f = subir(f, t, Wt('terceira', 211.2), E['copa26'], W * 0.13, 300)
    return txt(f, t, Wt('terceira', 211.2), '3ª COPA DO MUNDO', H * 0.85, 140, AMAR)
def CG_alex(t, tl):  # "Ao lado dele, naquela convocação, estava outro garoto daqueles Santos, Alex Sandro."
    t1 = Wt('alex', 217.5)
    if t < t1: return fotov(F23, tl + 6.4, 12.0, 0.4, 0.3)
    f = fotov(F20, t - t1, 1.8, 0.5, 0.3)
    return txt(f, t, t1, 'ALEX SANDRO', H * 0.82, 180, BRANCO)
def CH_liberta(t, tl):  # "Ele ganhou a Libertadores de 2011 como lateral esquerdo e um mês depois,"
    f = seq(219.21, t, [(2.2, 'V14', 348.0), (2.36, 'V03', 125.0)])
    return txt(f, t, Wt('lateral', 221.9), 'LATERAL ESQUERDO', H * 0.85, 120)
def CI_porto2(t, tl):  # "o Porto pagou 9,6 milhões de euros por ele."
    f = papel(tl, 3.6)
    f = cair(f, t, 223.77, E['porto'], -480, -20, -4)
    f = gigante(f, t, Wt('9', 224.6), '9,6', 260, -80, 300, VERM, 0.05)
    return gigante(f, t, Wt('milhoes', 225.0), 'MILHÕES DE EUROS', 260, 150, 100, PRETO, 0.03)
def CJ_juve2(t, tl):  # "Do Porto foi para a Juventus, onde ficou nove temporadas e ganhou um título italiano atrás do outro."
    t1 = Wt('temporadas', 230.0)
    if t < t1:
        f = seq(227.39, t, [(1.3, 'V10', 30.0), (1.45, 'V10', 52.5)])
        return subir(f, t, Wt('juventus', 228.4), E['juve'], W * 0.86, 280)
    f = kraft(t - t1, 3.1)
    f = deslizar(f, t, t1, polaroid(F21, 540, 'Alex Sandro, Juventus', -4, 0.45, 0.3), -420, 0, -4)
    f = tracos(f, t, t1, 9, 40, -150, 0.07, 130, PRETO)
    f = gigante(f, t, t1 + 0.6, '9 TEMPORADAS', 330, 60, 110, PRETO, 0.03)
    return gigante(f, t, Wt('titulo', 231.3), 'TÍTULO ATRÁS DE TÍTULO', 330, 230, 80, VERM, 0.02)
def CK_hoje(t, tl):  # "Hoje, joga no Flamengo junto com o Danilo."
    f = fotov(F22, tl, 2.8, 0.5, 0.3)
    return subir(f, t, Wt('flamengo', 234.0), E['fla'], W * 0.85, 280)
def CL_juntos(t, tl):  # "Ou seja, 15 anos depois, os dois laterais daqueles Santos estavam juntos de novo na seleção."
    f = fotov(F23, tl, 6.5, 0.5, 0.3, s0=1.0, s1=1.08)
    f = txt(f, t, Wt('15', 236.8), '15 ANOS DEPOIS', H * 0.15, 130, AMAR)
    f = subir(f, t, Wt('selecao', 240.5), E['cbf'], W * 0.88, 260)
    return txt(f, t, Wt('juntos', 239.5), 'JUNTOS DE NOVO', H * 0.85, 150)
def CM_unicos(t, tl):  # "E não foram os únicos que deram certo."
    f = lousa(tl, 2.2)
    return gigante(f, t, Wt('unicos', 243.4), 'NÃO FORAM OS ÚNICOS', 0, 0, 150, AMAR, 0.03)
def CN_felipe(t, tl):  # "O Felipe Anderson, outro menino da Vila ... Lazio e no West Ham, e hoje está no Palmeiras."
    t1 = Wt('fez', 247.8); t2 = Wt('hoje', 249.9)
    if t < t1: return txt(fotov(F24, tl, 3.2, 0.5, 0.3), t, 244.7, 'FELIPE ANDERSON', H * 0.82, 170)
    if t < t2:
        f = vid('V11', 23.1, t - t1, 2.3)
        f = subir(f, t, Wt('lasio', 248.6), E['lazio'], W * 0.12, 250)
        return subir(f, t, Wt('west', 249.2), E['westham'], W * 0.88, 250)
    f = fotov(F25, t - t2, 1.9, 0.45, 0.3)
    return subir(f, t, Wt('palmeiras', 250.6), E['palmeiras'], W * 0.85, 260)
def CO_alan(t, tl):  # "O Alan Patrick foi para a Ucrânia, para o Shakhtar, e voltou para virar ídolo do Internacional."
    t1 = Wt('voltou', 254.4)
    if t < t1:
        f = fotov(F26, tl, 2.7, 0.5, 0.3)
        f = txt(f, t, 251.78, 'ALAN PATRICK', H * 0.82, 170)
        return subir(f, t, Wt('chactar', 253.6), E['shakhtar'], W * 0.85, 260)
    f = seq(t1, t, [(1.3, 'V12', 148.4), (1.6, 'V12', 21.2)]) if t < t1 + 1.3 else fotov(F27, t - t1 - 1.3, 1.6, 0.5, 0.3)
    return subir(f, t, Wt('internacional', 256.2), E['inter'], W * 0.85, 260)

# ---- bloco 6: quem sumiu ----
def DA_nem(t, tl):  # "Mas nem todo mundo teve esse final."
    f = escuro(vid('V04', 246.0, tl, 2.2, pbk=1.0), 0.45)
    f = txt(f, t, Wt('nem', 257.5), 'NEM TODO MUNDO', H * 0.5, 200, VERM)
    dx, dy = tremer(t, Wt('nem', 257.5), 12); return deslocar(f, dx, dy)
def DB_andre(t, tl):  # "Lembra do André, o centroavante que fazia dupla com o Neymar?"
    if t < 261.0: return vid('V04', 246.0, tl, 1.8)
    f = fotov(F28, t - 261.0, 2.0, 0.7, 0.3)
    return txt(f, t, 261.0, 'ANDRÉ', H * 0.82, 200, BRANCO, x=W * 0.68)
def DC_kiev(t, tl):  # "Em 2010, o Dínamo de Kiev pagou cerca de 8 milhões de euros por ele."
    f = papel(tl, 5.2)
    f = deslizar(f, t, 262.97, polaroid(F28, 480, 'André, 2010', -4, 0.72, 0.3), -560, 10, -4)
    f = cair(f, t, Wt('dinamo', 264.3), E['dinamo'], -60, -40, 4)
    f = gigante(f, t, Wt('8', 266.0), '8', 480, -90, 320, VERM, 0.05)
    return gigante(f, t, Wt('milhoes', 266.3), 'MILHÕES DE EUROS', 480, 150, 90, PRETO, 0.03)
def DD_naodeu(t, tl):  # "Na Ucrânia, não deu certo."
    f = papel(tl + 5.2, 7.2)
    f = deslizar(f, t, 0, polaroid(F28, 480, 'André, 2010', -4, 0.72, 0.3), -560, 10, -4)
    f = por(f, E['dinamo'], -60, -40, 1.0, 4)
    return carimbo(f, t, Wt('nao', 269.0), 'NÃO DEU CERTO', 250, 40, -8, 120)
def DE_rodou(t, tl):  # "emprestado para o Bordeaux ... Atlético Mineiro, Vasco, Corinthians e Sport, onde até foi bem,"
    f = kraft(tl, 10.8)
    pts = [(-720, -180), (-360, -60), (0, -180), (360, -60), (720, -180)]
    nomes = [('bordeaux', 'bordeaux', 270.5), ('atletico', 'atletico', 273.3), ('vasco', 'vasco', 274.3),
             ('corinthians', 'corinthians', 274.9), ('sport', 'esporte', 275.7)]
    for i, ((x, y), (k, w, a)) in enumerate(zip(pts, nomes)):
        ti = Wt(w, a)
        if i: f = tracar(f, t, ti - 0.2, [pts[i - 1], (x, y)], 0.2, VERM, 6, True)
        f = cair(f, t, ti, E[k], x, y, (-4, 3, -3, 5, -2)[i])
    f = postit(f, t, Wt('portugal', 277.7), ['PORTUGAL'], -480, 250, -4, 300)
    f = postit(f, t, Wt('turquia', 279.0), ['TURQUIA'], 0, 250, 3, 300)
    return postit(f, t, Wt('russia', 279.8), ['RÚSSIA'], 480, 250, -3, 300)
def DF_parou(t, tl):  # "E aos 34 anos, pendurou as chuteiras."
    f = fotov(F29, tl, 3.0, 0.55, 0.3, pbk=0.5)
    return txt(f, t, Wt('pendurou', 282.2), 'PENDUROU AS CHUTEIRAS', H * 0.85, 120)
def DG_saf(t, tl):  # "Segundo a imprensa, hoje ele administra a SAF da Cabofriense, o clube onde começou."
    f = papel(tl, 5.9)
    f = maquina(f, t, 283.89, 'SEGUNDO A IMPRENSA', 110, 34, PRETO)
    f = deslizar(f, t, 284.2, POL_F29, -380, 30, -4)
    f = cair(f, t, Wt('cabofriense', 286.3), E_CABO, 320, -40, 4, 1.2)
    return postit(f, t, Wt('saf', 285.9), ['ADMINISTRA', 'A SAF'], 520, 260, 5, 320)
def DH_wesley(t, tl):  # "O Wesley, volante daquele time, foi vendido para o Werder Bremen ... 7,5 milhões de euros."
    t1 = Wt('werder', 293.0)
    if t < t1: return txt(fotov(F30, tl, 3.4, 0.33, 0.28), t, 289.76, 'WESLEY', H * 0.82, 200, BRANCO, x=W * 0.35)
    f = fotov(F31, t - t1, 3.7, 0.72, 0.4)
    f = subir(f, t, t1, E['werder'], W * 0.14, 280)
    return txt(f, t, Wt('7', 294.5), '7,5 MILHÕES DE EUROS', H * 0.85, 120, AMAR)
def DI_desceu(t, tl):  # "Não engrenou. Voltou para o Brasil, jogou no Palmeiras e no São Paulo e foi descendo de clube em clube."
    t1 = Wt('voltou', 297.7)
    if t < t1: return carimbo(sombrio(F31, tl, 1.1, 0.72, 0.4), t, 296.68, 'NÃO ENGRENOU', 0, 0, -8, 130)
    f = kraft(t - t1, 5.2)
    f = cair(f, t, Wt('palmeiras', 299.6), E['palmeiras'], -560, -230, -4)
    f = cair(f, t, Wt('paulo', 300.4), E['spfc'], -180, -100, 4)
    f = tracar(f, t, Wt('descendo', 301.2), [(-60, 0), (250, 120), (560, 260)], 0.35, VERM, 8, True)
    return gigante(f, t, Wt('clube', 301.8), 'DE CLUBE EM CLUBE', 300, -200, 90, PRETO, 0.03)
def DJ_arouca(t, tl):  # "O Arouca, outro volante, saiu do Santos brigando na Justiça para receber salários atrasados."
    f = fotov(F32, tl, 5.8, 0.5, 0.25)
    f = txt(f, t, 302.88, 'AROUCA', H * 0.82, 200, BRANCO)
    f = escuro(f, 1.0 - 0.4 * cl((t - Wt('justica', 305.5)) / 0.3)) if t >= Wt('justica', 305.5) else f
    return carimbo(f, t, Wt('salarios', 306.6), 'SALÁRIOS ATRASADOS', 0, -H * 0.08, -7, 110)
def DK_ultimo(t, tl):  # "Passou pelo Palmeiras e foi perdendo espaço. O último jogo oficial dele foi em 2018."
    f = papel(tl, 6.4)
    f = deslizar(f, t, 308.6, POL_F32, -420, 20, 4)
    f = cair(f, t, Wt('palmeiras', 309.4), E['palmeiras'], 0, -200, -4)
    f = maquina(f, t, Wt('ultimo', 311.6), 'ÚLTIMO JOGO OFICIAL', 900, 34, PRETO)
    return gigante(f, t, Wt('2018', 313.4), '2018', 360, 40, 300, VERM, 0.06)
def DL_zelove(t, tl):  # "E o Zé Love, o centroavante que estava em campo na final de 2011, chegou a jogar na Itália, pelo Genoa."
    t1 = Wt('chegou', 319.0)
    if t < t1:
        f = fotov(F33, tl, 4.2, 0.5, 0.3)
        return txt(f, t, 315.0, 'ZÉ LOVE', H * 0.82, 200, BRANCO)
    f = papel(t - t1, 2.4)
    f = deslizar(f, t, t1, polaroid(F33, 520, 'Zé Love', -4, 0.5, 0.3), -380, 10, -4)
    f = cair(f, t, Wt('genoa', 320.6), E['genoa'], 340, -20, 4)
    return gigante(f, t, Wt('italia', 320.0), 'ITÁLIA', 340, 230, 110, PRETO, 0.03)
def DM_asia(t, tl):  # "Depois foi para a China, Emirados Árabes e Malásia."
    f = cortica(tl, 3.4)
    f = postit(f, t, Wt('china', 322.0), ['CHINA'], -560, 0, -5, 360)
    f = postit(f, t, Wt('emirados', 322.8), ['EMIRADOS', 'ÁRABES'], 0, 0, 3, 360)
    return postit(f, t, Wt('malasia', 323.8), ['MALÁSIA'], 560, 0, -3, 360)
def DN_fazenda(t, tl):  # "E em 2024, apareceu em um lugar que ninguém esperava. O reality show, A Fazenda, saiu na primeira semana."
    f = fotov(F34, tl, 8.3, 0.53, 0.3)
    f = txt(f, t, Wt('2024', 325.2), '2024', H * 0.18, 150, BRANCO, x=W * 0.2)
    f = postit(f, t, Wt('fazenda', 329.5), ['A FAZENDA'], W * 0.3, -H * 0.1, 5, 380)
    return carimbo(f, t, Wt('saiu', 330.9), 'SAIU NA 1ª SEMANA', 0, H * 0.3, -6, 100)
def DO_rafael(t, tl):  # "Até o goleiro daquela final, o Rafael, foi longe. Jogou no Napoli, ... Reading, ... Estados Unidos."
    t1 = Wt('jogou', 336.3); t2 = Wt('foi', 337.5); t3 = Wt('foi', 341.0)
    if t < t1:
        f = vid('Rafael_1', 189.0, tl, 3.3) if t < Wt('rafael', 334.5) else fotov(F35, t - Wt('rafael', 334.5), 2.0, 0.55, 0.3)
        return txt(f, t, Wt('rafael', 334.5), 'RAFAEL', H * 0.82, 200, BRANCO)
    if t < t2: return subir(fotov(F36, t - t1, 1.3, 0.5, 0.25), t, t1, E['napoli'], W * 0.86, 240)
    if t < t3:
        f = cortica(t - t2, 3.6)
        f = deslizar(f, t, t2, polaroid(F36, 520, 'Rafael', -4, 0.5, 0.25), -400, 0, -4)
        f = postit(f, t, Wt('melhor', 338.6), ['MELHOR DA', 'TEMPORADA'], 220, -80, 4, 360)
        return postit(f, t, Wt('redding', 339.6), ['READING', 'INGLATERRA'], 600, 120, -4, 320)
    f = fotov(F37, t - t3, 2.5, 0.5, 0.3)
    return subir(f, t, Wt('estados', 342.0), E['rsl'], W * 0.86, 240)

# ---- bloco 7: Robinho ----
def EA_pior(t, tl):  # "Só que, de todos esses nomes, teve um que caiu de um jeito muito pior."
    f = escuro(vid('V04', 132.0, tl, 4.8, pbk=1.0), 0.45)
    f = txt(f, t, Wt('pior', 346.8), 'MUITO PIOR', H * 0.5, 240, VERM)
    dx, dy = tremer(t, Wt('pior', 346.8), 14); return deslocar(f, dx, dy)
def EB_robinho(t, tl):  # "O Robinho, o craque que voltou para jogar ao lado do Neymar em 2010."
    t1 = Wt('voltou', 350.0)
    if t < t1: return txt(fotov(F07, tl, 2.0, 0.5, 0.2), t, 348.2, 'ROBINHO', H * 0.82, 220, BRANCO)
    return vid('V04', 360.0, t - t1, 3.0)
def EC_condenado(t, tl):  # "Ele foi condenado na Itália por estupro coletivo, num crime de 2013."
    f = sombrio(F38, tl, 4.8, 0.55, 0.35)
    f = carimbo(f, t, Wt('condenado', 353.4), 'CONDENADO', W * 0.2, -H * 0.05, -8, 140)
    return maquina(f, t, Wt('crime', 355.9), 'JUSTIÇA ITALIANA  -  CRIME DE 2013', 1000, 34, BRANCO)
def ED_pena(t, tl):  # "Desde março de 2024, cumpre no Brasil uma pena de 9 anos de prisão."
    f = fotov(P04, tl, 5.4, 0.5, 0.5)
    f = txt(f, t, 357.74, 'MARÇO DE 2024', H * 0.18, 120, BRANCO)
    return txt(f, t, Wt('9', 361.0), '9 ANOS DE PRISÃO', H * 0.55, 200, VERM)
def EE_grades(t, tl):  # "Um dos maiores talentos daquela geração terminou a carreira atrás das grades."
    f = sombrio(F07, tl, 5.3, 0.5, 0.2, 0.75)
    f = grades(f, (t - Wt('grades', 366.0) + 0.4) / 0.6) if t >= Wt('grades', 366.0) - 0.4 else f
    return txt(f, t, Wt('talentos', 363.9), 'UM DOS MAIORES TALENTOS', H * 0.85, 110)

# ---- bloco 8: Neymar ----
def FA_menino(t, tl):  # "E o menino que começou tudo isso?"
    f = fotov(F03, tl, 2.1, 0.56, 0.25)
    return txt(f, t, Wt('menino', 369.0), 'E O MENINO?', H * 0.82, 170, AMAR)
def FB_mundo(t, tl):  # "O Neymar rodou o mundo. Barcelona, PSG, Al-Hilal."
    f = kraft(tl, 4.5)
    f = gigante(f, t, Wt('rodou', 371.2), 'RODOU O MUNDO', 0, -380, 100, PRETO, 0.03)
    for (img, x, a, w, ap, e) in [(F39, -560, -5, 'barcelona', 372.0, 'barca'), (F40, 0, 3, 'psg', 373.1, 'psg'),
                                   (F41, 560, -3, 'al', 373.6, 'alhilal')]:
        ti = Wt(w, ap)
        f = cair(f, t, ti, polaroid(img, 480, '', a, 0.5, 0.25), x, 60, a)
        f = cair(f, t, ti + 0.1, E[e], x + 150, 280, 0, 0.8)
    return f
def FC_volta(t, tl):  # "Em 2025, voltou para casa, num Santos que lutava para não cair e ajudou o time a escapar da Série B."
    t1 = Wt('ajudou', 379.0)
    if t < t1:
        f = vid('V15', 2040.0, tl, 4.5)
        f = txt(f, t, 375.01, '2025', H * 0.18, 150, BRANCO, x=W * 0.2)
        return legenda(f, t, Wt('casa', 376.6), 'VILA BELMIRO')
    f = vid('V16', 10.3, t - t1, 2.4)
    return txt(f, t, Wt('serie', 380.9), 'ESCAPOU DA SÉRIE B', H * 0.85, 140, AMAR)
def FD_liberta(t, tl):  # "Em 2026, o Santos terminou o Brasileirão em sétimo e garantiu vaga na Libertadores de 2027."
    f = papel(tl, 7.3)
    f = cair(f, t, Wt('brasileirao', 384.8), E['brasileirao'], -520, -40, -4)
    f = gigante(f, t, Wt('setimo', 385.7), '7º', -80, -40, 320, PRETO, 0.05)
    f = cair(f, t, Wt('libertadores', 387.2), E['liberta'], 470, -40, 4)
    return gigante(f, t, Wt('2027', 388.0), 'LIBERTADORES 2027', 0, 300, 100, VERM, 0.03)
def FE_numeros(t, tl):  # "Neymar terminou o ano com 22 participações em gols em 33 jogos."
    f = escuro(seq(389.09, t, [(2.4, 'V16', 206.0), (2.44, 'V16', 31.0)]), 0.7)
    t1 = Wt('22', 390.8); t2 = Wt('33', 392.6)
    f = contador(f, t, t1, t1 + 0.6, 0, 22, -W * 0.2, -H * 0.05, 260, AMAR) if t >= t1 else f
    f = txt(f, t, t1 + 0.2, 'PARTICIPAÇÕES EM GOLS', H * 0.68, 70, BRANCO, x=W * 0.3)
    f = contador(f, t, t2, t2 + 0.5, 0, 33, W * 0.22, -H * 0.05, 260, BRANCO) if t >= t2 else f
    return txt(f, t, t2 + 0.2, 'JOGOS', H * 0.68, 70, BRANCO, x=W * 0.72)
def FF_renovou(t, tl):  # "E no dia 21 de dezembro, renovou até o fim de 2027."
    f = fotov(F42b, tl, 5.1, 0.45, 0.3)
    f = maquina(f, t, Wt('21', 394.9), '21 DE DEZEMBRO', 80, 40, BRANCO)
    return txt(f, t, Wt('renovou', 396.4), 'RENOVOU ATÉ 2027', H * 0.84, 150, AMAR)

# ---- bloco 9: o reencontro ----
def GA_sozinho(t, tl):  # "Só que ele não quer voltar sozinho."
    f = fotov(F42, tl, 1.9, 0.5, 0.4)
    return txt(f, t, Wt('sozinho', 400.2), 'SOZINHO?', H * 0.82, 200, AMAR)
def GB_lembra(t, tl):  # "Lembra do Ganso?"
    f = fotov(F09, tl, 1.1, 0.5, 0.3, s0=1.1, s1=1.2)
    return txt(f, t, 400.9, 'LEMBRA DO GANSO?', H * 0.82, 160, BRANCO)
def GC_saida(t, tl):  # "No dia 11 de dezembro, o Fluminense anunciou a saída dele depois de 8 anos, 341 jogos e 30 gols."
    f = kraft(tl, 8.3)
    f = maquina(f, t, 402.0, '11 DE DEZEMBRO', 110, 34, PRETO)
    f = deslizar(f, t, 402.3, polaroid(F15, 540, 'Ganso, Fluminense', -4, 0.5, 0.32), -480, 30, -4)
    f = cair(f, t, Wt('fluminense', 403.0), E_FLU, -150, -260, 6, 0.6)
    f = carimbo(f, t, Wt('saida', 404.4), 'SAIU', -480, 330, -8, 110)
    t1, t2, t3 = Wt('8', 405.6), Wt('341', 407.0), Wt('30', 408.4)
    f = contador(f, t, t1, t1 + 0.4, 0, 8, 200, -150, 170, PRETO, '{:d} ANOS')
    f = contador(f, t, t2, t2 + 0.7, 0, 341, 380, 30, 170, VERM, '{:d} JOGOS')
    return contador(f, t, t3, t3 + 0.5, 0, 30, 260, 210, 170, PRETO, '{:d} GOLS')
def GD_recusou(t, tl):  # "Segundo a imprensa, a renovação não saiu porque ele recusou a redução salarial oferecida pelo clube."
    f = fotov(P03, tl, 5.7, 0.5, 0.5, s0=1.1, s1=1.2)
    f = maquina(f, t, 410.3, 'SEGUNDO A IMPRENSA', 80, 40, BRANCO)
    f = carimbo(f, t, Wt('recusou', 413.0), 'RECUSOU', -W * 0.15, 0, -8, 140)
    return txt(f, t, Wt('reducao', 413.6), 'REDUÇÃO SALARIAL', H * 0.85, 130, AMAR)
def GE_contato(t, tl):  # "E o Santos já fez o primeiro contato."
    f = papel(tl, 2.9)
    f = cair(f, t, Wt('santos', 416.4), E['santos'], -300, 0, -4, 1.3)
    return postit(f, t, Wt('primeiro', 417.4), ['PRIMEIRO', 'CONTATO'], 330, 0, 4, 400)
def GF_convite(t, tl):  # "O próprio Neymar convidou o amigo para jogar com ele de novo."
    f = fotov(F44, tl, 3.5, 0.5, 0.45)
    return txt(f, t, Wt('convidou', 420.0), 'O CONVITE', H * 0.85, 170, AMAR)
def GG_assinado(t, tl):  # "Mas atenção, até agora nada foi assinado."
    f = sombrio(P03, tl, 3.2, 0.5, 0.5, 0.7)
    f = txt(f, t, 422.26, 'ATENÇÃO', H * 0.2, 130, AMAR)
    return carimbo(f, t, Wt('nada', 424.0), 'NADA ASSINADO', 0, H * 0.05, -8, 150)
def GH_salario(t, tl):  # "O salário ainda precisa caber nas contas do Santos."
    f = papel(tl, 3.0)
    f = postit(f, t, Wt('salario', 425.7), ['SALÁRIO?'], -320, 0, -5, 400)
    return cair(f, t, Wt('contas', 427.3), E['santos'], 320, 0, 4, 1.2)
def GI_vila(t, tl):  # "Se der certo, 15 anos depois, a dupla que encantou o Brasil em 2010 volta a jogar junta na Vila Belmiro."
    t1 = Wt('volta', 433.0)
    if t < t1:
        f = fotov(F02, tl, 4.8, 0.5, 0.32)
        return txt(f, t, Wt('15', 429.5), '15 ANOS DEPOIS', H * 0.82, 160, AMAR)
    f = fotov(P01, t - t1, 3.6, 0.5, 0.5)
    return legenda(f, t, Wt('vila', 435.0), 'VILA BELMIRO')

# ---- bloco 10: fecho ----
TODOS = [(F03, 'Neymar'), (F09, 'Ganso'), (F06, 'Danilo'), (F20, 'Alex'), (F24, 'Felipe'),
         (F26, 'Alan'), (F28, 'André'), (F30, 'Wesley'), (F32, 'Arouca'), (F33, 'Zé Love'), (F35, 'Rafael'), (F07, 'Robinho')]
POL_T = [polaroid(img, 250, n, 0, 0.72 if img is F28 else (0.33 if img is F30 else 0.5), 0.3) for img, n in TODOS]
def HA_destinos(t, tl):  # "Um time, dois meninos da Vila e 15 destinos completamente diferentes."
    f = cortica(tl, 5.6)
    for i, p in enumerate(POL_T):
        x = -700 + (i % 6) * 280; y = -270 + (i // 6) * 540
        f = cair(f, t, 436.6 + i * 0.25, p, x, y, (-5, 3, -2, 4, -4, 2)[i % 6])
    return gigante(f, t, Wt('destinos', 439.5), '15 DESTINOS', 0, 0, 180, VERM, 0.04)
def HB_quem(t, tl):  # "Teve quem virou seleção, quem sumiu e quem foi preso."
    t1 = Wt('quem', 443.6); t2 = Wt('quem', 444.6)
    if t < t1: return txt(fotov(F23, tl, 1.5, 0.5, 0.3), t, 442.15, 'SELEÇÃO', H * 0.82, 200, AMAR)
    if t < t2: return txt(sombrio(F31, t - t1, 1.0, 0.72, 0.4), t, t1, 'SUMIU', H * 0.82, 200, BRANCO)
    return txt(sombrio(F38, t - t2, 1.2, 0.55, 0.35), t, t2, 'PRESO', H * 0.82, 200, VERM)
def HC_onde(t, tl):  # "E se o Ganso voltar, a história pode terminar onde começou."
    t1 = Wt('a', 447.3)
    if t < t1: return fotov(F44, tl, 1.7, 0.5, 0.45)
    f = fotov(P01, t - t1, 2.3, 0.5, 0.5, s0=1.12, s1=1.2)
    return txt(f, t, Wt('onde', 448.4), 'ONDE TUDO COMEÇOU', H * 0.82, 150, AMAR)
def HD_comenta(t, tl):  # "Agora me conta nos comentários. Quem daqueles Santos tinha mais futuro e não vingou?"
    f = escuro(vid('V04', 102.0, tl, 5.0), 0.5)
    f = txt(f, t, 449.6, 'COMENTA AÍ', H * 0.3, 140, BRANCO)
    return txt(f, t, Wt('vingou', 453.6) - 1.2, 'QUEM NÃO VINGOU?', H * 0.55, 190, AMAR)
def HE_fim(t, tl):  # "Deixe o like, se inscreve e até o próximo vídeo."
    f = escuro(vid('V17', 120.0, tl, 3.6), 0.85)
    return inscreva(f, tl)

PLANOS = [(0.00, 1.18, A_escuta), (1.18, 5.50, B_2011), (5.50, 7.26, C_campeao), (7.26, 10.82, D_meninos),
          (10.82, 14.14, E_15anos), (14.14, 17.74, F_copa), (17.74, 19.74, G_reality), (19.74, 22.36, H_clube),
          (22.36, 23.54, I_preso), (23.54, 28.96, J_ganso), (28.96, 32.71, K_vila), (32.71, 39.49, L_promessa),
          (39.49, 43.15, M_inscreve), (43.15, 47.47, N_volta), (47.47, 51.95, O_pelada), (51.95, 53.39, P_neymar),
          (53.39, 55.65, Q_ganso), (55.65, 56.95, R_andre), (56.95, 58.75, S_meio), (58.75, 63.21, T_robinho)]
_INI = [(63.21, U_goleada), (65.61, V_dez), (69.47, W_titulos), (72.73, X_2011), (76.43, Y_final), (79.83, Z_ida),
        (82.05, AA_casa), (84.35, AB_gol), (92.67, AC_danilo), (99.33, AD_nome), (101.49, AE_tri), (105.14, AF_decada),
        (109.34, AG_soque), (111.59, BA_cara), (115.57, BB_ganso), (117.33, BC_lesao), (122.75, BD_meses), (125.09, BE_briga),
        (132.47, BF_milan), (137.69, BG_nunca), (140.05, BH_spfc), (143.77, BI_europa), (147.21, BJ_sevilla), (150.15, BK_travou),
        (152.15, BL_motivos), (155.37, BM_amiens), (158.75, BN_fim), (160.05, BO_flu), (165.29, BP_idolo), (172.03, BQ_susto),
        (175.37, BR_coracao), (179.51, BS_voltou), (182.83, BT_guarda), (186.84, CA_lembra), (189.76, CB_porto), (194.88, CC_real),
        (199.34, CD_juve), (203.86, CE_fla), (207.48, CF_copa), (213.87, CG_alex), (219.21, CH_liberta), (223.77, CI_porto2),
        (227.39, CJ_juve2), (233.23, CK_hoje), (236.05, CL_juntos), (242.56, CM_unicos), (244.70, CN_felipe), (251.78, CO_alan),
        (257.27, DA_nem), (259.37, DB_andre), (262.97, DC_kiev), (268.15, DD_naodeu), (270.09, DE_rodou), (280.85, DF_parou),
        (283.89, DG_saf), (289.76, DH_wesley), (296.68, DI_desceu), (302.88, DJ_arouca), (308.60, DK_ultimo), (315.00, DL_zelove),
        (321.48, DM_asia), (324.84, DN_fazenda), (333.11, DO_rafael), (343.48, EA_pior), (348.20, EB_robinho), (352.94, EC_condenado),
        (357.74, ED_pena), (363.12, EE_grades), (368.45, FA_menino), (370.57, FB_mundo), (375.01, FC_volta), (381.83, FD_liberta),
        (389.09, FE_numeros), (393.93, FF_renovou), (399.02, GA_sozinho), (400.90, GB_lembra), (402.00, GC_saida),
        (410.30, GD_recusou), (416.00, GE_contato), (418.84, GF_convite), (422.26, GG_assinado), (425.44, GH_salario),
        (428.38, GI_vila), (436.59, HA_destinos), (442.15, HB_quem), (445.69, HC_onde), (449.59, HD_comenta), (454.53, HE_fim)]
PLANOS += [(a, (_INI[k + 1][0] if k + 1 < len(_INI) else DUR + 0.1), fn) for k, (a, fn) in enumerate(_INI)]

def quadro(t, i=0):
    tela()
    for a, b, fn in PLANOS:
        if a <= t < b: return acabar_logo(fn(t, t - a), t, i)
    a, b, fn = PLANOS[-1]; return acabar_logo(fn(t, t - a), t, i)

if __name__ == '__main__':
    arg = sys.argv[3] if len(sys.argv) > 3 else ''
    n = int(DUR * FPS)
    if arg == 'eventos':
        for a, b, fn in PLANOS:
            t = a
            while t < b:
                tela(); fn(t, t - a); t += 0.25
        json.dump(sorted(EVENTOS), open(OUT, 'w')); print(len(EVENTOS), 'eventos'); sys.exit()
    if arg.startswith('parte:'):
        _, a, b = arg.split(':'); idx = range(int(a), min(int(b), n))
    elif arg:
        for ts in arg.split(','):
            Image.fromarray(quadro(float(ts))).save(f'{OUT}_{ts}.jpg', quality=88)
        sys.exit()
    else: idx = range(n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for k, i in enumerate(idx):
        p.stdin.write(quadro(tempo(i), i).tobytes())
        if k % 300 == 0: print(f'{k}/{len(idx)}', flush=True)
    p.stdin.close(); p.wait()
