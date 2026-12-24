# Cérebro do estilo "aula motion" (vídeo de aula/curso, 16:9)

Segundo estilo do projeto, separado do cartoon 2D em cenário 3D (`cerebro/`). Serve para **aulas narradas**: o usuário manda só o áudio e o vídeo é todo feito em motion graphics, ilustrando literalmente o que é dito.

**Edições:** há mais de uma edição deste estilo, cada uma com nome, referência e faixas próprias. Veja [edicoes.md](edicoes.md).
- **grid1** (esta página e os documentos 1–5): fundo âmbar-laranja escuro (paleta do curso, `paleta-curso.md`), cartões, chat, telas animadas. Referência em `referencia/`.
- **grid2** ([grid2/LEIA-PRIMEIRO.md](grid2/LEIA-PRIMEIRO.md)): fundo quase preto, acento amarelo-laranja (paleta do curso), ícones em quadrados escuros, chicote com borrão. Referência em `grid2/referencia/`.

**Referência principal:** sempre o vídeo original analisado da edição escolhida, nunca uma aula nossa. As aulas prontas servem só como código.

| Preciso de... | Abra |
|---|---|
| Qual edição usar (grid1, grid2) | [edicoes.md](edicoes.md) |
| A edição grid2 inteira (análise, cores, peças G01–G20, movimento, som) | [grid2/LEIA-PRIMEIRO.md](grid2/LEIA-PRIMEIRO.md) |
| O que o vídeo de referência do grid1 faz, com números | [1-analise-referencia.md](1-analise-referencia.md) |
| Cores, fontes, tipos de cena L01–L16 | [2-gramatica-visual.md](2-gramatica-visual.md) |
| Curvas CV, transições TR, entradas EL, sincronia | [3-movimento-transicoes.md](3-movimento-transicoes.md) |
| Trilha, efeitos SFX, níveis | [4-som.md](4-som.md) |
| Capas de YouTube do usuário (futebol, curiosidade) para as telas do YouTube | [capas/LEIA.md](capas/LEIA.md) |
| Exemplos dos projetos do usuário para mostrar | [5-meus-projetos.md](5-meus-projetos.md) |
| O processo passo a passo | `.claude/skills/video-aula-motion/SKILL.md` |

```
cerebro-aula/
├─ edicoes.md    registro das edições (grid1, grid2)
├─ grid2/        documento e referência original da edição grid2
├─ referencia/   (grid1) folhas de contato (3 s), tiras de transição (25 q/s), quadros-chave, espectros, dados (transcrição, eventos, métricas)
├─ motor/        aula.html + aula.css + aula.js (cenas), render.js, sons.py, mixar.py, limpar_voz.py, aula-grid2.js (edição grid2), transcrever.py, montar.py, comparar_aula.py
├─ capas/        capas de YouTube do usuário, por nicho (futebol, curiosidade)
├─ sons/         efeitos e trilhas sintetizados (sem direitos autorais)
└─ projetos/     quadros dos vídeos do usuário para usar como exemplo
```

## Comandos
```bash
python3 cerebro-aula/motor/limpar_voz.py videos/<aula>/audio/narracao-original.mp3 videos/<aula>/audio/narracao.mp3   # voz limpa (Demucs + filtros)
python3 cerebro-aula/motor/transcrever.py videos/<aula>/audio/narracao.mp3 videos/<aula>/build
python3 cerebro-aula/motor/montar.py videos/<aula>/roteiro.js
python3 cerebro-aula/motor/comparar_aula.py videos/<aula>/<aula>.mp4 videos/<aula>/comparativo-referencia.jpg            # grid1
python3 cerebro-aula/motor/comparar_aula.py --edicao grid2 videos/<aula>/<aula>.mp4 videos/<aula>/comparativo-referencia.jpg
```
Prévia ao vivo: abra `cerebro-aula/motor/aula.html?r=../../videos/<aula>/roteiro.js&play` no navegador (ou `&t=12.5` para um instante).
Demo de todos os tipos de cena: `videos/aula-demo/`.
