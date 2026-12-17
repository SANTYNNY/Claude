"""Vídeo "Santos 2027" (Canetando) no formato aprovado (vídeo e foto do que é falado + colagem em alguns trechos).
vídeo/foto do que está sendo falado na maior parte, colagem (papel, adesivos, máquina de escrever,
carimbos) em alguns trechos, recortes do tamanho da tela, vinheta de desfoque fraco nas bordas.
0:00-1:03 = planos da prévia v3; o resto está aqui, cortado nas palavras (prev/words_all.json).
Uso:
  python3 video_completo.py <pasta_recortes> <saida.mp4> parte:i:j     (render de um trecho, em quadros)
  python3 video_completo.py <pasta_recortes> <saida.json> eventos       (lista de SFX para o áudio)
  python3 video_completo.py <pasta_recortes> <saida> t1,t2,...          (quadros soltos)
"""
import sys, json
import motor_colagem as v2
import motor_hibrido as v3
from motor_colagem import *

DUR = 416.3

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
        fr.append(x)  # BGR, tamanho original
    cap.release(); _cl[key] = (fr, fps); return _cl[key]

def quadro_de(nome, ini, tl, dur):
    fr, fps = clip_leve(nome, ini, dur)
    return cv2.cvtColor(fr[min(int(max(tl, 0) * fps), len(fr) - 1)], cv2.COLOR_BGR2RGB)

def cobre(q):
    """Ocupa a tela inteira mantendo a proporção (corta só o mínimo)."""
    h, w = q.shape[:2]; s = max(W / w, H / h)
    r = cv2.resize(q, (int(round(w * s)), int(round(h * s))), interpolation=cv2.INTER_LINEAR)
    y0 = (r.shape[0] - H) // 2; x0 = (r.shape[1] - W) // 2
    return np.ascontiguousarray(r[y0:y0 + H, x0:x0 + W])

def cheio(nome, ini, tl, dur=3.0, quente=1.0, pbk=0.0):
    q = cobre(quadro_de(nome, ini, tl, dur + 0.3))
    if pbk: q = pb(q, pbk)
    return grade(q, sat=1.25, c=1.08, quente=quente, bloom=0.25)

# clipes 'inscreva' (animação do usuário) continuam pelo cache original da v2, que é pequeno
def clip_compat(nome, ini, dur, larg=1280):
    if nome == 'inscreva': return _clip_orig(nome, ini, dur, larg)
    fr, fps = clip_leve(nome, ini, dur)
    return [cv2.cvtColor(x, cv2.COLOR_BGR2RGB) for x in fr], fps
_clip_orig = v2.clip

# ---------------- registro de eventos de som (cada elemento anota quando entra) ----------------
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
_instrumenta('tracos', 'tracos', lambda a, k: a[3])
_instrumenta('contador', 'contador', lambda a, k: a[3] - a[2])
_instrumenta('deslizar', 'papel')
_instrumenta('subir', 'subir', mods=(v3,))
_instrumenta('legenda', 'papel', mods=(v3,))
for m in (v2, v3):
    m.clip = clip_compat
v3.cheio = cheio
cortes = v3.cortes; legenda = v3.legenda; subir = v3.subir; grande = v3.grande; chroma = v2.chroma

# ---------------- ajudantes de plano ----------------
def fcheia(img, tl, dur, fx, fy, s0=1.04, s1=1.14, pbk=0.0, quente=1.0):
    """Foto em tela cheia com Ken Burns na direção do rosto (fx, fy)."""
    f = cobrir(img, s0 + (s1 - s0) * io(tl / max(dur, 0.1)), fx, fy)
    if pbk: f = pb(f, pbk)
    return grade(f, quente=quente)

def cena(tl, fundo, kf):
    ox, oy, z = caminho(tl, kf); return mesa(fundo, ox, oy, z)

def texto_tela(f, t, t0, txt, y, tam=170, cor=BRANCO, x=W / 2, passo=0.035):
    return gigante(f, t, t0, txt, x, y, tam, cor, passo, mundo=False, sombra=True)

def rotulo_mundo(f, t, t0, rgba, x, y, ang=0):
    if t < t0: return f
    return por(f, rgba, x, y, 1.0, ang, cl((t - t0) / 0.1))

def tarja(txt, tam=56): return tarja_preta(rotulo(txt, tam, F_BEBAS, BRANCO))

def caixas(f, t, t0, letras, x, y, passo=0.12, lado=120):
    """Fileira de caixas de resultado (V/E/D) entrando uma a uma, como no modelo."""
    cores = {'V': (60, 200, 90), 'E': (235, 235, 235), 'D': (230, 40, 40)}
    n = len(letras); x0 = x - (n - 1) * (lado + 18) / 2
    for i, ch in enumerate(letras):
        ti = t0 + i * passo
        if t < ti: break
        key = ('cx', ch, lado)
        if key not in v2._el:
            im = Image.new('RGBA', (lado, lado), (14, 14, 14, 255))
            ImageDraw.Draw(im).text((lado / 2, lado / 2), ch, font=fonte(F_COND, int(lado * 0.62)), fill=cores[ch] + (255,), anchor='mm')
            b = np.array(im)
            v2._el[key] = com_sombra(b, 6, 4, 8, 0.45)
        k = (t - ti) / 0.16
        por(f, v2._el[key], x0 + i * (lado + 18), y, 1.35 - 0.35 * oexpo(k), 0, cl(k * 2.5), (1 - cl(k)) * 5)
        EVENTOS.add(('cair', round(ti, 2), 0))
    return f

def vertical(nome, ini, tl, dur):
    """Vídeo vertical: card no centro sobre ele mesmo desfocado (marca d'água inteira)."""
    q = quadro_de(nome, ini, tl, dur + 0.3)
    bg = cobre(cv2.resize(q, (q.shape[1] // 6, q.shape[0] // 6)))
    bg = (cv2.GaussianBlur(bg, (0, 0), 6).astype(np.float32) * 0.45).astype(np.uint8)
    f = grade(bg, bloom=0)
    hh = 1000; ww = int(q.shape[1] * hh / q.shape[0])
    v = grade(cv2.resize(q, (ww, hh)), sat=1.2, c=1.05, bloom=0, vin=False)
    card = np.zeros((hh + 20, ww + 20, 4), np.uint8); card[..., :3] = 250; card[..., 3] = 255; card[10:10 + hh, 10:10 + ww, :3] = v
    colar(f, com_sombra(card, 14, 8, 14, 0.6), W / 2, H / 2 + 10, 1.0)
    return f

def celular(f, img, x, y, alt=900, prog=0.5):
    """Tela de story (moldura de celular) com uma imagem dentro e barra de progresso."""
    ww = int(alt * 9 / 16)
    tela_ = cobrir_sz(img, ww, alt)
    ph = np.zeros((alt + 36, ww + 36, 4), np.uint8); ph[..., 3] = 255; ph[..., :3] = 18
    ph[18:18 + alt, 18:18 + ww, :3] = tela_
    cv2.rectangle(ph, (36, 34), (36 + int((ww - 36) * prog), 40), (255, 255, 255, 255), -1)
    cv2.rectangle(ph, (36 + int((ww - 36) * prog), 34), (ww, 40), (140, 140, 140, 255), -1)
    return por(f, com_sombra(ph, 14, 8, 16, 0.55), x, y)

def cobrir_sz(img, ww, hh):
    h, w = img.shape[:2]; s = max(ww / w, hh / h)
    r = cv2.resize(img, (int(w * s) + 1, int(h * s) + 1))
    y0 = (r.shape[0] - hh) // 2; x0 = (r.shape[1] - ww) // 2
    return r[y0:y0 + hh, x0:x0 + ww, :3]

def botao_comente(f, t, t0):
    if t < t0: return f
    g = rotulo('COMENTE', 64, F_COND, PRETO); h, w = g.shape[:2]
    im = Image.new('RGBA', (w + 120, h + 50), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w + 119, h + 49], radius=(h + 50) // 2, fill=(255, 255, 255, 255))
    b = alpha_over(np.array(im), np.pad(g, ((25, 25), (60, 60), (0, 0))))
    k = (t - t0) / 0.22; s = 0.3 + 0.7 * oback(k) if k < 1 else 1.0
    EVENTOS.add(('cair', round(t0, 2), 0))
    return colar(f, com_sombra(b, 8, 0, 6, 0.5), W / 2, H - 150, s, 0, cl(k * 3))

# ---------------- material do Santos ----------------
def esc(nome, larg): return adesivo(escudo(nome, larg))
A_SANTOS = esc('escudo_santos.png', 300); A_SANTOS_C = esc('escudo_santos_coroa.png', 380)
A_CRUZ = esc('escudo_cruzeiro.png', 240); A_BOTA = esc('escudo_botafogo.png', 220); A_FLA = esc('escudo_flamengo.png', 220)
A_BRAS = esc('logo_brasileirao.webp', 230); A_LIBER = esc('logo_libertadores.webp', 620)
F09 = foto('F09_torcida_vila.jpg'); F10 = foto('F10_neymar_selecao.jpg')
POL_COPA = polaroid(F10, 500, 'parada da Copa', fx=0.5, fy=0.3)
def mini(nome, alt): return grande(nome, alt, borda=12)

# ================= bloco 1: gancho (0:00-0:52) =================
def S_escuta(t, tl):  # 0.00-1.04  Neymar no CT (vídeo)
    f = cheio('V07', 50.0, tl, 1.3)
    return desfocar(f, 18 * (1 - ocub(tl / 0.3)))

def S_junho(t, tl):  # 1.04-3.52  "em junho, na parada da Copa do Mundo"
    f = cena(tl, 'papel', [(0, -30, 0, 1.0), (2.5, 30, 0, 1.04)])
    f = maquina(f, t, 1.06, 'JUNHO DE 2026')
    f = gigante(f, t, 1.24, 'JUNHO', 330, -40, 260, PRETO, 0.05)
    return deslizar(f, t, 2.5, POL_COPA, -420, 30, -5, -80, 40)

def S_21(t, tl):  # 3.52-8.34  "o Santos tinha 21 pontos e estava a um ponto da zona de rebaixamento"
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (4.8, 0, 10, 1.05)])
    f = maquina(f, t, 3.54, 'SANTOS · BRASILEIRÃO 2026', 46, 26, (235, 235, 235))
    f = cair(f, t, 3.62, A_SANTOS, -480, -20, -6)
    f = contador(f, t, 4.16, 4.9, 0, 21, 180, -60, 340, BRANCO)
    f = gigante(f, t, 4.74, 'PONTOS', 180, 170, 110, BRANCO, 0.04)
    return carimbo(f, t, 6.38, '1 PONTO DO Z-4', 120, 330, -7, 110)

def S_6meses(t, tl):  # 8.34-10.80  festa na Vila
    f = cheio('V02', 24.0, tl, 2.6)
    f = flash(f, t, 8.34, 0.2, 0.7)
    return legenda(f, t, 8.5, 'SEIS MESES DEPOIS')

def S_terceira(t, tl):  # 10.80-16.90  3ª melhor campanha do 2º turno, atrás de Cruzeiro e Flamengo
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (6.1, 30, 0, 1.04)])
    f = maquina(f, t, 10.82, 'SEGUNDO TURNO DO BRASILEIRÃO')
    f = gigante(f, t, 11.18, '3ª MELHOR CAMPANHA', 0, -270, 120, PRETO, 0.03)
    f = cair(f, t, 13.82, A_BRAS, -720, -230, -6, 0.8)
    pod = [(15.54, A_CRUZ, '1º', -480), (16.10, A_FLA, '2º', 0), (10.80, A_SANTOS, '3º', 480)]
    for t0, a, n, x in pod:
        f = cair(f, t, t0, a, x, 40, 0, 0.8)
        f = gigante(f, t, t0 + 0.1, n, x, 280, 120, VERM if n == '3º' else PRETO, 0.04)
    return f

