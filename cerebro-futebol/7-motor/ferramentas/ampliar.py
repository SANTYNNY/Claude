"""Amplia uma foto 4x com IA (Real-ESRGAN x4plus, ONNX) para capas e recortes com foto pequena.
Uso: python3 ampliar.py <entrada> <saida> [--recorte <png_com_alpha_original>] [--max 2]
  --recorte: aplica o alpha do recorte original (ampliado) na foto ampliada, gerando o PNG sem fundo.
  --max: fator final (padrão 4; 2 = reduz o resultado 4x pela metade, fica mais limpo).
Modelo: baixe uma vez em $MODELO_ESRGAN (padrão ~/.cache/esrgan.onnx):
  curl -L -o ~/.cache/esrgan.onnx https://huggingface.co/bukuroo/RealESRGAN-ONNX/resolve/main/realesrgan_x4plus-128.onnx"""
import os, sys, numpy as np, onnxruntime as ort
from PIL import Image
M = os.environ.get('MODELO_ESRGAN', os.path.expanduser('~/.cache/esrgan.onnx'))
T, O = 128, 12                     # bloco de entrada do modelo e sobreposição
def ampliar(img):
    s = ort.InferenceSession(M, providers=['CPUExecutionProvider'])
    a = np.array(img.convert('RGB')).astype(np.float32) / 255; h, w = a.shape[:2]
    p = np.pad(a, ((O, O + T), (O, O + T), (0, 0)), mode='reflect')
    out = np.zeros((h * 4, w * 4, 3), np.float32); passo = T - 2 * O
    for y in range(0, h, passo):
        for x in range(0, w, passo):
            bl = p[y:y + T, x:x + T].transpose(2, 0, 1)[None]
            r = s.run(None, {s.get_inputs()[0].name: bl})[0][0].transpose(1, 2, 0)
            r = r[O * 4:(T - O) * 4, O * 4:(T - O) * 4]
            hh, ww = min(passo * 4, h * 4 - y * 4), min(passo * 4, w * 4 - x * 4)
            out[y * 4:y * 4 + hh, x * 4:x * 4 + ww] = r[:hh, :ww]
    return Image.fromarray((np.clip(out, 0, 1) * 255).round().astype(np.uint8))
if __name__ == '__main__':
    ent, sai = sys.argv[1], sys.argv[2]; args = sys.argv[3:]
    fator = float(args[args.index('--max') + 1]) if '--max' in args else 4
    im = Image.open(ent).convert('RGB'); g = ampliar(im)
    if '--recorte' in args:
        al = Image.open(args[args.index('--recorte') + 1]).convert('RGBA').getchannel('A')
        if al.size != im.size: im_al = al.resize(im.size, Image.LANCZOS); al = im_al
        g = g.convert('RGBA'); g.putalpha(al.resize(g.size, Image.LANCZOS))
    if fator != 4: g = g.resize((int(im.width * fator), int(im.height * fator)), Image.LANCZOS)
    g.save(sai); print(sai, g.size)
