#!/usr/bin/env python3
"""Cria videos/<nome>/ a partir do motor do vídeo mais recente (Os Táxis do Marne), pronto para trocar
elenco, cenários e roteiro. Não copia narração, trilha, renders nem vídeos.

Uso: python3 cerebro/7-motor/novo_projeto.py <nome-do-projeto> [projeto-base]
"""
import shutil, sys, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
if len(sys.argv) < 2:
    sys.exit(__doc__)
nome = sys.argv[1]
base = RAIZ / 'videos' / (sys.argv[2] if len(sys.argv) > 2 else 'taxis-do-marne')
dest = RAIZ / 'videos' / nome
if dest.exists():
    sys.exit(f'já existe: {dest}')
(dest / 'src').mkdir(parents=True)
(dest / 'build').mkdir()
(dest / 'audio').mkdir()
for f in (base / 'src').glob('*.js'):
    shutil.copy(f, dest / 'src' / f.name)
for f in ('montar.py', 'roteiro.py', 'render.js', 'audio.py'):
    if (base / 'build' / f).exists():
        s = (base / 'build' / f).read_text(encoding='utf-8').replace(base.name, nome)
        (dest / 'build' / f).write_text(s, encoding='utf-8')
(dest / 'LEIAME.md').write_text(f"""# {nome}

Criado a partir de `{base.name}` com `cerebro/7-motor/novo_projeto.py`. Siga `cerebro/7-motor/LEIAME.md`.

- [ ] Tema traduzido em `cerebro/6-temas/temas.md`: ambientes (CEN) e elenco escolhidos
- [ ] O que faltava foi acrescentado à biblioteca antes de usar (CEN, personagem, FX)
- [ ] `src/personagens.js`: CAST e hair() do elenco novo, com fichas geradas e conferidas
- [ ] `src/cenarios.js`: ENVS do tema (fundo 3D, texturas 1024 com relevo, luz por clima)
- [ ] `audio/narracao.mp3` + `build/palavras.json` (tempos por palavra)
- [ ] `build/roteiro.py`: planos com códigos CEN · C · V · E · M · FX
- [ ] Render 1080×1920 em passos de 33/33/34 ms, mux, folha de contato comparada com a referência
""", encoding='utf-8')
print('ok', dest)
print('Próximo passo: troque CAST em src/personagens.js, ENVS em src/cenarios.js e os planos em build/roteiro.py.')
