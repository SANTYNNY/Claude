# Análise: criativo "motion designer 2D" (kinetic typography)

Referência enviada: `motiondesigners2d_pindown.io_1797436445.mp4`.
Este é um **estilo novo e separado** do cartoon 2D em cenário 3D. É o estilo de **criativo de anúncio / reels de motion design**: tipografia cinética palavra por palavra, objetos 3D realistas, emojis, UI de celular e transições rápidas.

| Item | Valor |
|---|---|
| Duração | 17,87 s |
| Formato | 720×1280 (9:16), 25 qps, 445 quadros |
| Planos | 12 (média de **1,5 s por plano**) |
| Palavras na tela | ~50 (≈ 2,8 palavras/s, sincronizadas com a narração) |
| Áudio | narração masculina (inglês) + música de batida ~112 BPM + efeitos (whoosh, glitch, pop, clique) |
| Material | `folhas-de-contato/` (1 quadro a cada 3), `quadros-chave/`, `transicoes/` (quadro a quadro nas trocas), `dados/metricas_por_quadro.csv` (brilho, diferença, zoom, rotação, deslocamento de **todos** os 445 quadros), `dados/espectrograma.jpg` |

---

## 1. A fórmula em 8 regras

1. **Uma ideia por plano, ~1,5 s cada.** O texto conta a história; a imagem só ilustra a palavra-chave.
2. **Alternância claro/escuro a cada plano**: creme → preto → preto → creme → preto → creme → creme → creme → preto → creme → creme → preto. O contraste é o "corte".
3. **Texto palavra por palavra**, cada palavra entra com **desfoque → nítido + fade + leve escala** em 5–6 quadros, no tempo exato em que é falada.
4. **Duas camadas de texto**: palavras de ligação pequenas e normais (preto/branco) + **palavra-chave grande, negrito, vermelha**, encostada embaixo (entrelinha negativa, quase sobrepondo).
5. **Câmera nunca parada**: todo plano abre com um **zoom-in que já sai rápido e freia em cauda longa** (exponencial) e muitas vezes acelera de novo no fim para "jogar" no corte.
6. **Um objeto-herói por plano**, centralizado: objeto 3D realista (lâmpada, maleta, teclado), emoji 3D, personagem halftone ou tela de app.
7. **Fundo nunca vazio**: grade pontilhada, fita cinza curva, emojis desfocados atrás (profundidade de campo), vinheta/brilho no preto.
8. **Cada transição tem um efeito sonoro** e a música não para.

---

## 2. Decupagem plano a plano (tempos medidos)

Códigos de transição (MC-T..) e de elemento (MC-E..) estão nas seções 5 e 6. Curvas V.. são as de `3-movimento/09-curvas-de-movimento.md`.

