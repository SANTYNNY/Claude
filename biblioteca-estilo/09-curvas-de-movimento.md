# 09 · Curvas de movimento (V01–V17)

Estudo dos 17 gráficos de velocidade em `referencias/curvas-velocidade-estudo.webp`. Cada gráfico mostra a **velocidade** do movimento ao longo do tempo: onde a curva sobe, o objeto acelera; onde ela desce, ele freia. A **posição** é a área acumulada embaixo da curva.

- **Implementação:** `ferramentas/curvas.js`. Cada curva é a velocidade do gráfico, integrada numa tabela de 2048 pontos e normalizada de 0 a 1. No motor, chame `CV.V02.f(u)`.
- **Conferência visual:** `referencias/curvas-implementadas.png` (mesmo layout do estudo; em azul a velocidade, em cinza a posição).

## Leitura de cada gráfico

**pico** = momento de maior velocidade (0 = início, 1 = fim).
**pico/média** = quão concentrado é o movimento: quanto maior, mais "estalado".
**5% → 95%** = trecho do tempo em que o movimento realmente acontece.

| Código | Nome | Formato da velocidade | Pico | Pico/média | 5% → 95% | O que isso faz na tela |
|---|---|---|---|---|---|---|
| V01 | Pico agudo | Agulha estreita no meio, pontas longas paradas | 0,50 | 10 | 0,37 → 0,63 | Quase parado, dispara e para de novo. Corte disfarçado. |
| V02 | Pico | Sino estreito no meio, caudas suaves | 0,50 | 4,1 | 0,28 → 0,72 | Começa e termina calmo, com força no meio. É o movimento "profissional" padrão. |
| V03 | Arranque tardio | Sobe devagar e despenca no fim | 0,86 | 4,7 | 0,47 → 0,90 | Demora a sair e chega rápido. Saídas e mergulhos. |
| V04 | Freio longo | Dispara no começo e freia em cauda longa | 0,22 | 3,9 | 0,14 → 0,61 | Sai rápido e assenta devagar. Chegadas e reações. |
| V05 | Sino assimétrico | Sino largo, pico em 1/3 | 0,33 | 1,8 | 0,11 → 0,75 | Movimento longo e macio, levemente adiantado. |
| V06 | Seno | Arco simétrico | 0,50 | 1,6 | 0,15 → 0,86 | Ida e volta orgânica. Ciclos. |
| V07 | Chegada macia | Entrada em S, pico em 1/4 e cauda longa | 0,26 | 3,6 | 0,16 → 0,65 | Como o V04, mas sem tranco na saída. |
| V08 | Acelera até o impacto | Rampa que sobe e corta seco no fim | 1,00 | 2,0 | 0,23 → 0,98 | Cai ou bate: velocidade máxima no contato. |
| V09 | Sai embalado | Começa no máximo e cai em arco | 0,00 | 1,5 | 0,04 → 0,81 | Já sai em movimento (rebote, empurrão) e para macio. |
| V10 | Estalo | Começa no máximo e cai rápido (exponencial) | 0,00 | 6,0 | 0,01 → 0,49 | Chega quase todo nos primeiros quadros. Pose a pose. |
| V11 | Estalo que passa e volta | Cai como o V10 e fica um pouco negativo no fim | 0,00 | 3,2 | 0,02 → 0,54 | Passa cerca de 4% do ponto e volta. Pop. |
| V12 | Constante | Reta horizontal | — | 1,0 | 0,05 → 0,95 | Velocidade fixa. Só para o que é mecânico. |
| V13 | Avança e respira | Dois sinos largos com vale raso | 0,62 | 2,3 | 0,17 → 0,72 | Dois empurrões com um respiro no meio. |
| V14 | Dois estalos | Duas agulhas em 0,27 e 0,72 | 0,72 | 5,2 | 0,21 → 0,79 | Dois degraus com uma parada. |
| V15 | Três estalos | Três agulhas iguais | 0,50 | 6,0 | 0,14 → 0,86 | Três degraus (1-2-3). |
| V16 | Dois estalos com pausa longa | Agulhas perto das pontas, vale longo e zerado | 0,21 | 8,2 | 0,17 → 0,84 | Mexe, segura muito e mexe de novo (olhar duplo). |
| V17 | Chega e assenta | Agulha em 0,28 e um calombo baixo em 0,7 | 0,28 | 6,8 | 0,17 → 0,72 | Chega forte e ainda desliza um pouco (acomodação). |

