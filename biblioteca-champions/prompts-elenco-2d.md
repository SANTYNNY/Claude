# Elenco 2D (v4): personagens que combinam com o cenário 2D

O cenário agora sai desenhado: cor chapada em 3 tons, traço marrom escuro nas bordas e luz de dia vinda do alto à esquerda (`elenco/neymar-2d/ref_estilo_cenario.jpg`). Os personagens são refeitos para casar com ele: mais chapados, com contorno igual ao do cenário, sombra de 2 tons e a mesma luz.

São caricaturas próprias de jogadores reais. Não copie o desenho de nenhuma série.

## Como gerar no Gemini (para cada jogador, nesta ordem, na MESMA conversa)
1. **Cabeça em 4 vistas.** Anexe:
   - a imagem 1: `elenco/neymar-2d/ref_estilo_cenario.jpg` (estilo e luz);
   - a imagem 2: uma foto do jogador (só rosto).
2. **Corpo em pé em 4 vistas.** Anexe a cabeça aprovada.
3. **Corpo sentado** e **sentado relaxado** em 4 vistas.
4. **Expressões** e **bocas**, uma imagem por vista: frente, 3/4 e lado.

Gere em 16:9, com fundo branco liso e sem texto. Salve cada folha em `elenco/<nome>-2d/` e recorte com:
- `ferramentas/recortar_vistas.py` (4 vistas);
- `ferramentas/recortar_grade.py` (grades).

Regras de corpo para o boneco não bugar:
- braços um pouco afastados do tronco e pernas um pouco abertas, nada encostando;
- pescoço curto e visível;
- gola desenhada por cima do pescoço;
- pés na mesma linha em todas as vistas.

## Bloco de estilo (já vem dentro de cada prompt)
```
flat 2D cartoon for an adult TV animation, matching the attached background image: flat bright colors, clean even dark brown outline (#3a281e) of the same weight as the background lines, simple two-tone cel shading with a hard edge, light coming from the upper left, no gradients, no texture, no glow. Caricature with realistic proportions about 6 heads tall, narrow shoulders, long thin legs, large sneakers or boots, big expressive hands with four fingers and a thumb, small round black dot pupils, thick dark eyebrows.
```

---

## Neymar 2D

### 1. Cabeça em 4 vistas
```
Using the first image only as the style and lighting reference (match its flat colors, dark brown outlines and cel shading) and the second image only as the face reference, create a character head turnaround sheet: flat 2D cartoon for an adult TV animation, flat bright colors, clean even dark brown outline, simple two-tone cel shading with a hard edge, light from the upper left, no gradients, slightly exaggerated caricature. The man: Brazilian, about 25 years old, light brown skin, slim oval face with defined cheekbones and a squared chin, short tight curly jet black hair on top (natural black, no blond, no highlights) and very short black faded sides, thin trimmed beard along the jaw, light moustache and small chin goatee, narrow mischievous half-closed eyes with small round black dot pupils, thick dark eyebrows, playful confident smile showing white teeth, small diamond stud earrings in both ears, small script tattoos on the neck. Head and a short neck only, four views side by side in one row, same size and same eye line: front view, 3/4 view facing right, side view (profile facing right), back view showing the haircut and the nape. Plain white background, 16:9, no text.
```

### 2. Corpo em pé em 4 vistas (roupa de casa do episódio)
```
Same character (same face, short curly black hair) and exactly the same style as the attached head sheet: flat 2D cartoon, flat bright colors, clean even dark brown outline, two-tone cel shading with a hard edge, light from the upper left. Full body turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same height with the feet on the same line. Caricature with realistic proportions about 6 heads tall, slim athletic build, narrow shoulders, long thin legs, big expressive hands. Clothes: plain black t-shirt with a V collar drawn over the neck, no logos, grey shorts, white high socks, white sneakers; dark tattoos covering both forearms, small script tattoos on the neck, diamond stud earrings. Neutral standing pose, arms down and slightly away from the body, hands open and relaxed, legs slightly apart, nothing touching or overlapping. Plain white background, 16:9, no text.
```

