# Expressões, bocas e olhos

Imagem de referência: `../5-referencias/detalhes/folha-expressoes.jpg`. A sequência quadro a quadro de um confessionário está em `../5-referencias/folhas-de-contato/c01-t1e03/sheet_004.jpg` (48–60 s).

## Como as expressões mudam (medido)
- **Troca seca, em 2 quadros:** a expressão nova entra inteira de uma vez, sem interpolação longa. O desenho anterior fica parado e o próximo substitui.
- **Ordem de antecipação:** **sobrancelha** primeiro, **olhos** no quadro seguinte, **boca** por último. A cabeça inclina 3–8° junto.
- Em fala contínua, a expressão base fica e só a boca troca, a cada 2 quadros. As sobrancelhas sobem nas palavras acentuadas.
- **Piscada:** a cada 2–5 s. Olho fechado por 2–4 quadros, com 1 quadro de meio fechado na ida. Uma piscada lenta (6–8 quadros) indica desdém.
- **Olhar de lado:** só as pupilas pulam para o canto, sem virar a cabeça. Segura 12–24 quadros. É a reação muda mais usada.

## Catálogo de expressões (EX)

| Código | Nome | Sobrancelhas | Olhos | Boca | Extra | Ref. |
|---|---|---|---|---|---|---|
| `EX01` | Neutro falando | relaxadas | abertos, pupila central | visemas | gesto de mão | c01 57 s |
| `EX02` | Presunção / olhos fechados | erguidas no meio | **fechados**, pálpebra curva para baixo | sorriso de canto com dentes | queixo erguido | c01 57,6 s |
| `EX03` | Raiva contida | em V fortíssimo | semicerrados, olheiras | dentes cerrados à mostra | rugas na testa | c02 140 s |
| `EX04` | **Fúria total** | V extremo | arregalados, **veias vermelhas**, pupila minúscula | boca em arco para baixo e tremendo | **pele e fundo vermelhos** (FX) | c01 94 s |
| `EX05` | Grito apontando | V | arregalados | boca em "O" ou aberta gritando | dedo apontado para a câmera ou para alguém | c01 134 s |
| `EX06` | Desdém / encolher de ombros | uma erguida | olhar de lado | sorriso torto com dentes | ombros sobem, palmas para cima | c01 139 s |
| `EX07` | Tristeza boba | caídas para fora (forma de telhado) | abertos, olhando para cima | boca pequena ondulada | — | c01 141 s |
| `EX08` | Choque | erguidas e curvas | **fechados com força** ou arregalados | boca muito aberta, dentes de cima e língua | cabeça para trás | c01 136 s |
| `EX09` | Sorriso orgulhoso | erguidas | abertos ou fechados | sorriso enorme, duas fileiras de dentes | braços abertos, peito estufado | c01 28 s |
| `EX10` | Explicando | erguidas no meio | abertos, para o interlocutor | aberta falando | mão no peito ou palma aberta | c02 56 s |
| `EX11` | Olhar de lado (julgando) | uma reta e uma levantada | **pupilas no canto** | sorriso fechado ou linha reta | — | c02 64 s |
| `EX12` | Sorriso cínico | baixas | semicerrados, olhar de lado | sorriso torto com dentes | segura objeto e mostra | c02 150 s |
| `EX13` | Encantado | muito erguidas | abertos, brilho | boca aberta pequena "oh" | **mãos no rosto** | c03 152 s |
| `EX14` | Recusa | franzidas | olhar de lado | dentes cerrados | **palma erguida** para a câmera ("pare") | c03 191 s |
| `EX15` | Pânico | erguidas e tortas | pupilas pequenas | boca torta | mão no peito, corpo curvado | c05 300 s |
| `EX16` | Fala animada confiante | erguidas | olhar para a lente | aberta com dentes | xícara ou objeto na mão, palma aberta | c05 158 s |
| `EX17` | Vazio / sem entender | neutras e altas | olhar perdido, pupilas pequenas | boca entreaberta ou lábios grossos | bochecha rosada | c04 89 s |
| `EX18` | Gargalhada | erguidas | fechados em arco | boca enorme aberta | corpo para trás, mão na barriga | c04 263 s |
| `EX19` | Eletrocutado | arrepiadas | arregalados | dentes cerrados tremendo | contorno brilhante amarelo, alternando com raio-x de esqueleto (FX) | c04 325 s |
| `EX20` | Pós-explosão | caídas | piscando lento | boca aberta | **cabelo frito arrepiado**, fuligem no rosto e na roupa | c04 340 s |

## Bocas para sincronia labial (BO)

São 8 formas, desenhadas para cada personagem na ficha de bocas. A troca acontece a cada 2 quadros (12 qps).

| Código | Som | Forma |
|---|---|---|
| `BO-X` | silêncio | boca fechada, linha com cantos neutros (ou o sorriso da expressão) |
| `BO-A` | A, Á | bem aberta, dentes de cima visíveis, língua no fundo |
| `BO-E` | E, É, I | aberta na horizontal, as duas fileiras de dentes juntas (sorriso falado) |
| `BO-O` | O, Ó | oval vertical média, sem dentes ou só um pouco dos de cima |
| `BO-U` | U, W | pequena e redonda, lábios projetados |
| `BO-M` | M, B, P | lábios apertados (um pouco mais fechada que X) |
| `BO-F` | F, V | dentes de cima sobre o lábio de baixo |
| `BO-L` | L, T, D, N, S | entreaberta, ponta da língua visível atrás dos dentes |

**Regra:** em sílaba tônica use a forma mais aberta. Em fala rápida, pule as formas intermediárias (a referência fica 2–3 quadros em cada forma). Volte a `BO-X` em pausas de 0,3 s ou mais.

## Olhos (OL)

| Código | Estado |
|---|---|
| `OL-ABERTO` | padrão |
| `OL-MEIO` | meio fechado: piscada intermediária ou tédio |
| `OL-FECHADO` | linha curva para baixo |
| `OL-FELIZ` | arco para cima (sorriso de olhos) |
| `OL-ARREGALADO` | esclera maior, pupila menor |
| `OL-LADO-E` / `OL-LADO-D` | pupilas no canto |
