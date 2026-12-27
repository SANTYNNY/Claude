# 02. Personagens

Veja também: `../5-referencias/detalhes/closes-rostos-1.jpg`, `closes-rostos-2.jpg` e `folha-expressoes.jpg`. Fichas do elenco original desenhadas pelo motor: `fichas/`.

## A. Anatomia base (vale para todos)

```
        ___________
      /  (cabelo /  \      ← cabelo ou chapéu: forma chapada por cima da cabeça
     |    chapéu)    |
     |   ●       ●   |     ← CABEÇA: círculo levemente ovalado (mais largo em cima)
     |       ▬       |        branca, contorno grosso escuro
      \_____________/
         /‾‾‾‾‾‾‾\         ← sem pescoço: a cabeça sobrepõe o corpo
     ●──|  CORPO  |──●     ← braços de palito + mão = bolinha escura
        |  feijão |        ← CORPO: cápsula ou feijão, cor = roupa
         \_______/
           |   |           ← pernas de palito longas (sem pé, ou pé = ponta curva)
           |   |
```

### Proporções (medidas nos quadros de corpo inteiro)
| Parte | Medida |
|---|---|
| Altura total | ≈ 3 cabeças |
| Cabeça | ≈ 33–40% da altura total; largura ≈ altura (círculo), às vezes um pouco mais larga que alta |
| Corpo (tronco) | largura ≈ 65–80% da largura da cabeça; altura ≈ 1,0–1,1 cabeça (pedido do usuário: tronco um pouco mais comprido; no motor `BODY.h` 246); formato de feijão ou cápsula, base arredondada |
| Pernas | ≈ 1,1–1,4 cabeça de comprimento; um traço só (espessura ≈ o contorno ×1,5); ligeiramente curvas |
| Braços | ≈ 0,8–1,0 cabeça; traço único; mão = círculo escuro de ≈ 8–10% da cabeça |
| Olhos | pontos ovais pretos de ≈ 6–8% da cabeça, separados por ≈ 30% da largura, na altura de 45–50% da cabeça |
| Boca | ≈ 15–25% da largura da cabeça, a ≈ 65–70% da altura da cabeça |
| Variação "grandão" | O preso de 300 lb (cela rosa): corpo **mais largo que a cabeça** (≈ 1,3×), cabeça menor em relação a ele |
| Variação "baixinho" | Mesmo esqueleto com escala geral menor (crianças na multidão, idosa) |

### Contorno (linha)
- **Cor:** marrom muito escuro ou quase preto (≈ `#2A1E1E` – `#1E1416`), nunca preto puro.
- **Espessura:** ≈ 2,5–3,5% da largura da cabeça. Grossa e uniforme, com leve variação de pincel (aspecto desenhado à mão, extremidades arredondadas).
- Contorna cabeça, corpo, cabelo, chapéu e acessórios. **Braços e pernas são o próprio traço** (sem preenchimento).
- Detalhes internos (bolsos, botões, gravata, crachás) usam linha mais fina (≈ 50–60% do contorno).

### Traço de espessura variável e toon shading (motor, refino do vídeo do melaço)
> **Atualização aprovada (style frame):** com o acabamento cinema (`estiloCinema()`, padrão), a sombra do corpo e da cabeça vira **degradê suave** (lado da luz quente, oposto frio/azul-violeta), com **rim e traço dourados** do lado da luz (`sombraSuave`, `sombraSuaveCab`, `rimLuz` em `clima.js`). O toon de borda dura abaixo continua como base quando o acabamento cinema está desligado.

Nos originais o contorno **não é uniforme**: é fino do lado de onde vem a luz e engrossa (cerca de 2,5×) do lado da sombra e na parte de baixo, como uma pincelada. A sombra do corpo e da cabeça é um **toon** de borda dura que acompanha a silhueta.
- **Contorno:** `traco()` em `build/montar.py` (bloco "acabamento do traço"). A silhueta é pintada em `#231819` deslocada para o lado oposto à luz, e por cima vai um traço fino (0,7 do antigo).
- **Lado da luz:** `L2D.x` (-1 = luz da esquerda, 1 = da direita). O `clima.js` calcula a cada quadro pela posição do sol em relação à câmera, com folga para não trocar de lado no meio do plano. O brilho especular (`brilho`, `brilhoCab`) segue o mesmo lado.
- **Toon do corpo:** a parte iluminada é o próprio feijão deslocado para a luz; o que sobra vira a sombra, que segue a forma. A cor da sombra é `toonS(c)`: a cor da roupa escurecida e **puxada para o azul-violeta** (não só mais escura, como nos originais).
- **Toon da cabeça:** meia-lua lilás (`#D9D6E6`) do lado da sombra e embaixo.
- **Cores:** roupas em tons limpos e saturados (o laranja, o vermelho e o azul fortes das referências). Evite cinza e marrom apagados: se o papel pede cinza, puxe para o azul (`#76808E`).
- **Definição:** no realce, os personagens não passam pelo FXAA e recebem nitidez leve (`nitP` .45); levam 40% da gradação do fundo (`tomP`), para ficarem no mesmo tom do ambiente sem perder a cor chapada.

