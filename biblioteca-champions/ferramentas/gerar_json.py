"""Gera biblioteca.json a partir das tabelas dos documentos .md (linhas que começam com um código CH-)."""
import re, json, glob, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cats = {}
for md in sorted(glob.glob(os.path.join(base, '[0-9][0-9]-*.md'))):
    for line in open(md, encoding='utf-8'):
        m = re.match(r'^\|\s*\**(CH-[A-Z]+-?\d+)\**\s*\|(.*)', line)
        if not m: continue
        code = m.group(1)
        cols = [c.strip().strip('*') for c in m.group(2).rstrip().rstrip('|').split('|')]
        pref = re.sub(r'-?\d+$', '', code)
        cats.setdefault(pref, {})[code] = {'colunas': cols, 'documento': os.path.basename(md)}
out = {'estilo': 'The Champions (2D chapado, 1920x1080, 24 fps)',
       'leia': 'LEIA-PRIMEIRO.md', 'categorias': cats,
       'episodios': sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(base, 'decupagem', '*.md')))}
json.dump(out, open(os.path.join(base, 'biblioteca.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in cats.items()})
