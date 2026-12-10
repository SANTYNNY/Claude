"""Fichas do boneco: juntas e partes de cada personagem + folha de poses (física de tamanho com sofá, cadeira e cama)."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import boneco as B

AQ = os.path.dirname(os.path.abspath(__file__))
ARTE = os.path.join(AQ, '..', 'arte'); ARTE0 = os.path.join(AQ, '..', '..', 'teste-champions', 'arte', 'png')
ELENCO = {'ney': os.path.join(ARTE, 'ney_barca_corpo_00.png'), 'messi': os.path.join(ARTE0, 'messi_corpo_barca_00.png'),
          'tonho': os.path.join(ARTE, 'tonho_barca_corpo_00.png'), 'clovis': os.path.join(ARTE0, 'ccorpo_00.png'),
          'fig1': os.path.join(ARTE, 'fig1_corpo_00.png')}
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 30)
OUT = os.path.join(AQ, '..', 'fichas'); os.makedirs(OUT, exist_ok=True)

def ficha(nome, med):
    W, H = med['W'], med['H']; cores = [(230, 60, 60), (60, 160, 230), (240, 200, 40), (90, 200, 90), (200, 90, 220), (240, 140, 40)]
    lam = Image.new('RGB', (W * 3 + 40, H + 60), (36, 40, 52)); d = ImageDraw.Draw(lam)
    orig = Image.fromarray(np.dstack([med['partes']['tronco'][..., :3] * 0 + 255, (sum(p[..., 3].astype(int) for p in med['partes'].values()) > 0) * 255]).astype(np.uint8))
    base = Image.new('RGBA', (W, H)); 
    for p in med['partes'].values(): base.alpha_composite(Image.fromarray(p))
    lam.paste(base, (0, 50), base)
    for (x, y) in med['J'].values(): d.ellipse([x - 6, y + 50 - 6, x + 6, y + 50 + 6], fill=(255, 60, 60), outline=(0, 0, 0))
    for n, (a, b) in B.OSSOS.items():
        A, Bb = med['J'][a], med['J'][b]; d.line([(A[0], A[1] + 50), (Bb[0], Bb[1] + 50)], fill=(255, 230, 0), width=3)
    # partes explodidas
    x0 = W + 20
    cols = {}
    for i, (n, p) in enumerate(med['partes'].items()):
        m = p[..., 3] > 0; col = cores[i % len(cores)]
        tint = np.zeros((H, W, 4), np.uint8); tint[m] = (*col, 170)
        cols[n] = Image.fromarray(tint)
    viz = Image.new('RGBA', (W, H));
    for n in ['coxa_e', 'coxa_d', 'canela_e', 'canela_d', 'tronco', 'braco_e', 'braco_d', 'antebraco_e', 'antebraco_d', 'cabeca']: viz.alpha_composite(cols[n])
    lam.paste(viz, (x0, 50), viz)
    d.text((10, 8), f'{nome.upper()} — juntas e ossos', font=F, fill=(255, 255, 255)); d.text((x0, 8), 'partes recortadas', font=F, fill=(255, 255, 255))
    return lam

def cena_poses(nome, med):
    """Folha de poses num cenário simples com móveis em escala real (sofá 0,46 m de assento, cama 0,5 m)."""
    cam = B.Camera((0, 1.05, 3.4), (0, 0.92, 0), 38)
    W, H = 1920, 1080
    def chao():
        im = Image.new('RGB', (W, H), (226, 214, 196)); d = ImageDraw.Draw(im)
        hz = cam.proj((0, 0, -30))[0][1]; d.rectangle([0, hz, W, H], fill=(150, 112, 84))
        return im, d
    poses = [('em_pe', 'em pé', None), ('sentado', 'sentado (sofá)', 'sofa'), ('sentado_pensativo', 'pensativo', 'sofa'),
             ('bracos_cruzados', 'braços cruzados', None), ('maos_na_cabeca', 'mãos na cabeça', None), ('apontando', 'apontando', None),
             ('comemorando', 'comemorando', None), ('deitado_relax', 'deitado (cama)', 'cama')]
    tiles = []
    for pn, rot, movel in poses:
        im, d = chao()
        def caixa(x0, x1, y0, y1, z0, z1, cor):
            pts = lambda ps: [tuple(cam.proj(p)[0]) for p in ps]
            d.polygon(pts([(x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)]), fill=cor, outline=(58, 40, 30))
            d.polygon(pts([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)]), fill=tuple(min(255, c + 25) for c in cor), outline=(58, 40, 30))
        if movel == 'sofa':
            caixa(-1.0, 1.0, 0, 0.95, -0.55, -0.3, (210, 200, 186)); caixa(-1.0, 1.0, 0, 0.46, -0.3, 0.12, (230, 222, 208))
        if movel == 'cama':
            caixa(-1.3, 1.3, 0, 0.5, -0.6, 0.5, (240, 240, 250)); caixa(-1.4, -1.3, 0, 1.0, -0.6, 0.5, (120, 84, 60))
        p = B.POSES[pn]
        if movel == 'sofa':
            hp = B.altura_pelvis_sentado(med, pn); juntas = B.esqueleto(med, p, raiz=(0, hp, -0.2))
        elif movel == 'cama':
            juntas = B.esqueleto(med, p, raiz=(0.1, 0.62, 0.0), roll=90)
        else:
            hp = B.altura_pelvis_sentado(med, pn); juntas = B.esqueleto(med, p, raiz=(0, hp, 0))
        B.contato(im, juntas, cam, ('tornozelo_e', 'tornozelo_d') if movel != 'cama' else (), forca=120)
        im = B.desenha(im, med, juntas, cam)
        d = ImageDraw.Draw(im); d.text((40, 30), rot, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 64), fill=(40, 30, 30))
        tiles.append(im.resize((640, 360)))
    folha = Image.new('RGB', (640 * 4, 360 * 2))
    for i, t in enumerate(tiles): folha.paste(t, ((i % 4) * 640, (i // 4) * 360))
    return folha

if __name__ == '__main__':
    for nome in (sys.argv[1:] or ELENCO):
        med = B.medir(Image.open(ELENCO[nome]))
        print(nome, {k: tuple(round(v) for v in p) for k, p in med['J'].items()})
        ficha(nome, med).save(os.path.join(OUT, f'{nome}_juntas.jpg'), quality=88)
        cena_poses(nome, med).save(os.path.join(OUT, f'{nome}_poses.jpg'), quality=88)
