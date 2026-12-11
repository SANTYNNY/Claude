# Edição, cortes, grafismos e ritmo

## Números medidos (corpo do episódio, sem abertura e créditos)

| Episódio | Duração | Planos reais | Duração média | Mediana | Planos de push | Planos de pull |
|---|---|---|---|---|---|---|
| c01 T1E03 | 192 s | 45 | 2,51 s | 1,79 s | 9 | 7 |
| c02 T1E05 | 228 s | 35 | 4,18 s | 3,04 s | 11 | 10 |
| c03 T2E03 | 292 s | 67 | 3,08 s | 2,62 s | 8 | 24 |
| c04 T5E04 | 403 s | 107 | 2,96 s | 2,12 s | 27 | 29 |
| c05 Especial | 401 s | 110 | 2,91 s | 2,35 s | 7 | 27 |

- Desenhos novos por segundo nos diálogos: 6–12,5 (média ~9). Cada desenho segura 2 quadros, ou seja, animação "em 2s".
- A câmera está parada em ~70% dos quadros.

## Tipos de corte e transição (TR)

| Código | Nome | Como é | Quando |
|---|---|---|---|
| `TR01` | Corte seco | troca direta de plano | 85% das trocas, sempre no diálogo campo-contracampo |
| `TR02` | Chicote | whip pan de 4–6 quadros (0,2 s) com borrão de movimento forte na direção do giro. Sai de um plano e chega no outro | mudança de lugar, entrada de gag, troca entre cartelas |
| `TR03` | Flash dourado | clarão amarelo-dourado de 4–8 quadros com rosto borrado | abertura e passagem das cartelas para o título |
| `TR04` | Corte para confessionário | corte seco para o personagem sentado olhando a câmera, com a placa de nome entrando | comentário sobre a cena anterior |
| `TR05` | Corte para inserção gráfica | corte seco para tela cheia de objeto (livro de receitas, celular em ponto de vista, placa) com texto desenhado | explicar plano, receita ou mensagem |
| `TR06` | Íris/vinheta de binóculo | máscara preta com 2 círculos | ponto de vista de quem espia |
| `TR07` | Fade para preto | 12–24 quadros | só antes dos créditos |

## Grafismos fixos (GR)

| Código | Elemento | Especificação |
|---|---|---|
| `GR01` | **Placa de nome (lower third)** | retângulo marrom-escuro `#2A1A0E` com borda dourada fina. **Nome em CAIXA ALTA**, fonte sem serifa fina e dourada; abaixo, clube em fonte cursiva branca entre dois traços. Canto inferior esquerdo (às vezes direito), cerca de 22% da largura. Entra com brilho que varre da esquerda para a direita (6 quadros) e sai igual, depois de ~2,5 s. Só aparece na **primeira fala** de cada personagem no episódio. |
| `GR02` | **Cartela de apresentação** | fundo `PAL-CARTELA` com raios de luz e partículas. Personagem de corpo inteiro num lado, nome em **cursiva dourada** grande no outro, com traço sublinhado. Antes vem 1 close dele falando a piada, com uma letra gigante dourada do título passando atrás. |
| `GR03` | Título | letras serifadas douradas em caixa alta, com palavra pequena cursiva acima e traços dos lados. Todo o elenco em fila embaixo. |
| `GR04` | Logo da emissora | marca-d'água pequena no canto superior direito, cinza a 50% (opcional no nosso) |
| `GR05` | Inserção de texto desenhado | letras de mão em placas, cartazes, livros e telas. Faz parte do cenário, nunca legenda por cima. |
| `GR06` | Cartela "inscreva-se" | depois dos créditos: palavra cursiva dourada no canto e um personagem fazendo uma última piada |

**Não há legenda queimada** na referência. Se o nosso vídeo for para redes sociais, a legenda é opcional e precisa ficar discreta.

## Ritmo
- **Gancho:** a narração da abertura é uma pergunta ("O que acontece quando...?") e termina com o bordão + título. Leva 12 s.
- **Cartelas:** 3–5 personagens, 4–6 s cada (close com piada 2 s + corpo inteiro com nome 2–3 s).
- **Piada:** a cada 8–15 s. Muitas vezes é um corte seco para a reação muda de outro personagem (1–1,5 s, sem fala).
- **Confessionário:** a cada 30–45 s, com 3–8 s cada.
- **Silêncio cômico:** pausa de 0,5–1 s antes da resposta seca.
- **Música:** trilha orquestral leve ou de reality show por baixo, fanfarra na abertura e nos créditos. Efeitos sonoros de desenho: whoosh no chicote, pop, zap.
