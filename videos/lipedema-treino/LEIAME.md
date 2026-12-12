# lipedema-treino

O vídeo bruto do apresentador foi editado no formato analisado em `analises/06-agachamento-polia/ANALISE.md`: apresentador + painéis de motion graphics.

- **Resultado:** `lipedema-treino.mp4` (1080×1920, 30 fps, 133 s). Folha de contato em `folha-contato.jpg`.
- **Cortes:** respiros reduzidos a 0,12 s (de 144 s para 133 s). Nos cortes dentro das falas, o zoom alterna para esconder o salto.
- **Layouts:** A apresentador 23% · B tela dividida 38% · C gráfico cheio 39%. São 18 cenas e as transições T1–T4 da análise.
- **Legendas:** 1 a 3 palavras, tiradas da transcrição com tempo por palavra (whisper medium).

## Como refazer
```bash
python3 build/cortar.py <video-bruto.mp4>   # bruto cortado + voz tratada em build/out/
python3 build/prep.py                       # timeline.json (cenas, elementos, legendas)
node build/render.js                        # render quadro a quadro -> build/out/final.mp4
node build/render.js --teste 90,500,1200    # só alguns quadros para conferir
```
Para mudar um texto ou o momento de um elemento, edite as cenas em `build/prep.py`. Cada elemento entra na palavra falada, via `at("palavra", tempo_aproximado)`.
