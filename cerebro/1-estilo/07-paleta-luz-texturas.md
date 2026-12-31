# 07. Paleta, iluminação e texturas

## A. Cores fixas dos personagens (tokens)

| Token | Hex | Uso |
|---|---|---|
| `contorno` | `#231819` | Linha de todos os personagens (marrom quase preto) |
| `cabeca` | `#FCFBFE` | Cabeça com luz neutra |
| `cabeca-sombra` | `#D9D6E6` | Sombra de cel shading da cabeça |
| `cabeca-noite` | `#B4B6D3` | Cabeça sob luz noturna ou azul |
| `cabeca-rosa` | `#F3DCDF` | Cabeça sob luz rosa |
| `olho/boca` | `#1A1214` | Pontos dos olhos e traços |
| `lingua` | `#F07A8A` | Interior da boca aberta |
| `suor` | `#8FD3F4` | Gota de suor |
| `bochecha` | `#F2A7B5` | Rubor |
| `cabelo-castanho` | `#56362E` (claro `#8A5A35`) | Cabelos |
| `cabelo-ruivo` | `#C0562A` | Preso ruivo |
| `roupa-amarelo` | `#E5B714` (sombra `#9F7B25`) | Novato, golpista |
| `roupa-vermelho` | `#C8302C` | Capitão |
| `roupa-roxo` | `#8E5BD0` | Navegadora |
| `roupa-verde-limao` | `#C8F03A` (sombra `#99BC13`) | Colete refletivo |
| `roupa-caqui` | `#B39C4A` (sombra `#8F7B33`) | Soldado britânico |
| `roupa-cinza-azul` | `#6F7C8C` | Soldado alemão |
| `roupa-marinho` | `#1F2F55` | Guardas |
| `roupa-bordo` | `#7A2436` | Motorista calmo |
| `gravata-marrom` | `#8A5A2B` | Cientista |
| `capacete-pickel` | `#302A35` + dourado `#D9A931` | General |
| `roupa-azul-1914` | `#3F4E7E` (sombra `#2A3558`) + quepe/calça vermelho `#C8302C` | Soldado francês de 1914 (acrescentado para "Táxis do Marne") |
| `roupa-preta` | `#2A2630` (sombra `#17141B`) | Ministro de cartola (acrescentado) |
| `bone-chofer` | `#1A1A20` com aba brilhante | Taxista de 1914 (acrescentado) |
| `taxi-1914` | vermelho `#9E2A23` + preto `#16151A` + latão `#B08D3C` | Táxi Renault de 1914 (acrescentado) |

## B. Paletas de ambiente (medidas: k-means ponderado pela duração dos planos)

| Vídeo | Cores dominantes (% do tempo de tela) | Caráter |
|---|---|---|
| 01 Astronautas | `#04031B` 46% · `#232539` 22% · `#505E85` 9% · `#E4EAEC` 7% · `#3F3E52` 6% · `#8B9FB6` 5% · `#EC8E2F` 3% · `#783B21` 2% | Escuro (brilho médio 63/255), azul-marinho com acentos laranja e branco |
| 02 Árvore | `#1E101D` 19% · `#EBE3DD` 19% · `#4C3537` 18% · `#A6ADCE` 16% · `#776060` 13% · `#C18F6D` 7% · `#737EA8` 6% · `#1953CF` 3% | Terroso + céu lavanda; alterna dia dourado e noite azul |
| 03 Espinho | `#403848` 21% · `#1B192A` 18% · `#776169` 16% · `#8E8788` 12% · `#E8E2DD` 11% · `#BDB29A` 9% · `#8A9DCB` 9% · `#25A881` 4% | Urbano neutro, acentos verde-azulado, amarelo táxi e vermelho |
| 04 Dashcam | `#131121` 21% · `#293342` 20% · `#9BADBF` 15% · `#6A799B` 14% · `#D7E3E8` 11% · `#76624E` 11% · `#238CCE` 6% · `#EA0C19` 2% | Azul de céu e asfalto, vermelho do carro como acento |
| 05 Cela rosa | `#394F66` 20% · `#6F808C` 19% · `#A4AEBB` 18% · `#D9508E` 15% · `#E7E4E7` 11% · `#F09AB7` 9% · `#201B2F` 8% | Azul-acinzentado da prisão × rosa, contraste temático |

