"""Vídeo "E se o Messi fosse brasileiro?" (Canetando), no estilo híbrido aprovado (imagem real + colagem).
Prévia: 0:00-1:17 (gancho, CTA e "quem já estava no Brasil").
Uso:
  python3 video.py recortes <saida.mp4> parte:i:j     (render de um trecho, em quadros)
  python3 video.py recortes <saida.json> eventos       (lista de SFX para o áudio)
  python3 video.py recortes <saida> t1,t2,...          (quadros soltos)
"""
import sys, json, subprocess
import motor_colagem as v2
import motor_hibrido as v3
from motor_colagem import *

DUR = 77.5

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
def ft(n): return _com3d(foto(f'fotos/{n}.jpg'), n)
def ai(n): return _com3d(foto(f'ia/{n}.jpg'), n)

def legenda(f, t, t0, txt, sub=None, x=None, y=880):
    """Rótulo caixa amarela + faixa preta, CENTRALIZADO na tela (pedido do usuário); abre do centro para os lados."""
    if t < t0: return f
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
A_AFA = alto('logos/afa.png', 300); A_CBF = alto('logos/cbf.webp', 300)
A_AFA_P = alto('logos/afa.png', 220); A_CBF_P = alto('logos/cbf.webp', 220)
COPAS = [alto(f'logos/copa_{a}.png', 250) for a in (2006, 2010, 2014, 2018, 2022, 2026)]
F02, F03, F05, F08, F11, F12, F13, F14, F16 = [ft(n) for n in (
    'F02_messi_comemora_barca', 'F03_messi_crianca_newells', 'F05_messi_banco_2006', 'F08_messi_taca_2022',
    'F11_ronaldo', 'F12_ronaldinho', 'F13_kaka', 'F14_adriano', 'F16_neymar_santos')]
P01, P05, P08 = ai('P01_campinho'), ai('P05_entra_2006'), ai('P08_maracana_final_2014')
POLS = [(polaroid(F11, 400, 'Ronaldo', fx=0.47, fy=0.2), -640, -40, -6), (polaroid(F12, 400, 'Ronaldinho', fx=0.52, fy=0.22), -215, 40, 4),
        (polaroid(F13, 400, 'Kaká', fx=0.56, fy=0.2), 215, -40, -3), (polaroid(F14, 400, 'Adriano', fx=0.56, fy=0.18), 640, 40, 5)]
POL_KAKA = polaroid(F13, 520, 'Kaká, 2007', ang=-4, fx=0.56, fy=0.2)

# ================= bloco 1: gancho =================
def A_final(t, tl):  # 0.00-3.26 "Escuta isso. Copa do mundo, final."  Messi na final (P&B: a cor só volta no "amarela")
    f = vid('V18', 116.0, tl, 3.3, pbk=1.0)
    f = desfocar(f, 18 * (1 - ocub(tl / 0.3)))
    return legenda(f, t, 1.12, 'COPA DO MUNDO', 'A FINAL')

def B_bola(t, tl):  # 3.26-5.96 "O camisa 10 pega a bola, olha pro goleiro e bate."
    return seq(3.26, t, [(1.7, 'V18', 119.0), (0.76, 'V18', 122.2), (0.3, 'V18', 124.0)], pbk=1.0)

def C_gol(t, tl):  # 5.96-7.62 "GOL!"
    f = vid('V18', 124.6, tl, 1.7, pbk=1.0)
    f = flash(f, t, 6.74, 0.22, 0.8)
    f = texto_tela(f, t, 6.74, 'GOL!', H * 0.5, 340, BRANCO, passo=0.04)
    dx, dy = tremer(t, 6.74, 20); return deslocar(f, dx, dy)

def D_explode(t, tl):  # 7.62-9.18 "O estádio explode."
    return seq(7.62, t, [(0.9, 'V18', 131.0), (0.66, 'V18', 132.2)], pbk=1.0)

def E_azul(t, tl):  # 9.18-11.22 "Só que a camisa não é azul e branca"
    f = fcheia(F08, tl, 2.1, 0.48, 0.3)
    f = escuro(f, 0.75)
    f = texto_tela(f, t, 10.22, 'AZUL E BRANCA', H * 0.82, 160, BRANCO)
    return tracar(f, t, 10.9, [(-560, 300), (560, 330)], 0.25, VERM, 16)

def F_amarela(t, tl):  # 11.22-12.48 "é amarela."
    f = fundo_br(tl, 1.3)
    f = gigante(f, t, 11.30, 'AMARELA', W * 0.27, H * 0.5, 230, AMAR, 0.04, mundo=False, sombra=True)
    f = subir(f, t, 11.22, grande('F01_messi_amarelo', 1000), W * 0.68, 1000)
    return flash(f, t, 11.22, 0.25, 0.9)

