"""Recorta pessoas do fundo (PNG transparente). Uso: python3 -I recortar.py u2net_human_seg entrada1.jpg saida1.png [entrada2 saida2 ...]
Para objetos/escudos sem pessoa use o modelo 'u2net' ou 'isnet-general-use'."""
import sys
from rembg import remove, new_session
from PIL import Image
s = new_session(sys.argv[1])
for src, dst in zip(sys.argv[2::2], sys.argv[3::2]):
    im = Image.open(src).convert('RGB'); remove(im, session=s, post_process_mask=True).save(dst); print(dst)