**Padrão geral:** cenário com base **fria ou neutra** (azuis, cinzas, marrons) + **1 cor de acento saturada** ligada ao tema (laranja da nave, vermelho do carro, rosa da cela, amarelo do táxi, verde do dinheiro). Os personagens brancos se destacam sobre qualquer fundo.

## C. Paletas por "clima" (para reaproveitar)

| Clima | Céu/fundo | Luz principal | Sombra | Acento | Quando usar |
|---|---|---|---|---|---|
| **Dia ensolarado** | `#0E7EE7` → `#8FC6F5`, nuvens brancas | Sol branco-quente, sombras nítidas | Azul-claro `#8A9DCB` | Saturados | Exposição, ação |
| **Pôr do sol** | Lavanda `#A6ADCE` + dourado `#F2C27A` | Dourado baixo, contraluz | Marrom-roxo `#4C3537` | Laranja | Revelação, tom épico |
| **Entardecer** | Roxo `#7364E6` → rosa `#E79AC9` | Faróis e laranja | Azul-escuro `#1B192A` | Vermelho | Transição, ameaça |
| **Noite** | Azul-marinho `#141B3A` | Lâmpadas quentes pontuais (`#FFC86A`) | Azul profundo | Amarelo das janelas | Ação secreta |
| **Espaço** | `#000016` + estrelas | Sol forte com halo, ou luz de painel | Preto-azulado | Laranja e ciano | Ficção científica |
| **Chuva** | Cinza-azulado `#1C313C` | Difusa e fria | Verde-escuro | Vermelho das lanternas traseiras | Tom sério ou melancólico |
| **Interior rosa** | Rosa `#EC6DA4` | Difusa rosa + feixe da janela | Rosa-escuro `#D9508E` | Vermelho (raiva) | Tema da cela |
| **Interior institucional** | Azul-acinzentado `#6F808C` | Feixes de janela fortes, fluorescente | `#394F66` | Amarelo do piso | Prisão e escritório |

## D. Iluminação

1. **Luz global realista no 3D** (sol direcional + céu), com **sombras projetadas** nítidas, inclusive dos personagens 2D.
2. **Bloom forte** em fontes de luz: Sol, lâmpadas, telas, faróis, chamas do motor.
3. **Luz volumétrica** (feixes de poeira) em janelas: prisão, trincheira.
4. **Luz de recorte (rim) e contraluz** frequentes: horizonte claro atrás dos personagens.
5. **Iluminação motivada pela história:** cada mudança de tempo troca a luz da cena inteira (dia → noite com fusão).
6. **Personagem tingido pela luz:** a cabeça branca assume a cor dominante da luz (ver seção A).
7. **Exposição:** escuro no espaço (brilho médio 63/255), claro na prisão rosa (135/255); saturação média de 84 a 135.

## E. Texturas

| Superfície | Tratamento |
|---|---|
| Personagens | Chapados com cel shading de 2 tons; granulado sutil em closes; contorno com leve irregularidade de pincel |
| Madeira (árvore, tábuas) | Fibras esculpidas exageradas, estilo "entalhado", tons bege/marrom com sombras profundas |
| Tijolo/concreto | Blocos bem definidos, rejunte marcado, pouca sujeira |
| Lama | Superfície ondulada, poças reflexivas, tons laranja e marrom |
| Metal | Reflexo especular forte, cromado (espinho), pintura brilhante (carros) |
| Céu | Nuvens pintadas (vídeo 02) ou volumes 3D fofos (vídeo 05) |
| Tecido (sacos de areia, assentos) | Textura de trama visível, macia |
| Vidro | Transparente com reflexos fortes e sujeira leve; gotas de chuva |
| Asfalto | Cinza granulado com faixas brancas e amarelas nítidas |

