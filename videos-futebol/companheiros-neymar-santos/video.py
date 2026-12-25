"""Vídeo "O que aconteceu com os companheiros do Neymar no Santos?" (Canetando), estilo híbrido aprovado.
Prévia: 0:00-1:03 (gancho, CTA e o time de 2010).
Uso:
  python3 video.py recortes <saida.mp4> parte:i:j     (render de um trecho, em quadros)
  python3 video.py recortes <saida.json> eventos       (lista de SFX para o áudio)
  python3 video.py recortes <saida> t1,t2,...          (quadros soltos)
"""
import sys, json, subprocess
import motor_colagem as v2
import motor_hibrido as v3
from motor_colagem import *

DUR = 63.21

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

def cheio(nome, ini, tl, dur=3.0, quente=1.0, pbk=0.0):
    q = cobre(quadro_de(nome, ini, tl, dur + 0.3))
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
    for p, a, b in PAL:
        if a >= apos - 0.05 and _n(p) == w: return round(a, 2)
    raise KeyError((w, apos))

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
    f = escuro(card('V17', 62.0, tl, 3.8), 0.85)
    return inscreva(f, tl)

# ================= bloco 3: o time de 2010 =================
def N_volta(t, tl):  # "Para entender o tamanho dessa história, volta comigo para 2010."
    f = lousa(tl, 4.4)
    f = gigante(f, t, 43.17, 'VOLTA COMIGO', 0, -200, 140, BRANCO, 0.03)
    return contador(f, t, Wt('volta', 45.0), Wt('2010', 45.5) + 0.4, 2026, 2010, 0, 90, 300, AMAR)
def O_pelada(t, tl):  # "O Santos tinha um time de garotos que jogava como se estivesse numa pelada de rua."
    return cseq(47.47, t, [(1.5, 'V04', 240.0), (1.5, 'V04', 288.0), (1.48, 'V04', 372.0)])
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
    return card('V04', 360.0, t - Wt('voltou', 60.0), 3.0)

PLANOS = [(0.00, 1.18, A_escuta), (1.18, 5.50, B_2011), (5.50, 7.26, C_campeao), (7.26, 10.82, D_meninos),
          (10.82, 14.14, E_15anos), (14.14, 17.74, F_copa), (17.74, 19.74, G_reality), (19.74, 22.36, H_clube),
          (22.36, 23.54, I_preso), (23.54, 28.96, J_ganso), (28.96, 32.71, K_vila), (32.71, 39.49, L_promessa),
          (39.49, 43.15, M_inscreve), (43.15, 47.47, N_volta), (47.47, 51.95, O_pelada), (51.95, 53.39, P_neymar),
          (53.39, 55.65, Q_ganso), (55.65, 56.95, R_andre), (56.95, 58.75, S_meio), (58.75, 63.21, T_robinho)]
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
