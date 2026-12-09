# 02. Personagens: anatomia, proporções, contorno e cores

Imagens:
- `closes/PER-I01_apresentador.jpg` a `PER-I24_…jpg`: um quadro em resolução cheia de cada personagem
- `../5-referencias/detalhes/folha-elenco-referencia.jpg`: os 24 juntos
- `expressoes/folha-expressoes.jpg`: as expressões

Medidas de contorno e paleta de cada close: `../5-referencias/dados/medidas-personagens.json`.

> **Atenção à identidade.** O episódio é de outro criador. Os personagens abaixo são **material de estudo**. Na nossa animação, reaproveite o **molde** (anatomia, traço, proporções, cores por tipo) e os **arquétipos**, mas crie um elenco **original**: nome, penteado, roupa e combinação de cores diferentes. Nunca copie a figura inteira de um personagem (mesmo cabelo + mesma roupa + mesmas cores + mesmo acessório).

---

## A. Anatomia base (vale para todos os humanos)

```
        ____________
       /  cabelo     \      ← cabelo = bloco chapado de 1–2 cores, mechas em "dentes de serra"
      |  ▬▬     ▬▬    |     ← sobrancelha = traço grosso, muito expressivo
      |  ●       ●    |     ← olhos: maioria = amendoado com esclera, íris e pálpebra reta pesada (alguns homens = ponto preto); mulheres = esclera branca + íris colorida + cílios
      |      \_       |     ← nariz = ângulo em "L" ou "V" (só o traço)
      |    ‾‾‾‾‾‾     |     ← boca larga; sorriso = faixa branca de dentes
       \_____  _____/       ← queixo pontudo ou mandíbula quadrada (rosto GEOMÉTRICO, de quinas)
             ||             ← pescoço fino e reto
        _____||_____
       /   tronco    \      ← tronco em trapézio (ombro largo, cintura fina)
      /|             |\     ← braços finos e longos, cotovelo em ângulo; mão angular, dedos retos
       |_____________|
         |    |   |         ← pernas longas e finas (≈ metade da altura)
        _|    |   |_        ← pés/sapatos grandes e chapados (tênis brancos, botas, sandálias)
```

### Proporções (medidas em PG de corpo inteiro, por exemplo `../5-referencias/folhas-de-planos/folha_011.jpg`, P111)

| Parte | Medida |
|---|---|
| Altura total | **≈ 4,5 a 5 cabeças**. Adolescentes estilizados, alongados. O apresentador tem ≈ 4,7. |
| Cabeça (com cabelo) | ≈ 20–22% da altura. Rosto mais alto que largo. Topo da cabeça plano ou recortado pelo cabelo. |
| Pescoço | Fino, ≈ 25–35% da largura do rosto. Visível. |
| Ombros | ≈ 1,6–2× a largura da cabeça nos rapazes, ≈ 1,3× nas moças. |
| Cintura | Bem fina: tronco em V (rapaz) ou ampulheta (moça). |
| Pernas | ≈ 48–52% da altura. Finas, com joelho quase reto. |
| Braços | Chegam ao meio da coxa. Mãos pequenas e angulosas. |
| Pés | Grandes e chapados (sapato ≈ 0,6–0,8 cabeça de comprimento). |
| Variação "grandalhão" | PER-I07, I22 e I06: tronco ≈ 2,5–3× a cabeça, cabeça pequena e quadrada encaixada, braços grossos. |
| Variação "gordinha" | PER-I10 e I21: corpo em pera ou bola. Mesma cabeça e mesmos olhos. |
| Variação "magrelo" | PER-I23 e I11: ombro estreito, pescoço comprido, braços de palito. |

### Contorno (linha)

- **Cor:** **preto puro**. Mediana medida entre `#000000` e `#0A0505`, nos 24 closes. Não é marrom, nem colorido.
- **Espessura:** uniforme (traço vetorial, **sem variação de pincel**), com pontas arredondadas.
  - Close (rosto ≈ 400 px de largura em 720p): **12–16 px**
  - PM: 8–10 px
  - PG: 3–5 px
  - Regra prática: **≈ 2,5–4% da largura da cabeça**
