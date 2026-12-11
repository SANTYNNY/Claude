# Modelos de prompt (reutilizáveis em qualquer episódio)

Exemplo completo em uso: `../../roteiros/02-mansao-dos-craques-ep01-prompts.md`.

## Bloco de estilo (fim de todo prompt)
```
STYLE: 2D adult animated TV sitcom about football, caricature style. Clean vector line art with uniform, confident dark brown-black outlines (#231608), thinner inner lines for wrinkles, hair strands and cloth folds. Flat cel-shaded colors with exactly ONE hard-edged shadow tone, no gradients on characters, no airbrush. Semi-realistic caricature proportions: slightly oversized head, long thin arms and legs, expressive hands. Large white eyes with small round black dot pupils, thick very expressive eyebrows, nose drawn in 3/4 with nostril line, stubble drawn as tiny dots. Crisp, clean, high-resolution TV animation frame. NOT 3D, NOT photorealistic, NOT anime, NOT chibi, no text unless specified, no watermark.
```

## Bloco de fundo verde (poses e fichas)
```
BACKGROUND: isolated character on a perfectly flat, uniform pure chroma-key green background (#00FF00), no floor, no cast shadow, no other objects, the whole character visible and not cropped, generous margin around the figure.
```

## Molde: ficha de personagem
```
Character model sheet of an original cartoon [função] named [nome]: [corpo: altura em cabeças, tipo físico]. [rosto: formato, TRAÇO DOMINANTE (his signature feature), cabelo, sobrancelhas, olhos, nariz, pele com hex]. Wears [figurino com cores hex, clube fictício, número, calçado, acessórios]. Show: full body front view, full body 3/4 view, full body back view, and a large head-and-shoulders close-up in 3/4 view, neutral standing pose, mouth closed, same scale, side by side.
```

## Molde: folha de bocas
Use a mesma da Etapa 2 do exemplo (grade 4x3: 8 bocas + 4 estados de olhos).

## Molde: fundo
```
[tipo de plano] of [lugar], camera at [altura: standing chest height / seated eye level / high aerial], [direção: straight-on / looking along...]. [5–10 objetos com cores e piadas visuais]. [luz e hora]. Plenty of empty floor space for characters. Empty scene, no people, no characters.
```

## Molde: pose
```
Use the attached character sheet as the exact reference: same face, hair, body proportions, outfit and colors. [enquadramento: full body / waist-up portrait seated / extreme close-up], [ângulo: 3/4 view facing left/right, front, side], [ação e gesto com o código GE], [expressão EX em palavras], mouth closed.
```

**Regras:**
- Uma pose = um gesto principal.
- Boca fechada para eu sincronizar a fala.
- O ângulo da pose deve casar com a câmera do fundo onde ela vai entrar.