## Acabamento no motor (técnicas aprovadas, vídeo Táxis do Marne)
- **Brilho (bloom) só nas luzes quentes:** cópia reduzida (1/6) do quadro, limiar 170 só onde vermelho > azul (faróis, lampiões, janelas acesas). Duas camadas de desfoque (0,55 vh e 2,2 vh) somadas em modo *screen*. Nunca acende cabeças brancas nem papel.
- **Granulação:** sobreposição em *overlay* a 5,5%, nova a cada quadro.
- **Feixes volumétricos:** cone aditivo com textura de degradê para lampião e janela (FX de luz). De dia é quente e com opacidade 0,16. À noite é frio e com 0,07.
- **Céu pintado:** nuvens fbm em faixas, iluminadas por cima (dia) ou por baixo (alvorada), com borda macia de 0,24. À noite, estrelas.
- **Texturas com relevo (bump):** pedra 0,06, tábua 0,035, cascalho e terra 0,04, grama 0,03, fachada 0,02. As texturas de 1024 px são: tábua com fibras e nós, lama com rachaduras e poças, sacos de areia trançados.
- **Sombras nítidas:** PCF (não Soft), mapa de 4096 na luz principal e de 2048 no sol da janela.
- **Janela 3D:** interiores com janela mostram um exterior 3D real (rua, fachadas, carros) atrás do vidro, nunca uma imagem chapada.
- **Hospedagem:** um interior de veículo é colocado dentro do cenário exterior em que o veículo está (estrada, Invalides, rua), alinhado ao carro-âncora.

## Acabamento no motor (acréscimos aprovados, vídeo O Exército Fantasma)
- **Gradação de cor:** filtro `saturate(1.2) contrast(1.06)` no canvas 3D (constante `GRADE`), somado ao borrão de movimento das transições (`GRADE + ' url(#mb)'`). O bloom é lido do canvas antes do filtro, então não estoura. Serve para chegar à saturação dos originais (média 0,383) sem pintar os personagens fora dos tokens.
- **Paleta de dia viva:** céu `dia`, pasto verde-amarelado com relevo 0,03, estrada de terra clara, poças de metal 0,6 que refletem o céu. Os verdes-oliva dos uniformes (`#5C6B3A`, `#4A5530`) se destacam do pasto porque o pasto é mais amarelo e mais claro.
- **Noite legível:** hemisférica `#7f90d8` a 0,6–0,85 e lua `#b4c2ff` a 0,9–1,3. A margem de lama fica dessaturada (`#5c5e52`), para que o filtro de saturação não a deixe avermelhada.
- **Objetos de borracha (inflável):** esferas achatadas e "gomos" com rugosidade 0,45 e brilho especular suave. Para encher ou murchar, use a escala Y do grupo `corpo`: murchar com V08 e rebote V09, encher com V11.

## Acabamento (acréscimo, vídeo O Urso que Virou Soldado)
- **Cenas de areia e céu claro estouram o brilho.** Areia, céu e lona clara juntos deram brilho 0,670 (máximo dos originais: 0,554), e o comparador bloqueou a entrega. A correção foi feita na montagem, com `eq=gamma=0.58:contrast=1.06:saturation=0.94` no ffmpeg, e o brilho caiu para 0,521. Em projetos com muito deserto, praia ou neve, comece com areia mais escura (`#c9a46a`) ou exposição menor, para não precisar corrigir depois.

### Nota do vídeo "O Homem que Comeu um Avião"
- Cenários claros (hangar de dia, consultório de azulejo) saem com brilho alto (0,60). A correção final no ffmpeg foi `eq=gamma=0.76:contrast=1.0:saturation=1.04`, que deu brilho 0,534, contraste 0,286 e saturação 0,438, todos dentro da faixa dos originais.
- **Placas de texto (`textPlane`):** use `W:1024` e um `fs` que caiba (cerca de 1300 ÷ número de letras). Com `fs` grande, o texto é cortado dos dois lados.
- **Cartão do personagem dentro de um móvel 3D** (por exemplo, atrás da toalha da mesa) fica com metade do rosto escura. Ponha o personagem sempre atrás do móvel, nunca dentro dele.

