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

# =====================================================================================
# ================= vídeo completo: 1:17 até o fim (aprovado o estilo da prévia) ======
# =====================================================================================
import unicodedata, re, functools
PAL = json.load(open(os.path.join(AQUI, 'palavras.json')))
def _n(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))
@functools.lru_cache(None)
def Wt(w, apos):
    """Início da palavra w na narração, a partir do tempo apos."""
    w = _n(w)
    for p, a, b in PAL:
        if a >= apos - 0.05 and _n(p) == w: return round(a, 2)
    raise KeyError((w, apos))

def esc(n, h=260): return alto(f'logos/{n}.png', h)
E = {n: esc(n) for n in ('afa', 'alemanha', 'franca', 'espanha', 'italia', 'holanda', 'belgica', 'croacia', 'chile', 'pequim_2008')}
E['cbf'] = alto('logos/cbf.webp', 260)
CP = {a: alto(f'logos/copa_{a}.png', 330) for a in (2006, 2010, 2014, 2018, 2022, 2026)}
F01B, F04, F07, F09, F10, F15, F17, F18, F19, F20, F21, F22, F23, F24 = [ft(n) for n in (
    'F01_messi_brasil', 'F04_messi_sub20_2005', 'F07_messi_chora_2016', 'F09_messi_chora_2026', 'F10_guardanapo',
    'F15_robinho_santos', 'F17_henry', 'F18_felipe_melo', 'F19_neymar_caido', 'F20_placar_7x1', 'F21_gotze',
    'F22_di_maria', 'F23_haaland', 'F24_messi_neymar_barca')]
P02, P03, P04, P06, P07, P09, P10, P11, P12 = [ai(n) for n in (
    'P02_consultorio', 'P03_menino_da_vila', 'P04_banco_2006', 'P06_holanda_2010', 'P07_tunel_mineirao_2014',
    'P09_belgica_2018', 'P10_penalti_croacia_2022', 'P11_sofa_2026', 'P12_camisa_vestiario')]
POL_F03 = polaroid(F03, 520, 'Rosário, 11 anos', ang=0, fx=0.43, fy=0.2)
POL_F10 = polaroid(F10, 760, 'dezembro de 2000', fx=0.5, fy=0.5)
POL_F01 = polaroid(F01B, 400, 'Messi', fx=0.62, fy=0.25)
POL_F02 = polaroid(F02, 520, 'Barcelona', fx=0.62, fy=0.2)
_tq = quadro_de('V11', 298.0, 0, 0.5)
POL_TACA = polaroid(_tq.copy(), 760, 'Maracanã, 2014', fx=0.5, fy=0.5)

def pilula(txt, cor_f=(250, 250, 250), cor_t=PRETO, tam=70):
    g = rotulo(txt, tam, F_COND, cor_t); h, w = g.shape[:2]
    im = Image.new('RGBA', (w + 90, h + 44), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w + 89, h + 43], radius=(h + 44) // 2, fill=cor_f + (255,))
    return com_sombra(alpha_over(np.array(im), np.pad(g, ((22, 22), (45, 45), (0, 0)))), 10, 4, 8, 0.5)
COMENTE = pilula('COMENTE AÍ')
def comente(f, t, t0, y=H - 160):
    if t < t0: return f
    EVENTOS.add(('papel', round(t0, 2), 0))
    k = oback((t - t0) / 0.3)
    return colar(f, COMENTE, W / 2, y, max(0.05, 0.4 + 0.6 * k), 0, cl((t - t0) / 0.1))

def cseq(t0, t, lista, larg=1500):
    """Cortes secos em card (vídeos com marca d'água grande de outro canal)."""
    tl = t - t0
    for d, nome, ini in lista:
        if tl < d: return card(nome, ini, tl, d + 0.2, larg)
        tl -= d
    d, nome, ini = lista[-1]; return card(nome, ini, d, d + 0.2, larg)

def cartela(t, tl, t0):
    """'Nessa linha do tempo': cartela verde/amarela que marca a hipótese."""
    f = fundo_br(tl, 2.0)
    f = texto_tela(f, t, t0, 'NESSA LINHA', H * 0.40, 150, BRANCO)
    f = texto_tela(f, t, t0 + 0.2, 'DO TEMPO', H * 0.60, 200, AMAR)
    return flash(f, t, t0, 0.2, 0.6)

def lousa(tl, dur): return cena(tl, 'lousa', [(0, 0, 0, 1.0), (dur, 0, 0, 1.04)])
def papel(tl, dur): return cena(tl, 'papel', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])
def kraft(tl, dur): return cena(tl, 'kraft', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])
def cortica(tl, dur): return cena(tl, 'cortica', [(0, -40, 0, 1.0), (dur, 40, 0, 1.04)])

def placar(f, t, t0, a, b, txt, y=0, cor=PRETO):
    f = cair(f, t, t0, E[a], -520, y, -4)
    f = cair(f, t, t0 + 0.2, E[b], 520, y, 4)
    return gigante(f, t, t0 + 0.35, txt, 0, y + 10, 210, cor, 0.05)

def messi_br(t, tl, t0, x=W * 0.68, alt=1000):
    f = fundo_br(tl, 3)
    return subir(f, t, t0, grande('F01_messi_amarelo', alt), x, alt)

# ---------------- bloco 3 (fim): o Messi na mistura ----------------
def a01(t, tl):  # 77.50 "Agora, você coloca o Messi nessa mistura."
    f = cortica(tl, 2.9)
    f = maquina(f, t, 77.52, 'SELEÇÃO BRASILEIRA, ANOS 2000', 46, 26, (30, 20, 14))
    for p, x, y, a in POLS: f = por(f, p, x * 0.95, y - 170, 0.78, a)
    f = cair(f, t, Wt('messi', 77.5), POL_F01, 0, 300, -2, 0.95)
    return circulo(f, t, Wt('mistura', 77.5), 0, 290, 250, 270, 0.35, VERM)
def a02(t, tl):  # 80.32 "Mesmo país, mesma geração e todo mundo querendo a camisa 10."
    f = fcheia(P12, tl, 4.2, 0.5, 0.45)
    return f
def a03(t, tl):  # 84.46 "Só que tem um problema que vem antes de tudo isso."
    f = lousa(tl, 3.2)
    f = gigante(f, t, 84.48, 'SÓ QUE...', 0, -120, 200, BRANCO, 0.05)
    return gigante(f, t, Wt('problema', 84.4), 'TEM UM PROBLEMA', 0, 140, 120, VERM, 0.03)
def a04(t, tl):  # 87.66 "E ele quase acabou com a carreira do Messi de verdade."
    return fcheia(F03, tl, 3.1, 0.43, 0.18, pbk=1.0)