def S_4x0(t, tl):  # 16.90-20.28  "fechou o ano com 4 a 0 em cima do Botafogo"
    f = cortes(16.90, t, [(0.86, 'V01', 74.0), (0.8, 'V01', 78.6), (0.72, 'V01', 80.4), (1.0, 'V01', 118.0)])
    f = flash(f, t, 16.90, 0.2, 0.7)
    return legenda(f, t, 17.86, 'SANTOS 4 x 0 BOTAFOGO', 'VILA BELMIRO · ÚLTIMA RODADA')

def S_liberta(t, tl):  # 20.28-23.44  "voltando para a Libertadores depois de seis anos"
    f = cheio('V02', 264.0, tl, 3.3, quente=1.1)
    f = (f.astype(np.float32) * 0.55).astype(np.uint8)
    f = cair(f, t, 20.88, A_LIBER, 0, -120, 0, 1.0)
    return texto_tela(f, t, 22.14, 'DEPOIS DE 6 ANOS', H * 0.8, 150, AMAR)

def S_medo(t, tl):  # 23.44-27.82  "eu tô começando a ficar com medo desse Santos"
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (4.4, 0, 0, 1.04)])
    f = mesa('vermelho', ox, oy, z)
    f = maquina(f, t, 23.46, 'VOU SER SINCERO COM VOCÊ', 60, 28, (255, 225, 220), 60)
    f = subir(f, t, 23.44, grande('F01_neymar_frontal', 960), W * 0.3, 960)
    f = gigante(f, t, 24.42, 'SINCERO', W * 0.7, H * 0.3, 150, (255, 225, 220), 0.04, mundo=False, sombra=True)
    f = gigante(f, t, 26.40, 'MEDO', W * 0.7, H * 0.6, 380, BRANCO, 0.05, mundo=False, sombra=True)
    dx, dy = tremer(t, 26.40, 22); return deslocar(f, dx, dy)

def S_soque(t, tl):  # 27.82-29.74  "Só que"
    f = mesa('preto', 0, 0, 1.0 + 0.03 * io(tl / 1.9))
    return gigante(f, t, 27.82, 'SÓ QUE...', W / 2, H / 2, 300, BRANCO, 0.05, mundo=False, sombra=True)

def S_assustar(t, tl):  # 29.74-33.62  "pode assustar o Brasil inteiro em 2027"
    f = cheio('V02', 300.0, tl, 4.0)
    f = texto_tela(f, t, 30.38, 'PODE ASSUSTAR', H * 0.22, 150)
    return texto_tela(f, t, 30.98, 'O BRASIL EM 2027', H * 0.38, 150, AMAR)

def S_desmontar(t, tl):  # 33.62-37.04  "pode desmontar antes de entrar em campo"
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.4, 0, 0, 1.05)])
    f = maquina(f, t, 33.64, 'ANTES DE ENTRAR EM CAMPO')
    for i, (nm, x) in enumerate([('F03_gabigol', -560), ('F04_coutinho', 0), ('F05_arthur', 560)]):
        f = cair(f, t, 33.62 + i * 0.22, mini(nm, 640), x, 60, (-4, 2, 5)[i], 1.0)
    return carimbo(f, t, 34.44, 'PODE DESMONTAR', 0, 330, -6, 150)

def S_motivos(t, tl):  # 37.04-46.44  os motivos pra ter medo, pra desconfiar e o detalhe
    f = cena(tl, 'cortica', [(0, -200, 0, 1.0), (4.5, 0, 0, 1.0), (7.0, 200, 0, 1.02), (9.4, 0, 0, 1.06)])
    f = maquina(f, t, 37.06, 'HOJE: SANTOS 2027', 46, 26, (30, 20, 14))
    f = cair(f, t, 37.2, A_SANTOS_C, 0, -40, 0, 0.9)
    f = postit(f, t, 38.40, ['motivos', 'pra ter', 'MEDO'], -560, -40, -6, 330)
    f = postit(f, t, 42.08, ['motivos', 'pra', 'desconfiar'], 560, -40, 5, 330)
    f = deslizar(f, t, 44.06, nota([('O DETALHE', VERM), ('QUE PODE DECIDIR TUDO', PRETO)], 680, 70), 0, 330, -2, 0, 80)
    return circulo(f, t, 45.04, 0, 330, 400, 120, 0.4)

def S_fora(t, tl):  # 46.44-49.06  "esse detalhe nem é dentro de campo"
    f = cheio('V02', 588.0, tl, 2.7, pbk=0.85)
    f = (f.astype(np.float32) * 0.6).astype(np.uint8)
    f = texto_tela(f, t, 46.70, 'O DETALHE', H * 0.36, 130)
    return texto_tela(f, t, 47.24, 'NEM É DENTRO DE CAMPO', H * 0.54, 150, VERM)