### Cor e sombreamento
- **Pele/cabeça:** branco quase puro (`#FCFBFE` com luz neutra). Não há tom de pele: todos têm cabeça branca.
- **Sombreamento:** cel shading de **2 tons**. A parte de baixo ou o lado oposto à luz tem uma sombra suave, lilás ou acinzentada (≈ `#D9D6E6`), às vezes com uma "faixa" de sombra curva marcando a parte de baixo da cabeça.
- **Tingimento pelo ambiente:** o boneco recebe a cor da luz da cena (no motor, automático pelo `clima.js`: tinta da luz × tinta do clima):
  - noite ou espaço → cabeça azulada/lavanda (`#B4B6D3`)
  - cela rosa → cabeça rosada (`#F3DCDF`)
  - pôr do sol → cabeça creme/dourada
  - chuva → cabeça acinzentada e fria
- **Textura leve:** em closes aparece um granulado sutil ("pontinhos" na cabeça careca do preso) e brilho especular suave.
- **Sombra projetada:** o boneco projeta sombra real no chão 3D (forte ao sol, suave em interiores).

### Elementos opcionais recorrentes
| Elemento | Forma |
|---|---|
| Cabelo | Forma chapada marrom (`#56362E` – `#7A4E2E`) ou preta, com contorno; franja lateral em "onda", tufos espetados, coque ou cacheado (ruivo `#C0562A`) |
| Gota de suor | Gota azul-clara (`#8FD3F4`) com contorno, na lateral da testa |
| Óculos escuros | Lentes pretas com reflexo verde e armação fina; ou óculos no topo da cabeça |
| Bochechas | Elipses rosa (`#F2A7B5`) sem contorno, quando feliz ou fofo |
| Chapéus | Formas chapadas sobrepostas: quepe, capacete, boné, chapéu de guarda-florestal |
| Crachá/nome | Retângulo branco no peito com texto ("NEW GUY") e bandeirinha dos EUA |
| Fones | Arco escuro sobre a cabeça + concha lateral |

---

## B. Catálogo de personagens por vídeo

### 01 · Astronautas
| Personagem | Cabelo/Chapéu | Corpo (roupa) | Detalhes | Papel e expressões típicas |
|---|---|---|---|---|
| **Novato ("NEW GUY")** | Cabelo castanho claro espetado | Amarelo-mostarda (`#E0B12A`, sombra `#9F7B25`) | Crachá "NEW GUY", bandeira dos EUA, botões | Protagonista travesso: sorriso convencido, olhos fechados de alívio, gota de suor, olhar de lado sorrateiro |
| **Capitão** | Quepe azul-marinho com emblema dourado | Vermelho (`#C8302C`) | Braços cruzados | Bravo, desconfiado, sobrancelha franzida |
| **Navegadora** | Coque castanho alto + prendedor dourado | Roxo/lilás (`#8E5BD0`) | Distintivo de estrela, sextante de latão | Espanto (olhos enormes, boca em O), depois confiante e convencida |
| **Diretor de voo** | Cabelo preto curto + fone de ouvido | Camisa/jaleco branco com botões | Mão apontando para cima | Neutro e sério → gritando ("Who flushed?") com dentes |
| **Operadores (3)** | Chanel preto; ruivo; preto | Verde, azul, cinza | Atrás dos consoles | Olhos arregalados em coro, reações de plateia |

