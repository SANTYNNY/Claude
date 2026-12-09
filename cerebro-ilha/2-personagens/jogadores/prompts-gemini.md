# Prompts para gerar os jogadores no Gemini (traço Ilha), versão 2

## Por que a versão 1 não ficou parecida

A primeira geração do Neymar saiu como uma "caricatura genérica": cabeça pequena, rosto oval realista, nariz com narinas, linhas de bochecha e traço fino. O estilo do vídeo é outro:

| No vídeo | No resultado da versão 1 |
|---|---|
| Cabeça grande, de quinas, topo reto | Cabeça pequena e oval |
| **Mandíbula enorme e comprida que avança para a frente e termina num queixo pontudo**: é a maior parte do rosto | Queixo normal |
| **Olho amendoado com branco, íris pequena e pálpebra reta pesada** cortando o topo (olhar semicerrado) | Olho de bolinha |
| Nariz comprido e pontudo, feito com uma linha só, apontando para o lado | Nariz realista com narinas |
| Boca pequena e baixa, perto do queixo | Boca no meio do rosto |
| Pescoço fino e comprido, bem mais estreito que a mandíbula | Pescoço realista |
| Cabelo em bloco com pontas grandes e afiadas | Cabelo com mechas detalhadas |
| Contorno preto grosso e uniforme, sem detalhes internos | Traço fino, rugas e linhas de expressão |

Também corrigi a biblioteca: a maioria dos rapazes do vídeo tem olho com branco e pálpebra pesada, não olho de ponto (`02-personagens.md`).

## Como usar (o que mais ajuda)

1. **Anexe `referencia-estilo.jpg`** (6 rostos do vídeo) junto com o prompt. Com imagem de referência o Gemini acerta o traço muito melhor que só com texto. O prompt já diz para copiar só o estilo, não os personagens.
2. Gere **primeiro só a ficha** (corpo inteiro + 6 expressões).
3. Se um rosto sair bom, anexe essa imagem e peça as poses e expressões novas "same character".
4. Se ainda sair realista, acrescente no fim: `Even more stylized: bigger angular jaw, smaller mouth near the chin, heavy half-closed eyelids, thick black outline.`

## Bloco de estilo (igual para todos os jogadores)

```
Draw in the exact drawing style of the attached reference image: copy ONLY the style, do NOT copy those characters. Early-2000s TV cartoon style.
HEAD: large angular geometric head made of straight lines and sharp corners, flat top. A very long, big lantern jaw that juts forward and ends in a sharp angular chin: the jaw is the biggest part of the face. Head turned 3/4.
EYES: almond-shaped eyes with white sclera and a small iris with a black pupil. A heavy straight upper eyelid line cuts across the top of each eye, giving a cool half-lidded look by default. Short thick black eyebrows.
NOSE: long sharp triangular nose drawn with one angled line, pointing to the side. No nostrils.
MOUTH: small and placed low, close to the chin. When open: wide shape with a flat upper edge, dark red inside, pink tongue, white band of upper teeth.
EARS: simple flat shapes set far back on the head.
HAIR: one chunky solid shape with big sharp pointed spikes, almost no inner lines.
NECK AND BODY: thin long tube neck, much narrower than the jaw. Lanky teenage body 4.5 to 5 heads tall, square shoulders, thin waist, long thin limbs, angular hands with straight fingers, big flat shoes.
LINES AND COLOR: bold thick black outline with the same width everywhere, thinner inner lines. Flat solid colors only: no shading, no gradients, no highlights, no texture. No realistic details: no nostrils, no wrinkles, no cheek lines, no drawn muscles.
NOT realistic, NOT a generic caricature, NOT chibi, NOT anime.
```

---

## JOG-I03 · Neymar

