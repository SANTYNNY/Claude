# Motor e ferramentas

O motor é uma página three.js (r128) por vídeo (`videos/<projeto>/index.html`), montada a partir de blocos.
- Personagens: cartões 2D desenhados em canvas, com tingimento pela luz da cena e sombra projetada.
- Cenários: 3D com texturas de canvas e relevo.
- Câmera e personagens: curvas V01–V17.

## Começar um vídeo novo

```bash
python3 cerebro/7-motor/novo_projeto.py meu-video
```

Isso copia o motor do vídeo mais recente para `videos/meu-video/`. Depois:

| Arquivo | O que trocar |
|---|---|
| `src/personagens.js` | `CAST` (elenco) e `hair()` (traço de cada um). Ver `cerebro/2-personagens/elenco.md` |
| `src/cenarios.js` | `ENVS` (cenários 3D), `LUZ` (luz por clima), texturas |
| `src/motor.js` | objetos de cena (`OBJV`), efeitos (FX), regras de câmera e grupos |
| `src/acabamento.js` | bloom quente, granulação (normalmente não muda) |
| `build/roteiro.py` | os planos: `plano(palavra, env, luz, cam, acoes, cena='CEN-.. · C.. · V.. · E..')` |
| `build/montar.py` | junta tudo em `index.html` (inclui `cerebro/7-motor/ferramentas/curvas.js`) |
| `build/audio.py` | mixa narração, efeitos sintetizados e música (Ré menor, −23 dB) |
| `build/render.js` | render quadro a quadro com relógio pausado (33/33/34 ms) |

## Linha de produção

```bash
cd videos/meu-video/build
```

1. **Narração:** coloque `../audio/narracao.mp3`. Gere `palavras.json` (lista `{w, s, e}` com o tempo de cada palavra, por exemplo com faster-whisper e `word_timestamps=True`).
2. **Roteiro:**
   ```bash
   python3 roteiro.py
   ```
3. **Monte a página:**
   ```bash
   python3 montar.py
   ```
   Abra `../index.html` no navegador: o botão “Tocar roteiro” mostra o vídeo em tempo real.
4. **Trilha:**
   ```bash
   python3 audio.py ../audio/narracao.mp3
   ```
5. **Render:** em 3 trechos paralelos, um por linha de `seg.txt` (plano inicial e quantidade de quadros):
   ```bash
   node render.js ../index.html /tmp/r/s0 <quadros> 1080 1920 <plano-inicial>
   ```
6. **Mux:**
   ```bash
   ffmpeg -framerate 30 -i ... -i trilha.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac ../meu-video.mp4
   ```
7. **Conferência contra os originais:** `python3 cerebro/7-motor/ferramentas/comparar_referencia.py ../meu-video.mp4 ../comparativo-referencia.jpg`. Uma medida “FORA” bloqueia a entrega.

## Ferramentas (`ferramentas/`)

| Arquivo | Para quê |
|---|---|
| `curvas.js` | As 17 curvas de velocidade (V01–V17) integradas em tabelas. Fornece `aplicaCurvas(CV)` |
| `folha_curvas.py` | Redesenha `3-movimento/curvas-implementadas.png` para conferir cada curva |
| `fichas.js` | Desenha a ficha de cada personagem (todas as expressões e poses) e a foto do elenco, com o próprio motor. Uso: `node fichas.js <index.html> <pasta> <prefixo->` (a página precisa expor `window.__kit`, o que `montar.py` já faz) |
| `comparar_referencia.py` | Folha lado a lado (originais em cima, vídeo novo embaixo) e medidas de brilho, saturação, contraste, nitidez e cortes por minuto contra a faixa dos originais |
| `gerar_biblioteca_visual.py` | Lê todos os documentos e imagens do cérebro e gera `indice.json` e `biblioteca-visual.html` |
| `analyze.py`, `sample.py`, `grab.py`, `exprsheet.py` | Análise de vídeos de referência novos: métricas por quadro, folhas de contato, quadros-chave, folha de expressões (ver `LEIAME.md` dessa pasta) |

## Projetos existentes (só para copiar código, nunca como referência visual)

| Projeto | O que tem de útil |
|---|---|
| `videos/teste-astronautas` | Base dos blocos genéricos: setup, texturas, personagens 2D, transições, telas (`drawScreen`) e mergulho na tela |
| `videos/taxis-do-marne` | O motor mais completo. Tem céu pintado, campo com relevo e crateras d'água, janela com rua 3D lá fora, interiores de veículo hospedados no exterior, comboio, mapa com seta, carimbos (V08/V09), bloom quente e granulação |
