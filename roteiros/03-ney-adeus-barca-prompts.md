# "Adeus, Barça": prompts de imagem

Roteiro: `03-ney-adeus-barca-roteiro.md`. Os códigos (`FU-..`, `PO-..`) são os mesmos da decupagem.

## Como gerar (leia antes)
1. **Gere primeiro as fichas (model sheets)**, parte A. Escolha a melhor de cada personagem e use-a como **imagem de referência** (character reference / image prompt) em **todas** as poses dele. É isso que mantém o rosto igual em todas as cenas.
2. **Personagens:** cole o bloco `[ESTILO-PERSONAGEM]` antes do prompt e um bloco de fundo verde depois (`[VERDE-INTEIRO]` ou `[VERDE-JOELHO]`, como cada pose indicar).
3. **Cenários:** cole `[ESTILO-CENARIO-3D]` antes. Os cenários vêm **vazios, sem pessoas**. Eu coloco os personagens, as sombras deles no chão, os textos (placar, celular, manchete) e os efeitos.
4. **Formato:** cenários e fichas em **16:9**. Poses em **3:4 vertical** (ou 1:1 para as horizontais, como rolar no chão e o abraço). Use a maior resolução possível.
5. **Nomes reais:** alguns geradores bloqueiam nomes de pessoas reais. Por isso, os prompts descrevem a aparência sem nome. Se o seu gerador aceitar, acrescente no fim, por exemplo, "caricature of Brazilian footballer Neymar Jr. in 2017".
6. **Uniformes:** descritos pelas cores e com um escudo redondo simples, sem texto legível. Assim o gerador não recusa e não escreve letras erradas.
7. **Ninguém usa verde na roupa** (por causa do fundo chroma).
8. **Nomes dos arquivos:** salve cada imagem com o código, por exemplo `FICHA-NEY.png`, `FU-05a.png`, `PO-N02.png`.

---

## Blocos para colar

**[ESTILO-PERSONAGEM]**
```
STYLE: 2D adult animated TV comedy about football, caricature style. Clean vector line art with uniform, confident dark brown-black outlines (#231608), thinner inner lines for wrinkles, hair strands and cloth folds. Flat cel-shaded colors with exactly ONE hard-edged shadow tone, light coming from the upper left, no gradients on the character, no airbrush. Semi-realistic caricature proportions: slightly oversized head, exaggerated signature facial features, long thin arms, expressive hands. Large white eyes with small round black dot pupils, thick very expressive eyebrows, nose drawn in 3/4 with nostril line, stubble drawn as tiny dots. Crisp, clean, high-resolution TV animation frame. NOT 3D, NOT photorealistic, NOT anime, NOT chibi, no text, no watermark.
```

**[VERDE-INTEIRO]**: personagem inteiro
```
BACKGROUND: isolated character on a perfectly flat, uniform pure chroma-key green background (#00FF00), no floor, no cast shadow, no other objects, the whole figure visible and not cropped, generous margin around it.
```

**[VERDE-JOELHO]**: do joelho para cima (a maioria das poses)
```
BACKGROUND AND FRAMING: medium shot framed from the knees up, the legs simply cut by the bottom edge of the image, on a perfectly flat, uniform pure chroma-key green background (#00FF00), no floor, no cast shadow, no other objects, margin above the head and on both sides.
```

**[ESTILO-CENARIO-3D]**
```
STYLE: high-end stylized 3D animated feature film environment, rendered background plate. Physically based lighting with global illumination, a clear main light direction, crisp cast shadows and soft ambient occlusion, rich saturated but natural colors, sharp, highly detailed textures (grass blades, fabric weave, wood grain, concrete), subtle atmospheric depth. Cinematic 16:9 composition, eye-level camera unless stated, empty scene with NO people and NO characters, clear free floor space in the foreground and middle ground where characters will be added later. No text, no logos, no watermark.
```

**[UNIFORME-BARCA]**
```
football kit: shirt with vertical stripes of deep blue (#004D98) and garnet (#A50044), thin gold-yellow collar and sleeve trim, a simple round club crest with no readable text, number 11 in gold-yellow on the back, dark blue shorts, garnet socks
```

**[UNIFORME-PSG]**
```
football kit: navy blue (#0E1E5B) shirt with a wide vertical red (#DA291C) central stripe bordered by two thin white stripes, a simple round club crest with no readable text, number 10 in white on the back, navy shorts, navy socks
```

