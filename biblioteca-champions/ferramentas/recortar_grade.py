"""Recorta uma folha em grade (expressões 4x2, bocas 5x2...) em PNGs transparentes, na ordem de leitura.
Uso: python3 recortar_grade.py <folha.jpg> <pasta_saida> <prefixo> [nomes separados por vírgula]"""
import sys, os, numpy as np, cv2
from PIL import Image
from scipy import ndimage

def recorta(caminho, saida, prefixo, nomes=None):
    im = np.array(Image.open(caminho).convert('RGB')); h, w, _ = im.shape
    claro = im.min(axis=2) > 232
    rot, _ = ndimage.label(claro)
    borda = set(np.unique(np.concatenate([rot[0], rot[-1], rot[:, 0], rot[:, -1]]))) - {0}
    obj = ndimage.binary_opening(~np.isin(rot, list(borda)), iterations=1)
    lab, n = ndimage.label(ndimage.binary_closing(obj, iterations=6))
    caixas = [s for s in ndimage.find_objects(lab) if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > h * w * 0.01]
    linhas = sorted(caixas, key=lambda s: s[0].start)
    # agrupa por linha (centros verticais próximos) e ordena por x
    grupos = []
    for s in linhas:
        cy = (s[0].start + s[0].stop) / 2
        if grupos and abs(grupos[-1][0] - cy) < h * 0.15: grupos[-1][1].append(s)
        else: grupos.append([cy, [s]])
    ordem = [s for _, g in grupos for s in sorted(g, key=lambda s: s[1].start)]
    os.makedirs(saida, exist_ok=True); out = []
    for i, s in enumerate(ordem):
        y0, y1 = max(s[0].start - 6, 0), min(s[0].stop + 6, h); x0, x1 = max(s[1].start - 6, 0), min(s[1].stop + 6, w)
        a = (obj[y0:y1, x0:x1] * 255).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        nome = nomes[i] if nomes and i < len(nomes) else f'{i:02d}'
        f = os.path.join(saida, f'{prefixo}_{nome}.png')
        Image.fromarray(np.dstack([im[y0:y1, x0:x1], a])).save(f); out.append(f)
    return out

if __name__ == '__main__':
    nomes = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    r = recorta(sys.argv[1], sys.argv[2], sys.argv[3], nomes)
    print(len(r), 'recortes')
