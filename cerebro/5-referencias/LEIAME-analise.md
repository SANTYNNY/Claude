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
| 06 | — | How One Cart Stopped an Entire Army | — | — | **não analisado** |
| 07 | `07-neymar-barca-psg` | Neymar quer sair do Barça (enviado em 17/12/2026) | 87,1 s | 1920×1080 · 60 fps | 5.222 |

**Atenção:** a referência 07 é de **outro estilo** (caricatura de jogador real, cenário pintado, horizontal, só diálogo, sem narrador). O resumo está em [1-estilo/10-linha-b-caricatura-dialogo.md](../1-estilo/10-linha-b-caricatura-dialogo.md) e a decupagem em [decupagem/07-neymar-barca-psg.md](decupagem/07-neymar-barca-psg.md). Ela não muda a Linha A (01–05) até o usuário escolher a linha do canal de futebol.

O vídeo 06 está só no seu computador (`C:\Users\santy\Downloads\...`), e esta sessão roda na nuvem sem acesso a ele. Para incluí-lo, envie o arquivo no chat.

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
