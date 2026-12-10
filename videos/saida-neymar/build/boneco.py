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
    a = np.asarray(img.convert('RGBA')).copy(); al = a[..., 3] > 128; H, W = al.shape
    # franja clara na borda da arte (pontilhado branco em volta do corpo): vira traço
    _b = al & ~cv2.erode(al.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    _hsv = cv2.cvtColor(np.ascontiguousarray(a[..., :3]), cv2.COLOR_RGB2HSV_FULL)
    a[_b & (_hsv[..., 2] > 150) & (_hsv[..., 1] < 60), :3] = (35, 24, 25)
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
    # tronco com ombro arredondado (superelipse entre pescoço e axila): o que passa dele é manga e vai com o braço;
    # assim, quando o braço gira, não sobra "aba" de camisa reta no ombro
    # tronco: acima da junta do ombro fica o ombro inteiro (arredondado); abaixo dela, só entre as laterais do tronco.
    # O braço gira em torno da junta: acima dela ele leva só uma bola (não sobra manga "pendurada" nem aba de ombro)
    cx_ = (tx0 + tx1) / 2; oy = (J['ombro_e'][1] + J['ombro_d'][1]) / 2
    ro = _runs(al[int(oy)]); hw = max(cx_ - ro[0][0], ro[-1][1] - cx_) + 2; hy = max(1.0, oy - pesc)
    ombro_red = (np.abs(X - cx_) / hw) ** 3 + (np.clip(oy - Y, 0, None) / hy) ** 3 <= 1
    lados_ = (X >= tx0 - 2) & (X <= tx1 + 2)
    M['tronco'] = al & (Y >= pesc - 0.01 * Ht) & (Y < virilha + 0.03 * Ht) & np.where(Y < oy, ombro_red, lados_)
    for lado, ld in (('e', lado_e), ('d', lado_d)):
        o, c, p = J['ombro_' + lado], J['cotovelo_' + lado], J['pulso_' + lado]
        braco = al & (Y > pesc + 0.03 * Ht) & (Y < lim)
        lx = (X < cx_) if lado == 'e' else (X >= cx_)
        M['braco_' + lado] = braco & lx & ~M['tronco'] & (Y >= oy) & (Y < c[1]) | (braco & ld & bola(c, rj)) | (braco & lx & bola(o, rj * 1.1))
        M['antebraco_' + lado] = braco & ld & (Y >= c[1] - rj * 0.6)
        q, j, t = J['quadril_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        perna = al & ((X < gap) if lado == 'e' else (X >= gap)) & (Y > virilha - 0.06 * Ht)
        M['coxa_' + lado] = perna & ((Y < j[1]) | bola(j, rj * 1.1)) & ~lado_e & ~lado_d | (perna & bola(q, rj * 1.6))
        M['canela_' + lado] = perna & (Y >= j[1] - rj * 0.5)
    # sangria: cada peça avança 3 px sobre a vizinha com os pixels reais da arte; as peças se sobrepõem e a emenda
    # (fresta clara entre tronco e manga, coxa e calção) some
    for n_ in list(M):
        if n_ == 'cabeca': continue
        M[n_] = cv2.dilate(M[n_].astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) & al & (Y > pesc - 0.01 * Ht)
    # pescoço: a pele acima da gola sai do tronco; o pescoço vem da cabeça (desenhada ATRÁS do tronco),
    # e a gola do corpo passa por cima dele — emenda limpa, sem risco atravessando o pescoço
    hsv_ = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    hh_, ss_, vv_ = hsv_[..., 0] * 360 / 256, hsv_[..., 1] / 255, hsv_[..., 2] / 255
    pele_ = (hh_ > 5) & (hh_ < 45) & (ss_ > 0.15) & (ss_ < 0.72) & (vv_ > 0.38)
    rp = _runs(al[pesc]); lp_ = max((r_[1] - r_[0] for r_ in rp), default=10) / 2
    zona = (Y < pesc + 0.07 * Ht) & (np.abs(X - cx_) < lp_ * 1.7)
    # linha da gola: nas laterais do pescoço, a 1ª linha abaixo de pesc que não é pele
    def gola_em(x_):
        x_ = int(round(x_))                                             # sobe da camisa: a 1ª pele acima da gola marca a linha
        for y_ in range(int(pesc + 0.08 * Ht), int(pesc - 0.01 * Ht), -1):
            if pele_[y_ - 2:y_ + 1, x_].all(): return y_ + 1
        return int(pesc + 0.02 * Ht)
    yg = min(gola_em(cx_ - lp_ * 0.7), gola_em(cx_ + lp_ * 0.7))
    # acima da gola o tronco não leva nada do pescoço nem do queixo/barba do desenho de corpo inteiro:
    # o pescoço vem só da cabeça (desenhada atrás) e a gola do corpo passa por cima dele
    corte = np.zeros_like(al)
    for x_ in range(int(cx_ - lp_ * 1.4), int(cx_ + lp_ * 1.4) + 1):      # coluna a coluna, só acima da gola daquela coluna
        y_ = int(pesc + 0.08 * Ht)
        while y_ > pesc - 0.01 * Ht and not pele_[y_ - 2:y_ + 1, x_].all(): y_ -= 1
        if y_ > pesc - 0.01 * Ht: corte[:min(y_, yg) - 1, x_] = True    # até a gola (no decote em V a pele abaixo da gola fica)
    corte = cv2.dilate(corte.astype(np.uint8), np.ones((1, 5), np.uint8)).astype(bool) & (np.abs(X - cx_) < lp_ * 1.4)
    M['tronco'] = M['tronco'] & ~corte
    # pele do pescoço e do decote: fica no tronco, mas é repintada na cor chapada do pescoço da cabeça usada (desenha)
    v_pele = M['tronco'] & zona & pele_
    # vão do decote: região clara (pele/forro) abaixo de yg cercada pela gola azul; as linhas finas de dentro são fechadas
    azul = al & (hh_ > 190) & (hh_ < 300) & (ss_ > 0.25)
    escuro = (vv_ < 0.3) & (ss_ < 0.5)
    claro = al & ~azul & ~escuro & (Y >= yg) & (Y < pesc + 0.09 * Ht) & (np.abs(X - cx_) < lp_ * 1.3)
    claro = cv2.morphologyEx(claro.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 3), np.uint8)).astype(bool) & ~azul & al
    n_, lab_ = cv2.connectedComponents(claro.astype(np.uint8), connectivity=4)
    sem = lab_[min(int(yg) + 3, H - 1), int(cx_) - 3:int(cx_) + 4]
    sem = [v_ for v_ in sem if v_ > 0]
    abertura = np.isin(lab_, sem) if sem else np.zeros_like(al)
    forro = M['tronco'] & abertura & (np.abs(X - cx_) < lp_ * 1.2) & (ss_ > 0.45) & ((hh_ < 70) | (hh_ > 330)) & (vv_ > 0.45)
    forro = cv2.morphologyEx(forro.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 3), np.uint8)).astype(bool) & M['tronco']
    v_pele = ((v_pele & (Y < yg)) | forro | abertura) & M['tronco']       # o vão inteiro do decote vira pescoço chapado
    v_pele = cv2.morphologyEx(v_pele.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool) & M['tronco'] & zona & (Y >= pesc - 0.004 * Ht)
    partes = {}
    esp = max(2, int(round(0.0035 * Ht)))                                 # traço da arte
    for n, m in M.items():
        p = a.copy(); p[..., 3] = (a[..., 3] * m).astype(np.uint8)
        if n == 'tronco':                                                # corte do ombro ganha contorno (o braço fica atrás e sai da manga)
            cs, _ = cv2.findContours((p[..., 3] > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            antes = p.copy(); cv2.drawContours(p, cs, -1, (35, 24, 25, 255), esp, cv2.LINE_AA)
            if n == 'tronco':                                            # sem risco na abertura da gola (o pescoço aparece por ali)
                q = int(pesc + 0.08 * Ht); p[:q] = np.where(zona[:q, :, None], antes[:q], p[:q])
            # o risco das laterais (abaixo do ombro) só aparece quando o braço sai de lá; com o braço caído a manga cobre
            dif = np.any(p != antes, axis=-1) & (Y > oy)
            cont_lado = {}
            for l_, lado_m in (('e', X < cx_), ('d', X >= cx_)):
                c_ = np.zeros_like(p); mm = dif & lado_m; c_[mm] = p[mm]; cont_lado[l_] = c_
                p[mm] = antes[mm]
        partes[n] = p
    cores = {}
    def _pele(c):
        h_, s_, v_ = cv2.cvtColor(np.uint8([[c]]), cv2.COLOR_RGB2HSV_FULL)[0, 0] / [256 / 360, 255, 255]
        return 5 < h_ < 45 and 0.18 < s_ < 0.7 and v_ > 0.45
    for l in 'ed':
        p = partes['coxa_' + l]; op = (p[..., 3] > 200) & (p[..., :3].max(-1) > 60)
        ys_ = np.where(op.any(1))[0]; lin = [np.median(p[y][op[y], :3], 0) for y in ys_]; n_ = len(lin)
        calcao = np.median(lin[int(n_ * 0.2):int(n_ * 0.5)], 0)
        corte_ = next((i for i in range(int(n_ * 0.35), n_) if _pele(lin[i])), int(n_ * 0.7))
        pele = np.median([c for c in lin[corte_:] if _pele(c)] or [lin[corte_]], 0)
        larg_ = np.median(op[ys_[int(n_ * 0.2):int(n_ * 0.5)]].sum(1))
        cores['coxa_' + l] = dict(alto=tuple(int(x) for x in calcao), baixo=tuple(int(x) for x in pele), corte=corte_ / n_,
                                  raio=larg_ / 2 * ALTURA / Ht)
        p = partes['canela_' + l]; op = (p[..., 3] > 200) & (p[..., :3].max(-1) > 60)
        ys_ = np.where(op.any(1))[0]; lin = [np.median(p[y][op[y], :3], 0) for y in ys_]; n_ = len(lin)
        meia_ = np.median(lin[int(n_ * 0.35):int(n_ * 0.7)], 0)
        larg_ = np.median(op[ys_[int(n_ * 0.3):int(n_ * 0.7)]].sum(1))
        ini_meia = next((i for i in range(n_) if not _pele(lin[i]) and i > n_ * 0.05), int(n_ * 0.15))
        cores['canela_' + l] = dict(alto=tuple(int(x) for x in pele), baixo=tuple(int(x) for x in meia_), corte=ini_meia / n_,
                                    raio=larg_ / 2 * ALTURA / Ht * 1.15)
    for l in 'ed':                                                                # chuteira: últimas linhas
        p = partes['canela_' + l]; op = (p[..., 3] > 200) & (p[..., :3].max(-1) > 60)
        ys_ = np.where(op.any(1))[0][-int(0.03 * Ht):]
        cores['pe_' + l] = tuple(int(x) for x in np.median(np.concatenate([p[y][op[y], :3] for y in ys_]), 0))
    ys_ab = np.where(abertura.any(1))[0]
    yv = float(ys_ab.max()) if len(ys_ab) else yg + 0.025 * Ht
    yv = float(np.clip(yv, yg + 0.012 * Ht, yg + 0.05 * Ht))
    anel = cv2.dilate(abertura.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool) & ~cv2.dilate(abertura.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    anel &= M['tronco'] & (vv_ > 0.18) & (Y >= yg)
    cor_g = tuple(int(c) for c in np.median(a[anel][:, :3], 0)) if anel.sum() > 10 else (40, 40, 60)
    cc = np.where(corte[max(0, int(yg) - 3)])[0]                         # largura real da abertura (onde o pescoço foi cortado)
    a_ = (cc.max() - cc.min()) / 2 if len(cc) > 4 else lp_ * 1.2
    gola = dict(cx=float((cc.max() + cc.min()) / 2 if len(cc) > 4 else cx_), yg=float(yg), a=float(a_), yv=yv, w=float(max(3.0, 0.009 * Ht)), cor=cor_g, esp=esp)
    return dict(J=J, partes=partes, W=W, H=H, topo=topo, base=base, mpp=ALTURA / Ht, cores=cores, v_pele=v_pele, yg=yg, lp=lp_, cont_lado=cont_lado, gola=gola)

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
    'sentado': pose(tronco=(-8, 0), braco_e=(8, 24), antebraco_e=(-6, 84), braco_d=(8, 24), antebraco_d=(-6, 84),
                    coxa_e=(9, 98), canela_e=(5, 2), coxa_d=(9, 98), canela_d=(5, 2)),
    'sentado_largado': pose(tronco=(-14, 0), cabeca=(-6, 0), braco_e=(38, -10), antebraco_e=(60, -10), braco_d=(38, -10), antebraco_d=(60, -10),
                            coxa_e=(14, 96), canela_e=(10, 10), coxa_d=(14, 96), canela_d=(10, 10)),
    'sentado_pensativo': pose(tronco=(18, 0), cabeca=(6, 0), braco_e=(6, 62), antebraco_e=(-20, 170), braco_d=(12, 14), antebraco_d=(-25, 72),
                              coxa_e=(7, 98), canela_e=(4, 2), coxa_d=(7, 98), canela_d=(4, 2)),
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

# ------------------------------------------------------------------ perna encurtada pela câmera (correção do "calção de aba")
# Esticar a arte 2D de uma coxa que aponta para a câmera achata o desenho numa aba. Nesse caso (e só nele) o
# pedaço é desenhado como volume (cápsula) com as MESMAS cores da arte, 2 tons e o mesmo contorno; o resto do
# corpo continua sendo a arte original.
ENCURTA = {'coxa': 0.97, 'canela': 0.8}                       # abaixo disso (comprimento na tela / comprimento real) vira volume
CONTORNO = (35, 24, 25)
CONTORNO_FRAC = 0.010    # contorno externo bem fino: 1% da largura da cabeça na tela (1 a 3 px)
CONTRASTE, SATURA = 1.08, 1.06
N_VOLTA = 18

def _capsula(a, b, ra, rb, n_eixo=10):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = np.linalg.norm(d); ax = d / L
    u = np.cross(ax, [0, 1.0, 0]);
    if np.linalg.norm(u) < 1e-3: u = np.cross(ax, [0, 0, 1.0])
    u /= np.linalg.norm(u); v = np.cross(ax, u)
    perf = [(-ra * c, ra * s_) for c, s_ in ((0.95, 0.31), (0.81, 0.59), (0.59, 0.81), (0.31, 0.95))]
    perf += [(L * k, ra + (rb - ra) * k) for k in np.linspace(0, 1, n_eixo)]
    perf += [(L + rb * c, rb * s_) for c, s_ in ((0.31, 0.95), (0.59, 0.81), (0.81, 0.59), (0.95, 0.31))]
    th = np.linspace(0, 2 * math.pi, N_VOLTA, endpoint=False)
    P = np.array([[a + ax * t + (u * math.cos(q) + v * math.sin(q)) * r for q in th] for t, r in perf])
    Nn = np.array([[u * math.cos(q) + v * math.sin(q) for q in th] for t, r in perf])
    for i, (t, r) in enumerate(perf):                                       # normais das pontas
        if t < 0: Nn[i] = Nn[i] * (r / ra) - ax * (-t / ra)
        if t > L: Nn[i] = Nn[i] * (r / rb) + ax * ((t - L) / rb)
    tt = np.array([min(max(t / L, 0), 1) for t, _ in perf])
    return P, Nn, tt

LUZ = np.array([-0.45, 0.75, 0.5]) / np.linalg.norm([-0.45, 0.75, 0.5])
def _volume(base, cam, pecas, lw):
    """pecas: lista de (P, N, tt, cor(t)). Pinta faces visíveis (2 tons) e um contorno único na silhueta da união."""
    from PIL import ImageDraw
    h, w = base.shape[:2]; ss = 2
    xs, ys = [], []
    for P, _, _, _ in pecas:
        Q, _ = zip(*[cam.proj(p) for p in P.reshape(-1, 3)]); Q = np.array(Q); xs += [Q[:, 0].min(), Q[:, 0].max()]; ys += [Q[:, 1].min(), Q[:, 1].max()]
    x0, y0 = max(0, int(min(xs)) - lw * 2), max(0, int(min(ys)) - lw * 2); x1, y1 = min(w, int(max(xs)) + lw * 2), min(h, int(max(ys)) + lw * 2)
    if x1 <= x0 or y1 <= y0: return
    lay = Image.new('RGBA', ((x1 - x0) * ss, (y1 - y0) * ss), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    faces = []
    for P, N, tt, cor in pecas:
        na, nv = P.shape[:2]
        pr = [[cam.proj(P[i, j]) for j in range(nv)] for i in range(na)]
        for i in range(na - 1):
            for j in range(nv):
                j2 = (j + 1) % nv
                c4 = (P[i, j] + P[i, j2] + P[i + 1, j] + P[i + 1, j2]) / 4
                n = N[i, j] + N[i, j2] + N[i + 1, j] + N[i + 1, j2]
                if n @ (cam.c - c4) <= 0: continue
                poly = [tuple((pr[a_][b_][0] - [x0, y0]) * ss) for a_, b_ in ((i, j), (i, j2), (i + 1, j2), (i + 1, j))]
                z = sum(pr[a_][b_][1] for a_, b_ in ((i, j), (i, j2), (i + 1, j2), (i + 1, j))) / 4
                k = 1.0 if (n / np.linalg.norm(n)) @ LUZ > 0.08 else 0.76
                c = tuple(int(x * k) for x in cor((tt[i] + tt[i + 1]) / 2))
                faces.append((z, poly, c))
    for _, poly, c in sorted(faces, key=lambda f: -f[0]): dr.polygon(poly, fill=c, outline=c)
    arr = np.array(lay)
    cs, _ = cv2.findContours((arr[..., 3] > 100).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(arr, cs, -1, CONTORNO + (255,), lw * ss, cv2.LINE_AA)
    arr = cv2.resize(arr, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    wa = arr[..., 3:4]; reg = base[y0:y1, x0:x1]
    reg[..., :3] = reg[..., :3] * (1 - wa) + arr[..., :3] * wa; reg[..., 3:4] = reg[..., 3:4] + wa * (1 - reg[..., 3:4])

def _cor_faixa(c):
    return lambda t: c['alto'] if t < c['corte'] else c['baixo']

def encurtado(med, juntas, cam, n):
    a, b = OSSOS[n]; J, mpp = med['J'], med['mpp']
    (A2, za), (B2, zb) = cam.proj(juntas[a]), cam.proj(juntas[b])
    real = math.dist(J[a], J[b]) * mpp * cam.foc / ((za + zb) / 2)
    return np.linalg.norm(B2 - A2) / max(real, 1e-6)

_NIT = {}
def nitida(src, s=3):
    """Amplia a arte 3x mantendo cara de desenho: cor por bicúbica em alfa pré-multiplicado, cor achatada (bilateral)
    e borda do recorte firme (alfa reestreitado). Cache por imagem."""
    k = (id(src), src.shape)
    if k in _NIT: return _NIT[k][1]
    a = src.astype(np.float32) / 255; al = a[..., 3:4]
    up = cv2.resize(np.concatenate([a[..., :3] * al, al], -1), None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    A = np.clip(up[..., 3:4], 0, 1); rgb = np.clip(up[..., :3] / np.maximum(A, 1e-3), 0, 1)
    rgb8 = (rgb * 255).astype(np.uint8)
    rgb8 = cv2.bilateralFilter(rgb8, 7, 28, 5)                               # achata o sombreado pintado (mais desenho animado)
    bl = cv2.GaussianBlur(rgb8, (0, 0), 1.6); rgb8 = cv2.addWeighted(rgb8, 1.7, bl, -0.7, 0)  # traço mais seco
    A = np.clip((A - 0.5) * 2.2 + 0.5, 0, 1)
    out = np.concatenate([rgb8, (A * 255).astype(np.uint8)], -1)
    if len(_NIT) > 200: _NIT.clear()
    _NIT[k] = (src, out)                                                     # guarda a fonte viva (id estável)
    return out

_TRONCO = {}
def tronco_com_pescoco(med, cor):
    """Tronco com o decote pintado na cor chapada do pescoço da cabeça (a emenda some)."""
    k = (id(med), cor)
    if k not in _TRONCO:
        p = med['partes']['tronco'].copy(); m = med.get('v_pele')
        if m is not None and m.any():
            opaco = (p[..., 3] > 128) & ~m                               # borda escura só onde encosta na gola (não no corte de cima)
            sombra_ = (cv2.erode(m.astype(np.uint8), np.ones((5, 5), np.uint8)) == 0) & cv2.dilate(opaco.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
            c = np.array(cor, np.float32); p[m, :3] = np.where(sombra_[m][:, None], c * 0.85, c).astype(np.uint8)
        g = med.get('gola')
        if g is not None: p = desenha_gola(p, g, cor, med.get('forma_gola', FORMA_GOLA))
        _TRONCO[k] = p
    return _TRONCO[k]

FORMA_GOLA = 'v'          # 'v' ou 'redonda': a gola é sempre desenhada limpa por cima do tronco (e por baixo do rosto)
def curvas_gola(g, forma):
    """Borda de dentro (abertura do pescoço) e de fora da gola, em px da arte."""
    cx, yg, a, yv, w = g['cx'], g['yg'], g['a'], g['yv'], g['w']
    t = np.linspace(0, math.pi, 25)
    if forma == 'redonda':
        d = (yv - yg) * 0.75
        den = np.stack([cx - a * np.cos(t), yg + d * np.sin(t)], 1)
        fora = np.stack([cx - (a + w) * np.cos(t), yg - w * 0.5 + (d + w * 1.5) * np.sin(t)], 1)
    else:
        den = np.array([(cx - a, yg), (cx - a * 0.55, yg + (yv - yg) * 0.45), (cx, yv), (cx + a * 0.55, yg + (yv - yg) * 0.45), (cx + a, yg)])
        fora = np.array([(cx - a - w, yg - w * 0.5), (cx, yv + w * 1.5), (cx + a + w, yg - w * 0.5)])
    return den, fora
def desenha_gola(p, g, cor_pele, forma='v'):
    p = p.copy(); S = 4                                                  # desenha em 4x e reduz (borda lisa)
    den, fora = curvas_gola(g, forma)
    x0, y0 = int(min(fora[:, 0].min(), den[:, 0].min())) - 6, int(g['yg'] - g['w'] * 8) - 6
    x1, y1 = int(max(fora[:, 0].max(), den[:, 0].max())) + 7, int(max(fora[:, 1].max(), den[:, 1].max())) + 7
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(p.shape[1], x1), min(p.shape[0], y1)
    hh, ww = (y1 - y0) * S, (x1 - x0) * S
    def pts(c): return np.round((c - (x0, y0)) * S).astype(np.int32)
    cor_l = np.zeros((hh, ww, 4), np.uint8); K_ = (35, 24, 25, 255)
    # apaga a gola velha da arte: tudo acima da borda de fora (dentro da largura da gola) sai
    apaga = np.zeros((hh, ww), np.uint8)
    cv2.fillPoly(apaga, [np.concatenate([pts(np.array([(fora[0][0], g['yg'] - g['w'] * 8)])), pts(fora), pts(np.array([(fora[-1][0], g['yg'] - g['w'] * 8)]))])], 255)
    apaga = cv2.resize(apaga, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) > 127
    p[y0:y1, x0:x1, 3] = np.where(apaga, 0, p[y0:y1, x0:x1, 3])
    faixa = np.concatenate([pts(fora), pts(den)[::-1]])
    cv2.fillPoly(cor_l, [faixa], (*g['cor'], 255), cv2.LINE_AA)
    tope = np.array([(den[0][0], g['yg'] - g['w'] * 3), *den, (den[-1][0], g['yg'] - g['w'] * 3)])
    cv2.fillPoly(cor_l, [pts(den)], (*cor_pele, 255), cv2.LINE_AA)
    e = int(g['esp'] * S)
    cv2.polylines(cor_l, [pts(fora)], False, K_, e, cv2.LINE_AA)
    cv2.polylines(cor_l, [pts(den)], False, K_, e, cv2.LINE_AA)
    sm = cv2.resize(cor_l, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    reg = p[y0:y1, x0:x1].astype(np.float32) / 255; al_ = sm[..., 3:4]
    reg[..., :3] = reg[..., :3] * (1 - al_) + sm[..., :3] * al_
    reg[..., 3:4] = np.maximum(reg[..., 3:4], al_)
    p[y0:y1, x0:x1] = (reg * 255).astype(np.uint8)
    return p
def cor_pescoco(img, nk):
    a = np.asarray(img); y = int(nk[1]); x = int(nk[0]); r = a[y:y + 10, x - 12:x + 12]
    r = r[r[..., 3] > 200][:, :3]
    if not len(r): return (220, 170, 130)
    v = r.astype(np.float32).mean(1); r = r[v > np.percentile(v, 40)]          # sem traço nem sombra de queixo
    return tuple(int(c) for c in np.median(r, 0))

_GB = {}
def gola_busto(img, nk):
    """Linha da gola no busto: nas laterais do pescoço (±70% da meia largura), sobe da camisa até a 1ª pele."""
    k = (id(img), int(nk[1]))
    if k in _GB: return _GB[k][1]
    a = np.asarray(img); H_ = a.shape[0]; y0 = int(nk[1])
    hsv = cv2.cvtColor(np.ascontiguousarray(a[..., :3]), cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    h, s_, v = hsv[..., 0] * 360 / 256, hsv[..., 1] / 255, hsv[..., 2] / 255
    pel = (h > 5) & (h < 45) & (s_ > 0.15) & (s_ < 0.72) & (v > 0.38) & (a[..., 3] > 128)
    xs = np.where(a[y0, :, 3] > 128)[0]; cx = (xs[0] + xs[-1]) / 2; me = (xs[-1] - xs[0]) / 2; res = []
    for f in (-0.7, 0.7):
        x = int(cx + f * me)
        for y in range(min(H_ - 1, y0 + int(0.2 * H_)), y0, -1):
            if pel[y - 2:y + 1, x].all(): res.append(y + 1); break
    g = min(res) if res else y0 + 0.05 * H_
    if len(_GB) > 300: _GB.clear()
    _GB[k] = (img, g); return g

_CAB = {}
def so_cabeca_e_pescoco(img, nk, meia_alvo=None, fundo_y=None):
    """Busto → só cabeça e pescoço: abaixo do ponto do pescoço fica só a faixa da largura do pescoço (que entra por
    baixo da gola do corpo); ombros e camisa do busto somem (eles eram o 'segundo corpo' saindo do primeiro)."""
    k = (id(img), int(nk[0]), int(nk[1]), None if meia_alvo is None else int(meia_alvo), fundo_y)
    if k in _CAB: return _CAB[k][1]
    a = np.array(img); H_, W_ = a.shape[:2]; al = a[..., 3] > 128; y0 = int(nk[1])
    xs = np.where(al[min(H_ - 1, y0)])[0]
    x0, x1 = (xs[0], xs[-1]) if len(xs) else (W_ * 0.4, W_ * 0.6)
    meia = (x1 - x0) / 2 * 1.06; cx = (x0 + x1) / 2
    yy = np.arange(H_)[:, None]; xx = np.arange(W_)[None, :]
    fundo = (fundo_y + 0.006 * H_) if fundo_y else y0 + 0.05 * H_
    if meia_alvo and meia_alvo > meia * 1.04:
        # pescoço do busto mais fino que a gola do corpo: alarga só o pescoço (a partir do queixo), linha a linha, sem quebra
        ya = int(y0 - 0.03 * H_); src = a.copy()
        for y in range(max(0, ya), min(H_, int(fundo) + 2)):
            f = 1 + (meia_alvo / meia - 1) * min(1, (y - ya) / max(1, y0 - ya))
            xs_ = cx + (xx[0] - cx) / f
            ok = np.abs(xx[0] - cx) <= meia * f
            for c in range(4):
                a[y, :, c] = np.where(ok, np.interp(xs_, np.arange(W_), src[y, :, c]), src[y, :, c] if y < y0 else 0)
        meia = meia_alvo
    vert = np.clip(1 - (yy - fundo) / (0.012 * H_), 0, 1)
    # abaixo do pescoço só fica pele (e o traço colado nela): gola e camisa do busto saem
    hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    pel = ((hsv[..., 0] * 360 / 256 > 5) & (hsv[..., 0] * 360 / 256 < 45) & (hsv[..., 1] > 38) & (hsv[..., 1] < 184) & (hsv[..., 2] > 97))
    pel = cv2.dilate(pel.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    vert = np.where((yy > y0 + 0.004 * H_) & ~pel, 0, vert)
    horiz = np.where(yy > y0, np.clip(1 - (np.abs(xx - cx) - meia) / 6.0, 0, 1), 1)
    a[..., 3] = (a[..., 3] * vert * horiz).astype(np.uint8)
    if len(_CAB) > 300: _CAB.clear()
    _CAB[k] = (img, a)
    return a

def desenha(fr, med, juntas, cam, cabeca=None, sombra=None, so=None):
    """Cola as partes no quadro fr (PIL RGB/RGBA). cabeca: (img RGBA, (x,y) do pescoço na img, escala relativa) para trocar
    a cabeça da arte pela do busto (boca/expressão/piscada)."""
    J, mpp = med['J'], med['mpp']
    P = {k: cam.proj(v) for k, v in juntas.items()}
    itens = []
    zt = (P['pelvis'][1] + P['pescoco'][1]) / 2
    caido = {}
    for l in 'ed':
        d_ = np.asarray(juntas['cotovelo_' + l], float) - np.asarray(juntas['ombro_' + l], float)
        caido[l] = d_[1] / (np.linalg.norm(d_) + 1e-9) < -0.85           # braço caído (até ~30°): a manga cobre o corte do tronco
    for n, (a, b) in OSSOS.items():
        if so and n not in so: continue
        za = (P[a][1] + P[b][1]) / 2
        if n == 'cabeca': k_ = za - ORDEM_VIES.get(n, 0)
        elif n.startswith('braco'):
            # o braço sai de DENTRO da manga: fica atrás do tronco, a não ser que o cotovelo venha para a frente do peito
            l = n[-1]; frente = P['ombro_' + l][1] - P['cotovelo_' + l][1]
            k_ = zt + 0.001 if (frente < 0.10 and not caido[l]) else za - ORDEM_VIES.get(n, 0)
        else: k_ = za - ORDEM_VIES.get(n, 0)
        itens.append((k_, n))
    if cabeca is not None and 'gola' in med:                             # o rosto fica SEMPRE por cima da gola (gola atrás)
        kt = next((k_ for k_, n in itens if n == 'tronco'), None)
        if kt is not None: itens = [((min(k_, kt - 0.0005) if n == 'cabeca' else k_), n) for k_, n in itens]
    Mt = None
    fundo_ = np.asarray(fr.convert('RGBA')).astype(np.float32) / 255
    base = np.zeros_like(fundo_)                                       # o boneco é montado numa camada própria (rgb pré-multiplicado)
    for _, n in sorted(itens, reverse=True):
        a, b = OSSOS[n]
        if n.startswith(('coxa', 'canela')) and 'cores' in med and encurtado(med, juntas, cam, n) < ENCURTA[n.split('_')[0]]:
            c = med['cores'][n]; esc_ = math.dist(juntas[a], juntas[b]) / (math.dist(J[a], J[b]) * mpp)
            r = c['raio'] * esc_
            pe = []
            Pc, Nn, tt = _capsula(juntas[a], juntas[b], r * (1.05 if n.startswith('coxa') else 1.0), r * 0.85)
            pe.append((Pc, Nn, tt, _cor_faixa(c)))
            if n.startswith('canela'):                                   # chuteira, deitada no chão
                l = n[-1]; t = np.asarray(juntas[b], float); fw = np.asarray(juntas[b], float) - np.asarray(juntas[a], float)
                fw = np.array([fw[0], 0, fw[2]]); fw = fw / (np.linalg.norm(fw) + 1e-6) if np.linalg.norm(fw) > 0.02 else None
                if fw is not None:
                    Pc, Nn, tt = _capsula(t - fw * 0.03, t + fw * 0.16 * esc_, r * 1.1, r * 0.95)
                    pe.append((Pc, Nn, tt, lambda t_, cc=med['cores']['pe_' + l]: cc))
            lw_ = max(2, int(round(cam.foc / ((cam.proj(juntas[a])[1] + cam.proj(juntas[b])[1]) / 2) * 0.012)))
            _volume(base, cam, pe, lw_)
            continue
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
        if n == 'tronco':
            if cabeca is not None:                                       # cor tirada logo acima da gola do busto (mesmo tom da emenda)
                gb_ = gola_busto(cabeca[0], cabeca[1]); img = tronco_com_pescoco(med, cor_pescoco(cabeca[0], (cabeca[1][0], gb_ - 14)))
            cl_ = med.get('cont_lado', {})
            if any(not caido[l] for l in cl_):
                img = img.copy()
                for l in cl_:
                    if not caido[l]: mm = cl_[l][..., 3] > 0; img[mm] = cl_[l][mm]
        if n == 'cabeca' and cabeca is not None:
            img, nk, k = cabeca
            gb = gola_busto(img, nk)
            # a gola do busto encaixa na gola do corpo (não o ponto mais fino do pescoço): pescoço com o comprimento certo, uma peça só
            Ap = np.array((nk[0], gb - (med['yg'] - J['pescoco'][1]) / k), float) if 'yg' in med else np.array(nk, float)
            meia_ = (med['gola']['a'] + med['gola']['w'] * 0.6) if 'gola' in med else med.get('lp', 0)
            img = so_cabeca_e_pescoco(img, nk, meia_ / k if meia_ else None, fundo_y=gb + (med['gola']['yv'] - med['gola']['yg']) / k if 'gola' in med else gb)
            M = T(*A2) @ Rm(ang_v2 - ang_v) @ S(across * k, across * k) @ T(-Ap[0], -Ap[1])
            if Mt is not None and 'gola' in med:
                # o pescoço (abaixo do ponto mais fino) só aparece dentro da abertura da gola; queixo e barba ficam livres
                den, fo = curvas_gola(med['gola'], med.get('forma_gola', FORMA_GOLA))
                yt = med['gola']['yg'] - 2000
                pol = np.array([(fo[0][0], yt), fo[0], *den, fo[-1], (fo[-1][0], yt)], float)
                q = (np.linalg.inv(M) @ Mt @ np.c_[pol, np.ones(len(pol))].T).T[:, :2]
                img = np.array(img); hb, wb = img.shape[:2]; S4 = 4
                mk = np.zeros((hb * S4, wb * S4), np.uint8)
                cv2.fillPoly(mk, [np.round(q * S4).astype(np.int32)], 255, cv2.LINE_AA)
                mk = cv2.resize(mk, (wb, hb), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
                livre = (np.arange(hb)[:, None] < nk[1]).astype(np.float32)
                img[..., 3] = (img[..., 3] * np.maximum(mk, livre)).astype(np.uint8)
        elif n == 'cabeca':
            M = T(*A2) @ Rm(ang_v2 - ang_v) @ S(across, across) @ T(-A[0], -A[1])
        else:
            M = T(*A2) @ Rm(ang_v2) @ S(along, across) @ Rm(-ang_v) @ T(-A[0], -A[1])
        h, w = base.shape[:2]
        src = img if isinstance(img, np.ndarray) else np.asarray(img)
        esc_tela = abs(np.linalg.det(M[:2, :2])) ** 0.5
        if esc_tela > 1.15:                                                  # ampliado na tela: usa a versão nítida 3x (sem borrão)
            src = nitida(src); M = M @ np.diag([1 / 3, 1 / 3, 1.0])
        if n == 'tronco': Mt = M.copy() if esc_tela <= 1.15 else M @ np.diag([3.0, 3.0, 1.0])
        warp = cv2.warpAffine(src, M[:2], (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        wa = warp[..., 3:4].astype(np.float32) / 255
        base[..., :3] = base[..., :3] * (1 - wa) + warp[..., :3].astype(np.float32) / 255 * wa
        base[..., 3:4] = base[..., 3:4] + wa * (1 - base[..., 3:4])
    A = base[..., 3:4]
    if A.max() > 0:
        # contraste do desenho: cor um pouco mais firme (tons médios separados, saturação leve)
        c = np.where(A > 1e-3, base[..., :3] / np.maximum(A, 1e-3), 0)
        c = np.clip((c - 0.5) * CONTRASTE + 0.5, 0, 1)
        g = c.mean(2, keepdims=True); c = np.clip(g + (c - g) * SATURA, 0, 1)
        base[..., :3] = c * A
        # contorno de desenho igual em volta da silhueta inteira (mesma grossura em todo o boneco)
        zc = cam.proj(np.asarray(juntas['pescoco'], float))[1]
        cab_px = cam.foc / max(zc, 1e-3) * 0.23                           # largura da cabeça na tela
        t = float(np.clip(cab_px * CONTORNO_FRAC, 1.0, 3.0))
        r_ = int(math.ceil(t)); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1, 2 * r_ + 1))
        dil = cv2.dilate(A[..., 0], ker)
        if t < r_: dil = A[..., 0] + (dil - A[..., 0]) * 1.0
        dil = cv2.GaussianBlur(dil, (0, 0), 0.6)[..., None]
        K = np.array(CONTORNO, np.float32) / 255
        base[..., :3] = base[..., :3] + K * dil * (1 - A)
        base[..., 3:4] = A + dil * (1 - A)
    A = base[..., 3:4]
    a0 = fundo_[..., 3:4]; a1 = A + a0 * (1 - A)                       # 'sobre' em alfa (serve para quadro opaco e para camada transparente)
    fundo_[..., :3] = np.where(a1 > 1e-4, (fundo_[..., :3] * a0 * (1 - A) + base[..., :3]) / np.maximum(a1, 1e-4), 0)
    fundo_[..., 3:4] = a1
    out = Image.fromarray((np.clip(fundo_, 0, 1) * 255).astype(np.uint8), 'RGBA')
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
            pele_i = pele & (h > 8) & (h < 34) if i == 0 else pele             # forro listrado da gola não passa por pele
            m = faixa & op & ~pele_i & ~(med['v_pele'] if i == 0 else False)     # vão do decote fica como está (vira pescoço depois)
            if i == 0:
                m &= (X > J['ombro_e'][0] - 0.2 * W) & (X < J['ombro_d'][0] + 0.2 * W)
                # miolo do peito (escudo, número, patrocínio): tudo vira camisa, até o traço do desenho do escudo
                miolo = (a[..., 3] > 200) & (X > J['ombro_e'][0] + 0.06 * W) & (X < J['ombro_d'][0] - 0.06 * W) & \
                        (Y > pesc + 0.075 * Ht) & (Y < pel - 0.03 * Ht)
                m |= miolo
            mf = m.astype(np.float32)
            v = np.where(m, cv2.medianBlur((v * 255).astype(np.uint8), 7) / 255, v)
            vb = cv2.GaussianBlur(v * mf, (0, 0), 9) / np.maximum(cv2.GaussianBlur(mf, (0, 0), 9), 1e-3)
            f = np.clip(vb / np.median(vb[m]), 0.6, 1.06)
            f = np.ones_like(f) * np.where(vb < np.median(vb[m]) * 0.82, 0.9, 1.0)   # cor chapada (estilo Champions); só a dobra funda escurece
            f = f[..., None]
            rgb = np.where(m[..., None], np.clip(np.array(cor, np.float32) * f, 0, 255), rgb)
            continue
        for g in grupos:
            m = g & faixa & op
            if m.sum() < 20: continue
            f = np.clip(v / np.median(v[m]), 0.55, 1.15)[..., None]
            rgb = np.where(m[..., None], np.clip(np.array(cor, np.float32) * f, 0, 255), rgb)
    a[..., :3] = rgb.astype(np.uint8)
    return Image.fromarray(a)
