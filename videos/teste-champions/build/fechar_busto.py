"""Bustos cortados na base: o branco da camisa encosta no fundo e some no recorte.
Fecha a base com uma linha e torna opaco tudo que não está ligado à borda de cima/lados."""
import sys, cv2, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    im = np.array(Image.open(p)); a = im[..., 3]
    h, w = a.shape
    m = (a > 0).astype(np.uint8)
    m[h - 2:, :] = 1                                   # fecha a base
    n, lab = cv2.connectedComponents((1 - m).astype(np.uint8), connectivity=4)
    borda = set(lab[0, :]) | set(lab[:, 0]) | set(lab[:, -1])
    fora = np.isin(lab, [b for b in borda if b != 0]) & (m == 0)
    im[..., 3] = np.where(fora, 0, np.where(a > 0, a, 255)).astype(np.uint8)
    Image.fromarray(im).save(p)