---

## A. Fichas de personagem (model sheets)

Cole `[ESTILO-PERSONAGEM]` antes. Fundo: **off-white liso** (já está no prompt). Formato 16:9.

**FICHA-NEY**
```
Character model sheet of a caricatured Brazilian football star, 25 years old: slim athletic body, 6.5 heads tall, long neck, narrow shoulders. Face: SIGNATURE FEATURE a huge bright toothy grin with very white teeth; slim oval face, light brown skin (#DDA281, shadow #B88365), short dark brown hair with faded sides and a textured top with bleached blond streaks, thin playful arched eyebrows, thin moustache and a short chin beard, small diamond stud earring in each ear, tattoos on both forearms and a small lettering tattoo on the side of the neck. Wears [UNIFORME-BARCA], black football boots. Show: full body front view, full body 3/4 view, full body back view (number 11 visible), and a large head-and-shoulders close-up in 3/4 view, neutral standing pose, mouth closed, same scale, side by side, plain off-white background, small neutral labels under each view.
```

**FICHA-NEY-FIGURINOS**: o mesmo rosto em 4 roupas
```
Outfit turnaround of the same caricatured Brazilian football star (identical face, hair and tattoos as the reference image), four full body front views side by side, same scale, plain off-white background: 1) HOME: oversized white t-shirt, black shorts, black flat-brim cap worn backwards, black gamer headset around the neck, black slide sandals with white socks. 2) TRAVEL: black bomber jacket over a white t-shirt, black jeans, white sneakers, small gold chain. 3) PARIS: [UNIFORME-PSG], black boots. 4) SIX YEARS LATER: same Paris kit, slightly fuller face, ice pack strapped to the right knee.
```

**FICHA-LEO**
```
Character model sheet of a caricatured Argentine football star, 30 years old: short and compact, 5.8 heads tall, slightly hunched shoulders, short legs. Face: SIGNATURE FEATURES a thick full reddish-brown beard and calm half-closed sleepy eyes; small round nose, brown hair short on the sides with a fringe swept to one side, gentle low eyebrows, fair skin (#F4D8C8, shadow #D0B292), full black-ink tattoo sleeve on the left arm. Wears [UNIFORME-BARCA] but with number 10, black boots, a white towel around the neck. Show: full body front view, full body 3/4 view, full body back view (number 10 visible), and a large head-and-shoulders close-up in 3/4 view, neutral calm standing pose, mouth closed, same scale, side by side, plain off-white background, small neutral labels under each view.
```

**FICHA-LEO-FIGURINOS**
```
Outfit turnaround of the same caricatured Argentine football star (identical face, beard and tattoo as the reference image), three full body front views side by side, same scale, plain off-white background: 1) CASUAL: black hoodie with the hood down, grey jogger pants, white sneakers, holding a brown gourd cup with a silver metal straw (mate) in one hand and a steel thermos under the arm. 2) HOME: same hoodie, sitting pose not needed, holding a black game controller. 3) TRAINING: blue and garnet striped kit with number 10, no towel.
```

**FICHA-LUCHO**
```
Character model sheet of a caricatured Spanish football coach, 47 years old: lean and wiry, very fit, 7 heads tall, straight military posture. Face: SIGNATURE FEATURES a clean-shaven shiny bald head with a white highlight and an intense squinting glare; strong square jaw with short grey-black stubble, sharp cheekbones, thin tight-lipped mouth, deep frown lines, tanned skin (#DDA281, shadow #B88365). Wears a dark navy (#1B2A4A) zip training jacket with thin garnet and blue trim, black training pants, black sneakers, a silver whistle on a black cord. Show: full body front view, full body 3/4 view, full body back view, and a large head-and-shoulders close-up in 3/4 view, arms crossed, mouth closed, same scale, side by side, plain off-white background, small neutral labels under each view.
```

**FICHA-LUCHO-PARIS**
```
The same caricatured bald coach as the reference image (identical face), full body front view and 3/4 view, wearing a navy blue (#0E1E5B) zip training jacket with a red (#DA291C) vertical stripe bordered in white, navy pants, white sneakers, same whistle. Plain off-white background, same scale.
```