- **Linhas internas** (dobras, bolsos, divisão do cabelo, nariz, rugas): mais finas, ≈ 50–70% do contorno.
- O contorno fecha **todas** as formas do personagem e dos objetos que ele toca (malas, prancha, bandeja, machado).
- O **cenário não tem contorno preto** (veja 07-paleta-luz-texturas).

### Cor e sombreamento

- **Cor chapada, 1 tom por área.** Na pele não há cel shading de 2 tons nem degradê.
- As únicas "sombras" são formas chapadas de um 2º tom, desenhadas como parte do figurino ou do rosto:
  - barba por fazer do apresentador (castanho-acinzentado sobre a pele)
  - mechas de outra cor no cabelo (gótica, punk)
  - bolsos e dobras da roupa num tom mais escuro
- **A luz da cena não tinge o personagem.** De dia, ao entardecer ou dentro do chalé, a pele e a roupa ficam iguais. O clima vem do fundo (ver 07). A exceção são os fades para preto e para branco, que escurecem ou clareiam o quadro inteiro.
- O personagem **não projeta sombra no chão**. Ele "flutua" sobre o cenário pintado; os pés só encostam na linha do chão.

### Peles (amostras medidas nos closes)

| Token | Hex | Quem |
|---|---|---|
| `PELE-CLARA` | `#F6C388` | A maioria (pêssego/salmão) |
| `PELE-PALIDA` | `#F2E9D9` | Gótica |
| `PELE-ROSADA` | `#F6D2A9` | Amiga gordinha, rapaz de gorro |
| `PELE-MORENA-CLARA` | `#D49464` | Garota de chanel, amiga magra, rapaz de colete |
| `PELE-MORENA` | `#C77D47` | Galã moreno |
| `PELE-MARROM` | `#AA6745` | Garota grande |
| `PELE-MARROM-ESCURA` | `#7B5402` | Cozinheiro, grandão de bandana |
| `PELE-MARROM-ESCURA-QUENTE` | `#74472B` | Acrescentado para o elenco de jogadores (ver 04-jogadores.md): versão menos esverdeada do token acima |

### Rosto: as peças

| Peça | Como é |
|---|---|
| Olho masculino | **Na maioria dos rapazes:** olho amendoado com esclera branca, íris pequena colorida e pupila, cortado em cima por uma pálpebra reta e pesada (olhar semicerrado: a marca do estilo). **Só em alguns** (apresentador, cozinheiro, figurantes em plano aberto): ponto preto oval vertical sem esclera. Revisado ao comparar com uma geração errada no Gemini. |
| Olho feminino | Esclera branca amendoada grande, íris colorida (azul, verde, castanho, âmbar), pupila preta, 2–3 cílios em ponta no canto externo. |
| Sobrancelha | Traço grosso e curto. Carrega a maior parte da expressão. |
| Nariz | Ângulo em "L" ou "V", ou só uma linha curta. Nunca tem preenchimento. |
| Boca | Larga (≈ 40–50% do rosto quando aberta). Fechada: linha. Sorriso: faixa branca de dentes. Aberta: interior vermelho-escuro com língua rosa. |
| Orelha | Forma em "C" simples, às vezes com piercing ou argola. |
| Mão | Angular, com dedos retos e retangulares. Para gestos: indicador erguido, joinha, punho, mão aberta "explicando". |
| Extras | Gota de suor azul-petróleo; rubor (riscos rosados); pintas; aparelho nos dentes; sardas em pontinhos. |

---

## B. Catálogo do elenco da referência (estudo)

Cores aproximadas (k-means nos closes e conferência visual). As colunas trazem o código, o arquétipo, o formato e as proporções, o figurino com as cores e a personalidade em cena.

