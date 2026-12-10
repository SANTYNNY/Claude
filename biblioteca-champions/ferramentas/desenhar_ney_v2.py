"""Ney v2: caricatura própria desenhada em vetor (SVG), sem IA, com mais anatomia.

Camadas por parte: base, sombra de cel (2º tom), meia-sombra suave, luz,
traços internos finos e contorno externo. Gera elenco/ney-desenhado/ney_v2.png
Uso: python3 desenhar_ney_v2.py
"""
import os, subprocess, textwrap, random

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'elenco', 'ney-desenhado')

K = '#231812'          # contorno
PELE, PELE_S, PELE_SS, PELE_L = '#c68f69', '#a87252', '#8c5c42', '#dcab86'
LAB, LAB_S = '#a8645a', '#8a4b44'
CAB, CAB_S, CAB_L, RAIZ = '#ecd08c', '#c9a258', '#fbeab8', '#5a4330'
BARBA = '#3a2b22'


def defs():
    return f'''<defs>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{RAIZ}" stop-opacity=".95"/>
    <stop offset="1" stop-color="{RAIZ}" stop-opacity="0"/></linearGradient>
  <radialGradient id="bochecha" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#d2775e" stop-opacity=".35"/>
    <stop offset="1" stop-color="#d2775e" stop-opacity="0"/></radialGradient>
  <pattern id="pelinhos" width="7" height="7" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.15" fill="{BARBA}" opacity=".7"/>
    <circle cx="5.5" cy="5" r="1" fill="{BARBA}" opacity=".55"/></pattern>
  <filter id="suave"><feGaussianBlur stdDeviation="6"/></filter>
</defs>'''


