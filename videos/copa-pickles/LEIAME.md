# O cachorro que achou a taça da Copa (roteiro 21)

- **Vídeo:** `copa-pickles.mp4` (1080x1920, 30 fps, 57,4 s). **Título:** `titulo.md`.
- **Narração:** `audio/narracao.mp3` (ElevenLabs). Palavras com tempo: `build/palavras.json` (faster-whisper; grafias corrigidas em `TXT` no `build/roteiro.py`).
- **Elenco:** Pickles (4 patas), David, 2 guardas, 2 jogadores e o repórter (`src/personagens.js`; fichas `cerebro/2-personagens/fichas/copa-*.png`).
- **Cenários:** CEN-82 salão de exposição (dia/noite), CEN-83 rua de Londres (dia/noite), CEN-97 estúdio de TV, CEN-98 banquete, CEN-99 mapa-mesa, CEN-84 sede no Rio.
- **Efeitos novos:** FX19–FX24 (cheiro, revelação dourada, jornais, flashes, rota no mapa, vitrine arrombada).
- **Sem escritas na tela:** a única letra é a legenda. Jornal, bilhete e mapa não têm texto legível.
- **Atenção:** o motor base tem uma `rua` antiga (Paris); `src/copa-pickles.js` a remove antes de criar a rua de Londres.
- **Montar:** `python3 build/roteiro.py && python3 build/montar.py`; som: `python3 build/audio.py audio/narracao.mp3`.
