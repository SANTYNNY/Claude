"""Luis Enrique (treinador) para o episódio: corpo de suéter em alta resolução com a cabeça da folha de cabeça
e a boca trocada pelas folhas de bocas (biblioteca-champions/treinadores/luis_enrique). Gera figura inteira por boca."""
import os, cv2, numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
L = os.path.join(AQUI, '..', '..', '..', 'biblioteca-champions', 'treinadores', 'luis_enrique')
BOCA_DE = {'B01': 'fechada', 'B02': 'E', 'B03': 'O', 'B04': 'A', 'B05': 'U', 'B06': 'E', 'B07': 'FV', 'B08': 'E',
           'B09': 'MBP', 'B10': 'fechada', 'SORRI': 'sorriso', None: 'fechada'}
def rgba(f): return np.asarray(Image.open(os.path.join(L, f)).convert('RGBA')).astype(np.float32)
def largura(a, y):
    xs = np.where(a[int(y), :, 3] > 128)[0]; return (xs.min(), xs.max()) if len(xs) else (0, 0)
def _base():
    """corpo de suéter ampliado 3× (a cabeça dele já é a do personagem; a folha de bocas casa com ela)."""
    corpo = rgba('vistas_sueter/luis_sueter_frente.png'); k = 3.0
    return cv2.resize(corpo, (int(corpo.shape[1] * k), int(corpo.shape[0] * k)), interpolation=cv2.INTER_CUBIC)
CACHE = {}
def figura(boca=None):
    nome = BOCA_DE.get(boca, 'fechada')
    if nome in CACHE: return CACHE[nome]
    if 'base' not in CACHE: CACHE['base'] = _base()
    big = CACHE['base']; im = big.copy(); ox = oy = 0
    cab = big[:int(big.shape[0] * 0.22)]
    if nome != 'fechada':
        b = rgba(f'bocas/luis_boca_{nome}.png'); f0 = rgba('bocas/luis_boca_fechada.png')
        if 'M' not in CACHE:                                # casa a boca fechada com o rosto: linha dos lábios e largura do queixo
            def labio(img, y0, y1):
                al = img[..., 3] > 128; ys = np.where(al.any(1))[0]
                g = img[..., :3].mean(2); best = (1e9, 0)
                for y in range(int(y0), int(y1)):
                    xs = np.where(al[y])[0]
                    if len(xs) < 10: continue
                    c = (xs[0] + xs[-1]) / 2; w = xs[-1] - xs[0]
                    v = g[y, int(c - w * 0.12):int(c + w * 0.12)].mean()
                    if v < best[0]: best = (v, y)
                y = best[1]; xs = np.where(al[y])[0]
                return y, (xs[0] + xs[-1]) / 2, xs[-1] - xs[0]
            al = big[..., 3] > 128; ys = np.where(al.any(1))[0]; topo = ys[0]
            branco = (big[..., :3].min(2) > 215) & al; col = topo + 300 + np.argmax(branco[topo + 300:].sum(1) > 60)   # colarinho branco
            hc = col - topo                                  # topo da cabeça até o colarinho
            yA, xA, wA = labio(big, topo + hc * 0.62, topo + hc * 0.8)
            yB, xB, wB = labio(f0, f0.shape[0] * 0.3, f0.shape[0] * 0.6)
            sc = wA / wB
            CACHE['M'] = (sc, (int(round(xA - xB * sc)), int(round(yA - yB * sc))))
        s, (px, py) = CACHE['M']
        bb = cv2.resize(b, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        # só a região da boca: elipse em volta da boca (40% inferior do recorte, centro), borda macia
        hh, ww = bb.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww]
        m = (((xx - ww * 0.5) / (ww * 0.24)) ** 2 + ((yy - hh * 0.47) / (hh * 0.2)) ** 2)
        m = np.clip((1.25 - m) / 0.35, 0, 1) * (bb[..., 3] / 255)
        X, Y = ox + px, oy + py
        reg = im[Y:Y + hh, X:X + ww]; mm = m[:reg.shape[0], :reg.shape[1], None]
        # acerta o tom de pele da boca nova com o rosto
        pele = (mm[..., 0] > 0.05) & (mm[..., 0] < 0.4)
        if pele.sum() > 50: bb[..., :3] += (reg[..., :3][pele].mean(0) - bb[:reg.shape[0], :reg.shape[1], :3][pele].mean(0)) * 0.8
        reg[..., :3] = bb[:reg.shape[0], :reg.shape[1], :3] * mm + reg[..., :3] * (1 - mm)
    out = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); bb_ = out.getchannel('A').getbbox(); out = out.crop(bb_)
    CACHE[nome] = out; return out
if __name__ == '__main__':
    ims = [figura(b) for b in ('B01', 'B04', 'B03', 'B05', 'SORRI')]
    print(CACHE['M'], ims[0].size)
    H = 900; ims = [i.resize((int(i.width * H / i.height), H)) for i in ims]
    s = Image.new('RGB', (sum(i.width for i in ims), H), (0, 140, 0)); x = 0
    for i in ims: s.paste(i, (x, 0), i); x += i.width
    s.save('/tmp/claude-0/s/494731799979/scratchpad/luis_fig.jpg')
    f = figura('B04'); w = f.width; f.crop((0, 0, w, int(w * 0.9))).save('/tmp/claude-0/s/494731799979/scratchpad/luis_rosto.png')