| # | Tempo | Fundo | Elemento-herói | Texto (palavra → entrada em s) | Câmera / movimento | Saída |
|---|---|---|---|---|---|---|
| 1 | 0,00–1,44 | Creme `#FAF5EC` + grade pontilhada + código de barras + rodapé "HD" | **Lâmpada 3D realista** (MC-E01) cortada na borda esquerda, gira e deriva para a esquerda; **borboleta azul** (MC-E02) voa da direita e pousa no texto | You've 0,12 · got 0,24 · the 0,48 · **ideas** 0,72 · and 0,84 · **content** 1,20 (maior) | Zoom-in ×1,67 no plano: +12,6% no 1º quadro, cai exponencial (V10) até 0,1%/q; acelera nos últimos 3 quadros (V08) | MC-T01 piscada/strobe |
| — | 1,44–1,68 | cinza escurecido ↔ preto ↔ creme | mesmo quadro piscando 6 vezes | — | — | (glitch sonoro) |
| 2 | 1,72–3,20 | Preto com vinheta, brilho branco atrás | **Executivo halftone** (MC-E03): terno de retícula de pontos, braços cruzados, **cabeça = círculo branco liso** onde o texto vira o "rosto" | But 1,68 · your 1,92 · **growth?** 2,16 (vermelho, dentro da cabeça) · **still** 2,48 · **stuck** 2,68 (branco, enorme, embaixo, com brilho) | Zoom-in ×1,53, V10 (5,9% → 0) | Corte seco |
| 3 | 3,20–4,84 | Preto puro | só texto com **brilho vermelho (glow)** | Because 3,24 · **content** 3,36 · (apaga 4,0) · without 4,20 · an 4,28 · **audience** 4,32 | Quase parado (×1,02), texto treme/oscila levemente, rotação −6° acumulada | MC-T03 clarão branco |
| 4 | 4,88–6,00 | Creme + grade + **fita cinza curva** (MC-E05) entrando + emojis desfocados nos cantos | **Emoji palhaço 3D** (MC-E04) cresce do pequeno no centro | is 5,04 · just 5,16 · **noise** 5,40 (vermelho) | Zoom ×1,75 + **rolagem de câmera +23°** no fim (texto inclina) → joga no corte | Corte com giro |
| 5 | 6,04–7,40 | Preto + grade em perspectiva | **Maleta de dinheiro 3D** (MC-E06) entra girada em 3D e endireita | And 6,12 · the 6,24 · **audience** 6,36 (texto em **arco**, segue o giro) · is 6,60 · the 6,72 · real 7,08 · **money** 7,20 (vermelho, glow) | Rotação +66° e deslocamento grande (o plano inteiro "desenrola"), V04 | MC-T03 clarão branco |
| 6 | 7,44–9,56 | Creme + fita cinza curva | **Cartão cinza com tachinha vermelha** (MC-E07), sombra suave | **Value** 7,56 (título branco + traço) · 👁‍🗨 No eyeballs 7,68 · 🎯 No impact 8,28 · 💸 No earnings 8,88 (lista com ícones, cada item entra com blur) | Cartão cresce de 20% a 100% (V11), depois zoom lento ×1,5 (V10) | Corte para branco |
| 7 | 9,60–11,24 | Creme liso → **rosa** | **Logo-palavra da rede social** em degradê (MC-E08) entra minúsculo e explode no tamanho (pop V11) · **toque de dedo**: bolinha vermelha + **onda circular** rosa que cobre a tela (MC-T05) | **doesn't** 10,32 · **reward** 10,56 (vermelho) · effort 10,68 | Câmera parada de propósito (×0,97) — o movimento é a onda | MC-T06 apagar/desintegrar |
| 8 | 11,28–12,64 | Creme | só texto | It 11,52 · rewards 11,76 · **strategy** 11,88 (vermelho, grande) | Zoom leve ×1,06, rotação −6° | MC-T04 **íris preta** (círculo cresce do centro) |
| 9 | 12,68–13,88 | Preto | **Tela de perfil de rede social** (MC-E09), modo escuro: avatar, 19 posts / 504 seguidores / 68 seguindo, bio, **badge vermelho "9+"** | — (só imagem, narração fala) | Card leve 3D, zoom ×1,6 (V10) | Corte para creme |
| 10 | 13,92–15,36 | Creme + rodapé "HD" | **Teclado 3D** preto (MC-E10) em diagonal no canto inferior, com fita crepe | Your 14,16 · content's 14,52 · **working** 14,76 · **hard** 15,00 | Zoom leve, deriva | MC-T07 dissolve com desfoque branco |
| 11 | 15,40–16,24 | Creme + fita cinza + emojis desfocados | **Emoji de óculos escuros apontando** (MC-E11) **na frente** do texto | But 15,72 · not 15,84 · **smart** 15,96 (vermelho, enorme, **atrás** do emoji) | Zoom ×1,12, rotação +8° | MC-T04 íris preta |
| 12 | 16,30–17,87 | Preto, glow vermelho difuso | só texto com **rastro de desfoque horizontal** (palavras-fantasma dos lados) | Hit 16,44 · the 16,56 · **DM** 16,56 (vermelho) · button 16,68 · to 17,16 · **fix** 17,28 · that 17,40 | Texto desliza lateral com motion blur, rotação acumulada | fim |

