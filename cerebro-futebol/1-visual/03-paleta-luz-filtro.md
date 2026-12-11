# 03 · Paleta de cores, luz, texturas e filtro

Cores medidas por pixel nos quadros-chave (mediana da cor na área do elemento). Os quadros estão em `5-referencias/quadros-chave/`.

## Tokens de cor (COR)

### Destaques (texto, caixas, setas, brilhos)

| Token | Hex | Onde foi medido | Uso |
|---|---|---|---|
| `COR-AMARELO` | `#F9E70E` | caixa "EXPULSO POR AGRESSÃO" (L2 0:28) | Caixa de fato `TXT-07`, barra de nome, "LINK NA DESCRIÇÃO" |
| `COR-AMARELO-OURO` | `#FCD20C` | "SERÁ" (E1 2:20), "ESCONDE" (E1 2:25) `#FDD20A` | Palavra gigante, pergunta |
| `COR-AMARELO-CAPITULO` | `#E1D124` | subtítulo de capítulo (L2 1:08) | Subtítulos `TXT-11` |
| `COR-AMARELO-STAT` | `#E7B306` | faixa do card de estatística (L2 9:28) | Faixa `TXT-23` |
| `COR-AMARELO-CARD` | `#FCF60B` | card hexagonal (E1 3:11) | Fundo de card de jogador do Brasil |
| `COR-AMARELO-TATICO` | `#E1DC0F` / `#E9BC14` | tracejados e "ESPAÇO" (E2) | Linhas tracejadas, bordas de área, holofote `#F0EF39` |
| `COR-LARANJA` | `#FBB05C` | caixa "O PLANO" (E1 0:47) | Título de seção `TXT-05` |
| `COR-LARANJA-OURO` | `#F9960E` | "ESPAÇO" no fundo preto (E2 1:22) | Texto de destaque tático |
| `COR-VERMELHO` | `#F3040A` | "acaso" (E1 0:15); X pintado `#F00204`; "22 HORAS" `#F6041E` | Palavra-chave, erro, X |
| `COR-VERMELHO-ETIQUETA` | `#E2181D` / `#DB1710` | etiquetas "Messi", "Busquets" | Etiqueta de nome `TXT-16`, setas vermelhas `#FB0A0F` |
| `COR-VERDE-NEON` | `#1FFD0D` | "CONFIANTE" (E1 0:25) | Palavra gigante positiva |
| `COR-VERDE-GLOW` | `#15D90E` / `#11C64C` | brilho no jogador-chave e cruz (E2) | Destaque de jogador, conexões |
| `COR-VERDE-CONE` | `#4DF610` | cone de visão (E2 0:08) | Áreas, cones, "ESPAÇO" `#3EBA07` |
| `COR-VERDE-CAIXA` | `#0B940E` / `#0F9816` | lista neon, "PRIORIZA" (E1) | Caixas de lista `TXT-14`, `TXT-26` |
| `COR-VERDE-DINHEIRO` | `#71AB53` | "£30 MILHÕES" (L2 1:56) | Valores em dinheiro `TXT-21` |
| `COR-AZUL-FORTE` | `#012DF1` | "SEM TÁTICA" (E1 1:52); "ESTRATÉGIA?" `#0346F2` | Palavra gigante, faixa de pergunta |
| `COR-AZUL-3D` | `#115CCB` | "CUSTOU" (E2 0:56) | Texto 3D |
| `COR-AZUL-INTERROGACAO` | `#0492C8` | "?" sobre silhuetas (E2 0:54) | Dúvida |
| `COR-AZUL-AREA` | `#2A5765` (translúcido ~60%) | área azul no campo real (E2 0:40) | Área de espaço em vídeo real |
| `COR-AZUL-MARINHO-CARD` | `#040E5D` | caixa do nome no card (E1 3:11) | Card de jogador |
| `COR-DOURADO` | `#BC9C32` / borda `#C9B12A` | silhueta do protagonista (E2), borda de destaque | Protagonista na cena 3D |
| `COR-BRANCO` | `#FFFFFF` | contornos, texto base | Contorno de recorte, molduras, linhas do campo |

### Fundos

| Token | Hex | Onde | Uso |
|---|---|---|---|
| `COR-PRETO` | `#000000` | tela de capítulo (L2), "O PLANO" (E1) | Telas de título |
| `COR-GRAFITE` | `#090909` – `#0C100A` | citação (E1), quadro tático preto (E2) | Fundo de citação e de tática |
| `COR-CAMPO-AZUL` | `#052C53` | quadro tático azul (E2 0:00) | Campo tático azul-marinho, com grade `#093057` |
| `COR-CAMPO-VINHO` | `#380607` | quadro tático vinho (E2 0:03) | Campo tático vinho escuro |
| `COR-CORREDOR` | `#410000` | faixas laterais do campo preto (E2 1:27) | Corredores com grade vermelha |
| `COR-GRAMADO-REAL` | `#4D9711` | vídeo tático saturado (E2 0:36) | Gramado da transmissão com saturação alta |
| `COR-VERMELHO-FUNDO` | `#2B1313` → `#82080B` | relógio/estádio vermelho (E1 1:00, 1:24) | Cenas dramáticas em vermelho escuro |

## Paletas por tipo de cena (PAL)

