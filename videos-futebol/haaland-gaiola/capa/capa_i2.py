# Variação I2 de "O FIM DO CITY?": rosto à esquerda olhando para o texto, escudo rachado ao fundo, tarja vermelha
import sys
src = open('capa_ghij.py').read().split('# ---------- G')[0]
exec(src)
yy, xx = np.mgrid[0:H, 0:W]
gx = np.clip(1 - np.sqrt(((xx - 900) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1)[..., None]
c = Image.fromarray(np.clip(np.array([14, 6, 8]) + gx * np.array([120, 18, 22]), 0, 255).astype(np.uint8)).convert('RGBA')
esc = escudo_rachado(560, 12)
cz = esc.convert('LA').convert('RGBA'); cz.putalpha(esc.getchannel('A').point(lambda v: v * 0.22))
c.alpha_composite(cz, (690, 90))
rosto = foto('F10_messi_haaland.webp', (1250, 40, 1920, 794), (640, 720)).transpose(Image.FLIP_LEFT_RIGHT)
rosto = ImageEnhance.Contrast(ImageEnhance.Color(rosto).enhance(0.9)).enhance(1.15)
mk = Image.fromarray(np.tile(np.clip((640 - np.arange(640)) / 180, 0, 1)[None, :], (720, 1)).astype(np.float32) * 255).convert('L')
c.paste(rosto, (0, 0), mk)
c = vinheta(c, 0.55)
t1 = texto('O FIM', 230, (255, 255, 255), comp=0.8, contorno=0)
c.alpha_composite(t1, (W - t1.width - 60, 110))
f = ImageFont.truetype(INTER, 140); txt = 'DO CITY?'; b = f.getbbox(txt)
tj = Image.new('RGBA', (b[2] - b[0] + 70, b[3] - b[1] + 50), (228, 22, 32, 255))
ImageDraw.Draw(tj).text((35 - b[0], 25 - b[1]), txt, font=f, fill=(255, 255, 255))
tj = tj.resize((int(tj.width * 0.8), tj.height), Image.LANCZOS).rotate(-3, Image.BICUBIC, expand=True)
sombra_em(c, tj, W - tj.width - 50, 110 + t1.height - 10, blur=12, off=(10, 12), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_I2.png')
Image.open('capa_I2.png').resize((320, 180), Image.LANCZOS).save('/tmp/claude-0/s/807960410864/scratchpad/i2s.png')