### 02 · Árvore da 1ª Guerra
| Personagem | Cabelo/Chapéu | Corpo | Detalhes | Papel e expressões |
|---|---|---|---|---|
| **Soldado britânico** | Capacete Brodie verde-oliva (`#6B6A3A`) | Cáqui/oliva (`#B39C4A` – `#8F7B33`) | Bolsos, cinto de cartucheiras com fivelas, alça | Herói esperto: esforço (machado), convencido, pintando com pincel, observador de binóculos (suor → sorriso de lado). Às vezes com a cabeça creme. |
| **Soldados alemães** | Capacete Stahlhelm cinza (`#7C8590`) | Cinza-azulado (`#6F7C8C`) | Cinto, botões | Coro: olhos de lente redonda, preocupados, confusos, de patrulha; carregando escadas e canhões |
| **General prussiano** | Pickelhaube preto (`#302A35`) com ponta e bordas douradas | Túnica cinza-azulada, gola vermelha, botões dourados | **Bigodão preto** de morsa | Vilão bravo: carranca, fumaça de raiva saindo da cabeça, braços erguidos |
| **Oficiais alemães** | Boné de oficial com aba e faixa vermelha | Cinza | — | Figurantes no bunker |
| **Atirador de elite alemão** | Capuz de neve branco cobrindo tudo menos os olhos | Branco | Um olho azul brilhante, rifle | Close extremo, olhar estreito e intenso |
| **"Cabeça falsa"** | Capacete sobre uma bola no bastão | — | Rosto desenhado tosco, sorriso | Isca que leva o tiro |

### 03 · Espinho no volante
| Personagem | Cabelo/Chapéu | Corpo | Detalhes | Papel e expressões |
|---|---|---|---|---|
| **Chefe de trânsito** | Quepe branco de comandante, aba preta, emblema dourado (às vezes com lanterna) | **Colete refletivo** verde-limão (`#C8F03A`, sombra `#99BC13`) com faixas prata | Gravata preta, caneca | Protagonista: sério e determinado → sorriso convencido, calmo ("Give it a month") |
| **Motorista nervoso** | Cabelo castanho com franja lateral | Camisa branca, gravata vermelha | — | Suor, olhos de ponto pequenos, boca ondulada |
| **Motorista de vermelho** | Boné azul-marinho | Vermelho | Cinto de segurança | Mal-humorado |
| **Repórter de TV** | Boné cinza-escuro, fone com microfone | Jaqueta oliva | Microfone | Gritando com dentes ("Are you insane?") |
| **Mulher do jornal** | Chanel castanho | Casaco vermelho | — | Cética, olhar de lado |
| **Motorista conversível** | Castanho, óculos na cabeça | Camisa azul-clara | Airbag | Choque → aliviado → óculos escuros descolado |
| **Motorista de boina marrom** | Boina marrom | Jaqueta marrom | — | Confiante com suor |
| **Senhor idoso** | Boina cinza, cabelo grisalho | Cardigã oliva | Copo de café | Nervoso, olhos arregalados |
| **Idosa** | Coque grisalho | Vestido roxo | Bengala | Atravessando a rua, sorridente |
| **Adolescente** | Castanho bagunçado | Moletom cinza | Celular | Choque com O → determinado, mãos às 10h e 2h |
| **Taxista** | Cabelo escuro | Amarelo | — | Sorriso de dentes |
| **Multidão** | Gorros (amarelo), chapéus, cabelos variados | Cores variadas | Placas "THANK YOU CHIEF" rosas | Plateia comemorando |

### 04 · Dashcam (golpe do seguro)
| Personagem | Cabelo/Chapéu | Corpo | Detalhes | Papel e expressões |
|---|---|---|---|---|
| **Golpista** | Cabelo castanho escuro curto (às vezes óculos escuros na cabeça) | Camiseta amarela (`#E5B714`, sombra `#B38800`) | Segura o pescoço | Vilão cômico: sorriso malandro, dentes cerrados ao frear, dor fingida (olhos ><), surfando no dinheiro, voz fraca falsa na piscina, suor no final |
| **Vítima do SUV** | Castanho | Camiseta verde | — | Gritando, braços abertos |
| **Agente de seguros** | Cabelo preto com franja | Terno azul-marinho, gravata vermelha | Pasta, cheque "PAID" | Profissional; depois desconfiado (sobrancelha erguida) no escritório |
| **Médico** | Grisalho | Jaleco branco | Maca hospitalar | Neutro |
| **Comparsa** | — | — | Caminhonete preta | Só aparece dirigindo |
| **Detetive** | Chapéu de guarda-florestal marrom | Uniforme cinza | Bloco de notas | Sério, interrogando |
| **Rapaz de óculos** | Castanho, óculos redondos | Colete verde | — | Chocado |
| **Motorista calmo (herói)** | Cabelo preto bagunçado | Jaqueta bordô (`#7A2436`) | Café, dashcam | Inexpressivo, pálpebras caídas, nunca grita, sorriso de lado no final |

