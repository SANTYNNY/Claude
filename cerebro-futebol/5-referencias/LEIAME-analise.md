# Como a análise foi feita (e os limites dela)

## O que foi lido
- **Todos os 112.667 quadros** dos 5 vídeos foram lidos por script, um por um, sem pular nenhum (`ferramentas/metricas.py`). Para cada quadro: brilho, saturação, fração de pixels quase P&B, amarelo, branco, contraste, nitidez, diferença para o quadro anterior, distância de histograma e o movimento da imagem (deslocamento x/y, zoom e rotação estimados por pontos ORB). Resultado em `dados/<video>_metricas_por_quadro.csv.gz`.
- **Cortes e planos** (`trechos.py`, `rotular.py`): corte detectado por salto de histograma + diferença de imagem, com limiar adaptativo; flash branco detectado por fração de branco. Para cada plano: duração, movimento de câmera, cor média e as 5 cores dominantes (k-means). Em `dados/<video>_trechos.json` e nas tabelas `decupagem/<video>_planos.md`.
- **Narração completa** transcrita com tempo por palavra (`transcrever.py`, modelo Whisper "small" em português). Em `transcricoes/`.
- **Áudio** (`audio.py`, `audio_x_cortes.py`, `trilha.py`): loudness (EBU R128), energia, brilho, separação harmônico/percussivo, eventos de impacto grave e whoosh, silêncios, trechos de trilha com tom e andamento.
- **Apresentador × inserção** (`facecam.py`): cada 0,25 s dos vídeos longos comparado com o cenário do apresentador.
- **Acabamento** (`acabamento.py`): vinheta, grão, pretos e brancos estourados.

## O que foi visto (inspeção visual)
- **Folhas de contato** com todos os quadros numerados na densidade de cada vídeo: E3 um a cada 2 quadros; E1 e E2 um a cada 6 quadros (0,25 s); L1 e L2 um a cada 2 s, mais o primeiro minuto (gancho) a cada 0,25 s. Em `folhas-de-contato/`.
- **Quadros-chave** em 960 px nos momentos de letra, cor e gráfico (`quadros-chave/`) e grades 2×2 ampliadas (`detalhes/`). O nome do arquivo traz o número do quadro (`E1_estilo_q001200.jpg` = quadro 1.200).
- As cores em hex foram medidas nesses quadros (mediana da cor na área do elemento).

## Limites (leia antes de usar os números)
- **Câmera:** os rótulos (zoom, pan, tremor) são estimativas automáticas do movimento da imagem. Quando há muita coisa se mexendo dentro do quadro (jogadores, partículas, motion graphics), o tremor sai alto mesmo com a câmera parada. Use como indicação; as folhas de contato são a referência.
- **Cortes:** planos de 1–3 quadros normalmente são flash, glitch ou transição. Em E1 e E2, várias composições animadas longas (5–53 s) contam como um plano só, porque não há corte seco.
- **Whoosh/impacto:** o detector também dispara em pratos e batidas da trilha; a contagem por corte (corte com whoosh a até 0,15 s) é mais confiável que o total de eventos.
- **Trilha:** tom e andamento são estimados com a voz por cima, então podem errar por meio tom ou pelo dobro/metade do andamento. **O nome das músicas não pode ser identificado** pela análise.
- **Transcrição:** nomes próprios saem às vezes errados (ex.: "Simon" = Seaman, "Antelote" = Ancelotti, "Brandford" = Brentford, "Jem Bapê" = Mbappé). Os documentos usam a grafia correta.
- **Tempos dos elementos dentro de planos longos** (E1/E2) foram lidos nas folhas de contato e são aproximados em ±0,25 s.
- **Fontes:** as fontes originais não podem ser identificadas com certeza; os documentos sugerem fontes gratuitas equivalentes.

## Como repetir em um vídeo novo
Os scripts esperam uma pasta de trabalho com `v/<nome>.mp4` (o vídeo), `audio/<nome>.wav` (áudio extraído) e gravam em `out/`. Rode a partir dessa pasta:

```bash
mkdir -p v audio out/dados out/folhas-de-contato out/quadros-chave
ffmpeg -i <video.mp4> -c copy v/<nome>.mp4
ffmpeg -i v/<nome>.mp4 -ac 1 -ar 16000 audio/<nome>.wav
python3 <ferramentas>/metricas.py v/<nome>.mp4 out/dados/<nome>_metricas_por_quadro.csv   # todos os quadros
python3 <ferramentas>/trechos.py <nome>          # cortes, flashes, planos e paleta
python3 <ferramentas>/rotular.py <nome>          # rótulos de câmera
python3 <ferramentas>/transcrever.py <nome>      # narração com tempo por palavra (lê audio/<nome>.wav)
python3 <ferramentas>/audio.py <nome>            # loudness, eventos, silêncios
python3 <ferramentas>/audio_x_cortes.py <nome>   # som × cortes, cama de trilha
python3 <ferramentas>/trilha.py <nome>           # trechos de trilha, tom e andamento
python3 <ferramentas>/facecam.py <nome> <q1,q2,...>   # só vídeos com apresentador: quadros de referência do cenário
python3 <ferramentas>/acabamento.py <nome>       # vinheta, grão, pretos/brancos
python3 <ferramentas>/folhas.py <nome> <passo> <colunas> <linhas> <largura_miniatura>
python3 <ferramentas>/quadros.py <nome> <q1,q2,...> <etiqueta>
python3 <ferramentas>/decupagem_auto.py out/dados out <nome>
```
Confira o começo de cada script antes de rodar: alguns têm caminhos fixos. Dependências: ffmpeg, opencv-python-headless, numpy, scipy, librosa, soundfile, faster-whisper, scikit-learn.
