# 06 · Movimento, animação e transições (MOV / TR)

Os números vêm da medição quadro a quadro (deslocamento, zoom e rotação entre quadros, `ferramentas/metricas.py`). Os rótulos de câmera são **estimativas automáticas**: quando há muita coisa se mexendo dentro da imagem (jogadores, partículas) o tremor medido sobe mesmo com câmera parada. As folhas de contato confirmam o que está escrito aqui.

## Ritmo de corte medido

| Vídeo | Cortes/min | Plano mediano | 10% mais curtos | 10% mais longos | Flashes brancos |
|---|---|---|---|---|---|
| E1 documentário | 16,7 | 1,29 s | ≤0,08 s | ≥10,5 s | 6 |
| E2 tática | 10,7 | 1,38 s | ≤0,08 s | ≥11,3 s | 2 |
| E3 lances | 53,8 | 1,04 s | ≤0,08 s | ≥2,1 s | 5 |
| L2 longo | 38,6 | 0,68 s | ≤0,08 s | ≥3,5 s | 29 |
| L1 longo | 64,4 | 0,35 s | ≤0,07 s | ≥1,7 s | 211 (inclui quadros de flash e glitch) |

- Nos longos, o **gancho (0–60 s)** tem plano mediano de **1,03 s (L2) e 0,73 s (L1)**; as inserções no meio do vídeo ficam em 1,2 s (L2) e 0,53 s (L1).
- Planos de 1–3 quadros quase sempre são **flash, glitch ou quadro de transição**, não planos de verdade.
- E1 e E2 têm planos "longos" (5–53 s) que na verdade são **uma composição animada contínua**: a câmera virtual se move e os elementos entram sem corte.

## Movimentos de câmera (MOV)

| Código | Nome | Como é | Medido | Onde |
|---|---|---|---|---|
| `MOV-01` | Zoom-in lento (empurrão) | Aproxima devagar, constante, durante o plano inteiro | E1 mediana +3%/s; L2 +6,5%/s | Recortes, retratos, citações, fala dramática |
| `MOV-02` | Zoom-in rápido (soco) | Aproxima 15–40% em 4–8 quadros, com freada no fim | E3 +18%/s; L1 +13,5%/s | Palavra forte, momento do chute, legenda grande |
| `MOV-03` | Zoom-out lento (revelar) | Afasta mostrando o contexto | E1 −7%/s | Começo de cena montada, estádio, tabela |
| `MOV-04` | Zoom-out rápido | Afasta de golpe, depois de flash | L1 −16%/s; L2 −12%/s | Entrada de plano depois de transição |
| `MOV-05` | Pan/tilt seguindo a bola | Movimento da própria transmissão | 60–1300 px por plano | Lances (CENA-07) |
| `MOV-06` | Tremor de câmera (shake) | Sacudida curta, 3–10 px, 4–12 quadros | Planos com "agitação alta" | Impacto, gol, palavra-chave, batida da música |
| `MOV-07` | Câmera virtual sobre o campo | Voa sobre o quadro tático: zoom até ~250%, pan de mais de 1000 px, rotação leve (até ~5°) num só plano | E2 plano 2: +249% de zoom, 5,5° | Quadro tático (CENA-19) |
| `MOV-08` | Paralaxe em camadas | Fundo, recorte e texto andam em velocidades diferentes (2,5D) | Folhas de E1 | Recortes sobre fundo (CENA-16, 17) |
| `MOV-09` | Câmera lenta | Lance desacelerado (≈25–50%) no gol ou na reação | E3, L2 | Gol, reação, momento icônico |
| `MOV-10` | Jump cut do apresentador | Corte seco no mesmo enquadramento, às vezes com zoom digital de 10–25% para disfarçar | A cada ~4,4–5,2 s | CENA-01 |
| `MOV-11` | Apresentador se aproxima | O próprio apresentador se inclina para a câmera no fim do bloco | L2 1:04 | Fim de bloco, antes de capítulo |

Proporção dos movimentos (planos com mais de 0,5 s):
- **E3:** 12 de 28 com zoom-in rápido ou lento e 22 com muito movimento interno. É o vídeo que mais "empurra".
- **E1:** zoom-out lento (11) é o mais comum, seguido de zoom-in lento (7). Só 8 planos parados.
- **L1/L2:** zoom-out rápido é muito usado na entrada dos planos depois do flash.

## Animação dos elementos

