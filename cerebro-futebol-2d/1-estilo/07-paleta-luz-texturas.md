# Paleta, luz e texturas

Valores medidos por k-means nos quadros de referência (`../5-referencias/dados/*_planos.json` tem a paleta de 6 cores de **cada plano**).

## Tokens fixos

| Token | Hex | Uso |
|---|---|---|
| `TR-CONTORNO` | `#231608` (de `#1F150C` a `#2E1C13`) | contorno e linhas internas. Nunca preto puro |
| `ES-BRANCO` | `#F8F6EF` | esclera, dentes, camisa branca (branco levemente quente) |
| `BO-INTERIOR` | `#5A1F1F` | interior da boca aberta |
| `BO-LINGUA` | `#E58A8A` | língua |
| `PE-CLARA` / sombra | `#F4D8C8` / `#D0B292` | pele clara rosada |
| `PE-MEDIA` / sombra | `#DDA281` / `#B88365` | pele média (bronzeada) |
| `PE-MORENA` / sombra | `#B18E73` / `#765D4C` | pele morena |
| `PE-ESCURA` / sombra | `#593D3C` / `#3A2626` | pele negra |
| `OLHEIRA` | base da pele × 0,85, um pouco mais roxa | olheiras e marcas de cansaço |
| `CAB-GRISALHO` | `#C9C8C8` com fios `#9A9A9A` | cabelo grisalho |
| `DOURADO-PLACA` | `#E8C27A` → `#8C6A2E` (degradê) em fundo `#2A1A0E` | placa de nome e cartelas |

## Paletas por ambiente (PAL)

| Código | Ambiente | Cores dominantes (ordem de área) |
|---|---|---|
| `PAL-MANSAO-DIA` | salas internas da mansão | `#F8F2D5` `#F4EDC6` (parede creme) · `#594D3C` (madeira) · `#8F2A2A` (veludo vinho) · `#D7BC79` (dourado) |
| `PAL-SALAO-NOITE` | jantar, piano | `#2E3550` (janela noite) · `#F0E8D0` (parede) · `#7A1E1E` (cortina) · `#C9A44A` (ouro) · luz de vela `#FFE7A0` |
| `PAL-FLORESTA` | exterior com mata | `#0B4509` `#0D2208` `#392513` · pele `#D58863` em destaque |
| `PAL-COZINHA-TV` | estúdio de programa | `#FEFEFE` (branco dominante 60%) · `#171D3B` (bandeirinhas azul-marinho) · `#9EC5E4` · `#F5C392` |
| `PAL-QUARTO-LILAS` | alojamento | `#F3E9E1` · `#B19DAD` (lilás acinzentado) · `#817058` · `#D11220` (acento) |
| `PAL-FESTA` | festa à noite | `#7C5590` (roxo 64%) · `#B60C03` · `#452029` + lasers e luzes coloridas que piscam a cada ~0,5 s |
| `PAL-CARTELA` | apresentação | `#6D4F23` `#926C32` (fundo marrom dourado) · `#EEAF2D` `#FBEE97` (brilhos) |
| `PAL-AEREA` | mansão vista de cima | `#6E8F2E` (gramado) · `#8A4E2C` (penhasco) · `#2BB7C9` (água turquesa) · `#E9E2B8` (pedra) |

## Luz
- **Plana e clara** quase sempre. A luz é sugerida pela posição da sombra de 2 tons (vem de cima, levemente de frente).
- **Sem sombra projetada forte** no chão em interiores. Há uma mancha de contato suave sob os pés, `#000` a 15–25%.
- **Luz de ambiente** é feita tingindo a cena inteira, personagens inclusive:
  - noite: tudo mais azul e escuro, multiplicar por `#8A93B8`
  - festa: roxo, com flashes coloridos
  - vela ou abajur: halo amarelo suave
- **Efeito de raiva:** a cena inteira fica vermelha. Tinge a pele com `#E07050`, o fundo vira degradê vermelho e aparecem veias nos olhos.
- **Contraluz dourada** só nas cartelas: brilho e partículas douradas.

## Texturas desenhadas
- Papel de parede: damasco ou listras tom sobre tom (diferença de ~6% de luminosidade).
- Barba por fazer: pontilhado de pontos de 1–2 px na cor da sombra da pele.
- Cabelo crespo ou cacheado: massa de cor com pequenas voltas em linha interna.
- Tecido xadrez em sofás, veludo com linhas de dobra, madeira com veios em linha fina.
- Grama e folhagem: massas de cor com recortes serrilhados e 2–3 tons.
- Água: turquesa com manchas brancas onduladas e brilhos em estrela.
