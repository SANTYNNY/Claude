# Referências 06–10: câmera mais ousada e fundo mais vivo

Cinco vídeos enviados pelo usuário em 20/12/2026. Eles foram enviados para melhorar três coisas:
- o movimento e a câmera;
- o realismo e a cor do fundo;
- a luz, a sombra e o sol.

As folhas de contato (2 quadros/s) estão em `folhas-de-contato/<pasta>/` e os quadros-chave (1 a cada 2 s) em `quadros-chave/<pasta>/`. Estes vídeos entram em `comparar_referencia.py` junto com os de 01 a 05.

| # | Pasta | Assunto | Duração |
|---|---|---|---|
| 06 | `06-maquinas-de-premio` | jogo de máquinas no Japão: rua de neon à noite e salão de máquinas | 45,1 s |
| 07 | `07-microondas-acidental` | a invenção do micro-ondas: laboratório, escritório de madrugada, reunião ao pôr do sol | 52,3 s |
| 08 | `08-arvore-venenosa` | árvore venenosa na praia: dia, tempestade, noite, raio-x, câmera térmica | 68,2 s |
| 09 | `09-sino-do-tumulo` | sino no túmulo: corte de terra, cidade na neve, interior ao luar | 59,6 s |
| 10 | `10-bilhete-premiado` | bilhete de loteria: loja, escritório de prêmios, sonho ao luar | 57,8 s |

## Medidas (média dos quadros-chave)
| Vídeo | Brilho | Saturação | Contraste |
|---|---|---|---|
| 06 | 0,34 | 0,51 | 0,21 |
| 07 | 0,44 | 0,33 | 0,20 |
| 08 | 0,46 | 0,50 | 0,18 |
| 09 | 0,41 | 0,53 | 0,19 |
| 10 | 0,51 | 0,44 | 0,21 |

Em média são **mais saturados** que os de 01 a 05 (0,46 contra 0,39) e têm contraste um pouco menor. A cor forte vem do fundo. Os personagens continuam chapados e brancos.

## O que eles fazem com a câmera (vira C16–C25 em `3-movimento/04-movimentos.md`)
| Técnica | Onde aparece |
|---|---|
| **Lente bem aberta (70–85°) e câmera baixa**, com perspectiva forte. Linhas do teto e do chão correm para o centro | 06 · 5–10 s (corredor de máquinas com luzes no teto); 07 · 2–5 s (túnel do laboratório); 09 · 18 s (rua na neve, ponto de fuga central) |
| **Primeiro plano desfocado**: objeto a menos de 1 m da câmera (gato, bicicleta, garrafa, ombro) fica borrado e o personagem fica nítido | 06 · 29–37 s (beco: gato e bicicleta na frente); 07 · 12–17 s (máquina borrada na frente do personagem) |
| **Fundo desfocado no close** (pouca profundidade de campo) | 08 · 21–24 s (folha com seiva em fundo azul borrado); 07 · 31 s |
| **Drone que mergulha ou sobe**: da vista aérea da cidade ou da ilha até a rua | 06 · 2–4,5 s (cidade de neon); 08 · 3–6 s (sobe e revela a ilha) |
| **Close extremo com lente aberta**: o rosto enche o quadro e o fundo se curva | 07 · 5–6 s (chefe vermelho gritando); 10 · 2–6 s (caixa) |
| **Por cima do ombro**: as costas de um personagem desfocadas na beira do quadro | 10 · 6–9 s (chapéu do pescador); 06 · 41–43 s |
| **Vista de cima (plongée)** e diagonal alta | 10 · 11–12 s (lixeira); 10 · 46–51 s (quadro de avisos com sombra de persiana) |
| **Corte em seção** com a câmera lateral subindo da terra até a superfície | 09 · 0–10 s (caixão, terra, sino) |
| **Macro inserto** de objeto com texto grande | 10 · 2 s (bilhete); 07 · 19–22 s (termostato); 08 · 7 s (cartaz) |
| **Moldura de aparelho** (raio-x, câmera térmica, satélite, olho mágico) | 08 · 16 s, 41 s, 62 s; 10 · 13 s |

## O que eles fazem com a luz e o fundo (vira a seção F de `1-estilo/07-paleta-luz-texturas.md`)
1. **Noite fria com pontos quentes.** O fundo fica azul-marinho ou roxo e as janelas, lampiões e vitrines ficam laranja, com brilho em volta (06, 09, 10).
2. **Chão molhado ou encerado que reflete** o neon e as janelas (06 · 2–13 s; 09 · 14 s).
3. **Céus em degradê muito saturados**:
   - dia: azul forte em cima e claro no horizonte, com nuvens fofas (08);
   - pôr do sol: roxo, rosa e laranja (07 · 47 s, 09 · 54 s, 10 · 17 s);
   - noite: azul com estrelas (09).
4. **Luz que entra por uma abertura.** Um feixe de luar pela janela (09 · 30–36 s) e listras de persiana no chão (10 · 46–51 s).
5. **Contraluz** com o sol baixo atrás do personagem (07 · 46 s; 10 · 24 s).
6. **Sombras suaves e longas**, sempre presentes. Os personagens projetam sombra no chão.
7. **Ar com profundidade.** O fundo distante fica um pouco mais claro e mais azul (névoa leve) e desfocado.
8. **Muitos objetos pequenos** em cada cenário (prateleiras cheias, cartazes, plantas, fios). O cenário nunca fica vazio.
