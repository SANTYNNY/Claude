"""Remove o fundo branco (só o que está ligado à borda) e separa cada figura em PNG com transparência."""
import sys, cv2, numpy as np
from PIL import Image
def recorta(path, prefixo, min_area=20000):
    im = cv2.imread(path); h, w = im.shape[:2]
    claro = (im.min(axis=2) > 215).astype(np.uint8)
    n, lab = cv2.connectedComponents(claro, connectivity=4)
    borda = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    fundo = np.isin(lab, [b for b in borda if claro[lab == b].size and b != -1]) & (claro == 1)
    alpha = np.where(fundo, 0, 255).astype(np.uint8)
    # bordas suaves: meio-tom no pixel de contorno com o fundo
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    alpha[fundo & (cv2.dilate((~fundo).astype(np.uint8), np.ones((3, 3))) == 0)] = 0
    m = (alpha > 0).astype(np.uint8)
    k, lab2, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    figs = sorted([i for i in range(1, k) if st[i, cv2.CC_STAT_AREA] > min_area], key=lambda i: (st[i, 1] // 400, st[i, 0]))
    rgba = np.dstack([cv2.cvtColor(im, cv2.COLOR_BGR2RGB), alpha])
    for j, i in enumerate(figs):
        x, y, ww, hh, _ = st[i]
        sub = rgba[y:y + hh, x:x + ww].copy()
        sub[..., 3] = np.where(lab2[y:y + hh, x:x + ww] == i, sub[..., 3], 0)
        Image.fromarray(sub).save(f'{prefixo}_{j:02d}.png')
        print(prefixo, j, (x, y, ww, hh))
recorta(sys.argv[1], sys.argv[2])
