"""Busto DE COSTAS (nuca) para o plano por trás do sofá: mesmo molde e escala do busto de frente (368×470),
contorno #231819, 2 tons de cel shading. Cores tiradas da própria arte. Saída: ../arte/{quem}_{kit}_costas.png"""
import os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ARTE = os.path.join(os.path.dirname(__file__), '..', 'arte')
K = 3; W, H = 368, 470; CT = (35, 24, 25)

def amostra(img, box):
    a = np.asarray(img.convert('RGBA').crop(box)).reshape(-1, 4); a = a[a[:, 3] > 200][:, :3]
    return tuple(int(v) for v in np.median(a, axis=0))

def escurece(c, f): return tuple(int(v * f) for v in c)

def costas(quem, kit):
    ref = Image.open(os.path.join(ARTE, f'{quem}_{kit}_boca_00.png'))
    pele = amostra(ref, (110, 190, 150, 230))
    camisa = amostra(ref, (300, 440, 340, 465))
    im = Image.new('RGBA', (W * K, H * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda *v: [x * K for x in v]; lw = int(7 * K)
    cx = 184
    # ombros e costas da camisa
    d.rounded_rectangle(s(-30, 378, W + 30, H + 40), radius=120 * K, fill=camisa, outline=CT, width=lw)
    d.rounded_rectangle(s(cx + 40, 392, W + 30, H + 40), radius=110 * K, fill=escurece(camisa, 0.78))   # lado na sombra
    # pescoço + gola
    d.rectangle(s(cx - 60, 290, cx + 60, 410), fill=pele, outline=CT, width=lw)
    d.rectangle(s(cx + 18, 300, cx + 56, 404), fill=escurece(pele, 0.82))
    d.chord(s(cx - 86, 360, cx + 86, 430), 0, 180, fill=escurece(camisa, 0.6) if sum(camisa) > 200 else (70, 70, 74), outline=CT, width=lw)
    d.chord(s(cx - 64, 352, cx + 64, 412), 0, 180, fill=pele)
    # orelhas (atrás da cabeça)
    for lado in (-1, 1):
        ox = cx + lado * 118
        d.ellipse(s(ox - 22, 196, ox + 22, 282), fill=pele, outline=CT, width=lw)
        d.ellipse(s(ox - 10 + lado * 4, 214, ox + 8 + lado * 4, 262), fill=escurece(pele, 0.8))
    # cabeça: pinta numa camada e recorta pela forma da cabeça (nada vaza do contorno)
    cab = s(cx - 124, 28, cx + 124, 346)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).ellipse(cab, fill=255)
    cam = Image.new('RGBA', im.size, (0, 0, 0, 0)); c = ImageDraw.Draw(cam)
    rnd = random.Random(4)
    sombra = Image.new('L', im.size, 0); ImageDraw.Draw(sombra).ellipse(s(cx - 40, 0, cx + 210, 400), fill=255)
    if quem == 'ney':
        for y in range(28, 347):                                                    # degradê: raspado escuro → pele na nuca
            k = max(0.0, (y - 200) / 146)
            cor = tuple(int(a_ * (1 - k) + b_ * k) for a_, b_ in zip((92, 70, 56), escurece(pele, 0.95)))
            c.line(s(0, y, W, y), fill=cor, width=K + 1)
        for _ in range(1400):
            x, y = rnd.uniform(cx - 124, cx + 124), rnd.uniform(120, 300)
            c.point((x * K, y * K), fill=(66, 50, 40))
        loiro, loiro2 = (238, 216, 150), (186, 152, 88)
        pts = [(x, 116 + 9 * np.sin(x * 0.21) + 12 * (1 - abs(x - cx) / 130)) for x in range(cx - 130, cx + 131, 4)]
        c.polygon([(0, 0)] + [(x * K, y * K) for x, y in pts] + [(W * K, 0)], fill=loiro)
        c.line([(x * K, y * K) for x, y in pts], fill=(150, 118, 64), width=int(4 * K), joint='curve')
        for i in range(85):                                                         # cachos
            x = rnd.uniform(cx - 120, cx + 120); y = rnd.uniform(34, 124); r = rnd.uniform(8, 13)
            st = rnd.uniform(0, 360); c.arc(s(x - r, y - r, x + r, y + r), st, st + rnd.uniform(200, 290), fill=loiro2, width=int(3 * K))
        tom_sombra = 0.8
    else:
        cabelo = (106, 68, 44); c.rectangle(s(0, 0, W, H), fill=cabelo)
        for i in range(70):                                                         # mechas curtas saindo do redemoinho
            ang = rnd.uniform(0, 2 * np.pi); r0 = rnd.uniform(20, 190)
            x0 = cx + np.cos(ang) * r0 * 0.62; y0 = 90 + abs(np.sin(ang)) * r0 * 1.15
            if not (((x0 - cx) / 118) ** 2 + ((y0 - 187) / 155) ** 2 < 1): continue
            L = rnd.uniform(18, 34); x1 = x0 + np.cos(ang) * L * 0.6; y1 = y0 + abs(np.sin(ang)) * L + 8
            c.line(s(x0, y0, x1, y1), fill=(78, 48, 30), width=int(3 * K))
        c.ellipse(s(cx - 8, 82, cx + 8, 98), outline=(78, 48, 30), width=int(3 * K))
        for x in range(cx - 80, cx + 81, 20):                                       # nuca em pontas mostrando a pele
            c.polygon(s(x, 346, x + 10, 316, x + 20, 346), fill=escurece(pele, 0.95))
        tom_sombra = 0.78
    sb = Image.eval(cam.convert('RGB'), lambda v: int(v * tom_sombra))
    cam.paste(sb, (0, 0), sombra)
    im.paste(cam, (0, 0), mask)
    d.ellipse(cab, outline=CT, width=lw)
    out = im.resize((W, H), Image.LANCZOS)
    out.save(os.path.join(ARTE, f'{quem}_{kit}_costas.png')); return out

if __name__ == '__main__':
    prov = Image.new('RGB', (W * 2, H), (40, 60, 40))
    for i, q in enumerate(('ney', 'messi')):
        c = costas(q, 'casual'); prov.paste(c, (i * W, 0), c)
    prov.save('/tmp/claude-0/s/494731799979/scratchpad/costas.jpg')
