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

### Projeto "AgendeGo: a prateleira do Rafael" (videos/agendego-rafael)
| id | Personagem | Desenho | Fichas |
|---|---|---|---|
| `rafael` | Rafael, o barbeiro | avental grafite `#2E3340` sobre camisa branca, alças de couro com fivelas de latão, bolso com pente amarelo e tesoura; topete alto penteado para trás com degradê nas laterais; barba por fazer e bigode grosso; objetos: tesoura (abre e fecha), celular com o app, caixa de produtos | `fichas/agendego-rafael-rafael.png` |
| `cliente` | Caio, o cliente que comentou | camiseta verde `#3E7A6E` listrada, topete curto; objetos: pote de pomada, celular | `fichas/agendego-rafael-cliente.png` |
| `clienteA`, `clienteB` | clientes na cadeira | capa de corte escura com gola de papel branca e fios de cabelo caídos (`peito:'capa'`), sentados (`sent`) | `fichas/agendego-rafael-clienteA.png` |
| `espera1`–`espera3` | clientes no banco de espera (coro M11) | vermelho com chapéu, amarelo com coque, azul grisalho; sentados | — |

Peças novas do motor: cabelo `barbeiro` (topete + degradê); peitos `avental` e `capa`; objetos `tesoura`, `celular`, `pomada`; pose sentada `sent:true` (pernas dobradas, pés a 0,29 acima da base do cartão: no assento, use `y = altura do assento − 0,79`).