| Código | Nome | Como é | Duração |
|---|---|---|---|
| `MOV-12` | Pop com rebote | Elemento cresce de 0 a ~110% e volta a 100% | 4–6 quadros (0,15–0,25 s) |
| `MOV-13` | Palavra por palavra | Cada palavra da legenda aparece no exato momento em que é dita, a anterior some | Segue a fala (≈3,5 palavras/s) |
| `MOV-14` | Barra que cresce | A caixa amarela de nome se estica da esquerda para a direita e o texto aparece depois | 6–10 quadros |
| `MOV-15` | Deslizar com desfoque | Card ou print entra de fora da tela com desfoque de movimento e freia | 6–10 quadros |
| `MOV-16` | Seta que se desenha | A seta ou linha cresce do início até a ponta (efeito "traçar") | 10–20 quadros |
| `MOV-17` | Pulso de brilho | O brilho em volta do rosto/círculo pulsa (verde ou vermelho) | ciclo de ~1 s |
| `MOV-18` | Radar | Anéis saem do jogador e somem | ciclo de ~1 s |
| `MOV-19` | Flutuar | Escudos, fotos e partículas sobem e giram bem devagar | contínuo |
| `MOV-20` | Texto 3D girando | Texto com volume gira no eixo vertical até ficar de frente | 10–15 quadros |
| `MOV-21` | Letra de impacto | Palavra gigante entra muito grande (150–200%) e "bate" no tamanho final com tremor | 3–5 quadros + tremor |

Regras:
- Nada aparece parado: todo elemento entra com uma das animações acima e sai com corte seco ou junto com a transição.
- Entradas acompanham a **fala** (a palavra) ou a **batida** da música, nunca no meio do nada.

## Transições (TR)

| Código | Nome | Como é | Duração | Onde |
|---|---|---|---|---|
| `TR-01` | Corte seco | Troca direta, quase sempre na batida ou no início de uma palavra | 0 | A maioria de todos os vídeos |
| `TR-02` | Flash branco | 2–4 quadros (24 q/s) ou 3–6 (60 q/s) de branco estourado, a nova imagem entra clareando | 0,08–0,15 s | Antes de foto parada, gol, palavra-chave; E3 em 2,46 · 7,12 · 9,54 · 30,62 · 39,58 s |
| `TR-03` | Luz vazada (light leak) | Mancha de luz quente/branca atravessa a tela e cobre a troca | 0,3–0,6 s | Entre apresentador e inserção (L1/L2) |
| `TR-04` | Glitch / datamosh | Imagem se quebra em blocos e cores, 3–8 quadros | 0,1–0,3 s | Entrada do apresentador depois do gancho (L2 0:51) |
| `TR-05` | Brilho vermelho/laranja | Clarão quente de cor (`#F82835` → `#FCA960`) | 2–4 quadros | E1 2:28, 0:46 |
| `TR-06` | Zoom com desfoque (whip zoom) | O plano que sai acelera para dentro com desfoque e o próximo continua o movimento | 4–8 quadros | Lances encadeados (E3, L1) |
| `TR-07` | Mergulho no preto | A imagem escurece rápido antes de capítulo ou de frase pesada | 4–10 quadros | Antes de CENA-03, citação |
| `TR-08` | Corte no impacto | Corte bem no som de impacto grave (soco/boom) | 0 | L2: 86 cortes com impacto; L1: 110 |

Quantos cortes vêm com som de transição (whoosh): E1 21/67, E2 15/27, E3 14/40, L2 153/422, L1 175/1124. Ou seja, **um terço a metade dos cortes tem whoosh** nos vídeos editados e menos nos longos, onde a maior parte são cortes secos na fala.

## Encadeamento típico de um lance (E3, repetido 3 vezes)
1. `CENA-07` plano aberto da transmissão (0,8–1,6 s) com a narração começando.
2. `TR-02` flash branco (3 quadros).
3. `CENA-08` foto em alta do momento do chute, `MOV-02` + `MOV-06` (≈2 s).
4. `CENA-07` a bola viajando, câmera seguindo (`MOV-05`) (1,5–2 s).
5. `TR-02` flash no exato momento em que a bola entra.
6. `CENA-09` reação/comemoração, às vezes `MOV-09` câmera lenta (1–2 s).
7. Placar ou frase final ("Brasil 2, Inglaterra 1.") e corte seco para o próximo lance.