def S_inscreve(t, tl):  # 49.06-52.32  Neymar comemorando + animação do usuário
    ox, oy, z = caminho(tl, [(0, 0, -20, 1.0), (3.26, 0, 10, 1.03)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 49.08, 'MAS ANTES')
    f = subir(f, t, 49.06, grande('F02_neymar_comemora', 900), W * 0.24, 900)
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    return colar(f, chroma(q), W * 0.73, H / 2 + 240, 0.85)

# ================= bloco 2: o primeiro turno (0:52-) =================
def S_volta(t, tl):  # 52.32-55.78  "volta comigo pra metade do ano"
    f = cena(tl, 'papel', [(0, 0, 0, 1.08), (3.4, 0, 0, 1.0)])
    f = zoom_blur(f, max(0, 1 - tl / 0.35) * 3)
    f = maquina(f, t, 52.34, 'PRA ENTENDER O TAMANHO DISSO')
    f = cair(f, t, 52.32, A_SANTOS, -620, -40, -6, 0.8)
    f = gigante(f, t, 52.42, 'O TAMANHO DISSO', 0, -230, 90, (90, 80, 70), 0.03)
    f = gigante(f, t, 54.10, 'VOLTA COMIGO', 0, -60, 150, PRETO, 0.035)
    return rotulo_mundo(f, t, 54.90, marca_texto('METADE DO ANO', 80), 0, 120, -2)

def S_elenco(t, tl):  # 55.78-59.28  "elenco caro, com nome de time grande"
    f = cena(tl, 'tapete', [(0, -40, 0, 1.0), (3.5, 40, 0, 1.04)])
    f = maquina(f, t, 55.8, 'SANTOS · 1º TURNO 2026', 46, 30, (235, 245, 238))
    for i, (nm, x) in enumerate([('F01_neymar_frontal', -660), ('F03_gabigol', -220), ('F04_coutinho', 220), ('F06_cebolinha', 660)]):
        f = cair(f, t, 56.24 + i * 0.25, mini(nm, 600), x, 40, (-5, 3, -2, 5)[i], 1.0)
    return carimbo(f, t, 57.52, 'ELENCO CARO', 0, 330, -6, 130)

def S_turno(t, tl):  # 59.28-64.06  "e mesmo assim fechou o primeiro turno com 21 pontos"
    f = cheio('V02', 696.0, tl, 5.0, pbk=0.6)
    f = (f.astype(np.float32) * 0.55).astype(np.uint8)
    f = texto_tela(f, t, 60.26, 'MESMO ASSIM', H * 0.22, 120)
    f = texto_tela(f, t, 62.54, '21 PONTOS', H * 0.52, 300, AMAR, passo=0.04)
    return texto_tela(f, t, 61.56, '1º TURNO', H * 0.8, 110)

# ================= ajudantes do vídeo completo =================
VERDE = (40, 150, 60)
_PAL = json.load(open(os.path.join(AQUI, 'dados', 'palavras_narracao.json')))
def w(pal, perto):
    """Tempo (na narração original) da palavra mais próxima de 'perto' que começa com 'pal'."""
    p = pal.lower(); c = [x[1] for x in _PAL if x[0].lower().strip('.,?!- ').startswith(p) and abs(x[1] - perto) < 5]
    if not c:
        print('aviso: palavra não achada', pal, perto, file=sys.stderr); return perto
    return min(c, key=lambda v: abs(v - perto))

def tela(): CAM[:] = [0, 0, 1.0]

def card(nome, ini, tl, dur, larg=1560):
    """Vídeo de terceiro com marca d'água: card de borda branca sobre ele mesmo desfocado (nada é cortado)."""
    tela()
    q = quadro_de(nome, ini, tl, dur + 0.3)
    bg = cobre(cv2.resize(q, (q.shape[1] // 6, q.shape[0] // 6)))
    f = grade((cv2.GaussianBlur(bg, (0, 0), 6).astype(np.float32) * 0.4).astype(np.uint8), bloom=0)
    hh = int(q.shape[0] * larg / q.shape[1])
    v = grade(cv2.resize(q, (larg, hh)), sat=1.2, c=1.05, bloom=0, vin=False)
    cd = np.zeros((hh + 20, larg + 20, 4), np.uint8); cd[..., :3] = 250; cd[..., 3] = 255; cd[10:10 + hh, 10:10 + larg, :3] = v
    return colar(f, com_sombra(cd, 14, 8, 14, 0.6), W / 2, H / 2, 1.0 + 0.03 * io(tl / max(dur, 0.1)))

def vid(nome, ini, tl, dur, **k): tela(); return cheio(nome, ini, tl, dur, **k)
def escuro(f, k=0.55): return (f.astype(np.float32) * k).astype(np.uint8)
def preto_txt(t, tl, t0, txt, cor=BRANCO, tam=260):
    tela(); f = mesa('preto', 0, 0, 1.0 + 0.03 * io(tl / 2))
    return gigante(f, t, t0, txt, W / 2, H / 2, tam, cor, 0.05, mundo=False, sombra=True)
ELENCO = ['F01_neymar_frontal', 'F03_gabigol', 'F04_coutinho', 'F05_arthur', 'F06_cebolinha']
def quinteto(f, t, t0, passo=0.18, cinza=(), y=40, alt=520):
    for i, nm in enumerate(ELENCO):
        a = grande(nm, alt, cinza=nm in cinza, borda=12)
        f = cair(f, t, t0 + i * passo, a, -720 + i * 360, y, (-5, 3, -2, 4, -4)[i], 1.0)
    return f

# ================= bloco 2: a arrancada (1:04-1:59) =================
def D_vaias(t, tl):  # 64.06-66.0
    f = escuro(vid('V02', 432.0, tl, 2.0, pbk=0.9), 0.7)
    return legenda(f, t, 64.2, 'VAIAS NA VILA', '1º TURNO 2026')

def D_embaixo(t, tl):  # 66.0-68.6
    f = cena(tl, 'lousa', [(0, 0, -30, 1.0), (2.6, 0, 30, 1.04)])
    f = cair(f, t, 66.0, A_SANTOS, -420, -60, -6, 0.9)
    f = gigante(f, t, w('brigando', 66.2), 'LÁ EMBAIXO', 260, -60, 150, BRANCO, 0.04)
    return tracar(f, t, w('embaixo', 66.6), [(260, 60), (260, 330)], 0.3, VERM, 10, seta=True)

def D_cair(t, tl):  # 68.6-70.7
    f = preto_txt(t, tl, 68.6, 'A PERGUNTA ERA UMA SÓ', (200, 200, 200), 110)
    return texto_tela(f, t, w('vai', 69.9), 'VAI CAIR DE NOVO?', H * 0.64, 190, VERM)

def D_parada(t, tl):  # 70.7-72.7
    tela(); f = vertical('V08', 26.0, tl, 2.0)
    return legenda(f, t, 70.9, 'PARADA DA COPA DO MUNDO')

def D_voltou(t, tl):  # 72.7-74.3
    f = vid('V03', 18.0, tl, 1.6)
    return flash(f, t, 72.7, 0.2, 0.7)

def D_outro(t, tl):  # 74.3-76.7
    f = card('V10', 1925.0, tl, 2.4)
    return texto_tela(f, t, w('outro', 75.2), 'OUTRO TIME', H * 0.86, 140, AMAR)

def D_cuca(t, tl):  # 76.7-78.0
    f = vid('V05', 30.0, tl, 1.3)
    return legenda(f, t, 76.8, 'CUCA', 'TÉCNICO DO SANTOS')

def D_fora(t, tl):  # 78.0-80.4
    f = card('V10', 450.0, tl, 2.4)
    return texto_tela(f, t, w('fora', 79.6), 'GANHANDO FORA DE CASA', H * 0.86, 120)

def D_5vit(t, tl):  # 80.4-84.9
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (4.5, 30, 0, 1.05)])
    f = maquina(f, t, 80.42, 'LONGE DA VILA')
    f = cair(f, t, 80.4, A_SANTOS, -560, -20, -6, 0.9)
    f = contador(f, t, w('5', 81.5), w('5', 81.5) + 0.5, 0, 5, 80, -60, 380, PRETO)
    f = gigante(f, t, w('vitórias', 81.8), 'VITÓRIAS FORA', 420, 200, 110, VERM, 0.04)
    return rotulo_mundo(f, t, w('começo', 83.6), marca_texto('SÓ NO COMEÇO DO RETORNO', 60), 200, 350, -2)

def D_saopaulo(t, tl):  # 84.9-87.0
    f = cortes(84.9, t, [(1.0, 'V03', 252.0), (1.1, 'V03', 312.0)])
    tela(); return legenda(f, t, 85.1, 'SÃO PAULO 1 x 2 SANTOS', 'MORUMBIS · OUTUBRO')

def D_lider(t, tl):  # 87.0-91.9
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (4.9, 0, 0, 1.05)])
    f = maquina(f, t, 87.02, 'LIDERANÇA DO SEGUNDO TURNO')
    f = cair(f, t, w('Santos', 87.6), A_SANTOS, -380, 0, -5, 1.0)
    f = gigante(f, t, w('dividir', 88.0), '=', 0, 0, 220, PRETO, 0.05)
    f = cair(f, t, w('Flamengo', 90.0), A_FLA, 380, 0, 5, 1.0)
    return carimbo(f, t, w('liderança', 88.8), 'LÍDERES', 0, 300, -6, 120)

def D_35(t, tl):  # 91.9-94.9
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (3.0, 0, 0, 1.05)])
    f = maquina(f, t, 91.92, 'SEGUNDO TURNO', 46, 26, (235, 235, 235))
    f = contador(f, t, w('35', 92.3), w('35', 92.3) + 0.6, 0, 35, 0, -40, 380, BRANCO)
    return gigante(f, t, w('pontos', 92.8), 'PONTOS NO RETORNO', 0, 220, 100, AMAR, 0.03)

