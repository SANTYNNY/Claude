# Edição **grid2**: aula escura com acento amarelo-laranja

> **Paleta do curso (24/12/2026):** onde este documento diz "lima" (`#d3fb3b`, medido na referência), use o amarelo-laranja `#ffb21e` (`../paleta-curso.md`). Só a cor mudou.

Segunda edição do estilo "aula motion". A primeira (fundo azul de marca, cartões, chat) passa a se chamar **grid1** (ver `../edicoes.md`).

**Referência original:** "Esqueça CLAUDE Essa IA Cria Qualquer ESTILO de VÍDEO GRÁTIS" (607 s, 1920×1080, 50 q/s), analisada quadro a quadro. O material está em `referencia/`:
- `folhas-de-contato/`: um quadro a cada 2,5 s (`folha_0..4`) e as folhas de quadros-chave (`qc_0..2`)
- `quadros-chave/`: 35 quadros em resolução cheia (o nome é o segundo do vídeo)
- `tiras-de-transicao/`: 10 q/s nos chicotes e nas entradas (29,8 · 33,2 · 36,6 · 449,8 · 470 · 544,9 s)
- `dados/`: `metricas.json` (o que o comparador usa), `eventos.json` (cortes e mudanças), `transcricao.txt/json` (palavra a palavra)

Como no grid1, a referência é sempre esse vídeo original, nunca uma aula nossa.

---

## 1. O que o vídeo faz, com números

| Medida | Referência | Como foi medido |
|---|---|---|
| Duração | 607 s (548 s de fala + 47 s de tela final com música) | ffprobe |
| Fala | 190 palavras/min, quase sem pausa (só 12 pausas > 0,5 s) | transcrição faster-whisper |
| Cortes secos/chicotes | 47 (≈ 4,6/min) | diferença de histograma + pixel |
| Mudanças grandes | 11,9/min no comparador (6,9/min só as maiores) | 160×90 cinza, limiar .015 |
| Mudanças sutis | 19,2/min, intervalo mediano 1,16 s | limiar .006 |
| Duração mediana de uma mudança | 0,24 s | comparador |
| Intervalo mediano entre mudanças | 1,68 s | comparador |
| Quadros parados | 40 % (63,7 % no limiar estrito) | diferença < .002 |
| Cor média | matiz 169°, saturação 74, brilho 49 (de 255) | HSV médio |
| Volume | −14 LUFS | ebur128 |

Leitura: **menos coisas mudam do que no grid1, mas cada mudança é mais rápida e mais forte** (chicote com borrão). Entre as mudanças a tela respira: o elemento fica parado, só com a deriva lenta da câmera.

### Estrutura da fala (mapa da referência)
| Tempo | Bloco | O que a tela faz |
|---|---|---|
| 0–22 s | Gancho: número absurdo, promessa, "sem usar X" | 3 cartões 9:16 dos vídeos, cartão de curso com preço riscado, tag "SEM USAR (01) CLAUDE (02) CHATGPT" com risco |
| 22–42 s | A ferramenta (o "segredo") | ícones em quadrados escuros entram de lado: (01) NEON × (02) OPUS 5.5 com barras coloridas, "PAU A PAU" em lima itálico |
| 42–69 s | Instalação | gravação de tela + cartão flutuante (Antigravity · GRÁTIS / Neon · POR ENQUANTO) |
| 69–105 s | Escolher o modelo de vídeo | grade de canal ("Ricks Clips") com 8 capas e views, contorno lima no vídeo escolhido |
| 105–190 s | O erro e o conceito (frames) | "540 FRAMES · 30 SEGUNDOS" com grade de miniaturas, caixa "PEDIDO AO NEON · ANTIGRAVITY" digitando o prompt |
| 190–290 s | Biblioteca, skill, movimentos | janelas do app (biblioteca visual, curvas), etiqueta lima "● A BIBLIOTECA VISUAL" sob a janela |
| 290–410 s | Cérebro local, skill global | pasta aberta, prompts digitando, cartões |
| 410–460 s | Fórmula do roteiro | "A FÓRMULA DESSES CANAIS" com 4 caixas tracejadas 1·2·3·4 que viram ícones (! · calendário …), "60 segundos" serifado itálico + barra, "quem fala isso…" |
| 460–520 s | Resultado e custo | cartão 9:16 + onda sonora "A VOZ GERADA", trilha de pílulas (plano de cena – biblioteca – roteiro – cena por cena – storytelling), 3 caixas "VÍDEO 1/2/3" com barra, cartão "MEU PLANO R$ 100", anel 62 % "QUANTO EU USEI" |
| 520–553 s | Plano de ação e oferta | 5 ícones do YouTube com o do meio em anel lima ("um canal só"), carrossel de produto com acento laranja |
| 553–607 s | Fecho | "ASSISTA O PRÓXIMO VÍDEO" (caixa vazia) + avatar redondo com anel lima e "INSCREVA-SE NO CANAL" inclinado |

