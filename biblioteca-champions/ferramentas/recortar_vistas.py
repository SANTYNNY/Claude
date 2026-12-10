"""Recorta uma folha de 4 vistas (frente, 3/4, lado, costas) em PNGs com fundo transparente.
Uso: python3 recortar_vistas.py <folha.jpg> <pasta_saida> <prefixo>"""
import sys, os, numpy as np, cv2
from PIL import Image
from scipy import ndimage

VISTAS = ['frente', 'tres_quartos', 'lado', 'costas']

def recorta(caminho, saida, prefixo):
    im = np.array(Image.open(caminho).convert('RGB'))
    h, w, _ = im.shape
    # fundo = branco conectado à borda
    claro = (im.min(axis=2) > 232)
    rot, n = ndimage.label(claro)
    borda = set(np.unique(np.concatenate([rot[0], rot[-1], rot[:, 0], rot[:, -1]]))) - {0}
    fundo = np.isin(rot, list(borda))
    obj = ~fundo
    obj = ndimage.binary_opening(obj, iterations=1)
    # cada vista = um desenho conectado (um braço pode invadir a coluna da vista vizinha sem tocar nela)
    lab, n = ndimage.label(ndimage.binary_closing(obj, iterations=2))
    areas = ndimage.sum(obj, lab, range(1, n + 1))
    grandes = [i + 1 for i in np.argsort(-areas)[:4] if areas[i] > obj.sum() * 0.05]
    grandes.sort(key=lambda k: np.where(lab == k)[1].mean())
    caixas = {k: ndimage.find_objects((lab == k).astype(int))[0] for k in grandes}
    dono = np.zeros_like(lab)
    for k in grandes: dono[lab == k] = k
    for k in range(1, n + 1):                      # pedacinhos soltos (brinco, fio de cabelo) vão para a vista mais próxima
        if k in grandes: continue
        ys_, xs_ = np.where(lab == k); cx, cy = xs_.mean(), ys_.mean()
        melhor = min(grandes, key=lambda g: max(0, caixas[g][1].start - cx, cx - caixas[g][1].stop) + max(0, caixas[g][0].start - cy, cy - caixas[g][0].stop))
        dono[lab == k] = melhor
    os.makedirs(saida, exist_ok=True)
    nomes = []; faixas = grandes
    for nome, k in zip(VISTAS, grandes):
        m_all = (dono == k) & obj
        ys, xs = np.where(m_all)
        y0, y1 = max(ys.min() - 6, 0), min(ys.max() + 7, h); x0, x1 = max(xs.min() - 6, 0), min(xs.max() + 7, w)
        rgb = im[y0:y1, x0:x1]
        a = (m_all[y0:y1, x0:x1] * 255).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        arq = os.path.join(saida, f'{prefixo}_{nome}.png')
        Image.fromarray(np.dstack([rgb, a])).save(arq)
        nomes.append(arq)
    return nomes, len(faixas)

if __name__ == '__main__':
    nomes, n = recorta(*sys.argv[1:4])
    print(n, 'vistas:', *nomes, sep='\n ')