def a05(t, tl):  # 90.78 deficiência no hormônio
    f = fcheia(P02, tl, 5.9, 0.3, 0.4)
    return legenda(f, t, Wt('deficiencia', 90.7), 'DEFICIÊNCIA DE HORMÔNIO', 'AOS 11 ANOS')
def a06(t, tl):  # 96.68 "O tratamento custava perto de mil dólares por mês."
    f = papel(tl, 3.4)
    f = maquina(f, t, 96.70, 'O TRATAMENTO')
    f = contador(f, t, Wt('mil', 96.6), Wt('mil', 96.6) + 0.7, 0, 1000, 0, -60, 300, VERM, 'US$ {:d}')
    return gigante(f, t, Wt('mes', 96.6), 'POR MÊS', 0, 210, 110, PRETO, 0.03)
def a07(t, tl):  # 100.08 "A família não tinha como pagar sozinha."
    f = kraft(tl, 2.5)
    f = deslizar(f, t, 100.08, POL_F03, -300, 0, -4)
    return carimbo(f, t, Wt('pagar', 100.0), 'SEM COMO PAGAR', 380, 0, -8, 100)
def a08(t, tl):  # 102.52 "E os clubes da Argentina não toparam bancar tudo."
    f = papel(tl, 3.2)
    f = cair(f, t, 102.54, E['afa'], -380, 0, -4, 1.2)
    f = gigante(f, t, Wt('clubes', 102.5), 'CLUBES ARGENTINOS', 300, -140, 100, PRETO, 0.03)
    return carimbo(f, t, Wt('toparam', 102.5), 'NÃO TOPARAM', 300, 90, -6, 110)
def a09(t, tl):  # 105.66 "Quem bancou foi o Barcelona."
    f = vid('V25', 64.5, tl, 2.4)
    return legenda(f, t, Wt('barcelona', 105.6), 'BARCELONA')
def a10(t, tl):  # 108.00 guardanapo
    f = kraft(tl, 5.8)
    f = deslizar(f, t, 108.0, POL_F10, -120, 20, -3)
    f = rotulo_mundo(f, t, Wt('dezembro', 108.0), marca_texto('DEZEMBRO DE 2000', 70), 520, -330, 3)
    f = circulo(f, t, Wt('guardanapo', 108.0), -120, -20, 400, 330, 0.4, VERM)
    return f
def a11(t, tl):  # 113.78 "O Messi muda para a Espanha com 13 anos."
    f = fcheia(F02, tl, 3.4, 0.62, 0.2)
    return legenda(f, t, Wt('espanha', 113.7), 'BARCELONA, ESPANHA', 'AOS 13 ANOS')
def a12(t, tl):  # 117.14 "E o resto você já sabe."
    return seq(117.14, t, [(0.55, 'V25', 132.0), (0.5, 'V25', 140.0), (0.6, 'V25', 68.0)])
def a13(t, tl):  # 118.70 "Nessa linha do tempo, ele é um garoto brasileiro com o mesmo problema."
    if tl < 1.5: return cartela(t, tl, 118.70)
    return fcheia(P01, tl - 1.5, 2.7, 0.33, 0.38)
def a14(t, tl):  # 122.86 "E aqui, o Brasil tem uma vantagem."
    f = fundo_br(tl, 2.4)
    f = cair(f, t, 122.88, E['cbf'], 0, -150, 0, 1.3)
    return texto_tela(f, t, Wt('vantagem', 122.8), 'UMA VANTAGEM', H * 0.78, 150, AMAR)
def a15(t, tl):  # 125.26 "Aqui, menino que joga bola, é descoberto cedo."
    return fcheia(P01, tl + 2.0, 5.5, 0.6, 0.38)
def a16(t, tl):  # 128.80 "Escolinha, futsal, peneira."
    f = papel(tl, 2.6)
    f = postit(f, t, Wt('escolinha', 128.7), ['ESCOLINHA'], -580, 0, -5, 440)
    f = postit(f, t, Wt('futsal', 128.7), ['FUTSAL'], 0, 0, 3, 440)
    return postit(f, t, Wt('peneira', 128.7), ['PENEIRA'], 580, 0, -3, 440)
def a17(t, tl):  # 131.38 "Com 12 anos, já tem empresário rondando."
    f = lousa(tl, 2.8)
    f = gigante(f, t, Wt('12', 131.3), '12 ANOS', 0, -100, 260, BRANCO, 0.05)
    return gigante(f, t, Wt('empresario', 131.3), 'E JÁ TEM EMPRESÁRIO', 0, 170, 100, AMAR, 0.025)
def a18(t, tl):  # 134.18 "Então, vamos imaginar que um clube brasileiro aposta nele."
    return fcheia(P03, tl, 3.6, 0.55, 0.3)
def a19(t, tl):  # 137.74 "Um time que tem fama de formar camisa 10."
    return vid('V24', 53.2, tl, 2.5)
def a20(t, tl):  # 140.20 "A Vila Belmiro já tinha dado o Robinho e o Diego."
    f = fcheia(F15, tl, 3.8, 0.4, 0.2)
    return legenda(f, t, Wt('vila', 140.1), 'VILA BELMIRO', 'ROBINHO E DIEGO')
def a21(t, tl):  # 144.02 "Ia dar o Neymar."
    return fcheia(F16, tl + 1.0, 3.0, 0.43, 0.2)
def a22(t, tl):  # 145.38 "O Messi vira menino da vila."
    f = fcheia(P03, tl + 1.5, 4.0, 0.55, 0.3)
    return legenda(f, t, Wt('menino', 145.3), 'MENINO DA VILA')
def a23(t, tl):  # 147.72 "E aqui tem uma coisa curiosa."
    f = lousa(tl, 2.0)
    return gigante(f, t, Wt('curiosa', 147.7), 'CURIOSO...', 0, 0, 230, AMAR, 0.05)
def a24(t, tl):  # 149.76 "Na vida real, quando o Messi tinha 17 anos, a Espanha tentou convocar ele."
    f = papel(tl, 5.2)
    f = maquina(f, t, 149.78, 'NA VIDA REAL')
    f = gigante(f, t, Wt('17', 149.7), '17 ANOS', -380, -40, 220, PRETO, 0.05)
    f = cair(f, t, Wt('espanha', 149.7), E['espanha'], 420, -40, 4, 1.2)
    return gigante(f, t, Wt('convocar', 149.7), 'QUERIA CONVOCAR', 420, 210, 80, VERM, 0.03)