def D_g4(t, tl):  # 94.9-101.3
    f = cena(tl, 'cortica', [(0, -200, 0, 1.0), (3.0, 0, 0, 1.0), (6.4, 150, 0, 1.06)])
    f = maquina(f, t, 94.92, 'PRA VOCÊ TER UMA IDEIA', 46, 26, (30, 20, 14))
    f = postit(f, t, w('se', 95.6), ['e se fosse', 'só o', '2º turno?'], -480, -20, -6, 330)
    f = cair(f, t, w('Santos', 98.4), A_SANTOS, 160, -40, 4, 0.9)
    f = gigante(f, t, w('G4', 100.8), 'G4', 520, -30, 300, VERM, 0.05)
    return circulo(f, t, w('G4', 100.8) + 0.2, 520, -20, 230, 190, 0.4)

def D_conta(t, tl):  # 101.3-108.9
    f = cena(tl, 'papel', [(0, -150, 0, 1.0), (7.6, 150, 0, 1.03)])
    f = maquina(f, t, 101.32, 'BRASILEIRÃO 2026 · SANTOS')
    f = gigante(f, t, w('21', 101.4), '21', -600, -60, 260, PRETO, 0.05)
    f = gigante(f, t, w('35', 104.3), '+ 35', -200, -60, 260, PRETO, 0.05)
    f = gigante(f, t, w('56', 106.3), '= 56', 300, -60, 260, VERM, 0.05)
    f = gigante(f, t, w('pontos', 102.0) if False else w('56', 106.3) + 0.2, 'PONTOS', 300, 120, 90, PRETO, 0.04)
    return carimbo(f, t, w('sétima', 107.3), '7º LUGAR', 600, 280, -8, 130)

def D_vaga(t, tl):  # 108.9-114.3
    f = escuro(vid('V02', 264.0, tl, 5.4, quente=1.1), 0.6)
    f = cair(f, t, w('Libertadores', 112.0), A_LIBER, 0, -130, 0, 1.0)
    return texto_tela(f, t, w('valeu', 111.8), 'VALEU VAGA', H * 0.8, 150, AMAR)

def D_soque2(t, tl):  # 114.3-116.6
    f = preto_txt(t, tl, 114.3, 'SÓ QUE...')
    return texto_tela(f, t, w('arrancada', 116.0), 'NÃO É A ARRANCADA', H * 0.76, 100, (200, 200, 200))

def D_quem(t, tl):  # 116.6-118.6
    f = vid('V07', 10.0, tl, 2.0)
    return texto_tela(f, t, w('quem', 116.7), 'É QUEM ESTAVA EM CAMPO', H * 0.86, 120)

# ================= bloco 3: o elenco (1:59-2:47) =================
def E_olha(t, tl):  # 118.6-120.9
    f = cena(tl, 'tapete', [(0, 0, 0, 1.06), (2.3, 0, 0, 1.0)])
    f = maquina(f, t, 118.62, 'OLHA ESSE ELENCO', 46, 30, (235, 245, 238))
    return quinteto(f, t, 118.7, 0.2)

def E_ney1(t, tl):  # 120.9-123.2
    tela(); f = vertical('V08', 30.0, tl, 2.3)
    return legenda(f, t, 121.0, 'NEYMAR', 'CONVOCADO PARA A COPA DE 2026')

def E_ney2(t, tl):  # 123.2-128.1
    f = cena(tl, 'marinho', [(0, 0, 0, 1.0), (4.9, 20, 0, 1.04)])
    f = maquina(f, t, 123.22, 'MAIOR ARTILHEIRO DA HISTÓRIA DA SELEÇÃO', 46, 26, (220, 225, 240))
    f = subir(f, t, 123.2, grande('F10_neymar_selecao', 960), W * 0.32, 960)
    f = contador(f, t, w('79', 126.6), w('79', 126.6) + 0.6, 0, 79, 430, -60, 380, AMAR)
    return gigante(f, t, w('gols', 127.3), 'GOLS', 430, 200, 130, BRANCO, 0.04)

def E_gabi1(t, tl):  # 128.1-130.0
    f = cortes(128.1, t, [(1.0, 'V03', 294.0), (0.9, 'V03', 320.0)])
    tela(); return legenda(f, t, 128.2, 'GABIGOL', 'ARTILHEIRO DO SANTOS EM 2026')

def E_gabi2(t, tl):  # 130.0-132.3
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (2.3, 0, 0, 1.04)])
    f = subir(f, t, 130.0, grande('F03_gabigol', 960), W * 0.33, 960)
    return gigante(f, t, w('artilheiro', 129.8) if w('artilheiro', 129.8) > 130 else 130.1, 'ARTILHEIRO', 400, -40, 170, VERM, 0.04)

def E_coutinho(t, tl):  # 132.3-138.1  (o fim da frase foi cortado da narração: ver emendar.py)
    f = cortes(132.3, t, [(1.4, 'V04', 6.0), (1.4, 'V04', 9.0), (1.6, 'V04', 18.0), (1.4, 'V04', 27.0)])
    tela(); f = legenda(f, t, 132.4, 'PHILIPPE COUTINHO', 'ESTREIA NO MORUMBIS')
    return texto_tela(f, t, 134.5, 'COMEÇOU A JOGADA DA VIRADA', H * 0.16, 110, AMAR)

def E_arthur(t, tl):  # 138.1-142.8
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (4.7, 30, 0, 1.04)])
    f = maquina(f, t, 138.12, 'ARTHUR · MEIO-CAMPO')
    f = subir(f, t, 138.1, grande('F05_arthur', 960), W * 0.3, 960)
    f = gigante(f, t, w('Barcelona', 139.0), 'EX-BARCELONA', 420, -150, 120, PRETO, 0.03)
    f = gigante(f, t, w('Juventus', 139.8), 'EX-JUVENTUS', 420, 0, 120, PRETO, 0.03)
    return rotulo_mundo(f, t, w('ritmo', 141.3), marca_texto('DITA O RITMO', 70), 420, 160, -2)

def E_cebola(t, tl):  # 142.8-148.0
    f = cortes(142.8, t, [(1.3, 'V01', 118.0), (1.3, 'V01', 79.0), (1.3, 'V01', 102.0), (1.3, 'V01', 131.0)])
    tela(); f = legenda(f, t, 142.9, 'EVERTON CEBOLINHA', '3 GOLS NO 4 x 0 SOBRE O BOTAFOGO')
    return flash(f, t, 142.8, 0.2, 0.6)

def E_juntos(t, tl):  # 148.0-155.1
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (7.1, 0, 10, 1.05)])
    f = maquina(f, t, 148.02, 'AGORA PENSA', 46, 26, (30, 20, 14))
    f = quinteto(f, t, 148.1, 0.16, y=-30, alt=480)
    f = gigante(f, t, w('cinco', 152.6), 'OS 5 JUNTOS', 0, -330, 110, PRETO, 0.035)
    return carimbo(f, t, w('nunca', 150.5), 'NUNCA', 0, 340, -8, 170)

def E_teve(t, tl):  # 155.1-158.9
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.8, 0, 0, 1.04)])
    f = deslizar(f, t, w('lesão', 155.3), nota([('LESÃO', VERM)], 420, 90), -560, 0, -4, -60, 40)
    f = deslizar(f, t, w('suspensão', 156.4), nota([('SUSPENSÃO', VERM)], 460, 90), 0, -40, 3, 0, 60)
    return deslizar(f, t, w('reforço', 157.5), nota([('REFORÇO', PRETO), ('CHEGANDO NO MEIO', PRETO)], 480, 70), 560, 20, -3, 60, 40)

def E_pre(t, tl):  # 158.9-162.4
    f = cortes(158.9, t, [(1.2, 'V07', 36.0), (1.2, 'V07', 50.5), (1.1, 'V07', 56.0)])
    tela(); return legenda(f, t, 159.0, 'PRÉ-TEMPORADA INTEIRA', 'O QUINTETO JUNTO')

def E_treino(t, tl):  # 162.4-164.3
    f = vid('V05', 60.0, tl, 1.9)
    return texto_tela(f, t, w('tempo', 163.3), 'TEMPO PRA TREINAR', H * 0.86, 120, AMAR)

def E_medo(t, tl):  # 164.3-167.6
    f = cena(tl, 'vermelho', [(0, 0, 0, 1.0), (3.3, 0, 0, 1.04)])
    f = subir(f, t, 164.3, grande('F02_neymar_comemora', 900), W * 0.3, 900)
    f = gigante(f, t, w('medo', 165.8), 'MEDO', W * 0.7, H * 0.4, 330, BRANCO, 0.05, mundo=False, sombra=True)
    f = gigante(f, t, w('verdade', 166.3), 'DE VERDADE', W * 0.7, H * 0.66, 130, AMAR, 0.04, mundo=False, sombra=True)
    dx, dy = tremer(t, w('medo', 165.8), 18); return deslocar(f, dx, dy)

