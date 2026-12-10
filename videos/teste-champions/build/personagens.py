"""Personagens originais no molde da biblioteca-champions (02-personagens, 03-expressoes, 04-bocas).
Desenho chapado, contorno quase preto, sem sombra própria. Unidades em altura de cabeça (h)."""
import math
from PIL import Image, ImageDraw, ImageFilter

# ---- volume desenhado (cel shading 2 tons + brilho suave). Continua 2D: nada de modelo 3D.
LUZ = [(-1.0, -0.8)]          # direção de onde vem a luz (tela): de cima à esquerda
VOLUME = [True]
TOM_SOMBRA = (0.70, 0.66, 0.80)  # sombra levemente fria e arroxeada
TOM_LUZ = (255, 246, 226)        # brilho quente


def sombra_de(c):
    return tuple(int(c[i] * TOM_SOMBRA[i]) for i in range(3))


def sombrear(img, q, fill, forca=1.0):
    """Sombra própria: área da forma que sai quando ela é deslocada em direção à luz."""
    if not VOLUME[0] or fill is None or fill in ((255, 255, 255), (35, 24, 20)):
        return
    xs, ys = [a[0] for a in q], [a[1] for a in q]
    x0, y0, x1, y1 = int(min(xs)) - 4, int(min(ys)) - 4, int(max(xs)) + 5, int(max(ys)) + 5
    bw, bh = x1 - x0, y1 - y0
    if bw < 24 or bh < 24:
        return
    lx, ly = LUZ[0]
    n = math.hypot(lx, ly); lx, ly = lx / n, ly / n
    tam = min(bw, bh)
    loc = [(a[0] - x0, a[1] - y0) for a in q]
    m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).polygon(loc, fill=255)
    # 1) sombra de cel (borda dura, levemente suavizada)
    o = 0.30 * tam * forca
    sh = Image.new('L', (bw, bh), 0); ImageDraw.Draw(sh).polygon([(a + lx * o, b + ly * o) for a, b in loc], fill=255)
    sm = Image.composite(Image.new('L', (bw, bh), 0), m, sh).filter(ImageFilter.GaussianBlur(max(1, tam * 0.012)))
    img.paste(sombra_de(fill), (x0, y0), sm)
    # 2) brilho suave do lado da luz
    o2 = 0.10 * tam
    hl = Image.new('L', (bw, bh), 0); ImageDraw.Draw(hl).polygon([(a - lx * o2, b - ly * o2) for a, b in loc], fill=255)
    hm = Image.composite(Image.new('L', (bw, bh), 0), m, hl).filter(ImageFilter.GaussianBlur(max(2, tam * 0.04)))
    hm = hm.point(lambda v: int(v * 0.32))
    hm = Image.composite(hm, Image.new('L', (bw, bh), 0), m)
    img.paste(TOM_LUZ, (x0, y0), hm)

INK = (35, 24, 20)          # contorno #231814 (faixa medida #1c1410–#26190b)
OL = 7                      # 3,5 px a 1080p (desenhamos em 2x)
OL_IN = 4                   # linhas internas ≈ 2 px a 1080p
WHITE = (255, 255, 255)
MOUTH_IN = (74, 24, 24)
TONGUE = (196, 84, 90)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


def spline(pts, closed=True, n=8):
    """Catmull-Rom por pontos de controle -> lista de pontos suaves."""
    out = []
    m = len(pts)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0 = pts[(i - 1) % m] if closed or i > 0 else pts[0]
        p1 = pts[i]
        p2 = pts[(i + 1) % m]
        p3 = pts[(i + 2) % m] if closed or i + 2 < m else pts[-1]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    if not closed:
        out.append(pts[-1])
    return out


