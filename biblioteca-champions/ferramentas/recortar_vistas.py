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
    # colunas por vista: grupos de colunas com conteúdo
    col = obj.sum(axis=0) > 3
    rot1, n1 = ndimage.label(col)
    faixas = [np.where(rot1 == i)[0] for i in range(1, n1 + 1)]
    faixas = [f for f in faixas if len(f) > 40]
    faixas.sort(key=lambda f: f[0])
    os.makedirs(saida, exist_ok=True)
    nomes = []
    for nome, f in zip(VISTAS, faixas):
        x0, x1 = max(f[0] - 6, 0), min(f[-1] + 7, w)
        m = obj[:, x0:x1]
        ys = np.where(m.any(axis=1))[0]
        y0, y1 = max(ys[0] - 6, 0), min(ys[-1] + 7, h)
        rgb = im[y0:y1, x0:x1]
        a = (m[y0:y1] * 255).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        out = np.dstack([rgb, a])
        arq = os.path.join(saida, f'{prefixo}_{nome}.png')
        Image.fromarray(out).save(arq)
        nomes.append(arq)
    return nomes, len(faixas)

if __name__ == '__main__':
    nomes, n = recorta(*sys.argv[1:4])
    print(n, 'vistas:', *nomes, sep='\n ')
