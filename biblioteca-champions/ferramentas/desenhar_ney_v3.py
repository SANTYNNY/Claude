"""Ney v3: caricatura própria em vetor (sem IA), na construção de corpo do estilo
Champions: ≈ 6 cabeças, ombros estreitos, pernas longas e finas, tênis grandes,
traço fino constante (~2,6 px a 1080p), cel de 2 tons com luz vinda da esquerda.
Só a construção é do estilo; rosto, roupa e cartão são desenho nosso.
Gera elenco/ney-desenhado/ney_v3.png   Uso: python3 desenhar_ney_v3.py
"""
import os, math, random, subprocess, textwrap
from desenhar_ney_v2 import cabeca, defs as defs_v2, PELE, PELE_S, K

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'elenco', 'ney-desenhado')
SW = 2.6
TEE, TEE_S, TEE_L = '#f3f1ec', '#cfcac2', '#ffffff'
JEAN, JEAN_S = '#2b2d33', '#1c1d22'
TENIS, TENIS_S = '#f5f3ef', '#d3cfc8'
_id = [0]


def nid():
    _id[0] += 1
    return f'c{_id[0]}'


def T(w=1.0):
    return f'stroke="{K}" stroke-width="{SW*w:.2f}" stroke-linejoin="round" stroke-linecap="round"'


def F(w=0.55, c=K, o=1):
    return f'stroke="{c}" stroke-width="{SW*w:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="{o}"'


def seg(a, b, wa, wb):
    """Contorno de um membro afunilado de a até b (pontas arredondadas)."""
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    p1 = (a[0]+nx*wa, a[1]+ny*wa); p2 = (b[0]+nx*wb, b[1]+ny*wb)
    p3 = (b[0]-nx*wb, b[1]-ny*wb); p4 = (a[0]-nx*wa, a[1]-ny*wa)
    return (f'M{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} A{wb} {wb} 0 0 0 {p3[0]:.1f} {p3[1]:.1f} '
            f'L{p4[0]:.1f} {p4[1]:.1f} A{wa} {wa} 0 0 0 {p1[0]:.1f} {p1[1]:.1f}Z')


def peca(d, cor, cor_s, dx=0.0, extra=''):
    """Base + sombra de cel (mesma forma deslocada para a direita, recortada) + contorno."""
    i = nid()
    return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{cor}"/>'
            f'<g clip-path="url(#{i})"><path d="{d}" fill="{cor_s}" transform="translate({dx},0)" opacity=".0"/>'
            f'<path d="{d}" fill="{cor_s}" transform="translate({dx} 0)" style="mix-blend-mode:normal" '
            f'clip-path="url(#{i})"/></g>{extra}<path d="{d}" fill="none" {T()}/>')


def membro(a, b, wa, wb, cor, cor_s, sombra=0.45):
    d = seg(a, b, wa, wb); i = nid()
    # sombra: faixa do lado direito do membro
    ds = seg((a[0]+wa*(1-sombra)*2, a[1]), (b[0]+wb*(1-sombra)*2, b[1]), wa, wb)
    return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{cor}"/>'
            f'<path d="{ds}" fill="{cor_s}" clip-path="url(#{i})"/><path d="{d}" fill="none" {T()}/>')


def cadeia(pts, ws, cor=PELE, cor_s=PELE_S):
    ds = [seg(pts[i], pts[i+1], ws[i], ws[i+1]) for i in range(len(pts)-1)]
    o = [f'<path d="{d}" fill="{K}" stroke="{K}" stroke-width="{SW*2:.2f}" stroke-linejoin="round"/>' for d in ds]
    o += [f'<path d="{d}" fill="{cor}"/>' for d in ds]
    for i, d in enumerate(ds):
        a, b = pts[i], pts[i+1]; c = nid()
        sh = seg((a[0]+ws[i]*0.9, a[1]), (b[0]+ws[i+1]*0.9, b[1]), ws[i], ws[i+1])
        o.append(f'<clipPath id="{c}"><path d="{d}"/></clipPath><path d="{sh}" fill="{cor_s}" clip-path="url(#{c})"/>')
    return ''.join(o)