### 2b. Corpo em pé com o uniforme do Barça (obrigatório usar o salvo)
Anexe também `uniformes/barcelona_2016/folha.jpg`.
```
Same character (same face, short curly black hair) and exactly the same style as the attached head sheet. Dress him in exactly the football kit shown in the attached kit sheet, same colors, same stripes, same collar and the same crest, no sponsor and no brand logos, yellow number 11 on the chest and on the back. Full body turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same height with the feet on the same line. Caricature with realistic proportions about 6 heads tall, slim athletic build, narrow shoulders, long thin legs. Bright orange football boots, dark tattoos on both forearms. Neutral standing pose, arms down and slightly away from the body, legs slightly apart, nothing touching. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text.
```

### 3. Sentado em 4 vistas
```
Same character, same clothes and exactly the same style as the attached full body sheet. Full body SITTING turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same size with the feet on the same line. Sitting upright on an invisible seat (do NOT draw any chair, sofa or box): thighs horizontal, knees bent at 90 degrees, feet flat on the floor, hands resting on the knees, relaxed shoulders. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text.
```

### 4. Sentado relaxado em 4 vistas
```
Same character, same clothes and same style. Full body SITTING turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, same size, feet on the same line. Relaxed slouched sitting on an invisible seat (do NOT draw any chair, sofa or box): back leaning slightly backwards, legs a bit apart and stretched forward, feet flat on the floor, one arm resting along an invisible backrest, the other hand on the thigh, confident cocky attitude. Flat colors, dark brown outline, two-tone cel shading. Plain white background, 16:9, no text.
```

### 5. Expressões (uma imagem por vista: troque [VIEW])
`[VIEW]` = `front view` · `3/4 view facing right` · `side view (profile facing right)`
```
Using the attached head sheet as the exact character and style reference, draw the same man, head and short neck only, [VIEW], 8 versions in a 4x2 grid, all with exactly the same head position, size and hair; only the eyes, eyebrows and mouth change: 1 eyes closed (blink), 2 eyes half closed, 3 happy laughing, 4 angry shouting, 5 sad with eyebrows up, 6 surprised with wide eyes and open mouth, 7 suspicious side glance, 8 smug confident smirk, plus a 9th crying with big tears. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text, no numbers.
```

### 6. Bocas (uma imagem por vista: troque [VIEW])
```
Using the attached head sheet as the exact character and style reference, draw the same man, head and short neck only, [VIEW], 10 versions in a 5x2 grid, all with exactly the same head position, size, hair and eyes; only the mouth changes: 1 closed relaxed, 2 teeth together, 3 mid open, 4 wide open, 5 small O, 6 tongue between teeth, 7 upper teeth on lower lip, 8 smile to one side, 9 sad closed, 10 slightly open. Flat colors, dark brown outline, two-tone cel shading. Plain white background, 16:9, no text, no numbers.
```

### Conferir antes de aprovar
- O traço tem a mesma grossura e cor das linhas do cenário de referência?
- A sombra tem só 2 tons, com borda dura e luz da esquerda?
- O rosto e o cabelo estão iguais em todas as vistas?
- Os braços estão soltos do corpo e o pescoço aparece acima da gola?

---

## Neymar 2D, versão 2: cabelo castanho e 4 uniformes
Pedido: refazer o Neymar com cabelo castanho e com as camisas do Barcelona 2017, PSG 2017, Santos 2026 e Seleção Brasileira.
Faça tudo **na mesma conversa do Gemini**, nesta ordem. Cada folha aprovada vai para `elenco/neymar-2d/`.

### Passo 0 · Uniformes que ainda não existem (Santos 2026 e Brasil)
Regra: camisa de time só a partir da folha salva em `uniformes/`. Barcelona (`barcelona_2016`, temporada 2016/17) e PSG (`psg_2017`) já existem. Santos e Brasil precisam da folha antes. Gere, salve em `uniformes/santos_2026/folha.jpg` e `uniformes/brasil/folha.jpg` e recorte as peças.