**Estrutura do roteiro (copy):**
1. Identificação: "Você tem as ideias e o conteúdo" (0–1,4 s)
2. Dor: "Mas seu crescimento? Parado." (1,7–3,2)
3. Causa: "Porque conteúdo sem público…" "…é só barulho." (3,2–6,0)
4. Desejo: "E o público é o dinheiro de verdade." (6,0–7,4)
5. Prova da dor em lista de 3: "Sem visualização / sem impacto / sem ganho" (7,4–9,6)
6. Virada: "A plataforma não recompensa esforço. Recompensa estratégia." (9,6–12,6)
7. Autoridade: tela do perfil de quem oferece o serviço (12,7–13,9)
8. Reforço: "Seu conteúdo trabalha duro, mas não de forma inteligente." (13,9–16,2)
9. CTA: "Clique no botão de DM para resolver isso." (16,3–17,9)

---

## 3. Tipografia

| Item | Medida |
|---|---|
| Família | Sans grotesca neo (aparência de SF Pro Display / Inter). Para nós: **Inter** (livre) ou **Manrope** |
| Pesos | Ligação: Medium 500 · Palavra-chave: **Bold/ExtraBold 700–800** |
| Tamanho | Ligação ≈ 4,5% da altura do quadro · Palavra-chave ≈ **1,8–2,2× maior** (≈ 9%) · Final de frase ("content", "stuck", "smart") o maior de todos |
| Espaçamento | Entre letras **−3% a −5%** (bem apertado) · Entrelinha **0,8** (a palavra-chave quase encosta na linha de cima) |
| Alinhamento | Centro; a palavra-chave pode estar deslocada meia palavra para a direita/esquerda (escada) |
| Cor no claro | ligação `#1A1A1A`, chave vermelho puro `#FA0204` |
| Cor no escuro | ligação `#F2F2F2`, chave vermelho `#EB1214` com **glow** vermelho (desfoque 20–30 px, 60% opacidade) |
| Entrada de cada palavra | 5–6 quadros (0,20–0,24 s): desfoque gaussiano 8 px → 0, opacidade 0 → 1, escala 108% → 100%, sobe ~6 px. Curva V10 (estalo). Antes de ficar preta, a palavra passa por **cinza claro** (é o fade) |
| Saída | Não sai palavra por palavra: o bloco todo vai embora junto com o plano (corte, íris, apagar) |
| Camadas | Texto pode ficar **atrás** do objeto (palavra "smart" atrás do emoji; "content" atrás da borboleta) — isso dá profundidade |
| Variações | texto em **arco** (plano 5), texto **dentro de forma** (cabeça do plano 2), texto **inclinado** com a câmera (plano 4), **rastro de motion blur** lateral (plano 12) |

---

## 4. Paleta

| Token | Hex | Uso |
|---|---|---|
| `mc-creme` | `#FAF5EC` (varia `#FBF3E7`) | fundo claro, papel quente |
| `mc-preto` | `#050505` | fundo escuro |
| `mc-vermelho` | `#FA0204` | palavra-chave no claro, tachinha, toque |
| `mc-vermelho-glow` | `#EB1214` | palavra-chave no escuro (com brilho) |
| `mc-tinta` | `#1A1A1A` | texto de ligação no claro |
| `mc-cinza-fita` | `#CAC6C0` | fita curva, cartão (`#8E8E8E`) |
| `mc-grade` | `#E6E0D6` | grade pontilhada (pontos nas interseções) |
| `mc-rosa` | `#F8C9C4` / borda `#F07A7A` | onda do toque, fundo rosado |
| `mc-azul` | `#3B82F6` | só a borboleta (único acento frio) |