def a25(t, tl):  # 155.00 "A Argentina correu e marcou um amistoso sub-20 às pressas..."
    f = fcheia(F04, tl, 6.0, 0.5, 0.3)
    return carimbo(f, t, Wt('pressas', 154.9), 'ÀS PRESSAS', 520, -300, -8, 110)
def a26(t, tl):  # 161.02 "Nessa linha do tempo, não tem disputa nenhuma."
    if tl < 1.5: return cartela(t, tl, 161.02)
    f = papel(tl, 3.0)
    f = por(f, E['espanha'], -380, 0, 1.0, -4)
    f = tracar(f, t, 162.6, [(-500, -120), (-260, 120)], 0.15, VERM, 14)
    f = tracar(f, t, 162.75, [(-260, -120), (-500, 120)], 0.15, VERM, 14)
    f = por(f, E['afa'], 380, 0, 1.0, 4)
    f = tracar(f, t, 163.0, [(260, -120), (500, 120)], 0.15, VERM, 14)
    return tracar(f, t, 163.15, [(500, -120), (260, 120)], 0.15, VERM, 14)
def a27(t, tl):  # 164.00 "Ele sempre foi nosso."
    f = messi_br(t, tl, 164.0)
    return gigante(f, t, Wt('nosso', 163.9), 'NOSSO', W * 0.27, H * 0.5, 230, AMAR, 0.04, mundo=False, sombra=True)

# ---------------- bloco 5: 2005-2006 ----------------
def b01(t, tl):  # 165.28 Mundial sub-20
    f = fcheia(F04, tl + 1.0, 8.0, 0.5, 0.3)
    return legenda(f, t, Wt('mundial', 165.2), 'MUNDIAL SUB-20 2005', 'MELHOR JOGADOR E ARTILHEIRO')
def b02(t, tl):  # 172.16 "No ano seguinte, com 18 anos, ele vai para a Copa da Alemanha."
    f = papel(tl, 4.2)
    f = gigante(f, t, Wt('18', 172.1), '18 ANOS', -420, -60, 200, PRETO, 0.05)
    f = cair(f, t, Wt('copa', 172.1), CP[2006], 420, -40, 3)
    return rotulo_mundo(f, t, Wt('alemanha', 172.1), marca_texto('ALEMANHA 2006', 70), 420, 210, -2)
def b03(t, tl):  # 176.34 "Na vida real, a Argentina cai nas quartas, nos pênaltis, contra os donos da casa."
    f = kraft(tl, 5.6)
    f = maquina(f, t, 176.36, 'NA VIDA REAL', 46, 26, (30, 20, 14))
    f = placar(f, t, Wt('argentina', 176.3), 'afa', 'alemanha', 'QUARTAS')
    return carimbo(f, t, Wt('penaltes', 176.3), 'NOS PÊNALTIS', 0, 260, -6, 100)
def b04(t, tl):  # 181.90 "E o Messi assiste tudo do banco."
    return fcheia(F05, tl, 2.6, 0.48, 0.22)
def b05(t, tl):  # 184.46 "O Brasil também cai nas quartas, 1-0 para França."
    f = kraft(tl, 3.7)
    return placar(f, t, 184.48, 'cbf', 'franca', '0 x 1')
def b06(t, tl):  # 188.14 "Falta do Zidane, gol do Henry, sozinho na segunda trave."
    f = fcheia(F17, tl, 3.8, 0.42, 0.25)
    return legenda(f, t, Wt('anri', 188.1), 'THIERRY HENRY', 'SOZINHO NA SEGUNDA TRAVE')
def b07(t, tl):  # 191.96 quadrado mágico
    f = cortica(tl, 6.5)
    f = gigante(f, t, Wt('quadrado', 191.9), 'QUADRADO MÁGICO', 0, -380, 110, PRETO, 0.03)
    xs = [(-640, -40), (-215, 40), (215, -40), (640, 40)]
    nomes = ['ronaldo', 'ronaldinho', 'caca', 'adriano']
    for i, (p, x, y, a) in enumerate(POLS):
        f = cair(f, t, Wt(nomes[i], 191.9), p, x, y, a)
    return f
def b08(t, tl):  # 198.44 "E não deu."
    f = cortica(tl, 1.0)
    for p, x, y, a in POLS: f = por(f, p, x, y, 1.0, a)
    f = pb(f, 0.85)
    return carimbo(f, t, 198.5, 'ELIMINADO', 0, 0, -8, 150)
def b09(t, tl):  # 199.42 "Nessa linha do tempo, o quadrado vira pentágono."
    if tl < 1.4: return cartela(t, tl, 199.42)
    f = cortica(tl, 3.2)
    pos = [(-560, 120), (-300, -250), (300, -250), (560, 120)]
    for (p, _, _, a), (x, y) in zip(POLS, pos): f = por(f, p, x, y, 0.72, a)
    f = cair(f, t, 200.9, POL_F01, 0, 300, 2, 0.8)
    pts = [(-300, -250), (300, -250), (560, 120), (0, 300), (-560, 120), (-300, -250)]
    f = tracar(f, t, 201.2, pts, 0.6, AMAR, 10)
    return gigante(f, t, Wt('pentagono', 199.4), 'PENTÁGONO', 0, -20, 150, AMAR, 0.04, stroke=4)
def b10(t, tl):  # 202.64 "Só que, sendo honesto, um Messi de 18 anos não ia ser titular nesse time."
    return fcheia(P04, tl, 5.5, 0.3, 0.3)
def b11(t, tl):  # 208.06 "Ele ia entrar no segundo tempo."
    return fcheia(P05, tl, 2.2, 0.55, 0.3)
def b12(t, tl):  # 210.18 "E é exatamente aí que pode mudar tudo."
    f = lousa(tl, 3.2)
    return gigante(f, t, Wt('mudar', 210.1), 'PODE MUDAR TUDO', 0, 0, 170, AMAR, 0.03)
def b13(t, tl):  # 213.36 "Contra uma França ... faz a jogada que ninguém esperava."
    return seq(213.36, t, [(1.6, 'V25', 120.0), (1.4, 'V25', 132.0), (1.2, 'V25', 140.0), (1.3, 'V25', 62.0)])
def b14(t, tl):  # 218.76 "Vamos dizer que o Brasil passa, mas o hexa ainda não vem."
    f = papel(tl, 4.3)
    f = cair(f, t, 218.78, CP[2006], -380, 0, -3)
    f = gigante(f, t, Wt('exa', 218.7), 'HEXA?', 380, -40, 260, PRETO, 0.05)
    return carimbo(f, t, Wt('vem', 220.5), 'AINDA NÃO', 380, 190, -8, 100)
