# Q1/Q2: com a foto do Musiala no chão sendo amparado pelos colegas
exec(open('capa_p.py').read().split('# ---------- P1')[0])
chao = Image.open(IMG + 'musiala_chao.jpg').convert('RGB')   # 480x640
def circulo_mao(c, cx, cy, rx, ry, cor=(230, 25, 35), larg=9):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay); rng = np.random.default_rng(4)
    t = np.linspace(0.15, 2 * np.pi + 0.5, 90)
    r = 1 + rng.normal(0, 0.015, t.size).cumsum() * 0.3
    pts = [(cx + rx * r[i] * np.cos(t[i]), cy + ry * r[i] * np.sin(t[i])) for i in range(t.size)]
    d.line(pts, fill=cor, width=larg, joint='curve')
    sh = Image.new('RGBA', (W, H)); sh.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda a: a * 0.5))
    c.alpha_composite(sh, (3, 4)); c.alpha_composite(lay)

# ---------- Q1: tela dividida (no chão x rosto preocupado) + caixa preta ----------
esq = chao.crop((0, 120, 480, 660 if chao.height >= 660 else chao.height)).resize((640, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
dir_ = Image.open(IMG + 'musiala_jogo.webp').convert('RGB').crop((450, 110, 850, 560)).resize((640, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
c = Image.new('RGBA', (W, H)); c.paste(esq, (0, 0)); c.paste(dir_, (640, 0))
ImageDraw.Draw(c).rectangle([637, 0, 643, H], fill=(255, 255, 255))
c = vinheta(c, 0.45)
sombra_em(c, bayern(150), W - 185, 25, blur=10, off=(6, 8), op=0.6)
f = ImageFont.truetype(INTER, 64); l1, l2 = 'ISSO PREOCUPA', 'O BAYERN...'
w1 = max(f.getlength(l1), f.getlength(l2))
caixa = Image.new('RGBA', (int(w1) + 70, 172), (10, 10, 10, 235)); dc = ImageDraw.Draw(caixa)
dc.text((caixa.width // 2, 46), l1, font=f, fill=(255, 212, 0), anchor='mm')
dc.text((caixa.width // 2, 122), l2, font=f, fill=(255, 255, 255), anchor='mm')
bw = int(caixa.width * 0.86); caixa = caixa.resize((bw, 172), Image.LANCZOS)
sombra_em(c, caixa, 640 + (640 - bw) // 2, H - 172 - 30, blur=12, off=(0, 8), op=0.6)
c = grao(c, 4); c.convert('RGB').save('capa_Q1.png')

# ---------- Q2: foto no chão à direita, fundo desfocado da própria foto, círculo vermelho, ACABOU? ----------
fundo = chao.resize((W, int(W * chao.height / chao.width)), Image.LANCZOS).crop((0, 300, W, 300 + H)).filter(ImageFilter.GaussianBlur(22))
fundo = ImageEnhance.Brightness(fundo).enhance(0.4)
c = fundo.convert('RGBA')
fr = chao.crop((0, 190, 480, 640)).resize((768, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
fr = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.15)).enhance(1.1)
mk = Image.fromarray(np.tile(np.clip(np.arange(768) / 150, 0, 1)[None, :], (720, 1)).astype(np.float32) * 255).convert('L')
c.paste(fr, (W - 768, 0), mk)
c = vinheta(c, 0.55)
circulo_mao(c, W - 768 + 345, 480, 230, 190)
e = rachar(bayern(230)); c.alpha_composite(e.rotate(-12, Image.BICUBIC, expand=True), (90, 400))
t = texto('ACABOU?', 200, (255, 212, 0), comp=0.8, contorno=12); c.alpha_composite(t, (30, 60))
c = grao(c, 5); c.convert('RGB').save('capa_Q2.png')
s = Image.new('RGB', (W, H * 2)); s.paste(Image.open('capa_Q1.png'), (0, 0)); s.paste(Image.open('capa_Q2.png'), (0, H))
s.resize((W // 2, H)).save('/tmp/claude-0/s/807960410864/scratchpad/q.jpg')
