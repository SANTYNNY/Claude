# Gera indice.json (cada código da biblioteca → nome, descrição, documento, exemplo, imagem) lendo as tabelas dos documentos.
# Uso: python3 ferramentas/gerar_indice.py   (rodar na pasta cerebro-futebol)
import re, json, os, glob
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = {'E1': 24, 'E2': 24, 'E3': 24, 'L1': 60, 'L2': 60}
NOME = {'E1': 'E1_estilo', 'E2': 'E2_formacao', 'E3': 'E3_lances', 'L1': 'L1_champions', 'L2': 'L2_igor'}
QK = {}
for f in glob.glob(f'{RAIZ}/5-referencias/quadros-chave/*.jpg'):
    b = os.path.basename(f); v = b.split('_')[0]; q = int(re.search(r'q(\d+)', b).group(1))
    QK.setdefault(v, []).append((q / FPS[v], '5-referencias/quadros-chave/' + b))
def imagem(texto):
    m = re.search(r'\b(E[123]|L[12])\b[^|]*?(\d+):(\d+(?:[.,]\d+)?)', texto)
    if not m: return None
    v = m.group(1); t = int(m.group(2)) * 60 + float(m.group(3).replace(',', '.'))
    melhor = min(QK.get(v, []), key=lambda x: abs(x[0] - t), default=None)
    if melhor and abs(melhor[0] - t) <= 6: return melhor[1]
    return f'5-referencias/folhas-de-contato/{NOME[v]}/'
limpa = lambda s: re.sub(r'\*\*|`', '', s).strip()
idx = {}
for doc in sorted(glob.glob(f'{RAIZ}/[1-4]-*/*.md')):
    rel = os.path.relpath(doc, RAIZ); linhas = open(doc, encoding='utf-8').read().split('\n')
    cab = None
    for i, l in enumerate(linhas):
        if l.startswith('|') and not l.startswith('|---'):
            cel = [c.strip() for c in l.strip().strip('|').split('|')]
            m = re.fullmatch(r'`([A-Z]+-(?:\d+|[A-Z][A-Z0-9-]*))`', cel[0])
            if not m:
                cab = [limpa(c) for c in cel]; continue
            cod = m.group(1)
            campos = {(cab[j] if cab and j < len(cab) else f'col{j}'): limpa(c) for j, c in enumerate(cel[1:], 1)}
            nome = campos.pop(cab[1] if cab and len(cab) > 1 else 'col1', '')
            if cod.startswith('COR-'): campos['hex'] = nome; nome = cod[4:].replace('-', ' ').lower()
            ent = {'codigo': cod, 'nome': nome, 'documento': rel, **{k.lower(): v for k, v in campos.items()}}
            img = imagem(' '.join(cel)); ent['imagem'] = img
            idx.setdefault(cod, ent)
        m = re.match(r'### `([A-Z]+-\d+)` · (.+)', l)
        if m:
            cod = m.group(1); corpo = []
            for l2 in linhas[i + 1:]:
                if l2.startswith('#'): break
                if l2.strip(): corpo.append(limpa(l2.lstrip('- ')))
            idx.setdefault(cod, {'codigo': cod, 'nome': m.group(2).strip(), 'documento': rel,
                                 'descricao': ' '.join(corpo), 'imagem': imagem(' '.join(corpo))})
ordem = lambda c: (c.split('-')[0], int(c.split('-')[1]) if c.split('-')[1].isdigit() else 0, c)
saida = {'sobre': 'Índice da biblioteca de edição de futebol (cerebro-futebol). Cada código citado nos documentos, com nome, documento, campos da tabela e uma imagem de exemplo (quadro-chave mais próximo do tempo citado, ou a pasta de folhas de contato do vídeo).',
         'prefixos': {'FMT': 'formato e layout', 'TXT': 'letra e legenda', 'COR': 'token de cor', 'PAL': 'paleta', 'FLT': 'filtro/acabamento',
                      'GFX': 'elemento gráfico', 'CENA': 'tipo de cena/ambiente', 'MOV': 'movimento/animação', 'TR': 'transição',
                      'PES': 'personagem', 'EXP': 'expressão/gesto', 'SOM': 'trilha', 'SFX': 'efeito sonoro', 'VOZ': 'voz',
                      'GAN': 'gancho', 'EST': 'estrutura de roteiro', 'RET': 'recurso de retenção'},
         'total': len(idx), 'codigos': {c: idx[c] for c in sorted(idx, key=ordem)}}
json.dump(saida, open(f'{RAIZ}/indice.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(idx), dict(Counter(c.split('-')[0] for c in idx)))