def b15(t, tl):  # 223.06 "A Itália daquela Copa não tomava gol de ninguém."
    f = lousa(tl, 3.2)
    f = cair(f, t, 223.08, E['italia'], -420, 0, -3, 1.3)
    return gigante(f, t, Wt('gol', 223.0), 'NÃO TOMAVA GOL', 330, 0, 120, BRANCO, 0.03)
def b16(t, tl):  # 226.30 "O Messi sai da primeira Copa com a fama de o futuro."
    f = messi_br(t, tl, 226.3)
    return gigante(f, t, Wt('futuro', 226.2), 'O FUTURO', W * 0.26, H * 0.5, 210, AMAR, 0.04, mundo=False, sombra=True)

# ---------------- bloco 6: 2007-2010 ----------------
def c01(t, tl):  # 230.10 "Agora, tem um detalhe que pouca gente lembra."
    f = lousa(tl, 2.9)
    return gigante(f, t, Wt('detalhe', 230.0), 'UM DETALHE...', 0, 0, 200, BRANCO, 0.04)
def c02(t, tl):  # 232.96 Copa América 2007
    f = kraft(tl, 6.0)
    f = rotulo_mundo(f, t, Wt('copa', 232.9), marca_texto('COPA AMÉRICA 2007, FINAL', 70), 0, -300, -2)
    return placar(f, t, Wt('3', 232.9), 'cbf', 'afa', '3 x 0')
def c03(t, tl):  # 239.00 "E em 2008, nas Olimpíadas de Pequim, a Argentina devolve."
    f = papel(tl, 4.2)
    f = cair(f, t, Wt('olimpiadas', 238.9), alto('logos/pequim_2008.png', 380), 0, -40, 0)
    return legenda(f, t, Wt('pequim', 238.9), 'PEQUIM 2008', 'OLIMPÍADAS')
def c04(t, tl):  # 243.16 "3-0 no Brasil na semifinal."
    f = kraft(tl, 2.1)
    return placar(f, t, 243.18, 'afa', 'cbf', '3 x 0')
def c05(t, tl):  # 245.28 "E o Messi sai com o ouro."
    f = lousa(tl, 1.6)
    f = subir(f, t, 245.28, grande('F02_messi_comemora_barca', 900), W * 0.3, 900)
    return gigante(f, t, Wt('ouro', 245.2), 'OURO', 450, 0, 300, AMAR, 0.05)
def c06(t, tl):  # 246.90 "Nessa linha do tempo, esses dois jogos simplesmente não existem."
    if tl < 1.4: return cartela(t, tl, 246.90)
    f = kraft(tl, 4.3)
    f = por(f, nota([('2007', VERM), ('BRASIL 3 x 0', PRETO)], 700, 110), -420, -60, 1.0, -3)
    f = por(f, nota([('2008', VERM), ('ARGENTINA 3 x 0', PRETO)], 800, 110), 430, 40, 1.0, 3)
    f = tracar(f, t, 248.7, [(-740, -20), (-100, -100)], 0.2, VERM, 14)
    f = tracar(f, t, 249.0, [(60, 80), (800, 0)], 0.2, VERM, 14)
    return carimbo(f, t, Wt('existem', 246.9), 'NÃO EXISTEM', 0, 280, -6, 110)
def c07(t, tl):  # 251.16 "O Messi está do nosso lado."
    return fcheia(F01B, tl, 2.0, 0.62, 0.25)
def c08(t, tl):  # 253.16 ouro olímpico 8 anos antes
    f = papel(tl, 5.7)
    f = maquina(f, t, 253.18, 'O OURO OLÍMPICO DO BRASIL')
    f = gigante(f, t, Wt('2016', 253.1), '2016', -380, 0, 260, PRETO, 0.05)
    f = tracar(f, t, Wt('2016', 253.1) + 0.9, [(-620, 40), (-140, -40)], 0.2, VERM, 16)
    f = gigante(f, t, Wt('antes', 253.1), '2008', 380, 0, 260, VERDE, 0.05)
    return tracar(f, t, Wt('antes', 253.1), [(-110, 0), (130, 0)], 0.25, VERM, 9, seta=True)
def c09(t, tl):  # 258.88 "Só que aí, vem 2010."
    f = lousa(tl, 2.4)
    f = cair(f, t, 258.9, CP[2010], -330, 0, -3)
    return gigante(f, t, Wt('2010', 258.8), '2010', 330, 0, 280, BRANCO, 0.05)
def c10(t, tl):  # 261.30 Brasil do Dunga 1-0 na Holanda
    f = seq(261.30, t, [(1.5, 'V07', 70.5), (1.4, 'V07', 73.4), (2.26, 'V07', 118.0)])
    return legenda(f, t, Wt('holanda', 261.2), 'QUARTAS DE FINAL, 2010', 'BRASIL 1 x 0 HOLANDA')
def c11(t, tl):  # 266.46 "No segundo tempo, leva a virada."
    return seq(266.46, t, [(0.9, 'V07', 134.0), (1.14, 'V07', 173.0)])
def c12(t, tl):  # 268.50 Felipe Melo expulso
    f = fcheia(F18, tl, 3.2, 0.35, 0.3)
    return legenda(f, t, Wt('mello', 268.4), 'FELIPE MELO', 'EXPULSO')
def c13(t, tl):  # 271.64 bola de ouro 2009, 23 anos
    if tl < 1.4: return cartela(t, tl, 271.64)
    f = lousa(tl, 6.9)
    f = subir(f, t, 273.04, grande('F25_messi_bola_de_ouro', 900), W * 0.3, 900)
    f = gigante(f, t, Wt('2009', 271.6), '2009', 450, -120, 260, AMAR, 0.05)
    return gigante(f, t, Wt('23', 271.6), '23 ANOS', 450, 160, 150, BRANCO, 0.04)
def c14(t, tl):  # 278.46 "É o cara do time. E ele leva o Brasil até a final."
    return fcheia(P06, tl, 3.7, 0.45, 0.32)
def c15(t, tl):  # 282.12 Espanha = Barcelona de outra cor
    f = kraft(tl, 4.5)
    f = cair(f, t, Wt('espanha', 282.0), E['espanha'], -420, 0, -4, 1.3)
    f = cair(f, t, Wt('barcelona', 282.0), POL_F02, 380, 0, 4, 0.95)
    return gigante(f, t, Wt('cor', 282.0), 'DE OUTRA COR', 380, 330, 90, VERM, 0.03)
def c16(t, tl):  # 286.56 Xavi, Iniesta, Piqué, Busquets
    f = papel(tl, 5.4)
    for i, (w, n) in enumerate((('chave', 'XAVI'), ('iniesta', 'INIESTA'), ('pique', 'PIQUÉ'), ('busquets', 'BUSQUETS'))):
        f = postit(f, t, Wt(w, 286.5), [n], -690 + i * 460, -20, (-4, 3, -2, 4)[i], 400)
    return f
