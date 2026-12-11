# R1 Muniz (frase minúscula + seta), R2 preto e branco "É GRAVE?", R3 recorte grande + foto rasgada "E AGORA, BAYERN?"
exec(open('capa_q.py').read().split('# ---------- Q1')[0])
def lado(foto_crop, largura, blur_bg=22, bright=0.4):
    fundo = foto_crop.resize((W, int(W * foto_crop.height / foto_crop.width)), Image.LANCZOS)
    fundo = fundo.crop((0, (fundo.height - H) // 2, W, (fundo.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(blur_bg))
    return ImageEnhance.Brightness(fundo).enhance(bright).convert('RGBA')

# ---------- R1: Muniz escuro ----------
cr = chao.crop((0, 150, 480, 640))
c = lado(cr, 0)
fr = cr.resize((int(720 * cr.width / cr.height * 1.0), 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
fr = ImageEnhance.Contrast(fr).enhance(1.1)
mk = Image.fromarray(np.tile(np.minimum(np.clip(np.arange(fr.width) / 120, 0, 1), np.clip((fr.width - np.arange(fr.width)) / 120, 0, 1))[None, :], (720, 1)).astype(np.float32) * 255).convert('L')
x0 = (W - fr.width) // 2 + 60
c.paste(fr, (x0, 0), mk)
a = np.array(c.convert('RGB')).astype(float) * np.array([0.85, 0.9, 1.0]); a *= np.clip(0.5 + yy[..., None] / H, 0, 1)
c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); c = vinheta(c, 0.7)
texto_sombra(c, 'o bayern vai desistir!?', nunito(84), W // 2, 16)
seta_mao(c, [(360, 140), (330, 330), (x0 + 100, 440)], (255, 214, 0))
c = grao(c, 5); c.convert('RGB').save('capa_R1.png')

# ---------- R2: preto e branco, só o círculo e a tarja em vermelho, É GRAVE? ----------
cr = chao.crop((0, 170, 480, 640))
c = lado(cr, 0, 25, 0.35).convert('L').convert('RGBA')
fr = cr.resize((int(720 * cr.width / cr.height), 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
fr = ImageEnhance.Contrast(fr.convert('L').convert('RGB')).enhance(1.25)
mk = Image.fromarray(np.tile(np.clip(np.arange(fr.width) / 140, 0, 1)[None, :], (720, 1)).astype(np.float32) * 255).convert('L')
x0 = W - fr.width; c.paste(fr, (x0, 0), mk)
c = vinheta(c, 0.6)
sx = fr.width / cr.width
circulo_mao(c, int(x0 + 175 * sx), int((400 - 170) * sx + 60), 200, 170)
t = texto('É GRAVE?', 190, (255, 255, 255), comp=0.8, contorno=12); c.alpha_composite(t, (30, 70))
f = ImageFont.truetype(INTER, 64); tx = 'MUSIALA PREOCUPA'; b = f.getbbox(tx)
tj = Image.new('RGBA', (b[2] - b[0] + 50, b[3] - b[1] + 36), (228, 22, 32, 255))
ImageDraw.Draw(tj).text((25 - b[0], 18 - b[1]), tx, font=f, fill=(255, 255, 255))
tj = tj.resize((int(tj.width * 0.82), tj.height), Image.LANCZOS).rotate(2, Image.BICUBIC, expand=True)
sombra_em(c, tj, 40, 70 + t.height - 5, blur=10, off=(8, 10), op=0.6)
c = grao(c, 6); c.convert('RGB').save('capa_R2.png')

# ---------- R3: recorte grande do rosto + foto do chão como papel rasgado ----------
g = np.clip(1 - np.sqrt(((xx - 900) / 650) ** 2 + ((yy - 360) / 480) ** 2), 0, 1) ** 1.2
c = Image.fromarray(np.clip(np.dstack([16 + 120 * g, 8 + 14 * g, 12 + 18 * g]), 0, 255).astype(np.uint8)).convert('RGBA')
card = chao.crop((0, 200, 480, 640)).resize((470, 431), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
cardp = Image.new('RGBA', (card.width + 24, card.height + 24), (245, 243, 236, 255)); cardp.paste(card, (12, 12))
am = np.array(cardp.getchannel('A')); rng = np.random.default_rng(9)
borda = (np.cumsum(rng.normal(0, 2.5, cardp.width)) % 14 + 4).astype(int)
for xi in range(cardp.width): am[cardp.height - borda[xi]:, xi] = 0
cardp.putalpha(Image.fromarray(am))
sombra_em(c, cardp.rotate(-7, Image.BICUBIC, expand=True), 40, 230, blur=14, off=(12, 14), op=0.7)
h = recorte('MU1.png', 980)
h2, pad = contorno_luz(h, 7, (255, 255, 255), (255, 70, 50))
c.alpha_composite(h2, (W - h2.width + 260, -pad + 60))
sombra_em(c, bayern(130), 40, 560, blur=8, off=(5, 6), op=0.6)
c = vinheta(c, 0.55)
t1 = texto('E AGORA,', 120, (255, 255, 255)); t2 = texto('BAYERN?', 120, (255, 212, 0))
c.alpha_composite(t1, (30, 20)); c.alpha_composite(t2, (30 + t1.width - 25, 20))
c = grao(c, 5); c.convert('RGB').save('capa_R3.png')
s = Image.new('RGB', (W, H * 3))
for i, k in enumerate(['R1', 'R2', 'R3']): s.paste(Image.open(f'capa_{k}.png'), (0, H * i))
s.resize((W // 2, H * 3 // 2)).save('/tmp/claude-0/s/807960410864/scratchpad/r.jpg')