def G_imagina(t, tl):  # 12.48-15.80 "Imagina um mundo onde o Lionel Messi nasceu no Brasil."
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.3, 0, 0, 1.05)])
    f = maquina(f, t, 12.50, 'E SE...')
    f = gigante(f, t, 12.48, 'E SE O MESSI', 0, -300, 130, PRETO, 0.03)
    f = cair(f, t, 13.72, A_AFA, -460, 60, -5)
    f = tracar(f, t, 14.32, [(-590, -90), (-330, 210)], 0.15, VERM, 14)
    f = tracar(f, t, 14.47, [(-330, -90), (-590, 210)], 0.15, VERM, 14)
    f = cair(f, t, 14.90, A_CBF, 460, 60, 5)
    f = circulo(f, t, 15.30, 460, 60, 190, 190, 0.35, VERDE)
    return gigante(f, t, 14.90, 'NASCEU NO BRASIL?', 0, 370, 100, VERDE, 0.03)

def H_garoto(t, tl):  # 15.80-17.42 "O mesmo garoto baixinho"
    return fcheia(F03, tl, 1.6, 0.43, 0.18)

def I_canhota(t, tl):  # 17.42-18.70 "a mesma canhota"
    f = vid('V25', 132.0, tl, 1.3)
    return f

def J_bola(t, tl):  # 18.70-21.16 "a mesma cabeça baixa conduzindo a bola"
    return fcheia(P01, tl, 2.5, 0.33, 0.38)

def K_fronteira(t, tl):  # 21.16-23.92 "Só que nascido do lado de cá da fronteira."
    f = cena(tl, 'kraft', [(0, -60, 0, 1.0), (2.8, 60, 0, 1.03)])
    f = maquina(f, t, 21.18, 'DO LADO DE CÁ DA FRONTEIRA')
    f = cair(f, t, 21.16, A_AFA_P, -520, -20, -5)
    f = gigante(f, t, 21.3, 'ARGENTINA', -520, 220, 80, PRETO, 0.02)
    f = tracar(f, t, 22.90, [(0, -330), (0, -110), (0, 110), (0, 330)], 0.3, VERM, 9)
    f = cair(f, t, 22.40, A_CBF_P, 520, -20, 5)
    f = gigante(f, t, 22.58, 'BRASIL', 520, 220, 90, VERDE, 0.03)
    return tracar(f, t, 23.2, [(-300, -250), (300, -250)], 0.3, VERDE, 9, seta=True)

def L_linha(t, tl):  # 23.92-28.48 "Essa é uma das linhas do tempo mais malucas que dá pra imaginar."
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (4.6, 40, 0, 1.04)])
    f = maquina(f, t, 23.94, 'VOU TE FALAR')
    f = tracar(f, t, 23.92, [(-820, 80), (820, 80)], 0.4, PRETO, 8, seta=True)
    for i, a in enumerate((2006, 2010, 2014, 2018, 2022, 2026)):
        x = -700 + i * 280; t0 = 24.1 + i * 0.25
        f = gigante(f, t, t0, str(a), x, 190, 80, PRETO, 0.02)
        f = tracar(f, t, t0, [(x, 55), (x, 105)], 0.08, VERM, 10)
    f = gigante(f, t, 26.64, 'A MAIS MALUCA', 0, -200, 190, VERM, 0.04)
    return f

def M_ultima(t, tl):  # 28.48-32.80 "Porque o Brasil ganhou a última bola de ouro em 2007."
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (4.3, 0, 0, 1.05)])
    f = maquina(f, t, 28.50, 'A ÚLTIMA BOLA DE OURO DO BRASIL')
    f = deslizar(f, t, 28.48, POL_KAKA, -380, 40, -4, -60, 60)
    f = gigante(f, t, 31.44, '2007', 400, -20, 330, VERM, 0.05)
    return gigante(f, t, 30.46, 'BOLA DE OURO', 400, 220, 90, PRETO, 0.03)

def N_oito(t, tl):  # 32.80-35.54 "E esse cara sozinho tem oito."
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (2.7, 0, 0, 1.03)])
    f = subir(f, t, 32.80, grande('F25_messi_bola_de_ouro', 980), W * 0.29, 980)
    f = contador(f, t, 33.40, 34.38, 0, 8, 520, -80, 480, BRANCO)
    f = gigante(f, t, 34.44, 'BOLAS DE OURO', 540, 250, 88, AMAR, 0.03)
    dx, dy = tremer(t, 34.38, 22); return deslocar(f, dx, dy)

def O_copas(t, tl):  # 35.54-41.28 "Hoje a gente vai passar Copa por Copa, de 2006 até 2026."
    f = cena(tl, 'papel', [(0, -60, 0, 1.0), (3.0, 0, 0, 1.0), (5.7, 60, 0, 1.03)])
    f = maquina(f, t, 35.56, 'HOJE')
    f = gigante(f, t, 35.56, 'COPA POR COPA', 0, -320, 140, PRETO, 0.03)
    for i, a in enumerate(COPAS):
        x = -700 + i * 280
        f = cair(f, t, 38.24 + i * 0.26, a, x, 30, (-5, 3, -2, 4, -3, 2)[i], 1.0)
    f = rotulo_mundo(f, t, 38.24, marca_texto('2006', 70), -700, 230, -2)
    f = rotulo_mundo(f, t, 39.58, marca_texto('2026', 70), 700, 230, 2)
    return tracar(f, t, 40.0, [(-600, 300), (600, 300)], 0.4, VERM, 9, seta=True)

