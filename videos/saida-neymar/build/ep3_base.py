"""Base da v3 de "O Adeus do Camisa 11": reaproveita o motor da v2 (ep.py: bocas, piscadas, gestos, legenda, gradação,
som) e troca os fundos por placas 3D (cenas3d/ e sala3d/) renderizadas quadro a quadro com a mesma câmera usada aqui.
Personagens: recortes 2D chapados no mundo 3D, de três jeitos (todos com sombra no cenário):
  boneco()  esqueleto articulado com a arte do corpo e a cabeça do busto (andar, sentar, abraçar)
  close()   busto de alta resolução preso no pescoço do esqueleto (closes e meios-primeiros planos)
  em_pe()   recorte inteiro de frente (técnico, figurantes parados), pés no chão 3D
"""
import os, sys, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.argv, _argv = [sys.argv[0]], sys.argv          # ep.py olha sys.argv só no __main__; garante import limpo
import ep as E
sys.argv = _argv
import boneco as B
from curvas import V
from ep import cl, seg, dois, inout, pushin, lateral, eout, ein, back, estalo, sai, lerp3

RAIZ = os.path.join(AQUI, '..')
AUD3 = os.path.join(RAIZ, 'audio3'); PL3 = os.path.join(RAIZ, 'placas3')
FPS = E.FPS
# ------------------------------------------------------------------ troca o motor para as falas da v3
FALAS3 = {f['cod']: f for f in json.load(open(os.path.join(AUD3, 'falas.json')))}
E.FALAS.clear(); E.FALAS.update(FALAS3)
E.D.clear(); E.D.update({k: v['palavras'][-1]['e'] for k, v in FALAS3.items()})
D = E.D
E.FALANDO.clear(); E.PLANOS.clear(); E.SFX.clear(); E.T0[0] = 0.0; E.GESTOS.clear()
E.AUD = AUD3; E.SAIDA = os.path.join(RAIZ, 'quadros3')
E.VOZ_DE.update({'tonho': 'tonho'})
for k in E.LUZ: E.LUZ[k]['parede'] = None          # no 3D a sombra cai no chão de verdade (sombra_chao), não numa parede falsa
for k in E.LUZ:                                     # sem luz de recorte: ela pintava uma faixa clara deslocada na borda (o "outro corpo saindo")
    c_, d_, _ = E.LUZ[k]['rim']; E.LUZ[k]['rim'] = (c_, d_, 0.0)
E.LUZ['estadio_psg'] = dict(amb=(0.95, 0.97, 1.05), base=0.80, rim=((150, 180, 255), (0, -1), 0.0), parede=None)
E.GRADE['estadio_psg'] = ((0.95, 0.97, 1.05), (0, 0, 8), 0.34)
# Paris: luz de fim de tarde quente, mas sem afogar tudo em rosa (09-paleta: cada lugar tem cor-assinatura, personagem continua com a cor dele)
E.LUZ['paris'] = dict(E.LUZ['paris'], amb=(1.03, 0.96, 0.94)); E.GRADE['paris'] = ((1.02, 0.96, 0.97), (8, 2, 6), 0.26)
# vestiário: menos vinheta e um pouco mais de luz (closes estavam com brilho 0,46)
E.GRADE['vest'] = ((1.03, 1.04, 1.06), (6, 6, 6), 0.12)
E.LUZ['ct'] = dict(amb=(1.04, 1.02, 0.96), base=0.86, rim=((255, 240, 200), (-1, -0.6), 0.0), parede=None)
E.GRADE['ct'] = ((1.02, 1.01, 0.97), (0, 0, 0), 0.14)
diz, som, plano = E.diz, E.som, E.plano

# ------------------------------------------------------------------ roupas do esqueleto
ARTE, ARTE0 = E.ARTE, E.ARTE0
BRANCO_REAL = dict(camisa=(236, 236, 240), calcao=(236, 236, 240), meia=(236, 236, 240))
ROUPAS = {('ney', 'barca'): ('ney_barca_corpo_00', ARTE, None), ('ney', 'psg'): ('ney_psg_corpo_00', ARTE, None),
          ('messi', 'barca'): ('messi_corpo_barca_00', ARTE0, None), ('tonho', 'barca'): ('tonho_barca_corpo_00', ARTE, None),
          ('ney', 'casual'): E.ROUPA_CASA['ney'], ('messi', 'casual'): E.ROUPA_CASA['messi']}
for f in ('fig1', 'fig2', 'fig3', 'fig4'):
    ROUPAS[(f, 'barca')] = (f + '_corpo_00', ARTE, None); ROUPAS[(f, 'real')] = (f + '_corpo_00', ARTE, BRANCO_REAL)
MED = {}
def med(quem, kit):
    k = (quem, kit)
    if k not in MED:
        n, pasta, kw = ROUPAS[k]; im = Image.open(os.path.join(pasta, n + '.png')).convert('RGBA')
        if kw: im = B.recolore(im, **kw)
        MED[k] = B.medir(E.sem_halo(im))
    return MED[k]
def hp(quem, kit, pose):
    """altura da pélvis acima da sola na pose (em pé ou sentado)."""
    return B.altura_pelvis_sentado(med(quem, kit), pose)
