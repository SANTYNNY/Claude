# melaco: "A onda de melaço" (roteiro 50)

História real: Boston, 15 de janeiro de 1919 (fontes no roteiro `roteiros/50-onda-de-melaco.md`). Narração: `audio/narracao.mp3` (53,9 s).

- Cenários novos: CEN-159 bairro do porto em 1919, CEN-160 rua coberta de melaço, CEN-161 tribunal antigo (`src/melaco.js`).
- FX novos: FX48 onda de melaço, FX49 rebites estourando, FX50 gota escorrendo.
- Elenco original: Dona Lia, Nico, Seu Otávio, Bruno, o juiz, Nico adulto, morador e Pipa, o cavalo (molde de 4 patas, `cerebro/7-motor/cavalo-4-patas.js`).
- Ação nova do corpo: M30 pintando com pincel (`acoes-corpo.js`); também M13 golpe1 com martelo (juiz) e M20 comendo (Nico lambe o dedo).
- Texturas de foto CC0 novas: paralelepípedo, tijolo, aço (Poly Haven).
- Montar: `cd build && python3 roteiro.py && python3 montar.py`; som: `python3 audio.py ../audio/narracao.mp3`; render em 3 trechos (planos 0, 10, 20).

## Versão 3 (acabamento cinema aprovado + câmera)
- Acabamento cinema de dia (`estiloCinema({recuo:1.32})`): sombra suave em degradê, rim e traço dourados do lado da luz, vinheta, sem granulação.
- Câmera 32% mais longe (enquadramento medido nos originais); planos 0, 8 e 24 sem recuo (a câmera entrava na parede), planos 9 e 14 com recuo maior.
- Abertura em voo contínuo (C29, referência 14): o plano da rua continua sem corte, sobe por trás dos vizinhos e revela o bairro e o tanque (`cam.caminho`).
- comparar_referencia: brilho .360, saturação .328, contraste .187, nitidez .047, 22 cortes/min, sem avisos.

## v4: corpo, física e luz (vida.js, aprovado no estudo-vida)
- Nico leva as mãos à cabeça ao ver a onda (E21, M39) e depois corre desesperado na frente da calda (M27, passo pela distância M40).
- Bruno sentado num banco na manhã fria (M32); desesperado quando os rebites estouram (E21, M39) e quando a bota fica presa.
- Uma caixa arremessada pela onda cai com gravidade e a sombra cresce no chão (FX57).
- O melaço corre (FX58): a onda e a calda com corrente e ondulação; com o frio, a calda quase para.
- "21 pessoas morreram": Dona Lia chorando sentada num banco (E20) enquanto o drone se afasta.
- O tribunal passa para o ambiente quente aprovado: luminária com cone de luz sobre o juiz e sobre Seu Otávio, triste (E19, M38, FX60).
- Sem contorno dourado do lado da luz.

## Técnicas de cenário (em teste, sem vídeo novo)
O `index.html` já traz as 25 técnicas de cenário (`src/cenario-tecnicas.js`, 07-paleta L). O `melaco.mp4` ainda é a v4. As comparações estão em `tecnicas/` e os números em `tecnicas/medidas.md`.