def cabeca(expr='sorriso', sw=4.0):
    T = lambda w=1.0: f'stroke="{K}" stroke-width="{sw*w:.2f}" stroke-linejoin="round" stroke-linecap="round"'
    F = lambda w=0.5, c=K, o=1: f'stroke="{c}" stroke-width="{sw*w:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="{o}"'
    p = []
    # ---------- pescoço com trapézio e esternocleidomastoideo
    p.append(f'<path d="M-46 200 C-46 250 -52 290 -96 318 L96 318 C52 290 46 250 46 200Z" fill="{PELE}" {T()}/>')
    p.append(f'<path d="M-46 214 C-20 262 20 262 46 214 L46 240 C24 286 -24 286 -46 240Z" fill="{PELE_S}"/>')
    p.append(f'<path d="M-30 252 C-22 280 -12 296 -4 312 M30 252 C22 280 12 296 4 312" {F(0.45, PELE_SS)}/>')
    # tatuagens do pescoço (traço fino, desenho próprio)
    p.append(f'<path d="M18 262 c10 -14 26 -6 22 8 c-4 12 -20 10 -18 -2 M52 292 c6 -4 12 0 10 6 M-40 270 l-6 14 l8 -4 l-2 12 M-58 300 c6 -10 18 -10 22 0" {F(0.38)}/>')
    # ---------- orelhas
    for s in (-1, 1):
        p.append(f'<path d="M{s*88} 104 C{s*112} 90 {s*126} 116 {s*120} 142 C{s*116} 164 {s*104} 176 {s*92} 174Z" fill="{PELE}" {T()}/>')
        p.append(f'<path d="M{s*96} 114 C{s*112} 110 {s*116} 132 {s*110} 148 C{s*106} 158 {s*100} 160 {s*96} 156 M{s*100} 128 c{s*6} 2 {s*6} 10 {s*0} 14" {F(0.45)}/>')
        p.append(f'<path d="M{s*92} 112 C{s*110} 110 {s*116} 140 {s*100} 164Z" fill="{PELE_S}" opacity=".6"/>')
        # brinco de brilhante
        p.append(f'<circle cx="{s*100}" cy="170" r="6.5" fill="#f6fbff" {T(0.5)}/><path d="M{s*98} 167 l4 4" {F(0.3,"#9ab")}/>')
    # ---------- rosto: oval alongado, maçã do rosto, maxilar marcado, queixo quadrado
    R = ('M-86 84 C-92 120 -90 150 -84 176 C-78 206 -60 236 -36 254 C-22 264 -12 270 0 270 '
         'C12 270 22 264 36 254 C60 236 78 206 84 176 C90 150 92 120 86 84 C80 34 46 8 0 8 C-46 8 -80 34 -86 84Z')
    p.append(f'<path d="{R}" fill="{PELE}"/>')
    p.append(f'<clipPath id="cr{expr}"><path d="{R}"/></clipPath><g clip-path="url(#cr{expr})">')
    # sombra de cel do lado direito + sob a maçã + têmpora
    p.append(f'<path d="M34 8 C80 30 96 90 90 150 C86 210 60 246 30 266 L120 300 L120 0Z" fill="{PELE_S}"/>')
    p.append(f'<path d="M-84 168 C-70 182 -60 196 -54 214 C-66 200 -78 190 -88 186Z" fill="{PELE_S}" opacity=".8"/>')
    p.append(f'<path d="M30 160 C46 170 62 172 80 166 C70 186 52 196 36 196Z" fill="{PELE_SS}" opacity=".35"/>')
    # luz na testa, maçã e ponte do nariz
    p.append(f'<ellipse cx="-26" cy="56" rx="34" ry="16" fill="{PELE_L}" opacity=".55"/>')
    p.append(f'<ellipse cx="-50" cy="160" rx="16" ry="9" fill="{PELE_L}" opacity=".5"/>')
    p.append(f'<path d="M-4 118 C-6 140 -4 158 0 170" stroke="{PELE_L}" stroke-width="{sw*1.6:.1f}" fill="none" opacity=".7" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="-52" cy="186" rx="22" ry="14" fill="url(#bochecha)"/><ellipse cx="54" cy="186" rx="20" ry="13" fill="url(#bochecha)"/>')
    # degradê raspado: raiz escura nas laterais e nuca
    for s in (-1, 1):
        p.append(f'<path d="M{s*96} 30 L{s*96} 130 C{s*84} 110 {s*76} 92 {s*64} 80 L{s*54} 30Z" fill="url(#fade)"/>')
    # barba curta: pelinhos + sombra de barba no maxilar e queixo
    barba = ('M-84 150 C-80 196 -54 238 -24 258 Q0 272 24 258 C54 238 80 196 84 150 '
             'C76 190 60 214 40 222 C30 214 16 210 0 212 C-16 210 -30 214 -40 222 C-60 214 -76 190 -84 150Z')
    p.append(f'<path d="{barba}" fill="{BARBA}" opacity=".28"/><path d="{barba}" fill="url(#pelinhos)"/>')
    p.append(f'<path d="M-14 240 C-8 256 8 256 14 240 C8 262 -8 262 -14 240Z" fill="{BARBA}" opacity=".75"/>')  # cavanhaque
    p.append('</g>')
    p.append(f'<path d="{R}" fill="none" {T()}/>')
    # ---------- cabelo: cachos curtos descoloridos, só no topo, raiz escura aparente
    topo = ('M-64 70 C-74 44 -70 18 -52 2 C-46 -12 -30 -20 -16 -16 C-6 -26 10 -28 22 -20 '
            'C36 -24 52 -14 58 0 C72 12 76 36 66 64 C54 50 34 42 10 42 C-18 40 -44 50 -64 70Z')
    p.append(f'<path d="{topo}" fill="{CAB}" {T()}/>')
    p.append(f'<path d="M-62 66 C-44 50 -18 42 10 42 C34 42 54 50 66 64 C56 56 34 50 10 50 C-16 50 -40 56 -62 66Z" fill="{RAIZ}" opacity=".7"/>')
    random.seed(11)
    cachos = [(-48, 30), (-30, 8), (-8, -4), (16, -6), (38, 6), (54, 28), (-38, 50), (-16, 28), (8, 22), (30, 30), (-56, 10), (46, 46), (-22, 2), (24, 10)]
    for x, y in cachos:
        r = random.uniform(8, 11)
        p.append(f'<path d="M{x-r} {y+2} C{x-r} {y-r*1.1} {x+r} {y-r*1.1} {x+r} {y+1} C{x+r*0.6} {y+r*0.5} {x-r*0.2} {y+r*0.4} {x-r*0.1} {y-r*0.1}" '
                 f'fill="{CAB_S}" opacity=".55" stroke="{CAB_S}" stroke-width="{sw*0.5:.2f}"/>')
        p.append(f'<path d="M{x-r*0.6} {y-r*0.4} C{x-r*0.2} {y-r*0.9} {x+r*0.4} {y-r*0.8} {x+r*0.6} {y-r*0.3}" {F(0.4, CAB_L)}/>')
    p.append(f'<path d="{topo}" fill="none" {T()}/>')
    # risca raspada (desenho próprio) na lateral
    p.append(f'<path d="M-90 92 L-70 76 M-88 104 L-74 92" stroke="{PELE_L}" stroke-width="{sw*0.55:.2f}" stroke-linecap="round"/>')

    # ---------- expressão
    E = dict(sorriso=(-3, 3, 'meio', 'sorriso'), ironia=(-12, 6, 'meio', 'lado'),
             choro=(10, 10, 'fechado', 'choro'), grito=(-14, -14, 'aberto', 'grito'))[expr]
    for i, s in enumerate((-1, 1)):
        dy = E[i]; cx, cy = s * 42, 128
        # sobrancelha desenhada (fina por dentro, grossa no arco, com cauda)
        if expr == 'choro':
            sob = f'M{s*16} {98+dy-16} C{s*30} {92+dy-4} {s*52} {92+dy} {s*72} {104+dy*0.3} L{s*70} {110+dy*0.3} C{s*52} {100+dy} {s*32} {100+dy-6} {s*16} {106+dy-16}Z'
        else:
            sob = f'M{s*16} {104+dy} C{s*30} {92+dy} {s*52} {88+dy} {s*72} {98+dy*0.4} L{s*70} {106+dy*0.4} C{s*52} {98+dy} {s*32} {100+dy} {s*18} {110+dy}Z'
        p.append(f'<path d="{sob}" fill="{K}"/>')
        # sombra do arco orbital e olheira
        p.append(f'<path d="M{cx-24} {cy-6} Q{cx} {cy-22} {cx+24} {cy-6} Q{cx} {cy-12} {cx-24} {cy-6}Z" fill="{PELE_S}" opacity=".8"/>')
        p.append(f'<path d="M{cx-18} {cy+12} Q{cx} {cy+20} {cx+18} {cy+11}" {F(0.35, PELE_SS, .8)}/>')
        if E[2] == 'fechado':
            p.append(f'<path d="M{cx-20} {cy+2} Q{cx} {cy+12} {cx+20} {cy+2}" {F(0.9)}/>')
            p.append(f'<path d="M{cx-14} {cy-6} Q{cx} {cy-2} {cx+14} {cy-6}" {F(0.4)}/>')
        else:
            ab = 13 if E[2] == 'aberto' else 9
            olho = f'M{cx-20} {cy+2} C{cx-12} {cy-ab} {cx+10} {cy-ab-1} {cx+21} {cy} C{cx+10} {cy+ab*0.75} {cx-10} {cy+ab*0.75} {cx-20} {cy+2}Z'
            p.append(f'<path d="{olho}" fill="#fff"/>')
            p.append(f'<clipPath id="o{expr}{s}"><path d="{olho}"/></clipPath>')
            p.append(f'<g clip-path="url(#o{expr}{s})"><circle cx="{cx-s*1}" cy="{cy}" r="5.2" fill="{K}"/>'
                     f'<path d="M{cx-22} {cy-ab} L{cx+22} {cy-ab} L{cx+22} {cy-ab*0.2 if E[2]=="meio" else cy-ab} L{cx-22} {cy-ab*0.2 if E[2]=="meio" else cy-ab}Z" fill="{PELE_S}"/></g>')
            p.append(f'<path d="M{cx-21} {cy+2} C{cx-12} {cy-ab-(0 if E[2]=="aberto" else -ab*0.6)} {cx+10} {cy-ab-(0 if E[2]=="aberto" else -ab*0.6)} {cx+22} {cy-1}" {F(1.0)}/>')
            p.append(f'<path d="M{cx-14} {cy+8} Q{cx} {cy+11} {cx+14} {cy+6}" {F(0.35)}/>')
            p.append(f'<path d="M{cx+s*22} {cy-1} l{s*5} -3" {F(0.6)}/>')  # cílio de canto
    # nariz: ponte, ponta larga, asas e narinas
    p.append(f'<path d="M-6 124 C-8 146 -12 160 -20 172 C-26 182 -22 192 -12 192 C-6 196 6 196 12 192 C22 192 26 182 20 172" {F(0.6)}/>')
    p.append(f'<path d="M-14 186 q4 -4 8 0 M6 186 q4 -4 8 0" {F(0.45)}/>')
    p.append(f'<path d="M14 168 C24 176 26 188 14 194 C20 186 20 176 14 168Z" fill="{PELE_S}"/>')
    # sulco nasolabial e filtro
    p.append(f'<path d="M-24 190 C-34 204 -38 216 -36 226 M24 190 C34 204 38 216 36 226" {F(0.35, PELE_SS, .9)}/>')
    p.append(f'<path d="M-5 198 l-1 10 M5 198 l1 10" {F(0.3, PELE_SS, .8)}/>')
    # bigode ralo
    p.append(f'<path d="M-30 210 C-16 200 16 200 30 210 C16 206 -16 206 -30 210Z" fill="{BARBA}" opacity=".7"/>')
    # boca
    b = E[3]
    if b == 'sorriso':
        p.append(f'<path d="M-30 216 C-14 222 14 222 32 212 C28 236 12 246 0 246 C-14 246 -28 236 -30 216Z" fill="#3b1414" {T(0.7)}/>')
        p.append(f'<path d="M-28 217 C-12 223 14 223 31 213 L29 222 C12 230 -12 230 -27 224Z" fill="#fff"/>')
        p.append(f'<path d="M-14 222 l0 6 M-2 224 l0 7 M10 223 l0 6 M20 220 l0 5" {F(0.3)}/>')
        p.append(f'<path d="M-18 240 C-8 246 8 246 18 238 C10 250 -10 252 -18 240Z" fill="{LAB}"/>')
        p.append(f'<path d="M-34 214 q-4 -2 -6 -6 M34 210 q4 -2 5 -7" {F(0.4)}/>')  # cantos
    elif b == 'lado':
        p.append(f'<path d="M-24 222 C-8 226 12 222 32 206" {F(0.85)}/>')
        p.append(f'<path d="M-20 222 C-6 214 12 212 26 210 C12 218 -6 222 -20 222Z" fill="{LAB_S}"/>')
        p.append(f'<path d="M-14 226 C-2 236 14 232 22 222 C14 236 -6 240 -14 226Z" fill="{LAB}"/>')
        p.append(f'<path d="M34 204 q4 -2 5 -6" {F(0.4)}/>')
    elif b == 'choro':
        p.append(f'<path d="M-32 234 C-20 210 20 210 32 234 C14 226 -14 226 -32 234Z" fill="#3b1414" {T(0.7)}/>')
        p.append(f'<path d="M-24 226 C-10 216 10 216 24 226 L22 230 C10 222 -10 222 -22 230Z" fill="#fff"/>')
        p.append(f'<path d="M-24 238 C-10 244 10 244 24 238 C10 250 -10 250 -24 238Z" fill="{LAB}"/>')
        for s in (-1, 1):
            p.append(f'<path d="M{s*40} 140 C{s*34} 168 {s*48} 196 {s*40} 222 C{s*30} 200 {s*36} 168 {s*40} 140Z" fill="#9fdcf5" {T(0.35)}/>')
            p.append(f'<path d="M{s*38} 150 l0 20" stroke="#fff" stroke-width="2" opacity=".8"/>')
    else:
        p.append(f'<path d="M-32 208 C-16 202 16 202 32 208 C36 240 18 260 0 260 C-18 260 -36 240 -32 208Z" fill="#3b1414" {T(0.7)}/>')
        p.append(f'<path d="M-28 210 C-12 205 12 205 28 210 L26 220 C10 216 -10 216 -26 220Z" fill="#fff"/>')
        p.append(f'<path d="M-18 250 C-8 238 8 238 18 250 C8 258 -8 258 -18 250Z" fill="#c4545a"/>')
    return '\n'.join(p)