**FICHA-PRES**: personagem original
```
Character model sheet of an ORIGINAL cartoon character, the elegant president of a Paris football club, 60 years old (not based on any real person): very tall and thin, 7.5 heads, long legs. Face: SIGNATURE FEATURES a thin black curled moustache and small round gold-rimmed glasses; long narrow face, white hair combed back, raised eyebrows, permanent polite smile, pale skin (#F4D8C8, shadow #D0B292). Wears a navy three-piece suit, red tie, white pocket square, gold watch, black shiny shoes. Show: full body front view, full body 3/4 view, full body back view, and a large head-and-shoulders close-up in 3/4 view, mouth closed, same scale, side by side, plain off-white background.
```

**FICHA-FIGURANTES-BARCA**: 4 companheiros originais
```
Lineup model sheet of four ORIGINAL cartoon football players (not based on real people), all in [UNIFORME-BARCA] with different numbers (4, 8, 14, 21), full body front view, side by side, same scale, plain off-white background: 1) "BIG GUY": giant defender, 7.5 heads, huge shoulders, thick black beard, shaved sides, permanent frown, dark skin (#593D3C). 2) "GOSSIP": short skinny midfielder, 5.5 heads, long curly brown hair held by a white headband, big curious eyes, light skin (#F4D8C8). 3) tall lanky blond player with a long neck and big ears. 4) stocky player with a buzz cut and a broken-looking nose, medium brown skin (#B18E73).
```

**FICHA-FIGURANTE-TOALHA**
```
Model sheet of an ORIGINAL cartoon football player wrapped only in a white towel around the waist, another small towel on his head, chubby, hairy chest drawn with small strokes, medium skin (#DDA281), round face with a nosy expression. Full body front view and 3/4 view, plain off-white background.
```

**FICHA-FIGURANTES-RIVAIS**
```
Lineup model sheet of four ORIGINAL cartoon football players (not based on real people) in an all-white football kit with thin gold trim and a simple round crest with no readable text, different body types, hairstyles and skin tones, full body front view, side by side, same scale, plain off-white background.
```

**FICHA-JORNALISTAS**
```
Lineup model sheet of four ORIGINAL cartoon sports journalists: a woman with a blonde bob and a red blazer holding a phone up; a bearded man with glasses holding a voice recorder; a young man with a cap and a big camera; an older bald man in a beige trench coat with a notepad. Full body front view and one back view each, same scale, plain off-white background.
```

**FICHA-MOTORISTA**
```
Model sheet of an ORIGINAL cartoon French chauffeur: middle-aged, thin moustache, black suit, black cap, white gloves. Head-and-shoulders front view, 3/4 view and back view, plain off-white background.
```

### A2. Folhas de expressões (para eu trocar as caras)

Cole `[ESTILO-PERSONAGEM]` antes. Use a ficha como referência.

**EXP-NEY**
```
Expression sheet of the same caricatured Brazilian football star as the reference image, 9 head-and-shoulders portraits in a 3x3 grid, same 3/4 angle, same size, plain off-white background, small label under each: 1 neutral talking, 2 sad looking down, 3 thoughtful hand on chin, 4 huge toothy grin, 5 explaining with raised eyebrows, 6 shocked with jaw dropped, 7 panic with hands on cheeks, 8 smug proud smile with eyes half closed, 9 side glance unimpressed.
```

**EXP-LEO**
```
Expression sheet of the same caricatured Argentine football star as the reference image, 9 head-and-shoulders portraits in a 3x3 grid, same 3/4 angle, same size, plain off-white background, small label under each: 1 calm neutral, 2 sleepy slow blink (eyes closed), 3 blank no reaction, 4 tiny mischievous smile, 5 side glance judging, 6 shocked wide eyes (the only time he loses his calm), 7 small warm smile, 8 sipping a mate gourd through a metal straw, 9 laughing quietly through the nose.
```

**EXP-LUCHO**
```
Expression sheet of the same caricatured bald coach as the reference image, 9 head-and-shoulders portraits in a 3x3 grid, same 3/4 angle, same size, plain off-white background, small label under each: 1 cold neutral glare, 2 blowing the whistle, 3 shouting, 4 tiny cynical smile, 5 one eyebrow raised, 6 squinting suspicious, 7 calling someone with a finger, 8 deadpan "no", 9 rare proud nod.
```

### A3. Folhas de bocas (para o lip-sync)

