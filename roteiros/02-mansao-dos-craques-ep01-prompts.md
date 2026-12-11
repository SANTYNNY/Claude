# Prompts de imagem: "A Mansão dos Craques" ep. 1, "A Dancinha"

Estes prompts geram as imagens que eu animo depois: boca falando, piscadas, gestos, câmera e efeitos.

São **43 imagens**:
- 4 fichas de personagem
- 4 folhas de bocas
- 7 fundos
- 28 poses

Os planos estão em `02-mansao-dos-craques-ep01-a-dancinha.md`.

## Como gerar (importante para os personagens saírem iguais em todas as imagens)

1. **Ferramenta:** use uma que aceite **imagem de referência**, como ChatGPT (gerar imagem), Gemini (Nano Banana), Midjourney (`--oref`) ou Flux Kontext. Os prompts estão em inglês porque essas ferramentas obedecem melhor em inglês.
2. **Ordem obrigatória:**
   1. **Etapa 1, fichas.** Escolha a melhor ficha de cada personagem.
   2. Daí em diante, **anexe a ficha do personagem como referência em TODA imagem dele**. Comece o prompt com: *"Use the attached character sheet as the exact reference: same face, hair, body proportions, outfit and colors."*
   3. Para os fundos, anexe o `FU-02` como referência de estilo dos outros fundos.
3. **Poses saem sobre fundo verde puro** (`#00FF00`). Eu recorto e coloco no cenário. Por isso **nenhum personagem usa verde**.
4. **Boca fechada nas poses** (a não ser que o prompt diga outra coisa). Eu coloco as bocas falando a partir da folha de bocas.
5. **Formato:**
   - fundos em **16:9** na maior resolução possível; o `FU-01` e o `FU-02` em **21:9** (mais largos), porque a câmera passeia por eles
   - poses de corpo inteiro em **9:16**, bustos em **1:1**
6. **Nome dos arquivos ao me mandar:** use o código de cada imagem, por exemplo `FICHA-TADEU.png`, `FU-02.png`, `PO-K3.png`. Pode mandar em lotes.
7. Se uma imagem sair com texto errado, dedos a mais ou contorno fraco, gere de novo antes de mandar. Detalhe pequeno eu corrijo.

---

## BLOCO DE ESTILO (cole no FIM de todos os prompts)

```
STYLE: 2D adult animated TV sitcom about football, caricature style. Clean vector line art with uniform, confident dark brown-black outlines (#231608), thinner inner lines for wrinkles, hair strands and cloth folds. Flat cel-shaded colors with exactly ONE hard-edged shadow tone, no gradients on characters, no airbrush. Semi-realistic caricature proportions: slightly oversized head, long thin arms and legs, expressive hands. Large white eyes with small round black dot pupils, thick very expressive eyebrows, nose drawn in 3/4 with nostril line, stubble drawn as tiny dots. Crisp, clean, high-resolution TV animation frame. NOT 3D, NOT photorealistic, NOT anime, NOT chibi, no text unless specified, no watermark.
```

## BLOCO DE FUNDO VERDE (cole depois do estilo em todas as poses e fichas)

```
BACKGROUND: isolated character on a perfectly flat, uniform pure chroma-key green background (#00FF00), no floor, no cast shadow, no other objects, the whole character visible and not cropped, generous margin around the figure.
```

---

# ETAPA 1: Fichas de personagem (4 imagens, 16:9)

### FICHA-TADEU
```
Character model sheet of an original cartoon football coach named Professor Tadeu Bigode: short and pot-bellied man about 60 years old, 5.5 heads tall, thin short legs and thin arms. Round face, shiny bald top with tufts of grey hair on the sides, a HUGE bushy black push-broom moustache (his signature feature), thick grey eyebrows, eye bags, bulbous nose, medium tan skin (#DDA281, shadow #B88365). Wears a wine-red tracksuit (#7A1E2B) with white stripes on the sleeves and the gold embroidered initials "TB" on the chest, matching tracksuit trousers, white sneakers, a golden whistle on a cord around his neck, dark sunglasses resting on top of his bald head. Show: full body front view, full body 3/4 view, full body back view, and a large head-and-shoulders close-up in 3/4 view, all in a neutral standing pose with mouth closed, same scale, side by side.
```
(+ ESTILO + FUNDO VERDE)

### FICHA-KAIQUE
```
Character model sheet of an original cartoon star striker named Kaique Dourado: tall slim young man, 7 heads tall, heroic posture. Pointy chin, a VERY TALL bleached platinum-blond quiff (his signature feature), two shaved lines in one eyebrow, perfect bright commercial smile, a small diamond earring, brown skin (#B18E73, shadow #765D4C). Wears an orange football shirt with white details and a small shark crest (fictional club "Real Tubarão"), number 10, white shorts, orange socks, black slide sandals worn with white socks, two gold chains, holding a smartphone. Show: full body front view, full body 3/4 view, full body back view (number 10 and name "KAIQUE" on the back), and a large head-and-shoulders close-up in 3/4 view, neutral standing pose, mouth closed, same scale, side by side.
```

