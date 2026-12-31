#!/usr/bin/env python3
"""Técnica 25 (tree shaking) do cenario-tecnicas.js: tira do index.html montado o que a cena não usa.
   1. Texturas reais (TXR_DADOS) que nenhum texReal('nome') pede.
   2. O three.js inteiro do CDN vira um three.js só com as classes que a cena usa (esbuild sobre three@0.128.0),
      embutido no próprio arquivo (o render não depende mais da rede).
Uso: python3 tree_shaking.py videos/<proj>/index.html   (o montar.py chama no fim)."""
import re, sys, json, pathlib, subprocess, shutil

def main(p):
    p = pathlib.Path(p); s = p.read_text(); antes = len(s.encode())
    # 1. texturas
    usadas = set(re.findall(r"texReal\('([a-z_]+)'", s))
    def corta(m):
        return m.group(0) if m.group(1) in usadas else ''
    s = re.sub(r"\b([a-z_]+):\{diff:'[^']*'(?:,[a-z]+:'[^']*')*\},?", corta, s)
    s = s.replace(',}', '}')
    # 2. three.js
    cdn = re.search(r'<script src="https://cdnjs\.cloudflare\.com/ajax/libs/three\.js/r128/three\.min\.js"></script>', s)
    cache = p.parent / 'build' / 'three-shaken.js'; cache.parent.mkdir(exist_ok=True)
    nomes = sorted(set(re.findall(r'\b(?:T|THREE)\.([A-Za-z_][A-Za-z0-9_]*)', s)))
    chave = p.parent / 'build' / 'three-shaken.nomes'
    if cdn and (not cache.exists() or not chave.exists() or chave.read_text() != '\n'.join(nomes)):
        tmp = pathlib.Path('/tmp/tree-shaking-three'); tmp.mkdir(exist_ok=True)
        if not (tmp / 'node_modules' / 'three').exists():
            subprocess.run('npm init -y >/dev/null && npm i three@0.128.0 esbuild@0.24 >/dev/null 2>&1', shell=True, cwd=tmp, check=True)
        ok = json.loads(subprocess.run(['node', '-e', "const T=require('three');console.log(JSON.stringify(process.argv.slice(1).filter(k=>k in T)))", *nomes], cwd=tmp, capture_output=True, text=True, check=True).stdout)
        (tmp / 'entry.js').write_text('import {%s} from "three";\nwindow.THREE={%s};\n' % (','.join(ok), ','.join(ok)))
        subprocess.run(['npx', 'esbuild', 'entry.js', '--bundle', '--minify', '--format=iife', '--outfile=three-shaken.js'], cwd=tmp, check=True, capture_output=True)
        shutil.copy(tmp / 'three-shaken.js', cache); chave.write_text('\n'.join(nomes))
    if cdn and cache.exists():
        s = s[:cdn.start()] + '<script>/* three.js r128 só com o que a cena usa (tree shaking) */\n' + cache.read_text() + '</script>' + s[cdn.end():]
    p.write_text(s); depois = len(s.encode())
    print(f'tree shaking: texturas usadas {sorted(usadas)}; three.js embutido com {len(nomes)} nomes; arquivo {antes/1e6:.2f} MB (+0,60 MB do three no CDN) -> {depois/1e6:.2f} MB')

if __name__ == '__main__':
    main(sys.argv[1])
