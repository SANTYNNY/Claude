import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage
IMG='/tmp/claude-0/-home-user-Claude/925f665b-798f-5f9b-906b-30e326a99e89/images/'
SEM_BURACO = True
def recorta(src, box, bordas='tlrb', apaga=None):
    im = src.crop(box).convert('RGB'); a = np.array(im)
    branco = a.min(axis=2) > 226
    lab, n = ndimage.label(branco)
    ids = set()
    h, w = branco.shape
    if 't' in bordas: ids |= set(lab[0, :])
    if 'b' in bordas: ids |= set(lab[-1, :])
    if 'l' in bordas: ids |= set(lab[:, 0])
    if 'r' in bordas: ids |= set(lab[:, -1])
    ids.discard(0)
    fora = np.isin(lab, list(ids))
    # buracos grandes de fundo presos entre braços/pernas
    for i in range(1, n + 1):
        if i in ids: continue
        m = lab == i
        if m.sum() > 900 and SEM_BURACO is False: fora |= m
    alpha = Image.fromarray(np.where(fora, 0, 255).astype(np.uint8))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    out = im.convert('RGBA'); out.putalpha(alpha)
    if apaga:
        d = ImageDraw.Draw(out); x, y, r = apaga; d.ellipse((x - box[0] - r, y - box[1] - r, x - box[0] + r, y - box[1] + r), fill=(0, 0, 0, 0))
    bb = out.getbbox(); return out.crop(bb)
P = Image.open(IMG + '3.jpg'); F = Image.open(IMG + '4.jpg')
poses = {'frente': (150, 30, 380, 585), 'correndo': (105, 640, 470, 1040), 'chute': (580, 640, 960, 1040),
         'comemora': (1070, 640, 1410, 1040), 'caido': (1515, 820, 1960, 1020)}
for k, b in poses.items():
    recorta(P, b, apaga=(742, 997, 40) if k == 'chute' else None).save(f'a_{k}.png')
cols = [62, 380, 698, 1016, 1334, 1652]
nomes = [['neutro', 'sorriso', 'convencido', 'grito', 'susto', 'dor'], ['bM', 'bE', 'bA', 'bO', 'bS', 'bL']]
for r, y0 in enumerate([60, 590]):
    for c, x0 in enumerate(cols):
        im = recorta(F, (x0 - 8, y0, x0 + 292, y0 + 440 - (0)), bordas='tlr')
        im.save(f'f_{nomes[r][c]}.png')
print('ok')
