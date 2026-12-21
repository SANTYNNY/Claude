# agendego-rafael · AgendeGo: a prateleira do Rafael (70 s, 9:16)

Criativo de anúncio do AgendeGo com a narração do usuário (ElevenLabs). Motor: cópia de `onoda` (`novo_projeto.py agendego-rafael onoda`). Roteiro e decupagem: `roteiros/08-agendego-rafael.md`.

- [x] Ambientes: CEN-62 Barbearia por dentro, CEN-63 Sala do cliente à noite (acrescentados a `cerebro/4-cenarios/05-cenarios.md` antes de usar)
- [x] Elenco original: Rafael, Caio, clientes de capa, clientes esperando (fichas em `cerebro/2-personagens/fichas/agendego-rafael-*.png`)
- [x] Celular 3D com a tela do app recriada fiel aos prints reais (`posts/agendego/app/`), com produtos de barbearia (nunca os produtos de teste do print 23)
- [x] `audio/narracao.mp3` + `build/palavras.json` (faster-whisper, tempo por palavra)
- [x] `build/roteiro.py`: 30 planos com CEN · C · V · E · M · FX
- [x] Sem legenda na tela (pedido do usuário): `.cap` escondido em `montar.py`
- [x] Render 1080×1920 em passos de 33/33/34 ms; `comparar_referencia.py` sem nenhum aviso; `folha-contato.jpg`
- [x] `titulo.md` com título, alternativas, legenda e hashtags

Refazer: `cd build && python3 roteiro.py && python3 montar.py && python3 audio.py ../audio/narracao.mp3`, depois `render.js` por trecho (`seg.txt`) e mux com ffmpeg (`-crf 17`, `yuv420p`, AAC, `+faststart`). `diag.js` tira 1 quadro por plano para conferência rápida.