| Código | Arquétipo | Formato e proporção | Figurino e cores | Personalidade e marcas |
|---|---|---|---|---|
| **PER-I01** | **Apresentador** carismático e sádico | Alto, 4,7 cabeças, mandíbula quadrada com barba por fazer | Cabelo preto despenteado `#100E0E`; camisa de botão cinza-esverdeada `#566260` com bolsos; camiseta branca de manga comprida por baixo; calça cáqui `#8C8466`; tênis brancos; colar de cordão com pingente verde-oliva `#8E8F55` | Sorriso largo constante, mão na cintura, dedo erguido. Se diverte com o sofrimento alheio. |
| **PER-I02** | **Gótica** sarcástica | Esguia | Pele `#F2E9D9`; cabelo chanel preto com mechas `#42BAAF`; batom escuro esverdeado; corpete preto; mangas listradas verde-oliva; saia preta, meia-calça, coturnos | Braços cruzados, olhos semicerrados, desdém. Revira os olhos. |
| **PER-I03** | **Punk** encrenqueiro | Ombro largo, queixo quadrado | Moicano verde `#49C756` sobre laterais pretas; piercings e alargadores azul-petróleo; coleira de espinhos; camiseta preta com caveira creme; mangas creme `#F5E2BE`; calça xadrez escura; tênis vermelhos | Sorriso torto, ameaça com o punho, intimida (aperta bochecha). |
| **PER-I04** | **Patricinha arrogante** | Cintura fina, cabelo longo liso | Cabelo preto longo `#2E2822` com reflexo cinza; top bordô; short cargo cáqui; óculos escuros espelhados | Olhar de lado, careta de nojo, mão no cabelo. |
| **PER-I05** | **Nerd tagarela** (óculos e aparelho) | Baixa, rosto redondo | Óculos grandes de lente azul-clara `#D1F9FA`; aparelho; rabo castanho `#703007` com laço rosa; colete verde-oliva com bottons; calça rosa | Riso enorme (boca D), fala sem parar, abraça todo mundo. |
| **PER-I06** | **Cozinheiro ameaçador** | Grandalhão, cabeça quadrada pequena, sobrancelha única grossa | Pele `#7B5402`; chapéu de chef branco; camiseta amarelo-clara `#D0D177`; avental branco | Grita, encara, faca ou cutelo na mão. Olho saltado. |
| **PER-I07** | **Grandalhão bobo e afetuoso** | Corpo largo em bloco, cabeça pequena quadrada | Cabelo amarelo `#DFBC0D` espetado; regata branca com folha verde-azulada `#3FA7A0`; bermuda cargo oliva | Comemora com os punhos, abraça esmagando, sorriso bobo. |
| **PER-I08** | **Avoada** | Esguia, olhos enormes | Cabelo amarelo longo `#E2BD09`; bandana azul `#73A6F9`; olhos azuis; top vermelho; saia laranja listrada; botas | Olhar vazio e sorridente, grita de susto, flerta. |
| **PER-I09** | **Atleta competitiva** | Ombro forte, sobrancelha grossa | Rabo de cavalo preto com elástico azul; regata azul-marinho `#323473`; short; meias altas listradas | Determinada, olhar "fala sério", levanta halter. |
| **PER-I10** | **Garota grande e falante** | Corpo largo, rosto de queixo pontudo | Pele `#AA6745`; rabo preto com faixa creme; argolas prateadas; camiseta creme com estampa de laranjas; jeans | Mão na cintura, desdém, encara o cozinheiro. |
| **PER-I11** | **Nerd convencido** | Magro, pescoço longo | Cabelo ruivo-castanho `#A14705`; óculos verdes; camiseta azul-petróleo `#027B9A` com patch; mangas listradas rosa; teclado pendurado | Fala difícil, se acha galã, é ignorado. |
| **PER-I12** | **Ruiva elétrica** | Cabelo volumoso cacheado | Cabelo laranja `#EA8A0A`; olhos verdes; top e saia de folhas verdes `#70A53D` | Energia maníaca, salta, cai, sorri de dentes. |
| **PER-I13** | **Emo tranquilo** | Rosto comprido, franja | Cabelo preto com franja; jaqueta e mochila azul-ardósia; camiseta verde-clara com mão preta; calça camuflada | Sorriso de lado, olhos semicerrados, romance com a gótica. |
| **PER-I14** | **Caubói galanteador** | Alto, queixo comprido | Chapéu de caubói verde-oliva `#97975C`; cabelo loiro; camisa rosa `#F87BD0` aberta; colar de contas; bermuda jeans | Punho erguido, sorriso de propaganda, mão na aba do chapéu. |
| **PER-I15** | **Surfista sonolenta** | Esguia | Cabelo loiro `#F2CF6E` em rabo; roupa azul-clara `#82D3CE`; prancha vermelha `#9B0101` e laranja `#F5A00A` | Olhos meio fechados, voz arrastada, prancha que acerta os outros. |
| **PER-I16** | **Atleta exibido** | Queixo largo | Faixa vermelha e branca na testa; agasalho vermelho `#A60000`; cabelo castanho `#533108` | Exibido, flerta (olhos semicerrados + sorriso). |
| **PER-I17** | **Certinha** | Rosto oval | Pele `#D39567`; chanel castanho `#664708`; blusa cinza com gola branca; calça oliva | Educada, olhar de lado desconfiado. |
| **PER-I18** | **Esquisito do gorro** | Curvado, cara de sono | Gorro azul-petróleo `#06605E` com pompom; moletom verde-oliva; calça azul | Apático, olhar perdido. |
| **PER-I19** | **Galã moreno** | Ombro largo, cabelo médio | Pele `#C77D47`; cabelo castanho-escuro; regata verde-oliva; colar de cordão | Sorriso confiante; as garotas desmaiam. |
| **PER-I20** | **Amiga magra** (dupla) | Esguia | Pele `#D49464`; marias-chiquinhas pretas com elástico rosa; top listrado preto e branco; short rosa | Empolgada, dramática, chora quando separam a dupla. |
| **PER-I21** | **Amiga gordinha** (dupla) | Corpo de bola | Pele `#F6D2A9`; marias-chiquinhas pretas; top listrado; short rosa `#F494C4` | Fofa (mãos no peito), desmaia pelo galã. |
| **PER-I22** | **Grandão sério** | Bloco, cabeça quadrada com cavanhaque | Pele marrom; bandana branca; camiseta verde-oliva com letra laranja; calça cinza | Confiante, joinha, troca olhares hostis. |
| **PER-I23** | **Novato pegador** | Magrelo, dente para fora | Cabelo castanho `#70440A`; camiseta creme; bermuda | Tenta galantear todas e não consegue carregar malas. |
| **PER-I24** | **Rapaz comum** | Médio, cabelo repartido | Pele `#D49464`; cabelo castanho-escuro; camiseta branca com estampa vermelha; colete azul-esverdeado | Olhar desconfiado de lado. |