class Pen:
    """Desenha em coordenadas locais (unidades de cabeça) com espelhamento."""
    def __init__(self, d, cx, cy, h, flip=1):
        self.d, self.cx, self.cy, self.h, self.flip = d, cx, cy, h, flip

    def P(self, x, y):
        return (self.cx + x * self.h * self.flip, self.cy + y * self.h)

    def shape(self, pts, fill, smooth=True, ol=OL, n=8, vol=None):
        p = spline(pts, True, n) if smooth else pts
        q = [self.P(*a) for a in p]
        if fill is not None:
            self.d.polygon(q, fill=fill)
            if vol if vol is not None else ol >= OL:
                sombrear(self.d._image, q, fill, vol if isinstance(vol, float) else 1.0)
        if ol:
            self.d.line(q + [q[0], q[1]], fill=INK, width=ol, joint='curve')

    def line(self, pts, w=OL_IN, color=INK, smooth=True):
        p = spline(pts, False, 8) if smooth and len(pts) > 2 else pts
        self.d.line([self.P(*a) for a in p], fill=color, width=w, joint='curve')

    def ellipse(self, x, y, rx, ry, fill, ol=OL, vol=False):
        a, b = self.P(x - rx, y - ry), self.P(x + rx, y + ry)
        box = [min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])]
        if vol:
            cx, cy, ex, ey = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
            q = [(cx + ex * math.cos(k * math.pi / 16), cy + ey * math.sin(k * math.pi / 16)) for k in range(32)]
            self.d.ellipse(box, fill=fill)
            sombrear(self.d._image, q, fill)
            if ol:
                self.d.ellipse(box, outline=INK, width=ol)
            return
        self.d.ellipse(box, fill=fill, outline=INK if ol else None, width=ol)

    def tubo(self, pts, wids, fill, caps=(True, True), ol=OL):
        """Membro com espessura variável (coxa > joelho < panturrilha > tornozelo), pontas redondas."""
        m = len(pts)
        c = spline(pts, False, 6) if m > 2 else [pts[0], pts[1]]
        tot = len(c) - 1
        def wd(i):
            u = i / tot * (m - 1); j = min(int(u), m - 2); t = u - j
            return wids[j] * (1 - t) + wids[j + 1] * t
        L, R = [], []
        for i, p in enumerate(c):
            a = c[max(0, i - 1)]; b = c[min(tot, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
            nx, ny = -dy / n, dx / n
            w = wd(i) / 2
            L.append((p[0] + nx * w, p[1] + ny * w)); R.append((p[0] - nx * w, p[1] - ny * w))
        def cap(p, q, w):
            ang = math.atan2(p[1] - q[1], p[0] - q[0])          # direção para fora
            return [(p[0] + w * math.cos(ang + math.pi / 2 - k * math.pi / 8), p[1] + w * math.sin(ang + math.pi / 2 - k * math.pi / 8)) for k in range(1, 8)]
        fim = cap(c[-1], c[-2], wd(tot) / 2) if caps[1] else []
        ini = cap(c[0], c[1], wd(0) / 2) if caps[0] else []
        self.shape(L + fim + list(reversed(R)) + ini, fill, smooth=False, ol=ol)

    def limb(self, pts, wid, fill):
        """Membro: traço grosso com contorno (palito com espessura)."""
        q = [self.P(*a) for a in pts]
        w = int(wid * self.h)
        self.d.line(q, fill=INK, width=w + 2 * OL, joint='curve')
        for p in (q[0], q[-1]):
            r = (w + 2 * OL) / 2
            self.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=INK)
        self.d.line(q, fill=fill, width=w, joint='curve')
        for p in (q[0], q[-1]):
            r = w / 2
            self.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)
        if VOLUME[0] and w > 14:
            lx, ly = LUZ[0]; n = math.hypot(lx, ly)
            for a, b in zip(q, q[1:]):
                dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
                nx, ny = -dy / L, dx / L
                if nx * lx + ny * ly > 0: nx, ny = -nx, -ny      # normal apontando para a sombra
                o = w * 0.24
                self.d.line([(a[0] + nx * o, a[1] + ny * o), (b[0] + nx * o, b[1] + ny * o)], fill=sombra_de(fill), width=max(2, int(w * 0.46)))
                o = w * 0.22
                self.d.line([(a[0] - nx * o, a[1] - ny * o), (b[0] - nx * o, b[1] - ny * o)], fill=mix(fill, TOM_LUZ, 0.22), width=max(2, int(w * 0.12)))


def ik(sh, tgt, l1, l2, bend):
    """Braço de 2 ossos: devolve o cotovelo. bend=+1/-1 escolhe o lado da dobra."""
    dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]
    dist = max(1e-6, math.hypot(dx, dy))
    if dist > l1 + l2 - 1e-3:
        k = (l1 + l2 - 1e-3) / dist
        tgt = (sh[0] + dx * k, sh[1] + dy * k)
        dx, dy, dist = dx * k, dy * k, l1 + l2 - 1e-3
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    hh = math.sqrt(max(0, l1 * l1 - a * a))
    mx, my = sh[0] + dx * a / dist, sh[1] + dy * a / dist
    return (mx - bend * hh * dy / dist, my + bend * hh * dx / dist), tgt


