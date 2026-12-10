"""Neymar desenhado à mão em vetor (SVG), sem IA, no molde Champions.

Caricatura própria: não copia o desenho de nenhuma série.
Gera  elenco/ney-desenhado/ney_folha.svg  e  .png  (via Chromium).
Uso: python3 desenhar_ney.py
"""
import os, subprocess, textwrap

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'elenco', 'ney-desenhado')

TRACO = '#231812'
PELE = '#c08e68'; PELE_S = '#a2734f'
CAB = '#efd58e'; CAB_S = '#cfa955'; CAB_RAIZ = '#6b5238'
BARBA = '#3b2a1f'
LABIO = '#9b5a4a'
CAMISA = '#1f1f22'; CAMISA_S = '#141416'
SHORT = '#7c7f86'; SHORT_S = '#61646b'
TENIS = '#f4f2ee'


def cabeca(expr='sorriso', sw=7):
    """Cabeça em coordenadas locais: centro x=0, topo do crânio y=0, queixo y=262."""
    t = f'stroke="{TRACO}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
    fino = f'stroke="{TRACO}" stroke-width="{sw*0.55:.2f}" stroke-linecap="round" fill="none"'
    p = []
    # pescoço + tatuagem
    p.append(f'<path d="M-34 205 L-38 300 L38 300 L34 205 Z" fill="{PELE}" {t}/>')
    p.append(f'<path d="M-34 236 Q0 262 34 236 L34 250 Q0 276 -34 250Z" fill="{PELE_S}" opacity=".8"/>')
    p.append(f'<path d="M14 262 q8 -10 16 0 q-8 10 -16 0 M18 276 l8 8 M-24 268 c4 -8 10 -8 12 0" {fino}/>')
    # orelhas (C) + brinco
    for s in (-1, 1):
        p.append(f'<path d="M{s*86} 108 C{s*118} 96 {s*122} 150 {s*86} 168" fill="{PELE}" {t}/>')
        p.append(f'<path d="M{s*92} 122 C{s*106} 122 {s*106} 146 {s*92} 152" {fino}/>')
        p.append(f'<circle cx="{s*97}" cy="170" r="{6}" fill="#eef6ff" {t.replace(str(sw), f"{sw*0.5:.2f}")}/>')
    # rosto
    rosto = 'M-88 92 C-92 160 -82 208 -52 238 Q-22 264 0 264 Q22 264 52 238 C82 208 92 160 88 92 C84 32 50 6 0 6 C-50 6 -84 32 -88 92Z'
    p.append(f'<path d="{rosto}" fill="{PELE}" {t}/>')
    # sombra chapada lateral (cel 2 tons)
    p.append(f'<path d="M50 30 C84 50 90 100 88 150 C86 200 70 226 52 238 C70 190 72 120 50 30Z" fill="{PELE_S}" opacity=".55"/>')
    # degradê raspado nas laterais
    for s in (-1, 1):
        p.append(f'<path d="M{s*88} 92 C{s*86} 60 {s*74} 38 {s*56} 26 L{s*50} 70 C{s*62} 78 {s*80} 96 {s*86} 120Z" fill="{CAB_RAIZ}" opacity=".45"/>')
    # barba curta (queixo + maxilar) e bigode
    p.append(f'<path d="M-84 168 C-78 214 -40 256 0 258 C40 256 78 214 84 168 C76 206 50 236 26 240 L18 232 Q0 238 -18 232 L-26 240 C-50 236 -76 206 -84 168Z" fill="{BARBA}"/>')
    p.append(f'<path d="M-30 204 Q0 192 30 204 Q16 198 0 200 Q-16 198 -30 204Z" fill="{BARBA}" stroke="{BARBA}" stroke-width="5"/>')
    p.append(f'<path d="{rosto}" fill="none" {t}/>')
    # cabelo: topete descolorido de cachos
    cab = ('M-60 74 C-74 40 -66 6 -40 -10 C-36 -30 -14 -40 2 -30 C16 -44 44 -36 48 -16 '
           'C70 -10 78 22 66 46 C72 60 66 74 60 78 C44 52 24 44 0 46 C-24 46 -44 54 -60 74Z')
    p.append(f'<path d="{cab}" fill="{CAB}" {t}/>')
    for x, y, r in [(-40, 10, 13), (-14, -8, 13), (14, -10, 13), (40, 6, 12), (-24, 30, 11), (6, 22, 12), (34, 32, 11), (54, 40, 9)]:
        p.append(f'<path d="M{x-r} {y} a{r} {r} 0 1 1 {r} {r*0.95}" stroke="{CAB_S}" stroke-width="{sw*0.75:.2f}" fill="none" stroke-linecap="round"/>')
    # risca raspada no degradê (lado esquerdo)
    p.append(f'<path d="M-82 96 L-62 82" stroke="{PELE}" stroke-width="{sw*0.6:.2f}" stroke-linecap="round"/>')

    # ---- expressão ----
    E = dict(
        sorriso=dict(sob=(-4, 4), olho='meio', boca='sorriso', lag=False),
        choro=dict(sob=(14, 14), olho='fechado', boca='choro', lag=True),
        grito=dict(sob=(-12, -12), olho='aberto', boca='grito', lag=False),
        ironia=dict(sob=(-10, 8), olho='meio', boca='lado', lag=False),
    )[expr]
    for i, s in enumerate((-1, 1)):
        dy = E['sob'][i]
        # sobrancelha grossa (faixa)
        inn = 14 if expr != 'choro' else 4
        p.append(f'<path d="M{s*20} {100+dy+(-inn if expr=="choro" else 0)} Q{s*46} {88+dy} {s*72} {98+dy*0.4} L{s*70} {108+dy*0.4} Q{s*46} {100+dy} {s*20} {112+dy+(-inn if expr=="choro" else 0)}Z" fill="{TRACO}"/>')
        cx, cy = s*44, 134
        if E['olho'] == 'fechado':
            p.append(f'<path d="M{cx-18} {cy} Q{cx} {cy+10} {cx+18} {cy}" stroke="{TRACO}" stroke-width="{sw*0.9:.2f}" fill="none" stroke-linecap="round"/>')
        else:
            ry = 12 if E['olho'] == 'aberto' else 9
            p.append(f'<path d="M{cx-20} {cy} Q{cx} {cy-ry*1.6} {cx+20} {cy} Q{cx} {cy+ry*0.9} {cx-20} {cy}Z" fill="#ffffff" {t.replace(str(sw), f"{sw*0.55:.2f}")}/>')
            p.append(f'<circle cx="{cx + s*-2}" cy="{cy-1}" r="4.6" fill="{TRACO}"/>')
            if E['olho'] == 'meio':  # pálpebra pesada (ar convencido)
                p.append(f'<path d="M{cx-21} {cy-2} Q{cx} {cy-12} {cx+21} {cy-2}" stroke="{TRACO}" stroke-width="{sw*1.0:.2f}" fill="none" stroke-linecap="round"/>')
            else:
                p.append(f'<path d="M{cx-21} {cy} Q{cx} {cy-ry*1.7} {cx+21} {cy}" stroke="{TRACO}" stroke-width="{sw*0.9:.2f}" fill="none" stroke-linecap="round"/>')
    # nariz em J
    p.append(f'<path d="M4 132 C8 158 20 172 14 182 Q4 190 -10 184" {fino.replace(f"{sw*0.55:.2f}", f"{sw*0.7:.2f}")}/>')
    # boca
    if E['boca'] == 'sorriso':
        p.append(f'<path d="M-26 214 Q4 236 32 210 Q28 226 2 230 Q-20 230 -26 214Z" fill="#ffffff" {t.replace(str(sw), f"{sw*0.6:.2f}")}/>')
        p.append(f'<path d="M-26 214 Q4 220 32 210" {fino}/>')
        p.append(f'<path d="M-12 238 Q2 242 16 237" stroke="{LABIO}" stroke-width="{sw*0.6:.2f}" fill="none"/>')
    elif E['boca'] == 'lado':
        p.append(f'<path d="M-20 222 Q8 224 30 208" stroke="{TRACO}" stroke-width="{sw*0.8:.2f}" fill="none" stroke-linecap="round"/>')
        p.append(f'<path d="M-4 234 Q8 236 18 230" stroke="{LABIO}" stroke-width="{sw*0.6:.2f}" fill="none"/>')
    elif E['boca'] == 'choro':
        p.append(f'<path d="M-30 228 Q0 196 30 228 Q0 220 -30 228Z" fill="#4a1a18" {t.replace(str(sw), f"{sw*0.7:.2f}")}/>')
        p.append(f'<path d="M-22 220 Q0 206 22 220 L20 224 Q0 214 -20 224Z" fill="#ffffff"/>')
    else:  # grito
        p.append(f'<path d="M-30 206 Q0 200 30 206 Q34 244 0 252 Q-34 244 -30 206Z" fill="#4a1a18" {t.replace(str(sw), f"{sw*0.7:.2f}")}/>')
        p.append(f'<path d="M-26 208 Q0 204 26 208 L24 218 Q0 214 -24 218Z" fill="#ffffff"/>')
        p.append(f'<path d="M-16 244 Q0 232 16 244 Q0 250 -16 244Z" fill="#c4545a"/>')
    if E['lag']:
        for s in (-1, 1):
            p.append(f'<path d="M{s*44} 144 C{s*40} 170 {s*52} 196 {s*44} 214 C{s*36} 196 {s*46} 170 {s*44} 144Z" fill="#8fd0f0" {t.replace(str(sw), f"{sw*0.4:.2f}")}/>')
    return '\n'.join(p)


