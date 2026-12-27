# Roteiro 49: Os três faroleiros que sumiram (estilo mistério real)

**Duração:** cerca de 50 s · 9:16 · cerca de 24 planos
**Fórmula:** gancho do mistério → a chegada do barco → as pistas → a teoria → fecho que arrepia

## Fontes (verificáveis)
- Wikipedia, "Flannan Isles Lighthouse"; Northern Lighthouse Board (relatório de Robert Muirhead, janeiro de 1901):
  - dezembro de 1900, farol das Ilhas Flannan, na costa da Escócia, com três faroleiros;
  - no dia 15 de dezembro um navio que passava notou que a luz estava apagada;
  - por causa do mau tempo, o barco de troca de turno só chegou no dia 26 de dezembro;
  - ninguém respondeu: não havia bandeira, os caixotes de mantimentos não estavam à espera e o portão e a porta estavam fechados;
  - lá dentro, um dos casacos de chuva ainda estava pendurado (ou seja, um saiu sem casaco), e o relógio estava parado;
  - no lado oeste da ilha, a tempestade tinha destruído coisas a mais de 30 m acima do mar (corrimão torto, uma caixa arrancada);
  - a teoria oficial: uma onda gigante levou os homens. Eles nunca foram encontrados.

### Escolhas para não errar os fatos
- **Não usar** as famosas "frases do diário" ("tempestade terminou, mar calmo, Deus acima de tudo"). Elas foram inventadas anos depois e não constam do relatório oficial.
- **Não usar** "comida na mesa e cadeira caída": isso vem de um poema de 1912, não do relatório.
- Os três faroleiros reais não aparecem com rosto nem nome. O elenco é original e sem uniforme oficial, sem brasão e sem nome de instituição.
- Nada escrito na tela além da legenda.

## Narração (≈ 125 palavras)
> Em 1900, três homens cuidavam de um farol numa ilha no meio do mar. E um dia, a luz simplesmente apagou.
>
> Um navio passou e viu a ilha no escuro. Mas a tempestade era tão forte que o barco de resgate só conseguiu chegar onze dias depois.
>
> Ninguém veio receber. O portão estava fechado. A porta, fechada.
>
> Lá dentro, o relógio parado. E um casaco de chuva ainda pendurado... ou seja, um deles saiu correndo, sem casaco, no meio da tempestade.
>
> Do outro lado da ilha, a mais de trinta metros acima do mar, o ferro estava entortado, como se o oceano tivesse subido até lá.
>
> A explicação mais aceita? Uma onda gigante levou os três.
>
> Eles nunca foram encontrados.

## Visual
**Sem escritas na tela:** só a legenda.
- **Elenco (original):**
  - **Seu Tomé**, faroleiro chefe: barba grisalha, gorro de lã azul-marinho, suéter grosso creme. Objeto: lampião.
  - **Bento**, faroleiro jovem: cabelo ruivo curto, capa de chuva amarela. Objeto: luneta.
  - **Rui**, faroleiro do meio: bigode, boina marrom, colete. Objeto: chaleira.
  - **Capitão Joca**, do barco de resgate: casaco preto, quepe sem insígnia, barba preta.
- **Cenários:**
  - CEN-139 mar em tempestade à noite;
  - novo **CEN-156, ilha rochosa com farol**: rocha escura molhada (textura real `pedra` e `barranco`, chão molhado espelhado), farol branco de pedra com cúpula de vidro, muro baixo, escadaria cavada na rocha até o cais, grama rala batida pelo vento, ondas 3D quebrando com espuma. Dia cinzento ou noite de tempestade, com névoa e chuva;
  - novo **CEN-157, interior do farol**: sala de pedra com fogão de ferro, mesa de madeira (textura `tabuas`), cabides com casacos de chuva, relógio de parede, escada em caracol, lampião, janelas pequenas embaçadas. Luz fria da janela e luz quente do lampião;
  - novo **CEN-158, cais e trilho do lado oeste**: escada de ferro e corrimão torto na rocha, caixa de ferramentas arrancada, poças espelhadas, mar branco de espuma lá embaixo.
- **Novos FX:**
  - FX45 farol que apaga: a luz gira e falha até apagar;
  - FX46 onda gigante: a parede de água sobe pela rocha, cobre o quadro e recua;
  - FX47 relógio parado: o ponteiro treme e para.
- **Luz:** `luzCinema` + `realismo-foto` (07-paleta H). Noite de tempestade cinza-azulada, raios com clarão no chão molhado, chuva e névoa.