def mao_aberta(x, y, ang=-80, s=1):
    """Mão espalmada acenando: palma + 4 dedos + polegar, dedos levemente abertos."""
    out = [f'<g transform="translate({x},{y}) rotate({ang + 90})">']
    out.append(f'<path d="M-15 0 C-17 -14 -15 -26 -12 -30 L14 -30 C17 -24 18 -12 15 0 C10 8 -10 8 -15 0Z" fill="{PELE}" {T()}/>')
    for k, (fx, fl, fa) in enumerate([(-10, 22, -10), (-3, 27, -3), (4, 26, 4), (11, 20, 11)]):
        out.append(f'<g transform="translate({fx},-28) rotate({fa})"><path d="M-3.6 2 L-3.6 {-fl} A3.6 3.6 0 0 1 3.6 {-fl} L3.6 2Z" fill="{PELE}" {T(0.85)}/>'
                   f'<path d="M-2.4 {-fl*0.45} l4.8 0" {F(0.35)}/></g>')
    out.append(f'<g transform="translate({-15*s},-12) rotate({-50*s})"><path d="M-4.2 2 L-4.2 -20 A4.2 4.2 0 0 1 4.2 -20 L4.2 2Z" fill="{PELE}" {T(0.85)}/></g>')
    out.append(f'<path d="M-14 -30 L14 -30" stroke="{PELE}" stroke-width="5"/><path d="M-8 -12 C-2 -8 6 -8 10 -14" {F(0.4)}/>')
    out.append('</g>')
    return ''.join(out)


def mao_solta(x, y, s=1):
    """Mão relaxada caindo ao lado do corpo: dedos juntos levemente curvados."""
    return (f'<g transform="translate({x},{y}) scale({s},1)">'
            f'<path d="M-13 0 C-16 16 -14 34 -6 44 C2 52 12 48 14 38 C16 24 15 12 12 0Z" fill="{PELE}" {T()}/>'
            f'<path d="M-6 22 C-6 32 -4 40 0 46 M2 20 C2 30 4 38 6 44 M9 18 C10 26 11 32 12 38" {F(0.4)}/>'
            f'<path d="M-13 6 C-22 14 -22 26 -14 32" fill="{PELE}" {T()}/>'
            f'<path d="M6 0 C10 14 12 30 10 44 L14 38 C16 24 15 12 12 0Z" fill="{PELE_S}" opacity=".7"/></g>')