### Animais e criaturas (mesmo traço: contorno preto, cor chapada)

| Código | O quê | Como é |
|---|---|---|
| PER-IA01 | Urso | Marrom, boca vermelha com dentes brancos triangulares, garras cinza (`../4-cenarios/objetos/individuais/OBJ-I12.jpg`) |
| PER-IA02 | Cervo | Bege, pernas longas finas, chifres claros (OBJ-I10) |
| PER-IA03 | Barata | Marrom em gota, patas de linha, aparece em close (OBJ-I09) |
| PER-IA04 | Tubarões | Azul-ardósia, boca rosa enorme com dentes em serra, aos pares (OBJ-I11) |
| PER-IA05 | Mergulhão | Preto e branco, olho vermelho, bico verde-azulado (OBJ-I14) |
| PER-IA06 | Gaivota | Branca, bico amarelo, cara mal-humorada (OBJ-I15) |
| PER-IA07 | Larva gigante | Amarelo-esverdeada em gomos, olho de pálpebra (OBJ-I13) |
| PER-IA08 | Esquilo azul, porco-espinho rosa, passarinho azul | Figurantes da abertura |

---

## C. Como criar um personagem novo neste molde

1. Escolha um **arquétipo** da tabela (ou combine dois) e a **variação de corpo** (padrão, grandalhão, gordinha, magrelo).
2. Desenhe a cabeça **geométrica** (queixo em V ou mandíbula quadrada), com os olhos do gênero e sobrancelha grossa.
3. Dê um **cabelo-silhueta** reconhecível: bloco chapado com recortes em serra. A silhueta tem de ser identificável em preto.
4. Defina o figurino com **1 cor dominante saturada + 1 neutra + 1 detalhe** (acessório-assinatura: óculos, colar, chapéu, faixa, teclado...).
5. Aplique contorno preto uniforme (≈ 3% da largura da cabeça), cores chapadas e sem sombra.
6. Confira o contraste. O personagem é **mais saturado que o fundo** (fundos são terrosos e acinzentados).
7. Registre o personagem novo aqui com o código `PER-I25…`, antes de usá-lo.
