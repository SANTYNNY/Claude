#!/usr/bin/env python3
"""Recorta o Neymar da ficha (frente, costas, busto triste) com fundo transparente: preenchimento a partir da borda
nos pixels claros e pouco saturados (papel e linhas-guia)."""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).resolve().parent.parent
im = cv2.imread(str(A/'imagens/ficha-neymar.jpg'))
OUT = A/'recortes'; OUT.mkdir(exist_ok=True)
def recorta(nome, x0, y0, x1, y1):
    c = im[y0:y1, x0:x1].copy()
    hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    fundo = ((hsv[..., 2] > 175) & (hsv[..., 1] < 40)).astype(np.uint8)
    h, w = fundo.shape
    n, lab = cv2.connectedComponents(fundo, connectivity=4)
    borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(borda))
    a = (~bg).astype(np.uint8) * 255
    # fecha buracos pequenos dentro do corpo e suaviza a borda
    n2, lab2, st, _ = cv2.connectedComponentsWithStats(a, connectivity=4)
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); a = np.where(lab2 == big, 255, 0).astype(np.uint8)
    a = cv2.erode(a, np.ones((2, 2), np.uint8)); a = cv2.GaussianBlur(a, (3, 3), 0)
    ys, xs = np.where(a > 10); c4 = np.dstack([c, a])[ys.min():ys.max()+1, xs.min():xs.max()+1]
    cv2.imwrite(str(OUT/f'{nome}.png'), c4); print(nome, c4.shape)
recorta('frente', 70, 238, 335, 985)
recorta('costas', 755, 238, 1010, 985)
recorta('busto_triste', 1735, 410, 1920, 650)