Regra: **só vermelho como cor de destaque**. Tudo o mais é preto, branco, creme e cinza. Os emojis e o logo em degradê são as únicas "explosões" de cor.

---

## 5. Transições (catálogo MC-T)

| Código | Nome | Como é (quadro a quadro) | Duração | Som |
|---|---|---|---|---|
| MC-T01 | Strobe / piscada | o último quadro pisca: escurecido 40% → preto → normal → cinza → preto… (6 trocas) | 6 q (0,24 s) | glitch/estática + "tic" |
| MC-T02 | Fade ao preto (dentro do plano escuro) | o texto apaga em 2–3 q e o próximo texto entra com blur | 3 q | sub-hit grave |
| MC-T03 | Clarão branco | preto → branco estourado em 1 q, o próximo plano já entra com zoom forte | 1–2 q | whoosh + impacto |
| MC-T04 | **Íris preta** | um círculo preto nasce no centro (~10% da largura), cresce em 3 q até cobrir tudo com borda levemente desfocada; o próximo plano escuro aparece | 3–4 q | "swoosh" grave/sucção |
| MC-T05 | Onda de toque | bolinha vermelha (dedo) no ponto do toque → anel rosa com borda vermelha cresce até sair da tela, deixa o fundo rosado | 10 q (0,4 s) | clique + "pop" |
| MC-T06 | Apagar / desintegrar | letras somem de dentro para fora em fragmentos ("Instr..ram"), em 4 q, sobra tela limpa | 4–5 q | "swish" agudo |
| MC-T07 | Dissolve com desfoque | o plano esbranquiça e desfoca, o próximo vem do branco já desfocado | 3 q | whoosh suave |
| MC-T08 | Giro de câmera | rolagem de 20–60° acelerando (V08) no fim do plano e corte | 4–6 q | whoosh |

---

## 6. Elementos e ilustrações (catálogo MC-E)

Para o nosso vídeo **nós criamos todos** (nada copiado da referência): objetos 3D em three.js, emojis/personagens desenhados por nós em SVG, telas de celular feitas em HTML.

| Código | Elemento | Estilo | Como recriar |
|---|---|---|---|
| MC-E01 | Lâmpada | 3D realista, vidro, filamento, rosca metálica, cortada na borda | three.js (vidro `MeshPhysicalMaterial` transmissão) |
| MC-E02 | Borboleta azul | pequena, bate asas, pousa no texto | SVG 2 asas, ciclo V06 |
| MC-E03 | **Personagem halftone "cabeça-círculo"** | terno preto com retícula de pontos brancos, gravata, braços cruzados, mãos em luva; a cabeça é um **círculo branco liso** que serve de balão de texto | SVG + padrão de pontos (pattern) com brilho; criar variações de pose (braços cruzados, apontando, mão na cabeça, comemorando) |
| MC-E04 | Emoji palhaço | 3D brilhante estilo emoji | desenhar o nosso emoji (SVG com degradês), **não usar emoji da Apple** |
| MC-E05 | Fita cinza curva | faixa grossa em S atravessando o quadro, sombra leve | SVG path com stroke grosso |
| MC-E06 | Maleta de dinheiro | 3D realista, aberta, notas | three.js ou ilustração 3D |
| MC-E07 | Cartão com tachinha | cartão cinza, título branco, lista com ícones de linha, tachinha vermelha 3D | HTML/SVG + sombra |
| MC-E08 | Logo-palavra da rede | escrita cursiva em degradê roxo→laranja | no nosso vídeo: escrever o **nome da plataforma ou da marca do cliente** com fonte nossa; não reproduzir o logotipo oficial |
| MC-E09 | **Tela de perfil / notificação** | card escuro arredondado estilo app: avatar, números, bio, badge vermelho "9+" | HTML/CSS próprio (perfil fictício ou o perfil do cliente). Notificações empilhadas que caem do topo também entram aqui |
| MC-E10 | Teclado | 3D preto em diagonal com fita crepe | three.js / ilustração |
| MC-E11 | Emoji óculos escuros apontando | 3D emoji, aponta para a câmera | nosso SVG |
| MC-E12 | Grade pontilhada | linhas finas + ponto em cada cruzamento, some nas bordas | canvas |
| MC-E13 | Selos de "poster" | código de barras, rodapé "HD" com texto minúsculo | SVG |
| MC-E14 | Emojis desfocados de fundo | 3–5 cópias do emoji-herói grandes, desfocadas e transparentes nos cantos | mesma arte com blur 12 px, opacidade 35% |

