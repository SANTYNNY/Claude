# "Adeus, Barça": cenas prontas para o Gemini + animação no Flow

Fluxo novo: **cada plano vira uma imagem pronta** (personagens já posicionados no cenário, com o ângulo de câmera, a luz e a sombra certos). Você gera essa imagem no **Gemini** e depois a anima no **Flow** (Veo) com movimento e voz. No fim, eu monto tudo: cortes, trilha, efeitos sonoros, cartelas e legenda.

Roteiro de origem: `03-ney-adeus-barca-roteiro.md` (planos P01–P50). Os códigos de câmera e curva da biblioteca (`cerebro-futebol-2d/`) estão em cada cena, traduzidos para o que o Flow entende.

---

## Como usar (passo a passo)

### No Gemini (imagem da cena)
1. **Anexe as referências** listadas em cada cena: a ficha de cada personagem que aparece e o fundo (FU-xx) que você já gerou. É isso que mantém os rostos e o cenário iguais em todas as cenas.
2. Cole o bloco **[ESTILO-CENA]** e, logo depois, o **prompt da cena**.
3. Formato **16:9**, maior resolução possível.
4. Salve com o código da cena, por exemplo `C07.png`.

### No Flow (animação)
1. Use **"Frames to Video" (quadro para vídeo)** e coloque a imagem da cena como **quadro inicial**.
2. Nas cenas marcadas com **quadro final**, gere também a segunda imagem no Gemini e use-a como quadro final. Isso deixa a ação certinha (porta abrindo, sentar, troca de roupa de pose).
3. Cole o bloco **[ESTILO-FLOW]**, o **bloco de voz** de quem fala e o **prompt de movimento** da cena.
4. Os clipes do Flow têm **8 segundos**. Cenas mais curtas eu corto na montagem; não precisa se preocupar.
5. Gere **2 ou 3 versões** de cada cena e escolha a melhor. A voz e o movimento variam bastante entre versões.

### Regras para não dar problema
- **Nomes reais:** não escreva os nomes dos jogadores nos prompts; o Gemini e o Flow podem bloquear. A aparência vem da ficha anexada.
- **Uniformes:** escudo redondo simples, sem texto e sem marcas (nada de escudo real ou logo de marca esportiva), para não ter problema de direitos ao publicar.
- **Ney:** use sempre o **Ney de cabelo cacheado escuro** das folhas de pose e das duas imagens de corpo inteiro. A ficha antiga com topete loiro **não deve ser anexada**: ela muda o rosto dele.
- **Textos na imagem** (placar, manchete, cheque, cartelas): peça a área em branco e eu coloco o texto na montagem, para não sair com letras erradas.
- **Música:** peça ao Flow só **voz e efeitos** (a trilha eu ponho na montagem, igual em todas as cenas).
- **Voz igual entre cenas:** cole sempre o mesmo bloco de voz do personagem. Se uma cena sair com voz muito diferente, gere de novo; o resto eu equalizo na montagem.

---

## Blocos para colar

**[ESTILO-CENA]** (Gemini, antes de toda cena)
```
STYLE: frame from a 2D adult animated TV comedy about football. The CHARACTERS are flat 2D caricatures: clean vector line art with uniform dark brown-black outlines, flat cel-shaded colors with one hard-edged shadow tone, slightly oversized heads, big white eyes with small black dot pupils, very expressive eyebrows. The ENVIRONMENT is a detailed 3D-rendered set with realistic global illumination, soft cast shadows, ambient occlusion, real materials and textures, and cinematic depth of field, like a high-end 3D animated film background. The 2D characters are lit by the scene light and cast soft shadows onto the 3D set. Keep every character exactly like the attached reference sheets (same face, hair, beard, body, clothes). Cinematic 16:9 composition, sharp focus on the characters. No text, no letters, no logos, no watermark, no subtitles.
```

**[ESTILO-FLOW]** (Flow, antes de toda animação)
```
Animate this exact image. Keep the 2D cartoon style exactly as it is: flat colors, the same outlines, the same faces and proportions, no morphing, no 3D characters, no realistic humans. The 3D background stays stable and consistent, with natural parallax when the camera moves. Smooth, eased cartoon acting with clear key poses, natural breathing and blinking, lip-sync on the spoken lines. Camera moves are smooth and eased, never robotic. Audio: only the dialogue and the sound effects described, no background music, no extra voices.
```

### Vozes (cole a de quem fala)

**[VOZ-NEY]**
```
NEY's voice: young Brazilian man, bright, high-pitched cartoon voice, fast and playful, a little whiny when upset, speaks Brazilian Portuguese.
```
**[VOZ-LEO]**
```
LEO's voice: soft, low and calm cartoon voice, sleepy and unbothered, speaks slowly with an Argentine Spanish accent, mixes Spanish and a little Portuguese.
```
**[VOZ-LUCHO]**
```
LUCHO's voice: dry, gravelly, deep cartoon voice, curt and stern, Spain Spanish accent, says few words with long pauses.
```
**[VOZ-PRES]**
```
PRES's voice: nasal, ceremonious elderly French gentleman, slightly pompous, speaks French.
```
**[VOZ-NARR]**
```
NARRATOR: deep, dramatic movie-trailer voice, Brazilian Portuguese, off screen.
```
**[VOZ-FIG]**
```
Supporting voices: GOSSIP is a squeaky, gossipy whisper; BIG GUY is a very deep, slow voice; REPORTER is a fast, eager Brazilian Portuguese voice; DRIVER is a polite French-accented voice.
```