def corpo():
    """Coordenadas de tela relativas ao centro x do personagem. Ombros y≈292, pés y≈1030."""
    p = []
    # ---- pernas (calça jeans preta skinny com rasgo no joelho)
    pernas = {
        -1: ('M-74 548 C-80 640 -74 720 -66 790 C-62 860 -60 910 -58 956 L-20 956 C-20 900 -16 850 -16 790 C-14 720 -8 640 -4 580Z'),
        1: ('M4 580 C8 640 14 720 18 790 C22 850 26 900 30 956 L68 956 C66 906 64 860 62 790 C68 720 76 640 74 548Z'),
    }
    for s, d in pernas.items():
        i = nid()
        p.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{JEAN}"/>')
        p.append(f'<g clip-path="url(#{i})"><path d="{d}" fill="{JEAN_S}" transform="translate(16 0)" opacity="0"/>'
                 f'<rect x="{-40 if s<0 else 46}" y="540" width="60" height="430" fill="{JEAN_S}"/>'
                 # rasgo no joelho: pele aparecendo + fios brancos
                 f'<path d="M{s*40-16} 770 C{s*40-10} 760 {s*40+10} 760 {s*40+16} 772 C{s*40+10} 782 {s*40-10} 784 {s*40-16} 770Z" fill="{PELE}"/>'
                 f'<path d="M{s*40-18} 766 l36 0 M{s*40-18} 776 l36 2 M{s*40-16} 786 l32 -2" {F(0.45, "#e9e6df")}/>'
                 f'</g><path d="{d}" fill="none" {T()}/>')
        p.append(f'<path d="M{s*40-14} 700 q14 -6 28 2 M{s*42-14} 880 q12 6 26 0 M{s*36-14} 920 q12 4 26 -2" {F(0.4, "#555a63")}/>')
    # gancho da calça (fecha o vão entre as pernas)
    p.append(f'<path d="M-74 548 L74 548 C70 580 40 600 8 604 L0 600 L-8 604 C-40 600 -70 580 -74 548Z" fill="{JEAN}"/>')
    p.append(f'<path d="M-8 604 L0 596 L8 604" {F(0.8)}/>')
    # cós, braguilha, bolsos
    p.append(f'<path d="M-76 530 L76 530 L74 556 L-74 556Z" fill="{JEAN}" {T()}/>')
    p.append(f'<path d="M0 556 L0 620 M-60 556 C-56 574 -44 584 -30 586 M60 556 C56 574 44 584 30 586 M-8 532 l0 22 M8 532 l0 22" {F(0.45, "#555a63")}/>')
    # ---- tênis brancos grandes
    for s in (-1, 1):
        x0 = -64 if s < 0 else 24
        d = (f'M{x0+2} 948 L{x0+44} 948 C{x0+44+(36 if s>0 else 0)} 956 {x0+48+(46 if s>0 else -6)} 980 {x0+48+(46 if s>0 else -2)} 1000 '
             f'L{x0+(0 if s>0 else -44)} 1004 C{x0-4} 990 {x0-2} 966 {x0+2} 948Z')
        lo, hi = (x0-46, x0+50) if s < 0 else (x0-2, x0+96)
        d = f'M{lo+8} 1000 C{lo+2} 984 {lo+8} 962 {lo+22} 954 L{lo+60} 946 C{hi-14} 952 {hi} 972 {hi} 996 L{hi} 1004 L{lo+8} 1006Z' if s > 0 else \
            f'M{hi-8} 1000 C{hi-2} 984 {hi-8} 962 {hi-22} 954 L{hi-60} 946 C{lo+14} 952 {lo} 972 {lo} 996 L{lo} 1004 L{hi-8} 1006Z'
        p.append(f'<path d="{d}" fill="{TENIS}" {T()}/>')
        p.append(f'<path d="M{lo} 994 L{hi} 994 L{hi} 1006 L{lo+(8 if s>0 else 0)} 1008Z" fill="{TENIS_S}" {T()}/>')
        m = (lo+hi)/2
        p.append(f'<path d="M{m-14} 958 l10 12 M{m-4} 954 l10 12 M{m+6} 952 l10 12 M{lo+12} 984 C{m} 978 {m+10} 980 {hi-6} 986" {F(0.45)}/>')
    # ---- braço de trás (direito do personagem, tela à esquerda) relaxado
    p.append(cadeia([(-118, 330), (-136, 470), (-142, 600)], [22, 17, 13]))
    p.append(f'<path d="M-146 420 c8 -6 16 0 12 8 M-142 446 l12 2 M-148 500 c6 6 12 6 16 0 M-150 530 l12 -4 M-148 556 c4 -8 12 -6 14 2 M-146 580 l10 6" {F(0.38)}/>')
    p.append(mao_solta(-142, 596, 1))
    # ---- camiseta branca de algodão, caimento reto, gola redonda
    cam = ('M-58 282 C-84 288 -112 296 -128 312 L-156 400 L-114 414 L-100 372 C-98 430 -94 490 -96 540 '
           'L96 540 C94 490 98 430 100 372 L114 414 L156 400 L128 312 C112 296 84 288 58 282 C36 300 -36 300 -58 282Z')
    i = nid()
    p.append(f'<clipPath id="{i}"><path d="{cam}"/></clipPath><path d="{cam}" fill="{TEE}"/>')
    p.append(f'<g clip-path="url(#{i})"><path d="M30 300 C50 380 60 460 62 560 L200 560 L200 260Z" fill="{TEE_S}"/>'
             f'<path d="M-100 372 C-96 380 -92 384 -86 386 L-86 300 L-160 300Z" fill="{TEE_S}" opacity=".6"/>'
             f'<path d="M-40 300 C-60 360 -70 420 -72 470" stroke="{TEE_L}" stroke-width="10" fill="none" opacity=".7"/></g>')
    p.append(f'<path d="M-70 330 C-52 344 -40 348 -26 346 M-74 440 C-58 450 -44 452 -32 448 M-60 512 c14 6 30 8 44 4 M34 360 c-6 24 -6 48 2 70 M-104 368 l-6 -40" {F(0.45, "#9d978e")}/>')
    p.append(f'<path d="{cam}" fill="none" {T()}/>')
    # gola canelada
    p.append(f'<path d="M-58 282 C-36 300 36 300 58 282 C56 294 36 310 0 310 C-36 310 -56 294 -58 282Z" fill="#e2ded6" {T(0.8)}/>')
    # corrente fina dourada
    p.append(f'<path d="M-34 292 C-24 330 24 330 34 292" stroke="#c9a23a" stroke-width="2.6" fill="none" stroke-dasharray="3 2"/>')
    # ---- braço da frente (esquerdo do personagem, tela à direita) acenando
    p.append(cadeia([(122, 332), (168, 452), (196, 350)], [22, 17, 13]))
    p.append(f'<path d="M110 312 L150 406 L114 414Z" fill="{TEE}"/>')  # manga por cima do ombro
    p.append(f'<path d="M128 312 L156 400 L114 414 L102 376" fill="{TEE}" {T()}/><path d="M138 352 L156 400 L130 408Z" fill="{TEE_S}"/>')
    p.append(f'<path d="M172 430 c8 -4 14 2 10 10 M178 404 l12 -2 M184 380 c6 4 10 2 12 -4" {F(0.38)}/>')
    p.append(mao_aberta(198, 342, ang=-76, s=1))
    return '\n'.join(p)