def c17(t, tl):  # 291.92 "E aí, fica a pergunta. Quem conhece melhor o Messi do que eles?"
    f = lousa(tl, 4.2)
    f = gigante(f, t, 291.94, '?', 0, -100, 380, AMAR, 0.05)
    return gigante(f, t, Wt('quem', 293.5), 'QUEM CONHECE MELHOR O MESSI?', 0, 250, 90, BRANCO, 0.02)
def c18(t, tl):  # 296.10 "O Brasil perde."
    f = fcheia(P06, tl + 3.0, 4.0, 0.45, 0.32, pbk=1.0)
    return carimbo(f, t, 296.2, 'PERDE', 0, 0, -8, 170)
def c19(t, tl):  # 297.24 "A primeira final de Copa dele termina com a medalha de prata."
    f = papel(tl, 3.0)
    f = cair(f, t, 297.26, CP[2010], -380, 0, -3)
    return gigante(f, t, Wt('prata', 297.2), 'PRATA', 380, 0, 260, (150, 150, 158), 0.05)

# ---------------- bloco 7: 2014 ----------------
def d01(t, tl):  # 300.24 "2014, Copa no Brasil."
    f = fundo_br(tl, 3.1)
    f = cair(f, t, 300.26, CP[2014], -330, 0, -3, 1.2)
    return texto_tela(f, t, 300.3, '2014', H * 0.5, 300, AMAR, x=W * 0.66)
def d02(t, tl):  # 303.30 "Esse é o grande capítulo."
    return fcheia(P07, tl, 2.0, 0.35, 0.3)
def d03(t, tl):  # 305.32 final de 2014, gol do Götze
    if tl < 3.3: return seq(305.32, t, [(1.6, 'V12', 18.5), (1.7, 'V12', 21.0)])
    f = fcheia(F21, tl - 3.3, 3.0, 0.42, 0.25)
    return legenda(f, t, 308.7, 'MARIO GÖTZE', 'GOL NA PRORROGAÇÃO')
def d04(t, tl):  # 311.58 Bola de Ouro da Copa + passa do lado da taça
    if tl < 2.6: return vid('V12', 30.0, tl, 2.8)
    return vid('V11', 296.5, tl - 2.6, 2.8)
def d05(t, tl):  # 316.86 "Essa foto você conhece."
    f = kraft(tl, 1.9)
    return deslizar(f, t, 316.86, POL_TACA, 0, 0, -2)
def d06(t, tl):  # 318.76 "E o Brasil? Você sabe."
    f = lousa(tl, 1.9)
    return gigante(f, t, 318.78, 'E O BRASIL?', 0, 0, 220, AMAR, 0.04)
def d07(t, tl):  # 320.68 Neymar fratura vértebra
    f = fcheia(F19, tl, 2.6, 0.62, 0.5)
    return legenda(f, t, Wt('neymar', 320.6), 'NEYMAR', 'FRATURA NA VÉRTEBRA')
def d08(t, tl):  # 323.28 Thiago Silva suspenso + Alemanha
    f = kraft(tl, 3.9)
    f = postit(f, t, Wt('thiago', 323.2), ['THIAGO SILVA', 'SUSPENSO'], -400, 0, -4, 460)
    f = cair(f, t, Wt('alemanha', 323.2), E['alemanha'], 380, -20, 4, 1.3)
    return gigante(f, t, Wt('semifinal', 323.2), 'SEMIFINAL', 380, 230, 90, PRETO, 0.03)
def d09(t, tl):  # 327.22 "7-1 no Mineirão."
    f = escuro(fcheia(F20, tl, 1.8, 0.85, 0.45), 0.7)
    f = texto_tela(f, t, 327.24, '7 x 1', H * 0.5, 330, VERM, passo=0.06)
    dx, dy = tremer(t, 327.5, 20); f = deslocar(f, dx, dy)
    return legenda(f, t, 327.7, 'MINEIRÃO')
def d10(t, tl):  # 328.98 "Agora coloca o Messi nesse time."
    return messi_br(t, tl, 328.98)
def d11(t, tl):  # 331.66 27 anos, ao lado do Neymar
    if tl < 3.6: return fcheia(F24, tl, 3.6, 0.5, 0.3)
    return vid('V25', 68.4, tl - 3.6, 4.0)
def d12(t, tl):  # 339.18 "Nessa linha do tempo, o Neymar se machuca do mesmo jeito."
    if tl < 1.4: return cartela(t, tl, 339.18)
    return fcheia(F19, tl, 3.4, 0.62, 0.5, pbk=1.0)
def d13(t, tl):  # 342.60 "Só que o Brasil ainda tem o melhor do mundo em campo."
    return fcheia(P07, tl + 1.0, 4.0, 0.33, 0.3)
def d14(t, tl):  # 345.66 "duvido muito que leve 7"
    f = papel(tl, 4.5)
    f = maquina(f, t, 345.68, 'A SEMIFINAL')
    f = gigante(f, t, Wt('7', 347.5), '7', 0, 0, 420, PRETO, 0.05)
    f = tracar(f, t, Wt('7', 347.5) + 0.2, [(-180, -200), (180, 200)], 0.15, VERM, 18)
    return tracar(f, t, Wt('7', 347.5) + 0.35, [(180, -200), (-180, 200)], 0.15, VERM, 18)
def d15(t, tl):  # 350.20 "E pensa no peso disso."
    f = lousa(tl, 1.7)
    return gigante(f, t, Wt('peso', 350.1), 'O PESO DISSO', 0, 0, 200, BRANCO, 0.04)
def d16(t, tl):  # 351.92 final no Maracanã contra a Alemanha
    f = fcheia(P08, tl, 3.4, 0.5, 0.45)
    return legenda(f, t, Wt('maracana', 351.9), 'MARACANÃ', 'FINAL CONTRA A ALEMANHA')
def d17(t, tl):  # 355.34 "Com o Messi de camisa amarela."
    f = messi_br(t, tl, 355.34)
    return gigante(f, t, Wt('amarela', 355.3), 'AMARELA', W * 0.27, H * 0.5, 230, AMAR, 0.04, mundo=False, sombra=True)
def d18(t, tl):  # 356.82 "Vamos ser justos... Aquela Alemanha era um time histórico."
    return seq(356.82, t, [(1.7, 'V11', 576.0), (1.7, 'V11', 584.0), (1.8, 'V11', 428.0)])