### FICHA-BENE
```
Character model sheet of an original cartoon goalkeeper named Bené Muralha: a giant, 7.5 heads tall, enormous shoulders and huge hands, but a SMALL HEAD for his body (his signature feature). Short afro hair, full trimmed beard, eyes always slightly too wide open, worried eyebrows, dark skin (#593D3C, shadow #3A2626). Wears a purple long-sleeve goalkeeper jersey (#5B2A86) with elbow pads, number 1, black shorts, purple socks, and white-and-orange goalkeeper gloves that he never takes off. Shy, timid posture. Show: full body front view, full body 3/4 view, full body back view (number 1), and a large head-and-shoulders close-up in 3/4 view, neutral standing pose, mouth closed, same scale, side by side.
```

### FICHA-JUNINHO
```
Character model sheet of an original cartoon youth player named Juninho Pipoca: skinny short 17-year-old boy, 6 heads tall. HUGE protruding ears (his signature feature), freckles, brown bowl-cut fringe, braces on his teeth, big admiring eyes, light pinkish skin (#F4D8C8, shadow #D0B292). Wears a sky-blue football shirt (fictional club "Esporte Clube Gaivota", small seagull crest), number 27, white shorts, sky-blue knee-high socks, black football boots. Show: full body front view, full body 3/4 view, full body back view (number 27), and a large head-and-shoulders close-up in 3/4 view, neutral standing pose, mouth closed, same scale, side by side.
```

---

# ETAPA 2: Folhas de bocas e olhos (4 imagens, 1:1)
Anexe a ficha do personagem. Faça uma folha para cada um: `BOCAS-TADEU`, `BOCAS-KAIQUE`, `BOCAS-BENE`, `BOCAS-JUNINHO`.

```
Use the attached character sheet as the exact reference. Mouth and eye expression sheet of this character: a 4x3 grid of IDENTICAL head-and-shoulders portraits in the same 3/4 view, same head size and position in every cell, only the mouth and eyes change. Row 1 (eyes normal): mouth closed neutral; mouth wide open "A" showing upper teeth and tongue; mouth wide horizontal "E" showing both rows of teeth; mouth round "O". Row 2 (eyes normal): mouth small pursed "U"; lips pressed together "M"; upper teeth on lower lip "F"; mouth slightly open with tongue tip behind teeth "L". Row 3 (mouth closed): eyes half closed; eyes fully closed; pupils looking to the side; eyes wide open shocked. Open mouths show white teeth, dark wine-red interior (#5A1F1F) and pink tongue (#E58A8A). Thin grey separating lines between cells, no labels.
```
(+ ESTILO + FUNDO VERDE)

---

# ETAPA 3: Fundos (7 imagens, SEM personagens)
Todos com: **"empty scene, no people, no characters"**. Cole o ESTILO no fim (sem o bloco de fundo verde).

### FU-01: mansão vista do alto (21:9)
```
Wide aerial establishing shot, high angle, of a huge luxurious white neoclassical mansion on top of a green hill above a turquoise sea and a sandy beach, Brazilian tropical coast. Around it: a small private football pitch with goals and floodlights, an infinity pool shaped like a football, palm trees, geometric gardens, a long driveway with a golden gate shaped like a star. Bright sunny day, highly detailed hand-drawn 2D background painting with dark outlines, cel-shaded, saturated greens and turquoise. Empty scene, no people.
```

### FU-02: sala de estar da mansão (21:9)
```
Wide interior of a luxurious but slightly tacky living room in a football players' mansion, eye-level camera at standing chest height, straight-on view. Cream damask wallpaper, dark wood wainscoting on the lower wall, a big wine-and-cream plaid sofa in the middle facing the camera, a dark wooden coffee table, a velvet wine-red armchair on the right, tall window with velvet curtains on the left, framed football shirts and a golden trophy on a shelf, a big framed poster of a golden boot, a ring light and a selfie tripod in a corner, wooden floor with a red rug. Plenty of floor space in front of the sofa for characters to stand. Daylight, flat even lighting. Empty scene, no people.
```

### FU-03: confessionário A (Tadeu e Kaique) (16:9)
```
Reality-show confessional corner, straight-on camera at seated eye level: an empty big wine-red leather armchair in the center seen from the front, the top of its backrest at about 45% of the image height. Behind it: cream wallpaper, a shelf with many golden trophies, a framed old photo of a 1994 team, a small table lamp with warm light on the left, a potted plant on the right. Soft background, slightly less saturated, a gentle warm glow. Empty scene, no people.
```