def cartao(W=1920, H=1080):
    random.seed(4)
    s = [f'''<defs>
  <radialGradient id="palco" cx=".55" cy=".45" r=".8"><stop offset="0" stop-color="#5a4214"/><stop offset=".55" stop-color="#2a1d0a"/><stop offset="1" stop-color="#120c05"/></radialGradient>
  <linearGradient id="chao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c89a2c" stop-opacity="0"/><stop offset=".5" stop-color="#d9a93a" stop-opacity=".55"/><stop offset="1" stop-color="#8a5d12" stop-opacity=".9"/></linearGradient>
  <radialGradient id="foco" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7a1" stop-opacity=".5"/><stop offset="1" stop-color="#ffe7a1" stop-opacity="0"/></radialGradient>
  <linearGradient id="ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c0"/><stop offset=".5" stop-color="#e8c25a"/><stop offset="1" stop-color="#a87a1c"/></linearGradient>
</defs>''']
    s.append(f'<rect width="{W}" height="{H}" fill="url(#palco)"/>')
    s.append(f'<rect y="820" width="{W}" height="260" fill="url(#chao)"/>')
    for _ in range(260):
        x, y, r = random.uniform(500, 1500), random.uniform(80, 900), random.uniform(0.6, 2.2)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff4cf" opacity="{random.uniform(.2,.8):.2f}"/>')
    s.append('<ellipse cx="1240" cy="430" rx="420" ry="200" fill="url(#foco)"/>')
    s.append('<text x="1240" y="470" text-anchor="middle" font-family="FreeSerif" font-style="italic" font-weight="700" font-size="220" fill="url(#ouro)" stroke="#6b4a10" stroke-width="2">Ney</text>')
    s.append('<path d="M1010 520 L1470 520" stroke="url(#ouro)" stroke-width="4"/>')
    s.append('<text x="1240" y="580" text-anchor="middle" font-family="FreeSerif" font-style="italic" font-size="42" fill="#e8c25a">o camisa 11</text>')
    return '\n'.join(s)


def folha():
    W, H = 1920, 1080
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs_v2(), cartao()]
    cx = 430
    s.append(f'<ellipse cx="{cx}" cy="1010" rx="170" ry="22" fill="#000" opacity=".35"/>')
    # cabeça ≈ 175 px de altura (topo 70 → queixo 245): escala 0,65
    s.append(f'<g transform="translate({cx},0)">{corpo()}'
             f'<g transform="translate(-2,80) scale(0.65) rotate(-3)">{cabeca("sorriso", sw=SW/0.65)}</g></g>')
    s.append('</svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    svg = os.path.join(SAIDA, 'ney_v3.svg'); png = os.path.join(SAIDA, 'ney_v3.png')
    open(svg, 'w').write(folha())
    js = textwrap.dedent(f"""
      const {{chromium}} = require('playwright');
      (async () => {{ const b = await chromium.launch(); const pg = await b.newPage({{viewport:{{width:1920,height:1080}}}});
        await pg.goto('file://{svg}'); await pg.screenshot({{path:'{png}'}}); await b.close(); }})();""")
    subprocess.run(['node', '-e', js], check=True)
    print(png)