### Sincronia com a fala
- O plano abre no começo da frase, **0,5 a 1,3 s antes da palavra-chave** (mediana ≈ 1 s).
- O elemento da palavra-chave pousa **na palavra** (±0,3 s): o anel enche no "62 %", o ícone entra no "Neon".
- Ilustração literal, igual ao grid1: cada substantivo forte vira objeto (número → contador/anel; ferramenta → ícone em quadrado; lista → caixas tracejadas numeradas; passo do processo → pílula que acende).

---

## 2. Gramática visual (G2)

### Cores (medidas nos quadros)
| Token | Hex | Uso |
|---|---|---|
| `--g2-fundo-borda` | `#07080a` | cantos (vinheta forte) |
| `--g2-fundo` | `#121617` | fundo geral |
| `--g2-luz` | `#1c2627` | luz radial suave verde-acinzentada no centro, um pouco abaixo do meio |
| `--g2-cartao` | `#1e1f21` → `#151617` | quadrados e cartões (gradiente de cima para baixo, borda 1 px `#ffffff14`, brilho de quina no topo) |
| `--g2-lima` | ~~`#d3fb3b`~~ → `#ffb21e` (paleta do curso) | acento único: etiquetas, pílulas acesas, anéis, barras, contornos, números das caixas |
| `--g2-lima-brilho` | `#c8f03c` com sombra `0 0 18px #c8f03c88` | contorno com brilho (cartão escolhido, anel do avatar) |
| `--g2-texto` | `#f2f2f2` | títulos e números |
| `--g2-texto-2` | `#8a8f91` | rótulos apagados, pílulas apagadas |
| `--g2-tracejado` | `#ffffff40`, traço 6/6 | caixas vazias 1·2·3·4, placeholders |
| `--g2-vermelho` | `#e5484d` | risco, X, "errado" |
| `--g2-azul`, `--g2-laranja` | `#4f7cff`, `#e8643c` | só para comparar duas coisas (barra sob o ícone 01 e 02) |

O fundo nunca é chapado: vinheta + luz radial + leve granulação. Brilho médio 49/255: a aula é escura.

### Tipos de letra
| Papel | Fonte | Exemplo |
|---|---|---|
| Rótulo de seção | monoespaçada, MAIÚSCULAS, 13–15 px, lima, espaçamento .08em | `A FÓRMULA DESSES CANAIS`, `PEDIDO AO NEON · ANTIGRAVITY`, `540 FRAMES · 30 SEGUNDOS` |
| Frase de efeito | serifada itálica grande (tipo Instrument Serif/Playfair), branca ou lima | *60 segundos*, *quem fala isso…*, números 1·2·3·4 nas caixas |
| Interface e números | sem serifa geométrica (tipo Inter/Manrope), 600–700 | `R$ 100`, `62%`, `Claude` sob o ícone |
| Grito | sem serifa itálica preta, MAIÚSCULAS, sobre faixa lima, inclinada −4° | `INSCREVA-SE` / `NO CANAL`, `PAU A PAU` (lima, sem faixa) |

