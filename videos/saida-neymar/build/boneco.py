"""BONECO ARTICULADO 2.5D — corpo inteiro com controle de pose e física de tamanho.

Como funciona:
1. medir(arte): analisa o corpo inteiro (arte de frente, braços abaixados) pelo contorno e acha as juntas:
   pescoço, ombros, cotovelos, pulsos, pélvis, quadris, joelhos e tornozelos. Recorta as partes (cabeça, tronco,
   braço, antebraço+mão, coxa, canela+pé), cada uma com uma sobra redonda na junta para não abrir fresta.
2. O esqueleto existe em 3D, EM METROS (altura padrão 2,0 m; proporção de desenho, cabeça grande).
   A pose dá a direção de cada osso; a cinemática direta calcula as juntas no mundo.
3. Cada osso é projetado pela câmera (a mesma do cenário 3D) e a parte 2D é esticada entre as duas juntas
   projetadas: osso apontando para a câmera encurta (coxa de quem está sentado), osso de lado fica inteiro.
   A largura segue a distância. Assim o personagem sentado cabe no sofá, deitado cabe na cama, etc.
4. A ordem de desenho é pela profundidade de cada osso (o que está mais perto da câmera vai por cima).

Lado: 'e' = lado esquerdo da arte na tela (mão direita do personagem), 'd' = lado direito da tela.
"""
import math, os
import numpy as np
import cv2
from PIL import Image

ALTURA = 2.0                                   # altura do boneco em pé, em metros (cabeça grande de desenho)

# ------------------------------------------------------------------ análise da arte
def _runs(row, minw=3):
    r = []; i = 0; n = len(row)
    while i < n:
        if row[i]:
            j = i
            while j < n and row[j]: j += 1
            if j - i >= minw: r.append((i, j))
            i = j
        else: i += 1
    return r

