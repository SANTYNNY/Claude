# 09 · Paleta, luz, sombra e texturas

Paletas: k-means de 6 cores do quadro central de cada plano (todas em `dados/*_planos.json`, campo `paleta`). Abaixo, as paletas dos lugares principais.

## A. Paletas por ambiente

| Ambiente | Cores (da mais frequente para a menos) | Clima |
|---|---|---|
| Palco dourado de apresentação | `#130e09` `#1e1811` `#4e4a46` `#f8da81` `#d8a080` `#c4c4c4` | preto quente com ouro |
| Mansão de dia (confessionário, sala) | `#e9e6d7` `#63322e` `#c6b79d` `#391d14` `#ac1118` `#99865b` | creme claro, madeira escura, vermelho do clube |
| Sala com sofás vinho | `#351813` `#6a554d` `#eae4d6` `#c6bfaf` `#a60e12` `#ad9278` | quente, aconchegante |
| Floresta | `#181d12` `#0b481c` `#402b17` `#66734a` `#b29475` `#3ba9d6` | verde-escuro saturado, vinheta |
| Floresta (diálogo) | `#0a270b` `#2c1b0f` `#02512c` `#c6a389` `#50614c` `#d1070a` | |
| Tenda de bolos | `#fefefe` `#151e49` `#1c1612` `#99b1c6` `#fcc88e` `#b99965` | branco estourado, alegre |
| Livro de receitas (inserto) | `#e0ac76` `#e22b42` `#b2722e` `#491c0d` `#fefb5e` | toalha xadrez vermelha e amarela |
| Jardim / quintal | `#684a36` `#51392b` `#2b592d` `#1b1207` `#d0b914` | |
| Shopping | `#cfd6d5` `#272221` `#283f76` `#835e43` `#e3ba89` `#939fa6` | cinza-claro neutro |
| Fliperama | `#2f223e` `#875b48` `#16101a` `#313c79` `#ae9216` `#aa9aab` | roxo escuro com neon |
| Fliperama (close) | `#1c131f` `#3c2f55` `#6e3221` `#7f5b6c` `#b3999f` `#ceae20` | |
| Cidade-sede | `#3e7371` `#828a72` `#f0edcd` `#334533` `#b7b59f` `#2ea4ae` | turquesa e areia |
| Orla | `#95917b` `#dff1f5` `#695d41` `#3f2719` `#379c93` `#d7cfa8` | |
| Quarto coletivo | `#411f14` `#937a69` `#d8c3c5` `#f9f4f5` `#d50f1c` `#2c6662` | lilás acinzentado e branco |
| Festa | `#764c86` `#b50c03` `#888bc1` `#472129` `#e89c89` `#f9effb` | roxo festivo |

**Médias medidas por vídeo** (brilho de 0–255 / saturação de 0–255): 01 = 118/93 · 02 = 65/140 (floresta escura e saturada) · 03 = 152/94 (tenda clara) · 04 = 99/104 · 05 = 129/94.

## B. Iluminação

1. **Personagem chapado:** não há sombra própria pintada no personagem (nem 2 tons). O personagem é iluminado "pela cena" só por meio da **gradação geral** do quadro.
2. **Gradação por cena (color grade):** noite e interiores escuros recebem uma camada de cor por cima de **tudo**, personagens incluídos: fliperama roxo, floresta verde, festa magenta. A pele do personagem fica tingida (ex.: pele clara vira `#b3999f` no fliperama).
3. **Vinheta:** escurecimento suave nos cantos em cenas de floresta, noite e fliperama (≈ 20–35%).
4. **Luz pintada no cenário:** feixes diagonais claros sobre a parede (sol pela janela), janelas acesas, abajur com halo.
5. **Luz de efeito (temporada 5 em diante):** brilho de neon atrás das cabeças (luz de recorte colorida e difusa), feixes de luz (god rays) e holofote de palco com cone de luz e poeira.
6. **Sombra:** sombra de contato suave e escura (cerca de 30–40% de opacidade, borda desfocada) sob pés e objetos. Nos cartões de apresentação há sombra projetada alongada no chão (estúdio com rebatedores, ep. 03).

## C. Texturas

- **Personagens:** nenhuma textura. Só a barba rala, pontilhada ou em mancha translúcida.
- **Cenários:** quase lisos. Há padrões desenhados (papel de parede com arabescos, carpete galáctico do fliperama, xadrez do sofá, ladrilho hexagonal) e um leve degradê em céus e paredes grandes.
- **Composição:** desfoque gaussiano de profundidade, brilho aditivo, partículas douradas, leve granulação apenas na abertura dourada.

### Texturas no motor 3D (modo desenho 2D)
O filtro de pintura do modo 2D (`cenas3d/desenho2d.js`) apaga ruído fino. Por isso a textura do cenário precisa ser um **padrão desenhado grande**, como nos originais:
- madeira com veio grosso e nó (`texMadeira`);
- piso de pedra em dois tons com junta grossa (`texPiso`);
- couro capitonê com gomos e costura (`texCouro`);
- vidro com reflexo diagonal largo e caixilho grosso.

Nunca deixe um vão preto ou uma parede lisa atrás do personagem. Ponha ali o que existe no lugar: grade com a rua atrás, floreira, faixa do clube ou placa do escudo.

## D. Regras rápidas de cor para o nosso estilo

1. Cores de time saturadas nos personagens (vermelho `#d4070a`, amarelo `#f4de19`); cenário 15–30% menos saturado.
2. Branco do olho sempre `#ffffff` e contorno sempre quase preto: são os pontos de maior contraste do quadro.
3. Cada lugar tem uma cor-assinatura (creme da mansão, verde da floresta, branco da tenda, roxo do fliperama).
4. Noite = gradação colorida + vinheta, nunca personagem preto.
