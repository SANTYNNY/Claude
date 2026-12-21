"""Vídeo completo (8:04) de "Haaland: a gaiola de ouro" no formato aprovado na prévia v3:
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

DUR = 484.0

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

# ---------------- material extra ----------------
G03 = foto('G03_chave.jpg')
F07 = foto('F07_rafaela.webp'); F08 = foto('F08_apontando.jpg'); F09 = foto('F09_taca_champions.jpg')
F10 = foto('F10_messi_haaland.webp'); F11 = foto('F11_abraco_guardiola.jpg'); F12 = foto('F12_guardiola_tchau.jpg')
F14 = foto('F14_rodri.jpg'); F15 = foto('F15_noruega_brasil.jpg'); F16 = foto('F16_juiz.jpg')
F17 = foto('F17_bryne.jpg'); F18 = foto('F18_riquelme.jpg'); F19 = foto('F19_pai.webp'); F20 = foto('F20_leeds.webp')
F21 = foto('F21_guardiola_serio.webp'); F23 = foto('F23_messi_bola_ouro.jpg'); F24 = foto('F24_real_x_city_2025.jpg')
A_NOR = adesivo(escudo('E08_noruega.png', 260)); A_CBF = adesivo(escudo('E09_cbf.webp', 240))
A_PAL = adesivo(escudo('E10_palace.png', 220)); A_ARS = adesivo(escudo('E11_arsenal.webp', 230))
A_DOR = adesivo(escudo('E02_dortmund.webp', 260)); A_SAL = adesivo(escudo('E03_salzburg.png', 240)); A_MOL = adesivo(escudo('E04_molde.png', 240))
A_CITYc = adesivo(escudo('E01_city.png', 280)); A_REALg = adesivo(escudo('E05_real.png', 300)); A_BARg = adesivo(escudo('E06_barcelona.webp', 300))
POL_RAI = polaroid(pb(F06, 1.0), 460, 'Mino Raiola', fx=0.68, fy=0.25)
POL_PAI = polaroid(F19, 460, 'o pai', fx=0.45, fy=0.25)
POL_RAF = polaroid(F07, 460, 'a empresária', fx=0.42, fy=0.25)
POL_BRY = polaroid(F17, 520, 'Bryne, Noruega', fx=0.5, fy=0.3)
POL_F09 = polaroid(F09, 470, 'tríplice coroa', fx=0.4, fy=0.25)

# ================= PLANOS 1:03 - 8:04 =================
# --- bloco 2: a estratégia do Raiola
def C_estrategia(t, tl):  # 63.00-69.42
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (6.4, 40, 10, 1.05)])
    f = maquina(f, t, 63.02, 'A ESTRATÉGIA DE MINO RAIOLA')
    f = deslizar(f, t, 63.0, POL_RAI, -560, 20, -5, -60, 40)
    f = gigante(f, t, 65.2, 'ENTRAR NUM CLUBE', 260, -170, 120, PRETO, 0.03)
    f = gigante(f, t, 66.56, 'COM A PORTA DE SAÍDA', 260, 20, 120, VERM, 0.03)
    f = rotulo_mundo(f, t, 67.8, marca_texto('JÁ DESENHADA', 64), 260, 170, -2)
    return carimbo(f, t, 68.36, 'NO CONTRATO', 300, 330, -8, 100)

# --- bloco 3: Molde -> Salzburg
def C_molde19(t, tl):  # 69.42-72.20
    f = fcheia(F03, tl, 2.8, 0.45, 0.22, 1.12, 1.2)
    return legenda(f, t, 69.6, 'JANEIRO DE 2019')

def C_troca(t, tl):  # 72.20-74.72
    f = cena(tl, 'kraft', [(0, -120, 0, 1.0), (2.5, 120, 0, 1.03)])
    f = maquina(f, t, 72.22, 'MOLDE  >  SALZBURG')
    f = cair(f, t, 72.2, A_MOL, -430, 0, -5)
    f = tracar(f, t, 73.0, [(-220, 0), (200, 0)], 0.35, VERM, 9, seta=True)
    return cair(f, t, 73.76, A_SAL, 430, 0, 5)

def C_salzgols(t, tl):  # 74.72-80.86
    f = cortes(74.72, t, [(0.9, 'V01', 126.0), (0.9, 'V01', 207.0), (0.9, 'V01', 330.0), (0.9, 'V01', 355.0), (2.54, 'V01', 404.0)])
    f = legenda(f, t, 76.16, '28 GOLS EM 22 JOGOS', 'RED BULL SALZBURG · 2019')
    return flash(f, t, 74.72, 0.2, 0.6)

def C_multa(t, tl):  # 80.86-87.34
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (6.5, 40, 0, 1.05)])
    f = maquina(f, t, 80.9, 'SEGUNDO A IMPRENSA DA ÉPOCA')
    f = subir(f, t, 80.86, grande('F04b', 950), W * 0.3, 950)
    f = gigante(f, t, 83.36, 'MULTA', 560, -120, 220, PRETO, 0.05)
    f = rotulo_mundo(f, t, 84.18, marca_texto('BAIXA DEMAIS', 80), 560, 70, -2)
    return tracar(f, t, 84.7, [(860, -200), (860, 150)], 0.3, VERM, 9, seta=True)

def C_meiomundo(t, tl):  # 87.34-90.24
    f = cena(tl, 'cortica', [(0, 0, 0, 1.06), (2.9, 0, 0, 1.0)])
    f = maquina(f, t, 87.36, 'MEIO MUNDO FOI ATRÁS DELE', 46, 26, (30, 20, 14))
    for i, (a, x, y, ang) in enumerate([(A_REALg, -620, -120, -6), (A_BARg, -200, 140, 5), (A_CITYc, 220, -150, -4), (A_DOR, 620, 120, 6), (A_ARS, 0, -20, 3)]):
        f = cair(f, t, 87.6 + i * 0.32, a, x, y, ang, 0.85)
    return f

# --- bloco 4: Dortmund
def C_raiola2(t, tl):  # 90.24-91.52
    return fcheia(F06, tl, 1.3, 0.68, 0.22, 1.2, 1.26)

def C_bvb(t, tl):  # 91.52-95.54
    f = cortes(91.52, t, [(1.3, 'V02', 0.2), (1.4, 'V02', 101.7), (1.32, 'V02', 190.0)])
    return legenda(f, t, 91.7, 'BORUSSIA DORTMUND', 'JANEIRO DE 2020')

def C_clausula_bvb(t, tl):  # 95.54-101.40
    f = cena(tl, 'papel', [(0, -80, 0, 1.0), (5.9, 60, 0, 1.04)])
    f = maquina(f, t, 95.56, 'DORTMUND · O MESMO JOGO')
    f = cair(f, t, 95.6, A_DOR, -560, -40, -6)
    f = gigante(f, t, 98.56, 'CLÁUSULA', 120, -100, 200, PRETO, 0.04)
    return postit(f, t, 99.4, ['só depois', 'de um tempo'], 620, 80, 6, 330)

def C_86gols(t, tl):  # 101.40-106.68
    f = cortes(101.4, t, [(1.0, 'V02', 140.0), (1.0, 'V02', 228.0), (1.0, 'V02', 76.0), (1.0, 'V02', 89.0), (1.28, 'V02', 101.0)])
    return legenda(f, t, 103.14, '86 GOLS EM 89 JOGOS', 'BORUSSIA DORTMUND')

def C_escolher(t, tl):  # 106.68-108.56
    return cheio('V02', 152.0, tl, 2.0)

def C_pareo(t, tl):  # 108.56-112.22
    f = cena(tl, 'papel', [(0, 0, 0, 1.04), (3.7, 0, 0, 1.0)])
    f = maquina(f, t, 108.58, 'QUEM QUERIA O HAALAND')
    f = cair(f, t, 108.56, A_REALg, -360, -40, -6)
    f = cair(f, t, 109.96, A_BARg, 360, -40, 6)
    return rotulo_mundo(f, t, 110.6, marca_texto('NO PÁREO', 90), 0, 260, -2)

def C_semhaaland(t, tl):  # 112.22-117.78
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (5.6, 0, 0, 1.04)])
    f = maquina(f, t, 112.24, 'MINO RAIOLA, PUBLICAMENTE', 46, 26, (220, 220, 220))
    f = subir(f, t, 112.22, grande('F06', 800, cinza=True), W * 0.27, 800, H + 120)
    f = gigante(f, t, 113.7, 'O REAL NÃO PODERIA', W * 0.66, H * 0.36, 120, BRANCO, 0.025, mundo=False)
    return gigante(f, t, 115.82, 'FICAR SEM O HAALAND', W * 0.66, H * 0.56, 120, AMAR, 0.025, mundo=False)

# --- bloco 5: City 2022
def C_2022(t, tl):  # 117.78-120.28
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (2.5, 0, 0, 1.04)])
    f = maquina(f, t, 117.8, 'JUNHO DE 2022')
    return contador(f, t, 118.5, 119.1, 2020, 2022, 0, 0, 260, caixa=True)

def C_city(t, tl):  # 120.28-122.22
    f = fcheia(F08, tl, 2.0, 0.62, 0.3, 1.05, 1.12)
    return legenda(f, t, 120.86, 'MANCHESTER CITY')

def C_60mi(t, tl):  # 122.22-124.44
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (2.3, 0, 0, 1.04)])
    f = cair(f, t, 122.22, A_CITYc, -480, 0, -5)
    f = contador(f, t, 122.3, 122.9, 0, 60, 160, -40, 300, PRETO, '€ {:d}')
    return rotulo_mundo(f, t, 122.82, marca_texto('MILHÕES DE EUROS', 70), 170, 170, -2)

def C_200mi(t, tl):  # 124.44-135.76 (câmera desliza pela colagem)
    f = cena(tl, 'papel', [(0, -420, 0, 1.0), (3.0, -400, 0, 1.0), (4.5, 60, 0, 1.0), (7.6, 80, 0, 1.0), (9.0, 500, 0, 1.02), (11.3, 540, 0, 1.04)])
    f = maquina(f, t, 124.46, 'JORNAIS INGLESES · 2022')
    f = deslizar(f, t, 125.66, nota([('CLÁUSULA DE SAÍDA', PRETO), ('SEGUNDO OS JORNAIS', (120, 110, 100))], 600, 66), -620, -60, -3)
    f = gigante(f, t, 129.3, '€ 200 MI', 200, -40, 220, VERM, 0.05)
    f = circulo(f, t, 130.0, 200, -40, 330, 140, 0.4)
    f = rotulo_mundo(f, t, 132.3, tarja('VÁLIDA A PARTIR DE 2024', 66), 520, -120, 2)
    return postit(f, t, 134.16, ['só clubes de', 'fora da', 'Inglaterra'], 560, 160, -5, 340)

def C_plano(t, tl):  # 135.76-139.62
    f = fcheia(G02, tl, 3.9, 0.47, 0.48, 1.0, 1.12)
    return texto_tela(f, t, 137.2, 'O MESMO PLANO DE SEMPRE', H * 0.8, 120)

def C_ganhar(t, tl):  # 139.62-141.24
    return cheio('V04', 17.6, tl, 1.7)

def C_aberta(t, tl):  # 141.24-144.30
    f = fcheia(G02, tl, 3.1, 0.5, 0.45, 1.1, 1.3)
    f = luz_vazada(f, (t - 141.1) / 0.5)
    return texto_tela(f, t, 142.6, 'A PORTA ABERTA', H * 0.8, 130, AMAR)

def C_ninguem(t, tl):  # 144.30-147.88
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (3.6, 0, 0, 1.05)])
    f = maquina(f, t, 144.32, 'SÓ QUE...', 60, 30, (220, 220, 220))
    f = texto_tela(f, t, 144.68, 'NINGUÉM IMAGINAVA', H * 0.45, 190)
    return texto_tela(f, t, 146.28, 'O QUE IA ACONTECER', H * 0.65, 110, VERM)

# --- bloco 6: primeira temporada
def C_recorde(t, tl):  # 147.88-153.80
    f = cortes(147.88, t, [(0.8, 'V03', 506.0), (0.8, 'V03', 1520.0), (0.8, 'V03', 886.6), (0.8, 'V03', 1138.6), (0.8, 'V03', 2027.4), (0.8, 'V03', 253.0), (1.12, 'V03', 2031.6)])
    f = legenda(f, t, 150.06, '36 GOLS · RECORDE', 'PREMIER LEAGUE 2022/23')
    return flash(f, t, 147.88, 0.22, 0.8)

def C_triplice(t, tl):  # 153.80-158.92
    f = cena(tl, 'marinho', [(0, 0, 0, 1.0), (5.1, 20, 0, 1.04)])
    f = maquina(f, t, 153.82, 'TEMPORADA 2022/23', 46, 26, (220, 225, 240))
    f = subir(f, t, 153.8, grande('F09', 980), W * 0.68, 980)
    f = rotulo_mundo(f, t, 153.8, tarja('PREMIER LEAGUE', 70), -560, -200, -2)
    f = rotulo_mundo(f, t, 154.58, tarja('COPA DA INGLATERRA', 70), -560, -40, 1)
    f = rotulo_mundo(f, t, 156.38, marca_texto('CHAMPIONS LEAGUE', 82), -560, 130, -2)
    return rotulo_mundo(f, t, 157.4, rotulo('1ª DA HISTÓRIA DO CITY', 44, F_BEBAS, (230, 230, 240), True), -560, 230)

def C_feito(t, tl):  # 158.92-162.32
    return cortes(158.92, t, [(1.6, 'V04', 20.9), (1.8, 'V04', 17.9)])

def C_bola(t, tl):  # 162.32-166.48
    f = fcheia(F10, tl, 4.2, 0.78, 0.25, 1.05, 1.15)
    return legenda(f, t, 162.92, 'BOLA DE OURO 2023', 'HAALAND FICOU EM 2º')

def C_messi(t, tl):  # 166.48-168.88
    f = fcheia(F23, tl, 2.4, 0.6, 0.3, 1.05, 1.12)
    return legenda(f, t, 166.6, 'MESSI', 'CAMPEÃO DO MUNDO')

def C_momento(t, tl):  # 168.88-172.16
    f = fcheia(G02, tl, 3.3, 0.47, 0.48, 1.05, 1.2)
    return texto_tela(f, t, 169.18, 'O MOMENTO PERFEITO', H * 0.8, 130)

# --- bloco 7: Raiola morre / Rafaela
def C_mudou(t, tl):  # 172.16-175.52
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (3.4, 0, 0, 1.04)])
    f = maquina(f, t, 172.2, 'NESSE MEIO TEMPO', 60, 30, (220, 220, 220))
    return texto_tela(f, t, 174.18, 'UMA COISA MUDOU', H * 0.5, 200)

def C_morreu(t, tl):  # 175.52-179.68
    f = fcheia(F06, tl, 4.2, 0.66, 0.22, 1.08, 1.2, pbk=1.0, quente=0)
    return legenda(f, t, 176.0, 'MINO RAIOLA', '1967 - 2022')

def C_rafaela(t, tl):  # 179.68-184.98
    f = cena(tl, 'kraft', [(0, -60, 0, 1.0), (5.3, 40, 0, 1.04)])
    f = maquina(f, t, 179.7, 'QUEM ASSUMIU A CARREIRA')
    f = deslizar(f, t, 179.7, POL_RAI, -620, -40, -6, -60, 40)
    f = subir(f, t, 181.6, grande('F07', 930), W * 0.6, 930)
    f = rotulo_mundo(f, t, 182.72, tarja('ADVOGADA BRASILEIRA', 60), 520, -300, 2)
    return rotulo_mundo(f, t, 183.4, marca_texto('RAFAELA PIMENTA', 80), 120, 330, -2)

def C_lingua(t, tl):  # 184.98-189.40
    f = cheio('V16', 1300.0, tl, 4.6)
    return legenda(f, t, 185.3, 'RAFAELA PIMENTA', 'EMPRESÁRIA')

def C_chave(t, tl):  # 189.40-193.10
    f = fcheia(G03, tl, 3.7, 0.5, 0.5, 1.02, 1.15)
    f = texto_tela(f, t, 189.52, 'A CHAVE DA PORTA', H * 0.2, 130, AMAR)
    return texto_tela(f, t, 191.46, 'LIBERDADE', H * 0.8, 170)

# --- bloco 8: renovação jan/2025
def C_jan25(t, tl):  # 193.10-196.38
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.3, 0, 0, 1.04)])
    f = maquina(f, t, 193.12, 'E AÍ VEIO')
    return contador(f, t, 193.6, 194.5, 2022, 2025, 0, 0, 260, caixa=True)

def C_pior(t, tl):  # 196.38-199.64
    f = fcheia(F21, tl, 3.3, 0.27, 0.18, 1.05, 1.15, pbk=0.4)
    return legenda(f, t, 197.44, 'A PIOR FASE', 'DA ERA GUARDIOLA')

def C_rodri(t, tl):  # 199.64-202.78
    f = fcheia(F14, tl, 3.1, 0.7, 0.5, 1.04, 1.14)
    return legenda(f, t, 200.5, 'RODRI', 'LESIONADO')

def C_semvencer(t, tl):  # 202.78-206.26
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.5, 0, 0, 1.04)])
    f = maquina(f, t, 202.8, 'MANCHESTER CITY · FIM DE 2024')
    f = caixas(f, t, 203.0, 'DDEDDEDV', 0, -60, 0.12)
    return rotulo_mundo(f, t, 204.46, marca_texto('SEMANAS SEM VENCER', 76), 0, 160, -2)

def C_115(t, tl):  # 206.26-211.80
    f = cena(tl, 'papel', [(0, -60, 0, 1.0), (5.5, 60, 0, 1.04)])
    f = maquina(f, t, 206.28, 'PREMIER LEAGUE x MANCHESTER CITY')
    f = cair(f, t, 206.3, A_CITY_PB, -520, 0, -5)
    f = contador(f, t, 207.42, 207.9, 0, 115, 220, -80, 300, PRETO)
    f = rotulo_mundo(f, t, 207.92, tarja('ACUSAÇÕES', 70), 220, 140)
    return carimbo(f, t, 210.78, 'SEM JULGAMENTO', 220, 300, -7, 90)

def C_assinou(t, tl):  # 211.80-214.46
    return fcheia(F22, tl, 2.7, 0.32, 0.36, 1.05, 1.14)

def C_ate2034(t, tl):  # 214.46-217.42
    f = fcheia(G04, tl, 3.0, 0.42, 0.65, 1.05, 1.2)
    return texto_tela(f, t, 215.2, 'ATÉ 2034', H * 0.22, 220, AMAR)

def C_athletic(t, tl):  # 217.42-223.86
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (6.4, 30, 0, 1.05)])
    f = maquina(f, t, 217.44, 'SEGUNDO O THE ATHLETIC')
    f = deslizar(f, t, 218.2, nota([('O NOVO CONTRATO', PRETO), ('APAGOU TODAS AS', PRETO)], 640, 70), -360, -130, -2)
    f = gigante(f, t, 221.18, 'CLÁUSULAS DE SAÍDA', 140, 160, 140, PRETO, 0.03)
    f = tracar(f, t, 221.9, [(-440, 160), (720, 150)], 0.3)
    return carimbo(f, t, 222.44, 'APAGADAS', 520, -160, 8, 110)

def C_assustou(t, tl):  # 223.86-226.00
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (2.2, 20, 0, 1.03)])
    f = subir(f, t, 223.86, grande('F21', 1000), W * 0.36, 1000)
    return postit(f, t, 224.4, ['se', 'assustou'], 430, -60, -6, 300)

def C_repetir(t, tl):  # 226.00-231.38
    f = cortes(226.0, t, [(2.6, 'V10', 192.0), (2.78, 'V10', 230.0)])
    return legenda(f, t, 228.46, 'PEDIU PRA REPETIREM A NOTÍCIA', 'PEP GUARDIOLA')

def C_especial(t, tl):  # 231.38-238.26
    f = cheio('V04', 22.9, tl, 7.0)
    return legenda(f, t, 234.06, 'UM LUGAR ESPECIAL', 'ERLING HAALAND SOBRE O CITY')

def C_semmedo(t, tl):  # 238.26-246.10
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (7.8, 40, 0, 1.05)])
    f = maquina(f, t, 238.28, 'SOBRE AS 115 ACUSAÇÕES')
    f = subir(f, t, 238.26, grande('F01', 960), W * 0.27, 960)
    f = gigante(f, t, 241.46, 'SEM MEDO', 400, -150, 220, PRETO, 0.05)
    f = tracos(f, t, 243.96, 9, 200, 60, 0.06, 100)
    f = rotulo_mundo(f, t, 244.28, marca_texto('9,5 ANOS', 70), 620, 60, 3)
    return rotulo_mundo(f, t, 245.4, tarja('SEM CONFIANÇA? NINGUÉM ASSINA', 54), 400, 250, -1)

def C_durou(t, tl):  # 246.10-248.40
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (2.3, 0, 0, 1.05)])
    f = maquina(f, t, 246.12, 'SÓ QUE A CONFIANÇA...', 60, 30, (220, 220, 220))
    return texto_tela(f, t, 247.3, 'DUROU POUCO', H * 0.52, 230, VERM)

# --- bloco 9: queda
def C_real25(t, tl):  # 248.40-253.52
    f = fcheia(F24, tl, 5.1, 0.25, 0.35, 1.04, 1.14)
    return legenda(f, t, 251.12, 'ELIMINADO PELO REAL MADRID', 'CHAMPIONS · FEVEREIRO DE 2025')

def C_terceiro(t, tl):  # 253.52-255.48
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (2.0, 0, 0, 1.03)])
    f = maquina(f, t, 253.54, 'PREMIER LEAGUE 2024/25')
    f = deslizar(f, t, 253.52, nota([('1º  LIVERPOOL', PRETO), ('2º  ARSENAL', PRETO), ('3º  MANCHESTER CITY', VERM)], 760, 76), 0, 0, -1)
    return circulo(f, t, 254.6, 0, 110, 360, 60, 0.3)

def C_palace(t, tl):  # 255.48-259.28
    f = cortes(255.48, t, [(1.8, 'V09', 17.5), (2.0, 'V09', 205.0)])
    return legenda(f, t, 257.98, 'FINAL DA COPA DA INGLATERRA', 'CRYSTAL PALACE 1 x 0 CITY')

def C_arsenal(t, tl):  # 259.28-265.20
    f = cena(tl, 'papel', [(0, -60, 0, 1.0), (5.9, 60, 0, 1.04)])
    f = maquina(f, t, 259.3, 'TEMPORADA 2025/26')
    f = gigante(f, t, 259.46, 'NO ANO SEGUINTE', -380, -300, 110, PRETO, 0.03)
    f = rotulo_mundo(f, t, 261.22, tarja('AS DUAS COPAS NACIONAIS', 64), -380, -120, -1)
    f = tracar(f, t, 261.9, [(-120, 10), (-80, 50), (0, -40)], 0.25, (40, 160, 70), 10)
    f = cair(f, t, 263.4, A_ARS, 420, -40, 6)
    return rotulo_mundo(f, t, 263.7, marca_texto('LEVOU A PREMIER', 74), 420, 200, -2)

def C_golpe(t, tl):  # 265.20-269.14
    f = cena(tl, 'vermelho', [(0, 0, 0, 1.0), (3.9, 0, 0, 1.04)])
    f = maquina(f, t, 265.22, 'MAIO DE 2026', 60, 30, (255, 225, 220))
    f = texto_tela(f, t, 265.36, 'MAIO DE 2026', H * 0.3, 110, (255, 225, 220))
    f = texto_tela(f, t, 267.28, 'O GOLPE MAIOR', H * 0.56, 250)
    dx, dy = tremer(t, 267.82, 18); return deslocar(f, dx, dy)

def C_pepsai(t, tl):  # 269.14-273.44
    f = cortes(269.14, t, [(2.1, 'V10', 345.0), (2.2, 'V10', 538.0)])
    return legenda(f, t, 272.26, 'DEPOIS DE 10 ANOS', 'PEP GUARDIOLA · 2016-2026')

def C_abraco(t, tl):  # 273.44-276.72
    f = fcheia(F11, tl, 3.3, 0.5, 0.3, 1.05, 1.15)
    return legenda(f, t, 274.5, 'O QUE MAIS PESOU NA DECISÃO')

def C_tchau(t, tl):  # 276.72-279.06
    f = fcheia(F12, tl, 2.4, 0.5, 0.3, 1.05, 1.12)
    return legenda(f, t, 277.08, '1 ANO E MEIO DEPOIS')

def C_maresca(t, tl):  # 279.06-283.70
    f = cena(tl, 'cortica', [(0, 0, 0, 1.0), (4.6, 20, 0, 1.04)])
    f = maquina(f, t, 279.08, 'O NOVO TÉCNICO', 46, 26, (30, 20, 14))
    f = subir(f, t, 279.06, grande('F13', 1000), W * 0.36, 1000)
    f = rotulo_mundo(f, t, 280.34, marca_texto('ENZO MARESCA', 84), 420, -160, -2)
    return postit(f, t, 281.68, ['ex-auxiliar', 'do Pep'], 460, 140, 5, 300)

def C_pilares(t, tl):  # 283.70-287.94
    f = cortes(283.7, t, [(2.0, 'V10', 384.0), (2.24, 'V10', 653.0)])
    return legenda(f, t, 285.14, 'OS PILARES FORAM SAINDO')

def C_vestiario(t, tl):  # 287.94-294.60
    if t < 290.42:
        f = fcheia(F02, t - 287.94, 2.5, 0.49, 0.12, 1.1, 1.18)
        return legenda(f, t, 288.6, 'ASSINOU EM 2025')
    f = cheio('V10', 700.0, t - 290.42, 4.3, pbk=0.7)
    return legenda(f, t, 292.24, 'QUASE NÃO RECONHECE NINGUÉM')

# --- bloco 10: Copa 2026
def C_sorrir(t, tl):  # 294.60-297.76
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (3.2, 0, 0, 1.05)])
    f = maquina(f, t, 294.62, 'E SABE ONDE ELE VOLTOU A SORRIR?', 60, 28, (220, 220, 220))
    return texto_tela(f, t, 296.48, 'LONGE DE MANCHESTER', H * 0.52, 190, AMAR)

def C_noruega(t, tl):  # 297.76-303.38
    f = cena(tl, 'jeans', [(0, 0, 0, 1.0), (5.6, 30, 0, 1.04)])
    f = maquina(f, t, 297.78, 'COPA DO MUNDO 2026', 46, 26, (220, 225, 240))
    f = cair(f, t, 298.1, A_NOR, -420, -20, -5)
    f = contador(f, t, 301.6, 302.3, 0, 28, 300, -40, 300, BRANCO)
    return rotulo_mundo(f, t, 302.56, marca_texto('ANOS DEPOIS', 76), 300, 170, -2)

def C_livre(t, tl):  # 303.38-306.18
    f = fcheia(F15, tl, 2.8, 0.53, 0.2, 1.05, 1.15)
    return legenda(f, t, 304.86, 'JOGOU COMO SE ESTIVESSE LIVRE')

def C_golbr(t, tl):  # 306.18-309.10
    f = vertical('V11', 0.0, tl, 3.2)
    return legenda(f, t, 307.38, 'NORUEGA x BRASIL', 'OITAVAS DE FINAL')

def C_placar(t, tl):  # 309.10-312.56
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.5, 0, 0, 1.04)])
    f = cair(f, t, 309.1, A_NOR, -520, -30, -5)
    f = cair(f, t, 309.3, A_CBF, 520, -30, 5)
    f = gigante(f, t, 309.64, '2 x 1', 0, -30, 300, PRETO, 0.06)
    return carimbo(f, t, 310.84, 'FORA DA COPA', 520, 170, -9, 90)

def C_7gols(t, tl):  # 312.56-315.00
    f = vertical('V11', 4.5, tl, 2.6)
    return legenda(f, t, 313.32, '7 GOLS NA COPA')

def C_torneio(t, tl):  # 315.00-320.40
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (5.4, 40, 0, 1.04)])
    f = maquina(f, t, 315.02, 'HAALAND NA COPA 2026')
    f = tracos(f, t, 315.0, 7, -620, -130, 0.06, 110)
    f = rotulo_mundo(f, t, 315.24, marca_texto('SELEÇÃO DO TORNEIO', 74), -420, 60, -2)
    f = rotulo_mundo(f, t, 317.24, tarja('QUARTAS DE FINAL', 64), 420, -120, 2)
    return postit(f, t, 318.2, ['prorrogação', 'x Inglaterra'], 470, 120, 5, 320)

def C_problema(t, tl):  # 320.40-324.10
    f = cena(tl, 'marinho', [(0, 0, 0, 1.0), (3.7, 0, 0, 1.04)])
    f = texto_tela(f, t, 322.34, 'O PROBLEMA NUNCA FOI ELE', H * 0.18, 140)
    return subir(f, t, 320.4, grande('F15', 860), W * 0.5, 860, H + 60)

# --- bloco 11: condenação
def C_volta(t, tl):  # 324.10-329.76
    if t < 326.6:
        return cheio('V03', 2031.6, t - 324.1, 2.6, pbk=0.6)
    f = cena(t - 326.6, 'preto', [(0, 0, 0, 1.0), (3.2, 0, 0, 1.04)])
    f = texto_tela(f, t, 326.6, 'A NOTÍCIA QUE TODO MUNDO', H * 0.42, 130)
    return texto_tela(f, t, 327.92, 'ESPERAVA HÁ ANOS', H * 0.6, 130, VERM)

def C_culpado(t, tl):  # 329.76-338.82
    f = cena(tl, 'papel', [(0, -60, 0, 1.0), (4.5, -60, 0, 1.02), (5.0, 120, 0, 1.02), (9.1, 160, 10, 1.06)])
    f = maquina(f, t, 329.78, 'SETEMBRO DE 2026 · COMISSÃO INDEPENDENTE')
    f = rotulo_mundo(f, t, 329.92, tarja('SETEMBRO DE 2026', 70), -480, -250, -2)
    f = deslizar(f, t, 332.06, nota([('COMISSÃO', PRETO), ('INDEPENDENTE', PRETO)], 520, 70), 330, -180, 2)
    f = cair(f, t, 333.98, A_CITY_PB, -480, -10, -4)
    f = carimbo(f, t, 334.7, 'CULPADO', -480, 30, -12, 130)
    f = contador(f, t, 335.62, 336.1, 0, 114, 330, -110, 300, PRETO)
    f = circulo(f, t, 336.3, 330, -110, 240, 170, 0.35)
    f = rotulo_mundo(f, t, 336.84, tarja('DAS 115 ACUSAÇÕES', 64), 330, 130, 1)
    dx, dy = tremer(t, 334.7, 18); return deslocar(f, dx, dy)

def C_regras(t, tl):  # 338.82-345.12
    f = cena(tl, 'papel', [(0, -80, 0, 1.0), (6.3, 80, 0, 1.04)])
    f = maquina(f, t, 338.84, 'SEGUNDO A PREMIER LEAGUE')
    f = cair(f, t, 339.42, A_PL, -620, -80, -6)
    f = gigante(f, t, 341.36, 'REGRAS FINANCEIRAS', 150, -150, 140, PRETO, 0.03)
    f = rotulo_mundo(f, t, 342.5, tarja('2009', 80), -260, 120)
    f = tracar(f, t, 342.9, [(-160, 120), (420, 120)], 0.4, VERM, 7, seta=True)
    return rotulo_mundo(f, t, 343.7, tarja('2018', 80), 540, 120)

def C_recurso(t, tl):  # 345.12-348.60
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.5, 0, 0, 1.04)])
    f = cair(f, t, 345.12, A_CITYc, -420, -20, -5)
    f = postit(f, t, 345.6, ['"somos', 'inocentes"'], 120, -80, 5, 320)
    return carimbo(f, t, 347.6, 'RECURSO', 520, 120, -8, 120)

def C_punicao(t, tl):  # 348.60-354.24
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (5.6, 30, 0, 1.04)])
    f = maquina(f, t, 348.62, 'A PUNIÇÃO')
    f = gigante(f, t, 349.6, 'AINDA NÃO DEFINIDA', 0, -200, 140, PRETO, 0.03)
    f = rotulo_mundo(f, t, 351.88, tarja('MULTA', 90), -420, 80)
    f = tracar(f, t, 352.3, [(-250, 80), (160, 80)], 0.3, VERM, 8, seta=True)
    return rotulo_mundo(f, t, 352.7, marca_texto('PERDA DE PONTOS', 90), 470, 80, -2)

def C_rosto(t, tl):  # 354.24-357.30
    f = fcheia(F08, tl, 3.1, 0.62, 0.3, 1.1, 1.2)
    return legenda(f, t, 354.48, 'O ROSTO DO CLUBE')

def C_malsabia(t, tl):  # 357.30-361.96
    f = fcheia(F15, tl, 4.7, 0.53, 0.2, 1.15, 1.25)
    return legenda(f, t, 360.22, 'MAL SABIA DO ASSUNTO', 'HAALAND, NA SELEÇÃO')

def C_bryne(t, tl):  # 361.96-367.44
    f = cena(tl, 'kraft', [(0, -40, 0, 1.0), (5.5, 40, 0, 1.04)])
    f = maquina(f, t, 361.98, 'NAQUELA ÉPOCA · 2009-2018')
    f = deslizar(f, t, 361.96, POL_BRY, -380, 0, -5, -60, 40)
    f = rotulo_mundo(f, t, 364.32, marca_texto('ERA UM GAROTO', 90), 420, -100, -2)
    return rotulo_mundo(f, t, 365.8, tarja('BASE DO BRYNE', 70), 420, 80, 1)

def C_nadaver(t, tl):  # 367.44-373.36
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (5.9, 0, 0, 1.04)])
    f = subir(f, t, 367.44, grande('F01', 960, cinza=True), W * 0.27, 960)
    f = gigante(f, t, 368.84, 'CONFIAR NO CLUBE?', W * 0.68, H * 0.34, 120, BRANCO, 0.03, mundo=False)
    return gigante(f, t, 371.86, 'NADA A VER COM ISSO', W * 0.68, H * 0.56, 120, VERM, 0.03, mundo=False)

# --- bloco 12: temporada 26/27
def C_montanha(t, tl):  # 373.36-380.00
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (6.6, 40, 0, 1.04)])
    f = maquina(f, t, 373.4, 'TEMPORADA 2026/27')
    pts = [(-760, 100), (-560, -160), (-380, 160), (-180, -220), (20, 200), (220, -60), (420, 220), (620, -200), (780, 60)]
    f = gigante(f, t, 373.74, 'DENTRO DE CAMPO', 0, -330, 110, PRETO, 0.03)
    f = tracar(f, t, 375.0, pts, 3.0, VERM, 8)
    return rotulo_mundo(f, t, 378.46, marca_texto('MONTANHA-RUSSA', 90), 0, 330, -2)

def C_4jogos(t, tl):  # 380.00-383.50
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.5, 0, 0, 1.04)])
    f = maquina(f, t, 380.02, 'NOVEMBRO · MANCHESTER CITY')
    f = gigante(f, t, 380.12, 'NOVEMBRO', 0, -250, 120, PRETO, 0.04)
    f = caixas(f, t, 381.52, 'EDED', 0, -40, 0.15, 150)
    return rotulo_mundo(f, t, 382.46, marca_texto('4 JOGOS SEM VENCER', 80), 0, 160, -2)

def C_napoli(t, tl):  # 383.50-390.08
    f = cortes(383.5, t, [(3.2, 'V13', 36.0), (3.38, 'V13', 62.0)])
    f = legenda(f, t, 383.96, 'EMPATE COM O NAPOLI', None, 110, 140)
    f = legenda(f, t, 386.7, 'QUANDO VOCÊ NÃO VENCE,')
    return legenda(f, t, 388.04, 'COMEÇA A QUESTIONAR TUDO', 'ERLING HAALAND', 110, 985) if t >= 388.04 else f

def C_var(t, tl):  # 390.08-395.00
    if t < 392.2:
        f = fcheia(F16, t - 390.08, 2.2, 0.4, 0.25, 1.05, 1.12)
        return legenda(f, t, 391.3, 'CITY x ARSENAL')
    f = cena(t - 392.2, 'papel', [(0, 0, 0, 1.0), (2.8, 0, 0, 1.04)])
    f = cair(f, t, 392.2, A_ARS, -500, -20, -5)
    f = gigante(f, t, 392.28, 'VAR', 80, -60, 260, PRETO, 0.05)
    return carimbo(f, t, 393.28, 'SEM PÊNALTI', 420, 150, -8, 110)

def C_filma(t, tl):  # 395.00-399.42
    f = vertical('V12', 0.0, tl, 4.6)
    return legenda(f, t, 397.4, 'VAI FILMAR O JUIZ!', 'NÃO ME FILMA!', 110, 940)

def C_stories(t, tl):  # 399.42-406.88
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (7.4, 0, 0, 1.04)])
    f = maquina(f, t, 399.44, 'AINDA NO VESTIÁRIO · STORIES', 46, 26, (220, 220, 220))
    q = quadro_de('V03', 1520.0, 0.5, 1.0)
    f = celular(f, q, -380, 30, 880, cl((t - 401.3) / 5.0))
    f = rotulo_mundo(f, t, 402.66, tarja('IMAGENS DOS LANCES POLÊMICOS', 56), 380, -150, 1)
    f = rotulo_mundo(f, t, 404.8, marca_texto('SEM LEGENDA', 90), 380, 20, -2)
    return postit(f, t, 405.88, ['nem', 'precisava'], 400, 230, 6, 280)

def C_leeds(t, tl):  # 406.88-410.66
    f = cortes(406.88, t, [(1.6, 'V14', 63.8), (2.18, 'V14', 70.0)])
    return legenda(f, t, 408.94, 'VITÓRIA SOBRE O LEEDS', 'GOL DE HAALAND')

def C_recado(t, tl):  # 410.66-413.06
    f = fcheia(F20, tl, 2.4, 0.75, 0.25, 1.05, 1.12)
    return legenda(f, t, 411.02, 'O RECADO JÁ TINHA SIDO DADO')

# --- bloco 13: ele consegue sair?
def C_pergunta(t, tl):  # 413.06-416.12
    f = fcheia(G02, tl, 3.1, 0.47, 0.48, 1.05, 1.25)
    return texto_tela(f, t, 414.6, 'ELE CONSEGUE SAIR?', H * 0.8, 170, AMAR)

def C_riquelme(t, tl):  # 416.12-419.68
    f = fcheia(F18, tl, 3.6, 0.55, 0.35, 1.05, 1.15)
    return legenda(f, t, 417.06, 'ENRIQUE RIQUELME', 'CANDIDATO À PRESIDÊNCIA DO REAL')

def C_tv(t, tl):  # 419.68-425.84
    f = cena(tl, 'papel', [(0, -40, 0, 1.0), (6.2, 40, 0, 1.04)])
    f = maquina(f, t, 419.7, 'TV ESPANHOLA · JUNHO DE 2026')
    f = subir(f, t, 419.68, grande('F18', 900), W * 0.7, 900)
    f = cair(f, t, 420.4, A_REALg, -600, -200, -6, 0.8)
    f = rotulo_mundo(f, t, 421.12, marca_texto('COM A CAMISA DO HAALAND', 64), -330, 0, -2)
    return postit(f, t, 423.3, ['"tem', 'cláusula"'], -420, 230, -5, 300)

def C_desmentido(t, tl):  # 425.84-432.30
    f = cena(tl, 'kraft', [(0, 0, 0, 1.0), (6.5, 20, 0, 1.04)])
    f = maquina(f, t, 425.86, 'NO MESMO DIA')
    f = deslizar(f, t, 426.02, POL_PAI, -420, -20, -6, -60, 40)
    f = deslizar(f, t, 426.58, POL_RAF, 120, -20, 5, 60, 40)
    f = carimbo(f, t, 427.14, 'DESMENTIDO', -150, 330, -6, 110)
    return postit(f, t, 429.88, ['divertido,', 'mas não é', 'verdade'], 620, -80, 6, 320)

def C_justica(t, tl):  # 432.30-435.00
    f = cena(tl, 'papel', [(0, 0, 0, 1.04), (2.7, 0, 0, 1.0)])
    f = cair(f, t, 432.3, A_CITYc, -400, 0, -5, 1.1)
    return carimbo(f, t, 433.72, 'IR À JUSTIÇA', 300, 0, -8, 140)

def C_brecha(t, tl):  # 435.00-445.06
    f = cena(tl, 'papel', [(0, -60, 0, 1.0), (10.0, 60, 0, 1.05)])
    f = maquina(f, t, 435.02, 'NA ESPANHA, AINDA CIRCULA A VERSÃO')
    f = gigante(f, t, 435.16, 'NA ESPANHA', 0, -330, 100, PRETO, 0.03)
    f = rotulo_mundo(f, t, 437.98, marca_texto('UMA BRECHA', 80), 0, -190, -2)
    f = gigante(f, t, 439.22, '2029', -330, 20, 260, PRETO, 0.05)
    f = gigante(f, t, 440.4, 'OU', 0, 20, 110, (120, 110, 100), 0.05)
    f = gigante(f, t, 440.88, '2030', 330, 20, 260, PRETO, 0.05)
    f = circulo(f, t, 441.4, 0, 20, 620, 180, 0.4)
    return carimbo(f, t, 442.72, 'NUNCA CONFIRMADO', 0, 270, -6, 110)

def C_rafa2(t, tl):  # 445.06-449.06
    f = cheio('V16', 2010.0, tl, 4.1)
    return legenda(f, t, 445.62, 'RAFAELA PIMENTA', 'EMPRESÁRIA DO HAALAND')

def C_frase(t, tl):  # 449.06-455.90
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (6.8, 0, 0, 1.04)])
    f = maquina(f, t, 449.08, 'NA HORA DE ASSINAR', 46, 26, (220, 220, 220))
    f = subir(f, t, 449.06, grande('F07', 860, cinza=True), W * 0.25, 860, H + 60)
    f = gigante(f, t, 452.58, 'NÃO ESTAVA COLOCANDO', W * 0.66, H * 0.3, 104, BRANCO, 0.02, mundo=False)
    f = gigante(f, t, 453.86, 'O JOGADOR NUMA', W * 0.66, H * 0.46, 104, BRANCO, 0.02, mundo=False)
    return gigante(f, t, 454.56, 'GAIOLA DE OURO', W * 0.66, H * 0.66, 160, (255, 214, 90), 0.03, mundo=False, sombra=True)

def C_bolso(t, tl):  # 455.90-460.30
    f = fcheia(G03, tl, 4.4, 0.5, 0.5, 1.05, 1.2)
    return texto_tela(f, t, 458.56, 'A CHAVE NO BOLSO', H * 0.8, 140, AMAR)

def C_entregou(t, tl):  # 460.30-464.76
    f = fcheia(G01, tl, 4.5, 0.5, 0.45, 1.0, 1.2, quente=1.5)
    f = luz_vazada(f, (t - 460.2) / 0.6)
    return texto_tela(f, t, 463.22, 'ELE ENTREGOU A CHAVE', H * 0.2, 140)

def C_talvez(t, tl):  # 464.76-467.82
    f = cena(tl, 'papel', [(0, 0, 0, 1.0), (3.1, 0, 0, 1.04)])
    f = gigante(f, t, 464.76, 'TALVEZ...', 0, -260, 100, (90, 80, 70), 0.04)
    f = deslizar(f, t, 465.32, nota([('POR CONFIANÇA?', PRETO)], 560, 90), -360, 20, -4)
    return deslizar(f, t, 466.6, nota([('POR DINHEIRO?', VERM)], 560, 90), 360, 60, 4)

def C_frente(t, tl):  # 467.82-472.62
    f = fcheia(F22, tl, 4.8, 0.32, 0.36, 1.04, 1.16, pbk=0.8, quente=0)
    return texto_tela(f, t, 469.86, 'NINGUÉM IMAGINAVA', H * 0.8, 140)

# --- bloco 14: fecho
def C_final(t, tl):  # 472.62-481.06
    f = fcheia(G01, tl, 8.4, 0.5, 0.45, 1.0, 1.25, quente=1.4)
    f = texto_tela(f, t, 474.12, 'ERROU AO ASSINAR?', H * 0.18, 150)
    f = texto_tela(f, t, 476.6, 'OU VAI SAIR DA GAIOLA?', H * 0.34, 130, AMAR)
    return botao_comente(f, t, 479.58)

LOGO_G = com_sombra(encolher(ler(v3.LOGO_P), 620), 10, 0, 6, 0.7)
def C_fim(t, tl):  # 481.06-484.00
    f = cena(tl, 'preto', [(0, 0, 0, 1.0), (3.0, 0, 0, 1.04)])
    k = oexpo(tl / 0.4)
    colar(f, LOGO_G, W / 2, H * 0.36, 0.8 + 0.2 * k, 0, cl(tl / 0.2))
    fr, fps = v2.clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    f = colar(f, chroma(q), W / 2, H * 0.72, 0.85)
    return (f.astype(np.float32) * (1 - io((tl - 2.4) / 0.6))).astype(np.uint8)

PLANOS = list(v3.PLANOS) + [
    (63.00, 69.42, C_estrategia), (69.42, 72.20, C_molde19), (72.20, 74.72, C_troca), (74.72, 80.86, C_salzgols),
    (80.86, 87.34, C_multa), (87.34, 90.24, C_meiomundo), (90.24, 91.52, C_raiola2), (91.52, 95.54, C_bvb),
    (95.54, 101.40, C_clausula_bvb), (101.40, 106.68, C_86gols), (106.68, 108.56, C_escolher), (108.56, 112.22, C_pareo),
    (112.22, 117.78, C_semhaaland), (117.78, 120.28, C_2022), (120.28, 122.22, C_city), (122.22, 124.44, C_60mi),
    (124.44, 135.76, C_200mi), (135.76, 139.62, C_plano), (139.62, 141.24, C_ganhar), (141.24, 144.30, C_aberta),
    (144.30, 147.88, C_ninguem), (147.88, 153.80, C_recorde), (153.80, 158.92, C_triplice), (158.92, 162.32, C_feito),
    (162.32, 166.48, C_bola), (166.48, 168.88, C_messi), (168.88, 172.16, C_momento), (172.16, 175.52, C_mudou),
    (175.52, 179.68, C_morreu), (179.68, 184.98, C_rafaela), (184.98, 189.40, C_lingua), (189.40, 193.10, C_chave),
    (193.10, 196.38, C_jan25), (196.38, 199.64, C_pior), (199.64, 202.78, C_rodri), (202.78, 206.26, C_semvencer),
    (206.26, 211.80, C_115), (211.80, 214.46, C_assinou), (214.46, 217.42, C_ate2034), (217.42, 223.86, C_athletic),
    (223.86, 226.00, C_assustou), (226.00, 231.38, C_repetir), (231.38, 238.26, C_especial), (238.26, 246.10, C_semmedo),
    (246.10, 248.40, C_durou), (248.40, 253.52, C_real25), (253.52, 255.48, C_terceiro), (255.48, 259.28, C_palace),
    (259.28, 265.20, C_arsenal), (265.20, 269.14, C_golpe), (269.14, 273.44, C_pepsai), (273.44, 276.72, C_abraco),
    (276.72, 279.06, C_tchau), (279.06, 283.70, C_maresca), (283.70, 287.94, C_pilares), (287.94, 294.60, C_vestiario),
    (294.60, 297.76, C_sorrir), (297.76, 303.38, C_noruega), (303.38, 306.18, C_livre), (306.18, 309.10, C_golbr),
    (309.10, 312.56, C_placar), (312.56, 315.00, C_7gols), (315.00, 320.40, C_torneio), (320.40, 324.10, C_problema),
    (324.10, 329.76, C_volta), (329.76, 338.82, C_culpado), (338.82, 345.12, C_regras), (345.12, 348.60, C_recurso),
    (348.60, 354.24, C_punicao), (354.24, 357.30, C_rosto), (357.30, 361.96, C_malsabia), (361.96, 367.44, C_bryne),
    (367.44, 373.36, C_nadaver), (373.36, 380.00, C_montanha), (380.00, 383.50, C_4jogos), (383.50, 390.08, C_napoli),
    (390.08, 395.00, C_var), (395.00, 399.42, C_filma), (399.42, 406.88, C_stories), (406.88, 410.66, C_leeds),
    (410.66, 413.06, C_recado), (413.06, 416.12, C_pergunta), (416.12, 419.68, C_riquelme), (419.68, 425.84, C_tv),
    (425.84, 432.30, C_desmentido), (432.30, 435.00, C_justica), (435.00, 445.06, C_brecha), (445.06, 449.06, C_rafa2),
    (449.06, 455.90, C_frase), (455.90, 460.30, C_bolso), (460.30, 464.76, C_entregou), (464.76, 467.82, C_talvez),
    (467.82, 472.62, C_frente), (472.62, 481.06, C_final), (481.06, 484.00, C_fim),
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
