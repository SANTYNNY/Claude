# 04 · Neymar sai do Barça (série em caricatura com diálogo, Linha B)

Estilo: `cerebro/1-estilo/10-linha-b-caricatura-dialogo.md` · Referência: `cerebro/5-referencias/decupagem/07-neymar-barca-psg.md`
Formato: 1920×1080, 16:9, 30 fps · Clipes de 5 s gerados por IA (imagem → vídeo), aparados na fala · corte seco.

## Regras de continuidade (valem para toda a série)
1. **Uma imagem-base por cenário.** Todo plano da cena parte dela (recorte, reenquadramento ou image2image com ela como referência). O cenário não muda dentro da cena.
2. **Uma folha fixa por personagem** (frente, 3/4, perfil). Todo plano usa a folha como referência. Mesmo rosto, mesmas tatuagens, mesma roupa na cena inteira.
3. **Sem logos reais:** cores do clube com escudo genérico (Barça: listras grená/azul, escudo redondo sem letras; Real: branco, escudo genérico dourado). Sem Nike nem patrocinador.
4. Câmera: um movimento por plano, sempre suavizado (curvas do cérebro: push-in V02, travelling V17, chegada V04, close V07). Nunca parada, nunca em velocidade constante.

## Estilo (cola em todo prompt de imagem)
`STYLE` = *2D adult-animation caricature cartoon, clean black ink outlines (~4px at 1080p), flat cel shading with 2 tones plus soft blush on cheeks and nose, hatched texture on beard and hair, expressive thick eyebrows, big head proportions (about 1:3.5), detailed painted 2D background with shallow depth of field (background softly blurred, characters sharp), cinematic lighting, 16:9, no text, no logos, no brand marks*

## Folhas de personagem (gerar 1 vez, guardar como referência)
| Código | Personagem | Prompt (+ STYLE) |
|---|---|---|
| PER-NEY | Neymar (2016) | caricature of a Brazilian footballer, slim, short dark hair with bleached blond curly top and faded sides, trimmed dark beard, small hoop earring, neck and full-sleeve arm tattoos, red-and-navy vertical striped football shirt number 11 with a plain round generic crest, navy shorts; character turnaround sheet: front, three-quarter, profile, plus 4 faces (neutral, sad, whispering, thinking), plain light grey background |
| PER-MES | Messi (2016) | caricature of an Argentine footballer, short brown hair with side part, full ginger-brown beard, calm eyes, pink lotus flower tattoo on left forearm, same striped shirt number 10; turnaround sheet + 4 faces (neutral, worried, surprised, half-smile) |
| PER-SUA | Suárez (2016) | caricature of a Uruguayan footballer, strong jaw, slightly prominent front teeth, short dark hair, light stubble, same striped shirt number 9; turnaround sheet + 4 faces (angry, indignant, mouth shut tight, sheepish) |
| PER-RM1 | Jogador do Real (genérico, não identificável) | caricature of a generic footballer in plain white kit with gold trim and generic crest, smug grin, short black hair; turnaround sheet |

## Cenários-base (gerar 1 vez cada)
| Código | Cenário | Prompt (+ STYLE, sem personagens) |
|---|---|---|
| CEN-B01 | Barcelona à noite, aérea | night aerial view of a dense European city grid with warm street lights, wide avenues with car headlights reflecting on wet asphalt, a huge fully lit oval football stadium in the center glowing white, deep navy sky, small crowds leaving |
| CEN-B02 | Placar eletrônico | giant stadium LED scoreboard at night under floodlights, blurred crowd below (o texto “BARCELONA 1 × 2 REAL MADRID · 90:00 FINAL” entra **na edição**, não no prompt: IA erra letras) |
| CEN-B03 | Gramado pós-jogo | stadium pitch at night after the final whistle, floodlights, blurred packed stands in red and navy, tunnel entrance on the right side, players walking in the distance |
| CEN-B04 | Boca do túnel | concrete players' tunnel entrance from the pitch side, cool fluorescent lights inside, warm floodlight spill on the grass |

## Cena 01 · Uma noite difícil no estádio (00:00–00:25)