| Código | Nome | Cores dominantes | Onde |
|---|---|---|---|
| `PAL-01` | Noite de estádio, protagonista em cor | Fundo P&B escuro (cinza 20–40%), protagonista saturado, contorno branco | E1 0:09–0:35, 2:04–2:20 |
| `PAL-02` | Vermelho dramático | Vermelho escuro `#2B1313`–`#410000` + vermelho brilhante + preto | E1 0:57–1:29 (relógio, sala, estádio) |
| `PAL-03` | Quadro azul-marinho | `#052C53` + branco + verde glow + amarelo | E2 0:00, 0:10–0:53 |
| `PAL-04` | Quadro vinho | `#380607` + branco + verde + amarelo | E2 0:03–0:09 |
| `PAL-05` | Quadro preto com corredores | `#0B0F09` + vermelho `#410000` + amarelo tracejado + verde | E2 1:19–2:19 |
| `PAL-06` | Cena 3D noturna | Azul-marinho quase preto + silhuetas cinza + dourado + azul "?" | E2 0:53–1:08 |
| `PAL-07` | Transmissão "quente" | Verde saturado, pele quente, brancos estourando levemente | E3, L1, L2 inserções |
| `PAL-08` | Bege de estúdio | Bege claro `#E0C7B1` + azul forte + preto (terno) | E1 1:52–2:04 ("SEM TÁTICA") |
| `PAL-09` | Cenário do apresentador | Claro, quente, muitos objetos coloridos (camisas, troféus, pôsteres) | L1, L2 |

## Medidas de luz e cor por vídeo (média de todos os quadros)

| Vídeo | Brilho médio (0–255) | Saturação média | Contraste (desvio do brilho) | Vinheta (borda/centro) | Grão (ruído) | Pretos esmagados (<8) | Quadros quase P&B |
|---|---|---|---|---|---|---|---|
| E1 documentário | 75 (escuro) | 101 | 63 (alto) | **0,39 (vinheta forte)** | 0,4 | 12,9% | 16% |
| E2 tática | 54 (muito escuro) | **160 (muito saturado)** | 49 | 0,67 | 0,4 | 6,2% | 0% |
| E3 lances | 114 | 99 | 52 | 1,00 | **1,2 (grão visível)** | 2,8% | 1% |
| L2 longo | 127 (claro) | 94 | 60 | — (cenário claro) | 1,0 | 8,7% | 5% |
| L1 longo | 86 | 119 | 58 | 1,05 | 2,1 | 12,4% | 6% |

## Luz

- **Peças editadas (E1/E2):** luz de "noite de estádio": fundo escuro, refletores estourados (pontos brancos com brilho), recorte iluminado como se tivesse luz de contorno (o brilho branco do contorno faz esse papel). Vinheta forte puxa o olhar para o centro.
- **Lances (E3):** a cor da transmissão é mantida, mas com contraste e saturação maiores, pele quente e brancos estourando de leve. Nos pontos altos, **flash que estoura tudo para branco** (`TR-02`).
- **Apresentador (L1/L2):** luz frontal suave e clara, cenário iluminado por igual; em L2 há luzes de fada quentes e o fundo é claro e saturado. Em L1 o cenário parece um fundo virtual (o próprio apresentador comenta que "voltou com um fundo diferente") com pôsteres da Champions, estante e janela com vista de cidade.

## Filtros e acabamento (FLT)

| Código | Nome | Como fazer | Onde |
|---|---|---|---|
| `FLT-01` | Contraste e saturação altos | Curva em S (+15–25% de contraste), saturação +20–40% | E2, E3, inserções de L1/L2 |
| `FLT-02` | Vinheta escura | Escurecer as bordas a ~40–65% do brilho do centro, transição larga | E1 (forte), E2 |
| `FLT-03` | Fundo P&B + protagonista em cor | Dessaturar o fundo (saturação <15%), manter cor só no recorte; às vezes desfocar o fundo | E1 0:09, 0:22, 2:20; E2 2:28 (moldura sobre P&B) |
| `FLT-04` | Grão de filme | Ruído monocromático fino, intensidade baixa (desvio ~1–2 níveis em 255) | E3, L1 |
| `FLT-05` | Brilho/glow em elementos | Cópia desfocada da camada somada por cima (raio 1–3% da altura) | Contornos brancos, textos coloridos, setas, cones |
| `FLT-06` | Partículas de poeira | Pontos e riscos brancos pequenos flutuando sobre fundo preto | E1 ("O PLANO", citações, cards) |
| `FLT-07` | Aberração cromática / RGB split leve | Separar canais 2–4 px nas bordas, sobretudo em transições | E1 (transições), L2 ("2031") |
| `FLT-08` | Desfoque de movimento | Desfoque direcional em pans rápidos e zooms | E3, L1 inserções |
| `FLT-09` | Escurecer imagem sob texto | Reduzir o brilho da imagem de fundo para ~25–35% quando entra texto central | E1 "não foi obra do acaso", citação |
| `FLT-10` | Grade fina sobre preto | Linhas cinza-escuras de 1 px a cada ~5% da largura | Telas de capítulo (L1/L2), quadro tático preto (E2), cards de estatística |

## Texturas

- **Papel rasgado** com fibras visíveis (E1 `TXT-06`).
- **Fogo/dourado** dentro de letras (E1 "DESFILA").
- **Papel amassado** no relógio (E1 1:00).
- **Grade de linhas** nas telas técnicas (`FLT-10`).
- **Fumaça e faíscas** (E1 0:54–0:55, fogos de artifício no estádio), **raios de luz** e **nuvens dramáticas** sobre o estádio P&B (E1 0:22–0:35).
- **Wireframe vermelho brilhante** de estádio (E1 1:21–1:29).
