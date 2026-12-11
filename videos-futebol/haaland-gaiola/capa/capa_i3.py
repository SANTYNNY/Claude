# Variação I3 de "O FIM DO CITY?": Haaland com roupa do City (recorte F01) à direita, texto e tarja à esquerda
import sys
exec(open('capa_ghij.py').read().split('# ---------- G')[0])
yy, xx = np.mgrid[0:H, 0:W]
gx = np.clip(1 - np.sqrt(((xx - 420) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1)[..., None]
gx2 = np.clip(1 - np.sqrt(((xx - 1000) / 500) ** 2 + ((yy - 330) / 420) ** 2), 0, 1)[..., None]
c = Image.fromarray(np.clip(np.array([14, 6, 8]) + gx * np.array([120, 18, 22]) + gx2 * np.array([70, 20, 20]), 0, 255).astype(np.uint8)).convert('RGBA')
esc = escudo_rachado(560, -12)
cz = esc.convert('LA').convert('RGBA'); cz.putalpha(esc.getchannel('A').point(lambda v: v * 0.22))
c.alpha_composite(cz, (40, 90))
h = recorte('F01.png', 860)
h2, pad = contorno_luz(h, 6, (255, 255, 255), (255, 70, 50))
c.alpha_composite(h2, (W - h2.width + 190, H - h2.height + pad + 150))
c = vinheta(c, 0.55)
t1 = texto('O FIM', 230, (255, 255, 255), comp=0.8, contorno=0)
c.alpha_composite(t1, (60, 110))
f = ImageFont.truetype(INTER, 140); txt = 'DO CITY?'; b = f.getbbox(txt)
tj = Image.new('RGBA', (b[2] - b[0] + 70, b[3] - b[1] + 50), (228, 22, 32, 255))
ImageDraw.Draw(tj).text((35 - b[0], 25 - b[1]), txt, font=f, fill=(255, 255, 255))
tj = tj.resize((int(tj.width * 0.8), tj.height), Image.LANCZOS).rotate(3, Image.BICUBIC, expand=True)
sombra_em(c, tj, 50, 110 + t1.height - 10, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_I3.png')
