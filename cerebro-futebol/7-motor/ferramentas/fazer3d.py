"""Prepara fotos para o efeito 3D (2.5D) do Canetando: pessoa recortada na frente + fundo sem a pessoa.
Uso: python3 -I fazer3d.py <pasta_saida> foto1.jpg [foto2.jpg ...] [--modelo u2net]
Gera, para cada foto <nome>: <nome>.png (recorte), <nome>_frente.png (RGBA no tamanho original)
e <nome>_fundo.jpg (pessoa apagada por inpaint TELEA em meia resolução)."""
import sys, os
import numpy as np, cv2
from rembg import remove, new_session
from PIL import Image

args = [a for a in sys.argv[1:] if not a.startswith('--')]
modelo = 'u2net_human_seg'
if '--modelo' in sys.argv: modelo = sys.argv[sys.argv.index('--modelo') + 1]; args.remove(modelo)
saida, fotos = args[0], args[1:]
os.makedirs(saida, exist_ok=True)
s = new_session(modelo)
for p in fotos:
    n = os.path.splitext(os.path.basename(p))[0]
    im = Image.open(p).convert('RGB')
    cut = np.array(remove(im, session=s, post_process_mask=True))
    rgb = np.array(im)
    a = cut[..., 3]
    Image.fromarray(cut).save(os.path.join(saida, n + '.png'))
    fr = np.dstack([rgb, a]); Image.fromarray(fr).save(os.path.join(saida, n + '_frente.png'))
    m = (a > 20).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((25, 25), np.uint8))
    h, w = m.shape
    sm = cv2.resize(rgb, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    mm = cv2.resize(m, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST)
    pint = cv2.inpaint(cv2.cvtColor(sm, cv2.COLOR_RGB2BGR), mm, 9, cv2.INPAINT_TELEA)
    pint = cv2.cvtColor(cv2.resize(pint, (w, h), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)
    k = cv2.GaussianBlur(m, (0, 0), 6)[..., None].astype(np.float32) / 255
    fundo = (rgb * (1 - k) + pint * k).astype(np.uint8)
    Image.fromarray(fundo).save(os.path.join(saida, n + '_fundo.jpg'), quality=92)
    print(n, 'pessoa %.0f%%' % (100 * (a > 20).mean()))