def cabeca_m(quem, kit):
    m = med(quem, kit); return (m['J']['pescoco'][1] - m['J']['topo'][1]) * m['mpp'] * 1.08

# ------------------------------------------------------------------ poses extras (curvas: transições sempre por mistura com V)
def pose_andar(fase, amp=1.0, base=None):
    """Ciclo de passada (V06 no balanço): coxas e braços alternam, joelho dobra na volta."""
    p = dict(base or B.POSES['em_pe']); s = math.sin(fase); c = math.cos(fase)
    p['coxa_e'] = (2, 24 * s * amp); p['coxa_d'] = (2, -24 * s * amp)
    p['canela_e'] = (1, 24 * s * amp - 30 * max(0, c) * amp); p['canela_d'] = (1, -24 * s * amp - 30 * max(0, -c) * amp)
    p['braco_e'] = (8, -20 * s * amp); p['braco_d'] = (8, 20 * s * amp)
    p['antebraco_e'] = (4, -10 * s * amp + 14 * amp); p['antebraco_d'] = (4, 10 * s * amp + 14 * amp)
    return p
def bob_andar(fase, amp=1.0): return 0.035 * abs(math.cos(fase)) * amp
B.POSES['abraco'] = B.pose(tronco=(6, 0), cabeca=(4, 0), braco_e=(70, 70), antebraco_e=(20, 140), braco_d=(70, 70), antebraco_d=(20, 140))
B.POSES['segura_camisa'] = B.pose(cabeca=(-6, 0), braco_e=(162, 8), antebraco_e=(172, 8), braco_d=(162, 8), antebraco_d=(172, 8))
B.POSES['alonga'] = B.pose(tronco=(4, 0), braco_e=(160, -10), antebraco_e=(175, -20), braco_d=(8, 0))
B.POSES['ombros'] = B.pose(braco_e=(30, 10), antebraco_e=(-60, 60), braco_d=(30, 10), antebraco_d=(-60, 60))

# ------------------------------------------------------------------ câmera e placas
def cam_de(P, t):
    j = P['cam'](t, P); return B.Camera(j['cam'], j['alvo'], j['fov']), j
def der3(P, t, cam, alvo, amp=0.03):
    """Deriva 2–5% (CH-C02) em 3D: aproxima/afasta a câmera do alvo com V05 (ciclo do ep.deriva)."""
    k = E.deriva(P, t, 1.0, amp); c, a = np.array(cam, float), np.array(alvo, float)
    return tuple(a + (c - a) / k)
def placa(P, T):
    fi = int(round(T * FPS)); d = os.path.join(PL3, P['c3'])
    bg = Image.open(os.path.join(d, f'f{fi:05d}_bg.png')).convert('RGB')
    pf = os.path.join(d, f'f{fi:05d}_fg.png')
    return bg, (Image.open(pf).convert('RGBA') if os.path.exists(pf) else None)

# ------------------------------------------------------------------ sombras no chão 3D
def sombra_chao(fr, lay, op=0.34, achata=0.22, incl=0.45, blur=7, cor=(16, 12, 20)):
    """Sombra projetada: silhueta da camada achatada e inclinada a partir da linha dos pés (luz de trás/lado)."""
    a = lay.getchannel('A'); bb = a.getbbox()
    if not bb or bb[3] - bb[1] < 8: return
    cr = a.crop(bb); h = max(1, int(cr.height * achata))
    s = cr.resize((cr.width, h), Image.BILINEAR).transpose(Image.FLIP_TOP_BOTTOM)
    off = max(0, -incl * h); W2 = int(cr.width + abs(incl) * h) + 2
    s = s.transform((W2, h), Image.AFFINE, (1, -incl, -off, 0, 1, 0), resample=Image.BILINEAR)
    s = s.point(lambda v: int(v * op)).filter(ImageFilter.GaussianBlur(blur))
    fr.paste(cor, (int(bb[0] - off), int(bb[3] - 6)), s)
def contato(fr, cam, pts, forca=110, raio=0.18):
    B.contato(fr, {f'p{i}': p for i, p in enumerate(pts)}, cam, tuple(f'p{i}' for i in range(len(pts))), forca=forca, raio=raio)

# ------------------------------------------------------------------ personagens
def olha_direita(cam, raiz, yaw):
    f = np.array([math.sin(math.radians(yaw)), 0, math.cos(math.radians(yaw))]); r = np.array(raiz, float)
    a, za = cam.proj(r); b, zb = cam.proj(r + f * 0.4)
    return b[0] - a[0] > 2
def juntas(quem, kit, pose, raiz, yaw, T, extra=None):
    """pose: nome, dict, ou (pose_a, pose_b, k). raiz = pélvis no mundo."""
    m = med(quem, kit)
    def resolve(p):
        if isinstance(p, dict): return p
        if quem in ('ney', 'messi'): return E.pose_de(quem, p, T, extra)
        q = dict(B.POSES[p]); q.update(extra or {}); return q
    if isinstance(pose, tuple): pz = B.mistura(resolve(pose[0]), resolve(pose[1]), pose[2])
    else: pz = resolve(pose)
    return B.esqueleto(m, pz, raiz=raiz, yaw=yaw)