### Nota do vídeo "O Soldado que Não Sabia"
- A selva tropical (muito verde) mediu saturação 0,617, FORA. A correção no ffmpeg foi `eq=gamma=0.92:contrast=1.0:saturation=0.70`, que deu saturação 0,422 e brilho 0,509.
- **Fusões não contam como corte** no detector de `comparar_referencia.py` (limiar de cena 0,3). Com 8 fusões, o vídeo mediu 18 cortes/min, mesmo tendo 27 de verdade. Use corte seco como padrão, como nos originais, e reserve a fusão para 1 ou 2 viradas de tempo ou de lugar.
- **Close (C07):** deixe a câmera a cerca de 2,4 m do cartão. Com 1,6 m, a cabeça é cortada.

## F. Realce de imagem na GPU (referências 06–10)
O arquivo canônico é `7-motor/realce.js`; copie-o para `videos/<projeto>/src/`. No `montar.py`, entra depois de `motor.js`, e `R.render(S,cam);posFx();` vira `realceRender();` (veja `7-motor/LEIAME.md`). Ele substitui o brilho antigo feito na CPU e a constante `GRADE`, que fica vazia (`''`).

- **Máscara dos personagens:** o material do cartão escreve alfa 0, então os personagens:
  - nunca brilham;
  - nunca desfocam;
  - recebem só 25% da gradação.
  Assim continuam chapados nos tokens.
- **Brilho (bloom) em dois tamanhos** (1/4 e 1/8 da tela), nas luzes saturadas. O branco do céu e das nuvens quase não brilha, para não ficar leitoso.
- **Sol:**
  - sprite no céu na direção da luz principal (criado sozinho em cenário aberto de dia ou na alvorada);
  - raios radiais que as folhas e os personagens recortam;
  - halo e 3 reflexos de lente;
  - força `sol` por clima.
- **Desfoque de profundidade:** o foco padrão é o ponto olhado pela câmera.
  - Primeiro plano (menos de 1 m): borra muito (C17).
  - Fundo distante: borra pouco (`dofB` 0,25). Em closes, aumente com `ab` 1,6–1,8.
- **Gradação só no fundo:** saturação 1,2–1,3, vibração 0,3–0,45, contraste 1,05–1,09, sombra fria e luz quente (tons separados), vinheta 0,3–0,42.
- **Reflexos:** mapa de ambiente feito do céu de cada clima, com intensidade baixa (`refl` 0,08–0,15). Valores altos deixam o fundo leitoso.
- **Céus novos:**
  - alvorada/pôr do sol: roxo, rosa, laranja, dourado;
  - noite: azul-marinho e roxo com estrelas;
  - dia: fica o céu original com nuvens, que já é vivo.
- **FXAA:** substitui o antisserrilhado que se perde ao renderizar em alvo.
- **Parâmetros por clima:** tabela `RLC_LUZ` em `realce.js`. Um cenário pode sobrescrever com `realce:{...}` no objeto que `mkEnv` devolve.

Luz das referências 06–10 para montar nos cenários novos:
- **Noite fria com pontos quentes:** janelas e lampiões emissivos laranja sobre um fundo azul-roxo. O brilho faz o resto.
- **Chão que reflete:** rugosidade 0,15–0,3 e metal 0,1–0,2 em asfalto molhado ou piso encerado.
- **Luz por uma abertura:** feixe de luar pela janela (`feixe`) ou listras de persiana (spot com textura de listras).
- **Contraluz:** câmera do lado oposto ao sol, sol baixo atrás do personagem.
- **Cenário cheio:** prateleiras, cartazes, fios e plantas pequenas. Nenhuma parede vazia.

## G. Fundo realista (referências 11–13)
Medidas e quadros em `5-referencias/decupagem/11-13-novas-referencias.md`. O código fica em `7-motor/fundo-realista.js`: a função `fundoRealista({...})` é chamada no fim do arquivo da cena. O `novo_projeto.py` já copia o arquivo e o inclui no `montar.py`.

O personagem não muda: continua 2D chapado, com contorno #231819. **Só o fundo fica mais realista.**