### Personagens (como chamar nos prompts)
| Código | Descrição curta para o prompt | Anexar |
|---|---|---|
| NEY | the curly-haired Brazilian football star from the reference (short dark curly top, faded sides, stubble, small earrings, forearm tattoos) | poses do Ney de cabelo cacheado ou imagem de corpo inteiro |
| LEO | the short bearded Argentine star from the reference (full reddish-brown beard, sleepy half-closed eyes) | FICHA-LEO, LEO-FIGURINOS, EXP-LEO |
| LUCHO | the bald stern coach from the reference (shiny bald head, squinting glare, stubble, navy tracksuit, whistle on a cord) | FICHA-LUCHO, EXP-LUCHO |
| PRES | the tall thin elderly club president from the reference (silver hair, round gold glasses, curled black moustache, navy three-piece suit, red tie) | FICHA-PRES |
| BIG GUY / GOSSIP / LANKY / STOCKY | the Barcelona teammates from the reference sheet | FIGURANTES-BARCA |
| RIVALS | the players in white kits with gold trim from the reference | FIGURANTES-RIVAIS |
| TOWEL GUY | the chubby man with a towel turban and towel around the waist from the reference | FIGURANTE-TOALHA |
| REPORTERS | the four journalists from the reference | JORNALISTAS |
| DRIVER | the chauffeur with black cap and white gloves from the reference | MOTORISTA |

**Uniformes**
- **BARÇA-KIT:** `vertical blue (#004D98) and deep garnet (#A50044) striped shirt with gold trim on collar and sleeves, blue shorts, garnet socks, simple round crest with no text, no brand logos, number 11 on the back`
- **PSG-KIT:** `navy blue (#0E1E5B) shirt with one wide red (#DA291C) central vertical stripe edged in white, navy shorts and socks, simple round crest with no text, no brand logos, number 10`

---

## ATO 1: A derrota

### C01 · P01: Camp Nou à noite (abertura)
Referências: **FU-01**
```
GEMINI: Establishing aerial shot at night of a huge bowl-shaped football stadium full of fans in blue and garnet, bright floodlights, the pitch glowing green, a city full of lights around it, mountains and the dark sea in the background, starry sky. High-angle drone view from far away, 24mm lens, the stadium in the lower center third. Deep blue night palette with warm floodlight glow and light haze in the beams. No people visible up close.
```
```
FLOW: Slow aerial drone descent toward the stadium, easing in and slowing at the end (eased push-in). Floodlight haze shimmers, tiny camera flashes twinkle in the stands. SOUND: distant muffled crowd, wind. [VOZ-NARR] says: "Barcelona, 2017. O clube tinha o melhor trio de ataque do mundo..."
```

### C02 · P02: o telão com a derrota
Referências: **FU-02**
```
GEMINI: Close view of a giant stadium scoreboard at night, its screen dark and EMPTY (no numbers, no letters), floodlights behind it, rain-like haze in the light beams, crowd blurred below. Low angle looking up, 50mm lens, the screen filling the upper two thirds of the frame. Cold blue light, red warning glow at the edges.
```
```
FLOW: Slow push-in toward the scoreboard, then a quick punch-in zoom at the end with a small camera shake. SOUND: final whistle (three long blasts), the crowd groans. [VOZ-NARR] says: "...e um deles estava prestes a fazer a maior transferência da história."
```
> Eu ponho "BARÇA 1 x 3 MADRID 90+3'" no telão na montagem.

### C03 · P03: Ney caminha cabisbaixo, rivais comemoram ao fundo
Referências: **FU-03**, Ney (Barça), **FIGURANTES-RIVAIS**, **FIGURANTES-BARCA**
```
GEMINI: On the pitch at night after the match. Foreground, framed from the knees up on the left third: NEY in BARÇA-KIT walking toward camera right, head down, shoulders slumped, sweaty, sad eyes looking at the grass. Middle ground: two blue-and-garnet teammates (LANKY and STOCKY) walking with hands on their hips. Background, out of focus: the RIVALS in white kits celebrating, jumping and hugging. Stadium floodlights behind them create rim light on NEY. Eye-level tracking shot, 50mm lens, shallow depth of field.
```
```
FLOW: Lateral tracking shot following NEY as he walks slowly to the right with a heavy, tired walk cycle, head down, a slow sigh. Teammates walk past behind him. The rivals keep celebrating, blurred, in the background. Eased camera, gentle handheld sway. SOUND: rival fans singing far away, studs on grass, Ney sighs.
```

### C04 · P04: o túnel
Referências: **FU-04**, Ney (Barça)
```
GEMINI: Stadium players' tunnel, concrete walls, cold fluorescent lights, the bright pitch visible at the far end. NEY in BARÇA-KIT walks toward camera from the light, head down, framed from the knees up, centered, backlit silhouette edges. Eye-level, 35mm lens, strong perspective lines.
```
```
FLOW: Static camera with slight handheld sway. NEY walks slowly toward the camera until his body passes right by the lens and darkens the frame (wipe). SOUND: echoing footsteps, distant crowd fading.
```

