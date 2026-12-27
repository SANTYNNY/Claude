# Elenco original e como criar personagens novos

Todos os personagens seguem o **molde** de `02-personagens.md`:
- cabeça branca redonda
- corpo de feijão sem pescoço
- membros de palito com mão redonda
- olhos de ponto oval
- contorno `#231819`

Só mudam **a cor do figurino, um traço marcante e um objeto**. As fichas em `fichas/` mostram cada personagem com **todas as expressões (E01–E18 + 3 extras) e as 13 poses**. Elas foram desenhadas pelo próprio motor, então são exatamente o que aparece no vídeo.

## Elenco já criado

### Projeto `astro` — teste-astronautas (CEN-01…06)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-astro-pipo | Pipo | o recruta | `#EC8E2F` / `#A85A17` laranja | `espeto` (cabelo espetado) | crachá RECRUTA, bolsinha | `fichas/astro-pipo.png` |
| PER-astro-dora | Dora | a comandante | `#1F2F55` / `#121B33` azul-marinho | `chanel` (castanho) | crachá ★, prancheta | `fichas/astro-dora.png` |
| PER-astro-balta | Baltazar | o engenheiro | `#7A2436` / `#4D1522` vinho | `barba` (ruiva) + boné | crachá ⚙, chave | `fichas/astro-balta.png` |

### Projeto `taxis` — Os Táxis do Marne (CEN-09, 11, 13, 20, 34–36)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-taxis-lulu | Lulu | o taxista | `#7A2436` / `#4D1522` vinho | `chofer` (boné de chofer) | `peito:'cachecol'` | `fichas/taxis-lulu.png` |
| PER-taxis-gallieni | Gallieni | o general | `#1F2F55` / `#121B33` azul | `kepi` (quepe com galões) | `peito:'botoes'`, bigode branco, pince-nez | `fichas/taxis-gallieni.png` |
| PER-taxis-soldado | Soldado | soldado francês | `#3F4E7E` / `#2A3558` | `kepi_sold` | `peito:'cinto'`, calça vermelha `#C8302C` | `fichas/taxis-soldado.png` |
| PER-taxis-alemao | Alemão | soldado alemão | `#6F7C8C` / `#4F5A68` cinza | `pickel` (capacete de ponta) | `peito:'cinto'` | `fichas/taxis-alemao.png` |
| PER-taxis-ministro | Ministro | o ministro | `#2A2630` / `#17141B` | `cartola` | `peito:'colete'`, bigode escuro | `fichas/taxis-ministro.png` |

### Projeto `fantasma` — O Exército Fantasma (CEN-37…41, CEN-13)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-fantasma-teo | Teo | o soldado-artista | `#5C6B3A` / `#3B4626` oliva | `m1` (capacete M1 com rede) | `peito:'tinta'` (mancha de tinta), pincel na orelha | `fichas/fantasma-teo.png` |
| PER-fantasma-sarge | Sargento Nico | o sargento do som | `#4A5530` / `#2F3720` | `fones` (capacete com fones) | `peito:'cinto'` | `fichas/fantasma-sarge.png` |
| PER-fantasma-ciclista | Ciclista | francês de bicicleta | `#2F5E9E` / `#1E3F6B` | `boina` | bigode `#3a2a22`, `peito:'listras'` | `fichas/fantasma-ciclista.png` |
| PER-fantasma-vigia | Vigia | oficial alemão de binóculo | `#6B7563` / `#474F42` cinza-campo | `stahlhelm` | `peito:'cinto'`, binóculo | `fichas/fantasma-vigia.png` |

Fotos do elenco: `fichas/astro-elenco.png` e `fichas/taxis-elenco.png`.

## Peças disponíveis no motor (para montar personagens novos)