### Peças (G01–G20)
| Código | Peça | Quando usar |
|---|---|---|
| G01 | **Ícone em quadrado escuro** (180 px, raio 36, gradiente, quina brilhante, rótulo embaixo) | ferramenta, app, site citado |
| G02 | **Pílula numerada** `(01)(NEON)`: dois contornos finos | itens de uma comparação ou lista curta |
| G03 | **Tag riscada** `SEM USAR (01) CLAUDE (02) CHATGPT` com risco que corre da esquerda para a direita | "sem precisar de", "esqueça" |
| G04 | **Contador rolando** (dígitos sobem como roleta, V04) | número dito ("200 milhões", "passou de") |
| G05 | **Caixas tracejadas 1·2·3·4** que viram cartões com ícone e legenda | fórmula, passos, lista que vai ser preenchida |
| G06 | **Trilha de pílulas** ligadas por traço; a pílula atual acende em lima | etapas de um processo ("plano de cena – biblioteca – roteiro …") |
| G07 | **Cartão 9:16** com contorno lima e brilho (vídeo/short exemplo) + legenda queimada | exemplo de vídeo, resultado |
| G08 | **Onda sonora** em barras lima sob o cartão | voz, áudio, narração |
| G09 | **Anel de progresso** lima com número no centro e rótulo mono em cima | porcentagem, uso, limite |
| G10 | **Cartão de preço/plano** (`MEU PLANO` + logo pequeno + `R$ 100`) | preço, plano, custo |
| G11 | **Grade de barras** (n de 10 acesas) | quantidade por dia, frequência |
| G12 | **Elipse lima desenhada** à mão em volta de algo (traço que se fecha) | "esse aqui", destaque |
| G13 | **Linha pontilhada** ligando um cartão a cartões menores | "vira", "gera", origem → resultado |
| G14 | **Documento** (`historia.txt`, `# roteiro`) com linhas cinza; X vermelho quando é o errado | arquivo, roteiro, texto |
| G15 | **Caixa de prompt** escura com rótulo mono acima, texto digitando, modelo e botão de enviar | "manda isso pra IA" |
| G16 | **Janela do app** (gravação ou tela desenhada) à esquerda, ~2/3 da largura, com etiqueta lima `● NOME` embaixo | mostrar a ferramenta funcionando |
| G17 | **Grade de canal/capas** (avatar, nome, filtros, 8 capas com views) | canal, vídeos virais |
| G18 | **Frase serifada itálica** sozinha no centro, às vezes com barra fina embaixo | frase de efeito, tempo, pergunta |
| G19 | **Fileira de ícones repetidos**, um no centro com anel lima e pílula | "um só", escolher um entre vários |
| G20 | **Tela final**: caixa vazia `ASSISTA O PRÓXIMO VÍDEO` + avatar redondo com anel lima e faixa `INSCREVA-SE NO CANAL` | fecho |

### Composição
- **Sem apresentador** (as aulas do usuário são só ilustração): o espaço do apresentador vira ilustração. Use:
  - **plano dividido**: janela G16 à esquerda (2/3) e, à direita, um cartão vertical arredondado (raio 18, borda fina) com a ilustração do que é dito (cartão 9:16, ícone grande, anel);
  - **centro**: uma peça só no meio, com muito vazio escuro em volta (é o plano mais comum);
  - **fileira**: 2 a 5 peças iguais, centradas, espaçadas por 1 largura de peça.
- Rótulo mono lima sempre **acima** do grupo, centrado (ou alinhado à esquerda no plano dividido).
- Margem generosa: o grupo ocupa no máximo 60 % da largura. O vazio escuro faz parte do estilo.

---

## 3. Movimento (CV/TR do grid2)

Todo movimento usa as curvas do grid1 (`../3-movimento-transicoes.md`); nada em velocidade constante.

| Código | Movimento | Números medidos | Curva |
|---|---|---|---|
| TR2-01 | **Chicote horizontal com borrão** (troca de plano principal) | ≈ 0,4–0,45 s no total: acelera em 0,2 s até ~8200 px/s (164 px/quadro a 50 q/s), freia em 0,15 s; borrão de movimento horizontal forte (40–80 px) no pico; o novo plano chega da direita | entrada V02, saída V04 |
| TR2-02 | **Corte seco** com chicote de som | entre plano de interface e plano de peça | — |
| EL2-01 | **Entrada pela direita com giro 3D** | desliza 300–600 px, `rotateY` 25°→0 e borrão que some; às vezes passa 3 % e volta | V04 (chegada) / V09 (rebote) |
| EL2-02 | **Pouso** (peça surge no lugar) | escala .92→1, opacidade 0→1, desfoque 8→0 px em 0,3 s | V11 |
| EL2-03 | **Tique** dentro do plano | risco correndo, pílula acendendo, caixa tracejada virando cartão, anel enchendo, dígito rolando | V07 (0,25–0,4 s) |
| CV2-01 | **Reenquadre** quando entra peça nova | panorâmica de ~250 px em 0,4 s para recentrar o grupo | V05 |
| CV2-02 | **Deriva** contínua | ~15 px/s lateral + zoom 1→1,03 lento | balanço de mão |

