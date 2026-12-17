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
A_CRUZ = esc('escudo_cruzeiro.png', 240); A_BOTA = esc('escudo_botafogo.png', 220)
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
    pod = [(15.54, A_CRUZ, '1º', -480), (16.10, nota([('FLAMENGO', VERM)], 360, 70), '2º', 0), (10.80, A_SANTOS, '3º', 480)]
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
]
for (a, b, _), (c, d, _) in zip(PLANOS, PLANOS[1:]):
    assert abs(b - c) < 1e-6, (b, c)

def quadro(t, i=0):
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