| Campo | Valores já desenhados | Arquivo |
|---|---|---|
| `hair` | `espeto`, `chanel`, `barba` (astronautas); `chofer`, `kepi`, `kepi_sold`, `pickel`, `cartola` (táxis) | função `hair()` em `src/personagens.js` |
| `peito` | `cachecol`, `botoes`, `cinto`, `colete` | `drawChar` |
| `bigode` | cor do bigode (ex.: `#F4F2EC`) | `drawChar` |
| `oculos` | `true` (pince-nez) | `drawChar` |
| `calca` | cor da calça (sem ela, pernas de palito) | `drawChar` |
| `badge` | texto do crachá (ex.: `RECRUTA`, `★`) | motor dos astronautas |
| `prop` | objeto na mão (`pouch`, `prancheta`, `chave`…) | `drawPropBase` |
| `exp` / `pose` | E01–E18 + extras / 13 poses (ver `biblioteca-visual.html`) | `EXPS`, `POSES` |

## Como criar um personagem novo (qualquer tema)

1. **Papel na história:**
   - o “esperto” que quebra a regra
   - a autoridade que impõe a regra
   - o cético ou vítima
   - o coro (grupo que reage junto)
2. **Cor do figurino:** use um token forte de `1-estilo/07-paleta-luz-texturas.md` (A), diferente da cor dos outros. `esc` é a mesma cor cerca de 35% mais escura (sombra do cel shading).
3. **Um traço marcante na cabeça:** chapéu, cabelo, capacete, véu ou coroa. Desenhe em `hair()` com o contorno `OL`, com cerca de 10 px de linha no canvas de 512.
4. **Um objeto que conta quem ele é:** bola, enxada, cajado, prancheta.
5. **Registre antes de usar:**
   - acrescente a linha nesta página e em `02-personagens.md`
   - gere a ficha: `node cerebro/7-motor/ferramentas/fichas.js videos/<proj>/index.html cerebro/2-personagens/fichas <proj>-`
   - rode `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`
6. **Confira a ficha:**
   - contorno igual ao dos outros
   - olhos de ponto
   - o traço marcante lido de longe
   - nenhuma semelhança com personagem de outro criador

### Ideias de elenco por tema (sempre original)
- **Futebol:**
  - o craque (camisa de time fictício, cabelo marcante, bola)
  - o técnico (agasalho, boné, prancheta)
  - o juiz (preto, apito, cartão)
- **Agricultura:**
  - o agricultor novato (macacão, chapéu de palha, enxada)
  - a agrônoma (jaleco, óculos, tablet)
  - o veterano (barba, boné, espiga)
- **Bíblia e história:** túnica na cor do personagem, mais barba, véu ou coroa, e cajado, pergaminho ou lâmpada.
- **Corpo humano:** células e órgãos no molde (cabeça branca, corpo na cor da célula).

### Projeto `urso` — O Urso que Virou Soldado (CEN-42…46)
| Código | Nome | Papel | Cor (clara / sombra) | Cabeça | Detalhes | Ficha |
|---|---|---|---|---|---|---|
| PER-urso-wojtek | Wojtek | o urso-soldado (animal histórico, desenho original) | `#7A4E2E` / `#57361F` marrom | `furazerka` (bibico cáqui) | **variação animal do molde:** `cab:'#A8773F'`, `cabS:'#7E5530'`, `orelhas:true`, `focinho:true`, `peito:'barriga'`; escala 1,15 (0,55 quando filhote) | `fichas/urso-wojtek.png` |
| PER-urso-kuba | Kuba | o soldado que cuida do urso | `#B59A6A` / `#8A7248` cáqui do deserto | `furazerka` | `peito:'cinto'` | `fichas/urso-kuba.png` |
| PER-urso-bartek | Sargento Bartek | o oficial do alistamento | `#8A7248` / `#64522F` | `rogatywka` (quepe polonês de quatro pontas) | bigode `#3a2a22`, `peito:'cinto'` | `fichas/urso-bartek.png` |
| PER-urso-veterano | Veterano | ex-soldado no zoológico | `#5B6170` / `#3E4350` | `boina` | bigode branco `#e8e4dc`, `peito:'cachecol'` | `fichas/urso-veterano.png` |

**Variação animal (regra):** um animal usa o mesmo molde (cabeça redonda grande, corpo de feijão, membros de palito, olhos de ponto oval, sobrancelhas que atuam). Só mudam a cor da cabeça (`cab`/`cabS`, cel shading de 2 tons), as orelhas atrás da cabeça e o focinho claro com nariz preto, onde a boca continua sendo desenhada. Objetos de mão novos: `caixa` (munição), `cerveja`, `cigarro`, `mamadeira`.

