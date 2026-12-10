from PIL import Image, ImageDraw
import copy
from personagens import *
img = Image.new('RGB', (3840, 2160), (239, 231, 195)); d = ImageDraw.Draw(img)
f = ImageFont = None
from PIL import ImageFont
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 70)
for i, fis in enumerate(['magro', 'atleta', 'forte', 'barriga']):
    c = copy.copy(TIQUINHO); c.fisico = fis
    c.desenhar(d, 520 + i * 930, 400, 290, {'face': 0.15})
    d.text((520 + i * 930, 2080), fis.upper(), fill=(40, 30, 25), font=fn, anchor='mm')
img.resize((1920, 1080), Image.LANCZOS).save('/tmp/claude-0/s/494731799979/scratchpad/corpos.jpg', quality=88)