# ================= bloco 4: a renovação do Neymar (2:47-3:25) =================
def N_mais(t, tl):  # 167.6-168.8
    return preto_txt(t, tl, 167.6, 'E TEM MAIS')

def N_fontes(t, tl):  # 168.8-173.0
    f = cena(tl, 'papel', [(0, -100, 0, 1.0), (4.2, 100, 0, 1.03)])
    f = maquina(f, t, 168.82, 'SEGUNDO A IMPRENSA')
    f = deslizar(f, t, w('Jornal', 169.0), nota([('JORNAL AS', VERM), ('ESPANHA', PRETO)], 420, 80), -560, -20, -4, -60, 40)
    f = deslizar(f, t, w('lance', 171.6), nota([('LANCE!', PRETO)], 380, 90), 0, 40, 3, 0, 60)
    return deslizar(f, t, w('news', 172.4), nota([('BAND NEWS', PRETO)], 420, 90), 560, -10, -3, 60, 40)

def N_2027(t, tl):  # 173.0-177.2
    f = cena(tl, 'marinho', [(0, 0, 0, 1.0), (4.2, 20, 0, 1.04)])
    f = maquina(f, t, 173.02, 'RENOVAÇÃO DO NEYMAR', 46, 26, (220, 225, 240))
    f = subir(f, t, 173.0, grande('F01_neymar_frontal', 960), W * 0.3, 960)
    f = gigante(f, t, w('dezembro', 174.6), 'ATÉ DEZEMBRO', W * 0.7, H * 0.3, 120, BRANCO, 0.04, mundo=False, sombra=True)
    f = gigante(f, t, w('2027', 175.4), '2027', W * 0.7, H * 0.52, 300, AMAR, 0.06, mundo=False, sombra=True)
    tela(); return carimbo(f, t, w('encaminhada', 176.5), 'ENCAMINHADA', 380, 330, -7, 110)

def N_decidir(t, tl):  # 177.2-181.9
    f = escuro(vid('V07', 6.0, tl, 4.7), 0.6)
    f = texto_tela(f, t, w('decidir', 178.8), 'SÓ IA DECIDIR', H * 0.36, 150)
    return texto_tela(f, t, w('fim', 180.3), 'DEPOIS DO BRASILEIRÃO', H * 0.54, 150, AMAR)

def N_classif(t, tl):  # 181.9-183.2
    f = escuro(vid('V02', 270.0, tl, 1.3), 0.6)
    return cair(f, t, 181.9, A_LIBER, 0, -40, 0, 0.9)

def N_feliz(t, tl):  # 183.2-187.7
    f = cortes(183.2, t, [(1.5, 'V07', 16.0), (1.5, 'V07', 26.0), (1.5, 'V07', 46.0)])
    tela(); return legenda(f, t, w('feliz', 185.6), 'FELIZ NO DIA A DIA DO CT', 'SEGUNDO OS RELATOS')

def N_detalhe(t, tl):  # 187.7-189.3
    return preto_txt(t, tl, 187.7, 'UM DETALHE', AMAR)

def N_salario(t, tl):  # 189.3-197.7
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (8.4, 30, 0, 1.05)])
    f = maquina(f, t, 189.32, 'SEGUNDO AS REPORTAGENS')
    f = cair(f, t, 189.4, mini('F01_neymar_frontal', 640), -560, 40, -5, 1.0)
    f = gigante(f, t, w('aumento', 190.8), 'SEM AUMENTO', 300, -150, 160, PRETO, 0.04)
    f = tracar(f, t, w('redução', 195.0), [(300, -20), (300, 180)], 0.3, VERM, 10, seta=True)
    return gigante(f, t, w('redução', 195.0) + 0.3, 'NOVA REDUÇÃO?', 300, 280, 140, VERM, 0.04)

def N_menos(t, tl):  # 197.7-205.8
    f = card('V10', 975.0, tl, 8.1)
    f = texto_tela(f, t, w('maior', 198.4), 'O MAIOR DO BRASILEIRÃO', H * 0.1, 100)
    if t < w('igual', 204.0): return texto_tela(f, t, w('ano', 201.0), 'MAIS UM ANO', H * 0.9, 120, AMAR)
    return texto_tela(f, t, w('igual', 204.0), 'GANHANDO IGUAL OU MENOS', H * 0.9, 110, AMAR)

# ================= bloco 5: o outro lado da balança (3:25-4:17) =================
def B_balanca(t, tl):  # 205.8-210.6
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (4.8, 0, 0, 1.05)])
    f = tracar(f, t, 205.9, [(0, 260), (0, -120)], 0.25, BRANCO, 9)
    f = tracar(f, t, 206.2, [(-500, -40), (500, -200)], 0.3, BRANCO, 9)
    f = tracar(f, t, 206.5, [(-500, -40), (-500, 90)], 0.15, BRANCO, 6)
    f = tracar(f, t, 206.6, [(-660, 90), (-340, 90)], 0.15, BRANCO, 9)
    f = tracar(f, t, 206.5, [(500, -200), (500, -70)], 0.15, BRANCO, 6)
    f = tracar(f, t, 206.6, [(340, -70), (660, -70)], 0.15, BRANCO, 9)
    f = cair(f, t, 206.7, A_SANTOS, -500, 10, -4, 0.45)
    f = gigante(f, t, w('lado', 207.9), '?', 500, -150, 140, VERM, 0.04)
    f = gigante(f, t, w('outro', 207.0), 'O OUTRO LADO', 0, 340, 120, BRANCO, 0.035)
    return gigante(f, t, w('medo', 209.0), 'O MEDO MUDA DE LADO', 0, -330, 100, VERM, 0.03)

def B_contrato(t, tl):  # 210.6-217.2
    f = cena(tl, 'tapete', [(0, 0, 0, 1.0), (6.6, 0, 0, 1.04)])
    f = maquina(f, t, 210.62, 'AQUELE QUINTETO', 46, 30, (235, 245, 238))
    f = quinteto(f, t, 210.7, 0.15)
    return carimbo(f, t, w('dezembro', 215.8), 'CONTRATO ATÉ DEZ/2026', 0, 330, -6, 110)

def B_quatro(t, tl):  # 217.2-222.7
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (5.5, 0, 0, 1.04)])
    f = maquina(f, t, 217.22, 'CONTRATO TERMINANDO')
    for i, (nm, pal, p0) in enumerate([('F01_neymar_frontal', 'Neymar', 217.3), ('F04_coutinho', 'Coutinho', 218.9),
                                       ('F05_arthur', 'Artur', 219.7), ('F06_cebolinha', 'Cebolinha', 220.5)]):
        f = cair(f, t, w(pal, p0), grande(nm, 560, borda=12), -660 + i * 440, 0, (-4, 3, -3, 4)[i], 1.0)
    return rotulo_mundo(f, t, w('situação', 221.6), tarja('NESSA SITUAÇÃO', 70), 0, 360, -2)

def B_encaminhados(t, tl):  # 222.7-227.9
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (5.2, 0, 0, 1.04)])
    f = maquina(f, t, 222.72, 'OS MAIS ENCAMINHADOS')
    f = subir(f, t, w('Neymar', 225.5), grande('F01_neymar_frontal', 900), W * 0.28, 900)
    f = subir(f, t, w('Cebolinha', 226.6), grande('F06_cebolinha', 900), W * 0.72, 900)
    return f

def B_complicado(t, tl):  # 227.9-231.7
    f = cena(tl, 'vermelho', [(0, 0, 0, 1.0), (3.8, 0, 0, 1.04)])
    f = subir(f, t, 227.9, grande('F03_gabigol', 960), W * 0.3, 960)
    f = gigante(f, t, w('complicado', 228.9), 'O MAIS', W * 0.7, H * 0.32, 150, BRANCO, 0.04, mundo=False, sombra=True)
    return gigante(f, t, w('complicado', 228.9) + 0.2, 'COMPLICADO', W * 0.7, H * 0.52, 170, AMAR, 0.04, mundo=False, sombra=True)

def B_cruzeiro(t, tl):  # 231.7-237.7
    f = cena(tl, 'kraft', [(0, -60, 0, 1.0), (6.0, 60, 0, 1.04)])
    f = maquina(f, t, 231.72, 'EMPRÉSTIMO ATÉ DEZEMBRO DE 2026')
    f = cair(f, t, w('Cruzeiro', 232.8), A_CRUZ, -520, -40, -5, 1.1)
    f = cair(f, t, w('Gabigol', 231.8), grande('F03_gabigol', 600, borda=12), 400, 0, 4, 1.0)
    f = tracar(f, t, w('emprestado', 232.4), [(-330, -40), (150, -40)], 0.3, VERM, 9, seta=True)
    return carimbo(f, t, w('não', 235.8), 'NÃO QUER EMPRESTAR DE NOVO', 0, 330, -6, 95)

