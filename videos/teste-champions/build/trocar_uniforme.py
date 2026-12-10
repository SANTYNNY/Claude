"""Troca a cor do uniforme mantendo contorno, dobras e sombras do desenho.
Uso: python3 trocar_uniforme.py entrada.png saida.png '#RRGGBB' [corte]  (troca o grená; corte = fração da altura onde começa o uniforme)"""
import sys, cv2, numpy as np
from PIL import Image
ent, sai, cor = sys.argv[1], sys.argv[2], sys.argv[3]
im = np.array(Image.open(ent).convert('RGBA'))
rgb = im[..., :3]
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
# grená: matiz vermelho-arroxeado, saturado, médio-escuro
m = (((h >= 165) | (h <= 6)) & (s > 70) & (v > 40) & (v < 215)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
corte = int(float(sys.argv[4]) * m.shape[0]) if len(sys.argv) > 4 else int(0.24 * m.shape[0])
m[:corte] = 0                                              # só do pescoço para baixo (boca e nariz ficam intactos)
alvo = np.array([int(cor[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
ref_v = np.median(v[m == 1]) if m.any() else 128
fator = (v / max(ref_v, 1))[..., None]                       # mantém luz e sombra relativas
nova = np.clip(alvo * fator, 0, 255)
out = rgb.astype(np.float32)
out[m == 1] = nova[m == 1]
im[..., :3] = out.astype(np.uint8)
Image.fromarray(im).save(sai)
print('pixels trocados:', int(m.sum()))
