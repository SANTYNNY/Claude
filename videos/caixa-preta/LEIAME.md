# A caixa-preta é laranja (roteiro 44)

- Roteiro: `roteiros/44-caixa-preta-laranja.md`. Narração: `audio/narracao.mp3` (43,73 s).
- Cenários: CEN-147 laboratório de testes, CEN-146 avião em raio-x, CEN-141 fundo do mar, CEN-155 campo de destroços (novos, menos o 141).
- Elenco: Lia e Rafa (`cerebro/2-personagens/elenco.md`). FX42 testes de resistência.
- Sem escritas na tela: só a legenda (gravador sem marca nem letras).
- Montar: `python3 build/roteiro.py && python3 build/montar.py && python3 build/audio.py audio/narracao.mp3`.
- Acabamento: `post.sh caixa-preta 1.0 1.6` (nitidez extra; com 0.6 a nitidez ficava FORA).
- Comparador: brilho .504, sat .422, contraste .202, nitidez .035, 22 cortes/min (tudo ok).