# ---------------------------------------------------------------- bocas CH-B01–B10
def boca(pen, x, y, code, lip=None, w=0.20):
    P = pen
    hw = w / 2
    if code in ('B01', None):
        P.line([(x - hw, y), (x - hw * 0.3, y + 0.012), (x + hw * 0.4, y + 0.008), (x + hw, y - 0.006)], w=OL)
        P.line([(x - hw * 0.45, y + 0.05), (x, y + 0.062), (x + hw * 0.45, y + 0.05)], w=OL_IN)
        return
    if code == 'B09':
        P.line([(x - hw, y + 0.03), (x - hw * 0.4, y - 0.005), (x + hw * 0.4, y - 0.005), (x + hw, y + 0.03)], w=OL)
        P.line([(x - hw * 0.35, y + 0.065), (x + hw * 0.35, y + 0.065)], w=OL_IN)
        return
    if code == 'B05':
        P.shape([(x, y - 0.04), (x + 0.045, y), (x, y + 0.05), (x - 0.045, y)], MOUTH_IN)
        P.line([(x - 0.03, y + 0.085), (x, y + 0.095), (x + 0.03, y + 0.085)], w=OL_IN)
        return
    hgt = {'B02': 0.05, 'B03': 0.075, 'B04': 0.12, 'B06': 0.08, 'B07': 0.045, 'B08': 0.07, 'B10': 0.03}[code]
    off = 0.03 if code == 'B08' else 0.0
    top = y - 0.01
    pts = [(x - hw + off, top), (x - hw * 0.4 + off, top - 0.012), (x + hw * 0.4 + off, top - 0.012), (x + hw + off, top),
           (x + hw * 0.6 + off, top + hgt * 0.8), (x + off, top + hgt), (x - hw * 0.6 + off, top + hgt * 0.8)]
    if code == 'B08':
        pts = [(a, b + (a - x) * -0.25) for a, b in pts]
    q = [P.P(*a) for a in spline(pts, True, 8)]
    fill_in = WHITE if code == 'B02' else MOUTH_IN
    P.d.polygon(q, fill=fill_in)
    # dentes de cima (faixa branca) e língua, recortados ao interior
    if code in ('B03', 'B04', 'B06', 'B07', 'B08', 'B10'):
        th = min(0.032, hgt * 0.45)
        tp = [(x - hw * 0.85 + off, top + 0.002), (x + hw * 0.85 + off, top + 0.002), (x + hw * 0.75 + off, top + th), (x - hw * 0.75 + off, top + th)]
        if code == 'B08':
            tp = [(a, b + (a - x) * -0.25) for a, b in tp]
        P.d.polygon([P.P(*a) for a in tp], fill=WHITE)
        for k in (-0.4, 0.0, 0.4):
            P.line([(x + hw * k + off, top + 0.004), (x + hw * k + off, top + th)], w=3)
    if code in ('B04', 'B03', 'B06'):
        ty = top + hgt * (0.55 if code == 'B06' else 0.7)
        P.d.ellipse([P.P(x - hw * 0.5 + off, ty)[0], P.P(0, ty)[1], P.P(x + hw * 0.5 + off, ty)[0], P.P(0, top + hgt * 1.02)[1]]
                    if P.flip > 0 else
                    [P.P(x + hw * 0.5 + off, ty)[0], P.P(0, ty)[1], P.P(x - hw * 0.5 + off, ty)[0], P.P(0, top + hgt * 1.02)[1]], fill=TONGUE)
    if code in ('B02', 'B06'):
        P.line([(x - hw * 0.9, top + hgt * 0.5), (x + hw * 0.9, top + hgt * 0.5)], w=3)
        for k in (-0.5, -0.15, 0.2, 0.55):
            P.line([(x + hw * k, top + 0.005), (x + hw * k, top + hgt - 0.005)], w=3)
    P.d.line(q + [q[0], q[1]], fill=INK, width=OL, joint='curve')
    P.line([(x - hw * 0.4 + off, top + hgt + 0.035), (x + off, top + hgt + 0.045), (x + hw * 0.4 + off, top + hgt + 0.035)], w=OL_IN)


# ---------------------------------------------------------------- olhos e sobrancelhas
def olho(pen, x, y, sc, look, lid, skin, lidline=True):
    w, hh = 0.085 * sc, 0.048
    pts = [(x - w, y + 0.006), (x - w * 0.4, y - hh), (x + w * 0.5, y - hh * 0.95), (x + w, y), (x + w * 0.3, y + hh * 0.75), (x - w * 0.5, y + hh * 0.7)]
    pen.shape(pts, WHITE, ol=0)
    if VOLUME[0]:
        pen.shape([(x - w * 0.9, y - hh * 0.15), (x - w * 0.4, y - hh), (x + w * 0.5, y - hh * 0.95), (x + w * 0.95, y - hh * 0.1), (x, y - hh * 0.45)],
                  (214, 212, 226), ol=0)
    px, py = x + look[0] * w * 0.5, y + look[1] * hh * 0.5
    pen.ellipse(px, py, 0.022, 0.024, INK, ol=0)
    if VOLUME[0]:
        pen.ellipse(px - 0.008, py - 0.009, 0.006, 0.006, WHITE, ol=0)
    if lid > 0.02:  # pálpebra cobrindo de cima para baixo
        ly = y - hh + lid * (2 * hh) * 0.95
        cover = [(x - w - 0.01, y - hh - 0.02), (x + w + 0.01, y - hh - 0.02), (x + w + 0.01, ly), (x - w - 0.01, ly + 0.004)]
        pen.d.polygon([pen.P(*a) for a in cover], fill=skin)
        # recorte do contorno inferior
        pen.line([(x - w, y + 0.006), (x - w * 0.5, y + hh * 0.7), (x + w * 0.3, y + hh * 0.75), (x + w, y)], w=OL_IN)
        if lid > 0.9:
            pen.line([(x - w, y + 0.01), (x, y + 0.03), (x + w, y + 0.005)], w=OL)
            return
        pen.line([(x - w - 0.005, ly + 0.004), (x + w + 0.005, ly)], w=OL)
    else:
        pen.line([(x - w - 0.01, y + 0.008), (x - w * 0.4, y - hh), (x + w * 0.5, y - hh * 0.95), (x + w + 0.005, y)], w=OL)
        pen.line([(x - w * 0.5, y + hh * 0.7), (x + w * 0.3, y + hh * 0.75), (x + w, y)], w=OL_IN)