| Plano | Tempo | Base | Câmera (curva) | Ação e atuação | Fala / som |
|---|---|---|---|---|---|
| 01 | 00:00–06:00 | CEN-B01 | Drone aéreo: avança sobre os prédios e desce, passa a borda da cobertura e revela o gramado (C01 push-in **V02**, 6 s: 2 clipes de 3 s com corte invisível no clarão da borda) | Carros passam, faróis refletem no asfalto, torcedores saindo | Cidade distante → torcida crescendo → assobios → **apito final** em 05:40 |
| 02 | 06:00–10:00 | CEN-B02 | Aproximação suave no placar, +15 % (C01 **V02**) | Placar 1 × 2, 90:00 FINAL. Torcida começa a vaiar | Narrador esportivo (rádio, com eco): “E termina o clássico! O Real Madrid vence o Barcelona dentro do Camp Nou!” |
| 03 | 10:00–18:00 | CEN-B03 | Travelling lateral na altura do peito, acompanhando da esquerda para a direita (C05 **V17**), 8 s em 2 clipes de 4 s | Neymar caminha para o túnel: cabeça baixa, ombros caídos, peito subindo (respiração pesada), cabelo úmido, gotas de suor, camisa amassada, olhar no chão. Fundo desfocado: Real comemorando contido, Barça desanimado. Aos 12:30 Suárez entra pela esquerda, indignado, gesticulando com as duas mãos. Aos 15:40 PER-RM1 passa por trás, sorriso de lado | 12:40 Suárez: “Inacreditável, cara! A gente perdeu pra um time que passou metade do jogo reclamando!” · 16:30 Jogador do Real: “E a outra metade fazendo gol!” |
| 04a | 18:00–21:30 | CEN-B03 | **Close** de Suárez, push-in curto +8 % (C07 **V07**) | Suárez para, fecha a cara (sobrancelhas baixas, mandíbula travada), vira a cabeça devagar para trás por cima do ombro | 18:60 Suárez: “Repete isso aqui pertinho de mim!” |
| 04b | 21:30–23:80 | CEN-B03 | Dois-planos médio, leve pull-out −8 % (C02 **V04**) | Messi encosta a mão no ombro de Suárez e o puxa, sem parar de andar. Na fala, Suárez **fecha a boca na hora** (lábios apertados, olhos arregalados) | 21:50 Messi (calmo, seco): “Luis… deixa os dentes fora disso.” |
| 04c | 23:80–25:00 | CEN-B04 | Plano médio de costas, push-in lento (C01 **V02**) | Neymar entra no túnel, pensativo, para meio segundo e olha para trás | Torcida abafada · **vinheta da série** (1 s) |

### Prompts de movimento (image → vídeo, um por plano)
- **01:** slow cinematic drone flight forward over the city toward the glowing stadium, gradually descending, passing over the upper roof edge to reveal the green pitch, cars moving on avenues, smooth ease-in-out, no shake.
- **02:** slow smooth push-in on the scoreboard, crowd slightly moving below, floodlight flicker.
- **03:** smooth lateral tracking shot at chest height following the player walking right, head down, shoulders slumped, heavy breathing, sweat drops, background players blurred; second player enters from left gesturing angrily.
- **04a:** close-up, the player stops, frowns, slowly turns his head over his shoulder, gentle push-in.
- **04b:** medium two-shot, one player puts a hand on the other's shoulder and pulls him along walking; the second clamps his mouth shut, eyes wide.
- **04c:** from behind, player walks into a concrete tunnel, pauses, glances back over his shoulder, slow push-in.

### Vozes e boca
- Gravar/gerar cada fala separada (ElevenLabs): Suárez rouco e acelerado, Messi baixo e calmo, Neymar leve, Real debochado, narrador de rádio com eco.
- Sincronia labial por IA no clipe já gerado. Meta: boca ≤ 0,1 s atrás da voz (a referência tem 0,25 s).
- Quem escuta: boca fechada, olhando para quem fala, piscando.

## Notas sobre o roteiro
- O placar 1 × 2 bate com o clássico de 2/4/2016 no Camp Nou. A saída do Neymar foi em agosto de 2017, então a série pula mais de um ano. Como é ficção, tudo bem, mas vale um letreiro “2016” no plano 02 e outro na saída.
- **Cena 02, Suárez com banana:** banana jogada ou mostrada a jogador já foi usada como ofensa racista no futebol espanhol. Mesmo sem essa intenção, os comentários vão ler assim. Sugestão: trocar por uma **cuia de chimarrão/mate** (marca dele, uruguaio) ou um sanduíche gigante. A piada “Vai ter comida?” continua igual.