def d19(t, tl):  # 362.02 1950 e 7-1, jogo mais assistido
    f = papel(tl, 8.4)
    f = gigante(f, t, Wt('1950', 362.0), '1950', -420, -150, 220, PRETO, 0.05)
    f = gigante(f, t, Wt('7', 364.0), '7 x 1', 420, -150, 220, VERM, 0.05)
    return rotulo_mundo(f, t, Wt('assistido', 362.0), marca_texto('O JOGO MAIS ASSISTIDO DA HISTÓRIA', 76), 0, 170, -1)
def d20(t, tl):  # 370.42 "E aqui eu vou te deixar decidir. Comenta aí."
    f = escuro(fcheia(P08, tl, 3.1, 0.5, 0.45), 0.55)
    f = texto_tela(f, t, Wt('decidir', 370.4), 'VOCÊ DECIDE', H * 0.42, 190, BRANCO)
    return comente(f, t, Wt('comenta', 370.4))
def d21(t, tl):  # 373.52 Brasil ganha 2014, mas tem outro lado
    if tl < 1.4: return cartela(t, tl, 373.52)
    f = messi_br(t, tl, 374.92, W * 0.7)
    f = cair(f, t, Wt('copa', 373.5), CP[2014], -560, -80, -3)
    return texto_tela(f, t, Wt('copa', 373.5) + 0.3, 'CAMPEÃO?', H * 0.78, 150, AMAR, x=W * 0.27)
def d22(t, tl):  # 379.76 "E é o lado argentino."
    f = lousa(tl, 1.5)
    f = cair(f, t, 379.78, E['afa'], 0, -60, 0, 1.3)
    return gigante(f, t, Wt('argentino', 379.7), 'O LADO ARGENTINO', 0, 260, 110, BRANCO, 0.03)

# ---------------- bloco 8: Copa América ----------------
def e01(t, tl):  # 381.18 duas finais pro Chile, 2015 e 2016, pênaltis
    if tl < 4.6: return seq(381.18, t, [(1.5, 'V13', 32.0), (1.5, 'V13', 27.0), (1.6, 'V13', 29.5)])
    f = kraft(tl, 9.7)
    f = cair(f, t, 385.8, E['chile'], 0, -120, 0, 1.0)
    f = gigante(f, t, Wt('2015', 385.7), '2015', -480, -120, 200, PRETO, 0.05)
    f = gigante(f, t, Wt('2016', 385.7), '2016', 480, -120, 200, PRETO, 0.05)
    return carimbo(f, t, Wt('penaltes', 387.5), 'NOS PÊNALTIS', 0, 210, -6, 110)
def e02(t, tl):  # 390.84 anuncia que vai largar a seleção
    return fcheia(F07, tl, 4.0, 0.5, 0.3)
def e03(t, tl):  # 394.80 "Volta atrás."
    f = lousa(tl, 1.1)
    return gigante(f, t, 394.82, 'VOLTA ATRÁS', 0, 0, 220, AMAR, 0.04)
def e04(t, tl):  # 395.84 2021 em cima do Brasil no Maracanã
    f = cseq(395.84, t, [(1.7, 'V14', 628.0), (1.7, 'V14', 622.0), (1.7, 'V14', 595.0)])
    return legenda(f, t, Wt('maracana', 395.8), 'MARACANÃ, 2021', 'ARGENTINA 1 x 0 BRASIL')
def e05(t, tl):  # 400.94 "Nessa linha do tempo, a Argentina não tem o Messi."
    if tl < 1.4: return cartela(t, tl, 400.94)
    f = lousa(tl, 3.4)
    f = por(f, E['afa'], -380, 0, 1.3, -3)
    f = subir(f, t, 402.34, grande('F08_messi_taca_2022_limpo', 800, cinza=True), W * 0.68, 800)
    f = tracar(f, t, Wt('messi', 402.3), [(150, -330), (650, 330)], 0.2, VERM, 18)
    return tracar(f, t, Wt('messi', 402.3) + 0.15, [(650, -330), (150, 330)], 0.2, VERM, 18)
def e06(t, tl):  # 404.36 "É uma seleção boa, mas sem o cara."
    return fcheia(F22, tl, 2.2, 0.45, 0.3)
def e07(t, tl):  # 406.54 final de 2021 vira festa brasileira
    f = fundo_br(tl, 5.5)
    f = cair(f, t, 406.56, E['cbf'], 0, -130, 0, 1.3)
    return texto_tela(f, t, Wt('festa', 406.5), 'FESTA BRASILEIRA', H * 0.78, 140, AMAR)
def e08(t, tl):  # 412.08 "E tem uma coisa que muda pra sempre."
    f = lousa(tl, 2.7)
    return gigante(f, t, Wt('sempre', 412.0), 'MUDA PRA SEMPRE', 0, 0, 180, AMAR, 0.03)
def e09(t, tl):  # 414.76 quase 30 anos sem título: 1993 -> 2021
    f = papel(tl, 9.5)
    f = maquina(f, t, 414.78, 'ARGENTINA SEM TÍTULO NA SELEÇÃO PRINCIPAL')
    f = gigante(f, t, Wt('1993', 414.7), '1993', -620, 160, 130, PRETO, 0.04)
    f = tracar(f, t, Wt('1993', 414.7) + 0.3, [(-470, 160), (470, 160)], 1.2, VERM, 8, seta=True)
    f = gigante(f, t, Wt('2021', 414.7), '2021', 620, 160, 130, PRETO, 0.04)
    f = contador(f, t, Wt('30', 414.7), Wt('30', 414.7) + 1.0, 0, 28, -90, -130, 300, VERM)
    return gigante(f, t, Wt('30', 414.7) + 0.6, 'ANOS', 170, -110, 110, PRETO, 0.03)
def e10(t, tl):  # 424.22 "Sem o Messi, quem vai quebrar esse jejum?"
    return fcheia(F08, tl, 2.9, 0.48, 0.3, pbk=1.0)

# ---------------- bloco 9: 2018 e 2022 ----------------
def f01(t, tl):  # 427.06 Rússia 2018, Brasil cai pra Bélgica
    f = seq(427.06, t, [(1.8, 'V15', 66.0), (2.0, 'V15', 72.5), (1.94, 'V15', 38.5)])
    return legenda(f, t, Wt('russia', 427.0), 'RÚSSIA 2018', 'BÉLGICA 2 x 1 BRASIL')
def f02(t, tl):  # 432.80 Argentina cai nas oitavas pra França
    return seq(432.80, t, [(1.6, 'V16', 670.0), (1.6, 'V16', 702.0), (1.86, 'V16', 714.0)])
def f03(t, tl):  # 437.86 "Nessa linha do tempo, o Brasil tem Messi e Neymar no mesmo ataque."
    if tl < 1.4: return cartela(t, tl, 437.86)
    return fcheia(P09, tl - 1.4, 3.0, 0.5, 0.3)