### FU-04: confessionário B (Bené e Juninho) (16:9)
```
Reality-show confessional corner in a teenager's bedroom of a mansion, straight-on camera at seated eye level: an empty cream-and-blue plaid armchair in the center seen from the front, the top of its backrest at about 45% of the image height. Behind it: light lilac wall, football posters, a pennant, a shelf with stuffed toys and a goalkeeper glove, a night lamp on the left, a window with a bit of blue sky on the right. Empty scene, no people.
```

### FU-05: campinho da mansão de dia (16:9)
```
Small private football pitch in the garden of a mansion, camera at standing eye level placed just behind the penalty spot looking straight at the goal: white goal with net in the center, penalty spot and white lines on bright green grass, a hedge and palm trees behind the goal, the white mansion in the distance, two floodlight towers, a bench on the side with water bottles and cones. Sunny afternoon. Empty scene, no people.
```

### FU-06: campinho à noite, a final (16:9)
Anexe o `FU-05` e peça a mesma cena à noite:
```
Exactly the same football pitch and camera angle as the attached image, but at NIGHT for a final: dark blue sky with stars, the four floodlights ON casting bright white light cones, grass lit in a cooler green, a few colorful party lights and a hand-painted banner reading "FINAL DO TORNEIO DA MANSÃO", a hand-drawn scoreboard board on the side reading "4 x 4". Empty scene, no people.
```

### FU-07: beira do campo à noite (reações) (16:9)
```
Night, side of a small private football pitch lit by floodlights, camera at standing eye level looking along the sideline: green grass in the foreground with a white line, a team bench with water bottles and a cooler, a hedge and palm trees behind, the illuminated white mansion far in the background, floodlight glow, dark blue sky. Plenty of empty grass in the foreground for characters. Empty scene, no people.
```

---

# ETAPA 4: Poses dos personagens (28 imagens sobre fundo verde)
Em cada uma:
- anexe a ficha do personagem
- comece com *"Use the attached character sheet as the exact reference: same face, hair, body proportions, outfit and colors."*
- termine com ESTILO + FUNDO VERDE
- corpo inteiro em 9:16, busto em 1:1

### Tadeu
| Código | Prompt (o meio do prompt) | Vai em |
|---|---|---|
| `PO-T1` | `Waist-up portrait, seated, body and face in 3/4 view turned slightly to the left, looking straight into the camera like a reality-show confessional, proud smug expression with eyes closed and chin up, one hand raised with index finger up, mouth closed.` | cartela, confessionário |
| `PO-T2` | `Full body, standing, 3/4 view, arms crossed over his belly, smug confident face, mouth closed.` | cartela, título |
| `PO-T3` | `Full body, standing, 3/4 view facing left, angrily pointing forward with his right arm fully extended, golden whistle held in the other hand, furious eyebrows, eyes wide, mouth closed.` | sala (P12, P14) |
| `PO-T4` | `Full body, standing, side 3/4 view, blowing his golden whistle with puffed cheeks, one hand on hip.` | treino (P16) |
| `PO-T5` | `Extreme close-up of the face, front 3/4 view, explosive rage: eyebrows in a deep V, eyes bulging with red veins, tiny pupils, moustache bristling, veins on the bald forehead, mouth closed and trembling.` | fúria (P20) |
| `PO-T6` | `Full body, standing, 3/4 view facing right, both hands on his hips, serious determined face, mouth closed.` | final (P17) |

### Kaique
| Código | Prompt | Vai em |
|---|---|---|
| `PO-K1` | `Waist-up portrait, seated, 3/4 view, looking into the camera, confident influencer smile with mouth closed, one eyebrow raised, holding his smartphone in one hand, other hand open in an explaining gesture.` | cartela, confessionário, P17 |
| `PO-K2` | `Full body, standing, heroic pose: chest out, one hand on his heart, chin up, winking, closed-mouth smile.` | cartela, título |
| `PO-K3` | `Full body, dancing a silly viral dance while filming a selfie: one arm stretched up holding the phone toward himself, the other arm bent like a shark fin on top of his head, hips pushed to one side, one knee raised, big grin with teeth.` | sala (P08) |
| `PO-K4` | `Full body, side view running to the right toward a ball, mid-run, but already doing a silly dance: both arms up like shark fins, one leg kicked high, tongue out, eyes closed in joy.` | treino e final (P16, P18) |
| `PO-K5` | `Full body, lying on his back on the ground, side view, one leg up, both hands grabbing his thigh in pain, eyes squeezed shut, mouth closed in a grimace, quiff messy.` | P18, P19, P24 |
| `PO-K6` | `Waist-up portrait, seated, 3/4 view, looking into the camera, sad and annoyed, a blue ice bag on top of his head flattening his quiff, holding up his phone with the screen facing the camera; the phone screen is plain flat white, mouth closed.` | confessionário final (P25) |

