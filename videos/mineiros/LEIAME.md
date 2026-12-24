# Os 33 mineiros (roteiro 32)

- Roteiro: `roteiros/32-33-mineiros.md`. Narração: `audio/narracao.mp3` (58,04 s, ElevenLabs).
- Cenários: CEN-112 túnel da mina, CEN-113 abrigo, CEN-114 deserto (dia/noite), CEN-119 corte da terra.
- Elenco: Mário, mineiros (coro), engenheira, famílias (`cerebro/2-personagens/elenco.md`).
- Novidade: brilho 2D nos personagens (FX27, `brilho()` / `brilhoCab()` em `src/personagens.js`), pedido do usuário.
- Sem escritas na tela: só a legenda (o bilhete aparece dobrado, sem letra).
- Montar: `python3 build/roteiro.py && python3 build/montar.py && python3 build/audio.py audio/narracao.mp3`.