def boneco(fr, cam, quem, kit, pose, raiz, yaw, T, estado=None, extra=None, chao=0.0, sombra='contato', flip=None, desenha=True):
    """Corpo inteiro posado pelo esqueleto. Cabeça: busto do personagem (boca e piscada) ou a da arte do corpo (figurantes)."""
    m = med(quem, kit); jun = juntas(quem, kit, pose, raiz, yaw, T, extra)
    cab = None
    if (quem, kit) in E.BUSTO:
        img = E.cabeca_img(quem, kit, T, estado)
        cx, cy, hh = E.pescoco_busto(img)
        fl = olha_direita(cam, raiz, yaw) if flip is None else flip
        if fl: img = img.transpose(Image.FLIP_LEFT_RIGHT); cx = img.width - cx
        k = (m['J']['pescoco'][1] - m['J']['topo'][1]) / hh * 1.08
        cab = (np.asarray(img), (cx, cy), k)
    lay = Image.new('RGBA', fr.size, (0, 0, 0, 0))
    lay = B.desenha(lay, m, jun, cam, cabeca=cab)
    lay = E.ilumina(lay)
    if sombra:
        pes = [(jun[n][0], chao, jun[n][2]) for n in ('tornozelo_e', 'tornozelo_d')]
        if sombra in ('contato', 'projetada'): contato(fr, cam, pes, 120, 0.16)
        if sombra == 'projetada': sombra_chao(fr, lay)
        if sombra == 'sentado': contato(fr, cam, [(jun['pelvis'][0], chao, jun['pelvis'][2])], 110, 0.3); contato(fr, cam, pes, 100, 0.12)
    if desenha: fr.paste(lay, (0, 0), lay)
    return jun, lay
def close(fr, cam, quem, kit, pescoco, T, estado=None, flip=None, mexe=1.0, sobra=1100, yaw=None, corpo=None):
    """Busto em alta resolução preso no pescoço 3D (escala pela altura da cabeça projetada).
    corpo=(pose, raiz, yaw[, extra]): desenha o esqueleto embaixo e funde a base do busto nele (nada de tronco esticado)."""
    if corpo is not None:
        pose, raiz, yw = corpo[:3]; ex = corpo[3] if len(corpo) > 3 else None
        jun = juntas(quem, kit, pose, raiz, yw, T, ex); pescoco = jun['pescoco']; yaw = yw if yaw is None else yaw
    if flip is None: flip = olha_direita(cam, pescoco, yaw) if yaw is not None else False
    art = E.BUSTO[(quem, kit)]; img = art['boca']['B01']
    cx, cy, hh = E.pescoco_busto(img)
    (nx, ny), z = cam.proj(pescoco); (tx, ty), _ = cam.proj(np.array(pescoco) + [0, cabeca_m(quem, kit), 0])
    if z <= 0.05: return
    esc = (ny - ty) / hh
    if flip: cx = img.width - cx
    x = nx + (img.width / 2 - cx) * esc; yb = ny + (img.height - cy) * esc
    if corpo is not None:
        # um corpo só: o esqueleto com a cabeça do busto (nada de busto colado por cima — era o "segundo corpo")
        boneco(fr, cam, quem, kit, pose, raiz, yw, T, estado=estado, extra=ex, flip=flip, sombra='contato')
        return
    tronco = max(0, int((sobra - yb) / esc) + 2)
    E.busto(fr, quem, kit, x, yb, esc, T, flip=flip, estado=estado, mexe=mexe, tronco=tronco)
def em_pe(fr, cam, img, pe, alt=2.0, flip=False, rot=0.0, sombra=True, sobe=0.0):
    """Recorte inteiro com a sola no ponto pe do mundo (altura do desenho = alt metros)."""
    (x, yb), z = cam.proj(pe); (_, yt), _ = cam.proj(np.array(pe) + [0, alt, 0])
    if z <= 0.1: return
    bb = img.getchannel('A').getbbox(); esc = (yb - yt) / (bb[3] - bb[1])
    if esc * img.height > 9000: return
    lay = Image.new('RGBA', fr.size, (0, 0, 0, 0))
    E.cola(lay, img, x, yb + (img.height - bb[3]) * esc - sobe * (yb - yt) / alt, esc, rot=rot, flip=flip)
    if sombra: contato(fr, cam, [pe], 120, 0.3); sombra_chao(fr, lay, op=0.28)
    fr.paste(lay, (0, 0), lay)
def ponto2d(cam, p): return cam.proj(p)[0]
# fundo nítido como nos desenhos animados de referência (sem profundidade de campo); 1.0 volta ao desfoque antigo
DESFOQUE = 0.0
def desfoca(im, r): return im.filter(ImageFilter.GaussianBlur(r * DESFOQUE)) if r and DESFOQUE else im
_sala3d_orig = E.sala3d
def _sala3d(t, T, P, foco=(), blur=0, **kw): return _sala3d_orig(t, T, P, foco=foco, blur=blur * DESFOQUE, **kw)
E.sala3d = _sala3d