def rotulo_mundo(f, t, t0, rgba, x, y, ang=0):
    if t < t0: return f
    return por(f, rgba, x, y, 1.0, ang, cl((t - t0) / 0.1))

def P_verdade(t, tl):  # 41.28-43.56 "Primeiro, o que aconteceu de verdade."
    return fcheia(F05, tl, 2.3, 0.48, 0.22)

def Q_muda(t, tl):  # 43.56-47.02 "E depois, o que muda quando o Messi veste a amarelinha."
    return fcheia(P05, tl, 3.5, 0.55, 0.3)

def R_aviso(t, tl):  # 47.02-49.76 "E já te aviso, nem tudo dá certo."
    f = escuro(fcheia(P08, tl, 2.7, 0.5, 0.45, pbk=0.6), 0.6)
    f = texto_tela(f, t, 48.14, 'NEM TUDO', H * 0.30, 170, BRANCO)
    f = texto_tela(f, t, 48.72, 'DÁ CERTO', H * 0.50, 230, VERM)
    return f

def S_inscreve(t, tl):  # 49.76-56.04 like + inscrição
    # vídeo sempre rodando atrás do pedido de inscrição (pedido do usuário)
    # só o vídeo + botão de inscrição, sem foto nem PNG (pedido do usuário)
    f = escuro(vid('V18', 131.0, tl, 6.4), 0.8)
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 0.6) * fps), len(fr) - 1)]
    return colar(f, chroma(q), W / 2, H / 2 + 240, 0.85)

# ================= bloco 2: quem já estava no Brasil =================
def T_epoca(t, tl):  # 56.04-59.96 "Agora, pensa em quem já estava jogando no Brasil nessa época."
    f = cena(tl, 'cortica', [(0, -60, 0, 1.0), (4.0, 60, 0, 1.04)])
    f = maquina(f, t, 56.06, 'SELEÇÃO BRASILEIRA, ANOS 2000', 46, 26, (30, 20, 14))
    for i, (p, x, y, a) in enumerate(POLS):
        f = cair(f, t, 56.04 + i * 0.32, p, x, y, a, 1.0)
    return f

def U_ronaldo(t, tl):  # 59.96-61.54
    return legenda(fcheia(F11, tl, 1.6, 0.47, 0.18), t, 60.1, 'RONALDO FENÔMENO')

def V_ronaldinho(t, tl):  # 61.54-65.56
    return legenda(fcheia(F12, tl, 4.0, 0.52, 0.2), t, 61.66, 'RONALDINHO GAÚCHO', 'BOLA DE OURO 2005')

def W_kaka(t, tl):  # 65.56-68.30
    return legenda(fcheia(F13, tl, 2.7, 0.56, 0.19), t, 65.66, 'KAKÁ', 'BOLA DE OURO 2007')

def X_adriano(t, tl):  # 68.30-70.40
    return legenda(fcheia(F14, tl, 2.1, 0.56, 0.15), t, 68.46, 'ADRIANO', 'O IMPERADOR')

def Y_robinho(t, tl):  # 70.40-72.72
    f = vid('V23', 2.0, tl, 2.4)
    return legenda(f, t, 70.52, 'ROBINHO', 'PEDALANDO NA VILA BELMIRO')

def Z_neymar(t, tl):  # 72.72-77.50
    f = fcheia(F16, tl, 4.8, 0.43, 0.2)
    return legenda(f, t, 74.92, 'NEYMAR', 'AINDA NEM TINHA ESTREADO')

PLANOS = [
    (0.00, 3.26, A_final), (3.26, 5.96, B_bola), (5.96, 7.62, C_gol), (7.62, 9.18, D_explode),
    (9.18, 11.22, E_azul), (11.22, 12.48, F_amarela), (12.48, 15.80, G_imagina), (15.80, 17.42, H_garoto),
    (17.42, 18.70, I_canhota), (18.70, 21.16, J_bola), (21.16, 23.92, K_fronteira), (23.92, 28.48, L_linha),
    (28.48, 32.80, M_ultima), (32.80, 35.54, N_oito), (35.54, 41.28, O_copas), (41.28, 43.56, P_verdade),
    (43.56, 47.02, Q_muda), (47.02, 49.76, R_aviso), (49.76, 56.04, S_inscreve), (56.04, 59.96, T_epoca),
    (59.96, 61.54, U_ronaldo), (61.54, 65.56, V_ronaldinho), (65.56, 68.30, W_kaka), (68.30, 70.40, X_adriano),
    (70.40, 72.72, Y_robinho), (72.72, 77.50, Z_neymar),
]
for (a, b, _), (c, d, _) in zip(PLANOS, PLANOS[1:]): assert b == c, (b, c)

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