def corpo(sw=3.5):
    """Corpo inteiro em px de tela; cabeça desenhada por cima. Ombro em y=215."""
    t = f'stroke="{TRACO}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
    fino = f'stroke="{TRACO}" stroke-width="{sw*0.55:.2f}" fill="none" stroke-linecap="round"'
    p = []
    # pernas finas
    for s in (-1, 1):
        p.append(f'<path d="M{s*14} 560 L{s*16} 860 L{s*40} 860 L{s*44} 560Z" fill="{PELE}" {t}/>')
        p.append(f'<path d="M{s*20} 700 q{s*8} 6 {s*16} 0" {fino}/>')  # joelho
        p.append(f'<path d="M{s*16} 820 L{s*40} 820 L{s*40} 864 L{s*16} 864Z" fill="#ffffff" {t}/>')  # meia
        # tênis
        p.append(f'<path d="M{s*10} 862 L{s*44} 862 C{s*72} 868 {s*80} 886 {s*76} 898 L{s*8} 898 Z" fill="{TENIS}" {t}/>')
        p.append(f'<path d="M{s*8} 890 L{s*76} 890" {fino}/>')
    # short
    p.append(f'<path d="M-62 452 L62 452 L70 600 L4 600 L0 520 L-4 600 L-70 600Z" fill="{SHORT}" {t}/>')
    p.append(f'<path d="M30 470 L40 596 L70 600 L62 452Z" fill="{SHORT_S}"/>')
    p.append(f'<path d="M-62 452 L62 452 L70 600 L4 600 L0 520 L-4 600 L-70 600Z" fill="none" {t}/>')
    # braços (pele) com tatuagem, mão grande
    for s in (-1, 1):
        p.append(f'<path d="M{s*78} 262 C{s*96} 340 {s*102} 420 {s*98} 500 L{s*76} 500 C{s*80} 420 {s*74} 350 {s*60} 280Z" fill="{PELE}" {t}/>')
        p.append(f'<path d="M{s*84} 400 l{s*10} 8 M{s*80} 420 c{s*6} -6 {s*12} -2 {s*12} 6 M{s*82} 446 l{s*12} 0 M{s*86} 470 q{s*6} 6 {s*10} 0" {fino}/>')
        # mão: palma + 4 dedos + polegar
        p.append(f'<path d="M{s*74} 496 C{s*70} 520 {s*72} 548 {s*86} 556 C{s*100} 560 {s*110} 546 {s*108} 520 L{s*104} 496Z" fill="{PELE}" {t}/>')
        p.append(f'<path d="M{s*82} 530 l0 20 M{s*92} 532 l0 22 M{s*101} 530 l0 18" {fino}/>')
        p.append(f'<path d="M{s*74} 506 C{s*64} 514 {s*64} 528 {s*72} 534" fill="{PELE}" {t}/>')
    # camiseta preta, caimento reto, gola V
    cam = 'M-36 208 L-82 226 L-104 300 L-74 310 L-64 282 L-66 470 L66 470 L64 282 L74 310 L104 300 L82 226 L36 208 L0 246Z'
    p.append(f'<path d="{cam}" fill="{CAMISA}" {t}/>')
    p.append(f'<path d="M30 260 L44 466 L66 470 L64 282 L74 310 L104 300 L82 226 L36 208Z" fill="{CAMISA_S}"/>')
    p.append(f'<path d="M-36 208 L0 246 L36 208 L30 206 L0 236 L-30 206Z" fill="#2b2b30" {t}/>')
    p.append(f'<path d="{cam}" fill="none" {t}/>')
    p.append(f'<path d="M-40 380 q10 20 4 40 M40 330 q-8 16 -2 32" stroke="#3a3a40" stroke-width="{sw*0.6:.2f}" fill="none"/>')  # dobras
    return '\n'.join(p)