def f04(t, tl):  # 442.26 trio do Barça (Suárez) -> Gabriel Jesus
    if tl < 2.4: return vid('V25', 226.0, tl, 2.6)
    f = vid('V15', 163.3, tl - 2.4, 2.4)
    return legenda(f, t, Wt('jesus', 444.0) - 0.3, 'GABRIEL JESUS')
def f05(t, tl):  # 446.86 "E essa Bélgica já não assusta tanto."
    f = papel(tl, 2.5)
    f = cair(f, t, 446.88, E['belgica'], 0, -40, 0, 1.4)
    return gigante(f, t, Wt('assusta', 446.8), 'NÃO ASSUSTA', 0, 280, 110, VERM, 0.03)
def f06(t, tl):  # 449.34 "Só que aí vem o Qatar. 2022."
    f = lousa(tl, 3.9)
    f = cair(f, t, Wt('qatar', 449.3), CP[2022], -330, 0, -3)
    return gigante(f, t, Wt('2022', 449.3), '2022', 330, 0, 280, BRANCO, 0.05)
def f07(t, tl):  # 453.24 Brasil cai nas quartas pra Croácia
    f = cseq(453.24, t, [(1.7, 'V17', 489.0), (1.76, 'V17', 425.0)])
    return legenda(f, t, Wt('croacia', 453.2), 'QUARTAS, 2022', 'CROÁCIA')
def f08(t, tl):  # 456.70 "Faz 1 a 0 com o Neymar na prorrogação."
    return cseq(456.70, t, [(1.0, 'V17', 372.0), (1.24, 'V17', 387.6)])
def f09(t, tl):  # 458.94 empate e pênaltis
    return cseq(458.94, t, [(1.5, 'V17', 427.0), (1.3, 'V17', 485.6), (1.48, 'V17', 510.0)])
def f10(t, tl):  # 463.22 "E o Messi faz a Copa da vida dele."
    return seq(463.22, t, [(1.2, 'V18', 131.0), (1.34, 'V18', 404.0)])
def f11(t, tl):  # 465.76 7 gols, 2 na final, título e Bola de Ouro
    f = lousa(tl, 5.0)
    f = subir(f, t, 465.78, grande('F08_messi_taca_2022_limpo', 900), W * 0.3, 900)
    f = contador(f, t, Wt('7', 465.7), Wt('7', 465.7) + 0.5, 0, 7, 420, -220, 260, BRANCO)
    f = gigante(f, t, Wt('gols', 465.7), 'GOLS', 420, -20, 110, AMAR, 0.03)
    f = rotulo_mundo(f, t, Wt('final', 465.7), marca_texto('2 NA FINAL', 60), 420, 120, -2)
    return rotulo_mundo(f, t, Wt('bola', 467.5), marca_texto('BOLA DE OURO DA COPA', 60), 420, 230, 2)
def f12(t, tl):  # 470.74 "E nessa linha do tempo, os papéis se invertem."
    if tl < 1.5: return cartela(t, tl, 470.74)
    f = lousa(tl, 2.9)
    return gigante(f, t, Wt('invertem', 470.7), 'OS PAPÉIS SE INVERTEM', 0, 0, 130, AMAR, 0.025)
def f13(t, tl):  # 473.68 "O Messi está no Brasil com 35 anos."
    f = fcheia(P10, tl, 2.9, 0.47, 0.35)
    return f
def f14(t, tl):  # 476.60 pênalti decisivo contra a Croácia
    return fcheia(P10, tl + 1.5, 4.5, 0.47, 0.42, 1.10, 1.30)
def f15(t, tl):  # 480.64 Argentina sem o Messi não ganha aquela Copa
    f = fcheia(F08, tl, 4.5, 0.48, 0.3, pbk=1.0)
    f = tracar(f, t, Wt('ganha', 480.6), [(-300, -300), (300, 300)], 0.2, VERM, 20)
    return tracar(f, t, Wt('ganha', 480.6) + 0.15, [(300, -300), (-300, 300)], 0.2, VERM, 20)
def f16(t, tl):  # 485.16 seleção que mais tirou títulos do Brasil
    return seq(485.16, t, [(2.4, 'V18', 592.0), (2.4, 'V18', 608.0), (2.28, 'V18', 624.0)], pbk=1.0)

# ---------------- bloco 10: 2026 ----------------
def g01(t, tl):  # 492.24 "E aí, chega 2026."
    f = lousa(tl, 2.8)
    f = cair(f, t, 492.26, CP[2026], -330, 0, -3)
    return gigante(f, t, Wt('2026', 492.2), '2026', 330, 0, 280, BRANCO, 0.05)
def g02(t, tl):  # 495.02 "Essa aconteceu de verdade. E foi assim."
    f = papel(tl, 2.8)
    f = maquina(f, t, 495.04, 'ISSO ACONTECEU DE VERDADE')
    return gigante(f, t, Wt('verdade', 495.0), 'DE VERDADE', 0, 40, 200, VERM, 0.04)
def g03(t, tl):  # 497.86 "O Brasil cai nas oitavas pra Noruega."
    f = card('V19', 200.0, tl, 2.6)
    return legenda(f, t, Wt('noruega', 497.8), 'OITAVAS, 2026', 'NORUEGA')
def g04(t, tl):  # 500.30 2 gols do Haaland
    f = fcheia(F23, tl, 2.6, 0.62, 0.25)
    return legenda(f, t, Wt('holland', 500.2), 'ERLING HAALAND', '2 GOLS')
def g05(t, tl):  # 502.86 Neymar de pênalti no fim
    return card('V19', 262.0, tl, 3.8)
def g06(t, tl):  # 506.56 eliminação mais cedo desde 1990
    f = papel(tl, 4.1)
    f = maquina(f, t, 506.58, 'A ELIMINAÇÃO MAIS CEDO')
    return gigante(f, t, Wt('1990', 506.5), 'DESDE 1990', 0, 20, 230, VERM, 0.05)
def g07(t, tl):  # 510.64 Argentina na final, perde pra Espanha
    return seq(510.64, t, [(1.8, 'V20', 0.3), (1.8, 'V20', 4.0), (1.86, 'V20', 20.5)])
def g08(t, tl):  # 516.10 "1 a 0 na prorrogação."
    return fcheia(F09, tl, 2.1, 0.62, 0.25)
def g09(t, tl):  # 518.16 Messi com 39 anos entrando contra a Noruega
    if tl < 1.5: return cartela(t, tl, 518.16)
    f = fcheia(P05, tl - 1.5, 6.3, 0.55, 0.3)
    return legenda(f, t, Wt('39', 518.1), '39 ANOS', 'CONTRA A NORUEGA')