**BOCAS-NEY**, **BOCAS-LEO**, **BOCAS-LUCHO**: troque a descrição do personagem conforme a ficha.
```
Mouth chart for lip-sync of the same character as the reference image: 8 identical close-ups of the lower half of the face (nose to chin) in 3/4 view, in a 4x2 grid, plain off-white background, small label under each: X closed relaxed, A wide open "ah", E open stretched "eh", O round open "oh", U small round "oo", M lips pressed "mm", F upper teeth on lower lip "ff", L open with tongue touching the upper teeth "ll". Dark wine mouth interior (#5A1F1F), pink tongue (#E58A8A), white teeth, same outline style.
```
(Para o Leo, deixe claro: "the mouth is partly covered by the thick reddish-brown beard and moustache".)

---

## B. Cenários 3D (vazios)

Cole `[ESTILO-CENARIO-3D]` antes. Formato 16:9.

| Código | Plano | Prompt |
|---|---|---|
| `FU-01` | P01 | `Aerial night view of a gigantic football stadium in Barcelona, steep red and blue seat tiers, the roof ring glowing, powerful floodlights on, the pitch bright green inside, the city lights of Barcelona around it with the sea and mountains far away, deep blue night sky, camera high and far, looking down at 35 degrees.` |
| `FU-02` | P02 | `Inside a packed giant stadium at night, a huge rectangular digital scoreboard screen hanging high, the screen shows only a dark blue empty panel (no numbers), the crowd in the stands as soft blurred colorful shapes, floodlights flaring, camera looking up at the scoreboard.` |
| `FU-03` | P03 | `Eye-level view at the edge of a perfect striped football pitch at night inside a giant stadium, the players' tunnel entrance on the right side, the stands rising behind in soft focus, bright floodlights casting multiple crisp shadows on the grass, wide panoramic composition with lots of grass in the foreground.` |
| `FU-04` | P04 | `Concrete players' tunnel under a stadium, walls painted blue and garnet, rubber floor, cold white ceiling lights, the bright pitch visible as a glowing opening at the far end, camera in the middle of the tunnel at chest height.` |
| `FU-05a` | P05, P06, P08, P11 | `Empty football locker room, frontal wide view: a long wooden bench in the foreground center, wooden lockers behind with blue and garnet striped shirts hanging, white towels, a water bottle on the floor, showers visible through an open doorway on the right with steam, cold fluorescent light with warm spots, clean tiled floor with soft reflections.` |
| `FU-05b` | P07, P09, P10 | `Same football locker room seen closer, a tight background behind a seated person: lockers with blue and garnet shirts, one locker door half open, a towel hanging, shallow depth of field, cold fluorescent light.` |
| `FU-06` | P12, P13 | `Luxury seaside residential street at golden hour, a huge modern white mansion with large glass walls, flat roofs, palm trees and a manicured lawn, a sleek black sports car parked by the curb on the left, a stone path leading to the front door, the Mediterranean sea glimpsed behind, long warm shadows.` |
| `FU-07a` | P15, P16 | `Front entrance of the same modern white mansion, medium view: a tall dark wooden pivot door closed, a small modern video doorbell on the wall, potted plants, warm golden hour light, camera at chest height facing the door.` |
| `FU-07b` | P15, P16 | `The same entrance with the tall wooden door wide open, revealing a bright luxurious hallway inside with a marble floor and a modern chandelier, same camera, same light.` |
| `FU-08` | P14 | `Extreme close-up of a modern black video doorbell button on a white stone wall, golden hour light, shallow depth of field.` |
| `FU-09a` | P17 | `Luxury living room seen from BEHIND a large dark grey sofa: the sofa back in the foreground, a gigantic wall-mounted TV in front showing a bright generic football video game match, a game console on a low cabinet, warm evening lamps, big windows with the sea at dusk, crisp reflections on the floor.` |
| `FU-09b` | P18, P22, P25 | `The same luxury living room seen from the TV side, facing the empty large dark grey sofa (frontal view), a low glass coffee table in front with two game controllers and a phone, framed jerseys and a trophy shelf on the wall behind, warm evening lamps, flickering blue TV light on the sofa.` |
| `FU-09c` | P19, P21 | `Close background for the LEFT seat of the same sofa: dark grey cushions, a trophy shelf and a neon sign shape (no text) on the wall behind, shallow depth of field, warm lamp light from the left and blue TV light from the front.` |
| `FU-09d` | P20, P24 | `Close background for the RIGHT seat of the same sofa: dark grey cushions, a big window with the sea at dusk behind, a floor lamp, shallow depth of field, blue TV light from the front.` |
| `FU-09e` | P23 | `Close-up of the glass coffee table top: a black smartphone lying face up with a plain bright screen, a game controller next to it, a bowl of snacks, shallow depth of field, blue TV light.` |
| `FU-10` | P26 | `Football club training ground in the morning: modern low glass building, parking area, several perfect green training pitches with small goals and white fences, trees, low warm sun, long shadows, light morning haze.` |
| `FU-11` | P27–P30 | `Eye-level view of a training pitch in the morning: orange cones, mannequins, balls scattered, a small goal, a fence and trees behind, low warm sun from the left, crisp long shadows on the grass, wide composition with free grass in the foreground.` |
| `FU-12` | P31–P34 | `The side of a training pitch: a coach's area with a tactics board on wheels, a bench with water bottles, a ball bag, the training building behind in soft focus, morning sun.` |
| `FU-13` | P35–P38 | `Exit gate of the training ground at sunset: a modern metal gate open, a short road leading away, palm trees and a lamp post, intense orange and pink sky, very long warm shadows.` |
| `FU-14` | P39 | `Interior of the back seat of a luxury black car, view from inside facing the right side window, cream leather seat, the window glass empty and transparent (pure flat chroma green #00FF00 outside the glass so the outside can be replaced), soft evening light inside.` |
| `FU-15` | P39 | `Wide panoramic view of Paris at sunset from a moving car on a boulevard along the Seine, the Eiffel Tower in the middle distance glowing golden, Haussmann buildings, trees, warm pink sky, extra-wide composition, slight motion feeling.` |
| `FU-16` | P40 | `Aerial night view of a packed modern football stadium in Paris, the stands full of tiny lights from phones, red and blue lights, floodlights on, the Paris skyline with the Eiffel Tower lit in the distance.` |
| `FU-17` | P41 | `Low-angle view from the pitch of a packed stadium at night, a giant screen showing a bright empty blue panel, red and blue smoke and stage lights, confetti in the air, the crowd as soft blurred shapes, grass in the foreground.` |
| `FU-18` | P42, P43, P45 | `Press conference room: a long table with a white cloth, four microphones on stands and two water bottles, two empty chairs behind it, a navy blue backdrop wall with a repeating abstract geometric pattern (no text, no logos), bright soft TV lighting, rows of empty chairs in the foreground.` |
| `FU-19` | P44 | `Cozy living room of a quiet family house at night: a beige sofa facing the camera, a big TV on the left side of the frame with a plain bright screen, a thermos and a mate gourd on the side table, warm lamp light.` |
| `FU-20` | P47–P49 | `Modern football locker room in navy blue and red tones, frontal view: a padded bench in the foreground, lockers with navy shirts, a door on the right side slightly open with bright white light coming through, dramatic contrast.` |