| Elemento | O que os originais fazem | Opção | Valor |
|---|---|---|---|
| Céu | Nuvens grandes, de borda definida, cobrindo metade do céu; topo branco-quente, base cinza-azulada | `ceu:true` | `esc .5`, `cob .5`, `borda .1`, luz `#FFF6EA`, sombra `#6874AE` |
| Sol | Baixo e quente (fim de tarde), sombras longas, lado escuro azulado | `sol:true` | altura × .38, cor `#ffe0b4`, força × 1,3, ambiente × .62, exposição × .74 |
| Gradação do fundo | Mais cor e contraste quente/frio, bloom contido | `grade:true` | dia: sat 1,40, vib .48, cont 1,16, bloom .22 (lim .93) |
| Chão | Relevo: lama, neve, areia, sulcos. Nunca uma placa lisa | `relevo:{env:{amp, trilhaZ}}` | neve/lama .3–.4; campo .1–.15 |
| Vegetação | Copa irregular e facetada | `pinheiros:{envs, cor}` | — |
| Distância | Montanhas ou ilhas em camadas, clareando na névoa | `montanhas:{env:z}` | z −45 a −80 |
| Água no chão | Poças que refletem o céu | `pocas:{env:[[x,z,r,y]]}` | 4–6 poças perto da câmera |
| Material do chão | Textura pintada (ondas de vento, manchas, brilho), trilha batida com sulcos e pegadas, pedras e galhos saindo do chão | `chao:{env:{tipo:'neve'\|'lama', trilhaZ, largura, y, x, z}}` | lama: rugosidade .62, reflexo .35; neve: base `#e2e9f5` |

**Metas medidas nos originais 11–13** (média dos quadros):
- brilho 0,47–0,48;
- saturação 0,38–0,50;
- contraste 0,18–0,26;
- vermelho menos azul de 0 a +0,08 (puxado para o quente).

Confira com `comparar_referencia.py`, que já inclui 11–13.

**Ângulo:** 1 em cada 3 planos com lente aberta baixa (C16/C27, `fov` 80–85, câmera a 0,5 m) mostra o céu e o chão juntos. É o que mais vende o "realismo" do fundo.

**Antes e depois:** `testes/fundo-realista/antes-depois.jpg` (Trégua e Togo).

## H. Realismo de foto no fundo: texturas reais e chão espelhado
Pedido do usuário depois da prévia da referência 11: o cenário com cara de vida real, com textura de verdade, brilho, sombra e chão espelhado. O personagem **não muda**: continua 2D chapado, com contorno #231819. Textura de foto só vai nos objetos 3D do cenário.

- **Texturas fotografadas CC0** (Poly Haven, domínio público):
  - ficam em `7-motor/texturas-reais/` (lama, barranco, tábuas, casca, estopa, neve, pedra e asfalto);
  - cada uma tem cor, normal e rugosidade, então a luz do sol "pega" no relevo da textura;
  - `ferramentas/embutir_texturas.py` embute só as escolhidas no projeto (`src/texturas-reais.js`).
- **`7-motor/realismo-foto.js`:**
  - `texReal(nome, repX, repY, {relevo, cor, reflexo})`: material PBR com a textura real. Use cerca de 1 repetição a cada 2–5 m.
  - `espelho({niveis:[{y, z:[..]}]})`: reflexo planar de verdade. Uma câmera espelhada renderiza a cena a cada quadro, em meia resolução, e o chão molhado mostra o céu, os personagens e as luzes refletidos. O nível que reflete é o que a câmera está olhando, ou `cam.esp` no plano.
  - `molhar(material, {y, k, lim, esc, umido, escurece})`: poças espelhadas espalhadas por uma máscara no mundo. O resto do chão fica úmido, mais escuro e com brilho fraco. A água tem rugosidade .04 e normal lisa.
  - `trocar(grupo, regra)`: troca os materiais de um cenário pronto.
- **Valores que funcionaram** (prévia da referência 11):
  - lama: `relevo` 1,4, k .75 de dia e .85 à noite, `lim` .6, `esc` .07, `umido` .2;
  - piso de tábuas: k .5–.7, `lim` .55;
  - exposição × 1,3–1,45, porque as texturas de foto são mais escuras que as pintadas;
  - sombra PCF suave.
- **À noite** o chão molhado reflete lampiões e clarões: é o que mais vende o "real".
- **Custo:** o reflexo planar renderiza a cena duas vezes. Conte cerca de 1,5× o tempo de render.