def corpo(sw=3.4):
    """Corpo em px de tela, contrapposto leve; ombro ≈ y 228."""
    T = lambda w=1.0: f'stroke="{K}" stroke-width="{sw*w:.2f}" stroke-linejoin="round" stroke-linecap="round"'
    F = lambda w=0.5, c=K: f'stroke="{c}" stroke-width="{sw*w:.2f}" stroke-linecap="round" fill="none"'
    p = []
    # pernas (coxa sai do short, panturrilha marcada) — perna esq. de apoio
    pernas = {-1: 'M-50 590 C-52 650 -48 700 -44 740 C-40 780 -44 820 -40 862 L-16 862 C-16 820 -10 780 -12 740 C-14 700 -8 650 -8 590Z',
              1: 'M10 590 C14 650 22 700 26 744 C34 784 36 820 44 858 L68 856 C60 820 58 782 54 742 C50 700 50 650 50 590Z'}
    for s, d in pernas.items():
        p.append(f'<path d="{d}" fill="{PELE}" {T()}/>')
    p.append(f'<path d="M-28 708 q8 6 14 0 M36 712 q8 6 14 0 M-44 760 c6 14 6 30 2 44 M28 764 c8 14 10 28 8 40" {F(0.4)}/>')
    p.append(f'<path d="M30 600 C40 680 52 760 62 856 L68 856 C60 780 54 690 50 600Z" fill="{PELE_S}"/>')
    # meias e tênis
    p.append(f'<path d="M-42 836 L-14 836 L-14 868 L-42 868Z M42 832 L66 830 L70 862 L44 864Z" fill="#fff" {T()}/>')
    p.append(f'<path d="M-46 864 L-12 864 C10 868 24 884 20 900 L-48 900Z" fill="#f4f2ee" {T()}/>')
    p.append(f'<path d="M40 860 L72 858 C94 862 108 878 106 894 L40 896Z" fill="#f4f2ee" {T()}/>')
    p.append(f'<path d="M-48 892 L20 892 M40 888 L106 886 M-30 870 l6 8 M-22 868 l6 8 M54 864 l6 8 M62 862 l6 8" {F(0.45)}/>')
    p.append(f'<path d="M-48 892 L20 892 L20 900 L-48 900Z M40 888 L106 886 L106 894 L40 896Z" fill="#c9c5bd"/>')
    # short com cordão, bolso e dobras
    sh = 'M-66 448 L64 448 C66 500 70 560 72 604 L6 608 L0 530 L-6 608 L-74 604 C-72 560 -68 500 -66 448Z'
    p.append(f'<path d="{sh}" fill="#7d8088"/>')
    p.append(f'<path d="M34 460 C40 520 48 570 50 606 L72 604 C70 560 66 500 64 448Z" fill="#62656c"/>')
    p.append(f'<path d="M-6 470 c-6 20 -10 36 -6 50 M-50 470 c8 10 14 24 14 40 M-40 590 l16 -10 M20 586 l14 8" {F(0.4, "#4e5056")}/>')
    p.append(f'<path d="M-4 456 c-6 12 -4 24 2 28 M4 456 c6 12 4 24 -2 28" {F(0.4, "#eee")}/>')
    p.append(f'<path d="{sh}" fill="none" {T()}/>')
    # braços: dir. relaxado, esq. levemente dobrado com mão no bolso imaginado
    bracos = {-1: 'M-86 246 C-104 300 -110 360 -104 420 C-102 452 -100 480 -98 508 L-76 508 C-78 476 -80 448 -80 420 C-84 360 -76 304 -66 270Z',
              1: 'M86 246 C102 300 110 350 116 392 C120 430 112 470 104 504 L84 500 C90 468 96 432 94 398 C88 356 76 304 66 270Z'}
    for s, d in bracos.items():
        p.append(f'<path d="{d}" fill="{PELE}" {T()}/>')
    p.append(f'<path d="M-104 330 C-100 380 -96 440 -98 506 L-88 506 C-92 440 -96 380 -94 330Z" fill="{PELE_S}" opacity=".7"/>')
    # tatuagens de braço (traço fino, desenhos próprios)
    p.append(f'<path d="M-100 392 c8 -6 16 0 12 8 c-4 8 -14 4 -12 -4 M-98 420 l14 2 M-96 436 c4 -6 12 -6 14 2 M-96 456 l10 8 M-94 478 c6 4 10 4 14 0 '
             f'M98 380 c6 8 14 6 14 -2 M100 404 l10 -4 M98 424 c8 0 12 6 8 12 M96 450 c6 -2 10 2 10 8 M94 474 l12 4" {F(0.35)}/>')
    # mãos grandes (4 dedos + polegar)
    for s, (x, y) in {-1: (-87, 506), 1: (94, 502)}.items():
        p.append(f'<path d="M{x-14} {y} C{x-18} {y+20} {x-16} {y+44} {x-4} {y+56} C{x+6} {y+62} {x+18} {y+56} {x+18} {y+36} L{x+14} {y}Z" fill="{PELE}" {T()}/>')
        p.append(f'<path d="M{x-8} {y+30} l-1 22 M{x+1} {y+32} l0 24 M{x+10} {y+30} l1 20 M{x-10} {y+26} q8 4 22 0" {F(0.4)}/>')
        p.append(f'<path d="M{x+s*15} {y+6} C{x+s*26} {y+14} {x+s*26} {y+30} {x+s*16} {y+36}" fill="{PELE}" {T()}/>')
    # camiseta preta, ombros caídos, caimento reto, gola V com faixa e dobras
    cam = 'M-40 214 C-62 220 -84 230 -92 246 L-112 318 L-80 326 L-70 296 C-70 360 -70 410 -70 470 L70 470 C70 410 70 360 70 296 L80 326 L112 318 L92 246 C84 230 62 220 40 214 L0 256Z'
    p.append(f'<path d="{cam}" fill="#222226"/>')
    p.append(f'<path d="M30 270 C40 340 44 410 46 470 L70 470 L70 296 L80 326 L112 318 L92 246 C84 230 62 220 40 214Z" fill="#141417"/>')
    p.append(f'<path d="M-60 250 C-40 262 -30 264 -22 262 M-56 340 C-40 350 -30 352 -18 346 M-50 420 c10 6 22 8 34 4 M20 300 c-6 20 -6 40 0 56" stroke="#3c3c44" stroke-width="{sw*0.6:.2f}" fill="none" stroke-linecap="round"/>')
    p.append(f'<path d="M-80 318 L-70 296 M80 318 L70 296" {F(0.5, "#3c3c44")}/>')
    p.append(f'<path d="M-40 214 L0 256 L40 214 L32 212 L0 244 L-32 212Z" fill="#33333a" {T(0.8)}/>')
    p.append(f'<path d="{cam}" fill="none" {T()}/>')
    return '\n'.join(p)


