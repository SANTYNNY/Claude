# 05. Ambientes e cenários

- Miniatura de cada cenário: `miniaturas/individuais/CEN-Ixx.jpg`. Folha com todos: `miniaturas/folha-cenarios.jpg`.
- Paleta de 6 cores de cada miniatura (k-means): `../5-referencias/dados/paletas-cenarios.json`.

## Como o cenário é feito (vale para todos)

- **Pintura 2D chapada, sem contorno preto.** As bordas são feitas pela diferença de cor. Os detalhes (tábuas, veios, rachaduras, folhas) são linhas num **tom mais escuro da mesma cor**, nunca pretas.
- **Formas geométricas e estilizadas:**
  - pinheiros = triângulos altos com "galhos" em serrilha ou em arcos
  - morros = ondas arredondadas
  - montanha-símbolo = rocha inclinada como uma barbatana
  - nuvens = recortes ondulados com contorno claro
- **Cores terrosas e pouco saturadas** (oliva, cáqui, cinza-violeta, marrom-acinzentado) para os personagens se destacarem. As exceções saturadas são a **água turquesa** e o **céu azul-claro**.
- **Profundidade por camadas** (parallax nos movimentos):
  1. frente: tocos, pilares do cais, pedras
  2. meio: o chão onde o personagem pisa
  3. fundo: lago, morros
  4. último plano: céu
- **Perspectiva** simples e um pouco torta (cais em diagonal, chalés em 3/4). Não há fuga rigorosa.
- **Textura leve** de pintura ou papel nas rochas, terra e madeira, visível em close (CEN-I21).

## Catálogo

