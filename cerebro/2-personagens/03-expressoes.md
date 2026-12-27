# 03. Expressões

Referência visual: `../5-referencias/detalhes/folha-expressoes.jpg` (16 rostos numerados, extraídos dos vídeos).

## Peças do rosto (o "kit")

| Peça | Variações observadas |
|---|---|
| **Olho de ponto** | Oval preto sólido e vertical: o padrão |
| **Olho de círculo** | Círculo branco com contorno e pupila pequena: surpresa, medo, foco |
| **Olho de pálpebra** | Ponto com linha reta por cima (meio fechado): convencido, entediado, inexpressivo |
| **Olho fechado ^** | Arco para cima: feliz. Arco para baixo ou traço reto: aliviado, dormindo |
| **Olho > <** | Dois "V" deitados: dor, esforço, risada forçada |
| **Olho vermelho** | Íris vermelha brilhante com sombra escura sobre a testa: malvado ou possuído |
| **Sobrancelha** | Traço grosso curto. Para baixo no centro = raiva/determinação; para cima = medo; uma só erguida = desconfiança ou ironia |
| **Boca traço** | Linha curta: neutro |
| **Boca sorriso** | Arco ou sorriso torto de um lado: convencido |
| **Boca O** | Oval aberto com língua rosa: choque |
| **Boca grade** | Retângulo branco com divisões verticais (dentes cerrados): raiva, tensão, nervoso |
| **Boca D aberta** | Meia-lua aberta com fileira de dentes em cima: gritando, rindo |
| **Boca ondulada** | Linha em zigue-zague ou "~": preocupado, confuso |
| **Bigode** | Forma preta grande em "M" que esconde a boca (general) |
| **Extras** | Gota de suor azul · bochechas rosa · fumaça branca saindo da cabeça · veias ou rachaduras vermelhas |

## Biblioteca de expressões (códigos para usar na decupagem)

| Código | Nome | Olhos | Sobrancelhas | Boca | Extras | Visto em |
|---|---|---|---|---|---|---|
| **E01** | Neutro | pontos | retas, leves | traço curto | — | Cientista, guardas, chefe |
| **E02** | Convencido | 1 ponto + 1 pálpebra, ou ambos meio fechados | uma erguida | sorriso torto | — | Novato, cientista, chefe, soldado britânico (assinatura do estilo) |
| **E03** | Feliz/fofo | ^ ^ | arqueadas | sorriso pequeno | bochechas rosa | Preso tricotando, novato |
| **E04** | Choque | círculos grandes, pupila pequena | erguidas | O com língua | — | Motorista do airbag, navegadora |
| **E05** | Preocupado | círculos ou pontos | inclinadas para cima | ondulada | **gota de suor** | Golpista no fim, motorista nervoso |
| **E06** | Raiva | círculos com pupila central | V forte | grade de dentes | — | Preso no fim |
| **E07** | Gritando | pontos | V | D aberta com dentes | braço erguido, dedo | Diretor de voo, repórter |
| **E08** | Dor fingida/esforço | > < | — | aberta | suor | Golpista segurando o pescoço, soldado com machado |
| **E09** | Inexpressivo | pálpebras caídas | retas | traço | — | Motorista calmo, chefe vendo a batida |
| **E10** | Malvado/possuído | vermelhos brilhantes | V | sorriso largo com dentes | sombra escura sobre os olhos, veias e rachaduras vermelhas | Preso |
| **E11** | Descolado | óculos escuros | — | sorriso de dentes | — | Motorista conversível |
| **E12** | Fúria | pontos | V forte | escondida (bigode) ou grade | **fumaça branca** saindo da cabeça | General |
| **E13** | Aliviado | traços fechados | relaxadas | ondinha "~" | suor | Motorista do airbag, novato no banheiro |
| **E14** | Nervoso tentando sorrir | 1 piscando, 1 aberto | desencontradas | grade | suor | Soldado observador |
| **E15** | Determinado | pontos com reflexo | V leve | traço pequeno | — | Adolescente ao volante, chefe |
| **E16** | Espanto | círculos enormes | altas | O pequeno | — | Navegadora olhando a janela |
| **E17** | Dormindo | arcos para baixo | — | traço | — | Tripulação nos sacos de dormir |
| **E18** | Desconfiado | um olho estreito | uma erguida, outra baixa | traço torto | — | Agente de seguros, capitão |

## Como as expressões mudam

1. **Troca seca, pose a pose:** a expressão muda de um quadro para outro, sem interpolar a forma (estilo cut-out). A troca cai **na palavra-chave da narração**. Exemplos: "rolls his eyes" (olhos sobem), "NO GO" (operadores arregalam os olhos), "Are you insane?" (boca abre).
2. **Escada de emoção em 3 passos** ao longo de 2–4 s, sempre no mesmo plano:
   - Preocupado (E05) → Aliviado (E13) → Convencido (E02): observador na árvore, quadros 1740–1850
   - Choque (E04) → Aliviado (E13) → Descolado (E11): motorista do airbag, quadros 1240–1310
   - Neutro (E01) → Convencido (E02) → Sorriso de dentes: chefe no placar "dias sem batida" (o sorriso cresce a cada número)
   - Feliz (E03) → Inexpressivo (E09) → Raiva (E06) → Possuído (E10): preso no final
3. **Gota de suor** aparece de repente ("pop") e fica durante a tensão. É o elemento mais repetido nos 5 vídeos.
4. **Boca fala:** em closes, a boca alterna aberta e fechada no ritmo da narração quando o personagem "diz" a frase.
5. **Reação em coro:** grupos (operadores, soldados, guardas) mudam juntos e arregalam os olhos (E16) ao mesmo tempo.
6. **Efeito no ambiente acompanha a emoção:** raiva extrema traz veias e rachaduras vermelhas que se espalham pela parede e pelo chão, mais tinta vermelha na luz. Fúria traz fumaça branca. Alegria traz bochechas rosadas.

## Nomes no motor (`videos/*/index.html`, campo `exp`)

| Código | `exp` | Código | `exp` | Código | `exp` |
|---|---|---|---|---|---|
| E01 | `neutro` | E07 | `grito` | E13 | `alivio` |
| E02 | `deboche` | E08 | `esforco` | E14 | `nervoso` |
| E03 | `feliz` | E09 | `tedio` | E15 | `determinado` |
| E04 | `choque` | E10 | `possuido` | E16 | `espanto` |
| E05 | `preocupado` (ou `flagrado`) | E11 | `descolado` | E17 | `sono` |
| E06 | `bravo` | E12 | `furia` | E18 | `desconfiado` |

Variações extras do motor: `revira` (revirar os olhos, "rolls his eyes"), `malicia` (E02 com olhar de lado e dentes), `piscada`.
No roteiro, `kw` faz a troca cair na palavra-chave da narração (regra 1), sem animação de "pop" na cabeça.

## E19–E21: tristeza e desespero (vida.js)
| Código | `exp` | Desenho |
|---|---|---|
| E19 | `triste` | olhos baixos com pálpebra caída inclinada, sobrancelha com a ponta de dentro para cima, boca em arco para baixo |
| E20 | `chorando` | olhos apertados em arco, riachos de lágrima azul e gotas caindo, boca aberta tremendo para baixo |
| E21 | `desesperado` | olhos arregalados com pupila tremendo, sobrancelhas bem inclinadas, boca de grito para baixo com dentes, suor saltando |
Combine com as poses M38 `triste` e M39 `desesperado` (3-movimento/11-corpo-fisica-luz.md). Escada: E05 → E19 → E20; no susto: E04 → E21.