Ritmo para aula só com áudio: **algo muda a cada ~1,7 s** (tique, entrada ou reenquadre) e **plano novo a cada 4–8 s**, sempre com chicote. Entre uma coisa e outra, a peça fica parada (40 % de quadros parados é o alvo).

---

## 4. Som

| Item | Medida na referência | Regra para o grid2 |
|---|---|---|
| Voz | −17 dB RMS, constante | voz limpa (mesma limpeza do grid1), −14 LUFS no mix |
| Trilha no gancho e na explicação (0–120 s) | bateria + baixo, ~130 BPM sentido em meio-tempo (65), **10 a 13 dB abaixo da voz** | trilha eletrônica leve, só batida e baixo, sem melodia na frente |
| Trilha no miolo (120–300 s) | praticamente **sem trilha** (−40 dB ou menos) | silêncio de trilha nos passos técnicos: só voz e efeitos |
| Trilha na parte final (300–540 s) | volta baixa, ~20 dB abaixo da voz | volta mais baixa |
| Tela final (553–607 s) | só música, alta (−17 dB) | 10–15 s de música sozinha na tela final |
| **Chicote (whoosh)** | 30 dos 47 cortes têm som: começa 0,1 s antes do corte, pico no corte (+0,1 s) a ~11 dB abaixo da voz, cai em 0,4 s | um whoosh em cada TR2-01 |
| Tiques | quase sem som (pops e cliques raros) | no máximo um clique suave em contador/anel |

Diferença do grid1: aqui a trilha some no miolo, e o efeito sonoro principal é o whoosh do chicote, não o impacto.

---

## 4b. No motor

- Ative com `edicao:'grid2'` no roteiro. O módulo é `motor/aula-grid2.js` (carregado antes de `aula.js`; usa os ganchos `AULA_EXT`, `ANX`, `TRX`, `CFG`).
- Fontes: `motor/fontes/InstrumentSerif-*.ttf` (licença OFL).
- Tipos de cena: `g_icones`, `g_frase`, `g_numero`, `g_anel`, `g_caixas`, `g_trilha`, `g_cartao`, `g_compara`, `g_linha`, `g_lista`, `g_tag`, `g_capas`, `g_cartaz`, `g_fim`. As telas do grid1 (youtube, busca...) também valem e ganham rótulo lima. Modelo com um de cada: `videos/aula-demo-grid2/roteiro.js`.
- Transição `chicote` (TR2-01): 0,45 s, curva `bez(.6,0,.2,1)`, desliza W·1,08 com borrão horizontal. Entradas `g2`, `g2mola`, `pouso`, `desce`.
- Câmera que passou no comparador (aula inteira): `batGap 2.1, quadroEsc 1.6, batDur .5, deriva .28, flut 12, escala 1.22, respira 1.6` (telas ficam em escala 1). `respira` é o balanço de mão contínuo aplicado depois do limite de quadro: sem ele, cenas largas (compara, linha do tempo) ficam ~80 % paradas, porque o limite trava a deriva.
- Som: TRI-06 `trilha-grid2` e SFX-12 `whoosh-chicote` (posto sozinho em cada chicote).
- Aula feita: `videos/aula-monetizacao/`.

## 5. Comparar antes de entregar

```bash
python3 cerebro-aula/motor/comparar_aula.py --edicao grid2 videos/<aula>/<aula>.mp4 videos/<aula>/comparativo-referencia.jpg
```
O comparador usa `grid2/referencia/dados/metricas.json` e as faixas do grid2. Uma medida FORA bloqueia a entrega.
