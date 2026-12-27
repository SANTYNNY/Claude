#!/usr/bin/env python3
"""Mede o movimento de câmera de um vídeo (04-movimentos, "Câmera que atravessa o cenário").
Uso: python3 medir_camera.py <video.mp4>
Detecta os cortes e, em cada plano, o fluxo óptico médio entre quadros: deslocamento horizontal (pan/travelling),
vertical (grua/tilt) e expansão (push-in > 0, recuo < 0). Imprime um plano por linha e um resumo."""
import sys, cv2, numpy as np
p = sys.argv[1]; cap = cv2.VideoCapture(p); fps = cap.get(cv2.CAP_PROP_FPS) or 30
prev = None; ph = None; i = 0; cortes = [0]; mov = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f, (144, 256)), cv2.COLOR_BGR2GRAY)
    h = cv2.calcHist([cv2.cvtColor(cv2.resize(f, (90, 160)), cv2.COLOR_BGR2HSV)], [0, 1], None, [16, 8], [0, 180, 0, 256]); cv2.normalize(h, h)
    if prev is not None:
        d = cv2.compareHist(ph, h, cv2.HISTCMP_BHATTACHARYYA)
        if d > .3 and i - cortes[-1] > 5: cortes.append(i)
        fl = cv2.calcOpticalFlowFarneback(prev, g, None, .5, 3, 15, 3, 5, 1.2, 0)
        yy, xx = np.mgrid[0:256, 0:144]; rx = (xx - 72) / 72; ry = (yy - 128) / 128
        exp = float(np.mean(fl[..., 0] * rx + fl[..., 1] * ry))
        mov.append((i, float(np.median(fl[..., 0])), float(np.median(fl[..., 1])), exp))
    prev = g; ph = h; i += 1
cortes.append(i); M = np.array(mov)
tipos = []
for a, b in zip(cortes, cortes[1:]):
    s = M[(M[:, 0] > a + 1) & (M[:, 0] < b)]
    if len(s) == 0: continue
    dx, dy, ex = s[:, 1].mean(), s[:, 2].mean(), s[:, 3].mean(); v = (abs(dx) + abs(dy) + abs(ex) * 2)
    t = 'parado/balanço' if v < .25 else max([('travelling/pan ' + ('<-' if dx > 0 else '->'), abs(dx)), ('grua/tilt ' + ('sobe' if dy > 0 else 'desce'), abs(dy)), ('push-in' if ex > 0 else 'recuo', abs(ex) * 2)], key=lambda q: q[1])[0]
    tipos.append(t); print(f'{a/fps:6.2f}s {(b-a)/fps:5.2f}s  dx {dx:+.2f} dy {dy:+.2f} exp {ex:+.3f}  {t}')
from collections import Counter
print('cortes/min', round(len(cortes) / (i / fps) * 60, 1), '| duração média do plano', round(i / fps / max(1, len(cortes) - 1), 2), 's')
print(Counter(tipos).most_common())