### 05 · Cela rosa
| Personagem | Cabelo/Chapéu | Corpo | Detalhes | Papel e expressões |
|---|---|---|---|---|
| **Cientista** | Cabelo castanho curto (franja lateral) | Camisa branca + **gravata marrom listrada** (`#8A5A2B`) | Cronômetro, amostra de cor "P-618" | Protagonista: sobrancelha franzida e analítica, inexpressivo, sorriso convencido |
| **Guardas** | Boné de policial azul-marinho com estrela dourada | Uniforme azul-marinho (`#1F2F55`), botões e cinto dourados | Pincel com cabo longo (pintando) | Comendo e rindo, céticos, queda de braço (dentes cerrados, perde) |
| **Preso grandão** | Careca (granulado de barba) | **Regata branca listrada**, cueca azul | Tatuagem de âncora, corpo mais largo que a cabeça | Sorriso ameaçador → olhos vermelhos com veias vermelhas → feliz tricotando, bochechas rosadas → raiva de dentes no final |
| **Preso ruivo** | Cabelo **ruivo cacheado** | Macacão azul de presidiário com número | — | Calmo → inquieto → furioso arrancando o banco |
| **Presos pequenos** | Ruivo, castanho | Azul | — | Entrando na cela |

## Animais de 4 patas (cachorro, gato, cavalo, boi…)
**Animal de 4 patas nunca usa o corpo de gente.** Nada de ficar em pé em 2 patas, nada de braço de palito com mão redonda, e ele não segura objetos. (O urso Wojtek era a exceção, porque a história real dele era andar em pé.)

Pesquisa de anatomia (padrões de raça e tutoriais de desenho):
- **Vista de lado, cabeça em 3/4** voltada para a câmera, para a atuação (olhos e sobrancelhas de E01–E18 continuam valendo).
- **Corpo horizontal** em dois volumes: peito fundo na frente, barriga recolhida atrás. Contorno `#231819` e cel shading de 2 tons, como o resto do molde.
- **4 patas** em tubo grosso com contorno e patinha oval com 2 riscos de dedo. As do lado de lá ficam mais escuras e atrás do corpo. A traseira tem a curva do jarrete. A altura da perna é mais ou menos a altura do peito.
- **Focinho comprido para a frente**, com nariz preto grande na ponta e boca no focinho (a boca muda com a expressão: sorriso, linha, "O" de susto, língua de fora).
- **Orelhas por raça:** `pontuda` (lulu, husky, pastor, york), `caida` (golden), `poodle` (cachos).
- **Rabo na linha da coluna**, com o tipo por raça (`raboT`):
  - `enrolado`: pluma sobre as costas (spitz/lulu, husky);
  - `baixo`: golden, pastor;
  - `pompom`: poodle, ou tosado;
  - `curto`: york.
  O rabo abana rápido quando a expressão é feliz.
- **Lulu (spitz):** corpo quadrado (comprimento ≈ altura da cernelha), orelha pequena em pé, juba em volta do pescoço e rabo de pluma enrolado.
- **Andar** (`walk`): patas em diagonal alternando, com curva V06 e balanço do corpo.
- **Código:** `7-motor/cachorro-4-patas.js` (`drawDog`, ligado por `quad:true` no cartão). Campos: `pelo`/`peloS` (cor do pelo quando `cor` é a roupa), `perna`/`pernaS`, `raboT`, `pelagem:false` (sem os riscos de pelo nas costas) e `cabE` (escala da cabeça, padrão .6).
- Para outro animal (gato, cavalo), use o mesmo esqueleto e mude as proporções: o gato tem focinho curto e rabo fino e longo; o cavalo tem pescoço longo e pernas mais altas que o peito.
- **Cavalo (pronto):** `7-motor/cavalo-4-patas.js` (`drawHorse`, cartão `quad:true, cavalo:true`): de lado, corpo de barril, 4 patas compridas com casco escuro (a traseira com jarrete), pescoço forte inclinado para a frente com coleira de tração, cabeça comprida com focinho e narina, crina e rabo escuros que balançam. Silhueta única (contorno de todas as partes primeiro, preenchimento depois). Galope com `walk` (passo de 0,5 s, V06). Use `s:1.5` para a escala certa ao lado de gente. Ficha: `fichas/melaco-pipa.png`.
