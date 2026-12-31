#!/usr/bin/env python3
"""Cria videos/<nome>/ a partir do motor do vídeo mais recente (melaço: traço de espessura variável, toon shading, tronco mais comprido, clima, molde de 4 patas e cavalo), já com o realce de imagem na GPU, pronto para trocar
elenco, cenários e roteiro. Não copia narração, trilha, renders nem vídeos.

Uso: python3 cerebro/7-motor/novo_projeto.py <nome-do-projeto> [projeto-base]
"""
import shutil, sys, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
if len(sys.argv) < 2:
    sys.exit(__doc__)
nome = sys.argv[1]
base = RAIZ / 'videos' / (sys.argv[2] if len(sys.argv) > 2 else 'melaco')
dest = RAIZ / 'videos' / nome
if dest.exists():
    sys.exit(f'já existe: {dest}')
(dest / 'src').mkdir(parents=True)
(dest / 'build').mkdir()
(dest / 'audio').mkdir()
for f in (base / 'src').glob('*.js'):
    # o arquivo de cena do projeto-base (<base>.js) vira <nome>.js, como o montar.py copiado espera
    shutil.copy(f, dest / 'src' / (nome + '.js' if f.stem == base.name else f.name))
for f in ('montar.py', 'roteiro.py', 'render.js', 'audio.py'):
    if (base / 'build' / f).exists():
        s = (base / 'build' / f).read_text(encoding='utf-8')
        # só os caminhos mudam de nome; ids de personagem iguais ao nome do projeto-base ficam
        s = s.replace(f"'{base.name}.js'", f"'{nome}.js'").replace(f'videos/{base.name}', f'videos/{nome}')
        if f == 'montar.py' and 'realce.js' not in s:
            a = f"src('motor.js') + '\\n' + src('{nome}.js')"
            if a in s:
                s = s.replace(a, f"src('motor.js').replace('R.render(S,cam);posFx();','realceRender();') + '\\n' + src('realce.js') + '\\n' + src('fundo-realista.js') + '\\n' + src('texturas-reais.js') + '\\n' + src('realismo-foto.js') + '\\n' + src('{nome}.js')")
            else:
                print('ATENÇÃO: inclua realce.js no montar.py à mão (veja cerebro/7-motor/LEIAME.md)')
        if f == 'montar.py' and 'fundo-realista.js' not in s and "src('realce.js') + '\\n'" in s:
            s = s.replace("src('realce.js') + '\\n'", "src('realce.js') + '\\n' + src('fundo-realista.js') + '\\n' + src('texturas-reais.js') + '\\n' + src('realismo-foto.js') + '\\n'", 1)
        if f == 'montar.py' and 'clima.js' not in s and "src('acoes-corpo.js') + '\\n'" in s:
            s = s.replace("src('acoes-corpo.js') + '\\n'", "src('acoes-corpo.js') + '\\n' + src('clima.js') + '\\n'", 1)
        if f == 'montar.py' and 'acoes-corpo.js' not in s and "src('realismo-foto.js') + '\\n'" in s:
            # ações do corpo (10-acoes-do-corpo.md, M13–M28): poses novas no mesmo bloco do motor
            s = s.replace("src('realismo-foto.js') + '\\n'", "src('realismo-foto.js') + '\\n' + src('acoes-corpo.js') + '\\n'", 1)
        (dest / 'build' / f).write_text(s, encoding='utf-8')