def g10(t, tl):  # 525.96 no sofá vendo o Haaland eliminar o Brasil
    return fcheia(P11, tl, 6.2, 0.7, 0.4)
def g11(t, tl):  # 532.16 "falando com a televisão. Igual a você."
    return fcheia(P11, tl + 3.0, 7.0, 0.72, 0.38, 1.10, 1.30)

# ---------------- bloco 11: fecho ----------------
def h01(t, tl):  # 536.40 "Então é isso. O mesmo Messi, a mesma canhota, só que nascido no Brasil."
    if tl < 2.8: return seq(536.40, t, [(1.4, 'V25', 120.0), (1.4, 'V25', 132.0)])
    f = messi_br(t, tl, 539.2)
    return gigante(f, t, Wt('brasil', 539.0), 'NO BRASIL', W * 0.27, H * 0.5, 200, AMAR, 0.04, mundo=False, sombra=True)
def h02(t, tl):  # 541.68 ouro olímpico, Copa América a mais, final em casa
    f = papel(tl, 6.7)
    f = maquina(f, t, 541.70, 'TALVEZ...')
    f = postit(f, t, Wt('olimpico', 541.6), ['OURO', 'OLÍMPICO'], -600, 20, -5, 440)
    f = postit(f, t, Wt('america', 541.6), ['COPA', 'AMÉRICA'], 0, 20, 3, 440)
    return postit(f, t, Wt('final', 541.6), ['A FINAL', 'EM CASA'], 600, 20, -3, 440)
def h03(t, tl):  # 548.34 Argentina sem a terceira estrela
    f = fcheia(F08, tl, 3.8, 0.48, 0.3, pbk=0.8)
    f = escuro(f, 0.75)
    f = texto_tela(f, t, Wt('terceira', 548.3), '3ª ESTRELA?', H * 0.5, 200, BRANCO)
    return f
def h04(t, tl):  # 552.10 "Mas uma coisa eu te garanto."
    f = lousa(tl, 1.7)
    return gigante(f, t, Wt('garanto', 552.0), 'EU TE GARANTO', 0, 0, 190, BRANCO, 0.03)
def h05(t, tl):  # 553.78 Pelé ou Messi, maior briga de bar
    f = kraft(tl, 5.6)
    f = gigante(f, t, Wt('pele', 553.7), 'PELÉ OU MESSI?', -330, -120, 150, PRETO, 0.04)
    f = rotulo_mundo(f, t, Wt('briga', 553.7), marca_texto('A MAIOR BRIGA DE BAR DO PAÍS', 66), -330, 90, -2)
    return subir(f, t, 553.8, grande('F01_messi_amarelo', 900), W * 0.78, 900)
def h06(t, tl):  # 559.30 "o Brasil ganha quantas Copas com o Messi?"
    f = messi_br(t, tl, 559.3)
    return gigante(f, t, Wt('quantas', 559.2), 'QUANTAS COPAS?', W * 0.28, H * 0.5, 150, AMAR, 0.03, mundo=False, sombra=True)
def h07(t, tl):  # 563.74 "Comenta aí. ... qual jogador você quer ver nascendo no Brasil"
    f = escuro(vid('V25', 120.0, tl, 9.4), 0.7)
    f = texto_tela(f, t, Wt('jogador', 564.3), 'QUAL JOGADOR?', H * 0.4, 190, BRANCO)
    if tl < 6.2: f = comente(f, t, 563.76, H - 330)
    else:
        fr, fps = clip('inscreva', 0, 9.2, 1920)
        q = fr[min(int((tl - 6.2 + 0.6) * fps), len(fr) - 1)]
        f = colar(f, chroma(q), W / 2, H / 2 + 240, 0.85)
    return f

CENAS2 = [
    (77.50, a01), (80.32, a02), (84.46, a03), (87.66, a04), (90.78, a05), (96.68, a06), (100.08, a07), (102.52, a08),
    (105.66, a09), (108.00, a10), (113.78, a11), (117.14, a12), (118.70, a13), (122.86, a14), (125.26, a15), (128.80, a16),
    (131.38, a17), (134.18, a18), (137.74, a19), (140.20, a20), (144.02, a21), (145.38, a22), (147.72, a23), (149.76, a24),
    (155.00, a25), (161.02, a26), (164.00, a27),
    (165.28, b01), (172.16, b02), (176.34, b03), (181.90, b04), (184.46, b05), (188.14, b06), (191.96, b07), (198.44, b08),
    (199.42, b09), (202.64, b10), (208.06, b11), (210.18, b12), (213.36, b13), (218.76, b14), (223.06, b15), (226.30, b16),
    (230.10, c01), (232.96, c02), (239.00, c03), (243.16, c04), (245.28, c05), (246.90, c06), (251.16, c07), (253.16, c08),
    (258.88, c09), (261.30, c10), (266.46, c11), (268.50, c12), (271.64, c13), (278.46, c14), (282.12, c15), (286.56, c16),
    (291.92, c17), (296.10, c18), (297.24, c19),
    (300.24, d01), (303.30, d02), (305.32, d03), (311.58, d04), (316.86, d05), (318.76, d06), (320.68, d07), (323.28, d08),
    (327.22, d09), (328.98, d10), (331.66, d11), (339.18, d12), (342.60, d13), (345.66, d14), (350.20, d15), (351.92, d16),
    (355.34, d17), (356.82, d18), (362.02, d19), (370.42, d20), (373.52, d21), (379.76, d22),
    (381.18, e01), (390.84, e02), (394.80, e03), (395.84, e04), (400.94, e05), (404.36, e06), (406.54, e07), (412.08, e08),
    (414.76, e09), (424.22, e10),
    (427.06, f01), (432.80, f02), (437.86, f03), (442.26, f04), (446.86, f05), (449.34, f06), (453.24, f07), (456.70, f08),
    (458.94, f09), (463.22, f10), (465.76, f11), (470.74, f12), (473.68, f13), (476.60, f14), (480.64, f15), (485.16, f16),
    (492.24, g01), (495.02, g02), (497.86, g03), (500.30, g04), (502.86, g05), (506.56, g06), (510.64, g07), (516.10, g08),
    (518.16, g09), (525.96, g10), (532.16, g11),
    (536.40, h01), (541.68, h02), (548.34, h03), (552.10, h04), (553.78, h05), (559.30, h06), (563.74, h07),
]
DUR = 573.0

_ini = [a for a, _ in CENAS2] + [DUR]
PLANOS += [(a, b, fn) for (a, fn), b in zip(CENAS2, _ini[1:])]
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