---

## C. Poses dos personagens

Cole `[ESTILO-PERSONAGEM]` antes e o bloco de fundo indicado depois. Anexe a **ficha** do personagem como referência.
`J` = `[VERDE-JOELHO]` · `I` = `[VERDE-INTEIRO]`.

### NEY: uniforme do Barça (anexe FICHA-NEY)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-N01a` | P03, P04 | J | `The caricatured Brazilian star from the reference in [UNIFORME-BARCA], walking slowly to the right in 3/4 side view, head down, shoulders dropped, arms hanging, sweaty, sad expression looking at the ground, left leg forward.` |
| `PO-N01b` | P03, P04 | J | `Same as before, walking to the right, head down, sad, right leg forward, arms swapped (second frame of the walk cycle).` |
| `PO-N02` | P05 | I | `The same character in [UNIFORME-BARCA] sitting on a bench (bench not drawn, seated pose), elbows on knees, chin resting on one hand, staring at the floor, thoughtful and sad, front view slightly from the left.` |
| `PO-N03` | P07, P08 | I | `The same character seated, turning his head to his left to look at someone beside him, slightly annoyed eyebrows, mouth closed, hands between his knees.` |
| `PO-N04` | P10 | I | `The same character seated, awkward grin, scratching the back of his head with one hand, looking to his left.` |
| `PO-N11a` | P26 | J | `The same character in [UNIFORME-BARCA] walking forward towards the camera in 3/4 view, big black headphones around the neck, a black backpack on one shoulder, relaxed, left leg forward.` |
| `PO-N11b` | P26 | J | `Same, right leg forward (second frame of the walk).` |
| `PO-N12` | P28 | J | `The same character walking to the right, waving with one hand, huge toothy grin, "good morning" attitude, backpack on one shoulder.` |
| `PO-N13` | P29 | J | `The same character standing, arms wide open asking for the ball, shouting, frustrated eyebrows, front view.` |
| `PO-N14a` | P30 | I (1:1) | `The same character falling sideways, whole body horizontal in the air, arms and legs flailing, exaggerated pain face.` |
| `PO-N14b` | P30 | I (1:1) | `The same character rolling on the ground, curled up, seen mid-roll, back facing the viewer.` |
| `PO-N14c` | P30 | I (1:1) | `The same character rolling, belly up, legs in the air, dramatic.` |
| `PO-N14d` | P30 | I (1:1) | `The same character lying on his side on the ground holding his shin with both hands, looking straight at the viewer with a calm, shameless face.` |
| `PO-N15` | P32 | J | `The same character in [UNIFORME-BARCA], indignant, pointing at his own chest with both thumbs, eyebrows up, mouth open mid-sentence, 3/4 view facing right.` |
| `PO-N16` | P33, P34 | J | `The same character shocked, jaw dropped, both hands on his head, 3/4 view facing right.` |
| `PO-N17a` | P35, P38 | J | `The same character in [UNIFORME-BARCA] walking to the right holding a small black backpack by its handle in one hand, sad half smile, golden hour feeling, left leg forward.` |
| `PO-N17b` | P35, P38 | J | `Same, right leg forward. Also make a BACK VIEW version walking away (number 11 visible).` |