def sobrancelha(pen, x, y, sc, inner, outer, side, thick=0.035):
    """side=-1 olho da esquerda (tela). inner/outer: deslocamento vertical (negativo = sobe)."""
    w = 0.10 * sc
    xi, xo = x - side * w * 0.9, x + side * w
    pts = [(xo, y + outer), (x, y - 0.012 + (inner + outer) / 2), (xi, y + inner),
           (xi, y + inner + thick), (x, y - 0.012 + (inner + outer) / 2 + thick * 1.1), (xo, y + outer + thick * 0.7)]
    pen.shape(pts, INK, ol=0, smooth=False)
    pen.line(pts[:3], w=6)
    pen.line(pts[3:], w=6)


# ---------------------------------------------------------------- personagem
class Personagem:
    def __init__(self, **k):
        self.__dict__.update(k)

    # ---- cabeça
    def cabeca(self, pen, pose):
        f = pose.get('face', 0.0)
        skin = self.pele
        s = self.cabeca_pts
        hp = [(x + f * 0.035 * max(0, y), y) for x, y in s]
        if hasattr(self, 'cabelo_tras'):
            self.cabelo_tras(pen, f)
        # orelhas
        for side in (-1, 1):
            if f * side > 0.35:
                continue
            ex = side * (0.375 - 0.02 * abs(f)) + f * 0.02
            pen.shape([(ex, -0.12), (ex + side * 0.07, -0.13), (ex + side * 0.08, -0.03), (ex + side * 0.05, 0.06), (ex, 0.06)], skin)
            pen.line([(ex + side * 0.02, -0.09), (ex + side * 0.05, -0.06), (ex + side * 0.035, 0.02)], w=OL_IN)
        pen.shape(hp, skin)
        # marcas de pele
        if getattr(self, 'barba', None):
            bx = f * 0.06
            pen.shape([(bx - 0.30, 0.10), (bx - 0.10, 0.20), (bx + 0.10, 0.20), (bx + 0.30, 0.10), (bx + 0.25, 0.33), (bx + 0.12, 0.44),
                       (bx - 0.12, 0.44), (bx - 0.25, 0.33)], mix(skin, self.barba, 0.16), ol=0)
        if VOLUME[0]:
            img = pen.d._image
            for side in (-1, 1):
                bx, by = pen.P(f * 0.09 + side * 0.20, 0.14)
                r = 0.09 * pen.h
                lay = Image.new('L', (int(4 * r), int(4 * r)), 0)
                ImageDraw.Draw(lay).ellipse([r, r * 1.3, 3 * r, r * 2.7], fill=70)
                lay = lay.filter(ImageFilter.GaussianBlur(r * 0.35))
                img.paste(mix(skin, (210, 70, 70), 0.5), (int(bx - 2 * r), int(by - 2 * r)), lay)
            # sombra do nariz no lado oposto à luz
            nx0 = f * 0.13 + 0.035
            pen.shape([(nx0, -0.0), (nx0 + 0.05, 0.10), (nx0 + 0.04, 0.16), (nx0 - 0.01, 0.17)], sombra_de(skin), ol=0)
        ex, ey = 0.165, -0.04
        cx = f * 0.09
        lid = max(pose.get('lid', 0.0), pose.get('blink', 0.0))
        look = pose.get('look', (0, 0))
        for side in (-1, 1):
            sc = 1 - 0.3 * max(0, -side * f)
            x = cx + side * ex * (1 - 0.25 * max(0, -side * f))
            if getattr(self, 'olheira', False):
                pen.shape([(x - 0.08, ey + 0.04), (x, ey + 0.085), (x + 0.08, ey + 0.04), (x, ey + 0.06)], mix(skin, (60, 30, 20), 0.28), ol=0)
                pen.line([(x - 0.06, ey + 0.07), (x, ey + 0.09), (x + 0.06, ey + 0.065)], w=3)
            olho(pen, x, ey, sc * getattr(self, 'olho_esc', 1.0), look, lid, skin)
            bi, bo = pose.get('brow', (0, 0))
            if side == 1 and 'brow_r' in pose:
                bi, bo = pose['brow_r']
            sobrancelha(pen, x, ey - 0.095, sc, bi, bo, side, getattr(self, 'sobr_esp', 0.035))
        # nariz (linha única em "J")
        nx = f * 0.13
        d = 1 if f >= 0 else -1
        pen.line([(nx - d * 0.01, -0.02), (nx + d * 0.035, 0.08), (nx + d * 0.05, 0.13), (nx + d * 0.02, 0.155), (nx - d * 0.03, 0.145)], w=OL)
        pen.line([(nx - d * 0.06, 0.15), (nx - d * 0.04, 0.135)], w=OL_IN)
        # rugas do vaidoso
        if getattr(self, 'rugas', False):
            pen.line([(nx - 0.12, 0.16), (nx - 0.14, 0.24), (nx - 0.12, 0.31)], w=3)
            pen.line([(nx + 0.14, 0.16), (nx + 0.16, 0.24), (nx + 0.14, 0.31)], w=3)
        if getattr(self, 'rugas', False):
            pen.line([(f * 0.07 - 0.03, 0.43), (f * 0.07, 0.40), (f * 0.07 + 0.03, 0.43)], w=3)
        boca(pen, f * 0.10, 0.265, pose.get('boca', 'B01'), w=getattr(self, 'boca_w', 0.20))
        self.cabelo(pen, f)

    # ---- corpo
    # ---- tipos de corpo (CH-ARQ: o físico reforça o arquétipo)
    def fis(self):
        return FISICOS[getattr(self, 'fisico', 'atleta')]

    # Proporções do corpo (modelo de corpo enviado pelo usuário; só o corpo):
    # gola 0.72 · barra da camisa 3.1 · barra do calção 4.15 · topo do meião 4.38 · joelho 4.55 · tornozelo 5.9 · sola 6.08
    def corpo(self, pen, pose, part='all'):
        F = self.fis()
        f = pose.get('face', 0.0)
        bf = pose.get('body', f) * 0.5
        skin = self.pele
        legs = pose.get('legs', True)
        walk = pose.get('walk', None)
        c, bar, pm = F['cintura'], F['barriga'], F['perna']
        L = 3.12
        if legs and part in ('all', 'body'):
            hipy, kne, ank = 3.72, 4.58, 5.9
            for side in (-1, 1):
                sw = math.sin(walk) * side if walk is not None else 0
                hx = side * (c * 0.46 + bar * 0.2)
                kx = hx + sw * 0.30
                ax = hx + sw * 0.52 - (abs(sw) * 0.05 if walk is not None else 0) + side * 0.03
                ky = kne - abs(sw) * 0.05
                ay = ank - max(0, -sw) * 0.2 if walk is not None else ank
                calf = (kx + (ax - kx) * 0.3, ky + (ay - ky) * 0.3)
                if self.calca:
                    pen.tubo([(hx, L - 0.4), (kx, ky), (ax, ay - 0.02)], [0.38 * pm, 0.30 * pm, 0.28 * pm], self.calca, caps=(True, False))
                    pen.line([(kx - 0.05, ky - 0.18), (kx + 0.03, ky + 0.05)], w=3)
                else:
                    pen.tubo([(hx, hipy), (kx, ky), calf, (ax, ay)], [0.26 * pm, 0.19 * pm, 0.23 * pm, 0.15 * pm], skin)
                    # meião alto: faixa do clube no topo, branco embaixo
                    t0 = (kx + (ax - kx) * -0.15, ky + (ay - ky) * -0.15)
                    pen.tubo([t0, calf, (ax, ay + 0.02)], [0.23 * pm, 0.25 * pm, 0.17 * pm], self.meiao, caps=(False, True))
                    t1 = (kx + (ax - kx) * 0.12, ky + (ay - ky) * 0.12)
                    pen.tubo([t0, t1], [0.235 * pm, 0.24 * pm], self.camisa, caps=(False, False))
                    t2 = (kx + (ax - kx) * 0.16, ky + (ay - ky) * 0.16)
                    pen.line([(t2[0] - 0.11 * pm, t2[1]), (t2[0] + 0.11 * pm, t2[1])], w=max(3, int(0.025 * pen.h)), color=self.acento, smooth=False)
                # chuteira: bico comprido para fora, sola clara com travas
                pe = [(-0.10, 0.02), (-0.08, -0.09), (0.08, -0.10), (0.27, 0.0), (0.30, 0.10), (-0.12, 0.12)]
                pen.shape([(ax + side * x, ay + y) for x, y in pe], self.sapato)
                pen.line([(ax - side * 0.11, ay + 0.10), (ax + side * 0.28, ay + 0.10)], w=max(3, int(0.03 * pen.h)), color=(225, 225, 230), smooth=False)
                for k in (-0.05, 0.08, 0.2):
                    pen.line([(ax + side * k, ay + 0.12), (ax + side * k, ay + 0.15)], w=max(3, int(0.03 * pen.h)), smooth=False)
            if not self.calca:
                cw = c + bar * 0.6 + 0.05
                sh_ = [(-cw, L - 0.12), (cw, L - 0.12), (cw + 0.12, 4.12), (0.05, 4.16), (0.0, 3.78), (-0.05, 4.16), (-cw - 0.12, 4.12)]
                pen.shape(sh_, self.short, smooth=False)
                for side in (-1, 1):   # filete lateral do calção
                    pen.shape([(side * (cw - 0.005), L - 0.1), (side * (cw + 0.035), L - 0.1), (side * (cw + 0.155), 4.1), (side * (cw + 0.105), 4.1)],
                              self.camisa, smooth=False, ol=0)
                pen.line([(-cw * 0.55, 3.45), (-cw * 0.35, 3.7)], w=3)
                pen.line([(cw * 0.4, 3.5), (cw * 0.55, 3.85)], w=3)
        if part in ('all', 'body'):
            pen.shape([(-0.13, 0.3), (0.13, 0.3), (0.14, 0.8), (-0.14, 0.8)], skin, smooth=False)
            if VOLUME[0]:
                pen.shape([(-0.13, 0.3), (0.13, 0.3), (0.14, 0.5), (0.0, 0.57), (-0.14, 0.5)], sombra_de(skin), ol=0)
            pen.line([(-0.06 + bf * 0.1, 0.6), (0.0 + bf * 0.1, 0.66)], w=3)
            if pose.get('bracos', True):
                self.bracos(pen, pose, camada='tras')
            self.tronco(pen, bf, L)

    def tronco(self, pen, bf, L):
        F = self.fis()
        o, c, b, pe = F['ombro'], F['cintura'], F['barriga'], F['peito']
        if self.tipo == 'jaqueta':
            L = 3.15
        lado = [(-0.26, 0.70), (-o * 0.72, 0.76), (-o, 0.90), (-o - pe, 1.35), (-(o + c) / 2 - b * 0.5 - pe * 0.5, 1.9),
                (-c - b, 2.45), (-c - b * 0.6 - 0.02, L - 0.12), (-c - 0.03 - b * 0.4, L)]
        pts = lado + [(0, L + 0.02)] + [(-x, y) for x, y in reversed(lado)]
        pen.shape(pts, self.camisa, n=6)
        if b > 0:
            pen.line([(-c * 0.7, 2.0), (0, 1.9), (c * 0.7, 2.0)], w=3)
            pen.line([(-c * 0.8, 2.7), (0, 2.82), (c * 0.8, 2.7)], w=3)
        if self.tipo == 'jaqueta':
            pen.shape([(-0.24, 0.64), (0.24, 0.64), (0.27, 0.92), (0.0, 0.96), (-0.27, 0.92)], self.camisa, smooth=False)
            pen.line([(0.0, 0.96), (0.0, L + 0.02)], w=OL_IN)
            pen.line([(-0.03, 0.99), (0.03, 0.99)], w=5)
            pen.line([(-c - b + 0.02, L - 0.12), (c + b - 0.02, L - 0.12)], w=3)
            pen.line([(-o * 0.55, 1.7), (-o * 0.4, 2.0)], w=3)
            self.escudo(pen, o * 0.55, 1.22, 0.10)
            pen.d.text(pen.P(-o * 0.72 if pen.flip > 0 else -o * 0.38, 1.12), self.iniciais, fill=WHITE, font=self.fonte(int(0.16 * pen.h)))
        else:
            # gola V com faixa dupla
            pen.shape([(-0.24, 0.70), (0.0, 1.02), (0.24, 0.70)], self.pele, smooth=False)
            pen.line([(-0.26, 0.69), (0.0, 1.05), (0.26, 0.69)], w=int(0.045 * pen.h), color=self.detalhe)
            pen.line([(-0.24, 0.71), (0.0, 1.02), (0.24, 0.71)], w=max(3, int(0.015 * pen.h)), color=self.acento)
            pen.line([(-0.285, 0.68), (0.0, 1.09), (0.285, 0.68)], w=OL_IN)
            self.escudo(pen, o * 0.5, 1.3, 0.1)
            pen.line([(-o * 0.55, 1.75), (-o * 0.42, 2.1)], w=3)
            pen.line([(o * 0.45, 2.3), (o * 0.6, 2.6)], w=3)
            pen.line([(-c + 0.05, L - 0.1), (-c + 0.2, L - 0.02)], w=3)

    def escudo(self, pen, x, y, r):
        pen.shape([(x - r, y - r), (x + r, y - r), (x + r, y + r * 0.3), (x, y + r * 1.2), (x - r, y + r * 0.3)], (240, 200, 40), smooth=False, ol=4)
        pen.shape([(x, y - r * 0.6), (x + r * 0.2, y - r * 0.1), (x + r * 0.6, y - r * 0.05), (x + r * 0.28, y + r * 0.25),
                   (x + r * 0.38, y + r * 0.7), (x, y + r * 0.45), (x - r * 0.38, y + r * 0.7), (x - r * 0.28, y + r * 0.25),
                   (x - r * 0.6, y - r * 0.05), (x - r * 0.2, y - r * 0.1)], self.detalhe_escudo, smooth=False, ol=0)

    def fonte(self, size):
        from PIL import ImageFont
        return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', max(8, size))

    def bracos(self, pen, pose, so_maos=False, camada=None):
        F = self.fis()
        skin, bm, o = self.pele, F['braco'], F['ombro']
        for side, key in ((-1, 'mao_e'), (1, 'mao_d')):
            spec = pose.get(key, ((side * (o + 0.06 + F['barriga']), 3.08), -side, 'relaxada'))
            tgt, bend, tipo = spec
            sh = (side * o * 0.88, 0.98)
            el, hand = ik(sh, tgt, 1.1, 1.02, bend)
            frente = (abs(tgt[0]) < o + 0.02 and tgt[1] < 2.9) or tgt[1] < 0.9
            if camada == 'tras':
                if frente: continue
                # braço atrás do tronco: pele e manga agora; a mão vem depois do tronco
                pass
            elif camada == 'frente':
                if not frente:
                    self.mao(pen, hand, el, tipo)
                    continue
            if so_maos:
                self.mao(pen, hand, el, tipo)
                continue
            if self.tipo == 'jaqueta':
                pen.tubo([sh, el, hand], [0.33 * bm, 0.29 * bm, 0.26 * bm], self.camisa, caps=(True, False))
                pen.line([(sh[0] + (el[0] - sh[0]) * 0.5, sh[1] + (el[1] - sh[1]) * 0.5), (el[0], el[1] + 0.02)], w=3)
                if camada == 'tras':
                    continue
            else:
                pen.tubo([sh, el, hand], [0.21 * bm, 0.17 * bm, 0.135 * bm], skin)
                # manga curta larga, punho reto com faixa dupla
                k = 0.62
                fim = (sh[0] + (el[0] - sh[0]) * k, sh[1] + (el[1] - sh[1]) * k)
                ini = (sh[0] - side * 0.03, sh[1] - 0.05)
                pen.tubo([ini, fim], [0.44 * bm, 0.42 * bm], self.camisa, caps=(True, False))
                dx, dy = fim[0] - ini[0], fim[1] - ini[1]; n = math.hypot(dx, dy) or 1
                px, py = -dy / n * 0.205 * bm, dx / n * 0.205 * bm
                ux, uy = dx / n, dy / n
                for off, cor, wd_ in ((0.05, self.detalhe, 0.045), (0.016, self.acento, 0.018)):
                    pen.line([(fim[0] - px - ux * off, fim[1] - py - uy * off), (fim[0] + px - ux * off, fim[1] + py - uy * off)],
                             w=max(3, int(wd_ * pen.h)), color=cor, smooth=False)
            if camada != 'tras':
                self.mao(pen, hand, el, tipo)

    def mao(self, pen, hand, el, tipo):
        skin = self.pele
        ang = math.atan2(hand[1] - el[1], hand[0] - el[0])
        ux, uy = math.cos(ang), math.sin(ang)
        cx, cy = hand[0] + ux * 0.06, hand[1] + uy * 0.06
        r = 0.17
        if tipo == 'aponta':  # indicador para cima
            pen.limb([(cx - 0.03, cy - 0.06), (cx - 0.02, cy - 0.34)], 0.085, skin)
        if tipo == 'aberta':
            for k in (-0.55, -0.18, 0.18, 0.55):
                a2 = ang + k * 0.55
                pen.limb([(cx, cy), (cx + math.cos(a2) * 0.22, cy + math.sin(a2) * 0.22)], 0.08, skin)
        # polegar
        at = ang - 1.3 * (1 if hand[0] > 0 else -1)
        pen.limb([(cx, cy), (cx + math.cos(at) * 0.15, cy + math.sin(at) * 0.15)], 0.08, skin)
        pen.ellipse(cx, cy, r * 0.85, r * 0.8, skin, vol=True)
        if tipo in ('punho', 'aponta', 'segura'):
            for k in (-0.05, 0.02, 0.09):
                pen.line([(cx - 0.06, cy + k - 0.02), (cx + 0.02, cy + k - 0.03)], w=3)
        if tipo == 'aberta':
            pen.line([(cx - 0.04, cy - 0.02), (cx + 0.03, cy + 0.03)], w=3)

    def desenhar(self, d, cx, cy, h, pose, flip=1):
        pen = Pen(d, cx, cy + pose.get('bob', 0) * h, h, flip)
        self.corpo(pen, pose)
        if pose.get('maos_atras', False) is False and pose.get('bracos', True):
            self.bracos(pen, pose, camada='frente')
        self.cabeca(pen, pose)
        return pen


