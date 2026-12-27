# melaco: "A onda de melaço" (roteiro 50)

História real: Boston, 15 de janeiro de 1919 (fontes no roteiro `roteiros/50-onda-de-melaco.md`). Narração: `audio/narracao.mp3` (53,9 s).

- Cenários novos: CEN-159 bairro do porto em 1919, CEN-160 rua coberta de melaço, CEN-161 tribunal antigo (`src/melaco.js`).
- FX novos: FX48 onda de melaço, FX49 rebites estourando, FX50 gota escorrendo.
- Elenco original: Dona Lia, Nico, Seu Otávio, Bruno, o juiz, Nico adulto, morador e Pipa, o cavalo (molde de 4 patas, `cerebro/7-motor/cavalo-4-patas.js`).
- Ação nova do corpo: M30 pintando com pincel (`acoes-corpo.js`); também M13 golpe1 com martelo (juiz) e M20 comendo (Nico lambe o dedo).
- Texturas de foto CC0 novas: paralelepípedo, tijolo, aço (Poly Haven).
- Montar: `cd build && python3 roteiro.py && python3 montar.py`; som: `python3 audio.py ../audio/narracao.mp3`; render em 3 trechos (planos 0, 10, 20).
