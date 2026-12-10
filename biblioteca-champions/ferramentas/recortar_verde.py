"""Recorta folhas de fundo verde liso (Gemini) em PNGs transparentes, um por figura, na ordem de leitura.
Uso: python3 recortar_verde.py <folha> <pasta_saida> <prefixo> <nome1,nome2,...>"""
import sys, os, cv2, numpy as np
f, out, pre, nomes = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(',')
im = cv2.imread(f); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
fundo = cv2.inRange(hsv, (40, 90, 50), (85, 255, 200)) > 0
fg = (~fundo).astype(np.uint8)
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
H, W = fg.shape; comps = [i for i in range(1, n) if st[i, 4] > H * W * 0.004]
ys = sorted(st[i, 1] for i in comps); lin = H * 0.15
comps.sort(key=lambda i: (round(st[i, 1] / lin), st[i, 0]))
assert len(comps) == len(nomes), f'{len(comps)} figuras, {len(nomes)} nomes'
os.makedirs(out, exist_ok=True)
for i, nome in zip(comps, nomes):
    x, y, w, h = st[i, :4]; m = (lab[y:y+h, x:x+w] == i)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, cnt, -1, 1, -1)
    a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0.7)
    rgba = np.dstack([im[y:y+h, x:x+w], (a * 255).astype(np.uint8)])
    cv2.imwrite(os.path.join(out, f'{pre}_{nome}.png'), rgba)
print(len(comps), 'recortes')
