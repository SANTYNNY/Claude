# Capas "MUSIALA TEM PROBLEMA DE SAÚDE E BAYERN PODE TIRAR ELE DO ELENCO" (sem logo)
import sys, os
os.chdir('../haaland-gaiola/capa')
exec(open('capa_ghij.py').read().split('# ---------- G')[0])
os.chdir('../../musiala-capa'); TIPO = '../tipografia/'
IMG = 'imagens/'
def tarja(txt, alt, cor_fundo, cor_txt, ang):
    f = ImageFont.truetype(INTER, alt); b = f.getbbox(txt)
    tj = Image.new('RGBA', (b[2] - b[0] + 70, b[3] - b[1] + 50), cor_fundo + (255,))
    ImageDraw.Draw(tj).text((35 - b[0], 25 - b[1]), txt, font=f, fill=cor_txt)
    return tj.resize((int(tj.width * 0.8), tj.height), Image.LANCZOS).rotate(ang, Image.BICUBIC, expand=True)
yy, xx = np.mgrid[0:H, 0:W]

# ---------- N1: Gustavo, rosto grande à direita, "O QUE / ELE TEM?" ----------
gx = np.clip(1 - np.sqrt(((xx - 400) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1)[..., None]
c = Image.fromarray(np.clip(np.array([10, 10, 16]) + gx * np.array([40, 45, 70]), 0, 255).astype(np.uint8)).convert('RGBA')
h = recorte('MU1.png', 1150)
h2, pad = contorno_luz(h, 6, (255, 255, 255), (255, 255, 255))
c.alpha_composite(h2, (W - h2.width + 260, -pad + 40))
c = vinheta(c, 0.55)
t1 = texto('O QUE', 210, (255, 255, 255), comp=0.8, contorno=0); c.alpha_composite(t1, (60, 120))
tj = tarja('ELE TEM?', 140, (228, 22, 32), (255, 255, 255), 3); sombra_em(c, tj, 50, 120 + t1.height - 10, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_N1.png')

# ---------- N2: Muniz, foto de jogo cheia, frase minúscula + seta amarela ----------
fo = Image.open(IMG + 'musiala_jogo.webp').convert('RGB').resize((W, int(W * 608 / 1080)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
base = Image.new('RGB', (W, H)); base.paste(fo, (0, 0))
a = np.array(base).astype(float); a = np.clip(a * np.array([0.85, 0.9, 1.0]) * 1.05, 0, 255)
a *= np.clip(0.55 + yy[..., None] / H, 0, 1)
c = Image.fromarray(a.astype(np.uint8)).convert('RGBA'); c = vinheta(c, 0.7)
texto_sombra(c, 'o bayern vai desistir!?', nunito(84), W // 2, 16)
seta_mao(c, [(860, 125), (900, 210), (790, 260)], (255, 214, 0))
c = grao(c, 5); c.convert('RGB').save('capa_N2.png')

# ---------- N3: Victorando, fundo vermelho, linha de batimento, "FORA | DO BAYERN?" ----------
g2 = np.clip(1 - np.sqrt(((xx - W / 2) / 700) ** 2 + ((yy - 380) / 480) ** 2), 0, 1) ** 1.3
c = Image.fromarray(np.clip(np.dstack([20 + 190 * g2, 4 + 14 * g2, 8 + 14 * g2]), 0, 255).astype(np.uint8)).convert('RGBA')
ecg = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ecg); yb = 430
pts = [(0, yb)]
for x0 in range(0, W, 320):
    pts += [(x0 + 120, yb), (x0 + 140, yb - 30), (x0 + 160, yb), (x0 + 185, yb), (x0 + 200, yb + 40), (x0 + 220, yb - 190), (x0 + 240, yb + 70), (x0 + 258, yb), (x0 + 320, yb)]
d.line(pts, fill=(255, 255, 255, 255), width=7, joint='curve')
gl = Image.new('RGBA', (W, H), (255, 60, 60, 0)); gl.putalpha(ecg.getchannel('A').filter(ImageFilter.GaussianBlur(12)))
c.alpha_composite(gl); c.alpha_composite(gl); c.alpha_composite(ecg)
h = recorte('MU1.png', 800)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 80, 60))
c.alpha_composite(h2, ((W - h2.width) // 2 + 40, -pad + 175))
c = vinheta(c, 0.7)
t1 = texto('FORA DO', 150, (255, 255, 255)); t2 = texto('BAYERN?', 150, (255, 212, 0))
x0 = (W - t1.width - t2.width + 20) // 2
c.alpha_composite(t1, (x0, 12)); c.alpha_composite(t2, (x0 + t1.width - 20, 12))
c = grao(c, 6); c.convert('RGB').save('capa_N3.png')

s = Image.new('RGB', (W, H * 3))
for i, k in enumerate(['N1', 'N2', 'N3']): s.paste(Image.open(f'capa_{k}.png'), (0, H * i))
s.resize((W // 2, H * 3 // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/n.jpg')