def medir(img):
    """Acha as juntas da arte de corpo inteiro (px) e recorta as partes."""
    a = np.asarray(img.convert('RGBA')); al = a[..., 3] > 128; H, W = al.shape
    ys = np.where(al.any(axis=1))[0]; topo, base = int(ys[0]), int(ys[-1]); Ht = base - topo
    larg = np.array([al[y].sum() for y in range(H)])
    y0, y1 = topo + int(0.16 * Ht), topo + int(0.31 * Ht)
    pesc = y0 + int(np.argmin(larg[y0:y1]))
    axila = next(y for y in range(pesc + int(0.12 * Ht), topo + int(0.62 * Ht)) if len(_runs(al[y])) >= 3)
    r = _runs(al[axila + 12]); tx0, tx1 = r[1][0], r[-2][1] if len(r) > 3 else r[1][1]
    braco_e_cx = (r[0][0] + r[0][1]) / 2; braco_d_cx = (r[-1][0] + r[-1][1]) / 2
    # fim das mãos (sem contar os pés): última linha com algo fora do tronco acima de 85%
    lim = topo + int(0.85 * Ht)
    def tem_mao(y, lado):
        rs = _runs(al[y])
        if len(rs) < 2: return False
        return rs[0][1] < tx0 - 3 if lado == 'e' else rs[-1][0] > tx1 + 3
    mao_e = max(y for y in range(axila, lim) if tem_mao(y, 'e'))
    mao_d = max(y for y in range(axila, lim) if tem_mao(y, 'd'))
    # virilha: a parte do meio se divide em duas pernas
    meio = slice(tx0 + 4, tx1 - 4)
    virilha = next(y for y in range(axila + 40, base) if len(_runs(al[y, meio], 4)) >= 2)
    rr = _runs(al[virilha + 8, meio], 4); gap = tx0 + 4 + (rr[0][1] + rr[1][0]) / 2
    joelho = int(virilha + 0.42 * (base - virilha)); tornoz = int(base - 0.05 * Ht)
    def centro_perna(y, lado):
        rs = _runs(al[y]); rs = [s for s in rs if (s[1] <= gap + 2 if lado == 'e' else s[0] >= gap - 2)]
        s = rs[-1] if lado == 'e' else rs[0]
        return (s[0] + s[1]) / 2
    def centro_braco(y, lado):
        rs = _runs(al[y])
        if len(rs) < 3 and not (len(rs) == 2 and (rs[0][1] < tx0 if lado == 'e' else rs[-1][0] > tx1)): return None
        s = rs[0] if lado == 'e' else rs[-1]
        return (s[0] + s[1]) / 2
    J = {}
    J['pescoco'] = ((tx0 + tx1) / 2, pesc)
    J['topo'] = ((tx0 + tx1) / 2, topo)
    J['pelvis'] = (gap, virilha - 0.035 * Ht)
    for lado, mao in (('e', mao_e), ('d', mao_d)):
        sy = pesc + 0.45 * (axila - pesc)
        cx = (centro_braco(axila + 15, lado) or (braco_e_cx if lado == 'e' else braco_d_cx)) + (7 if lado == 'e' else -7)
        cot = sy + 0.47 * (mao - sy); pul = mao - 0.085 * Ht
        J['ombro_' + lado] = (cx, sy)
        xp = centro_braco(int(pul), lado) or cx
        xc = centro_braco(int(cot), lado); xc = xc if xc is not None else cx + (xp - cx) * (cot - sy) / (pul - sy)
        J['cotovelo_' + lado] = (xc, cot)
        J['pulso_' + lado] = (xp, pul)
        J['mao_' + lado] = (centro_braco(int(mao - 0.04 * Ht), lado) or xp, mao)
        J['quadril_' + lado] = (centro_perna(virilha + 15, lado), virilha - 0.02 * Ht)
        J['joelho_' + lado] = (centro_perna(joelho, lado), joelho)
        J['tornozelo_' + lado] = (centro_perna(tornoz - 20, lado), tornoz)
    # linhas de corte entre braço e tronco (por linha), acima da axila uma diagonal até o ombro
    def corte(lado):
        c = np.zeros(H)
        for y in range(H):
            if axila <= y <= max(mao_e, mao_d) + 5:
                rs = _runs(al[y])
                if len(rs) >= 3:
                    if lado == 'e':
                        k = next((i for i, s_ in enumerate(rs) if s_[1] > tx0 + 12), None)
                        if k: c[y] = (rs[k - 1][1] + rs[k][0]) / 2; continue
                    else:
                        k = next((i for i in range(len(rs) - 1, -1, -1) if rs[i][0] < tx1 - 12), None)
                        if k is not None and k < len(rs) - 1: c[y] = (rs[k][1] + rs[k + 1][0]) / 2; continue
            c[y] = np.nan
        ref = np.nanmedian(c[axila:axila + 30])
        for y in range(H):
            if y < axila: c[y] = ref + (axila - y) * (0.22 if lado == 'e' else -0.22)
            elif np.isnan(c[y]): c[y] = c[y - 1]
        return c
    ce, cd = corte('e'), corte('d')
    X = np.arange(W)[None, :]; Y = np.arange(H)[:, None]
    lado_e = X < ce[:, None]; lado_d = X > cd[:, None]
    def bola(p, r): return (X - p[0]) ** 2 + (Y - p[1]) ** 2 < r ** 2
    larg_braco = (r[0][1] - r[0][0])
    rj = 0.55 * larg_braco
    M = {}
    M['cabeca'] = al & (Y < pesc + 0.025 * Ht)
    M['tronco'] = al & (Y >= pesc - 0.01 * Ht) & (Y < virilha + 0.03 * Ht) & ~((lado_e | lado_d) & (Y > pesc + 0.06 * Ht))
    for lado, ld in (('e', lado_e), ('d', lado_d)):
        o, c, p = J['ombro_' + lado], J['cotovelo_' + lado], J['pulso_' + lado]
        braco = al & (Y > pesc + 0.03 * Ht) & (Y < lim)
        M['braco_' + lado] = braco & ((ld & (Y < c[1])) | bola(o, rj * 1.3)) | (braco & ld & bola(c, rj))
        M['antebraco_' + lado] = braco & ld & (Y >= c[1] - rj * 0.6)
        q, j, t = J['quadril_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        perna = al & ((X < gap) if lado == 'e' else (X >= gap)) & (Y > virilha - 0.06 * Ht)
        M['coxa_' + lado] = perna & ((Y < j[1]) | bola(j, rj * 1.1)) & ~lado_e & ~lado_d | (perna & bola(q, rj * 1.6))
        M['canela_' + lado] = perna & (Y >= j[1] - rj * 0.5)
    partes = {}
    for n, m in M.items():
        p = a.copy(); p[..., 3] = (a[..., 3] * m).astype(np.uint8); partes[n] = p
    return dict(J=J, partes=partes, W=W, H=H, topo=topo, base=base, mpp=ALTURA / Ht)

# ossos: parte → (junta de cima, junta de baixo)
OSSOS = {'tronco': ('pelvis', 'pescoco'), 'cabeca': ('pescoco', 'topo')}
for l in 'ed':
    OSSOS.update({'braco_' + l: ('ombro_' + l, 'cotovelo_' + l), 'antebraco_' + l: ('cotovelo_' + l, 'pulso_' + l),
                  'coxa_' + l: ('quadril_' + l, 'joelho_' + l), 'canela_' + l: ('joelho_' + l, 'tornozelo_' + l)})

# ------------------------------------------------------------------ poses (graus)
# osso "pendurado" (braços/pernas): abre = para fora (lado), frente = para a frente; tronco/cabeça: frente = inclina
def _dir_baixo(abre, frente, lado):
    s = -1 if lado == 'e' else 1
    a, f = math.radians(abre), math.radians(frente)
    x, y = s * math.sin(a), -math.cos(a)
    return np.array([x, y * math.cos(f), -y * math.sin(f)])
def _dir_cima(frente, lado_inc=0.0):
    f, l = math.radians(frente), math.radians(lado_inc)
    return np.array([math.sin(l), math.cos(f) * math.cos(l), math.sin(f)])

BASE = dict(tronco=(0, 0), cabeca=(0, 0),
            braco_e=(7, 0), antebraco_e=(4, 4), braco_d=(7, 0), antebraco_d=(4, 4),
            coxa_e=(2, 0), canela_e=(1, 0), coxa_d=(2, 0), canela_d=(1, 0))
def pose(**k):
    p = dict(BASE); p.update(k); return p
POSES = {
    'em_pe': pose(),
    'sentado': pose(tronco=(-6, 0), braco_e=(12, 14), antebraco_e=(-25, 72), braco_d=(12, 14), antebraco_d=(-25, 72),
                    coxa_e=(7, 78), canela_e=(4, 4), coxa_d=(7, 78), canela_d=(4, 4)),
    'sentado_largado': pose(tronco=(-14, 0), cabeca=(-6, 0), braco_e=(38, -10), antebraco_e=(60, -10), braco_d=(38, -10), antebraco_d=(60, -10),
                            coxa_e=(14, 76), canela_e=(10, 10), coxa_d=(14, 76), canela_d=(10, 10)),
    'sentado_pensativo': pose(tronco=(18, 0), cabeca=(6, 0), braco_e=(6, 62), antebraco_e=(-20, 170), braco_d=(12, 14), antebraco_d=(-25, 72),
                              coxa_e=(7, 80), canela_e=(4, 2), coxa_d=(7, 80), canela_d=(4, 2)),
    'mao_na_cabeca': pose(cabeca=(6, -6), braco_e=(140, 12), antebraco_e=(-78, 14)),
    'maos_na_cabeca': pose(cabeca=(8, 0), braco_e=(140, 12), antebraco_e=(-78, 14), braco_d=(140, 12), antebraco_d=(-78, 14)),
    'bracos_cruzados': pose(braco_e=(6, 22), antebraco_e=(-88, 40), braco_d=(6, 22), antebraco_d=(-92, 46)),
    'apontando': pose(braco_d=(80, 25), antebraco_d=(84, 30)),
    'comemorando': pose(cabeca=(-8, 0), braco_e=(155, 0), antebraco_e=(170, 0), braco_d=(155, 0), antebraco_d=(170, 0)),
    'deitado': pose(braco_e=(10, 0), antebraco_e=(6, 0), braco_d=(10, 0), antebraco_d=(6, 0)),
    'deitado_relax': pose(braco_e=(160, 0), antebraco_e=(-80, 0), braco_d=(160, 0), antebraco_d=(-80, 0), coxa_d=(4, 30), canela_d=(4, -30)),
}

def mistura(p1, p2, k):
    return {n: tuple(a + (b - a) * k for a, b in zip(p1[n], p2[n])) for n in p1}

# ------------------------------------------------------------------ esqueleto 3D
def _rot(yaw=0.0, pitch=0.0, roll=0.0):
    y, p, r = map(math.radians, (yaw, pitch, roll))
    Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz

def esqueleto(med, p, raiz=(0, 0, 0), yaw=0.0, pitch=0.0, roll=0.0, esc=1.0):
    """Juntas no mundo (m). raiz = pélvis. yaw 0 = virado para +z local (de frente para quem olha de +z)."""
    J, mpp = med['J'], med['mpp'] * esc
    def d(a, b): return math.dist(J[a], J[b]) * mpp
    def off(a, b): return np.array([(J[b][0] - J[a][0]) * mpp, -(J[b][1] - J[a][1]) * mpp, 0.0])
    L = {}
    L['pelvis'] = np.zeros(3)
    tf, tl = p['tronco']; dt = _dir_cima(tf, 0)
    # rotação do tronco (de 'cima' para dt) aplicada aos ombros
    Rt = _rot(0, tf, 0)
    L['pescoco'] = L['pelvis'] + dt * d('pelvis', 'pescoco')
    cf, cl = p['cabeca']; L['topo'] = L['pescoco'] + _dir_cima(tf + cf, cl) * d('pescoco', 'topo')
    for l in 'ed':
        L['ombro_' + l] = L['pescoco'] + Rt @ off('pescoco', 'ombro_' + l)
        L['cotovelo_' + l] = L['ombro_' + l] + _dir_baixo(*p['braco_' + l], l) * d('ombro_' + l, 'cotovelo_' + l)
        L['pulso_' + l] = L['cotovelo_' + l] + _dir_baixo(*p['antebraco_' + l], l) * d('cotovelo_' + l, 'pulso_' + l)
        L['quadril_' + l] = L['pelvis'] + off('pelvis', 'quadril_' + l)
        L['joelho_' + l] = L['quadril_' + l] + _dir_baixo(*p['coxa_' + l], l) * d('quadril_' + l, 'joelho_' + l)
        L['tornozelo_' + l] = L['joelho_' + l] + _dir_baixo(*p['canela_' + l], l) * d('joelho_' + l, 'tornozelo_' + l)
    R = _rot(yaw, pitch, roll); o = np.array(raiz, float)
    return {k: o + R @ v for k, v in L.items()}

def altura_pelvis_sentado(med, pose_nome='sentado', esc=1.0):
    """Quanto a pélvis fica acima da sola dos pés na pose (para assentar no móvel com o pé no chão)."""
    j = esqueleto(med, POSES[pose_nome], esc=esc)
    sola = min(j['tornozelo_e'][1], j['tornozelo_d'][1]) - (med['base'] - med['J']['tornozelo_e'][1]) * med['mpp'] * esc
    return -sola

# ------------------------------------------------------------------ câmera (igual à do three.js)
class Camera:
    def __init__(self, pos, alvo, fov, W=1920, H=1080):
        self.c = np.array(pos, float); f = np.array(alvo, float) - self.c; self.f = f / np.linalg.norm(f)
        r = np.cross(self.f, [0, 1, 0]); self.r = r / np.linalg.norm(r); self.u = np.cross(self.r, self.f)
        self.foc = (H / 2) / math.tan(math.radians(fov) / 2); self.W, self.H = W, H
    def proj(self, p):
        d = np.asarray(p, float) - self.c; z = d @ self.f
        return np.array([self.W / 2 + (d @ self.r) * self.foc / z, self.H / 2 - (d @ self.u) * self.foc / z]), z

# ------------------------------------------------------------------ desenho
ORDEM_VIES = {'cabeca': 0.06, 'antebraco_e': 0.02, 'antebraco_d': 0.02, 'braco_e': 0.01, 'braco_d': 0.01, 'tronco': 0.0,
              'coxa_e': 0.0, 'coxa_d': 0.0, 'canela_e': -0.005, 'canela_d': -0.005}

def desenha(fr, med, juntas, cam, cabeca=None, sombra=None, so=None):
    """Cola as partes no quadro fr (PIL RGB/RGBA). cabeca: (img RGBA, (x,y) do pescoço na img, escala relativa) para trocar
    a cabeça da arte pela do busto (boca/expressão/piscada)."""
    J, mpp = med['J'], med['mpp']
    P = {k: cam.proj(v) for k, v in juntas.items()}
    itens = []
    for n, (a, b) in OSSOS.items():
        if so and n not in so: continue
        za = (P[a][1] + P[b][1]) / 2
        itens.append((za - ORDEM_VIES.get(n, 0), n))
    base = np.asarray(fr.convert('RGBA')).astype(np.float32) / 255
    for _, n in sorted(itens, reverse=True):
        a, b = OSSOS[n]
        A, B = np.array(J[a], float), np.array(J[b], float)
        (A2, za), (B2, zb) = P[a], P[b]
        v, v2 = B - A, B2 - A2
        ppm = cam.foc / ((za + zb) / 2)                        # px de tela por metro nessa profundidade
        across = ppm * mpp
        if n == 'cabeca' or n == 'tronco': along = max(np.linalg.norm(v2) / np.linalg.norm(v), across * 0.55)
        else: along = max(np.linalg.norm(v2) / np.linalg.norm(v), across * 0.18)
        ang_v, ang_v2 = math.atan2(v[1], v[0]), math.atan2(v2[1], v2[0])
        def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], float)
        def Rm(t): return np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]], float)
        def S(sx, sy): return np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]], float)
        img = med['partes'][n]; Ap = A
        if n == 'cabeca' and cabeca is not None:
            img, nk, k = cabeca; Ap = np.array(nk, float)
            M = T(*A2) @ Rm(ang_v2 - ang_v) @ S(across * k, across * k) @ T(-Ap[0], -Ap[1])
        elif n == 'cabeca':
            M = T(*A2) @ Rm(ang_v2 - ang_v) @ S(across, across) @ T(-A[0], -A[1])
        else:
            M = T(*A2) @ Rm(ang_v2) @ S(along, across) @ Rm(-ang_v) @ T(-A[0], -A[1])
        h, w = base.shape[:2]
        src = img if isinstance(img, np.ndarray) else np.asarray(img)
        warp = cv2.warpAffine(src, M[:2], (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        wa = warp[..., 3:4].astype(np.float32) / 255
        base[..., :3] = base[..., :3] * (1 - wa) + warp[..., :3].astype(np.float32) / 255 * wa
        base[..., 3:4] = np.maximum(base[..., 3:4], wa)
    out = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8), 'RGBA')
    return out.convert(fr.mode)

