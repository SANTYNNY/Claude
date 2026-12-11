# Movimentos: gestos, corpo, câmera

Medições em `../5-referencias/dados/*_metricas_por_quadro.csv`, uma linha por quadro com brilho, saturação, diferença para o quadro anterior, corte e movimento global da câmera (tx, ty, escala e rotação estimados por pontos ORB).

## Princípios (medidos)
1. **Animação em 2s:** ~12 desenhos por segundo, cada um segurando 2 quadros. Em falas calmas cai para 6–8 desenhos por segundo. A câmera, quando se move, se move suave a 24 qps.
2. **Corpo parado, partes vivas:** em diálogo, o tronco e as pernas não se mexem. Mexem a boca, as sobrancelhas, os olhos e **um braço** de cada vez.
3. **Pose segura (hold):** cada gesto chega em 3–4 desenhos (com uma leve passagem do ponto) e segura de 0,5 a 1,5 s.
4. **Respiração:** quase imperceptível. Na referência ela praticamente não existe, porque o personagem fica congelado entre as poses. No nosso, use um sobe-desce de 0,5% no tronco a cada 3 s para a imagem não parecer foto.

## Gestos de quem fala (GE)

| Código | Gesto | Detalhes |
|---|---|---|
| `GE01` | Dedo em riste | indicador para cima na altura do rosto. Marca o ponto da frase |
| `GE02` | Palma aberta explicando | mão sobe da cintura até o peito, palma para cima e dedos abertos |
| `GE03` | Mão no peito | "eu", sinceridade ou ofensa |
| `GE04` | Encolher de ombros | ombros sobem, as duas palmas para cima, cabeça inclinada |
| `GE05` | Apontar | braço esticado para alguém ou para a câmera, em acusação |
| `GE06` | Braços cruzados | estado de espera, julgamento ou birra |
| `GE07` | Mãos juntas (prece) | pedido ou falsa humildade (cartola, técnico) |
| `GE08` | Mãos no rosto | encantamento ou desespero |
| `GE09` | Palma "pare" | recusa |
| `GE10` | Punho cerrado | determinação ou raiva contida, na altura da cintura |
| `GE11` | Mão no ombro do outro | cumplicidade (capanga com o chefe) |
| `GE12` | Mostrar objeto | segura o objeto (livro, celular, jogo) virado para a câmera |
| `GE13` | Braços abertos (ta-dá) | apresentação e orgulho (cartelas) |
| `GE14` | Mão no queixo | pensando ou julgando |
| `GE15` | Polegar para cima | aprovação irônica |

## Movimentos de corpo (MV)

| Código | Movimento | Como é animado na referência |
|---|---|---|
| `MV01` | Entrar e sair de quadro andando | ciclo de caminhada simples de 8 desenhos em 2s, de perfil ou 3/4 |
| `MV02` | Virar a cabeça | 2 desenhos (3/4 → frente), troca seca |
| `MV03` | Sentar e levantar | 3 desenhos |
| `MV04` | Reação de susto | salto de 1 desenho com o corpo esticado e volta |
| `MV05` | Cair ou desmaiar | queda rápida de 2–3 desenhos, pernas para cima |
| `MV06` | Dança ou comemoração | ciclo de 4–6 poses repetidas, 2–3 vezes |
| `MV07` | Tremer (raiva ou choque) | alterna 2 desenhos deslocados 2–4 px, a cada quadro |
| `MV08` | Grupo reage em fila | todos trocam de pose no mesmo quadro (economia de animação) |
| `MV09` | Segurar ou pegar objeto | objeto preso à mão, sem física |
| `MV10` | Correr | ciclo de 6 desenhos, inclinado para a frente, com linhas de velocidade opcionais |

## Câmera (CA)

| Código | Movimento | Medida típica | Uso |
|---|---|---|---|
| `CA01` | **Parada** | — | 70% dos quadros. Diálogo e reação |
| `CA02` | **Push-in lento** | +4% a +10% de zoom em 3–8 s, começo e fim suavizados | confessionário, revelação, tensão |
| `CA03` | **Pull-out lento** | −4% a −10% em 3–8 s | revelar o grupo, fim de cena |
| `CA04` | Pan lateral | 5–15% da largura em 2–5 s | acompanhar alguém andando, abrir o cenário |
| `CA05` | **Chicote (whip pan)** | 0,2 s, borrão de movimento horizontal forte | transição `TR02` |
| `CA06` | Tour aéreo | grande movimento de translação sobre a mansão, 2–3 s por trecho | abertura |
| `CA07` | Zoom de impacto | +20–40% em 3–4 quadros | piada, choque, "o quê?!" |
| `CA08` | Tremor | ±4–10 px aleatório por 6–12 quadros | explosão, pancada |
| `CA09` | Plano sobre o ombro | câmera atrás de um personagem desfocado em primeiro plano | conversa a dois, confronto |
| `CA10` | Ponto de vista (POV) | mão do personagem segurando celular ou objeto | inserção |

**Enquadramentos mais usados:**
- close de peito para cima (40%)
- plano médio, da cintura para cima, com 2–3 personagens (30%)
- plano de conjunto de corpo inteiro (20%)
- plano geral do cenário (10%)

## Curvas de velocidade
Use as curvas `V01–V17` da biblioteca antiga (`../../cerebro/3-movimento/09-curvas-de-movimento.md`, código em `../../cerebro/7-motor/ferramentas/curvas.js`):
- push e pull lento → `V02` (suave nas pontas)
- chicote → `V08` (impacto)
- gesto chegando → `V04` (chegada com leve passagem do ponto)
- olhar → `V07`
- tremor → ruído
- nada de personagem ou câmera em velocidade constante