# ---------------------------------------------------------------- elenco original
CABECA_LONGA = [(0, -0.56), (0.27, -0.5), (0.38, -0.28), (0.39, -0.02), (0.36, 0.2), (0.27, 0.38), (0.13, 0.48), (0, 0.5),
                (-0.13, 0.48), (-0.27, 0.38), (-0.36, 0.2), (-0.39, -0.02), (-0.38, -0.28), (-0.27, -0.5)]
CABECA_OVAL = [(0, -0.56), (0.28, -0.5), (0.39, -0.26), (0.40, 0.0), (0.35, 0.22), (0.24, 0.38), (0.11, 0.46), (0, 0.47),
               (-0.11, 0.46), (-0.24, 0.38), (-0.35, 0.22), (-0.40, 0.0), (-0.39, -0.26), (-0.28, -0.5)]
CABECA_LARGA = [(0, -0.55), (0.30, -0.5), (0.42, -0.26), (0.43, 0.02), (0.40, 0.22), (0.30, 0.38), (0.13, 0.46), (0, 0.47),
                (-0.13, 0.46), (-0.30, 0.38), (-0.40, 0.22), (-0.43, 0.02), (-0.42, -0.26), (-0.30, -0.5)]

FISICOS = {
    'magro':   dict(ombro=0.64, cintura=0.53, barriga=0.0, peito=0.0, braco=0.88, perna=0.88),
    'atleta':  dict(ombro=0.72, cintura=0.58, barriga=0.0, peito=0.02, braco=1.0, perna=1.0),
    'forte':   dict(ombro=0.86, cintura=0.64, barriga=0.0, peito=0.06, braco=1.3, perna=1.25),
    'barriga': dict(ombro=0.72, cintura=0.64, barriga=0.14, peito=0.0, braco=1.05, perna=1.1),
}
GRENA = (122, 22, 38)          # clube fictício "Real Barreira FC": grená com detalhes brancos
GRENA_DET = (244, 240, 232)
OURO = (238, 190, 40)


