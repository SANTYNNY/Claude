# Análise dos vídeos de referência (estilo sitcom 2D de futebol)

## Vídeos analisados (todos em 1920×1080, 24 qps)

| Código | Episódio | Duração | Quadros lidos | Trechos detectados |
|---|---|---|---|---|
| `c01-t1e03` | Temporada 1, ep. 3: o técnico e o jantar | 191,9 s | 4.603 | 107 |
| `c02-t1e05` | Temporada 1, ep. 5: paintball | 228,2 s | 5.476 | 78 |
| `c03-t2e03` | Temporada 2, ep. 3: confeitaria | 291,9 s | 7.004 | 117 |
| `c04-t5e04` | Temporada 5, ep. 4: grupo de mensagens e fliperama | 402,7 s | 9.663 | 175 |
| `c05-campeoes-do-mundo` | Especial da Copa | 401,4 s | 9.632 | 155 |
| **Total** | | **25 min** | **36.378** | **632** |

## Como foi feito
1. **Todos os quadros** foram lidos por script (`../7-producao/ferramentas/analisar_h.py`), sem pular nenhum. Para cada quadro: brilho, saturação, diferença para o anterior, distância de histograma (cortes) e movimento global da câmera (tx, ty, zoom e rotação por pontos ORB). Resultado em `dados/*_metricas_por_quadro.csv`.
2. **Cortes** detectados por salto de histograma ou de diferença. Trechos de 0,2 s são chicotes ou flashes (transições), não planos.
3. **Paleta de 6 cores por plano** (k-means no quadro central), em `dados/*_planos.json`.
4. **Inspeção visual:**
   - `folhas-de-contato/`: 1 quadro a cada 6, ou 4 por segundo, com os cortes marcados em amarelo
   - `quadros-chave/`: 1 imagem por plano, com tempo, duração e movimento de câmera
   - `detalhes/`: closes em resolução cheia (expressões, corpos, grafismos, efeitos e cenários)
5. **Ritmo da animação:** medido em planos de diálogo como a fração de quadros com desenho novo. Dá 6–12,5 desenhos por segundo, sempre segurando 2 quadros ("em 2s").
6. **Falas:** transcritas com Whisper em `transcricoes/` (com tempos). Servem para estudar a estrutura das histórias e o ritmo das piadas.
7. **Decupagem plano a plano** com blocos da história, câmera, cor dominante e fala de cada plano: `decupagem/`.

**Limitação honesta:** a descrição escrita é por plano, por expressão e por bloco, não uma frase para cada um dos 36.378 quadros. Os quadros intermediários estão cobertos pelas métricas numéricas e pelas folhas de contato a 4 quadros por segundo. Como a animação muda a cada 2 quadros, as folhas pegam praticamente toda pose nova.

## Abra primeiro
- `detalhes/folha-expressoes.jpg`: 16 expressões em close
- `detalhes/folha-corpos-graficos-fx.jpg`: proporções de corpo inteiro, placa de nome, inserções e efeitos
- `detalhes/folha-cenarios.jpg`: 16 cenários
- `folhas-de-contato/c01-t1e03/sheet_004.jpg`: um confessionário quadro a quadro (boca, gestos, piscadas)