```
Draw in the exact drawing style of the attached reference image: copy ONLY the style, do NOT copy those characters. Early-2000s TV cartoon style.
HEAD: large angular geometric head made of straight lines and sharp corners, flat top. A very long, big lantern jaw that juts forward and ends in a sharp angular chin: the jaw is the biggest part of the face. Head turned 3/4.
EYES: almond-shaped eyes with white sclera and a small iris with a black pupil. A heavy straight upper eyelid line cuts across the top of each eye, giving a cool half-lidded look by default. Short thick black eyebrows.
NOSE: long sharp triangular nose drawn with one angled line, pointing to the side. No nostrils.
MOUTH: small and placed low, close to the chin. When open: wide shape with a flat upper edge, dark red inside, pink tongue, white band of upper teeth.
EARS: simple flat shapes set far back on the head.
HAIR: one chunky solid shape with big sharp pointed spikes, almost no inner lines.
NECK AND BODY: thin long tube neck, much narrower than the jaw. Lanky teenage body 4.5 to 5 heads tall, square shoulders, thin waist, long thin limbs, angular hands with straight fingers, big flat shoes.
LINES AND COLOR: bold thick black outline with the same width everywhere, thinner inner lines. Flat solid colors only: no shading, no gradients, no highlights, no texture. No realistic details: no nostrils, no wrinkles, no cheek lines, no drawn muscles.
NOT realistic, NOT a generic caricature, NOT chibi, NOT anime.

CHARACTER: a cartoon caricature of Neymar Jr in this style. Tan skin. Dark brown shaved sides and a tall spiky bleached-blond tuft on top, drawn as one chunky shape with sharp points. Brown eyes. Thin dark beard only along the jawline plus a small goatee, drawn as one flat dark shape. Skinny body, narrow shoulders. Cheeky, mischievous personality.
OUTFIT: plain yellow football shirt with green V-neck collar and green sleeve cuffs, blue shorts, white socks with a green band, pink boots. Big green number 10 on the chest. No crest, no logos, no sponsor.
LAYOUT: model sheet on a plain light cream background. Left: full body standing, one hand on hip, a black and white football under his foot. Right: 6 head close-ups of the same character in a grid, labeled: 1 neutral (half-lidded eyes, mouth a small line); 2 cheeky grin (one eyebrow raised, white teeth band); 3 smug (eyelids lower, one brow up, side smirk); 4 angry shout (V-shaped brows, tiny pupils, huge open mouth); 5 shocked (big round fully white eyes with tiny pupils, high brows, small "o" mouth); 6 fake crying in pain (eyes squeezed shut, tears, wide open screaming mouth).
```

## JOG-I01 · Messi

Cole o **Bloco de estilo** e, logo abaixo, isto:

```
CHARACTER: a cartoon caricature of Lionel Messi in this style. The shortest of the cast. Light peach skin. Brown hair swept to the side as one chunky shape with sharp points. Brown eyes. Full brown beard and mustache covering the whole long jaw, drawn as one flat darker shape. Left arm fully tattooed, drawn as a flat gray-purple sleeve. Shy, calm personality.
OUTFIT: plain football shirt with light blue and white vertical stripes, navy V-neck collar, navy shorts, white socks, black boots. Big black number 10 on the chest. No crest, no logos, no sponsor.
LAYOUT: model sheet on a plain light cream background. Left: full body standing, arms relaxed, a black and white football at his foot. Right: 6 head close-ups of the same character in a grid, labeled: 1 neutral (half-lidded eyes, mouth a small line); 2 shy smile (white teeth band); 3 smug (eyelids lower, one brow up, side smirk); 4 angry shout (V-shaped brows, tiny pupils, huge open mouth); 5 shocked (big round fully white eyes with tiny pupils, high brows, small "o" mouth); 6 laughing joy (eyes closed as arcs, wide open mouth with tongue).
```

## JOG-I02 · Cristiano Ronaldo

Cole o **Bloco de estilo** e, logo abaixo, isto:

```
CHARACTER: a cartoon caricature of Cristiano Ronaldo in this style. The tallest of the cast, broad athletic shoulders, the most square and powerful lantern jaw. Tan skin. Short black hair slicked up with gel into a sharp pompadour, drawn as one chunky shape. Brown eyes. Clean shaven. Vain, confident show-off personality.
OUTFIT: plain red football shirt with dark green V-neck collar and green cuffs, dark green shorts, red socks, white boots. Big yellow number 7 on the chest. No crest, no logos, no sponsor.
LAYOUT: model sheet on a plain light cream background. Left: full body standing, chest out, hands on hips, a black and white football at his foot. Right: 6 head close-ups of the same character in a grid, labeled: 1 neutral (half-lidded eyes, mouth a small line); 2 big confident smile (one eyebrow raised, white teeth band); 3 smug (eyelids lower, one brow up, side smirk, chin up); 4 angry shout (V-shaped brows, tiny pupils, huge open mouth); 5 shocked (big round fully white eyes with tiny pupils, high brows, small "o" mouth); 6 victory scream (eyes shut, wide open mouth with tongue).
```

---

## Poses (anexe a ficha que deu certo)

- **Messi:** `Same character as the attached image, same style. Full body celebration: both arms raised, both index fingers pointing to the sky, looking up, gentle smile. Plain light cream background.`
- **Neymar:** `Same character as the attached image, same style. Full body lying on the grass, rolling and holding his shin with both hands, eyes squeezed shut, mouth wide open screaming in exaggerated pain, blue sweat drops flying. Plain light cream background.`
- **Cristiano Ronaldo:** `Same character as the attached image, same style. Full body landing after a jump: legs apart, knees slightly bent, both arms stretched down and out to the sides, chest out, eyes shut, mouth wide open shouting. Plain light cream background.`

## Correções rápidas (responda ao Gemini)

- **Rosto oval ou realista:** `Make the head more angular and cartoony: much bigger lantern jaw jutting forward, sharp chin, flat top of the head, small mouth near the chin.`
- **Olho de bolinha:** `Eyes must be almond shaped with white sclera, small iris, and a heavy straight eyelid line across the top.`
- **Sombra ou detalhe realista:** `Redo it completely flat: no shading, no nostrils, no wrinkles, thick black outline everywhere.`
- **Escudo ou marca na camisa:** `Remove every crest and logo, keep only the colors and the number.`

---

## Variações a partir de um personagem aprovado

Imagem base aprovada do Neymar: `neymar-gemini-base.jpg`.

Regras para o personagem não mudar:
1. **Anexe sempre a imagem base original**, nunca a última variação: copiar da cópia vai deformando o personagem.
2. Peça **uma variação por mensagem** e comece cada pedido com o bloco-âncora abaixo.
3. Fundo liso de uma cor só, para recortar o personagem depois.
4. Ao recortar, cubra ou peça para tirar escudos e marcas, se o vídeo for monetizado.

**Bloco-âncora (sempre no começo):**
```
Use the attached image as the character reference. Keep EXACTLY the same character: same face, same hair, same beard, same tattoos, same body proportions, same outfit colors, same drawing style, same black outline and flat colors. Remove all logos, brand marks and crests from the clothes, keep only the colors and the number 10. Full body, whole character visible from head to feet, plain flat white background, no shadow on the floor.
```

Depois do bloco, acrescente UMA linha destas:

**Ângulos (turnaround)**
- `View: front view, standing straight, arms relaxed.`
- `View: three-quarter view facing left.`
- `View: side profile facing right.`
- `View: back view, showing the number 10 on the back of the shirt.`

**Poses de jogo**
- `Pose: running fast to the right, mid-stride, arms swinging.`
- `Pose: kicking the ball hard, kicking leg high, body leaning back, ball flying.`
- `Pose: dribbling, ball at his feet, knees bent, arms out for balance.`
- `Pose: heading the ball, jumping with eyes closed.`
- `Pose: lying on the grass holding his shin, screaming in exaggerated pain.`

**Comemorações e gestos**
- `Pose: celebrating with both arms raised, mouth wide open shouting.`
- `Pose: dancing a samba step, big cheeky grin.`
- `Pose: making a heart shape with his hands.`
- `Pose: arms crossed, smug half-lidded look.`
- `Pose: pointing at the camera and laughing.`

**Expressões (só o rosto)**
```
Close-up of the head and shoulders only. Make a grid of 6 expressions of this same character, labeled: neutral, cheeky grin, smug, angry shouting, shocked, crying in pain.
```