### Bené
| Código | Prompt | Vai em |
|---|---|---|
| `PO-B1` | `Waist-up portrait, seated, 3/4 view, looking into the camera, calm gentle shy smile with mouth closed, huge gloved hands resting together on his chest.` | cartela, confessionário |
| `PO-B2` | `Full body, standing, 3/4 view, shy and scared posture: shoulders raised, knees slightly together, both gloved hands clasped at his chest, worried wide eyes, mouth closed.` | cartela, título, P21 |
| `PO-B3` | `Waist-up, crouching and peeking, 3/4 view facing left, both gloved hands half covering his eyes, fingers spread so one eye peeks through, scared expression, mouth closed.` | sala (P08, P09, P13) |
| `PO-B4` | `Full body, goalkeeper diving to his left in mid-air, arms fully stretched, eyes squeezed shut, mouth wide open screaming.` | treino (P16) |
| `PO-B5` | `Full body, side view running to the right to kick a ball, eyes squeezed shut, terrified face, arms flailing, mouth closed.` | final (P22) |
| `PO-B6a` | `Full body, front view, standing with both arms raised high above his head, whole body trembling, knees knocking together, terrified wide eyes, mouth closed. Drawing A of a two-drawing trembling loop.` | P23 |
| `PO-B6b` | `Same as before but drawing B of the loop: arms slightly lower and tilted to the other side, knees bent the other way, so alternating A and B looks like a dance.` (anexe também o `PO-B6a`) | P23 |
| `PO-B7` | `Waist-up portrait, seated, 3/4 view, looking into the camera, happy but trembling, holding a signed contract paper with both gloved hands, teary shiny eyes, mouth closed.` | confessionário final (P26) |

### Juninho
| Código | Prompt | Vai em |
|---|---|---|
| `PO-J1` | `Waist-up portrait, seated, 3/4 view, looking into the camera, starry-eyed admiring expression, both hands on his cheeks, mouth closed showing a hint of braces.` | cartela, confessionário |
| `PO-J2` | `Full body, standing, 3/4 view, waving hello enthusiastically with one hand, big closed-mouth smile.` | cartela, título |
| `PO-J3` | `Full body, clumsily copying a silly dance: one arm bent like a shark fin on top of his head, the other arm out, one knee raised, tongue out in concentration, a bit off-balance.` | sala (P08), cartela final |
| `PO-J4` | `Full body, side view, fallen sitting on the ground after slipping, legs out in front, hands behind him on the ground, dizzy face.` | treino (P16) |
| `PO-J5` | `Full body, standing, 3/4 view facing right, excitedly filming with his smartphone held up in both hands, eyes wide with excitement, mouth closed.` | P21, P23 |

### Goleiro rival (sem ficha, gere direto)
| Código | Prompt |
|---|---|
| `PO-G1` | `Original cartoon goalkeeper, rival team: tall and skinny, shaved head, thin pencil moustache, smug face, yellow long-sleeve goalkeeper jersey, black gloves, black shorts. Full body, front view, standing in a wide ready stance with arms open, knees bent, mouth closed.` |
| `PO-G2` | `Same goalkeeper as the attached image, full body, front view, sitting dazed on the ground, eyes spinning, a bump on his head, little cartoon stars circling above his head.` (anexe o `PO-G1`) |

### Objeto
| Código | Prompt |
|---|---|
| `OB-BOLA` | `A classic black-and-white football (soccer ball), cartoon style, simple clean shapes, one hard shadow tone.` (+ ESTILO + FUNDO VERDE) |

---

## O que eu faço quando você mandar
1. Recorto o verde e alinho cada pose no cenário certo, com escala e sombra de contato.
2. **Boca:** sincronizo pelas falas, trocando a cada 2 quadros como na referência (`BO-X`…`BO-L`).
3. **Olhos:** piscadas a cada 2–5 s e olhares de lado.
4. **Gestos:** sobrancelhas, inclinação de cabeça e braços com deformação suave, mais troca seca de pose (`GE` e `MV`).
5. **Câmera:** push, pull, chicote, zoom de impacto e tremor (`CA`), com as curvas de velocidade.
6. **Grafismos e efeitos:** cartela dourada, placa de nome, título, tela de raiva, borrão de movimento e tela do celular.
7. **Som:** vozes, sincronia labial, trilha e efeitos.