def _cabelo_clovis(pen, f):
    c, cl = (186, 186, 190), (138, 138, 144)
    o = f * 0.03
    pen.shape([(o - 0.41, -0.02), (o - 0.43, -0.3), (o - 0.33, -0.55), (o - 0.12, -0.78), (o + 0.17, -0.79), (o + 0.40, -0.64), (o + 0.47, -0.33),
               (o + 0.41, -0.02), (o + 0.36, -0.16), (o + 0.34, -0.32), (o + 0.18, -0.38), (o - 0.05, -0.36), (o - 0.25, -0.38), (o - 0.36, -0.2)], c)
    for k in (-0.22, -0.05, 0.12, 0.27):
        pen.line([(o + k - 0.06, -0.40), (o + k, -0.55), (o + k + 0.1, -0.64)], w=4, color=cl)
    pen.line([(o - 0.33, -0.3), (o - 0.36, -0.12)], w=4, color=cl)


def _cabelo_juninho(pen, f):
    o = f * 0.04
    lateral = (60, 42, 32)
    pen.shape([(o - 0.39, -0.05), (o - 0.40, -0.3), (o - 0.3, -0.48), (o + 0.3, -0.48), (o + 0.40, -0.3), (o + 0.39, -0.05),
               (o + 0.34, -0.25), (o - 0.34, -0.25)], mix(lateral, (187, 147, 111), 0.35), ol=0)
    # topetão descolorido (traço exagerado que identifica de longe)
    pen.shape([(o - 0.30, -0.40), (o - 0.32, -0.62), (o - 0.18, -0.95), (o + 0.08, -1.12), (o + 0.38, -1.08), (o + 0.30, -0.92),
               (o + 0.36, -0.68), (o + 0.30, -0.42), (o + 0.05, -0.36)], (246, 214, 92))
    for k in (-0.18, -0.02, 0.14):
        pen.line([(o + k, -0.45), (o + k + 0.04, -0.75), (o + k + 0.14, -0.98)], w=4, color=(200, 160, 50))


