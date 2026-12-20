# Dormir tarde cobra 6 preços (roteiro 11)

- **Vídeo:** `dorme-tarde.mp4` (1080x1920, 30 fps, 44,8 s). **Título:** `titulo.md`.
- **Narração:** `audio/narracao.mp3` (ElevenLabs). Palavras com tempo: `build/palavras.json` (faster-whisper).
- **Elenco:** Caio, o notívago (`src/personagens.js`, ficha `cerebro/2-personagens/fichas/dorme-caio.png`).
- **Cenários:** CEN-75 quarto (noite/dia), CEN-95 tela do celular, CEN-76 cozinha, CEN-96 corredor, CEN-21 escritório em casa, CEN-74 sala com chuva, CEN-72 calçada.
- **Sem escritas na tela:** a única letra é a legenda (pedido do usuário). Sem faixa de título, lista, bateria ou balão.
- **Montar:** `python3 build/roteiro.py && python3 build/montar.py`; som: `python3 build/audio.py audio/narracao.mp3`.
- **Render:** `node build/render.js index.html <saida> <quadros> 1080 1920 <plano>` por plano; graduação final com `curves` + `eq=saturation=1.12` (ver cachorro-tosa).