**Santos 2026 (titular)**
```
2D cartoon flat clothing sheet, flat bright colors, two-tone cel shading with a hard edge, clean even dark brown outline, light from the upper left. A football kit laid flat, no body inside: shirt front view and shirt back view side by side, shorts and one pair of socks below. Shirt: plain white body, short white sleeves with a thin black band at the cuffs, round black crew neck, thin black piping along the shoulder seams. Small club crest on the left chest (viewer's right) in the same flat cartoon style: a shield with vertical black and white stripes and a black top band with the white letters "SFC". Shorts: white with a thin black side stripe. Socks: white with a thin black band at the top. No sponsor, no maker logo, no text, no numbers. Plain white background, 16:9.
```
**Seleção Brasileira (titular)**
```
2D cartoon flat clothing sheet, flat bright colors, two-tone cel shading with a hard edge, clean even dark brown outline, light from the upper left. A football kit laid flat, no body inside: shirt front view and shirt back view side by side, shorts and one pair of socks below. Shirt: canary yellow body, short yellow sleeves with green cuffs, green V collar. Small crest on the left chest (viewer's right) in the same flat cartoon style: a small blue shield with a yellow cross and five small green stars above it. Shorts: royal blue with a thin white side stripe. Socks: white with a thin blue band at the top. No sponsor, no maker logo, no text, no numbers. Plain white background, 16:9.
```

### Passo 1 · Cabeça em 4 vistas (cabelo castanho)
Anexe a `elenco/neymar-2d/ref_estilo_cenario.jpg` (imagem 1) e uma foto do Neymar (imagem 2).
```
Using the first image only as the style and lighting reference (match its flat colors, dark brown outlines and cel shading) and the second image only as the face reference, create a character head turnaround sheet: flat 2D cartoon for an adult TV animation, flat bright colors, clean even dark brown outline, simple two-tone cel shading with a hard edge, light from the upper left, no gradients, slightly exaggerated caricature. The man: Brazilian, about 25 years old, light brown skin, slim oval face with defined cheekbones and a squared chin, short tight curly medium brown hair on top (natural chestnut brown, no blond, no highlights) with very short dark brown faded sides, thin trimmed beard along the jaw, light moustache and small chin goatee, narrow mischievous half-closed eyes with small round black dot pupils, thick dark eyebrows, playful confident smile showing white teeth, small diamond stud earrings in both ears, small script tattoos on the neck. Head and a short neck only, four views side by side in one row, same size and same eye line: front view, 3/4 view facing right, side view (profile facing right), back view showing the haircut and the nape. Plain white background, 16:9, no text.
```

### Passo 2 · Corpo em pé com cada uniforme (4 vistas)
Gere 4 folhas, uma por uniforme. Anexe a cabeça aprovada e a folha do uniforme, depois troque `[KIT]`, `[N]` e `[CHUTEIRA]` pela linha da tabela.
```
Same character (same face, short curly chestnut brown hair, same tattoos and earrings) and exactly the same style as the attached head sheet. Dress him in exactly the football kit shown in the attached kit sheet ([KIT]): same colors, same pattern, same collar and the same crest, no sponsor and no maker logos, number [N] on the chest and a big number [N] on the back. Full body turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same height with the feet on the same line. Caricature with realistic proportions about 6 heads tall, slim athletic build, narrow shoulders, long thin legs, big expressive hands. The shirt collar sits around the base of the neck and the chin stays in front of the collar. [CHUTEIRA] football boots, dark tattoos covering both forearms. Neutral standing pose, arms down and slightly away from the body, hands open and relaxed, legs slightly apart, nothing touching or overlapping. Flat colors, clean even dark brown outline, two-tone cel shading with a hard edge, light from the upper left. Plain white background, 16:9, no text other than the numbers.
```
| Folha | Anexar | [KIT] | [N] | [CHUTEIRA] |
|---|---|---|---|---|
| `corpo_barca_2017` | `uniformes/barcelona_2016/folha.jpg` | Barcelona 2016/17, blue and garnet vertical stripes | 11 (yellow) | bright orange |
| `corpo_psg_2017` | `uniformes/psg_2017/folha.jpg` | PSG 2017/18, navy with maroon sleeves and a continuous thin red stripe down the centre | 10 (white) | pink |
| `corpo_santos_2026` | `uniformes/santos_2026/folha.jpg` | Santos 2026, white with black trim | 10 (black) | bright green |
| `corpo_brasil` | `uniformes/brasil/folha.jpg` | Brazil national team, canary yellow with green collar and cuffs, blue shorts | 10 (green) | white |

