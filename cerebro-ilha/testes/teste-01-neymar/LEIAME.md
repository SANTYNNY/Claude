# Teste 01: Neymar no estilo Ilha

Clipe de 20 s (1280×720, 30 qps, sem som) feito para comparar com o episódio de referência.

- `teste-ilha-neymar.mp4`: o clipe
- `comparacao.jpg`: 6 tipos de plano, referência × teste
- `contato.jpg`: 1 quadro a cada 18
- `render.py`: os 9 planos (gera os quadros; depois `ffmpeg -framerate 30 -i q/q%05d.png -c:v libx264 -pix_fmt yuv420p video.mp4`)
- `cortar.py`: recorta as poses e os rostos das folhas geradas no Gemini (`recortes/`)
- `fundo.svg` / `plate.png`: cenário de campo pintado (CEN novo, tokens de 07-paleta)

Planos: P1 geral do campo, travelling V17 · fusão 6 q · P2 entra correndo V05, passada V06 · P3 corpo inteiro, push-in V02 · P4 close falando (bocas a seco) → sorriso · P5 chute, antecipação V10, bola V09 · P6 gol, chegada V04, tremor · P7 comemoração, estalo V11 · fusão 8 q · P8 caído rolando V06 · P9 close de dor, fade para preto.

Este é um teste: não serve de referência visual para os próximos vídeos (a referência continua sendo o episódio original).
