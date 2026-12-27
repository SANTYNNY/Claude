# Roteiro 50: A onda de melaço que invadiu uma cidade (estilo "história real absurda")

**Duração:** cerca de 50 s · 9:16 · cerca de 22 planos
**Fórmula:** gancho absurdo → o tanque gigante que vazava → o estouro → por que foi tão grave → a culpa → fecho

## Fontes (verificáveis)
- Wikipedia, "Great Molasses Flood"; Smithsonian Magazine; livro *Dark Tide* (Stephen Puleo, 2003):
  - 15 de janeiro de 1919, bairro North End, em Boston (EUA);
  - um tanque de cerca de 15 m de altura, cheio com uns 8,7 milhões de litros de melaço, se rompeu;
  - uma onda marrom de até cerca de 7,5 m de altura correu pela rua a uns 56 km/h;
  - 21 pessoas morreram e cerca de 150 ficaram feridas;
  - o tanque vazava desde que foi construído, e os vizinhos enchiam baldes com o melaço que escorria; a empresa pintou o tanque de marrom para disfarçar os vazamentos;
  - com o frio, o melaço engrossou e prendia quem estava dentro, o que atrapalhou o resgate;
  - a Justiça considerou a empresa culpada: o tanque tinha sido mal construído e nunca foi testado direito;
  - moradores contaram que, por décadas, o bairro ainda cheirava a melaço nos dias quentes.

### Escolhas para não errar os fatos e não pesar
- Sem nome nem logo da empresa, sem nome das vítimas e sem pessoas reais com rosto.
- As mortes são ditas uma vez, com respeito, sem mostrar ninguém ferido: a onda cobre a rua e corta.
- Nada escrito na tela além da legenda (o tanque não tem letreiro).

## Narração (≈ 130 palavras)
> Em 1919, uma cidade inteira foi atingida por uma onda… de melaço.
>
> Melaço é aquela calda grossa e doce da cana. E num bairro de Boston tinha um tanque gigante, da altura de um prédio, cheio com quase nove milhões de litros dela.
>
> O problema: o tanque vazava desde o primeiro dia. Os vizinhos enchiam baldes com o que escorria. E a solução da empresa? Pintar o tanque de marrom… pra ninguém ver.
>
> Até que, num dia de janeiro, ele estourou.
>
> Uma onda de sete metros correu pela rua a mais de cinquenta quilômetros por hora. Derrubou casas, carroças e até um trilho de trem.
>
> E com o frio, o melaço engrossou e prendia as pessoas como cola. Vinte e uma pessoas morreram.
>
> A Justiça culpou a empresa. E dizem que, por décadas, o bairro ainda tinha cheiro de doce.

## Visual
**Sem escritas na tela:** só a legenda.
- **Elenco (original):**
  - **Dona Lia**, vizinha esperta: lenço vermelho na cabeça, avental, balde de lata;
  - **Nico**, menino entregador: boné xadrez, suspensórios, bochecha suja;
  - **Seu Otávio**, o gerente: terno cinza, colete, bigode fino, cartola baixa, pincel na mão;
  - **Bruno**, operário: macacão azul, boné, braços fortes;
  - **o juiz**: toga preta, peruca branca baixa, óculos redondos;
  - **Pipa**, um cavalo de carroça marrom, desenhado como bicho de verdade, de lado e com 4 patas (`cachorro-4-patas.js` adaptado para cavalo).
- **Cenários:**
  - novo **CEN-159, bairro do porto em 1919**: rua de paralelepípedo molhado (textura real `asfalto`/`pedra`, chão espelhado), casas de tijolo de 3 andares, trilho de trem elevado de ferro, carroças, postes a gás, o porto ao fundo e o **tanque gigante cilíndrico** de aço rebitado, marrom, com escorridos brilhantes. Dia frio de inverno com sol baixo e névoa;
  - novo **CEN-160, rua coberta de melaço**: o mesmo bairro com o chão coberto de uma calda marrom-âmbar espessa e muito brilhante (material com reflexo forte e rugosidade baixa), carroças viradas, ferro torto e vapor do frio;
  - CEN de tribunal (se existir na biblioteca; senão, novo **CEN-161, tribunal antigo**: madeira escura, janelas altas com luz entrando, poeira no ar).
- **Novos FX:**
  - FX48 onda de melaço: parede marrom brilhante que avança com espuma dourada;
  - FX49 rebites estourando: pequenos clarões em fila no tanque, com estalos;
  - FX50 gota escorrendo: fio grosso e brilhante descendo pelo aço.
- **Luz:** `luzCinema` + `realismo-foto` (07-paleta H). Sol baixo de inverno, sombras longas, paralelepípedo molhado espelhado, e o melaço muito brilhante (bloom quente).