## Onde usar cada curva (obrigatório)

### Personagens
| Movimento (04-movimentos) | Curva | Duração |
|---|---|---|
| Troca de pose, pose a pose (M03 gesto) | **V10** | 6–8 quadros |
| Personagem aparece (pop de escala) | **V11** | 10 quadros |
| Personagem some | **V03** | 7 quadros |
| Virar o olhar ou a cabeça | **V07** | 9 quadros |
| Deslocamento A→B andando ou correndo (M02) | **V05** (sai e chega macio); **V04** se chegar freando | o plano todo |
| Respiração, aceno, flutuar, passo, balanço (M01, M05, M10) | **V06** em ida e volta | ciclo de 0,4 a 1,9 s |
| Bater, carimbar, cair, soco (impacto) | **V08** até o contato, depois **V09** no rebote | 4–6 quadros + 8 |
| Olhar duplo (olha, segura, olha de novo) | **V16** | 1–1,5 s |
| Contagem e gestos marcados | **V15** | 1 s |
| Parar com o corpo se acomodando | **V17** | 12–20 quadros |
| Coro (M11) | a mesma curva do líder, com 2–4 quadros de atraso por figurante | — |

### Câmera (códigos C de 04-movimentos)
| Movimento | Curva |
|---|---|
| C01 push-in e movimento principal | **V02** |
| C06 e C07 close e inserto curto | **V07** |
| C02 revela, C11 reação, C15 contra-plongée | **V04** |
| C04 sobe e se afasta, C03 órbita, travelling descritivo longo | **V05** |
| C05 travelling lateral (freia e desliza) | **V17** |
| C08 mergulho na tela e saída de cena | **V03** |
| C10 inclinação (tilt) | **V02** |
| Transição chicote | **V01** (na prática, V08 na ida e V09 na volta) |
| Câmera em degraus | **V14** ou **V15** |
| Dois tempos ("avança e respira") | **V13** |
| C14 zoom de impacto | **V08** |

### Objetos e efeitos
| Situação | Curva |
|---|---|
| Placa, número ou legenda gráfica que entra | **V11** |
| Papel ou pilha que cai na mesa | **V08** |
| Carimbo: desce **V08**, sobe **V09** | — |
| Seta que avança no mapa | **V05** |
| Folha de calendário que cai | **V03** |
| Carro que arranca | **V03**; carro que freia **V04** |
| Rodas girando, veículos em velocidade de cruzeiro, fundo que passa, rotação contínua | **V12** (o único uso permitido da curva constante) |
| Fusão (crossfade) | **V06** |

## Regras
1. **Nenhum movimento sem curva.** Todo valor que muda na tela (posição, escala, rotação, câmera, opacidade) passa por uma destas curvas. A única exceção é a troca de expressão, que é seca de propósito (03-expressoes).
2. **Nunca use a curva constante (V12) em personagens nem na câmera.** Ela só serve para coisas mecânicas.
3. **Pose a pose:** a troca de pose usa V10. O personagem chega quase todo na pose nos primeiros 2–3 quadros e assenta no resto.
4. **Câmera nunca parada:** mesmo depois de terminar a curva principal, a câmera continua com o balanço de mão (duas senoides pequenas somadas).
5. **Na decupagem, cite a curva** de cada movimento de câmera e de cada gesto importante, junto com os códigos E, M, C e CEN.
6. **Nomes antigos do motor:** `pico`, `freio` e os outros continuam funcionando, mas `aplicaCurvas(CV)` aponta cada um para a curva V correspondente: pico→V02, pico_suave/suave→V07, arranque→V03, freio→V04, geo→V05, easy→V06, linear→V12, estalo→V10, passa/mola→V11, quique→V08, respira→V13, dois→V14, chicote→V01, deriva/estalo_vivo→V17.
