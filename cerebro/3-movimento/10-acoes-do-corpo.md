# 10. Ações do corpo (bater, cavar, carregar, empurrar, comer, usar objetos)

Análise quadro a quadro, a 15 qps, de 21 ações nos vídeos originais (referências 06–13). Os tempos estão convertidos para 30 qps.
- **Quadros de referência:** `5-referencias/acoes-do-corpo/` (o nome começa pelo código).
- **Poses no motor:** `7-motor/acoes-corpo.js`, com folhas de conferência em `3-movimento/acoes/`.
- **Uso:** complementa M01–M12 (`04-movimentos.md`) e as curvas V01–V17 (`09-curvas-de-movimento.md`).

## A. O que os originais fazem (regras medidas)

1. **Pose a pose, com poucos desenhos.** Cada ação tem 2 ou 3 poses-chave (alto → contato → volta).
   - A troca entre elas leva **2 quadros**, sem desenhos intermediários. O olho completa o caminho.
   - Movimento suave quadro a quadro só aparece nos ciclos (andar, correr, mastigar).
2. **O golpe tem 4 tempos fixos** (machado, ref 11, 0–1 s; martelo e pá iguais):

   | Tempo | Quadros | Curva | O que se vê |
   |---|---|---|---|
   | Antecipação | 3–5 (segura no alto) | V07 | Ferramenta acima do ombro, corpo inclinado para trás (≈ 5°) |
   | Golpe | **2** | V08 | Rastro branco (smear) em arco no quadro do meio |
   | Contato | 5–8 (segura) | V09 | Corpo inclinado para a frente, pé firme, lascas ou estrela voando |
   | Volta | 6 | V05 | Sobe de novo; no ciclo, recomeça |

   No ciclo de corte o período é **0,6 s (18 quadros)**.
3. **Todo contato tem resposta física.** Vale lasca de madeira (FX05), estrela de impacto (FX03), terra voando, objeto que quebra e deixa só a alça na mão (ref 13), ou gosma no rosto (ref 07).
   - **Um golpe sem resposta física parece errado.**
4. **O corpo quase não se mexe; braços e objeto fazem a ação.**
   - O peso aparece na **inclinação do cartão inteiro**:
     - empurrar: 8–13° para a frente (ref 11, canhão);
     - puxar ou arrastar: 5–8° para trás (ref 09);
     - golpe: ±5°.
   - As pernas mudam para a pose **firme**, com um pé atrás.
5. **Carregar objeto andando** (caixas, ref 07; baldes, ref 06; pinça, ref 13):
   - braços dobrados, objeto na altura da barriga;
   - pernas em tesoura, passo de 8 quadros;
   - o corpo quica cerca de 3% da altura em cada passo.

   Em grupo, cada um vai defasado 2–4 quadros (M11).
6. **Objeto comprido a dois** (escada, ref 11; pinça, ref 13): os dois andam no mesmo ritmo, com os braços para baixo segurando na altura do quadril. O objeto é 3D e balança junto.
7. **Correr** (ref 08):
   - passo de 8 quadros, com o joelho alto;
   - corpo inclinado cerca de 7°;
   - sobe e desce: mais alto no meio do passo.
   - Ao entrar na água, o cartão afunda devagar (V04) e sai vapor.
8. **Comer** (ref 08):
   - o braço leva a comida à boca em **2 quadros**;
   - a cabeça inclina na direção da comida;
   - a mordida aparece de uma vez (a fruta já está mordida);
   - depois vem a mastigação: balanço pequeno da cabeça a cada 4 quadros e expressão E03 com olhos fechados.
9. **Usar objetos pequenos** (girar válvula ou botão, ref 12 e 07; entregar fichas, ref 06): o gesto é curto e lento, e quem trabalha é a câmera, com close e push-in.
   - **Usar uma peça é sempre pequeno; não exagere.**