---

## 7. Câmera e curvas (medido)

Medição por pontos ORB quadro a quadro (`dados/metricas_por_quadro.csv`).

| Padrão | Medida | Curva da biblioteca |
|---|---|---|
| **Punch-in de abertura** (todo plano) | zoom de +6% a +13% no 1º quadro, caindo pela metade a cada ~4 quadros, ≈0 em 1,2 s; total ×1,5–×1,75 por plano | **V10 Estalo** (exponencial) |
| Arremesso para o corte | nos últimos 3–4 q o zoom/rotação volta a acelerar (0,3 → 0,7 → 1,4%/q) | **V08** Acelera até o impacto |
| Objeto que entra (palhaço, cartão, logo) | escala 0,2 → 1,04 → 1,0 | **V11** Estalo que passa e volta |
| Giro do plano 5 (maleta) | +66° desenrolando, para macio | **V04** Freio longo |
| Rolagem final do plano 4 | +23° em ~0,3 s | V08 |
| Plano "parado" (7) | ×0,97: a energia vem da onda MC-T05 | — (balanço mínimo) |
| Texto deslizando (plano 12) | deslocamento lateral com motion blur | **V17** Chega e assenta |

Nada se move em velocidade constante. Nenhum plano tem câmera totalmente parada.

---

## 8. Áudio

| Camada | O que é | Medida |
|---|---|---|
| Narração | voz masculina, firme, ritmo rápido de anúncio | ~2,8 palavras/s, frases curtas, pausa de ~0,2 s nas trocas de plano |
| Música | batida eletrônica minimal/escura ("criativo"), grave forte, sem refrão | ~112 BPM, volume constante de −18 a −15 dB (sob a voz) |
| Efeitos | um efeito em **cada transição** e nos "pops" | picos medidos em 0,03 · 0,53 · 0,85 (entrada de texto) · **1,61/1,71 (strobe)** · 2,76 (still stuck, grave) · 3,08 · **3,95/4,01 (fade + sub)** · **4,91 (clarão)** · 7,57 (clarão) · 9,89 (pop do logo) · 14,42 / 14,90 |

Mapa de efeitos que vamos sintetizar: `whoosh` (clarão, giro), `sub-hit` (palavra de dor), `glitch` (strobe), `pop` (objeto aparece), `click` (toque na tela), `swoosh-grave` (íris), `swish` (apagar), `ding/notificação` (tela de celular), `tic` leve em cada palavra-chave vermelha.

---

## 9. Receita para o nosso vídeo neste estilo

1. **Roteiro** na estrutura da seção 2 (9 blocos, 15–25 s, ~45–55 palavras), em português, com 1 palavra-chave vermelha por frase.
2. **Narração**: voz gravada pelo usuário ou locução sintética; marcamos o tempo de cada palavra.
3. **Decupagem**: 1 plano por frase, alternando claro/escuro, citando MC-E (elemento), MC-T (transição), V.. (curva) e SFX.
4. **Elementos**: criar os que o tema pedir (personagem halftone, emojis próprios, tela de celular com notificações, objetos 3D).
5. **Motor**: página HTML (three.js para objetos 3D + camada 2D de texto/SVG) renderizada quadro a quadro a 30 qps, 1080×1920.
6. **Som**: música de criativo + efeitos sincronizados nas transições, mixados sob a voz.
7. **Conferência**: folha de contato lado a lado com esta referência.
