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