# realce de imagem na GPU (07-paleta F): sempre a versão canônica do cérebro
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'realce.js', dest / 'src' / 'realce.js')
# fundo realista (07-paleta G, referências 11–13): função fundoRealista({...}) chamada no fim do arquivo da cena
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'fundo-realista.js', dest / 'src' / 'fundo-realista.js')
# realismo de foto (07-paleta H): texturas reais + chão espelhado; embuta as texturas com ferramentas/embutir_texturas.py
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'realismo-foto.js', dest / 'src' / 'realismo-foto.js')
# ações do corpo medidas nos originais (3-movimento/10-acoes-do-corpo.md): golpe, cavar, carregar, empurrar, comer...
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'acoes-corpo.js', dest / 'src' / 'acoes-corpo.js')
# clima, hora do dia, fogo e fumaça (07-paleta I): sempre a versão do cérebro
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'clima.js', dest / 'src' / 'clima.js')
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'vida.js', dest / 'src' / 'vida.js')   # corpo, física e luz (11-corpo-fisica-luz.md)
shutil.copy(RAIZ / 'cerebro' / '7-motor' / 'cenario-tecnicas.js', dest / 'src' / 'cenario-tecnicas.js')   # as 25 técnicas de cenário (07-paleta L)
_m = dest / 'build' / 'montar.py'
if _m.exists():
    _t = _m.read_text(encoding='utf-8')
    if 'cenario-tecnicas.js' not in _t and f"src('{nome}.js')" in _t:
        _t = _t.replace(f"src('{nome}.js')", f"src('{nome}.js') + '\\n' + src('cenario-tecnicas.js')", 1)
    if 'tree_shaking.py' not in _t:
        _t += "\n# técnica 25 (tree shaking)\nimport os, subprocess as _sp\nif not os.environ.get('SEM_TREESHAKE'):\n    _sp.run(['python3', str(PROJ.parent.parent / 'cerebro' / '7-motor' / 'ferramentas' / 'tree_shaking.py'), str(PROJ / 'index.html')], check=True)\n"
    _m.write_text(_t, encoding='utf-8')
cena = dest / 'src' / (nome + '.js')
if cena.exists():
    import re
    t = cena.read_text(encoding='utf-8')
    t = re.sub(r"const GRADE='[^']*';", "const GRADE='';", t, count=1)   # a gradação agora é feita no realce.js
    cena.write_text(t, encoding='utf-8')
(dest / 'LEIAME.md').write_text(f"""# {nome}

Criado a partir de `{base.name}` com `cerebro/7-motor/novo_projeto.py`. Siga `cerebro/7-motor/LEIAME.md`.

- [ ] Tema traduzido em `cerebro/6-temas/temas.md`: ambientes (CEN) e elenco escolhidos
- [ ] O que faltava foi acrescentado à biblioteca antes de usar (CEN, personagem, FX)
- [ ] `src/personagens.js`: CAST e hair() do elenco novo, com fichas geradas e conferidas
- [ ] `src/cenarios.js`: ENVS do tema (fundo 3D, texturas 1024 com relevo, luz por clima)
- [ ] `fundoRealista({...})` no fim do arquivo da cena (céu, sol baixo, relevo, montanhas, poças: 07-paleta G)
- [ ] `python3 cerebro/7-motor/ferramentas/embutir_texturas.py src/texturas-reais.js lama tabuas ...` + `texReal`/`espelho`/`molhar` no fim da cena (07-paleta H)
- [ ] Ações de corpo com as poses M13–M28 (`pose:'golpe1'`, `prop:'machado'`...) e o contato no tempo da palavra (10-acoes-do-corpo)
- [ ] ~70% dos planos com corte no movimento (`u0`/`u1` na câmera: 09-curvas)
- [ ] `audio/narracao.mp3` + `build/palavras.json` (tempos por palavra)
- [ ] `build/roteiro.py`: planos com códigos CEN · C · V · E · M · FX
- [ ] Render 1080×1920 em passos de 33/33/34 ms, mux, folha de contato comparada com a referência
""", encoding='utf-8')
import subprocess
if not (base / 'src' / 'texturas-reais.js').exists():   # o projeto-base já traz as texturas que a cena dele usa
    subprocess.run([sys.executable, str(RAIZ / 'cerebro' / '7-motor' / 'ferramentas' / 'embutir_texturas.py'), str(dest / 'src' / 'texturas-reais.js'), 'lama', 'tabuas', 'pedra', 'casca'], check=False)
print('ok', dest)
print('Próximo passo: troque CAST em src/personagens.js, ENVS em src/cenarios.js e os planos em build/roteiro.py.')
