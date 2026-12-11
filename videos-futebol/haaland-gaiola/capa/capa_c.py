# Variação C: estádio P&B, escudo gigante rachado afundando atrás, seta vermelha para baixo
import sys
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open('capa.py').read().split('# ---------- A')[0])
st = Image.open(IMG + 'F24_real_x_city_2025.jpg').convert('L').convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
st = ImageEnhance.Brightness(st).enhance(0.38)
c = st.convert('RGBA')
# escudo gigante atrás, cinza e rachado, caindo
esc = escudo_rachado(620, 16)
cinza = esc.convert('LA').convert('RGBA'); cinza.putalpha(esc.getchannel('A').point(lambda v: v * 0.85))
c.alpha_composite(cinza, (-60, 230))
# seta vermelha para baixo
d = ImageDraw.Draw(c)
seta = [(425, 300), (515, 300), (515, 500), (580, 500), (470, 640), (360, 500), (425, 500)]
sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).polygon([(x + 10, y + 12) for x, y in seta], fill=(0, 0, 0, 200))
c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
d.polygon(seta, fill=(230, 20, 30), outline=(0, 0, 0), width=8)
h = recorte('F01.png', 780)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 210, 60))
c.alpha_composite(h2, (W - h2.width + 170, H - h2.height + pad + 80))
c = vinheta(c, 0.9)
t1 = texto('E AGORA,', 115, (255, 255, 255)); t2 = texto('HAALAND?', 140, (255, 212, 0))
c.alpha_composite(t1, (30, 24)); c.alpha_composite(t2, (30, 24 + t1.height - 30))
c = grao(c, 7); c.convert('RGB').save('capa_C.png')