def B_comprar(t, tl):  # 237.7-240.3
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (2.6, 0, 0, 1.05)])
    f = gigante(f, t, w('ficar', 237.9), 'PRA FICAR', 0, -120, 150, PRETO, 0.04)
    return rotulo_mundo(f, t, w('comprar', 239.0), marca_texto('O SANTOS TERIA QUE COMPRAR', 80), 0, 80, -2)

def B_torcedor(t, tl):  # 240.3-243.5
    f = cortes(240.3, t, [(1.6, 'V02', 540.0), (1.6, 'V02', 496.0)])
    tela(); return texto_tela(f, t, w('encaixar', 242.6), 'O TIME ENCAIXOU', H * 0.86, 120)

def B_metade(t, tl):  # 243.5-247.5
    f = cena(tl, 'tapete', [(0, 0, 0, 1.0), (4.0, 0, 0, 1.04)])
    f = quinteto(f, t, 243.5, 0.08)
    if t >= w('metade', 244.6):
        f = quinteto(f, t, 0, 0, cinza=('F03_gabigol', 'F04_coutinho', 'F05_arthur'))
    return carimbo(f, t, w('embora', 245.7), 'METADE PODE IR EMBORA', 0, 330, -6, 110)

def B_duas(t, tl):  # 247.5-256.1
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (8.6, 0, 10, 1.05)])
    f = maquina(f, t, 247.52, 'PRA COMPRAR ALGUÉM', 46, 26, (30, 20, 14))
    f = gigante(f, t, w('duas', 249.8), '2 COISAS', 0, -300, 120, PRETO, 0.04)
    f = postit(f, t, w('Dinheiro', 250.7), ['1.', 'dinheiro'], -360, 20, -6, 330)
    f = postit(f, t, w('permissão', 251.6), ['2.', 'permissão', 'p/ registrar'], 360, 20, 5, 330)
    return carimbo(f, t, w('problema', 255.0), 'PROBLEMA NAS DUAS', 0, 330, -7, 110)

# ================= bloco 6: dinheiro e transfer ban (4:16-5:10) =================
def M_simples(t, tl):  # 256.1-258.7
    return preto_txt(t, tl, w('exemplo', 256.6) - 0.1, 'EXEMPLO SIMPLES', AMAR, 200)

def M_622(t, tl):  # 258.7-265.2
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (6.5, 0, 0, 1.05)])
    f = maquina(f, t, 258.72, 'ORÇAMENTO DO SANTOS PARA 2027', 46, 26, (235, 235, 235))
    f = gigante(f, t, w('receita', 262.0), 'RECEITA', 0, -200, 110, BRANCO, 0.04)
    return contador(f, t, w('622', 262.4), w('622', 262.4) + 0.8, 0, 622, 0, 20, 260, (90, 220, 110), 'R$ {:d} MI')

def M_193(t, tl):  # 265.2-270.6
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (5.4, 0, 0, 1.05)])
    f = maquina(f, t, 265.22, 'PREVISÃO PARA O FIM DO ANO', 46, 26, (235, 235, 235))
    f = gigante(f, t, w('déficit', 266.9), 'DÉFICIT', 0, -200, 110, BRANCO, 0.04)
    return contador(f, t, w('193', 268.0), w('193', 268.0) + 0.8, 0, 193, 0, 20, 260, (240, 60, 60), '- R$ {:d} MI')

def M_131(t, tl):  # 270.6-274.1
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.5, 0, 0, 1.05)])
    f = maquina(f, t, 270.62, 'É COMO SE')
    f = gigante(f, t, w('ganhar', 271.0), 'GANHA 100', -420, -20, 180, VERDE, 0.04)
    f = gigante(f, t, w('gastar', 272.4), 'GASTA 131', 420, -20, 180, VERM, 0.04)
    return tracar(f, t, w('131', 273.0) + 0.2, [(150, 120), (700, 120)], 0.25, VERM, 9)

def M_urgente(t, tl):  # 274.1-276.2
    return preto_txt(t, tl, 274.1, 'AINDA MAIS URGENTE', VERM, 180)

def M_ban(t, tl):  # 276.2-281.8
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (5.6, 0, 0, 1.05)])
    f = maquina(f, t, 276.22, 'PUNIÇÃO DA FIFA · DÍVIDAS COM OUTROS CLUBES')
    f = cair(f, t, 276.3, A_SANTOS_C, 0, -200, 0, 0.8)
    return carimbo(f, t, w('transfer', 278.6), 'TRANSFER BAN', 0, 200, -8, 200)

def M_15(t, tl):  # 281.8-287.8
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (6.0, 30, 0, 1.05)])
    f = maquina(f, t, 281.82, 'SEGUNDO AS REPORTAGENS')
    for i in range(5):
        f = carimbo(f, t, w('quatro', 282.9) + i * 0.18, 'PUNIDO', -700 + i * 350, -230, (-8, 6, -4, 8, -6)[i], 70 if i < 4 else 60)
    f = gigante(f, t, w('punições', 283.6), '4 OU 5 PUNIÇÕES', 0, -60, 120, PRETO, 0.035)
    return contador(f, t, w('15', 285.0), w('15', 285.0) + 0.5, 0, 15, 0, 180, 200, VERM, 'CERCA DE R$ {:d} MI')

def M_registro(t, tl):  # 287.8-292.1
    f = escuro(vid('V06', 1540.0, tl, 4.3, pbk=0.7), 0.55)
    f = texto_tela(f, t, w('pago', 288.4), 'ENQUANTO NÃO PAGAR', H * 0.34, 130)
    f = texto_tela(f, t, w('registrar', 290.3), 'NADA DE JOGADOR NOVO', H * 0.52, 150, VERM)
    return f

def M_zero(t, tl):  # 292.1-297.9
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (5.8, 0, 0, 1.05)])
    f = maquina(f, t, 292.12, 'REFORÇOS CONFIRMADOS PARA 2027', 46, 26, (235, 235, 235))
    f = gigante(f, t, w('nenhum', 294.0), '0', 0, -40, 460, BRANCO, 0.05)
    return gigante(f, t, w('reforço', 294.4), 'REFORÇOS', 0, 260, 120, VERM, 0.04)

def M_sondagens(t, tl):  # 297.9-307.5  nomes no radar + as sondagens que a narração cita
    f = cena(tl, 'cortica', [(0, -330, 0, 1.0), (2.4, -330, 0, 1.0), (4.0, 0, 0, 1.0), (9.6, 330, 0, 1.03)])
    f = maquina(f, t, 297.92, 'OS NOMES QUE APARECEM', 46, 26, (30, 20, 14))
    radar = [(298.1, 'GANSO', 'FIM DE CONTRATO NO FLU', -700, -300, -3),
             (298.5, 'EMERSON PALMIERI', 'OLYMPIQUE DE MARSELHA', -680, -95, 2),
             (298.9, 'RODRYGO', 'REAL MADRID · IMPROVÁVEL', -700, 110, -2)]
    for t0, a, b, x, y, ang in radar:
        f = deslizar(f, t, t0, nota([(a, PRETO), (b, VERM)], 640, 66), x, y, ang, -50, 40)
    f = carimbo(f, t, w('sondagens', 299.5), 'SÓ SONDAGENS', -420, 370, -7, 100)
    f = cair(f, t, w('Botafogo', 303.0), A_BOTA, 20, -260, -5, 0.8)
    f = deslizar(f, t, w('Danilo', 300.9), nota([('DANILO', PRETO), ('VOLANTE · BOTAFOGO', VERM)], 460, 66), 40, -40, -3, 0, 60)
    f = deslizar(f, t, w('Alex', 302.0), nota([('ALEX TELLES', PRETO), ('LATERAL · BOTAFOGO', VERM)], 460, 66), 120, 190, 3, 0, 60)
    f = deslizar(f, t, w('Weverton', 304.3), nota([('WEVERTON', PRETO), ('GOLEIRO · GRÊMIO', VERM)], 460, 66), 600, -150, -3, 60, 40)
    return deslizar(f, t, w('jovens', 306.1), nota([('2 JOVENS', PRETO), ('CORITIBA', VERM)], 400, 66), 640, 120, 4, 60, 40)

# ================= bloco 7: a eleição (5:07-5:29) =================
def L_prometi(t, tl):  # 307.5-310.9
    f = preto_txt(t, tl, 307.6, 'O DETALHE', AMAR)
    return texto_tela(f, t, w('prometi', 309.0), 'QUE EU TE PROMETI', H * 0.74, 110, (200, 200, 200))

def L_eleicao(t, tl):  # 310.9-312.1
    f = escuro(vid('V09', 6.0, tl, 1.2), 0.7)
    f = flash(f, t, 310.9, 0.2, 0.7)
    return texto_tela(f, t, 311.0, 'A ELEIÇÃO', H * 0.42, 230)

