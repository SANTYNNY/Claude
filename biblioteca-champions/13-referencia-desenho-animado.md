# 13 · Referência de desenho animado 2D: cortes, cor, nitidez, luz e corpo

Estudo de um episódio de desenho animado 2D de futebol (98 s, 1080p, 24 qps), mandado pelo usuário como referência de **acabamento**. Ele mostra como funciona um desenho animado de verdade. Não copiamos os personagens nem o traço dele; usamos só as regras de acabamento abaixo. Folha de contato: `folhas-de-contato/ref-desenho-animado-goat.jpg`.

## Medidas (média de 11 quadros, comparada com o nosso episódio v4 antes do ajuste)
| Medida | Referência | Nosso (v4) | O que fazer |
|---|---|---|---|
| Saturação média | 0,59 | 0,54 | cores um pouco mais vivas |
| Brilho médio | 0,71 | 0,57 | cenas mais claras; noite só quando a história pedir |
| Nitidez (variância do Laplaciano) | 744 | 530 | fundo sempre nítido, sem desfoque |
| Pixels muito escuros | 12% | 31% | menos sombra pesada, preto só no traço |
| Cor chapada (12 cores = % da imagem) | 80% | 79% | igual: manter chapado |

## Cortes e ritmo
- **Só corte seco.** Nenhum fade, nenhuma fusão: 25 cortes em 98 s, um plano a cada **3,8 s** em média (de 1 a 8 s).
- **Corte na fala:** cada frase nova ou cada reação ganha um plano. A reação de quem ouve vem num close curto (1 a 2 s).
- **Plano de apresentação do lugar** antes de entrar nele: fachada da casa, estádio visto de cima. Dura de 2 a 3 s e já mostra o lugar inteiro.
- **Inserto:** mão apontando, tela de TV com o placar "11 x 16". O inserto explica a piada sem fala.
- **Close de susto ou piada** com fundo de traços radiais (linhas de velocidade) no lugar do cenário.
- O mesmo enquadramento volta várias vezes (campo e contracampo), sempre igual, para o público se localizar.

## Cor e luz
- **Luz de desenho:** chapada, sem sombra projetada no chão a não ser um contato bem leve sob os pés. Quase não há gradiente; o volume é um 2º tom mais escuro e, às vezes, um risco claro de brilho (água, vidro, metal).
- **Paleta por cena:** cada lugar tem 2 ou 3 cores dominantes fortes (sala azul e laranja, piscina azul e creme, túnel amarelo e azul). O personagem se destaca porque a cor dele é diferente da dominante do fundo.
- **Céu e dia** claros e saturados; o preto aparece só no traço.

## Nitidez
- **Fundo sempre nítido**, mesmo no close. Não existe profundidade de campo. A separação entre personagem e fundo vem da cor e do traço, não do desfoque.

## Traço
- O mesmo traço preto em tudo, personagem e cenário. No personagem ele é contínuo, fechado e da mesma grossura em toda a silhueta.
- Linhas de dentro (dobra, músculo, ruga) mais finas e curtas, só onde precisa.

## Corpo (sem bug)
- **O corpo é sempre uma forma cheia e fechada:** pescoço, ombro, braço e mão saem um do outro sem emenda, fresta ou degrau. Nada "solto" ou "sobrando" em volta.
- **A cabeça fica na frente da gola.** A gola é desenhada inteira (redonda ou em V) e o pescoço entra nela.
- **Mãos grandes e expressivas**, sempre desenhadas (apontar, abrir os braços, segurar copo).
- **Pose com intenção:** o corpo inteiro participa do gesto (ombro sobe, quadril vira), não só o braço.

## O que já aplicamos no motor (`videos/saida-neymar/build`)
- `ep3_base.DESFOQUE = 0`: fundo nítido em todos os planos (antes desfocava de 2 a 6 px nos closes).
- `boneco.CONTORNO_FRAC = 0.010`: contorno externo bem fino e igual em toda a silhueta (1 a 3 px).
- Gola desenhada limpa (V ou redonda) atrás do rosto; pescoço recortado dentro dela.
- Boneco em camada própria, com contraste +8% e saturação +6%.

## Próximos ajustes sugeridos
- Clarear as placas do cenário (luz ambiente maior, menos sombra escura) para chegar perto do brilho 0,70.
- Trocar fades por corte seco e adicionar planos de apresentação de lugar e insertos.
