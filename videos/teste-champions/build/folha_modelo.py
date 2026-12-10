from PIL import Image, ImageDraw
from personagens import *
img = Image.new('RGB', (3840, 2160), (239, 231, 195)); d = ImageDraw.Draw(img)
h = 300
for i, (c, f) in enumerate([(CLOVIS, 0.3), (JUNINHO, -0.3), (DUDU, 0.0), (TIQUINHO, 0.4)]):
    c.desenhar(d, 500 + i * 900, 330, 255, {'face': f, 'boca': 'B04' if i % 2 else 'B01', 'brow': (0.03, -0.02) if i == 0 else (-0.02, 0),
                                         'mao_d': ((0.9, 0.2), 1, 'aponta') if i == 0 else ((0.72, 2.25), 1, 'aberta')})
img.resize((1920, 1080), Image.LANCZOS).save('/tmp/claude-0/s/494731799979/scratchpad/modelo.jpg', quality=88)
# rostos com as bocas
img = Image.new('RGB', (3840, 1100), (239, 231, 195)); d = ImageDraw.Draw(img)
for i, b in enumerate(['B01','B02','B03','B04','B05','B06','B07','B08','B09','B10']):
    CLOVIS.cabeca(Pen(d, 200 + i * 370, 300, 420), {'face': 0.2, 'boca': b})
    JUNINHO.cabeca(Pen(d, 200 + i * 370, 850, 300), {'face': -0.2, 'boca': b, 'lid': 0.5 if i == 3 else 0, 'look': (1, 0)})
img.resize((1920, 550), Image.LANCZOS).save('/tmp/claude-0/s/494731799979/scratchpad/bocas.jpg', quality=88)
