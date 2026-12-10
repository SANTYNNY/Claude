"""Troca a roupa das artes recortadas (bustos e corpos) mantendo traço e sombreado.
Máscara por cor (branco do Neymar, rosa do Messi, grená do Tonho) separada em camisa/calção/meião
pela altura de cada pedaço; número da camisa é coberto (preenche buracos da máscara)."""
import os, glob, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = os.path.join(AQUI, '..', '..', 'teste-champions', 'arte', 'png')
SAI = os.path.join(AQUI, '..', 'arte'); os.makedirs(SAI, exist_ok=True)
GRENA, AZUL, MARINHO = (138, 36, 62), (40, 50, 118), (34, 38, 84)

def hsv(rgb):
    h = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    return h[..., 0] * 360 / 256, h[..., 1] / 255, h[..., 2] / 255

def mascara(im, tipo):
    rgb, a = im[..., :3], im[..., 3]
    h, s, v = hsv(rgb)
    if tipo == 'branco': m = (s < 0.16) & (v > 0.6)
    elif tipo == 'rosa': m = ((h > 285) | (h < 5)) & (s > 0.2) & (v > 0.38)
    elif tipo == 'grena': m = ((h > 320) | (h < 12)) & (s > 0.35) & (v > 0.12) & (v < 0.72)
    return m & (a > 200)

def padrao(shape, kind, x0, x1, ys=None):
    H, W = shape
    xs = np.arange(W)[None, :].repeat(H, 0).astype(np.float32)
    out = np.zeros((H, W, 3), np.float32)
    largura = max(1, x1 - x0); cx = (x0 + x1) / 2
    if kind == 'barca':
        per = largura / 7.5
        k = np.floor((xs - cx) / (per / 2)).astype(int) % 2
        out[:] = np.where(k[..., None] == 0, GRENA, AZUL)
    elif kind == 'psg':
        out[:] = MARINHO
        d = np.abs(xs - cx) / largura
        out[d < 0.13] = (205, 30, 45); out[(d >= 0.13) & (d < 0.16)] = (245, 245, 245)
    else:
        out[:] = kind
    return out

def pinta(im, m, cor_padrao):
    rgb = im[..., :3].astype(np.float32)
    v = rgb.max(axis=2)
    med = np.median(v[m]) if m.any() else 1
    f = np.clip(v / max(med, 1), 0.55, 1.12)[..., None]
    res = np.clip(cor_padrao * f, 0, 255)
    im[..., :3] = np.where(m[..., None], res, rgb).astype(np.uint8)