### Projeto "O Homem que Comeu um Avião" (videos/homem-aviao)
| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `michel` | Michel, o Senhor Come-Tudo (desenho original, sem imitar a aparência real) | camisa listrada azul e branca (`#2F5E9E`), guardanapo branco no pescoço, boina preta, bigode em "M" escuro; objetos: garfo gigante, serra, pedaço de avião, copo com água e óleo | `fichas/aviao-michel.png` |
| `medico` | Doutora Inês, a médica | jaleco branco (`#EDEBE6`) com gola azul, estetoscópio, bolso com canetas, coque castanho, óculos redondos com cordão | `fichas/aviao-medico.png` |
| `publico`, `publico2` | plateia (coro M11) | vinho `#8A4A6A` com topete / verde `#3E7A6E` com coque | `fichas/aviao-publico.png`, `fichas/aviao-publico2.png` |

Peças novas do motor: cabelos `coque` e `topete`; peitos `guardanapo` (listras + guardanapo) e `jaleco`; objetos `garfo`, `pedaco`, `serra`, `copo`, `prancheta`, `banana`.

### Projeto "O Soldado que Não Sabia que a Guerra Tinha Acabado" (videos/onoda)
| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `onoda` | Onoda em 1944 (desenho original, sem imitar a aparência real) | farda cáqui `#8A7A4E` com cinto, bolsos e bandoleira; quepe de campanha com pano na nuca e botão de latão (**sem insígnia ou bandeira de guerra**); objeto: rifle | `fichas/onoda-onoda.png` |
| `onodaB` | Onoda depois de anos na selva | mesma farda mais gasta e com remendos, quepe com rasgos, barba por fazer (`c.barba`, pontos finos e fixos) | `fichas/onoda-onodaB.png` |
| `onodaV` | Onoda idoso no Brasil | camisa xadrez de tijolo `#B5543A`, chapéu de palha, bigode branco | `fichas/onoda-onodaV.png` |
| `suzuki` | O Mochileiro | camiseta amarela, alças de mochila azuis, chapéu de pano verde com faixa vermelha; objeto: câmera | `fichas/onoda-suzuki.png` |
| `taniguchi` | O Comandante, vendedor de livros | terno cinza com gravata vermelha, careca com laterais grisalhas, óculos redondos; objetos: livro e a ordem (papel) | `fichas/onoda-taniguchi.png` |
| `comp1`–`comp3`, `morador` | companheiros e moradores (coro M11) | farda cáqui / camisa bege | — |

Peças novas do motor: cabelos `quepe`, `chapeu`, `grisalho`, `palha`; peitos `farda` (com `remendos`), `mochila`, `terno`, `xadrez`; `barba` (por fazer); objetos `rifle`, `panfleto`, `camera`, `livro`. Regra: quando um personagem envelhece na história, crie uma variante do cartão (`onoda` → `onodaB` → `onodaV`) em vez de mudar o original.

### Projeto "Raspar o cachorro no calor?" (videos/cachorro-tosa, CEN-71…74)
Todos os cachorros usam o **molde de 4 patas** (`quad:true`, 02-personagens, "Animais de 4 patas"). Ficha geral: `fichas/tosa-cachorros.png`.

| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `thor` | Thor, o lulu laranja | pelo `#E8983E` / `#B8702A`, cabeça `#F2B25E`, juba creme, rabo de pluma enrolado | `fichas/tosa-thor.png` |
| `thorL` | Thor ofegando | igual, com a língua de fora | `fichas/tosa-thorL.png` |
| `thorC` | Thor de casaco | casaco vermelho `#C8302C` com barra branca por cima do pelo | `fichas/tosa-thorC.png` |
| `thorR` | Thor raspado | corpo rosa `#F1BFAF` com pontinhos, cabeça peluda e rabo de pompom | `fichas/tosa-thorR.png` |
| `thorQ` | Thor queimado de sol | igual ao raspado, em vermelho `#E8644E` | `fichas/tosa-thorQ.png` |
| `thorF` | Thor com falhas | pelo laranja com manchas de pele rosa | `fichas/tosa-thorF.png` |
| `thorN` | Thor embolado | pelo escuro com nós em espiral | `fichas/tosa-thorN.png` |
| `husky`, `golden`, `pastor` | raças de pelagem dupla | cinza com barriga branca e rabo enrolado / dourado com orelha caída e rabo baixo / preto e caramelo com rabo baixo | `fichas/tosa-husky.png` … |
| `pipoca`, `york` | raças de pelo que cresce sempre | poodle caramelo de cachos e rabo de pompom / york azul-aço com laço vermelho e rabo curto | `fichas/tosa-pipoca.png`, `fichas/tosa-york.png` |
| `re` | Rê, a tosadora | molde humano, avental verde-água `#1E6E78` com patinha, cabelo cacheado; objetos: máquina de tosa, escova, tesoura | `fichas/tosa-re.png` |

Peças novas do motor: `drawDog` (4 patas), `orelhas()` (`pontuda`, `caida`, `poodle`), `focinhoQ` (focinho em 3/4), cabelos `poodle`, `laco` e `cacheado`; peito `avental`; objetos `maquina`, `escova`, `tesoura`.

### Projeto "Dormir tarde cobra 6 preços" (videos/dorme-tarde, CEN-75, 76, 95, 96, 72, 74, 21)
| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `caio` | Caio, o notívago | molde humano, moletom amarelo `#E5A92E` com capuz, cordões brancos e bolso canguru; cabelo `baguncado` escuro espetado; olheiras roxas (`olheira:true`, some quando ele dorme cedo); objetos: celular, caneca | `fichas/dorme-caio.png` |

Peças novas do motor: cabelo `baguncado`, peito `moletom`, `olheira()`, objetos `celular` e `caneca`, pose `celular`, chave `cab` (cor do rosto, ex.: vermelho de raiva `#E8553E`).

### Projeto "O cachorro que achou a taça da Copa" (videos/copa-pickles, CEN-82, 83, 84, 97, 98, 99)
Ficha geral: `fichas/copa-elenco.png`.

| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `pickles` | Pickles, o collie | molde de 4 patas, pelo preto `#2E2729`, juba e patas brancas, listra branca na testa (`focBranco`), orelhas caídas, rabo baixo; chaves `fareja` (cabeça baixa farejando), `gravata` (gravata-borboleta vermelha) e `inclina` (cabeça de lado) | `fichas/copa-pickles.png` |
| `david` | David, o dono | suéter verde-musgo `#5E6B3A`, boina preta, cachecol cinza (desenho original) | `fichas/copa-david.png` |
| `guarda`, `guarda2` | policiais de Londres | farda azul-escura `#1F2A44` com botões dourados, capacete alto genérico sem brasão | `fichas/copa-guarda.png` |
| `jog1`, `jog2` | jogadores da seleção | camisa branca com gola vermelha, sem escudo nem número; topete / cacheado | `fichas/copa-jog1.png` |
| `jorn` | repórter / fotógrafo | terno marrom, chapéu verde, gravata vermelha; objetos câmera e microfone | `fichas/copa-jorn.png` |

Peças novas do motor: peito `gola`; no cachorro, `fareja`, `gravata` e `inclina`; objeto 3D `taca()` (figura alada dourada segurando um vaso, base azul, sem logo).

### Projeto "Os 33 mineiros" (videos/mineiros, CEN-112, 113, 114, 119)

| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `mario` | Mário, mineiro líder | macacão laranja `#E8742A` com alças e faixa refletiva, capacete amarelo com lanterna, bigode | `fichas/min-mario.png` |
| `min2`, `min3`, `min4` | mineiros (coro dos 33) | macacão laranja ou azul, capacetes amarelo, branco ou vermelho | `fichas/min-min2.png`, `fichas/min-min3.png`, `fichas/min-min4.png` |
| `eng` | engenheira do resgate | colete refletivo verde-limão com faixas, capacete branco sem lanterna (desenho original) | `fichas/min-eng.png` |
| `fam`, `fam2`, `fam3` | famílias no acampamento | coque / cacheado / topete; cachecol | `fichas/min-fam.png`, `fichas/min-fam2.png`, `fichas/min-fam3.png` |

