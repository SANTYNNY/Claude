"""Renderiza o Ney v3 com fundo transparente e o compõe sobre uma placa 2D do episódio."""
import os, sys, subprocess, textwrap
from PIL import Image, ImageFilter
import desenhar_ney_v3 as N
from desenhar_ney_v2 import defs, cabeca

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, '..', 'elenco', 'ney-desenhado')
svg = os.path.join(OUT, 'ney_v3_recorte.svg'); png = os.path.join(OUT, 'ney_v3_recorte.png')
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="700" height="1080" viewBox="0 0 700 1080">', defs(),
     f'<g transform="translate(330,0)">{N.corpo()}<g transform="translate(-2,80) scale(0.65) rotate(-3)">{cabeca("sorriso", sw=N.SW/0.65)}</g></g></svg>']
open(svg, 'w').write('\n'.join(s))
js = textwrap.dedent(f"""const {{chromium}} = require('playwright');
(async () => {{ const b = await chromium.launch(); const pg = await b.newPage({{viewport:{{width:700,height:1080}}}});
await pg.goto('file://{svg}'); await pg.screenshot({{path:'{png}', omitBackground:true}}); await b.close(); }})();""")
subprocess.run(['node', '-e', js], check=True)

bg = Image.open(sys.argv[1]).convert('RGB').resize((1920, 1080))
ney = Image.open(png).convert('RGBA')
alt = int(sys.argv[2]) if len(sys.argv) > 2 else 760
ney = ney.resize((int(700 * alt / 1010), int(1080 * alt / 1010)), Image.LANCZOS)
x, pe = int(sys.argv[3]) if len(sys.argv) > 3 else 820, int(sys.argv[4]) if len(sys.argv) > 4 else 1000
y = pe - int(1006 * alt / 1010)
# sombra projetada no chão (elipse suave)
sh = Image.new('L', bg.size, 0)
from PIL import ImageDraw
ImageDraw.Draw(sh).ellipse((x + int(150*alt/1010), pe - 18, x + int(560*alt/1010), pe + 14), fill=120)
sh = sh.filter(ImageFilter.GaussianBlur(10))
bg.paste((20, 14, 10), (0, 0), sh)
bg.paste(ney, (x, y), ney)
bg.save(os.path.join(OUT, 'ney_v3_no_cenario.jpg'), quality=92)
print('ok')