**Prévia:** `testes/edicao-ref11/comparacao-realista.mp4`.

### Luz de cinema: `luzCinema({...})` em `realismo-foto.js`
Pedido do usuário: melhorar a iluminação, as sombras, o contraste, as partes mais escuras, o foco e o desfoque.

| Elemento | O que faz | Valor da prévia |
|---|---|---|
| Oclusão de ambiente (no `realce.js`, pela profundidade) | Cantos, base das paredes, pés dos personagens e frestas ficam mais escuros (sombra de contato). Some com a distância, então o céu não pega | `ao` .65, `aoR` .6 m |
| Chão da frente escuro | Escurece a base do quadro, como nas referências | `piso` .32 |
| Sombras do sol | Mapa de 4096, enquadrado em ±12 m (nítidas perto), borda suave `raio` 3, sol × 1,2 | `sombra:{tam:12,res:4096,raio:3}` |
| Luz ambiente | Céu e chão × .7: mais contraste entre luz e sombra | — |
| Preenchimento frio | Luz azulada fraca, do lado oposto ao sol: as sombras ficam azuladas, nunca pretas | `#6f86c8`, .28 de dia e .18 à noite |
| Foco | Desfoque do fundo .6 (antes .25), contraste ≥ 1,2, vinheta ≥ .42. `foco` no plano quando o objeto está perto da lente | `desfoque` .6 |
| Ambiente | Névoa baixa no horizonte e poeira no ar que pega a luz | `nevoa:{y,z,op:.28}`, `poeira:true` |
| Noite de tempestade | Céu cinza-azulado com lua e nuvens, névoa `#2e3646`. Não usar roxo nas cenas sérias | referência 11 · 12–22 s |

Correção: a janela de curva `u0`/`u1` (corte no movimento) agora também vale na câmera do `realce.js`, que substitui a do motor. Antes ela era ignorada nos projetos com realce.

## I. Clima e hora do dia: `clima.js` (todo projeto)
**Regra:** escolha a hora e o tempo pela história, plano a plano: dia de sol, entardecer, noite, nublado, chuva, tempestade, neve ou neblina. Um fato triste pede nublado ou chuva; um mistério pede noite ou neblina; o fecho feliz pede sol. Os personagens ficam no mesmo tom do ambiente.
- **Uso:** no fim da cena, depois de `fundoRealista` e `luzCinema`: `clima({bairro:'sol', coberto:'nublado', tribunal:'interior'})`. Um plano troca com o campo `clima:'chuva'` em `roteiro.py`.
- **O que cada tipo muda de uma vez:** hora (luz do motor), força e cor do sol, céu, névoa, exposição, gradação (saturação, contraste, sombra fria e luz quente), raios de sol, maciez da sombra, tinta dos personagens e partículas.

| Tipo | Céu | Luz | Gradação | Extras |
|---|---|---|---|---|
| `sol` | o do cenário (azul vivo com nuvens) | sol forte e quente, sombra dura | a do cenário | raios e reflexo de lente |
| `nublado` | nuvens grandes cinza-claro | sol a 38%, luz do céu mais forte, sombra macia | menos saturada, contraste baixo | sem raios |
| `chuva` | cinza-chumbo baixo | sol a 22%, frio | dessaturada, sombras azuladas | chuva em riscos inclinados presa à câmera, respingos no chão, reflexo forte no chão |
| `tempestade` | cinza-escuro | quase sem sol | mais contraste | chuva forte e relâmpagos |
| `neve` | nublado claro | difusa e fria | clara e pouco saturada | flocos que caem balançando |
| `neblina` | nublado | difusa | baixa saturação | névoa a 22% da distância |
| `entardecer` | dourado (azul em cima, pêssego e ouro no horizonte) | sol baixo laranja | luz quente | personagens creme-dourados |
| `noite` | azul-marinho com estrelas | lua fria; o cenário precisa de pontos de luz quente (janelas, lampiões) | saturação contida | personagens lavanda |
| `noiteChuva` | chumbo escuro | lua fraca | fria | chuva e reflexos das luzes no chão |
| `interior` | — | a do cenário | — | personagens creme |