| # | Fala | Cena | Códigos |
|---|---|---|---|
| 1 | "três homens cuidavam de um farol" | Drone mergulha pela tempestade até o farol aceso na ilha | CEN-156 noite · C20 drone · V09 (corte no movimento, u0 .35) |
| 2 | "no meio do mar" | Os três na sala acendendo o lampião, sorrindo | CEN-157 · C24 por cima do ombro · V02 (u0 .3) · E03 |
| 3 | "a luz simplesmente apagou" | A luz do farol gira, falha e apaga; o quadro escurece | CEN-156 · C15 contra-plongée · V08 até o corte · FX45 |
| 4 | "Um navio passou" | Navio pequeno no mar agitado; o marujo aponta para a ilha escura | CEN-139 · C05 travelling (V17) · E16 |
| 5 | "a tempestade era tão forte" | Ondas enormes quebrando na rocha, chuva | CEN-139 · C16 lente aberta baixa · V12 janela (V05 u0 .3 u1 .7) · FX ondas |
| 6 | "onze dias depois" | O barco do Capitão Joca chega ao cais num dia cinzento | CEN-156 dia cinzento · C04 · V04 · E15 |
| 7 | "Ninguém veio receber" | Joca no cais olhando para cima: escadaria vazia | CEN-156 · C27 céu no fundo, de baixo · V02 · E18 |
| 8 | "O portão estava fechado" | Mão empurra o portão de ferro, que range | CEN-156 · C25 close extremo · V08 · E05 |
| 9 | "A porta, fechada" | A porta de madeira molhada, poça espelhada na frente | CEN-156 · C02 push-in · V09 (u0 .4) |
| 10 | "o relógio parado" | Relógio de parede, ponteiro treme e para | CEN-157 · C07 inserto · V07 · FX47 |
| 11 | "um casaco de chuva ainda pendurado" | Cabides: dois vazios, um casaco amarelo pendurado | CEN-157 · C18 troca de foco · V07 |
| 12 | "saiu correndo, sem casaco" | Lembrança: Bento corre porta afora na chuva, sem casaco | CEN-156 noite · C05 travelling (V17) · M02 V05 · E04 |
| 13 | "no meio da tempestade" | Raio, clarão branco no chão molhado | CEN-156 · C14 tremor · V08 · FX raio |
| 14 | "Do outro lado da ilha" | Joca caminha pelo trilho do lado oeste, vento forte | CEN-158 · C19 grua em arco · V05 · E05 |
| 15 | "mais de trinta metros acima do mar" | Drone recua e mostra a altura: o mar lá embaixo | CEN-158 · C20 drone ao contrário · V03 |
| 16 | "o ferro estava entortado" | Corrimão torto e caixa arrancada, close | CEN-158 · C25 close de lente aberta · V04 · E16 (Joca) |
| 17 | "como se o oceano tivesse subido até lá" | Joca olha para o mar, devagar | CEN-158 · C11 reação · V04 · E04 |
| 18 | "A explicação mais aceita?" | Capitão pensativo, mão no queixo | CEN-158 · C07 · V10 · E18 |
| 19 | "Uma onda gigante" | Lembrança: a onda sobe pela rocha atrás dos três faroleiros | CEN-158 noite · C21 holandesa · V08 · FX46 · E04 ×3 |
| 20 | "levou os três" | A onda cobre o quadro (transição de água) | FX46 · V08 → V09 |
| 21 | "Eles nunca foram encontrados" | Farol apagado de dia, mar calmo, gaivota; recuo lento | CEN-156 dia · C04 sobe e se afasta · V02 · E01 |
| 22 | (silêncio final) | A luz do farol pisca uma vez sozinha e o vídeo corta seco | CEN-156 · C01 · V11 · FX45 ao contrário |

Ritmo: cerca de 70% dos planos com corte no movimento (C26, `u0`/`u1`), como nas referências 11–13, e 1 em cada 3 com lente aberta baixa.

## Título para postar
**Principal:** Os 3 faroleiros que sumiram no meio do mar 🌊🗼
**Alternativas:**
1. A luz do farol apagou… e ninguém nunca mais viu os 3 homens
2. O mistério da ilha onde 3 homens desapareceram
3. Chegaram ao farol e só encontraram um casaco pendurado

**Legenda do post:** Dezembro de 1900, numa ilha da Escócia. Um casaco pendurado, um relógio parado e ferro entortado a 30 m acima do mar. O que você acha que aconteceu? 👇

**Hashtags:** #misterio #historiareal #farol #curiosidades #historia #animacao #fy