def vestir(nome_in, nome_out, tipo, kit, y_pescoco, faixas=None):
    """faixas: limites (fração da altura) camisa|calção|meião para corpos; None = busto (só camisa)."""
    im = np.array(Image.open(os.path.join(FONTE, nome_in + '.png')).convert('RGBA'))
    H, W = im.shape[:2]
    m = mascara(im, tipo)
    m[:int(y_pescoco * H)] = False
    lab, n = ndi.label(m)
    partes = {'camisa': np.zeros_like(m), 'calcao': np.zeros_like(m), 'meiao': np.zeros_like(m)}
    for i in range(1, n + 1):
        c = lab == i
        if c.sum() < 25: continue
        cy = np.argwhere(c)[:, 0].mean() / H
        if faixas is None or cy < faixas[0]: partes['camisa'] |= c
        elif cy < faixas[1]: partes['calcao'] |= c
        else: partes['meiao'] |= c
    for p, mm in partes.items():
        if not mm.any(): continue
        if p != 'meiao':
            cheio = ndi.binary_fill_holes(cv2.morphologyEx(mm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(bool))
            buraco = cheio & ~mm
            buraco = ndi.binary_dilation(buraco, iterations=1) & cheio
            # buraco escuro pequeno (número): vira camisa; linhas de dobra finas ficam
            lb, nb = ndi.label(buraco)
            for j in range(1, nb + 1):
                cc = lb == j
                ys, xs = np.nonzero(cc)
                if (ys.max() - ys.min()) > 6 and (xs.max() - xs.min()) > 6: mm |= cc
        xs = np.nonzero(mm.any(axis=0))[0]
        if p == 'camisa':
            cor = padrao(mm.shape, kit['camisa'], xs.min(), xs.max())
            # número ocupa um tom chapado: iguala o brilho
            im2 = im.copy(); im2[mm & (im[..., :3].max(axis=2) < 120), :3] = np.median(im[partes['camisa'] & ~(im[..., :3].max(axis=2) < 120), :3], axis=0) if (partes['camisa']).any() else 200
            im[...] = im2
        else:
            cor = padrao(mm.shape, kit[p], 0, W)
        pinta(im, mm, cor)
    Image.fromarray(im).save(os.path.join(SAI, nome_out + '.png'))

KITS = {
 'barca': {'camisa': 'barca', 'calcao': MARINHO, 'meiao': MARINHO},
 'psg': {'camisa': 'psg', 'calcao': MARINHO, 'meiao': MARINHO},
 'casual_ney': {'camisa': (38, 38, 42)},
 'casual_messi': {'camisa': (118, 158, 204)},
}
if __name__ == '__main__':
    for k in range(10):
        for kit in ('barca', 'casual_ney', 'psg'):
            vestir(f'neymar_bocas_{k:02d}', f'ney_{kit.split("_")[0]}_boca_{k:02d}', 'branco', KITS[kit], 0.74)
        for kit in ('barca', 'casual_messi'):
            vestir(f'messi_bocas_{k:02d}', f'messi_{kit.split("_")[0]}_boca_{k:02d}', 'rosa', KITS[kit], 0.70)
        vestir(f'jcab_{k:02d}', f'tonho_barca_boca_{k:02d}', 'grena', KITS['barca'], 0.75)
    for k in range(6):
        for kit in ('barca', 'casual_ney', 'psg'):
            vestir(f'neymar_expressoes_{k:02d}', f'ney_{kit.split("_")[0]}_expr_{k:02d}', 'branco', KITS[kit], 0.74)
        for kit in ('barca', 'casual_messi'):
            vestir(f'messi_expressoes_{k:02d}', f'messi_{kit.split("_")[0]}_expr_{k:02d}', 'rosa', KITS[kit], 0.70)
    for v in (0, 1):
        for kit in ('barca', 'psg'):
            vestir(f'neymar_corpo_santos_{v:02d}', f'ney_{kit}_corpo_{v:02d}', 'branco', KITS[kit], 0.26, (0.585, 0.80))
        vestir(f'jcorpo_{v:02d}', f'tonho_barca_corpo_{v:02d}', 'grena', KITS['barca'], 0.24, (0.45, 0.64))
    print('ok', len(glob.glob(os.path.join(SAI, '*.png'))))

# ------------------------------------------------------------------ v2: braços para gestos e figurantes
def pele(im, fator, so_pele=True):
    """Muda o tom da pele (mantém traço e tatuagem)."""
    h, s, v = hsv(im[..., :3])
    m = (h > 8) & (h < 45) & (s > 0.18) & (s < 0.7) & (v > 0.45) & (im[..., 3] > 0)
    rgb = im[..., :3].astype(np.float32)
    rgb[m] = np.clip(rgb[m] * np.array(fator, np.float32), 0, 255)
    im[..., :3] = rgb.astype(np.uint8)

def bracos():
    for k, pose in ((4, 'palma'), (5, 'aponta')):
        base = np.array(Image.open(os.path.join(FONTE, f'messi_bracos_{k:02d}.png')).convert('RGBA'))
        for quem, kits in (('messi', ('barca', 'casual')), ('ney', ('barca', 'casual', 'psg'))):
            for kit in kits:
                im = base.copy()
                if quem == 'ney': pele(im, (0.84, 0.72, 0.62))
                m = mascara(im, 'rosa')
                xs = np.nonzero(m.any(axis=0))[0]
                if kit == 'barca': cor = padrao(m.shape, 'barca', xs.min(), xs.min() + (xs.max() - xs.min()) * 1.6)
                elif kit == 'psg': cor = padrao(m.shape, MARINHO, 0, 1)
                else: cor = padrao(m.shape, (38, 38, 42) if quem == 'ney' else (118, 158, 204), 0, 1)
                pinta(im, m, cor)
                Image.fromarray(im).save(os.path.join(SAI, f'{quem}_{kit}_braco_{pose}.png'))

def figurantes():
    """Companheiros de time: o corpo do Tonho com outro cabelo e outra pele."""
    tipos = [('fig1', (40, 30, 26), (0.78, 0.62, 0.50)), ('fig2', (110, 62, 30), (0.95, 0.88, 0.80)),
             ('fig3', (24, 22, 22), (0.62, 0.48, 0.38)), ('fig4', (170, 70, 30), (1.0, 0.95, 0.9))]
    for nome, cab, pel in tipos:
        for v in (0, 1):
            im = np.array(Image.open(os.path.join(SAI, f'tonho_barca_corpo_{v:02d}.png')).convert('RGBA'))
            H = im.shape[0]
            h, s, vv = hsv(im[..., :3])
            topo = np.zeros(h.shape, bool); topo[:int(0.13 * H)] = True
            cabelo = topo & (h > 35) & (h < 70) & (s > 0.12) & (vv > 0.55) & (im[..., 3] > 0)
            f = (vv[cabelo] / max(np.median(vv[cabelo]), 1e-3))[:, None]
            im[cabelo, :3] = np.clip(np.array(cab) * f, 0, 255).astype(np.uint8)
            pele(im, pel)
            Image.fromarray(im).save(os.path.join(SAI, f'{nome}_corpo_{v:02d}.png'))