### Passo 3 · Corpo em pé com roupa de casa (cenas fora do campo)
```
Same character (same face, short curly chestnut brown hair) and exactly the same style as the attached head sheet. Full body turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same height with the feet on the same line. Caricature with realistic proportions about 6 heads tall, slim athletic build, narrow shoulders, long thin legs, big expressive hands. Clothes: plain black t-shirt with a V collar around the base of the neck, no logos, grey shorts, white high socks, white sneakers; dark tattoos covering both forearms, small script tattoos on the neck, diamond stud earrings. Neutral standing pose, arms down and slightly away from the body, hands open and relaxed, legs slightly apart, nothing touching or overlapping. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text.
```

### Passo 4 · Sentado e sentado relaxado (4 vistas)
Anexe a folha de corpo da roupa que a cena pede (casa ou um dos uniformes).
```
Same character, same clothes and exactly the same style as the attached full body sheet. Full body SITTING turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, all the same size with the feet on the same line. Sitting upright on an invisible seat (do NOT draw any chair, sofa or box): thighs horizontal, knees bent at 90 degrees, feet flat on the floor, hands resting on the knees, relaxed shoulders. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text.
```
```
Same character, same clothes and same style. Full body SITTING turnaround sheet: front view, 3/4 view facing right, side view (profile facing right), back view, side by side, same size, feet on the same line. Relaxed slouched sitting on an invisible seat (do NOT draw any chair, sofa or box): back leaning slightly backwards, legs a bit apart and stretched forward, feet flat on the floor, one arm resting along an invisible backrest, the other hand on the thigh, confident cocky attitude. Flat colors, dark brown outline, two-tone cel shading. Plain white background, 16:9, no text.
```

### Passo 5 · Expressões (uma imagem por vista)
`[VIEW]` = `front view` · `3/4 view facing right` · `side view (profile facing right)`
```
Using the attached head sheet as the exact character and style reference, draw the same man (short curly chestnut brown hair), head and short neck only, [VIEW], 9 versions in a 3x3 grid, all with exactly the same head position, size and hair; only the eyes, eyebrows and mouth change: 1 eyes closed (blink), 2 eyes half closed, 3 happy laughing, 4 angry shouting, 5 sad with eyebrows up, 6 surprised with wide eyes and open mouth, 7 suspicious side glance, 8 smug confident smirk, 9 crying with big tears. Flat colors, dark brown outline, two-tone cel shading, light from the upper left. Plain white background, 16:9, no text, no numbers.
```

### Passo 6 · Bocas (uma imagem por vista)
```
Using the attached head sheet as the exact character and style reference, draw the same man (short curly chestnut brown hair), head and short neck only, [VIEW], 10 versions in a 5x2 grid, all with exactly the same head position, size, hair and eyes; only the mouth changes: 1 closed relaxed, 2 teeth together, 3 mid open, 4 wide open, 5 small O, 6 tongue between teeth, 7 upper teeth on lower lip, 8 smile to one side, 9 sad closed, 10 slightly open. Flat colors, dark brown outline, two-tone cel shading. Plain white background, 16:9, no text, no numbers.
```

### Passo 7 · Tatuagens (referência para os closes)
```
Tattoo reference sheet of the same cartoon character, flat 2D cartoon, dark ink line art only, no skin, plain white background, each tattoo drawn flat and separated: right forearm, left forearm, neck, hands, right lower leg, left lower leg. Small mixed designs (script words, a crown, dice, clouds, a small face). No text labels.
```
