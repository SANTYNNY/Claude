# Prompts: corpo padrão e vistas de frente, lado e costas (estilo CH-)

**Ideia:** um corpo padrão serve para todos os jogadores. Ele tem esqueleto, poses e escala real (ver `10-boneco-articulado.md`). Para cada jogador só se gera **a cabeça nas 4 vistas**, com expressões e bocas. Pele, altura, porte, chuteira, tatuagens e uniforme são ajustados na edição.

## Regras para todas as imagens
- Fundo **branco liso**, uma figura por vista, todas **na mesma altura e alinhadas** (pés na mesma linha, topo da cabeça na mesma linha).
- **Folha de giro** (turnaround): as vistas lado a lado na ordem frente · 3/4 · lado · costas.
- **Braços abaixados e um pouco afastados do corpo**, mãos abertas e pernas paralelas, um pouco abertas. Nenhuma parte encostando em outra: é isso que deixa recortar as partes.
- Mesmo estilo dos personagens atuais: 2D chapado, contorno grosso castanho-escuro, sombreamento de 2 tons, cabeça grande de desenho.
- Sem texto, sem número, sem logo, sem patrocínio.
- Gere em formato largo (16:9 ou 21:9) e com a maior resolução possível.

## 1 · Corpo padrão (gerar UMA vez)
Anexe como referência um corpo atual (ex.: `videos/saida-neymar/arte/ney_barca_corpo_00.png`), para manter traço e proporção.
```
Character turnaround sheet of a generic cartoon football player body, same drawing style and proportions as the reference:
flat 2D cartoon, thick dark brown outline, two-tone cel shading, big cartoon head proportions.
Four views side by side on a plain white background, all aligned at the same height: front view, 3/4 view, side view (profile facing right), back view.
Neutral A-pose: arms down and slightly away from the body, open hands, legs straight and slightly apart, nothing touching.
Plain white short-sleeve football shirt, plain white shorts, plain white socks, plain white boots, no collar details,
no crest, no numbers, no text, no logos. Bald smooth head with no face features, no hair, no tattoos, medium skin tone.
```
**Mãos extras** (mesma imagem ou outra): peça as mãos nas formas de que o boneco precisa.
```
Same cartoon style, a sheet of separate cartoon hands on plain white background, thick dark brown outline, two-tone cel shading:
open palm, fist, pointing finger, thumbs up, relaxed hand, hand holding a phone, each shown from front and side.
```

## 2 · Cabeça de cada jogador (gerar por jogador)
Anexe **a cabeça de frente que já existe** do jogador (ex.: `neymar_expressoes.jpg`), para manter o rosto igual.
```
Character head turnaround sheet of the same cartoon character as the reference, same face, same hair, same drawing style:
flat 2D cartoon, thick dark brown outline, two-tone cel shading. Head and neck only, plain white background,
four views side by side aligned at the same height: front view, 3/4 view, side view (profile facing right), back view (back of the head).
Neutral expression, mouth closed, eyes open. Same hairstyle and hair color in every view. No text.
```
- **Expressões e bocas na vista de 3/4 e de lado:** use as mesmas folhas que você já gerou de frente, mas troque "front view" por **"3/4 view"** e depois por **"side view (profile facing right)"**:
  - 6 expressões: neutro, feliz, bravo, surpreso, triste, rindo;
  - 10 bocas.
- A vista de costas não precisa de expressão nem de boca.

### Trechos para pôr no fim do prompt de cabeça
| Jogador | Trecho |
|---|---|
| Neymar | short curly bleached blond hair on top with dark faded sides, thin beard, small diamond stud earring in the left ear, neck tattoos |
| Messi | short brown hair swept to the side, full brown beard, calm eyes |
| Jogador novo | descreva o cabelo (corte e cor), a barba, os brincos e as tatuagens do pescoço |

## 3 · Tatuagens (por jogador, se tiver)
Mande **fotos reais dos braços, das pernas e do pescoço**, ou gere a folha abaixo:
```
Same cartoon style, a reference sheet of the tattoos of the same character as the reference, drawn flat on plain white background:
right arm sleeve, left arm sleeve, right leg, left leg, neck, each shown as a separate flattened piece, dark ink lines only, no skin shading.
```
Eu recorto cada tatuagem e aplico como adesivo na parte certa do boneco. Ela acompanha o braço ou a perna em todas as vistas e poses.

## 4 · O que eu ajusto na edição (não precisa gerar)
| Item | Como |
|---|---|
| Tom de pele | troca de cor com o sombreado mantido |
| Altura e porte (baixo, alto, forte, magro) | números da ficha do jogador |
| Uniforme do clube | cores do `uniformes.json` aplicadas no corpo branco padrão |
| Cor da chuteira e meião | troca de cor |
| Escudo real | colado na edição (ver `prompts-uniformes.md`) |

## 5 · Checklist antes de me mandar
- [ ] As 4 vistas na mesma altura, pés na mesma linha.
- [ ] Braços sem encostar no corpo, pernas sem encostar uma na outra.
- [ ] Fundo branco liso, sem sombra no chão.
- [ ] O rosto é o mesmo nas 4 vistas (cabelo, barba, brinco).
- [ ] Nada de texto, número ou logo.