def folha():
    W, H = 1920, 1080
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs()]
    s.append('<rect width="100%" height="100%" fill="#ece3d5"/>')
    s.append('<rect width="1920" height="70" fill="#231812"/>')
    s.append('<text x="40" y="47" font-family="Arial Black,Arial" font-weight="900" font-size="34" fill="#ecd08c">NEY v2 · desenhado em vetor por código (sem IA)</text>')
    cx = 340
    s.append(f'<ellipse cx="{cx+20}" cy="1000" rx="130" ry="14" fill="#000" opacity=".14"/>')
    s.append(f'<g transform="translate({cx},102)">{corpo()}<g transform="translate(0,92) scale(0.47) rotate(-2)">{cabeca("sorriso", sw=7.2)}</g></g>')
    s.append(f'<g transform="translate(990,160) scale(1.6)">{cabeca("sorriso", sw=4.0)}</g>')
    s.append('<text x="990" y="700" text-anchor="middle" font-family="Arial" font-weight="700" font-size="26" fill="#231812">close · sorriso convencido</text>')
    for ex, nome, x, y in [('ironia', 'ironia', 1530, 120), ('choro', 'choro', 1790, 120), ('grito', 'grito / gol', 1660, 600)]:
        s.append(f'<g transform="translate({x},{y}) scale(0.78)">{cabeca(ex, sw=5.4)}</g>')
        s.append(f'<text x="{x}" y="{y+330}" text-anchor="middle" font-family="Arial" font-weight="700" font-size="22" fill="#231812">{nome}</text>')
    s.append('</svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    svg = os.path.join(SAIDA, 'ney_v2.svg'); png = os.path.join(SAIDA, 'ney_v2.png')
    open(svg, 'w').write(folha())
    js = textwrap.dedent(f"""
      const {{chromium}} = require('playwright');
      (async () => {{ const b = await chromium.launch(); const pg = await b.newPage({{viewport:{{width:1920,height:1080}}}});
        await pg.goto('file://{svg}'); await pg.screenshot({{path:'{png}'}}); await b.close(); }})();""")
    subprocess.run(['node', '-e', js], check=True)
    print(png)