10. **Levar um golpe** (ref 07, ovo; ref 11, porrete no capacete; ref 13, caneca atingida):
    - a expressão troca seco (E04, olhos fechados ou arregalados);
    - 1 quadro de "amasso" com o corpo inclinado para trás;
    - volta com rebote (V11) em 10–15 quadros;
    - o efeito (estrela, gosma, gota de suor) fica no rosto;
    - o personagem **não voa**, só reage.
11. **Gags físicas que se repetem nos originais:**
    - pernas para cima saindo do lixo, chutando o ar (ref 10);
    - pendurado na corda e levantado pelo contrapeso (ref 13);
    - só a alça da caneca sobra na mão (ref 13);
    - o personagem arrastado deitado pela perna (ref 09).
12. **Close de mão gigante** (ref 10, carteira): a mão de palito entra enorme no primeiro plano para mostrar o uso de um objeto. É um inserto (C07) com push-in (V02).

## B. Catálogo M13–M29

Para usar, escreva `pose` (e `prop`) nas `acoes` do ROTEIRO, como as poses antigas. As poses únicas (golpe1, comendo, arremessando, atingido) começam na troca de pose: ponha a troca **5–8 quadros antes da palavra** para o contato cair na palavra.

| Código | Ação | Motor | Tempos (30 qps) e curvas | Efeito e câmera | Referência |
|---|---|---|---|---|---|
| M13 | **Golpe com ferramenta de cabo** | `pose:'golpe'` (ciclo 0,6 s) ou `'golpe1'` (uma vez); `prop:'machado'`, `'marreta'`, `'picareta'` | Alto 3 q (V07) → mais atrás 3 q → golpe 2 q (V08) → contato 7 q (V09) → volta 6 q (V05) | Rastro branco no golpe, estrela e lascas no contato; FX05 3D em volta; C16 lente baixa | ref 11 machado, porrete |
| M14 | **Cavar com pá** | `pose:'cavando'`, `prop:'pa'` (ciclo 1 s) | Enfia 8 q (V05) → ergue com terra 6 q (V04) → joga 2 q (V08) → segura 5 q → volta 9 q | Terra voando; FX04 poeira no chão | ref 09 cavar |
| M15 | **Carregar no colo andando** | `pose:'carregando'`, `prop:'caixa'` ou `'saco'`, + `walk:true` | Passo 8 q, quique de 3% (M02); objeto preso às mãos | Grupo defasado 2–4 q (M11); travelling V17 | ref 07 caixas, ref 06 baldes, ref 13 pinça |
| M16 | **Carregar a dois (objeto comprido)** | `pose:'carregando_baixo'` + objeto 3D (escada, tronco) | Mesmo passo dos dois; objeto 3D balança ±2° (V06) | Vista lateral larga | ref 11 escada, ref 13 pinça |
| M17 | **Empurrar (canhão, carroça)** | `pose:'empurrando'`, com ou sem `walk:true` | Inclinação de 8°; passo lento de 10 q; roda 3D gira (V12 só na roda) | Sombra comprida; câmera baixa | ref 11 canhão |
| M18 | **Girar válvula, manivela ou botão** | `pose:'girando'` | Um quarto de volta a cada 15 q: 10 q girando (V05) e 5 q parado | Close da mão e da válvula (C07), push-in V02 | ref 12 válvula, ref 07 botão |
| M19 | **Bater ou martelar** | `pose:'batendo'`, `prop:'martelo'` (ou sem prop: bate na porta) | Ciclo de 12 q: sobe 8 q (V07) → desce 2 q (V08) → contato 2 q | Estrela pequena; FX35 na pedra; tremor leve C14 | ref 12 bater na porta |
| M20 | **Comer ou morder** | `pose:'comendo'`, `prop:'fruta'` | Segura 8 q → à boca 2 q (V08) → morde 7 q (V10) → abaixa 9 q (V04) → mastiga a cada 4 q (V06) | Mordida aparece de uma vez; E03 olhos fechados, bochecha | ref 08 comer |
| M21 | **Beber da caneca** | `pose:'bebendo_caneca'`, `prop:'caneca'` | Cabeça para trás (−7°), braço à boca | Brinde: `pose:'erguendo'`, `prop:'caneca'` | ref 13 caneca |
| M22 | **Arremessar** | `pose:'arremessando'`, `prop:'bola'` | Prepara 9 q (V03) → segura 3 q → solta 2 q (V08) → acompanha 4 q (V09) | O objeto sai como 3D com rastro (FX07) a partir do quadro 14 | regra do golpe aplicada ao lançamento |
| M23 | **Binóculo ou luneta** | `pose:'binoculo'` | Pose parada, respiração M01 | Corta para a visão circular (máscara) | ref 11 binóculo |
| M24 | **Pendurado (corda, beirada)** | `pose:'pendurado'` | Pernas balançam como pêndulo, 1,4 s por ida e volta (V06) | Contrapeso 3D sobe ou desce (V04); o cartão sobe junto | ref 13 corda |
| M25 | **Arrastar alguém** | `pose:'arrastando'` + o outro com `deita:true` | Quem arrasta desliza em passos curtos (V05); quem é arrastado vai atrás | Sulco ou rastro no chão (neve, lama) | ref 09 arrastar |
| M26 | **Levar um golpe** | `pose:'atingido'` + troca seca de `exp` (E04) | Amasso 3 q para trás → volta com rebote em 15 q (V11) | Estrela no rosto, FX01 suor ou gosma; C14 tremor | ref 07 ovo, ref 11 capacete, ref 13 caneca |
| M27 | **Correr** | `pose:'correndo'` (sem `walk`) | Passo 8 q (V06), joelho alto, inclinação de 7°, sobe e desce | Travelling lateral V17; poeira nos pés | ref 08 correr |
| M28 | **Digitar ou escrever** | `pose:'digitando'` | Toques alternados a cada 3 q (V06) | Close na tela ou no papel | gesto de uso (regra 9) |
| M29 | **Gags de corpo sem pose própria** | — | Pernas para fora do lixo chutando (ref 10), nadar com objeto (ref 12), entregar objeto deslizando a mão (`segurando`, V05), close de mão gigante (ref 10) | Pernas para cima e nadar precisam girar o cartão no 3D (ainda não estão no motor) | ref 10, ref 12, ref 06 |
| M30 | **Pintar com pincel** | `pose:'pintando'` + `prop:'pincel'` | Braço estendido para o lado, sobe devagar e desce (ciclo de 0,9 s, V06), corpo acompanha; pode andar de lado (`vx`) junto da pincelada | Fachada, tanque, cerca | ciclo de esforço (regra 5) |

