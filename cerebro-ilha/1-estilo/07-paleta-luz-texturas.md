# 07. Paleta de cores, iluminação e texturas

Medido em todos os 39.070 quadros (`../5-referencias/dados/metricas_por_quadro.csv`):
- `bright` = brilho médio de 0 a 255
- `sat` = saturação média de 0 a 255
- `hue` = matiz mediano dos pixels saturados, em graus

## Números gerais

| Trecho | Brilho | Saturação | Matiz mediano | Leitura |
|---|---|---|---|---|
| Episódio inteiro | 130 | 103 | — | Claro e de saturação média: não é neon |
| Abertura fria | 115 | 101 | 48° (amarelo-oliva) | Cais e floresta |
| Abertura musical | 134 | 112 | 58° | A parte mais colorida |
| Chegada no cais | 137 | 93 | 48° | Fundo bege, oliva e turquesa; quem dá a cor são os personagens |
| Fogueira e times | 121 | 110 | 32° (laranja-âmbar) | Entardecer |
| Confessionário | 120 | 96 | 40° | Madeira marrom |
| Chalés | 113 | 113 | 50° | |
| Refeitório | 119 | **136** | 40° | O mais saturado: amarelo de janela, comida vermelha |
| Gancho final | 150 | 106 | 46° | Céu dourado |

## Tokens de cor

### Cenário (pintura, sem contorno)
| Token | Hex | Onde |
|---|---|---|
| `CEU-DIA` | `#A2DAEE` | Céu azul-claro chapado |
| `CEU-DIA-2` | `#92CCE5` | Céu perto do horizonte |
| `NUVEM` | `#B5E5ED` | Nuvem em recorte com contorno branco-azulado |
| `AGUA` | `#42B2AD` | Lago turquesa (sombra `#35B5A2`, reflexo em linha `#77CFCB`) |
| `AGUA-SATURADA` | `#03C0C2` | Faixa de lago visto do alto |
| `MORRO-ROXO` | `#6A7B9B` | Morros e montanhas distantes (`#4A6082` na sombra) |
| `PINHEIRO-AZUL` | `#45708E` | Floresta em sombra (`#293C41` no mais escuro) |
| `PINHEIRO-OLIVA` | `#677F75` | Pinheiros ao sol |
| `TERRA-OLIVA` | `#9B8343` | Chão da clareira e grama seca (`#5C4B2C` na sombra) |
| `MADEIRA-CAIS` | `#897D65` | Tábuas do cais (`#6E6754` sombra; veios `#393228`) |
| `MADEIRA-INTERIOR` | `#8D7153` | Paredes e beliches (`#BD8F49` claro) |
| `AREIA` | `#F4E0B9` | Praia (`#EFD0BD` rosada) |
| `ROCHA-ROSADA` | `#AA917E` | Rochas da clareira (`#7E6658` sombra) |
| `PAREDE-CHALE` | `#9B9C84` | Tábuas cinza-esverdeadas dos chalés |
| `TELHADO` | `#634D2A` | Telhado marrom (refeitório; nos chalés puxa para o avermelhado) |
| `CEU-ENTARDECER` | `#EFD177` | Céu dourado (`#E5C564`) |
| `NOITE` | `#4B4B3E` | Céu noturno com lua (fim da abertura); lua `#F3EFB2` |
| `JANELA-AMARELA` | `#C5A841` | Janelas do refeitório e do chalé |

### Personagens (cor chapada, contorno preto)
| Token | Hex |
|---|---|
| `CONTORNO` | `#000000` (até `#0A0505`) |
| `BRANCO-DENTE` / `ESCLERA` | `#FAFAFA` |
| `BOCA-INTERIOR` | `#6C0505` (vermelho-escuro, medido) · língua `#F27EA2` |
| Peles | ver `../2-personagens/02-personagens.md` (`PELE-CLARA` `#F6C388` … `PELE-MARROM-ESCURA` `#7B5402`) |
| Cores de figurino recorrentes | verde-oliva `#767600`/`#574221` · cinza-esverdeado `#566260` · rosa `#F87BD0` · vermelho `#A60000` · azul-marinho `#323473` · azul-petróleo `#027B9A`/`#06605E` · amarelo-cabelo `#DFBC0D` · laranja-cabelo `#EA8A0A` · verde-moicano `#49C756` · creme `#F2E3BE` |

### Como combinar
- **Personagem saturado sobre fundo terroso.** O fundo fica entre `sat` 60 e 110; o figurino e o cabelo, mais acima. Verde-oliva, cáqui e cinza aparecem nos dois, mas no personagem com contorno.
- **Turquesa + bege + oliva** é a assinatura do cenário externo de dia.
- **Amarelo-âmbar + marrom** é a assinatura dos interiores e do entardecer.

## Iluminação

- **Não há luz direcional nos personagens:** nem sombra própria, nem sombra projetada, nem brilho especular, nem rim light. A "luz" é a cor chapada.
- No **cenário**, a luz é pintada: um lado mais escuro nos troncos e casas, sombra sob o cais, céu mais claro no horizonte. São áreas chapadas de 2–3 tons, sem degradês fortes.
- **Hora do dia = troca de paleta do fundo** (ver 05-cenarios). Ao entardecer, o quadro inteiro fica âmbar. Nos fades de fim de bloco, o quadro todo escurece por igual.
- **Efeitos de luz desenhados:** sol em espiral de linhas, feixe do refletor, brilho do flash da câmera (flash branco no quadro todo).

## Texturas

- **Personagens:** nenhuma. Vetor limpo.
- **Cenário:** granulado leve de pintura ou papel em rochas, terra, madeira e paredes. As tábuas têm linhas de veio no tom escuro. Os pinheiros têm galhos em "arcos" ou "serrilha". As folhas das árvores outonais têm veios claros.
- **Água:** chapada, com linhas onduladas claras de reflexo e anéis concêntricos ao redor de objetos.
- **Céu:** chapado, nuvens em recorte, sem textura.
- O ruído de compressão do arquivo (YouTube 720p) **não** faz parte do estilo.