### C05 · P05-P06: vestiário, Ney sozinho → Messi senta ao lado
Referências: **FU-05a**, Ney (pose N02), **FICHA-LEO** (com toalha), **EXP-LEO**
```
GEMINI: Empty football locker room after a defeat, wooden bench, open lockers with hanging blue-and-garnet shirts, shower area in the back, warm dim lights. NEY in BARÇA-KIT sits alone on the bench, elbows on knees, chin on his hand, staring at the floor, sad. LEO in BARÇA-KIT with a white towel around his neck stands at the right edge of frame, about to sit next to him. Medium wide shot, eye level, 35mm, both framed from the knees up, soft shadows of both on the bench and floor.
```
**Quadro final (gere também):**
```
GEMINI: Same locker room, same camera. LEO now sits on the bench next to NEY, towel around his neck, hands on his knees, looking at NEY calmly. NEY still with chin on hand, looking at the floor.
```
```
FLOW: LEO walks in from the right and sits down next to NEY in three clear steps (bends, lowers, settles); the bench dips slightly when he sits. NEY does not move, only blinks slowly. Very slow push-in. SOUND: a drop dripping from the shower, bench creak. [VOZ-LEO] LEO says: "¿Qué pasa, Ney? Perdimos, pero tranquilo... pelo menos não foi de sete."
```

### C06 · P07: close do Ney
Referências: **FU-05b**, Ney (pose N03)
```
GEMINI: Close-up of NEY in BARÇA-KIT sitting in the locker room, head and shoulders, 3/4 view facing screen left, unimpressed side glance with heavy eyelids. Background: lockers with shirts, blurred (shallow depth of field), warm dim light from above. Eye level, 85mm lens.
```
```
FLOW: Static camera with light handheld sway. NEY slowly turns his eyes, then his head, toward LEO (off screen left), deadpan. [VOZ-NEY] NEY says: "Leo... não fala de 'sete' perto de brasileiro."
```

### C07 · P08: os dois no banco
Referências: **FU-05a**, Ney (N03), Leo (L03)
```
GEMINI: Two-shot of NEY (left) and LEO (right) sitting side by side on the locker room bench, both in BARÇA-KIT, LEO with the towel on his neck. NEY looks at the floor, hesitant; LEO looks at NEY with sleepy, calm eyes. Eye level, 50mm, framed from the knees up, lockers behind, soft overhead light, their shadows on the floor.
```
```
FLOW: Slow, eased push-in. NEY rubs his hands, hesitates, then looks at LEO. LEO just breathes and blinks. [VOZ-NEY] NEY says: "Não é o jogo. Eu tô pensando em... sair do Barça."
```

### C08 · P09-P10: reação do Messi e do Ney
Referências: **FU-05b**, Leo (L04), **EXP-LEO**
```
GEMINI: Close-up of LEO in BARÇA-KIT with towel on his neck, head and shoulders, 3/4 view facing screen right, completely blank expression, sleepy half-closed eyes. Lockers blurred behind, warm dim light. Eye level, 85mm.
```
```
FLOW: Static camera. LEO stares with zero reaction and blinks slowly twice (long pause), then speaks very calmly. [VOZ-LEO] LEO says: "...Ah. ¿Sair? Aqui tienes todo. Me tienes a mí." A beat of silence, then [VOZ-NEY] NEY says off screen: "É... esse é o problema. Brincadeira! ...mais ou menos."
```

### C09 · P11: o cara da toalha ouvindo
Referências: **FU-05a**, **FIGURANTE-TOALHA**, Ney, Leo
```
GEMINI: Wide shot of the locker room. Foreground right, out of focus: NEY and LEO sitting on the bench, seen from behind at shoulder height. Background left, in focus, peeking around the shower wall: TOWEL GUY with a towel turban and a towel around the waist, eyes wide, clearly eavesdropping. Eye level, 35mm, steam from the shower, warm light.
```
```
FLOW: Quick punch-in zoom to TOWEL GUY (fast ease-in, small shake). He freezes, then pretends to look away and starts whistling innocently. [VOZ-NEY] NEY whispers: "Depois a gente conversa. Aqui as paredes têm ouvido." [VOZ-LEO] LEO says: "Mañana paso por tu casa. Llevo el mate." SOUND: innocent whistle.
```

---

## ATO 2: A casa do Ney

### C10 · P12-P13: a mansão e o Messi chegando
Referências: **FU-06**, **LEO-FIGURINOS** (casual: moletom preto, garrafa térmica e cuia)
```
GEMINI: Golden-hour exterior of a huge modern white luxury villa by the sea, palm trees, a black sports car parked on the driveway. LEO in a black hoodie and grey sweatpants has just closed the car door and walks toward the house holding a steel thermos and a mate gourd, framed from the knees up on the left third. Long warm shadows, sea sparkling in the background. Eye level, 35mm, slight low angle.
```
```
FLOW: Slow lateral pan revealing the house, eased. LEO closes the car door (thud) and walks calmly toward the front door, mate in hand. SOUND: seagulls, waves, car door thud, footsteps on stone.
```