### NEY: casual em casa (anexe FICHA-NEY e FICHA-NEY-FIGURINOS, roupa 1)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-N05` | P15 | J | `The caricatured Brazilian star in his HOME outfit (white oversized t-shirt, backwards black cap, gamer headset around the neck) standing in a doorway pose, one hand holding the door edge (door not drawn), a black game controller in the other hand, huge excited toothy grin, front view.` |
| `PO-N06a` | P17 | J | `BACK VIEW of the same character in his home outfit, standing, about to sit down, controller in hand, head turned slightly to the right.` |
| `PO-N06b` | P17 | J | `BACK VIEW of the same character halfway sitting down, knees bent, body lowering.` |
| `PO-N06c` | P17 | J | `BACK VIEW of the same character seated, only head, cap and shoulders visible above an imaginary sofa line, holding the controller up in front of him.` |
| `PO-N07` | P18 | J | `The same character seated (seat not drawn), front view, playing a video game intensely, controller held with both hands, tongue out, eyes focused forward, leaning in.` |
| `PO-N08` | P19 | J | `The same character seated, front 3/4 view facing right, explaining with an open palm, eyebrows raised, honest expression.` |
| `PO-N09` | P21, P22 | J | `The same character seated, 3/4 view facing right, more serious, counting on his fingers, slight frown.` |
| `PO-N10` | P25 | J | `The same character seated, 3/4 view facing right, holding a phone and pressing "decline" with his thumb, sad thoughtful look at the TV.` |

### NEY: carro, Paris e o final (anexe FICHA-NEY e FICHA-NEY-FIGURINOS)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-N18` | P39 | J | `The caricatured Brazilian star in his TRAVEL outfit (black bomber jacket), seated, head-and-shoulders, RIGHT PROFILE looking out of a window to the right, chin on hand, small confident half smile.` |
| `PO-N19` | P41 | J | `The same character in [UNIFORME-PSG], walking forward, low camera angle, waving to a crowd, big smile.` |
| `PO-N20` | P41 | J | `The same character in [UNIFORME-PSG], arms wide open like a star, head up, huge toothy grin, low camera angle, front view.` |
| `PO-N21` | P42, P45 | J | `The same character in [UNIFORME-PSG] seated at a table (table not drawn, framed from the waist up), hands together on the table, talking, friendly smile, front view.` |
| `PO-N22` | P43 | J | `The same character in [UNIFORME-PSG] seated, framed from the waist up, one hand on his chest, smug proud smile with eyes half closed, front view.` |
| `PO-N23` | P47 | J | `The same character six years older in [UNIFORME-PSG], seated relaxed, leaning back, ice pack on his right knee, eyes closed humming, front view.` |
| `PO-N24` | P49 | J | `The same character older in [UNIFORME-PSG], seated, panic, both hands on his cheeks, mouth wide open screaming, eyes huge, front view.` |

