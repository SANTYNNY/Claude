# Por que o avião apaga as luzes no pouso (roteiro 36)

- Roteiro: `roteiros/36-luz-apagada-no-pouso.md`. Narração: `audio/narracao.mp3` (35,79 s).
- Cenários: CEN-103 cabine (dia) e CEN-103N (noite, luzes apagadas, trilha de luz no chão), CEN-120N avião no céu à noite, CEN-126 olho em corte.
- Elenco: Lia e comissário (o mesmo de `videos/aviao-janela`). FX29 luzes apagando.
- Sem escritas na tela: só a legenda.
- Montar: `python3 build/roteiro.py && python3 build/montar.py && python3 build/audio.py audio/narracao.mp3`.
- Acabamento (cena noturna): `CURVE='0/0 0.2/0.3 0.5/0.6 0.75/0.83 1/1'`, saturação .72, unsharp 1.6. Comparador: brilho .355, sat .496, contraste .237, nitidez .035, 23 cortes/min (tudo ok).