### C11 · P14: dedo na campainha
Referências: **FU-08**, LEO-FIGURINOS
```
GEMINI: Extreme close-up of a modern doorbell on a white wall, LEO's cartoon finger (black hoodie sleeve) about to press it, warm golden light, shallow depth of field.
```
```
FLOW: Tiny push-in. The finger presses the button with a little squash. SOUND: the doorbell plays a short funky electronic melody.
```

### C12 · P15: a porta abre, Ney de headset
Referências: **FU-07a** (porta fechada) e **FU-07b** (aberta), Ney (pose N05 casa), LEO-FIGURINOS
```
GEMINI: Over-the-shoulder shot from behind LEO (black hoodie, out of focus in the left foreground) looking at a big modern front door that is OPEN. In the doorway, NEY in an oversized white t-shirt, black shorts, black cap worn backwards, black gamer headset around his neck, a game controller in his hand, huge toothy grin, waving. Warm interior light behind NEY, golden-hour light on the door. Eye level, 50mm, framed from the knees up.
```
**Quadro inicial alternativo (porta fechada):** gere a mesma imagem com a porta fechada e sem o Ney, use como quadro inicial e esta como final.
```
FLOW: The door swings open with a quick ease and NEY appears, excited, waving with the controller. [VOZ-NEY] NEY says: "LEO! Entra, entra! Tô perdendo pra um menino de 12 anos da Coreia." SOUND: door opening, video game sounds from inside.
```

### C13 · P16: Messi levanta a cuia
Referências: **FU-07b**, LEO-FIGURINOS, EXP-LEO
```
GEMINI: Reverse shot: LEO at the door in a black hoodie, framed from the knees up, centered, raising the mate gourd with a tiny satisfied smile, thermos under his arm. Background: the driveway and sea at golden hour, blurred. Eye level, 50mm.
```
```
FLOW: LEO raises the mate gourd proudly with a small eased lift. [VOZ-LEO] LEO says: "Traje el mate." [VOZ-NEY] NEY says off screen: "Você sempre traz o mate."
```

### C14 · P17: de trás do sofá, os dois sentando
Referências: **FU-09a**, Ney (casa), LEO-FIGURINOS
```
GEMINI: Living room seen from BEHIND a large sofa: the backs of NEY's head (cap backwards, headset) and LEO's head (brown hair) as they sit down, a giant TV in front of them showing a colorful football video game, big windows with the sea at dusk. Eye level, 35mm, the sofa back in the lower third, warm lamps, TV glow on their heads.
```
```
FLOW: Both drop onto the sofa (the cushions sink and bounce slightly), grab controllers and start playing. Slow, eased push-in toward the TV. SOUND: sofa thump, video game menu music and crowd from the TV.
```

### C15 · P18: frontal, o Messi olha para o Ney
Referências: **FU-09b**, Ney (N07), LEO-FIGURINOS (home, com controle)
```
GEMINI: Frontal shot from the TV's point of view: NEY (left) and LEO (right) on the sofa holding game controllers, lit by the cold blue TV glow mixed with warm lamps. NEY leans forward, tongue out, super focused on the screen. LEO sits relaxed, NOT looking at the screen, looking sideways at NEY with sleepy eyes, still pressing buttons. Trophies on shelves behind them, blurred. Eye level, 35mm, both framed from the knees up.
```
```
FLOW: Thumbs mash buttons in quick cycles. LEO keeps looking at NEY. Suddenly a goal sound, NEY jumps in disbelief. SOUND: video game announcer shouting "GOOOL!". [VOZ-NEY] NEY says: "Como você faz gol olhando pra MIM?!" [VOZ-LEO] LEO says: "Costumbre."
```

### C16 · P19: close do Ney, "a sombra"
Referências: **FU-09c**, Ney (N08)
```
GEMINI: Close-up of NEY on the sofa (left seat), cap backwards, headset on his neck, 3/4 view facing screen right, open palm raised, explaining with raised eyebrows. Background: neon-lit shelf with trophies and a framed shirt, blurred, cold TV light on his face. Eye level, 85mm.
```
```
FLOW: Slow push-in. NEY gestures with an open palm, emotional but funny. [VOZ-NEY] NEY says: "Leo, aqui eu jogo na sua sombra. A sombra na Espanha é fresquinha... mas eu quero sol."
```

### C17 · P20: close do Messi tomando mate
Referências: **FU-09d**, EXP-LEO (bebendo mate)
```
GEMINI: Close-up of LEO on the sofa (right seat), black hoodie, sipping mate through a metal straw, sleepy side glance toward screen left. Background: big window with the sea at dusk and a warm lamp, blurred. Eye level, 85mm.
```
```
FLOW: LEO sips the mate (slurping), then slowly lowers the gourd and glances sideways. [VOZ-LEO] LEO says: "Hace 40 grados afuera, Ney."
```

