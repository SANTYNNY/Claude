"""Texturas da sala 3D do Neymar (../sala3d/tex/): tela do videogame, GAME OVER, mar à noite pela janela, retrato."""
import os, random
from PIL import Image, ImageDraw, ImageFilter
import cenarios as C

OUT = os.path.join(os.path.dirname(__file__), '..', 'sala3d', 'tex'); os.makedirs(OUT, exist_ok=True)

def jogo():
    """Tela do videogame de futebol: campo visto de cima, jogadores e placar."""
    W, H = 1600, 900; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for i in range(12):
        d.rectangle([0, i * H / 12, W, (i + 1) * H / 12], fill=(46, 140, 64) if i % 2 else (56, 156, 74))
    b = (60, 60, W - 60, H - 60); w = 6; br = (235, 245, 235)
    d.rectangle(b, outline=br, width=w); d.line([(W / 2, 60), (W / 2, H - 60)], fill=br, width=w)
    d.ellipse([W / 2 - 110, H / 2 - 110, W / 2 + 110, H / 2 + 110], outline=br, width=w)
    for x0, s in ((60, 1), (W - 60, -1)):
        a_, b_ = sorted([x0, x0 + s * 220]); d.rectangle([a_, H / 2 - 200, b_, H / 2 + 200], outline=br, width=w)
        a_, b_ = sorted([x0, x0 + s * 80]); d.rectangle([a_, H / 2 - 90, b_, H / 2 + 90], outline=br, width=w)
    random.seed(3)
    for k in range(11):
        for time, cor in ((0, (170, 30, 60)), (1, (30, 50, 140))):
            x = random.uniform(200, W - 200); y = random.uniform(140, H - 140)
            d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=cor, outline=(255, 255, 255), width=4)
    d.ellipse([W * 0.62 - 10, H * 0.4 - 10, W * 0.62 + 10, H * 0.4 + 10], fill=(255, 255, 255))
    d.rounded_rectangle([40, 24, 520, 104], 14, fill=(14, 14, 20))
    f = C.ImageFont.truetype(C.FX, 44)
    d.text((280, 64), 'NEY  0 - 4  LEO', font=f, fill=(255, 255, 255), anchor='mm')
    d.rounded_rectangle([540, 24, 700, 104], 14, fill=(255, 200, 40)); d.text((620, 64), "87'", font=f, fill=(20, 20, 20), anchor='mm')
    im.save(os.path.join(OUT, 'jogo.png'))

def gameover():
    im = C.tv_gameover()
    im.crop((230, 140, 1690, 940)).resize((1600, 900)).save(os.path.join(OUT, 'gameover.png'))

def mar():
    """Vista da janela: céu noturno, lua, orla iluminada e mar com reflexo (vai num plano longe = paralaxe real)."""
    W, H = 4096, 1400; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    hz = 820
    for y in range(hz):
        k = y / hz; d.line([(0, y), (W, y)], fill=(int(14 + 56 * k), int(18 + 42 * k), int(52 + 70 * k)))
    for y in range(hz, H):
        k = (y - hz) / (H - hz); d.line([(0, y), (W, y)], fill=(int(30 - 18 * k), int(46 - 26 * k), int(92 - 46 * k)))
    random.seed(5)
    for _ in range(420):
        x, y = random.uniform(0, W), random.uniform(0, hz - 140); r = random.choice((1.5, 2, 2.5, 3.5))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 230, 250))
    mx, my = 2700, 260
    gl = Image.new('RGB', (W, H)); ImageDraw.Draw(gl).ellipse([mx - 260, my - 260, mx + 260, my + 260], fill=(90, 90, 110))
    from PIL import ImageChops
    im = ImageChops.add(im, gl.filter(ImageFilter.GaussianBlur(120))); d = ImageDraw.Draw(im)
    d.ellipse([mx - 90, my - 90, mx + 90, my + 90], fill=(252, 246, 220), outline=(58, 40, 30), width=6)
    for x in range(0, W, 70):                                              # orla com prédios e luzes
        hh = random.uniform(30, 150); d.rectangle([x, hz - hh, x + 62, hz], fill=(30, 30, 64))
        for j in range(int(hh // 28)):
            if random.random() < 0.6: d.rectangle([x + 12, hz - hh + 10 + j * 28, x + 24, hz - hh + 20 + j * 28], fill=(255, 214, 130))
            if random.random() < 0.5: d.rectangle([x + 36, hz - hh + 10 + j * 28, x + 48, hz - hh + 20 + j * 28], fill=(255, 214, 130))
    for k in range(26):                                                    # reflexo da lua no mar
        y = hz + 20 + k * 22; w = 150 - k * 3 + random.uniform(-20, 20)
        d.rectangle([mx - w, y, mx + w, y + 7], fill=(205, 205, 225))
    for _ in range(160):
        x, y = random.uniform(0, W), random.uniform(hz + 10, H); w = random.uniform(20, 90)
        d.line([(x, y), (x + w, y)], fill=(70, 90, 140), width=3)
    im.save(os.path.join(OUT, 'mar.png'))

def retrato():
    q = C.png('ney_casual_expr_01'); W, H = 600, 760
    im = Image.new('RGB', (W, H), (236, 206, 110)); d = ImageDraw.Draw(im)
    for r in range(0, 900, 60): d.ellipse([W / 2 - r, H * 0.42 - r, W / 2 + r, H * 0.42 + r], outline=(244, 220, 140), width=18)
    q = q.resize((540, int(540 * q.height / q.width)), Image.LANCZOS); im.paste(q, (30, H - q.height), q)
    d.rectangle([0, H - 110, W, H], fill=(30, 22, 20)); f = C.ImageFont.truetype(C.FB, 60)
    d.text((W / 2, H - 55), 'O CARA DA CAPA', font=f, fill=(240, 200, 90), anchor='mm')
    im.save(os.path.join(OUT, 'retrato.png'))

if __name__ == '__main__':
    jogo(); gameover(); mar(); retrato(); print('ok', os.listdir(OUT))
