"""Veste um personagem (arte recortada com uniforme base grená/branco) com o uniforme de um clube.
# EXPERIMENTAL: a repintura automática ainda borra braços tatuados e o escudo. Para vídeo, prefira gerar o uniforme por IA (biblioteca-champions/prompts-uniformes.md).
Separa as peças (camisa, gola/punho, escudo, calção, filete, meião, faixa do meião) e pinta cada uma,
mantendo contorno, vincos e sombras do desenho original.
Uso: python3 uniformes.py entrada.png saida.png <clube>      (lista: python3 uniformes.py --lista)
Catálogo: biblioteca-champions/uniformes.json"""
import json, os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO = os.path.join(AQUI, '..', '..', '..', 'biblioteca-champions', 'uniformes.json')
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def hx(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32)

def pecas(rgba):
    rgb = rgba[..., :3]; a = rgba[..., 3] > 128
    H, W = a.shape
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    ys = np.where(a.any(axis=1))[0]; top, bot = ys[0], ys[-1]; alt = bot - top
    yy = np.arange(H)[:, None] * np.ones((1, W))
    grena = a & ((h >= 165) | (h <= 6)) & (s > 70) & (v > 40) & (v < 215) & (yy > top + 0.24 * alt)
    branco = a & (s < 45) & (v > 185)
    creme = a & (h >= 12) & (h <= 32) & (s > 35) & (s < 170) & (v > 150)
    amarelo = a & (h >= 15) & (h <= 35) & (s > 120) & (v > 150)
    # camisa: maior região grená na metade de cima
    n, lab, st, cen = cv2.connectedComponentsWithStats(grena.astype(np.uint8), connectivity=8)
    ids = [i for i in range(1, n) if cen[i][1] < top + 0.55 * alt]
    camisa = np.isin(lab, sorted(ids, key=lambda i: -st[i, cv2.CC_STAT_AREA])[:3]) if ids else np.zeros_like(a)
    cy = np.where(camisa.any(axis=1))[0]
    c_top, c_bot = (cy[0], cy[-1]) if len(cy) else (top, top + alt // 2)
    cx = np.where(camisa[c_bot - 5:c_bot].any(axis=0))[0]
    x0, x1 = (cx[0], cx[-1]) if len(cx) else (0, W)
    # meião: grená abaixo de 70% da altura
    meiao = grena & (yy > top + 0.70 * alt)
    my = np.where(meiao.any(axis=1))[0]; m_top = my[0] if len(my) else top + int(0.8 * alt)
    faixa_meiao = branco & (yy > m_top - 3) & (yy < top + 0.9 * alt)
    # calção: branco entre a barra da camisa e o meião, dentro da largura do tronco
    xx = np.arange(W)[None, :] * np.ones((H, 1))
    zona_calcao = (yy > c_bot - 25) & (yy < m_top - 0.05 * alt) & (xx > x0 - 30) & (xx < x1 + 30)
    calcao = branco & zona_calcao
    filete = grena & zona_calcao & ~camisa
    zona_camisa = (yy >= c_top - 5) & (yy <= c_bot + 5)
    gola = creme & zona_camisa & ~amarelo
    escudo = amarelo & zona_camisa & (yy < c_top + 0.45 * (c_bot - c_top))
    return dict(camisa=camisa, gola=gola, escudo=escudo, calcao=calcao, filete=filete, meiao=meiao,
                faixa_meiao=faixa_meiao), (c_top, c_bot, x0, x1)

def pinta(out, v, mask, cor_ou_padrao, ref_v, caixa=None):
    if not mask.any(): return
    fator = (v / max(ref_v, 1))[..., None]
    if isinstance(cor_ou_padrao, str):
        out[mask] = np.clip(hx(cor_ou_padrao) * fator, 0, 255)[mask]
        return
    p = cor_ou_padrao; cores = [hx(c) for c in p['cores']]
    H, W = mask.shape
    c_top, c_bot, x0, x1 = caixa
    yy, xx = np.mgrid[0:H, 0:W]
    if p['tipo'] == 'listras':            # verticais
        larg = (x1 - x0) / p['n']
        idx = (np.floor((xx - x0) / larg).astype(int)) % len(cores)
    elif p['tipo'] == 'aros':             # horizontais
        larg = (c_bot - c_top) / p['n']
        idx = (np.floor((yy - c_top) / larg).astype(int)) % len(cores)
    elif p['tipo'] == 'metades':
        idx = (xx > (x0 + x1) / 2).astype(int)
    elif p['tipo'] == 'faixa':            # faixa diagonal
        d = (xx - x0) - (yy - c_top) * (x1 - x0) / (c_bot - c_top)
        idx = (np.abs(d - (x1 - x0) * 0.5) < (x1 - x0) * p.get('largura', 0.16)).astype(int)
    else:
        idx = np.zeros((H, W), int)
    for k, c in enumerate(cores):
        m = mask & (idx == k)
        out[m] = np.clip(c * fator, 0, 255)[m]

def escudo_generico(img, bbox, kit):
    """Escudo simplificado nas cores do clube (não reproduz o escudo oficial)."""
    x0, y0, x1, y1 = bbox
    d = ImageDraw.Draw(img)
    w, h = x1 - x0, y1 - y0
    p = [(x0, y0), (x1, y0), (x1, y0 + h * 0.55), ((x0 + x1) / 2, y1), (x0, y0 + h * 0.55)]
    d.polygon(p, fill=kit['escudo'][0], outline=(40, 28, 24), width=2)
    q = [(x0 + w * .2, y0 + h * .18), (x1 - w * .2, y0 + h * .18), (x1 - w * .2, y0 + h * .52), ((x0 + x1) / 2, y1 - h * .2), (x0 + w * .2, y0 + h * .52)]
    d.polygon(q, fill=kit['escudo'][1])
    if kit.get('sigla'):
        f = ImageFont.truetype(BOLD, max(6, int(h * 0.30)))
        d.text(((x0 + x1) / 2, y0 + h * 0.42), kit['sigla'], fill=kit['escudo'][0], font=f, anchor='mm')

def vestir(ent, sai, clube):
    kit = json.load(open(CATALOGO))['clubes'][clube]
    im = np.array(Image.open(ent).convert('RGBA'))
    rgb = im[..., :3].astype(np.float32)
    v = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2HSV)[..., 2].astype(np.float32)
    P, caixa = pecas(im)
    ref_g = np.median(v[P['camisa']]) if P['camisa'].any() else 120
    ref_b = np.median(v[P['calcao']]) if P['calcao'].any() else 240
    ref_c = np.median(v[P['gola']]) if P['gola'].any() else 220
    out = rgb.copy()
    pinta(out, v, P['camisa'], kit['camisa'], ref_g, caixa)
    pinta(out, v, P['gola'], kit['gola'], ref_c)
    pinta(out, v, P['calcao'], kit['calcao'], ref_b)
    pinta(out, v, P['filete'], kit['filete'], ref_g)
    pinta(out, v, P['meiao'], kit['meiao'], ref_g)
    pinta(out, v, P['faixa_meiao'], kit['faixa_meiao'], ref_b)
    im[..., :3] = out.astype(np.uint8)
    res = Image.fromarray(im)
    ys, xs = np.where(P['escudo'])
    if len(xs) > 30:
        bb = (xs.min() - 2, ys.min() - 2, xs.max() + 2, ys.max() + 2)
        # cobre o escudo base com a cor da camisa e desenha o escudo do catálogo
        base = kit['camisa'] if isinstance(kit['camisa'], str) else kit['camisa']['cores'][0]
        ImageDraw.Draw(res).rectangle(bb, fill=tuple(int(c) for c in hx(base)))
        escudo_generico(res, bb, kit)
    res.save(sai)

if __name__ == '__main__':
    if sys.argv[1] == '--lista':
        for k, c in json.load(open(CATALOGO))['clubes'].items(): print(k, '-', c['nome'])
    else:
        vestir(sys.argv[1], sys.argv[2], sys.argv[3])