### C18 · P21: Ney mais sério, o bônus
Referências: **FU-09c**, Ney (N09)
```
GEMINI: Close-up of NEY on the sofa, cap backwards, now serious, looking at his phone in his hand, then up toward screen right. Same neon trophy shelf behind, blurred, TV glow. Eye level, 85mm.
```
```
FLOW: Slow push-in. NEY talks seriously, a little annoyed, eyebrows moving. [VOZ-NEY] NEY says: "E tem o dinheiro. Me prometeram um bônus e agora não querem pagar. Faz dois meses que o presidente 'analisa'."
```

### C19 · P22: "nadie paga eso"
Referências: **FU-09b**, Ney (N09), Leo (L03b rindo)
```
GEMINI: Two-shot on the sofa: NEY (left) talking with his hands, LEO (right) in the black hoodie laughing quietly through his nose with eyes closed, mate in hand. TV glow and warm lamps. Eye level, 35mm, both from the knees up.
```
```
FLOW: Static camera with slight sway. NEY explains; LEO laughs softly, shaking his head. [VOZ-NEY] NEY says: "Aí apareceu o Paris. Eles querem pagar a minha multa." [VOZ-LEO] LEO says, amused: "La multa es de 222 millones. Nadie paga eso."
```

### C20 · P23: o celular vibra
Referências: **FU-09e**
```
GEMINI: Close-up of a glass coffee table with a smartphone lying face up, its screen glowing bright pink-red and EMPTY (no text), a snack bowl and a game controller next to it, TV glow reflecting on the glass. High angle, 50mm, shallow depth of field.
```
```
FLOW: Sudden punch-in zoom on the phone; the phone vibrates and buzzes across the glass. SOUND: "bzzz, bzzz", then total silence.
```
> Eu escrevo "PARIS ❤️ chamando" na tela na montagem.

### C21 · P24: o Messi perde a calma
Referências: **FU-09d**, EXP-LEO (olhos arregalados)
```
GEMINI: Close-up of LEO on the sofa, black hoodie, eyes wide open in shock for the first time, mouth slightly open, the mate gourd slipping out of his hand, mate splashing in the air. Window and sea behind, blurred. Eye level, 85mm.
```
```
FLOW: Quick punch-in zoom with a shake. LEO's eyes pop wide, the gourd falls and the mate flies in slow motion. SOUND: dramatic shock sting, splash.
```

### C22 · P25: "acho que eu vou pro PSG"
Referências: **FU-09b**, Ney (N10), Leo (casual)
```
GEMINI: Emotional two-shot on the sofa: NEY (left) holding his phone, having just declined the call, looking down; LEO (right) puts a hand on NEY's shoulder, calm and kind. Warm lamp light, softer TV glow. Eye level, 50mm, both from the knees up.
```
```
FLOW: Slow emotional push-in. LEO puts his hand on NEY's shoulder. Pauses between the lines. [VOZ-LEO] LEO says: "¿Vos querés ir?" [VOZ-NEY] NEY says softly: "...Acho que eu vou pro PSG mesmo, Leo." [VOZ-LEO] LEO says: "Bueno. Pero me debes la revancha." [VOZ-NEY] NEY says: "Fechado."
```

---

## ATO 3: O CT

### C23 · P26: chegada ao CT
Referências: **FU-10**, Ney (N11a/b, mochila e fone)
```
GEMINI: Sunny morning at a modern football training center, several green pitches, palm trees, a low glass building. NEY in BARÇA-KIT with a black backpack and big headphones on his neck walks toward the pitches, framed from the knees up in the right third. Fresh morning light, long soft shadows, light mist. Eye level, 35mm.
```
```
FLOW: Eased pull-out revealing the training center while NEY walks in with a relaxed walk. SOUND: birds chirping, distant balls being kicked.
```

### C24 · P27: "olha o traidor"
Referências: **FU-11**, **FIGURANTES-BARCA** (GOSSIP e BIG GUY)
```
GEMINI: Training pitch with cones and balls. GOSSIP (short curly hair, white headband, number 8) and BIG GUY (huge bearded defender, number 4), both in blue-and-garnet training kits, stretching side by side. GOSSIP elbows BIG GUY and whispers, looking off screen right with a gossipy face. Eye level, 50mm, both from the knees up, morning light, shadows on the grass.
```
```
FLOW: GOSSIP nudges BIG GUY and whispers behind his hand. BIG GUY answers without moving his head. [VOZ-FIG] GOSSIP whispers: "Vixe... olha o traidor." BIG GUY says: "Shhh. Ele ainda não assinou. Por enquanto é só ex-amigo."
```

### C25 · P28: "bom dia, rapaziada"
Referências: **FU-11**, Ney (N12 acenando), FIGURANTES-BARCA
```
GEMINI: Same training pitch. NEY in BARÇA-KIT with backpack walks past in the foreground waving with a big grin; behind him GOSSIP and BIG GUY smile hugely and fakely, waving back. Eye level, 35mm, all from the knees up.
```
```
FLOW: Lateral pan following NEY as he walks past waving. The two wave back with fake smiles, and as soon as he passes, both turn their heads together to stare at him. [VOZ-NEY] NEY says: "Bom dia, rapaziada!" [VOZ-FIG] both say in sing-song: "Bom diaaa, Ney!"
```

