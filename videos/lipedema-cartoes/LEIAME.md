# lipedema-cartoes

O mesmo bruto de `lipedema-treino` editado no formato do vídeo de referência 07
(`analises/07-sindrome-cruzada/ANALISE.md`).

- Apresentador em tela cheia o tempo todo. O enquadramento troca seco entre normal e fechado (1,25× no rosto) em 43 pontos: nos jump cuts e em começos de frase.
- Elementos (23 no total, presentes em cerca de 84% do tempo):
  - G1 adesivos inclinados
  - G2 cartões escuros com borda e etiqueta laranja
  - G3 número grande que troca de valor
  - G4b lista ✅/✕
  - G2b passos numerados
  - G5 painéis ilustrados: a silhueta do lipedema e o painel aguda ≠ crônica
  - G6 selos de emoji
- Legenda de 1 a 3 palavras a 72% da altura, com uma palavra-chave laranja.
- Clarão branco no quadro 0, escurecimento no fim e cartão final de 2,5 s, sem marca de terceiros.
- Trilha: cama musical original (`build/audio.py`) com graves cerca de 8 dB acima dos graves da voz, ducking na fala e só música no cartão final. Mixagem a -14 LUFS.

Para refazer:
1. Copie de `lipedema-treino/build/out/` os arquivos `cortado.mp4` e `voz.wav` para `build/out/`.
2. Rode:
```
python3 build/prep.py && python3 build/audio.py && node build/render.js
```
O resultado sai em `build/out/final.mp4`.
