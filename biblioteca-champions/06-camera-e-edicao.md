# 06 · Câmera, transições, cortes e ritmo

Dados: `decupagem/*.md` (câmera medida por plano) e `dados/*_planos.json`.

## A. Números medidos (planos de 0,3 s ou mais, sem créditos)

| Vídeo | Planos | Duração média | Mediana | Fixos | Com panorâmica | Aproxima | Afasta | Quadros que mudam |
|---|---|---|---|---|---|---|---|---|
| 01 T1E3 | 72 | 2,29 s | 1,81 s | 24 | 31 | 11 | 12 | 50% |
| 02 T1E5 | 59 | 3,46 s | 2,33 s | 9 | 36 | 17 | 16 | 57% |
| 03 T2E3 | 89 | 2,83 s | 2,50 s | 27 | 43 | 12 | 31 | 60% |
| 04 T5E4 | 131 | 2,85 s | 2,12 s | 33 | 64 | 26 | 34 | 62% |
| 05 Especial | 128 | 2,92 s | 2,33 s | 60 | 40 | 9 | 31 | 55% |

Observação: a "panorâmica" medida inclui deriva lenta e personagens grandes se mexendo, então os números são aproximados. Na prática, **a câmera de diálogo é parada ou quase parada**, e os movimentos fortes se concentram nas aberturas e nas transições.

Planos longos de diálogo: 9 a 27 s (ep. 02: 16,8 s e 12,7 s; ep. 04: 27,5 s; ep. 05: 10,8 s).

## B. Movimentos de câmera (CH-C)

| Código | Movimento | Onde |
|---|---|---|
| CH-C01 | **Fixa** (diálogo, confessionário) | a maioria dos planos de fala |
| CH-C02 | **Deriva lenta** (2 a 5% de zoom ao longo do plano) | confessionário e reações, dá vida ao plano parado |
| CH-C03 | **Sobrevoo aéreo com aproximação** | abertura: ilha → mansão (ep. 01–04, 0–3 s) |
| CH-C04 | **Panorâmica descritiva por cenário** | abertura: piscina, lustre, escadaria, jardim, portão |
| CH-C05 | **Aproximação de "abertura de portão"** | portão dourado se abrindo e a câmera entrando pela alameda até a mansão (9–12 s) |
| CH-C06 | **Panorâmica acompanhando o personagem** | andar e entrar em cena (ep. 01, 42 s), virar e sair |
| CH-C07 | **Travelling lateral em grupo** | fila de jogadores passando (ep. 03, 72 s) |
| CH-C08 | **Zoom rápido (crash zoom) no rosto** | reação de fúria (ep. 01, 93 s; o zoom medido chega a ×2,5 em 1,5 s) |
| CH-C09 | **Plano subjetivo (POV)** | binóculo com vinheta preta (ep. 02, 136 s), celular na mão (ep. 03 e 04) |
| CH-C10 | **Over the shoulder** | costas desfocadas em primeiro plano, ação no fundo (ep. 02, 40 s; ep. 04, 171 s) |
| CH-C11 | **Close de detalhe (inserto)** | mão com medalha, cereja, moeda, dado, celular (ep. 01, 123 s; ep. 03, 222 s; ep. 04, 304 s) |
| CH-C12 | **Tremor de câmera** | impacto, explosão, choque (2 a 6 px por quadro, 6 a 12 quadros) |

## C. Transições (CH-T)

| Código | Transição | Como é |
|---|---|---|
| CH-T01 | **Corte seco** | padrão (≈ 85% das trocas) |
| CH-T02 | **Chicote (whip pan)** | 3 a 5 quadros de borrão de movimento horizontal entre planos; nos cartões de apresentação, o chicote passa por letras douradas gigantes de "CHAMPIONS" |
| CH-T03 | **Zoom borrado radial** | o quadro "explode" em borrão radial do centro para fora (troca de cena dentro do episódio, ep. 03, 82,9 s) |
| CH-T04 | **Flash branco ou dourado** | estouro de luz entre o cartão e o logo; também a "bola de luz" que vira o episódio (ep. 01, 33,5 s) |
| CH-T05 | **Desfoque de profundidade (rack focus)** | o primeiro plano desfoca e o fundo entra em foco, ou o contrário |
| CH-T06 | **Corte para letreiro (establishing)** | placa ou fachada do lugar (cartaz "TONIGHT", "RESERVED FOR", "BIG BALLERS MALL", "VARCADE") antes da cena |
| CH-T07 | **Abrir de porta** | a porta se abre para a nova cena ou a nova personagem entra pela porta |
| CH-T08 | **Inserto de livro de receitas / cartão** | página ilustrada com o título e setas de comentário (ep. 03, receitas) |

## D. Regras de edição observadas

1. **Plano de estabelecimento** em toda mudança de lugar: fachada, letreiro ou plano geral de 1,5 a 3 s.
2. **Plano e contraplano** nos diálogos a dois; plano geral de grupo para respirar entre trocas.
3. **Corte para a reação**: depois de cada piada vem um plano de 1 a 2 s de quem ouviu (E06, E07, E10, E16).
4. **Confessionário intercalado:** a cena para, corta para alguém falando à câmera (com tarja) comentando o que acabou de acontecer, e volta.
5. **Piada visual sem fala** a cada 20 a 40 s (alguém cai, a tinta acerta, a torre desaba).
6. **Gancho no meio:** algo novo entra pela porta (o rival, o cartola, a visita inesperada) na metade do episódio.
7. **Final em "botão":** a última fala é uma piada curta, seguida de 1 a 3 s de reação parada → logo dourado.

## E. Grafismos fixos

- **Tarja de nome (lower third):** caixa retangular marrom-escura quase preta (`#1a1104`) com moldura dourada fina (`#b19044`), nome em maiúsculas numa fonte sem serifa fina, com gradiente dourado; abaixo, o nome do clube em letra cursiva dourada entre dois fios. Entra deslizando da esquerda e fica de 2 a 4 s. No lado esquerdo inferior (ou à direita, quando o personagem está à esquerda).
- **Cartão de apresentação:** fundo de palco dourado com partículas brilhando, nome em cursiva dourada gigante ao lado do personagem de corpo inteiro; alterna com close do personagem dizendo uma frase na frente de letras douradas gigantes desfocadas.
- **Logo:** "The" cursivo sobre "CHAMPIONS" em maiúsculas douradas, entre dois fios; reflexo no chão.
- **Marca d'água do canal** no canto superior direito (temporadas recentes), discreta, a 30–40% de opacidade.
- Créditos: fundo preto, cargo em cursiva pequena e nomes em maiúsculas brancas.