- **Cuidado:** chão espelhado reflete o céu. No entardecer, uma calda escura e lisa fica laranja como lava; prefira `nublado` nesses planos (vídeo do melaço).
- **Fogo e fumaça** (FX51–FX53): `fogo(par,x,y,z,esc)` faz chamas em camadas (núcleo amarelo-claro, laranja, borda vermelha) com luz que tremula, brasas que sobem e fumaça escura por cima; `fumaca(par,x,y,z,esc,cor)` faz fumaça que sobe, abre e some. **Toda história com incêndio, fogueira, lareira, vela, explosão, chaminé, motor ou trem leva esses efeitos.**

### Filtro do cenário (realce.js, refino do melaço)
- **Clareza** (`clar` .3): contraste local que realça o relevo das texturas do fundo, menos onde já está desfocado.
- **Gama** (`gama` 1,06): clareia os meios-tons do fundo, na direção do brilho médio dos originais (0,455).
- Personagens: sem FXAA, com nitidez (`nitP`) e 40% da gradação (`tomP`).

## J. Estilo cinema (direção de arte do usuário, APROVADO no style frame)
**Regra aprovada:** o acabamento cinema (sombra suave em degradê, rim e traço dourados do lado da luz, brancos no tom do ambiente, vinheta, bloom só nas fontes de luz, sem granulação, câmera mais longe) é o **padrão de todo vídeo**: `estiloCinema({recuo:1.3})` no fim da cena, depois de `clima()`. **A hora e o tempo continuam vindo da história** (dia, entardecer, noite, nublado, chuva…, seção I). O clima `cinema` (noite índigo com luz prática dourada) é a versão noturna: use quando a história se passa à noite ou pede mistério.

Cartoon 2D com luz cinematográfica: **ambiente frio (índigo e roxo), foco quente (amarelo-dourado)**. Ligado com `clima({cenario:'cinema'})` ou `clima:'cinema'` no plano (`clima.js`).
- **Luz prática visível no centro da ação:** `luzPratica(par,x,y,z,{forca,alcance,halo})` (núcleo quase branco, halo dourado, falloff suave, mancha de luz no piso, leve oscilação) e `lampiaoCine(par,x,z)` (poste fino com lanterna, só aparece nesse clima).
- **Luz secundária magenta/roxa** pela lateral (segue a câmera). Luz do céu índigo, chão roxo-escuro.
- **Personagens:** sombra própria suave em degradê (sem corte duro), lado da luz quente, oposto frio; brancos lavanda longe da luz e creme-dourado perto dela; **rim light e traço dourados** do lado da luz (`sombraSuave`, `sombraSuaveCab`, `rimLuz`). O lado da luz é calculado por personagem, pela luz prática mais próxima.
- **Gradação:** pretos azulados, sombras índigo, luz quente, vinheta forte (.68), bloom só na fonte de luz (limiar .88), piso da frente escurecido; **sem granulação**.
- Style frame: `videos/melaco/style-frame.jpg`.

## K. Ambiente claro e quente (direção de arte do usuário, aprovada no style frame `videos/estudo-vida/style-frame-quente.jpg`)
Para interiores acolhedores (casa, oficina, escritório, loja): `clima:'quente'` no plano e uma `luzCone(...)` sobre o personagem (`vida.js`, FX60).
- **Luz:** vem de cima, quente, de uma fonte visível (luminária). O cone translúcido cai sobre o personagem e escurece aos poucos nas bordas, com poeira fina flutuando dentro dele. A exposição é média e tudo fica legível.
- **Sombra:** sombra própria suave e de baixo contraste, nas bordas de baixo e dos lados. Os brancos sombreiam em rosa-lavanda bem claro (`CINE.palQ`). A sombra projetada quase some: só uma mancha suave no ponto de contato (`sombraMole`).
- **Gradação:**
  - paleta quente e levemente retrô (verde-oliva, madeira, creme, marrom);
  - cor forte só no personagem;
  - vinheta suave;
  - brilho só nas fontes de luz, sem bloom no quadro todo.