Peças novas do motor: cabelo `capacete` (com `capC` e `lamp`), peitos `macacao` e `refletivo`, funções `brilho()` e `brilhoCab()` (FX27, brilho 2D no corpo), objetos 3D `torre()` e `capsula()`.

### Projeto "O furinho na janela do avião" (videos/aviao-janela, CEN-103, 104, 120)
Ficha geral: `fichas/av-elenco.png`.

| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `lia` | Lia, passageira curiosa | blusa coral `#F06A5A`, laço vermelho no cabelo; sentada na janela (a poltrona esconde as pernas) | `fichas/av-lia.png` |
| `comis` | comissário de bordo | colete azul-marinho `#1F2A44` com camisa branca e gravata-borboleta vermelha, topete (sem logo de companhia real) | `fichas/av-comis.png` |
| `pas1`, `pas2` | passageiros (coro) | camisa verde e grisalho com bigode / blusa mostarda e coque | `fichas/av-pas1.png`, `fichas/av-pas2.png` |

Peças novas do motor: objetos 3D `jato()` (avião de passageiros genérico), `nuvens()` e `oval()` (janela oval); usa o brilho 2D FX27.


## Elenco de "O furinho na tampa da caneta" (roteiro 41)
- **Téo**: menino de camiseta azul (#2F8FD0) e cabelo espetado castanho (cabelo novo `espetado`), segura uma caneta (objeto novo `caneta`). Ficha: `fichas/can-teo.png`.
- **Professora**: verde (#3EAA6E), coque e cachecol. **Bia** (rosa, laço) e **Gui** (amarelo, cacheado): colegas de turma.

## Elenco de "A tampa do bueiro redonda" (roteiro 37)
- **Beto**: trabalhador de manutenção, uniforme azul, colete refletivo laranja (`vest`), capacete branco e bigode. **Colega**: macacão laranja e capacete amarelo, trabalha lá embaixo no bueiro.

## Elenco de "As bolinhas pretas no vidro do carro" (roteiro 35)
- **Duda**: motorista de camiseta amarela (#F2C230) e boné azul virado para trás (cabelo novo `bone`).

## Elenco de "3 dias no fundo do mar" (roteiro 42)
- **Harrison**: cozinheiro do rebocador, camiseta branca e cabelo curto escuro; passa o vídeo com água até o peito dentro da bolha de ar. **Mergulhador**: roupa de neoprene preta (`peito: 'neoprene'`) e capacete amarelo com lanterna. Fichas: `fichas/mar-*.png`.

## Elenco de "O homem que plantou uma floresta" (roteiro 31)
- **Jadav menino** (16 anos, camiseta branca, cabelo curto), **Jadav adulto** (camisa xadrez verde, lenço branco amarrado na testa, cabelo novo `lenco`, bigode) e o **fotógrafo** (colete bege, câmera, grisalho). Animais da floresta em recorte 2D de 4 patas (`bicho(tipo)`: elefante, rinoceronte, tigre, veado). Fichas: `fichas/flo-*.png`.

## Elenco de "O homem que cortou uma montanha" (roteiro 34)
- **Dashrath** (lenço laranja amarrado na testa, bigode, objeto novo `martelo` que bate no ritmo), **Dashrath velho** (barba e bigode brancos), **Falguni** (vestido laranja, coque, cachecol) e **vizinhos** (coro). Fichas: `fichas/mon-*.png`.

## Elenco de "O cachorro que esperou na estação" (roteiro 38)
- **Hachiko**: akita creme (#E8C48A) no molde de 4 patas (`quad: true`), orelhas em pé, peito e focinho brancos, rabo enrolado. **Hachiko velho**: pelo mais pálido, deitado (`deita: true`, pose nova do cachorro). **Estátua**: o mesmo molde em bronze (#9A7A48). **Professor** (terno marrom, chapéu, bigode) e o coro da estação (passageira, passageiro, menino). Fichas: `fichas/hac-*.png`.

## Elenco de "Ela caiu do céu" (roteiro 39)
- **Juliane**: vestido azul-claro, cabelo loiro preso em coque (cor do cabelo pelo campo novo `hc`). **O pai** em lembrança (chapéu de explorador, colete bege, binóculo, bigode) e dois **trabalhadores** (camisa xadrez, chapéu de palha). Fichas: `fichas/jul-*.png`.

## Elenco de "Ele sobreviveu a duas bombas" (roteiro 40)
- **Tsutomu** (camisa branca com gola, cabelo curto, óculos redondos pelo campo novo `oc`, maleta) em quatro fases: jovem, **enfaixado** (faixa na cabeça, campo novo `faixa`), aos 60 (grisalho) e aos 93 (cabelo e bigode brancos). **O chefe** (terno escuro, topete) e um **passageiro** do trem. Fichas: `fichas/dua-*.png`.

## Elenco de "O homem que desconfiou do computador" (roteiro 43)
- **Stanislav**: camisa cinza-esverdeada genérica sem insígnia, cabelo curto escuro, quase sempre de braços cruzados e desconfiado. **Operadores** com fones (coro). Fichas: `fichas/pet-*.png`.

## Elenco de "Por que a gente se arrepia?" (roteiro 47)
- **Nina**: uniforme amarelo-sol, cabelo cacheado escuro com faixa amarela, cachecol cinza; versão **com fones** (`fone:true`: faixa rosa e conchas desenhadas por cima do cabelo). **O ancestral peludo** (corpo marrom com tufos de pelo `peludo:true`, bigode). **Bolinha**, gato cinza listrado de 4 patas (`quad`, `gato:true`, focinho de gato com bigodes) e a versão **eriçada** (`erica:true`, espetos de pelo). Fichas: `fichas/arr-*.png`.

## Elenco de "Por que o avião não voa em linha reta?" (roteiro 48)
- **Davi**: menino curioso, camiseta verde, boné laranja. **A comandante Bia**: uniforme azul-marinho genérico sem logo, quepe de piloto (`chofer`), terno com gravata. Fichas: `fichas/rot-*.png`.

## Elenco de "A caixa-preta é laranja" (roteiro 44)
- **Lia**: investigadora, macacão azul-marinho, coque escuro, lanterna. **Rafa**: cientista do laboratório, jaleco branco, cabelo curto, óculos redondos (`oc`). Fichas: `fichas/cai-*.png`.

## Elenco de "A trégua de Natal de 1914" (roteiro 45)
- **Tom**: farda cáqui genérica, quepe de pano (`quepe`). **Karl**: farda cinza genérica, capacete de ponta (`pickel`), bigode. Soldados do coro dos dois lados. Sem insígnias e sem armas. Prop novo `choco` (barra de chocolate sem marca). Fichas: `fichas/tre-*.png`.

## Elenco de "O cachorro que salvou uma cidade" (roteiro 46)
- **Togo**: husky pequeno preto e cinza, peito e focinho brancos, arreio vermelho (`arreio:true`), 4 patas. **Balto**: husky maior, preto. Time de huskies (cinza, marrom, claro). **Estátua do Balto** em bronze. **Seppala** e **outro condutor**: parka com capuz de pelo (campo novo `capuz`). **A doutora**: casaco vermelho com botões, coque. Prop novo `caixote` (caixa de madeira do remédio, sem letras). Fichas: `fichas/tog-*.png`.

## Elenco de "A onda de melaço" (roteiro 50)
Dona Lia (vizinha, lenço vermelho, avental, balde), Nico (menino entregador, boné marrom, suspensórios, bochecha suja), Seu Otávio (gerente, terno cinza, colete, bigode, cartola, pincel), Bruno (operário, macacão azul), o juiz (toga preta com peitilho branco, peruca branca baixa `hair:'peruca'`, óculos), Nico adulto (casaco marrom, chapéu, bigodinho), morador (figurante) e Pipa, o cavalo de carroça (`cavalo-4-patas.js`). Fichas: `fichas/melaco-*.png`.