### LEO (anexe FICHA-LEO; para as roupas casuais, também FICHA-LEO-FIGURINOS)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-L01` | P06 | J | `The caricatured Argentine star from the reference in [UNIFORME-BARCA] with number 10, walking to the left in 3/4 view, white towel around the neck, calm sleepy face.` |
| `PO-L02a` | P06 | I | `Same character standing next to an imaginary bench, starting to sit, looking down at the seat.` |
| `PO-L02b` | P06 | I | `Same character halfway sitting down, knees bent, one hand reaching down for support.` |
| `PO-L02c` | P06 | I | `Same character seated, hands on his knees, relaxed, 3/4 view facing left.` |
| `PO-L03` | P08, P09 | I | `Same character seated, 3/4 view facing left, talking calmly, tiny gesture with one hand.` |
| `PO-L03b` | P22 | J | `The same character in his CASUAL black hoodie, seated, 3/4 view facing left, laughing quietly through his nose, eyes closed, holding the mate gourd.` |
| `PO-L04` | P09 | I | `Same character seated, 3/4 view facing left, completely blank expression, no reaction at all, eyes half closed.` |
| `PO-L05` | P13 | J | `The same character in his CASUAL black hoodie, standing in profile facing left, closing a car door with one hand (door not drawn), a steel thermos under the other arm.` |
| `PO-L06a` | P13 | J | `The same character in the black hoodie walking to the right, mate gourd in one hand, thermos under the arm, left leg forward.` |
| `PO-L06b` | P13 | J | `Same, right leg forward.` |
| `PO-L07` | P14 | I | `Close-up of a fair-skinned hand with a black hoodie sleeve, index finger extended pressing forward as if pressing a doorbell, side view.` |
| `PO-L08` | P16 | J | `The same character in the black hoodie, front view, raising the mate gourd slightly with a tiny smile.` |
| `PO-L09a` | P17 | J | `BACK VIEW of the same character in the black hoodie, standing, about to sit.` |
| `PO-L09b` | P17 | J | `BACK VIEW of the same character halfway sitting down.` |
| `PO-L09c` | P17 | J | `BACK VIEW of the same character seated, only head and shoulders visible above an imaginary sofa line.` |
| `PO-L10` | P18 | J | `The same character in the black hoodie, seated, front view, holding a game controller casually, NOT looking at the screen but looking to his right with a bored face.` |
| `PO-L11` | P20 | J | `The same character in the black hoodie, seated, 3/4 view facing left, sipping mate through the metal straw, judging side glance.` |
| `PO-L12` | P24 | J | `The same character in the black hoodie, seated, SHOCKED for the first time, eyes wide, beard bristling, the mate gourd flying out of his hand, liquid splashing.` |
| `PO-L13` | P25 | J | `The same character in the black hoodie, seated, 3/4 view facing left, one arm reaching out to the left as if placing his hand on a friend's shoulder, warm small smile.` |
| `PO-L14` | P35 | J | `The same character in [UNIFORME-BARCA] number 10, leaning against something (not drawn), arms crossed, mate gourd in one hand, waiting, calm.` |
| `PO-L15` | P37, P50 | J | `The same character in [UNIFORME-BARCA] number 10, front view, holding up a black game controller with one hand next to his face, mischievous little smile.` |
| `PO-L16` | P38 | J | `The same character in [UNIFORME-BARCA] number 10, waving goodbye, gentle smile, 3/4 view facing right.` |
| `PO-L17` | P44 | J | `The same character in the black hoodie, seated on a sofa (not drawn), front view, mate in hand, looking sideways straight at the viewer with an unimpressed judging look.` |
| `PO-L18` | P45 | J | `The same character in the black hoodie, seated, playing a video game alone, tiny satisfied smile.` |

### LUCHO (anexe FICHA-LUCHO)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-LE01` | P31 | J | `The caricatured bald coach from the reference, standing, blowing the whistle hard, cheeks puffed, intense glare, bald head shining, front view.` |
| `PO-LE02` | P31 | J | `Same coach calling someone with his index finger, cold glare, 3/4 view facing left.` |
| `PO-LE03` | P32 | J | `Same coach, arms crossed, saying one word, deadpan, 3/4 view facing left.` |
| `PO-LE04` | P33 | J | `Same coach holding a smartphone and turning its screen towards the viewer on the left (screen pure flat green #00FF00), deadpan.` |
| `PO-LE05` | P34 | J | `Same coach with a tiny cynical smile, one eyebrow raised, arms crossed, 3/4 view facing left.` |
| `PO-LE06` | P48 | J | `The same coach (anexe FICHA-LUCHO-PARIS) in the navy Paris training jacket, standing in a doorway pose, strong backlight from behind making a bright rim around him, tiny cynical smile, front view.` |