def contato(fr, juntas, cam, pontos=('tornozelo_e', 'tornozelo_d'), forca=110, raio=0.16):
    """Sombra de contato no chão sob os pés (ou sob o corpo deitado): elipse projetada no plano y do ponto."""
    from PIL import ImageDraw, ImageFilter
    ov = Image.new('L', fr.size, 0); d = ImageDraw.Draw(ov)
    for n in pontos:
        p = np.array(juntas[n], float)
        q = [cam.proj(p + np.array([math.cos(t) * raio, 0, math.sin(t) * raio * 0.7]))[0] for t in np.linspace(0, 2 * math.pi, 24)]
        d.polygon([tuple(x) for x in q], fill=forca)
    fr.paste((20, 14, 12), (0, 0), ov.filter(ImageFilter.GaussianBlur(8)))

# ------------------------------------------------------------------ roupa (troca a cor mantendo traço e sombreado)
def recolore(img, camisa=None, calcao=None, meia=None, calcado=None):
    """Arte de corpo do uniforme (listras grená/azul, calção e meião azuis) → outra roupa, por faixa de altura.
    Cada cor original vira a cor nova com o mesmo sombreado relativo (as listras somem, o traço fica)."""
    med = medir(img); J = med['J']; a = np.array(img.convert('RGBA')); H, W = a.shape[:2]; Ht = med['base'] - med['topo']
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    h, s, v = hsv[..., 0] * 360 / 256, hsv[..., 1] / 255, hsv[..., 2] / 255
    Y = np.arange(H)[:, None].repeat(W, 1); op = (a[..., 3] > 200) & (v > 0.16)
    grena = ((h > 315) | (h < 15)) & (s > 0.35); azul = (h > 200) & (h < 265) & (s > 0.22)
    pesc, pel, joe, base = J['pescoco'][1], J['pelvis'][1], J['joelho_e'][1], med['base']
    faixas = [(camisa, (Y > pesc + 0.02 * Ht) & (Y < pel + 0.004 * Ht), (grena, azul)),
              (calcao, (Y >= pel + 0.004 * Ht) & (Y < joe - 0.035 * Ht), (azul, grena)),
              (meia, (Y >= joe - 0.035 * Ht) & (Y < base - 0.085 * Ht), (azul, grena)),
              (calcado, (Y >= base - 0.085 * Ht), (s > 0.3, (v < 0.45) & (s < 0.3)))]
    rgb = a[..., :3].astype(np.float32)
    pele = (h > 5) & (h < 45) & (s > 0.18) & (s < 0.68) & (v > 0.42)
    X = np.arange(W)[None, :].repeat(H, 0)
    for i, (cor, faixa, grupos) in enumerate(faixas):
        if cor is None: continue
        if i < 3:                                                   # peça inteira (menos pele), sombreado suavizado: some listra, número e escudo
            m = faixa & op & ~pele
            if i == 0: m &= (X > J['ombro_e'][0] - 0.2 * W) & (X < J['ombro_d'][0] + 0.2 * W)
            mf = m.astype(np.float32)
            vb = cv2.GaussianBlur(v * mf, (0, 0), 9) / np.maximum(cv2.GaussianBlur(mf, (0, 0), 9), 1e-3)
            f = np.clip(vb / np.median(vb[m]), 0.6, 1.15)[..., None]
            rgb = np.where(m[..., None], np.clip(np.array(cor, np.float32) * f, 0, 255), rgb)
            continue
        for g in grupos:
            m = g & faixa & op
            if m.sum() < 20: continue
            f = np.clip(v / np.median(v[m]), 0.55, 1.15)[..., None]
            rgb = np.where(m[..., None], np.clip(np.array(cor, np.float32) * f, 0, 255), rgb)
    a[..., :3] = rgb.astype(np.uint8)
    return Image.fromarray(a)