| # | Fala | Cena | Códigos |
|---|---|---|---|
| 1 | "uma cidade inteira foi atingida" | Rua calma; a câmera baixa avança e uma sombra marrom cresce no fim da rua | CEN-159 · C16 lente aberta baixa · V08 até o corte |
| 2 | "por uma onda… de melaço" | Nico vira e congela; a onda marrom brilhante enche o fundo | CEN-160 · C11 reação · V04 · E04 · FX48 |
| 3 | "calda grossa e doce da cana" | Colherada de melaço escorrendo em câmera lenta, fio dourado | C25 close extremo · C13 câmera lenta · V06 · FX50 |
| 4 | "um tanque gigante" | Contra-plongée: o tanque enorme, nuvens passando atrás | CEN-159 · C27 céu no fundo, de baixo · V02 (u0 .3) |
| 5 | "da altura de um prédio" | Drone sobe ao lado do tanque até o topo, a cidade embaixo | CEN-159 · C20 drone · V09 (u0 .35) |
| 6 | "vazava desde o primeiro dia" | Fios brilhantes escorrendo entre os rebites | CEN-159 · C07 inserto · V07 · FX50 |
| 7 | "enchiam baldes" | Dona Lia enche o balde na goteira, feliz; Nico lambe o dedo | CEN-159 · C24 por cima do ombro · V02 · E03 · M03 |
| 8 | "a solução da empresa?" | Seu Otávio aparece com o pincel, sorriso falso | CEN-159 · C02 · V10 · E02 |
| 9 | "Pintar o tanque de marrom" | Ele passa tinta marrom por cima do escorrido; Lia cruza os braços | CEN-159 · C05 travelling (V17) · E18 (Lia) |
| 10 | "pra ninguém ver" | Close do Otávio piscando para a câmera | C25 close de lente aberta · V04 · E02 |
| 11 | "num dia de janeiro" | Manhã fria: bafo saindo da boca de Bruno, sol baixo, poças espelhadas | CEN-159 · C03 órbita · V05 (u0 .3, u1 .8) · E01 |
| 12 | "ele estourou" | Rebites estouram em fila subindo o tanque, como tiros | CEN-159 · C14 tremor · V08 · FX49 · E04 (Bruno) |
| 13 | "Uma onda de sete metros" | A parede de melaço sai do tanque; vista baixa de frente | CEN-160 · C21 holandesa · V08 · FX48 |
| 14 | "a mais de cinquenta quilômetros por hora" | Travelling lateral junto da onda, casas passando | CEN-160 · C05 travelling · V12 janela (V05 u0 .3, u1 .7) |
| 15 | "Derrubou casas, carroças" | A carroça vira; Pipa, o cavalo, corre de lado, assustado (4 patas) | CEN-160 · C04 · V03 · M02 |
| 16 | "até um trilho de trem" | O trilho elevado de ferro entorta e cai | CEN-160 · C15 contra-plongée · V08 → V09 · C14 |
| 17 | "o melaço engrossou" | Vapor de frio; a calda fica fosca e grossa | CEN-160 · C02 push-in · V02 |
| 18 | "prendia as pessoas como cola" | A bota de Bruno presa na calda; ele puxa, não sai | CEN-160 · C25 close · V10 · E08 |
| 19 | "Vinte e uma pessoas morreram" | Rua coberta e silenciosa, sol frio, drone sobe devagar | CEN-160 · C04 sobe e se afasta · V02 · sem personagens |
| 20 | "A Justiça culpou a empresa" | Juiz bate o martelo; Otávio encolhe | CEN-161 · C11 · V08 (martelo) → V09 · E05 (Otávio) |
| 21 | "por décadas" | A mesma rua anos depois, limpa e ensolarada; Nico adulto passa | CEN-159 dia · C05 travelling (V17) · E01 |
| 22 | "ainda tinha cheiro de doce" | Nico adulto para, cheira o ar, sorri de lado e corta seco | CEN-159 · C07 · V07 · E18 → E03 |

Ritmo: cerca de 70% dos planos com corte no movimento (C26, `u0`/`u1`), como nas referências 11–13, e 1 em cada 3 com lente aberta baixa.

## Título para postar
**Principal:** A onda de MELAÇO que invadiu uma cidade 🍯🌊
**Alternativas:**
1. Em 1919, uma onda de calda doce destruiu um bairro inteiro
2. O tanque vazava… e a empresa só pintou de marrom
3. A tragédia mais estranha da história: uma enchente de melaço

**Legenda do post:** Boston, 1919: um tanque com quase 9 milhões de litros de melaço estourou e virou uma onda de 7 metros. Você já conhecia essa história? 👇

**Hashtags:** #historiareal #curiosidades #historia #boston #misterio #animacao #fy