### C26 · P29: bobinho, ninguém passa a bola
Referências: **FU-11**, Ney (N13), FIGURANTES-BARCA
```
GEMINI: Rondo drill on the training pitch: four blue-and-garnet players in a circle passing a ball (BIG GUY, GOSSIP, LANKY, STOCKY); NEY stands right in the middle with arms open, shouting for the ball, ignored. Eye level, 35mm, players from the knees up, ball in the air.
```
```
FLOW: The ball is passed around NEY three times, flying over his head; he jumps and waves, getting more desperate. [VOZ-NEY] NEY says: "Tô livre! ... TÔ LIVRE! ... Gente, eu tô LITERALMENTE no meio!" SOUND: ball kicks, birds.
```

### C27 · P30: carrinho que nem encosta, o Ney rola
Referências: **FU-11**, Ney (N14a-d), FIGURANTES-BARCA (BIG GUY)
```
GEMINI: Training pitch, wide shot. BIG GUY slides in a tackle that clearly misses NEY by half a meter; NEY is in mid-air, falling dramatically, arms flailing, face screaming. Eye level, 28mm, full bodies, grass flying.
```
**Quadro final:**
```
GEMINI: Same pitch. NEY lying on the grass holding his shin, looking straight at the camera with a calm, knowing face. BIG GUY sitting on the grass behind him, arms open in disbelief.
```
```
FLOW: NEY falls and rolls on the grass four times like a log, then stops holding his shin and looks at the camera. The camera tracks the roll. [VOZ-FIG] BIG GUY says: "Eu nem encostei!" [VOZ-NEY] NEY says calmly to camera: "Foi a força do hábito."
```

### C28 · P31: apito do Luis Enrique
Referências: **FU-12**, **FICHA-LUCHO**, EXP-LUCHO (apito)
```
GEMINI: Sideline of the training pitch, tactics board and bench behind. LUCHO in his navy tracksuit blowing a whistle hard, cheeks puffed, eyes squinting in anger, one hand on his hip, framed from the knees up, centered. Bright sun making his bald head shine. Low angle, 50mm, shallow depth of field.
```
```
FLOW: Quick punch-in zoom to his face as he blows the whistle (shake), a sparkle glints on his bald head. Then he lowers the whistle and crooks a finger to call someone. [VOZ-LUCHO] LUCHO says: "Neymar. Ven acá." SOUND: loud whistle blast, shine "ding".
```

### C29 · P32: "Sábado... banco"
Referências: **FU-12**, Ney (N13 → N15), FICHA-LUCHO
```
GEMINI: Two-shot at the sideline: NEY (left) in BARÇA-KIT, shocked, arms open; LUCHO (right) in navy tracksuit, arms crossed, cold stare. Eye level, 50mm, both from the knees up, bench and tactics board behind, sunny, shadows on the grass.
```
```
FLOW: Static with gentle sway. LUCHO talks with long pauses; NEY reacts, then points at his own chest. [VOZ-LUCHO] LUCHO says: "Sábado... banco." [VOZ-NEY] NEY says: "Banco?! Mister, eu sou o Neymar!" [VOZ-LUCHO] LUCHO says with a tiny smirk: "Por eso. Banco con almohada."
```

### C30 · P33: o celular com a manchete
Referências: **FU-12**, FICHA-LUCHO (pose do celular)
```
GEMINI: LUCHO at the sideline holding up a smartphone toward the camera, its screen bright white and EMPTY (no text), cold neutral face, framed from the waist up, centered. Training pitch blurred behind. Eye level, 50mm.
```
```
FLOW: Slow push-in toward the phone screen, then a small move back to LUCHO's face. [VOZ-NEY] NEY says off screen: "Quem te mandou isso?!" [VOZ-LUCHO] LUCHO says, flat: "Tu mamá." A long comic pause.
```
> Eu escrevo "NEY NO PSG: ACERTADO" na tela na montagem.

### C31 · P34: a bicicleta
Referências: **FU-12**, FICHA-LUCHO, EXP-LUCHO (sorrisinho), Ney (N16)
```
GEMINI: Two-shot at the sideline: LUCHO (right) with a tiny cynical smile, arms crossed; NEY (left) with both hands on his head in panic. Eye level, 50mm, from the knees up, sunny.
```
```
FLOW: LUCHO speaks calmly; NEY grabs his head in despair. [VOZ-LUCHO] LUCHO says: "Después del entrenamiento: ochenta kilómetros de bici." [VOZ-NEY] NEY says: "Mister, eu nem sei andar de bicicleta!" [VOZ-LUCHO] LUCHO says: "Lo sé."
```

---

## ATO 4: A despedida

### C32 · P35: o Messi esperando no portão
Referências: **FU-13**, Ney (N17a mochila na mão), LEO-FIGURINOS (casual com mate)
```
GEMINI: Golden sunset at the training center gate, palm trees, long orange shadows. NEY in BARÇA-KIT walks out holding his backpack by the strap, sad smile. LEO in a black hoodie leans against the open gate, arms crossed, mate in hand, waiting. Eye level, 35mm, both from the knees up, warm backlight rim on both.
```
```
FLOW: Gentle pan following NEY as he walks toward LEO and stops in front of him. SOUND: soft wind, birds at dusk.
```

