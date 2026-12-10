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
