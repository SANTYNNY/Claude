import render as R
from PIL import Image
R.FUNDO_CONF = R.confessionario(Image.new('RGB', (R.W, R.H)))
ts = {'p1': [0.1, 1.5], 'p2': [0.9, 2.2], 'p3': [1.0, 4.0], 'p4': [2.0, 5.2], 'p5': [1.6], 'p6': [5.6, 11.0]}
ims = []
for pl in R.PLANOS:
    for t in ts[pl['nome']]:
        ims.append(R.quadro(pl, t).resize((640, 360)))
s = Image.new('RGB', (1280, 360 * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims): s.paste(im, ((i % 2) * 640, (i // 2) * 360))
s.save('/tmp/claude-0/s/494731799979/scratchpad/teste.jpg', quality=85)
print([ (p['nome'], round(p['dur'],2)) for p in R.PLANOS])
