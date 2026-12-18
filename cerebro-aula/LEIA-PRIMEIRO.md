# Cérebro do estilo "aula motion" (vídeo de aula/curso, 16:9)

Segundo estilo do projeto, separado do cartoon 2D em cenário 3D (`cerebro/`). Serve para **aulas narradas**: o usuário manda só o áudio e o vídeo é todo feito em motion graphics, ilustrando literalmente o que é dito.

**Referência principal:** sempre o vídeo original analisado (`referencia/`), nunca uma aula nossa. As aulas prontas servem só como código.

| Preciso de... | Abra |
|---|---|
| O que o vídeo de referência faz, com números | [1-analise-referencia.md](1-analise-referencia.md) |
| Cores, fontes, tipos de cena L01–L16 | [2-gramatica-visual.md](2-gramatica-visual.md) |
| Curvas CV, transições TR, entradas EL, sincronia | [3-movimento-transicoes.md](3-movimento-transicoes.md) |
| Trilha, efeitos SFX, níveis | [4-som.md](4-som.md) |
| Exemplos dos projetos do usuário para mostrar | [5-meus-projetos.md](5-meus-projetos.md) |
| O processo passo a passo | `.claude/skills/video-aula-motion/SKILL.md` |

```
cerebro-aula/
├─ referencia/   folhas de contato (3 s), tiras de transição (25 q/s), quadros-chave, espectros, dados (transcrição, eventos, métricas)
├─ motor/        aula.html + aula.css + aula.js (cenas), render.js, sons.py, mixar.py, transcrever.py, montar.py, comparar_aula.py
├─ sons/         efeitos e trilhas sintetizados (sem direitos autorais)
└─ projetos/     quadros dos vídeos do usuário para usar como exemplo
```

## Comandos
```bash
python3 cerebro-aula/motor/transcrever.py videos/<aula>/audio/narracao.mp3 videos/<aula>/build
python3 cerebro-aula/motor/montar.py videos/<aula>/roteiro.js
python3 cerebro-aula/motor/comparar_aula.py videos/<aula>/<aula>.mp4 videos/<aula>/comparativo-referencia.jpg
```
Prévia ao vivo: abra `cerebro-aula/motor/aula.html?r=../../videos/<aula>/roteiro.js&play` no navegador (ou `&t=12.5` para um instante).
Demo de todos os tipos de cena: `videos/aula-demo/`.
