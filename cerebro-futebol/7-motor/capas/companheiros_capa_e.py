# E1-E2: "o destino de cada um" (formato 'por onde andam'): rostos lado a lado, cada um com o seu destino numa etiqueta
exec(open('capa_c.py').read().split('# ---------- C2')[0])
VERDE, AMARELO, VERM, CINZA, BRANCO = (30, 170, 60), (255, 205, 0), (225, 20, 30), (90, 90, 95), (245, 245, 245)
def etiqueta(s, fundo, cor=(255, 255, 255), alt=62, maxw=230):
    t = texto(s, alt, cor, maxw=maxw - 24); b = Image.new('RGBA', (t.width + 24, t.height - 4), fundo + (255,))
    b.alpha_composite(t, (12, -6)); return b.rotate(4, expand=True, resample=Image.BICUBIC)
def enquadra(n, w, h, cx, cy, fw, frac=0.55, ypos=0.34):
    """Enquadra pelo rosto: cx, cy = centro do rosto (fração), fw = largura do rosto (fração da largura da foto)."""
    src = foto(n); iw, ih = src.size
    cw = fw * iw / frac; ch = cw * h / w
    x0 = cx * iw - cw / 2; y0 = cy * ih - ch * ypos
    # fundo: a própria foto esticada e desfocada, para não sobrar buraco quando o corte passa da borda
    pad = int(max(cw, ch)); big = src.resize((iw + 2 * pad, ih + 2 * pad)).filter(ImageFilter.GaussianBlur(25))
    big = ImageEnhance.Brightness(big).enhance(0.6); big.paste(src, (pad, pad))
    return big.crop((int(x0 + pad), int(y0 + pad), int(x0 + pad + cw), int(y0 + pad + ch))).resize((w, h), Image.LANCZOS)
def painel(n, w, fx, fy, z, pbk=False):
    im = enquadra(n, w, H, fx, fy, z); im = vivo(im, 1.25, 1.12)
    if pbk: im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.0)).enhance(1.2)
    a = np.array(im).astype(float); yy = np.arange(H)[:, None, None]
    a *= np.clip(1.15 - (yy / H) * 0.55, 0.5, 1)           # escurece embaixo para a etiqueta
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def e1(nome, lista):
    c = Image.new('RGBA', (W, H), (0, 0, 0, 255)); x = 0
    for n, w, fx, fy, z, pbk, tag, cor, tcor in lista:
        c.paste(painel(n, w, fx, fy, z, pbk), (x, 0))
        e = etiqueta(tag, cor, tcor, maxw=w - 16); cola(c, e, x + w / 2 - e.width / 2, H - 175)
        x += w
        if x < W: ImageDraw.Draw(c).rectangle([x - 3, 0, x + 3, H], fill=(10, 10, 10))
    final(c, nome)

L = [('F23_alex_sandro_danilo_selecao', 250, 0.60, 0.27, 0.12, False, 'SELEÇÃO', VERDE, BRANCO),
     ('F34_ze_love_hoje', 250, 0.58, 0.45, 0.17, False, 'REALITY', AMARELO, (0, 0, 0)),
     ('F42b_neymar_santos_beijo', 280, 0.44, 0.30, 0.12, False, 'VOLTOU', BRANCO, (0, 0, 0)),
     ('F29_andre_hoje', 250, 0.55, 0.27, 0.10, False, 'PAROU', CINZA, BRANCO),
     ('F38_robinho_entrevista', 250, 0.45, 0.36, 0.17, True, 'PRESO', VERM, BRANCO)]
e1('capa_E1.png', L)

# E2: igual, mas com uma faixa '2011' em cima, o time campeão em cor, e os destinos embaixo
def e2():
    c = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    topo = vivo(cobrir(foto('F01_santos_taca_2011'), W, 300, 0.5, 0.42, 1.0), 1.3, 1.1); c.paste(topo, (0, 0))
    cola(c, etiqueta('2011', AMARELO, (0, 0, 0), alt=80), 24, 18)
    x = 0
    for n, w, fx, fy, z, pbk, tag, cor, tcor in L:
        p = vivo(enquadra(n, w, 420, fx, fy, z, 0.5, 0.40), 1.25, 1.12)
        if pbk: p = ImageEnhance.Contrast(ImageEnhance.Color(p).enhance(0.0)).enhance(1.2)
        c.paste(p, (x, 300))
        e = etiqueta(tag, cor, tcor, alt=56, maxw=w - 20); cola(c, e, x + w / 2 - e.width / 2, H - 110)
        x += w; ImageDraw.Draw(c).rectangle([x - 3, 300, x + 3, H], fill=(10, 10, 10))
    ImageDraw.Draw(c).rectangle([0, 296, W, 306], fill=AMARELO)
    cola(c, etiqueta('HOJE', VERM, BRANCO, alt=70), W - 200, 230)
    final(c, 'capa_E2.png')
e2()
cel = Image.new('RGB', (320 * 2 + 30, 200), (255, 255, 255))
for i, n in enumerate(['E1', 'E2']): cel.paste(Image.open(f'capa_{n}.png').resize((320, 180), Image.LANCZOS), (10 + i * 330, 10))
cel.save('capas_E_celular.png')