## C. Como usar no motor

```js
// plano de 2,5 s: o soldado corta a árvore e o golpe cai na palavra "corta"
acoes:[{p:'tom',vis:true,x:.6,z:-2,exp:'determinado',pose:'golpe',prop:'machado'}],
// + FX05 (lascas 3D) perto do tronco no cenário, no mesmo ritmo de 0,6 s
cam:{p:[...],l:[...],c:'V04'},
// uma martelada única: troque a pose 6 quadros antes da palavra
acoes:[{p:'ana',pose:'golpe1',prop:'marreta',t:1.10}]
```

- O objeto de cabo fica sempre perto do corpo. O cartão do personagem tem 512 px de largura, e um cabo longo esticado para o lado sai do cartão.
- Para um objeto grande (tronco, canhão, escada), use objeto 3D no cenário (M06) e a pose só para o corpo.
- O efeito 2D (estrela, lascas, rastro) é desenhado no cartão e é **opaco**, porque o cartão usa `alphaTest .5`. Lascas 3D (FX05) e poeira (FX04) no cenário complementam.
- A troca de expressão continua seca (03-expressoes). O golpe pede E15 ou E08 na antecipação, e o contato pede E08 ou E07.
- Nada de V12 no corpo: os ciclos usam V05 e V06.
- A câmera nunca fica parada. Para golpes, C16 (lente baixa) com tremor C14 de 2 quadros no contato.