| Código | Cenário | Elementos | Paleta dominante | Uso no episódio |
|---|---|---|---|---|
| **CEN-I01** | Cais e placa | Cais de tábuas cinza-oliva em diagonal; pilares; pneu preto pendurado; placa de madeira bege com letras vermelhas; praia bege; lago turquesa; escada e estrutura do cais ao fundo | `#6E6754` `#897D65` `#42B2AD` `#C8C598` | Palco principal: chegada dos competidores (≈ 10 min) |
| **CEN-I02** | Ilha, vista geral | Ilha arborizada, chalés pequenos, cais, rocha-barbatana à direita, sol com espiral, água turquesa | `#A2DAEE` `#35B5A2` `#9B9251` | Abertura, transições de bloco |
| **CEN-I03** | Clareira da fogueira | Tocos de árvore em semicírculo, fogueira de pedras e lenha, tambor de lata, placa de madeira em arco, pinheiros azulados | `#A88E4C` `#5C4B2C` `#4F7784` | Abertura fria; reunião dos times |
| **CEN-I04** | Floresta azul | Pinheiros azul-índigo e azul-petróleo em camadas, troncos marrons, chão oliva | `#293C41` `#45708E` `#9A874F` | Abertura fria (marshmallow, prêmio) |
| **CEN-I05** | Lago e morros roxos | Água turquesa chapada com reflexos em linha clara; morros cinza-violeta com pinheirinhos; céu azul-claro | `#40B1AF` `#92CCE5` `#4A6082` | Iates chegando |
| **CEN-I06** | Praia | Areia bege-clara, pedras cinza, mar turquesa, pinheiro solitário | `#F4E0B9` `#9CE5F0` | Abertura (espelho), lixo na praia |
| **CEN-I07** | Cachoeira | Penhasco marrom recortado; queda d'água verde-água; sol branco com anéis | `#70C0BC` `#D7EFEC` `#846652` | Abertura (bote) |
| **CEN-I08** | Confessionário (banheiro externo) | Tábuas marrons verticais; tela xadrez no alto; prateleira com rolo de papel e garrafa; vaso; moscas | `#766440` `#8E8264` `#D6BB79` | Depoimentos (câmera fixa frontal) |
| **CEN-I09** | Chalés, exterior | 2 chalés de madeira com telhado marrom, varanda, escadas e pilotis; pinheiros azuis; montanha roxa; bétulas brancas | `#9B8343` `#475F70` `#6A7B9B` | Divisão dos chalés |
| **CEN-I10** | Chalé, interior | Beliches de madeira com colchão amarelo; fogão a lenha preto; tapete redondo laranja (sol); cortina amarela; janela | `#8D7153` `#BD8F49` `#E3C56F` | Escolha das camas, gag da barata |
| **CEN-I11** | Varanda do chalé | Parede de tábuas cinza-esverdeadas; porta com tela; janela de treliça; corrimão | `#5B5530` `#707959` `#969D92` | Conversas na porta |
| **CEN-I12** | Banheiros comunitários | Bloco de cimento cinza, porta laranja, caminho de pedras, bétulas com folhas douradas | `#8E7F3C` `#507697` `#9D9E80` | Plano de situação |
| **CEN-I13** | Refeitório, exterior | Galpão de madeira cinza-esverdeada, telhado vermelho-marrom, árvores outonais amarelas, pinheiros azuis | `#938040` `#4F6475` `#A8DAF1` | Entrada do refeitório |
| **CEN-I14** | Refeitório, interior | Mesas compridas e bancos; vigas; cabeça de alce na parede; luminárias pendentes; lareira de pedra; janelas amarelas | `#A98A45` `#774E21` `#C7B987` | Fila da comida, refeição |
| **CEN-I15** | Balcão da cozinha | Balcão bege; bandejas cinza com compartimentos; janela de serviço; parede oliva | `#898250` `#CDA858` `#D0D1CF` | Cozinheiro servindo |
| **CEN-I16** | Penhasco-barbatana | Rocha vertical inclinada com pinheiros no topo; lago; árvore escura em silhueta à frente; céu dourado | `#E5C564` `#677F75` `#362E2D` | Gancho do fim |
| **CEN-I17** | Topo do penhasco | Borda de rocha cinza com grama no topo; céu amarelo com nuvens cinza contornadas | `#EFD177` `#A59A7A` | Todos em roupa de banho na beira |
| **CEN-I18** | Iate no lago | Iate branco com faixa dourada e escotilhas; espuma; morros roxos | `#97D2EB` `#11ACAB` `#485772` | Chegada de cada competidor |
| **CEN-I19** | Céu com sol em espiral | Céu azul-claro chapado; sol creme com espiral de linhas; nuvens em recorte ondulado | `#A1DCF0` `#E5E8CC` | Contra-plongée, gag do splash |
| **CEN-I20** | Noite: fogueira e lua | Lua cheia gigante amarelo-pálida; céu verde-acinzentado escuro; fogueira laranja | `#D0D299` `#F3EFB2` `#708C82` | Fim da abertura |
| **CEN-I21** | Clareira ao entardecer | Rocha e terra rosadas; grama oliva; tocos; luz baixa | `#7E6658` `#AA917E` `#EDCF94` | Fogueira e divisão dos times |
| **CEN-I22** | Cais visto do alto | Tábuas do cais em diagonal; faixa de lago turquesa saturado no topo; terra oliva | `#5E5A3E` `#03C0C2` | Fundo dos PP do apresentador na fogueira |
| **CEN-I23** | Sob o cais | Pilares e escada escuros, praia bege, lago | `#7D7B69` `#F6E2BB` | Fundo dos PP do apresentador no cais |
| **CEN-I24** | Refeitório com mesas cheias | Duas mesas, lareira, janelas amarelas | `#91794C` `#795124` `#B59B3C` | Refeição em grupo |

## Clima e hora do dia (como o cenário muda)

| Momento | O que muda | Exemplo |
|---|---|---|
| Dia | Céu `#A2DAEE`, água `#35B5A2`–`#42B2AD`, fundos oliva e bege | cais, iate |
| Entardecer | Céu amarelo-dourado `#EFD177`; tudo puxa para âmbar e sépia; nuvens cinza | CEN-I16, I17; abertura P033 |
| Noite | Céu escuro (azul-noite ou verde-acinzentado), estrelas em pontinhos, lua gigante pálida | abertura P085–P087 |
| Interior | Âmbar, laranja e marrom de madeira; amarelo de janela | CEN-I10, I14 |

A troca de hora do dia é feita **no fundo** (repintado). Os personagens mantêm as mesmas cores.