def _cabelo_dudu(pen, f):
    o = f * 0.03
    c = (43, 21, 11)
    pen.shape([(o - 0.42, -0.12), (o - 0.42, -0.42), (o - 0.25, -0.6), (o + 0.25, -0.6), (o + 0.42, -0.42), (o + 0.42, -0.12),
               (o + 0.36, -0.30), (o - 0.36, -0.30)], c)
    for i in range(7):
        x = o - 0.33 + i * 0.11
        pen.ellipse(x, -0.6 + abs(i - 3) * 0.02, 0.06, 0.06, c, ol=5)


def _cabelo_tiquinho(pen, f):
    o = f * 0.03
    c = (96, 62, 34)
    pen.shape([(o - 0.39, -0.10), (o - 0.40, -0.38), (o - 0.28, -0.58), (o + 0.0, -0.64), (o + 0.28, -0.58), (o + 0.40, -0.38),
               (o + 0.39, -0.10), (o + 0.33, -0.34), (o + 0.1, -0.40), (o - 0.2, -0.38), (o - 0.33, -0.34)], c)
    pen.line([(o - 0.2, -0.45), (o - 0.05, -0.52)], w=3, color=(70, 45, 25))
    pen.line([(o + 0.05, -0.46), (o + 0.2, -0.53)], w=3, color=(70, 45, 25))


