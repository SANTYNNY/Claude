#!/usr/bin/env python3
"""Embute texturas reais (cerebro/7-motor/texturas-reais) num arquivo JS como data URI.
Uso: python3 embutir_texturas.py <saida.js> lama tabuas casca ...
Gera: const TXR_DADOS={lama:{diff:'data:...',nor:'...',rough:'...'},...};"""
import base64, pathlib, sys
D = pathlib.Path(__file__).resolve().parents[1] / 'texturas-reais'
if len(sys.argv) < 3:
    sys.exit(__doc__)
out, nomes = sys.argv[1], sys.argv[2:]
partes = []
for n in nomes:
    m = []
    for k in ('diff', 'nor', 'rough'):
        f = D / f'{n}_{k}.jpg'
        if not f.exists():
            sys.exit(f'falta {f}')
        m.append(f"{k}:'data:image/jpeg;base64,{base64.b64encode(f.read_bytes()).decode()}'")
    partes.append(f"{n}:{{{','.join(m)}}}")
pathlib.Path(out).write_text('/* texturas reais CC0 (Poly Haven), geradas por embutir_texturas.py */\nconst TXR_DADOS={' + ',\n'.join(partes) + '};\n')
print('ok', out, round(pathlib.Path(out).stat().st_size / 1e6, 1), 'MB')