def L_dia(t, tl):  # 312.1-319.4  "dia 12 de dezembro, o Santos escolhe o presidente pro triênio 2027 a 2029"
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (7.3, 0, 0, 1.05)])
    f = maquina(f, t, 312.12, 'ELEIÇÃO DO SANTOS')
    f = cair(f, t, 312.3, A_SANTOS_C, -600, 40, -5, 0.8)
    f = gigante(f, t, w('12', 312.8), '12 DE DEZEMBRO', 220, -150, 150, PRETO, 0.035)
    f = gigante(f, t, w('presidente', 315.0), 'PRESIDENTE', 220, 30, 110, VERM, 0.035)
    return rotulo_mundo(f, t, w('2027', 316.3), marca_texto('TRIÊNIO 2027-2029', 76), 220, 190, -2)

def L_chapas(t, tl):  # 319.4-324.2  os três candidatos e o resultado (na tela)
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (4.8, 0, 0, 1.04)])
    f = maquina(f, t, 319.42, 'OS CANDIDATOS', 46, 26, (30, 20, 14))
    f = cair(f, t, w('Marcelo', 319.4), mini('F08_marcelo_teixeira', 620), -420, 40, -4, 1.0)
    f = deslizar(f, t, w('Maurício', 321.8), nota([('MAURÍCIO MARUCA', PRETO)], 460, 74), 380, -110, 3, 60, 40)
    f = deslizar(f, t, w('Ivano', 323.0), nota([('IVAN LUDOVICE', PRETO)], 440, 74), 380, 60, -3, 60, 40)
    return carimbo(f, t, 323.6, 'REELEITO', -420, 280, -8, 130)

def L_posse(t, tl):  # 324.2-329.2  resultado e as renovações depois da posse
    f = cortes(324.2, t, [(2.4, 'V09', 9.0), (2.6, 'V09', 30.0)])
    tela(); f = legenda(f, t, 324.3, 'MARCELO TEIXEIRA', 'REELEITO · MAIS DE 6 MIL VOTOS · ATÉ 2029', 110, 740)
    f = texto_tela(f, t, w('Neymar', 326.0), 'RENOVAÇÃO DO NEYMAR', H * 0.14, 110, AMAR)
    return texto_tela(f, t, w('depois', 327.9), 'SÓ DEPOIS DA POSSE', H * 0.28, 120)

# ================= bloco 8: na balança (5:29-6:28) =================
def V_balanca(t, tl):  # 329.2-331.1
    f = cena(tl, 'lousa', [(0, 0, 0, 1.06), (1.9, 0, 0, 1.0)])
    f = tracar(f, t, 329.3, [(0, 260), (0, -140)], 0.25, BRANCO, 9)
    f = tracar(f, t, 329.5, [(-500, -140), (500, -140)], 0.3, BRANCO, 9)
    return gigante(f, t, w('balança', 330.0), 'NA BALANÇA', 0, 340, 130, AMAR, 0.035)

def V_lados(t, tl):  # 331.1-354.8  lado bom (verde) e lado ruim (vermelho)
    f = cena(tl, 'papel', [(0, -480, 0, 1.0), (12.0, -480, 0, 1.02), (13.4, 480, 0, 1.0), (23.7, 480, 0, 1.03)])
    f = gigante(f, t, 331.2, 'DE UM LADO', -480, -320, 110, VERDE, 0.03)
    bons = [('rebaixamento', 333.5, 'SAIU DA BEIRA DO Z-4'), ('G4', 336.2, 'CAMPANHA DE G4 NO RETORNO'),
            ('técnico', 337.4, 'TÉCNICO QUE ACHOU O ENCAIXE'), ('Neymar', 339.8, 'NEYMAR QUERENDO FICAR'),
            ('libertadores', 341.4, 'LIBERTADORES DE VOLTA')]
    for i, (pal, p0, txt) in enumerate(bons):
        f = deslizar(f, t, w(pal, p0), nota([('+ ' + txt, VERDE)], 860, 76), -480, -140 + i * 150, (-2, 2, -1, 2, -2)[i], -60, 0)
    f = gigante(f, t, w('outro', 344.4), 'DO OUTRO', 480, -320, 110, VERM, 0.03)
    ruins = [('elenco', 344.8, 'ELENCO COM CONTRATO ACABANDO'), ('artilheiro', 346.4, 'ARTILHEIRO DE OUTRO CLUBE'),
             ('déficit', 349.0, 'DÉFICIT DE QUASE R$ 200 MI'), ('FIFA', 351.6, 'FIFA BARRANDO REFORÇOS')]
    for i, (pal, p0, txt) in enumerate(ruins):
        f = deslizar(f, t, w(pal, p0), nota([('- ' + txt, VERM)], 860, 76), 480, -140 + i * 150, (2, -2, 1, -2)[i], 60, 0)
    return f

def V_real(t, tl):  # 354.8-357.9
    f = cena(tl, 'vermelho', [(0, 0, 0, 1.0), (3.1, 0, 0, 1.04)])
    f = gigante(f, t, w('medo', 355.4), 'O MEDO É REAL', W / 2, H * 0.36, 200, BRANCO, 0.04, mundo=False, sombra=True)
    return gigante(f, t, w('condição', 356.9), 'MAS TEM CONDIÇÃO', W / 2, H * 0.6, 150, AMAR, 0.04, mundo=False, sombra=True)

def V_se(t, tl):  # 357.9-364.2
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (6.3, 0, 0, 1.05)])
    f = maquina(f, t, 357.92, 'SE O SANTOS CONSEGUIR', 46, 26, (30, 20, 14))
    f = postit(f, t, w('manter', 358.6), ['manter', 'a base'], -560, -40, -6, 320)
    f = postit(f, t, w('resolver', 359.8), ['resolver', 'o transfer', 'ban'], -100, -20, 5, 320)
    f = deslizar(f, t, w('estreia', 361.2), nota([('ESTREIA NO PAULISTA', PRETO), ('10 DE JANEIRO', VERM)], 520, 74), 520, -20, -3, 60, 40)
    return circulo(f, t, w('10', 362.9), 520, 30, 300, 110, 0.4)

def V_enfrentar(t, tl):  # 364.2-369.2
    f = escuro(vid('V02', 252.0, tl, 5.0), 0.6)
    f = texto_tela(f, t, w('menos', 365.6), 'UM DOS TIMES QUE EU MENOS', H * 0.36, 120)
    return texto_tela(f, t, w('enfrentar', 366.4), 'QUERIA ENFRENTAR EM 2027', H * 0.52, 140, AMAR)

def V_zero(t, tl):  # 369.2-376.2
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (7.0, 0, 0, 1.05)])
    f = maquina(f, t, 369.22, 'AGORA, SE O QUINTETO SE DESFIZER', 46, 26, (235, 235, 235))
    f = quinteto(f, t, 369.3, 0.1, cinza=tuple(ELENCO), y=-60, alt=440)
    f = gigante(f, t, w('Estaca', 372.6), 'ESTACA ZERO', 0, 260, 160, VERM, 0.04)
    return deslizar(f, t, w('lembrança', 375.4), polaroid(pb(F09, 1.0), 420, 'uma boa lembrança', fx=0.5, fy=0.4), 600, 120, 6, 60, 40)

def V_preliminar(t, tl):  # 376.2-381.8
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (5.6, 0, 0, 1.05)])
    f = maquina(f, t, 376.22, 'E AINDA TEM UM DETALHE', 46, 26, (220, 220, 220))
    f = cair(f, t, w('vaga', 378.0), A_LIBER, 0, -80, 0, 1.0)
    return rotulo_mundo(f, t, w('preliminar', 379.8), marca_texto('FASE PRELIMINAR', 90), 0, 300, -2)

def V_decisivo(t, tl):  # 381.8-388.7
    f = cortes(381.8, t, [(2.3, 'V03', 162.0), (2.3, 'V03', 120.0), (2.3, 'V03', 270.0)])
    tela(); f = escuro(f, 0.75)
    f = texto_tela(f, t, w('decisivo', 383.4), 'JOGO DECISIVO NO COMEÇO DO ANO', H * 0.2, 110)
    return texto_tela(f, t, w('pronto', 387.3) - 0.6, 'ANTES DO TIME ESTAR PRONTO', H * 0.82, 120, AMAR)

# ================= bloco 9: fecho (6:28-6:56) =================
def Z_atras(t, tl):  # 388.7-392.6
    f = cena(tl, 'lousa', [(0, 0, 0, 1.0), (3.9, 0, 0, 1.05)])
    f = gigante(f, t, 388.8, 'SEIS MESES ATRÁS', 0, -200, 130, BRANCO, 0.035)
    f = cair(f, t, w('Santos', 389.6), A_SANTOS, -450, 40, -6, 0.9)
    return carimbo(f, t, w('ponto', 390.6), '1 PONTO DA SÉRIE B', 200, 60, -6, 120)