def folha():
    W, H = 1920, 1080
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    s.append('<rect width="100%" height="100%" fill="#efe7da"/>')
    s.append('<rect x="0" y="0" width="1920" height="70" fill="#231812"/>')
    s.append('<text x="40" y="47" font-family="Arial Black,Arial" font-weight="900" font-size="34" fill="#efd58e">NEY · desenhado à mão em vetor (sem IA)</text>')
    # corpo inteiro (cabeça 0,5 → ~131 px; corpo ≈ 7 cabeças)
    cx = 360
    s.append(f'<ellipse cx="{cx}" cy="1000" rx="120" ry="14" fill="#000" opacity=".15"/>')
    s.append(f'<g transform="translate({cx},100)">{corpo()}'
             f'<g transform="translate(0,82) scale(0.5)">{cabeca("sorriso", sw=7)}</g></g>')
    # close grande
    s.append(f'<g transform="translate(1000,170) scale(1.55)">{cabeca("sorriso", sw=4.2)}</g>')
    s.append('<text x="1000" y="680" text-anchor="middle" font-family="Arial" font-weight="700" font-size="26" fill="#231812">close · sorriso convencido</text>')
    # expressões
    for i, (ex, nome) in enumerate([('ironia', 'ironia'), ('choro', 'choro'), ('grito', 'grito / gol')]):
        x = 1520 + (i % 2) * 260 if i < 2 else 1650
        y = 120 if i < 2 else 600
        x = [1520, 1780, 1650][i]; y = [130, 130, 620][i]
        s.append(f'<g transform="translate({x},{y}) scale(0.78)">{cabeca(ex, sw=6)}</g>')
        s.append(f'<text x="{x}" y="{y+262*0.78+80}" text-anchor="middle" font-family="Arial" font-weight="700" font-size="22" fill="#231812">{nome}</text>')
    s.append('</svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    svg = os.path.join(SAIDA, 'ney_folha.svg'); png = os.path.join(SAIDA, 'ney_folha.png')
    open(svg, 'w').write(folha())
    js = textwrap.dedent(f"""
      const {{chromium}} = require('playwright');
      (async () => {{ const b = await chromium.launch(); const pg = await b.newPage({{viewport:{{width:1920,height:1080}}}});
        await pg.goto('file://{svg}'); await pg.screenshot({{path:'{png}'}}); await b.close(); }})();""")
    subprocess.run(['node', '-e', js], check=True)
    print(png)