- **Composição:** três planos (objeto na frente, personagem no meio, parede decorada no fundo, desfocada). Use leve holandesa (`roll` de 3 a 5°) e aproximação lenta da câmera (C02, V04).
- **Traço:** sem contorno dourado do lado da luz (vale para todos os climas).

## L. As 25 técnicas de cenário (`7-motor/cenario-tecnicas.js`)
Pedido do usuário: aplicar só no cenário, sem mexer nos personagens. O módulo entra no `montar.py` depois do arquivo da cena e liga tudo sozinho. O `novo_projeto.py` já copia e liga.

Para comparar, ponha `window.TEC_OFF=[n,...]` antes de carregar a página. A comparação sem/com de cada técnica fica em `videos/melaco/tecnicas/`.

**Técnicas que mudam a imagem (1–18)**

| Nº | Técnica | Como está no motor |
|---|---|---|
| 1 | Ruído procedural | fBm 3D na posição do mundo: manchas e desgaste sem repetir; sujeira na base das paredes |
| 2 | Normal maps | gerados da textura de cor (Sobel) nas superfícies com textura que não tinham relevo |
| 3 | Bump mapping | ruído fino nas superfícies lisas e grandes (não em metal nem em peça pequena) |
| 4 | Variação de rugosidade | ruído na rugosidade (partes gastas brilham) e mais brilho úmido perto do chão |
| 5 | Céu HDRI | o reflexo vem de um cubo HDR capturado do próprio ambiente (sem personagens), não de um céu genérico |
| 6 | Luzes práticas | lampiões a gás acesos: vidro que brilha e luz quente de verdade |
| 7 | Sombras suaves | PCF com raio 5,5 e viés contra listras |
| 8 | Oclusão de ambiente | manchas de contato sob os objetos (mistura multiplicativa), somadas ao AO de tela do `realce.js` |
| 9 | Reflexo planar | o `espelho()` do `realismo-foto.js` (chão molhado, calda) |
| 10 | Refração | nas poças, o chão aparece torto pelas ondinhas; o vidro da jarra tem transmissão de verdade |
| 11 | Subsurface scattering | contraluz âmbar atravessando o melaço, os fios e a espuma |
| 12 | Partículas | poeira dourada no sol e vapor frio sobre a calda |
| 13 | Luz volumétrica | feixes de sol em 3D (mistura aditiva) entre o trilho elevado e pelas janelas do tribunal, além dos raios de tela |
| 14 | Espalhamento por instâncias | mato nas juntas, pedrinhas, palha, papel; lascas e espuma sobre a calda (milhares de peças, uma chamada cada) |
| 15 | Profundidade de campo | desfoque do `realce.js` |
| 16 | Motion blur | reprojeção pela profundidade com a matriz do quadro anterior; zera no corte; os personagens ficam nítidos |
| 17 | Bloom | brilho do `realce.js` |
| 18 | Gradação de cor | gradação do `realce.js`, forte no fundo |

**Otimizações (19–25): a imagem não muda, o render fica mais leve**

| Nº | Técnica | Como está no motor |
|---|---|---|
| 19 | Frustum culling | esfera de contorno certa, com folga no que ondula |
| 20 | Agrupamento de draw calls | peças paradas com o mesmo material viram uma malha só. O que o roteiro mexe (CT) fica fora, e o grupo se desfaz sozinho se alguma peça se mexer |
| 21 | LOD | cilindros, esferas e cones trocam para menos lados quando estão longe |
| 22 | Luz pré-calculada | os lampiões viram um mapa de luz no chão e nas paredes, e as luzes reais saem |
| 23 | Reaproveitamento de objetos | os passes de pós não criam vetores novos por quadro |
| 24 | Quantização de malha | normais em 8 bits e UVs em 16 bits |
| 25 | Tree shaking | `ferramentas/tree_shaking.py`: tira as texturas e as partes do three.js que a cena não usa, e embute o three no arquivo |

Os números de cada otimização estão em `videos/melaco/tecnicas/medidas.md`.

**Cuidado:** textura com transparência feita em canvas sai vazia no render. Os efeitos novos usam mistura aditiva (feixes, partículas) ou multiplicativa (oclusão).
