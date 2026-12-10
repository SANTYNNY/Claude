# Sala 3D da casa do Neymar

Cenário 3D (three.js) dos planos da conversa no sofá. Os personagens continuam recortes 2D, colados por cima em `build/ep.py`.

## Peças
- `sala.html`: a sala de luxo à noite. Tem:
  - TV gigante na parede de ripas e mármore, rack com LED;
  - sofá creme, mesa de centro de mármore com controles e pipoca;
  - luminária de arco dourada, abajur, plantas;
  - estante de troféus e o quadro "O CARA DA CAPA";
  - janelão com a vista do mar num plano distante, para dar paralaxe de verdade.

  Luz: lua fria entrando pela janela, abajures quentes, spots na parede da TV e a luz da TV piscando. Os móveis têm contorno de desenho, a mesma casca castanha dos cenários 2D.
- `window.quadro(job)` devolve:
  - `bg`: o fundo;
  - `fg`: só os grupos de `job.fg`, com fundo transparente (o encosto do sofá que cobre os bustos de costas);
  - `ancoras`: a posição na tela, a altura em px e a distância de cada assento.
- `render_sala.js` lê `jobs.json` e grava `placas/fXXXXX_bg.png`, `_fg.png` e `ancoras.json`.
- As texturas ficam em `tex/` e são geradas por `build/texturas_sala.py`: tela do jogo, GAME OVER, vista do mar e retrato.

## Fluxo
```bash
cd build && python3 texturas_sala.py && python3 costas.py   # texturas + bustos de costas
python3 ep.py jobs3d                                          # câmeras de cada quadro (curvas V02/V05/V17)
cd ../sala3d && npm i && node render_sala.js jobs.json placas
cd ../build && python3 ep.py                                  # quadros finais
```
As câmeras ficam em `cam3d` de cada `plano(...)` do ep.py. Os assentos ficam em `ASSENTO`: Messi em x=+0,42 e Ney em x=−0,42, a 0,80 m de altura, com o busto de 0,5 m.