**Bocas para dublagem (lip-sync)**
```
Close-up of the head only, same angle in every drawing. Make a grid of 6 mouth positions for lip-sync animation, everything else identical: closed (M/B/P), slightly open (E), wide open (A), round (O), teeth showing (S/T), tongue up (L).
```

---

## Messi e Cristiano Ronaldo no mesmo traço do Neymar aprovado

Anexe **duas imagens**: `referencia-estilo.jpg` e `neymar-gemini-base.jpg`. A imagem do Neymar garante que o elenco saia com o mesmo traço.

### Passo 1: imagem base

**Messi**
```
Attached: a style reference sheet and an approved character (Neymar). Create a NEW character in EXACTLY the same drawing style as the approved Neymar image: same line thickness, same flat colors, same face construction, same proportions and same level of detail. Do NOT copy Neymar's face or hair.
CHARACTER: a cartoon caricature of Lionel Messi. Shorter and slimmer than Neymar. Light skin. Brown hair swept to the side with a short fringe. Full brown beard and mustache along the jaw. Brown half-lidded eyes. Full sleeve tattoo on his left arm. Shy, calm expression with a small smile.
OUTFIT: football shirt with light blue and white vertical stripes, dark navy shorts, white socks, black boots. Number 10 on the chest. No crest, no logos, no sponsor.
Full body, standing, relaxed, pointing one index finger to the sky. Plain flat white background, no floor shadow.
```

**Cristiano Ronaldo**
```
Attached: a style reference sheet and an approved character (Neymar). Create a NEW character in EXACTLY the same drawing style as the approved Neymar image: same line thickness, same flat colors, same face construction, same proportions and same level of detail. Do NOT copy Neymar's face or hair.
CHARACTER: a cartoon caricature of Cristiano Ronaldo. Taller and more muscular than Neymar, very broad shoulders, strong square jaw. Tan skin. Short black hair styled up with gel, neat and sharp. Clean shaven. Brown confident half-lidded eyes, smug smile.
OUTFIT: red football shirt with dark green collar and cuffs, dark green shorts, red socks, white boots. Number 7 on the chest. No crest, no logos, no sponsor.
Full body, standing with hands on hips, chest out. Plain flat white background, no floor shadow.
```

### Passo 2: folhas (anexe só a imagem base aprovada do jogador)

**Poses**
```
Use the attached image as the character reference. Keep EXACTLY the same character in every drawing: same face, hair, beard, tattoos, body proportions, outfit colors, drawing style, black outline and flat colors. No logos or crests, keep only the colors and the number.
Make ONE character sheet on a plain flat white background, no floor shadows. Two rows of 4 full-body drawings, evenly spaced, whole character visible from head to feet in each one, same scale, nothing overlapping, each labeled under it:
Row 1: 1 front view standing; 2 three-quarter view facing left; 3 side profile facing right; 4 back view showing the number.
Row 2: 5 running fast; 6 kicking the ball hard; 7 [CELEBRATION]; 8 [GAG].
```
- Messi: `[CELEBRATION]` = `celebrating, pointing both index fingers to the sky` · `[GAG]` = `shy, scratching his head, looking down`
- CR7: `[CELEBRATION]` = `landing after a jump, legs apart, both arms stretched down and out, shouting` · `[GAG]` = `posing proudly, flexing his arm muscle and winking`

**Rosto**
```
Use the attached image as the character reference. Keep EXACTLY the same face, hair, beard, drawing style, black outline and flat colors in every drawing.
Make ONE sheet on a plain flat white background with head-and-shoulders close-ups, all the same size and the same angle, evenly spaced, each labeled under it:
Row 1 (expressions): neutral; big smile; smug half-lidded; angry shouting; shocked with wide eyes; [SIGNATURE].
Row 2 (mouths for lip-sync, face otherwise identical): closed M/B/P; slightly open E; wide open A; round O; teeth showing S/T; tongue up L.
```
- Messi: `[SIGNATURE]` = `shy embarrassed smile, blushing`
- CR7: `[SIGNATURE]` = `screaming in victory, eyes shut`