def Z_hoje(t, tl):  # 392.6-396.2
    f = escuro(vid('V02', 24.0, tl, 3.6), 0.65)
    f = cair(f, t, w('libertadores', 394.6), A_LIBER, 0, -90, 0, 0.9)
    return texto_tela(f, t, w('assusta', 394.0), 'ASSUSTA NA LIBERTADORES?', H * 0.84, 120, AMAR)

def Z_muda(t, tl):  # 396.2-398.7
    f = cortes(396.2, t, [(1.2, 'V01', 104.0), (1.3, 'V01', 46.0)])
    tela(); return texto_tela(f, t, w('rápido', 396.7), 'O FUTEBOL MUDA RÁPIDO', H * 0.86, 120)

def Z_capitulo(t, tl):  # 398.7-406.9
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (8.2, 0, 0, 1.05)])
    f = maquina(f, t, 398.72, 'O PRÓXIMO CAPÍTULO DO SANTOS')
    f = gigante(f, t, w('longe', 401.8), 'LONGE DO CAMPO', 0, -280, 140, PRETO, 0.035)
    f = deslizar(f, t, w('eleição', 403.0), nota([('NA ELEIÇÃO', VERM)], 420, 80), -560, 60, -4, -60, 40)
    f = deslizar(f, t, w('caixa', 404.2), nota([('NO CAIXA', VERM)], 400, 80), 0, 100, 3, 0, 60)
    return deslizar(f, t, w('mesa', 405.0), nota([('NA MESA DE', VERM), ('NEGOCIAÇÃO', VERM)], 420, 70), 560, 60, -3, 60, 40)

def Z_pergunta(t, tl):  # 406.9-413.5
    f = cena(tl, 'vermelho', [(0, 0, 0, 1.0), (6.6, 0, 0, 1.04)])
    f = subir(f, t, 406.9, grande('F01_neymar_frontal', 960), W * 0.3, 960)
    f = gigante(f, t, w('medo', 409.0), 'MEDO', W * 0.74, H * 0.24, 200, BRANCO, 0.05, mundo=False, sombra=True)
    f = gigante(f, t, w('ou', 409.4), 'OU', W * 0.74, H * 0.4, 100, (255, 225, 220), 0.05, mundo=False, sombra=True)
    f = gigante(f, t, w('empolgação', 409.9), 'EMPOLGAÇÃO?', W * 0.74, H * 0.55, 130, AMAR, 0.04, mundo=False, sombra=True)
    return botao_comente(f, t, w('Comenta', 411.0))

LOGO_G = com_sombra(encolher(ler(v3.LOGO_P), 620), 10, 0, 6, 0.7)
def C_fim(t, tl):
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (3.0, 0, 0, 1.04)])
    k = oexpo(tl / 0.4)
    colar(f, LOGO_G, W / 2, H * 0.36, 0.8 + 0.2 * k, 0, cl(tl / 0.2))
    fr, fps = v2.clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    f = colar(f, chroma(q), W / 2, H * 0.72, 0.85)
    return (f.astype(np.float32) * (1 - io((tl - 2.4) / 0.6))).astype(np.uint8)

PLANOS = [
    (0.00, 1.04, S_escuta), (1.04, 3.52, S_junho), (3.52, 8.34, S_21), (8.34, 10.80, S_6meses),
    (10.80, 16.90, S_terceira), (16.90, 20.28, S_4x0), (20.28, 23.44, S_liberta), (23.44, 27.82, S_medo),
    (27.82, 29.74, S_soque), (29.74, 33.62, S_assustar), (33.62, 37.04, S_desmontar), (37.04, 46.44, S_motivos),
    (46.44, 49.06, S_fora), (49.06, 52.32, S_inscreve), (52.32, 55.78, S_volta), (55.78, 59.28, S_elenco),
    (59.28, 64.06, S_turno),
    (64.06, 66.0, D_vaias), (66.0, 68.6, D_embaixo), (68.6, 70.7, D_cair), (70.7, 72.7, D_parada), (72.7, 74.3, D_voltou),
    (74.3, 76.7, D_outro), (76.7, 78.0, D_cuca), (78.0, 80.4, D_fora), (80.4, 84.9, D_5vit), (84.9, 87.0, D_saopaulo),
    (87.0, 91.9, D_lider), (91.9, 94.9, D_35), (94.9, 101.3, D_g4), (101.3, 108.9, D_conta), (108.9, 114.3, D_vaga),
    (114.3, 116.6, D_soque2), (116.6, 118.6, D_quem),
    (118.6, 120.9, E_olha), (120.9, 123.2, E_ney1), (123.2, 128.1, E_ney2), (128.1, 130.0, E_gabi1), (130.0, 132.3, E_gabi2),
    (132.3, 138.1, E_coutinho), (138.1, 142.8, E_arthur), (142.8, 148.0, E_cebola), (148.0, 155.1, E_juntos),
    (155.1, 158.9, E_teve), (158.9, 162.4, E_pre), (162.4, 164.3, E_treino), (164.3, 167.6, E_medo),
    (167.6, 168.8, N_mais), (168.8, 173.0, N_fontes), (173.0, 177.2, N_2027), (177.2, 181.9, N_decidir),
    (181.9, 183.2, N_classif), (183.2, 187.7, N_feliz), (187.7, 189.3, N_detalhe), (189.3, 197.7, N_salario),
    (197.7, 205.8, N_menos),
    (205.8, 210.6, B_balanca), (210.6, 217.2, B_contrato), (217.2, 222.7, B_quatro), (222.7, 227.9, B_encaminhados),
    (227.9, 231.7, B_complicado), (231.7, 237.7, B_cruzeiro), (237.7, 240.3, B_comprar), (240.3, 243.5, B_torcedor),
    (243.5, 247.5, B_metade), (247.5, 256.1, B_duas),
    (256.1, 258.7, M_simples), (258.7, 265.2, M_622), (265.2, 270.6, M_193), (270.6, 274.1, M_131),
    (274.1, 276.2, M_urgente), (276.2, 281.8, M_ban), (281.8, 287.8, M_15), (287.8, 292.1, M_registro),
    (292.1, 297.9, M_zero), (297.9, 307.5, M_sondagens),
    (307.5, 310.9, L_prometi), (310.9, 312.1, L_eleicao), (312.1, 319.4, L_dia), (319.4, 324.2, L_chapas), (324.2, 329.2, L_posse),
    (329.2, 331.1, V_balanca), (331.1, 354.8, V_lados), (354.8, 357.9, V_real), (357.9, 364.2, V_se),
    (364.2, 369.2, V_enfrentar), (369.2, 376.2, V_zero), (376.2, 381.8, V_preliminar), (381.8, 388.7, V_decisivo),
    (388.7, 392.6, Z_atras), (392.6, 396.2, Z_hoje), (396.2, 398.7, Z_muda), (398.7, 406.9, Z_capitulo),
    (406.9, 413.5, Z_pergunta), (413.5, 416.3, C_fim),
]
for (a, b, _), (c, d, _) in zip(PLANOS, PLANOS[1:]):
    assert abs(b - c) < 1e-6, (b, c)

# ---------------- emendas da narração (trechos regravados) ----------------
# Os planos estão no tempo da narração original. Cada emenda (a, b, novo) diz que o trecho a-b
# da gravação original foi trocado por outro de duração 'novo'; o resto anda junto.
_EM = os.path.join(AQUI, 'dados', 'emendas.json')
EMENDAS = json.load(open(_EM)) if os.path.exists(_EM) else []
def novo(x):
    d = 0.0
    for a, b, n in EMENDAS:
        if x >= b: d += n - (b - a)
        elif x > a: return a + d + (x - a) * n / (b - a)
    return x + d
def antigo(y):
    d = 0.0
    for a, b, n in EMENDAS:
        if y >= b + d + n - (b - a): d += n - (b - a)
        elif y > a + d: return a + (y - a - d) * (b - a) / n
    return y - d
DUR = novo(416.3)

def quadro(t, i=0):
    t = antigo(t); tela()
    for a, b, fn in PLANOS:
        if a <= t < b: return v3.acabar3(fn(t, t - a), t, i)
    a, b, fn = PLANOS[-1]; return v3.acabar3(fn(t, t - a), t, i)

if __name__ == '__main__':
    arg = sys.argv[3] if len(sys.argv) > 3 else ''
    n = int(DUR * FPS)
    if arg == 'eventos':
        for a, b, fn in PLANOS:  # passa por cada plano em passos de 0,25 s: cada elemento anota sua entrada
            t = a
            while t < b:
                fn(t, t - a); t += 0.25
            fn(b - 0.01, b - 0.01 - a)
        json.dump(sorted((k, round(novo(x), 2), e) for k, x, e in EVENTOS), open(OUT, 'w')); print(len(EVENTOS), 'eventos'); sys.exit()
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
