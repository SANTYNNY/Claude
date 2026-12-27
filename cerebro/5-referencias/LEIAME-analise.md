# Biblioteca de Estilo: cartoon 2D em cenário 3D

Esta é a análise original dos vídeos de referência. Nas próximas animações, use estes elementos em vez de criar do zero.

**Status:** esta é só a análise. O estilo ainda **não** foi recriado, como você pediu.

## Vídeos analisados

| # | Pasta | Título original | Duração | Resolução | Quadros |
|---|---|---|---|---|---|
| 01 | `01-astronautas` | Why Astronauts Can't Flush in Space | 61,2 s | 720×1280 | 1.836 |
| 02 | `02-arvore-1guerra` | The Strangest Tree of World War I | 66,7 s | 720×1280 | 2.000 |
| 03 | `03-espinho-volante` | The Spike Effect | 60,2 s | 720×1280 | 1.805 |
| 04 | `04-dashcam-motoristas` | Why Drivers Started Filming The Road | 62,2 s | 1080×1920 | 1.867 |
| 05 | `05-cela-rosa` | The Pink Prison Cell Experiment | 65,2 s | 1080×1920 | 1.957 |
| 06 | `06-maquinas-de-premio` | máquinas de prêmio (neon à noite) | 45,1 s | 720×1280 | 1.353 |
| 07 | `07-microondas-acidental` | o micro-ondas acidental | 52,3 s | 720×1280 | 1.569 |
| 08 | `08-arvore-venenosa` | a árvore venenosa da praia | 68,2 s | 720×1280 | 2.046 |
| 09 | `09-sino-do-tumulo` | o sino no túmulo | 59,6 s | 720×1280 | 1.788 |
| 10 | `10-bilhete-premiado` | o bilhete premiado | 57,8 s | 720×1280 | 1.735 |
| 11 | `11-arvore-de-mentira` | a árvore falsa de observação (1ª Guerra) | 66,8 s | 720×1280 | 2.000 |
| 12 | `12-camara-de-mergulho` | a câmara de mergulho de saturação | 63,6 s | 720×1280 | 1.904 |
| 13 | `13-balas-de-canhao` | as balas de canhão em brasa dos piratas | 63,6 s | 720×1280 | 1.905 |

Os vídeos de 06 a 10 foram enviados depois, para melhorar a câmera, a luz e a cor do fundo. A análise deles está em [decupagem/06-10-novas-referencias.md](decupagem/06-10-novas-referencias.md). Os vídeos 11 a 13 vieram para deixar o fundo mais realista e estudar a câmera quadro a quadro: [decupagem/11-13-novas-referencias.md](decupagem/11-13-novas-referencias.md).

## Como a análise foi feita

1. **Todos os 9.465 quadros** dos 5 vídeos foram lidos por script, sem pular nenhum. Para cada quadro foram medidos brilho, saturação, diferença em relação ao quadro anterior, distância de histograma (para achar cortes) e o movimento global de câmera (deslocamento x/y, zoom e rotação estimados por pontos ORB). Os dados estão em `dados/*_metricas_por_quadro.csv`.
2. **Inspeção visual:** folhas de contato com 1 quadro a cada 10 (3 por segundo). Isso cobre todas as falas, poses e trocas de expressão, já que as legendas trocam a cada 0,3 s em média. Também foram vistos em resolução cheia os quadros de cada corte detectado e closes de rosto.
3. **Paleta:** k-means de 6 cores no quadro central de cada trecho (em `dados/*_trechos.json`) e amostras de pixel nos personagens.

Limitação honesta: a descrição visual escrita é por cena e por mudança de pose ou expressão, não uma linha para cada um dos 9.465 quadros. Os quadros intermediários de cada movimento estão cobertos pelas métricas numéricas.

## Índice

| Arquivo | Conteúdo |
|---|---|
| [01-estilo-geral.md](../1-estilo/01-estilo-geral.md) | A "fórmula" do estilo em uma página |
| [02-personagens.md](../2-personagens/02-personagens.md) | Anatomia base + catálogo de **todos** os personagens (formato, proporção, contorno, cores) |
| [03-expressoes.md](../2-personagens/03-expressoes.md) | Biblioteca de expressões e como elas mudam |
| [04-movimentos.md](../3-movimento/04-movimentos.md) | Movimentos dos personagens e da câmera |
| [05-cenarios.md](../4-cenarios/05-cenarios.md) | Catálogo de ambientes e cenários |
| [06-objetos-e-elementos.md](../4-cenarios/06-objetos-e-elementos.md) | Objetos, veículos, efeitos e elementos de cena |
| [07-paleta-luz-texturas.md](../1-estilo/07-paleta-luz-texturas.md) | Paletas (hex), iluminação e texturas |
| [08-edicao-legendas-ritmo.md](../1-estilo/08-edicao-legendas-ritmo.md) | Cortes, transições, legendas, ritmo e estrutura do roteiro |
| [decupagem/](decupagem/) | Decupagem cena a cena de cada vídeo, com tempos |
| [biblioteca.json](../biblioteca.json) | Os mesmos dados em formato para código (tokens de cor, proporções, expressões) |
| `folhas-de-contato/` | 3 quadros por segundo de cada vídeo, com número do quadro e tempo |
| `quadros-chave/` | Quadro central de cada trecho detectado |
| `detalhes/` | Closes de rostos e a **folha de expressões** (`folha-expressoes.jpg`) |
| `dados/` | Métricas por quadro (CSV) e trechos com paleta e movimento (JSON) |

## Como reutilizar numa nova animação

1. Escolha o elenco em `02-personagens.md`, partindo da anatomia base e trocando só roupa, cabelo e chapéu.
2. Escolha o cenário em `05-cenarios.md` e a paleta correspondente em `07-paleta-luz-texturas.md`.
3. Monte o roteiro visual com o padrão de `08-edicao-legendas-ritmo.md` (gancho em 1 s, troca de plano a cada ~2 s).
4. Use as expressões de `03-expressoes.md` pelo código (E01–E18) na decupagem.

## Ações do corpo (M13–M29)
`acoes-do-corpo/`: 21 tiras quadro a quadro (15 qps) das ações dos originais: golpe de machado, cavar, carregar, empurrar, girar válvula, comer, beber, pendurar, arrastar, levar golpe, correr. O nome começa pelo código M. Análise em `3-movimento/10-acoes-do-corpo.md`.