CLOVIS = Personagem(meiao=None, acento=OURO, fisico='barriga', nome='Professor Clóvis', arq='CH-ARQ-01', pele=(221, 162, 129), cabeca_pts=CABECA_LONGA, cabelo=_cabelo_clovis,
                    olheira=True, rugas=True, barba=(120, 110, 90), camisa=(78, 78, 80), tipo='jaqueta', iniciais='CV',
                    calca=(31, 31, 34), short=None, sapato=(25, 22, 22), detalhe=(78, 78, 80), detalhe_escudo=GRENA,
                    sobr_esp=0.042, boca_w=0.20)
JUNINHO = Personagem(meiao=GRENA_DET, acento=OURO, fisico='magro', nome='Juninho Topete', arq='CH-ARQ-07', pele=(187, 147, 111), cabeca_pts=CABECA_OVAL, cabelo=_cabelo_juninho,
                     camisa=GRENA, tipo='camisa', calca=None, short=GRENA_DET, sapato=(30, 30, 34), detalhe=GRENA_DET,
                     detalhe_escudo=GRENA, olho_esc=1.15, boca_w=0.21)
DUDU = Personagem(meiao=GRENA_DET, acento=OURO, fisico='forte', nome='Dudu', arq='coadjuvante', pele=(97, 64, 56), cabeca_pts=CABECA_LARGA, cabelo=_cabelo_dudu,
                  camisa=GRENA, tipo='camisa', calca=None, short=GRENA_DET, sapato=(30, 30, 34), detalhe=GRENA_DET, detalhe_escudo=GRENA,
                  boca_w=0.22, sobr_esp=0.04)
TIQUINHO = Personagem(meiao=GRENA_DET, acento=OURO, fisico='atleta', nome='Tiquinho', arq='coadjuvante', pele=(242, 201, 167), cabeca_pts=CABECA_OVAL, cabelo=_cabelo_tiquinho,
                      camisa=GRENA, tipo='camisa', calca=None, short=GRENA_DET, sapato=(30, 30, 34), detalhe=GRENA_DET, detalhe_escudo=GRENA,
                      boca_w=0.18)