### C33 · P36: o abraço
Referências: **FU-13**, Ney, Leo
```
GEMINI: Medium close shot of NEY and LEO hugging warmly at the gate at sunset, LEO's face over NEY's shoulder with eyes closed and a small warm smile, golden backlight, lens flare. Eye level, 50mm.
```
```
FLOW: Slow, eased push-in. The hug tightens with a small squeeze. [VOZ-LEO] LEO says: "Fue un placer, amigo." [VOZ-NEY] NEY says, emotional: "Vou sentir saudade, Leo." [VOZ-LEO] LEO says: "Yo también."
```

### C34 · P37: "el control se queda"
Referências: **FU-13**, LEO-FIGURINOS, EXP-LEO (sorriso maroto)
```
GEMINI: LEO at the gate at sunset, black hoodie, holding up a black game controller he just pulled out of NEY's backpack, mischievous tiny smile, framed from the knees up. NEY at the left edge, out of focus, turning back. Eye level, 50mm.
```
```
FLOW: LEO lifts the controller slowly with a sly grin. [VOZ-LEO] LEO says: "...El control se queda." [VOZ-NEY] NEY shouts off screen: "LEO!"
```

### C35 · P38: o Ney vai embora
Referências: **FU-13**, Ney (N17 de costas), Leo
```
GEMINI: Wide shot at the gate at sunset: NEY seen from behind walking away down the road into the sun, backpack in hand, long shadow; LEO in the foreground right, from behind, waving slowly. Eye level, 35mm, warm orange palette.
```
```
FLOW: Static camera; NEY walks away getting smaller, LEO waves slowly. Fade to black at the end. SOUND: wind, soft footsteps.
```

---

## ATO 5: Paris

### C36 · P39: no carro, a Torre Eiffel
Referências: **FU-14**, **FU-15**, Ney (N18, jaqueta preta), **MOTORISTA**
```
GEMINI: Inside a luxury car's back seat at sunset in Paris. NEY in a black bomber jacket sits by the window, chin resting on his hand, side smile, looking out. Through the window: Paris buildings, the river and the Eiffel Tower in warm pink-orange light, with a faint reflection on the glass. The DRIVER (black cap, white gloves) is visible in the front seat, slightly out of focus. Eye level, 35mm, warm light through the window on NEY's face.
```
```
FLOW: Paris slides past outside the window (the Eiffel Tower passes), soft car bounce, gentle push-in. [VOZ-NEY] NEY says, smiling: "Aqui o sol é meu." [VOZ-FIG] DRIVER says: "Monsieur, quer água?" [VOZ-NEY] NEY says: "Quero a camisa 10." SOUND: car engine hum, city outside.
```

### C37 · P40: o estádio de Paris à noite
Referências: **FU-16**
```
GEMINI: Aerial night view of a packed modern stadium in Paris, fans in navy and red, floodlights, red and blue smoke, fireworks bursting above, the Eiffel Tower lit in the distance. High angle, 24mm.
```
```
FLOW: Eased aerial descent toward the stadium, fireworks burst, camera flashes twinkle across the stands. SOUND: huge crowd chanting "NEY-MAR! NEY-MAR!", fireworks.
```

### C38 · P41: entrada no gramado, camisa 10
Referências: **FU-17**, Ney (N19 → N20, PSG)
```
GEMINI: On the pitch at night: NEY in PSG-KIT with number 10 walks in waving to the crowd, huge grin, framed from the knees up, slightly left of center. Background: packed stands, red and blue smoke, spotlight beams, confetti falling, and a giant stadium screen above whose display is EMPTY and dark blue. Low angle, 28mm, colorful rim lights on NEY.
```
**Quadro final:**
```
GEMINI: Same place and camera. NEY now stands centered with both arms wide open, chest out, confetti everywhere.
```
```
FLOW: Low-angle pull-out. NEY walks in waving, then opens his arms wide in triumph, confetti swirling. [VOZ-NARR] says: "222 milhões de euros. A maior transferência da história." SOUND: fireworks, roaring crowd.
```
> Eu coloco o rosto do Ney e o "10" no telão na montagem.

### C39 · P42: coletiva, o presidente
Referências: **FU-18**, Ney (N21, PSG), **FICHA-PRES**, **JORNALISTAS**
```
GEMINI: Press conference room with a navy patterned backdrop with NO logos and NO text, a long table with a white tablecloth, microphones and water bottles. Behind the table: NEY (left) in PSG-KIT, hands on the table, excited grin; PRES (right) in his navy three-piece suit, gesturing with open palms. Foreground, out of focus: the backs of the REPORTERS and a PHOTOGRAPHER raising a camera. Eye level, 50mm, both framed from the waist up behind the table, bright soft studio light.
```
```
FLOW: Slow push-in over the reporters' shoulders; camera flashes pop. [VOZ-PRES] PRES says ceremoniously: "Bienvenue, Neymar. Paris est à vous." SOUND: camera shutters clicking, flashes.
```