### PRESIDENTE (anexe FICHA-PRES)

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-PRES01` | P42 | J | `The original tall elegant club president from the reference, seated at a table (not drawn, framed from the waist up), hands open in welcome, polite smile, 3/4 view facing left.` |
| `PO-PRES02` | P43 | J | `Same president seated, discreetly sliding a giant blank white cheque (no text) down below the table with one hand, innocent smile looking away.` |

### Figurantes e duplas

| Código | Plano | Fundo | Prompt |
|---|---|---|---|
| `PO-FR-comemora` | P03 | I | `Group of four ORIGINAL cartoon players in an all-white kit (anexe FICHA-FIGURANTES-RIVAIS) celebrating, jumping and hugging, arms up.` |
| `PO-FB-andando` | P03 | J | `Three ORIGINAL cartoon players in [UNIFORME-BARCA] (anexe FICHA-FIGURANTES-BARCA) walking to the right in a line, heads down, sad.` |
| `PO-FT-ouvindo` | P11 | J | `The ORIGINAL chubby player wrapped in a towel (anexe FICHA-FIGURANTE-TOALHA), peeking from behind something, eavesdropping, then whistling innocently with eyes looking up.` |
| `PO-FB2-cutuca` | P27 | J | `The ORIGINAL "BIG GUY" and "GOSSIP" players (anexe FICHA-FIGURANTES-BARCA) side by side, stretching; GOSSIP elbows BIG GUY and whispers with a hand next to his mouth, both looking to the right with suspicious faces.` |
| `PO-FB2-sorriso` | P28 | J | `The same two players with huge fake smiles, waving, front view.` |
| `PO-FB2-viram` | P28 | J | `The same two players turning their heads together to the right, following someone with judging side glances.` |
| `PO-FB-rondo` | P29 | J | `Three ORIGINAL players in [UNIFORME-BARCA] in a circle passing the ball, deliberately ignoring someone, whistling, looking away.` |
| `PO-FB1-carrinho` | P30 | I (1:1) | `The ORIGINAL "BIG GUY" player sliding on the grass in a slide tackle, then a second version standing with both hands up, innocent face "I didn't touch him".` |
| `PO-FJ-costas` | P42 | J | `BACK VIEW of three ORIGINAL journalists (anexe FICHA-JORNALISTAS) seen from behind, holding up phones and voice recorders, heads and shoulders only.` |
| `PO-FJ1` | P43 | J | `The ORIGINAL blonde journalist in a red blazer standing, raising her hand with a phone, asking a question, front view.` |
| `PO-ABRACO` | P36 | J (1:1) | `The caricatured Brazilian star in [UNIFORME-BARCA] number 11 and the caricatured Argentine star in [UNIFORME-BARCA] number 10 (use both model sheets) hugging warmly, side view, the Brazilian taller, both eyes closed, emotional small smiles, the Brazilian holding a small backpack.` |
| `PO-MOTORISTA` | P39 | J | `The ORIGINAL French chauffeur (anexe FICHA-MOTORISTA) seen from behind the driver's seat at 3/4, turning his head to the back, polite smile.` |

---

## D. Ordem sugerida
1. Fichas: `FICHA-NEY` → `FICHA-NEY-FIGURINOS` → `FICHA-LEO` → `FICHA-LEO-FIGURINOS` → `FICHA-LUCHO` (+ Paris) → `FICHA-PRES` → figurantes.
2. Folhas de expressões e de bocas do Ney, do Leo e do Lucho.
3. Cenários 3D `FU-01` a `FU-20`.
4. Poses, ato por ato.

Se quiser testar antes, **comece pelo Ato 2** (casa do Ney). Ele precisa de `FICHA-NEY`, `FICHA-NEY-FIGURINOS`, `FICHA-LEO`, `FICHA-LEO-FIGURINOS`, `FU-06` a `FU-09e`, `PO-N05` a `PO-N10` e `PO-L05` a `PO-L13`. Com isso eu monto um pedaço de cerca de 1 minuto com lip-sync, sentar no sofá e os contraplanos.