### C40 · P43: "nunca foi pelo dinheiro" + o cheque
Referências: **FU-18**, Ney (N22, mão no peito), FICHA-PRES (pose do papel), JORNALISTAS
```
GEMINI: Same press conference. NEY (left) with his hand on his chest, eyes half closed, noble humble face. PRES (right) looks away innocently while his hand slides a giant cheque (blank, no text) under the table. Eye level, 50mm, from the waist up behind the table.
```
```
FLOW: [VOZ-FIG] REPORTER asks off screen: "Neymar, você veio pelo dinheiro?" NEY places his hand on his chest. [VOZ-NEY] NEY says: "Não, não. Nunca foi pelo dinheiro. Eu vim por um desafio maior." Meanwhile PRES slowly slides the giant cheque down under the table, whistling innocently. SOUND: camera shutters.
```
> Eu escrevo "€ 222.000.000" no cheque na montagem.

### C41 · P44: o Messi assistindo em casa
Referências: **FU-19**, LEO-FIGURINOS (casa), EXP-LEO (olhar de lado)
```
GEMINI: LEO alone on a cozy beige sofa at night in his living room, black hoodie, mate gourd in hand, a big TV on the left whose screen is EMPTY and glowing, warm lamp. LEO slowly turns his eyes toward the camera with a judging side glance. Eye level, 35mm, from the knees up.
```
```
FLOW: Static camera. LEO watches the TV, then slowly slides his eyes to the camera, deadpan. [VOZ-LEO] LEO says: "...Desafío. Claro." Then he slurps the mate loudly.
```
> Eu coloco a coletiva na TV dele na montagem.

### C42 · P45: "e o Messi?"
Referências: **FU-18**, Ney (N21, PSG)
```
GEMINI: Medium shot of NEY alone behind the press table in PSG-KIT, smiling warmly, microphones in front of him, navy backdrop with no text, soft studio light, flashes. Eye level, 50mm, from the waist up.
```
```
FLOW: [VOZ-FIG] REPORTER asks off screen: "E o Messi?" [VOZ-NEY] NEY smiles and says: "O Leo é meu irmão. A gente ainda tem uma revanche pendente." SOUND: camera shutters.
```

---

## ATO 6: Botão e créditos

C43 (P46, cartela "SEIS ANOS DEPOIS...") eu faço na montagem; não precisa gerar.

### C44 · P47: vestiário do PSG, Ney relaxado
Referências: **FU-20**, Ney (N23, gelo no joelho)
```
GEMINI: Modern navy-and-red locker room with no logos. NEY in PSG-KIT lounges back on the bench, eyes closed, relaxed, humming, an ice pack strapped to his right knee. On the right, the door is slightly open with bright cold light. Eye level, 35mm, cool blue light, soft shadows.
```
```
FLOW: NEY bobs his head to a tune with eyes closed. The door on the right slowly creaks open and a beam of light enters. [VOZ-NEY] NEY hums: "Lá lá lá... larará..." SOUND: door creak.
```

### C45 · P48: o Luis Enrique na porta
Referências: **FU-20**, **LUCHO-PARIS** (agasalho PSG), FICHA-LUCHO
```
GEMINI: The locker room door wide open, LUCHO standing in the doorway in a navy tracksuit with a red central stripe, strong white backlight making him a dark silhouette with bright rim light, one hand on the door frame, cold stare. Low angle, 50mm, light haze.
```
```
FLOW: Quick punch-in zoom to LUCHO with a small shake. He stares, then speaks slowly. [VOZ-LUCHO] LUCHO says: "Hola, Ney." SOUND: dramatic low impact.
```

### C46 · P49: "Banco." "DE NOVO?!"
Referências: **FU-20**, Ney (N24, mãos no rosto)
```
GEMINI: Extreme close-up of NEY in PSG-KIT, both hands on his cheeks, eyes popping, mouth wide open in a scream of panic, sweat drop on his forehead. Locker room blurred behind with a reddish tint. Eye level, 85mm.
```
```
FLOW: Punch-in zoom with a strong camera shake. [VOZ-LUCHO] LUCHO says off screen: "Banco." [VOZ-NEY] NEY screams: "DE NOVO?!" SOUND: record scratch, impact.
```

### C47 · P50: créditos, o Messi com o controle
Referências: **FU-09a** ou **FU-19**, LEO-FIGURINOS (casa, com controle)
```
GEMINI: LEO alone on the sofa at night holding a game controller, tiny mischievous smile, looking at the camera, TV glow on his face, dark room. Eye level, 50mm, from the waist up.
```
```
FLOW: Slow push-in. LEO raises the controller slightly. [VOZ-LEO] LEO says: "La revancha... cuando quieras."
```

---

## Depois de gerar
Mande os clipes do Flow com o nome da cena (`C01.mp4`, `C02.mp4`...). Eu faço:
- a montagem na ordem do roteiro, com os cortes no ritmo dos vídeos de referência;
- a trilha (pizzicato, acordeão, épica, violão) e os efeitos (torcida, campainha, mate, fogos, flashes);
- os textos inseridos (placar, manchete, "PARIS ❤️", cheque, telão, cartelas e legenda);
- a equalização das vozes, para o mesmo personagem soar igual em todas as cenas;
- a conferência com a folha de contato contra os vídeos de referência.
