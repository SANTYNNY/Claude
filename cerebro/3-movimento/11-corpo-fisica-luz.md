# 11. Corpo, física e luz que contam a história

Pedido do usuário depois do melaço:
- personagens que sentam, deitam, pulam, puxam e correm sem "bugar";
- expressões ligadas à cena;
- sombra que cresce quando algo se aproxima;
- líquido que corre;
- luz que muda com a história (meteoro que acende a noite, boate escura de luzes coloridas, dia e noite);
- o estilo "ambiente claro e quente".

O código está em `7-motor/vida.js`. Ele entra no `montar.py` depois de `clima.js` (o `novo_projeto.py` já faz isso). O teste para aprovação está em `videos/estudo-vida/`.

## Regra geral
- **Cada vídeo tem a luz da sua história.** Escolha a luz plano a plano:
  - dia, noite, nublado, chuva (`07-paleta`, seção I);
  - ambiente quente (seção K);
  - boate (FX59).
  
  Se algo brilha (meteoro, explosão, raio, farol), a cena precisa ser escura o bastante para o brilho aparecer, e o brilho ilumina o cenário e os personagens (FX55, FX56).
- **Do lado da luz não há contorno dourado.** Fica só a iluminação: o degradê quente da sombra suave. O traço é sempre `#231819`.
- **Física simples e visível:**
  - o que cai acelera (g = 9,8 m/s²);
  - o que pula faz parábola;
  - o que chega perto do chão escurece a sombra;
  - o líquido corre na direção do declive;
  - o contato sempre tem resposta: o corpo amortece e a caixa achata e quica.

## Poses novas (campo `pose`)

| Código | Pose | Como funciona | Curvas |
|---|---|---|---|
| M31 | `sentando` | Inclina e dobra os joelhos (0,22 s), desce até o assento (0,6 s), assenta com um leve rebote. A cadeira aparece atrás (`assento:'cadeira'`, `'banco'` ou `false`). | V07 → V05 → V09 |
| M32 | `sentado` | Joelhos à frente, mãos nos joelhos, corpo 105 px mais baixo. | — |
| M33 | `levantando` | Mãos nos joelhos, empurra, fica em pé. | V07 → V05 → V09 |
| M34 | `deitando` / `deitado` | Agacha e deita: o cartão gira no próprio plano até a horizontal (`deitaLado:-1` deita para o outro lado), a 0,22 m do chão. | V07 → V05 → V04 |
| M35 | `pulando` / `pulando_ciclo` | Agacha 0,2 s com os braços para trás, impulso com os braços para cima, parábola real de 0,55 m (g = 9,8), joelhos encolhidos no ar, aterrissa agachando e volta. | V07, V08, V09 |
| M36 | `puxando_corda` | Pés firmes, corpo inclinado contra a corda, mão sobre mão (ciclo de 1 s). A corda sai reta para fora do quadro. `corda:-1` puxa para o outro lado. | V06 |
| M37 | `agachado` | Joelhos dobrados, mãos nos joelhos. | — |
| M38 | `triste` | Ombros e braços caídos, cabeça levemente torta, corpo mais baixo. | — |
| M39 | `desesperado` | Mãos na cabeça, corpo tremendo. | — |
| M40 | **Lógica do corpo** | Ver a seção seguinte. | — |

### M40: lógica do corpo (para não bugar)
- **O pé não escorrega:** o passo de andar e correr avança pela distância que o personagem anda de verdade, não pelo relógio. Na aceleração e na freada da curva V05, o passo acompanha.
- **Anda sozinho:** quem se desloca a mais de 0,35 m/s sem `walk:true` começa a andar, e para quando para. Isso não vale para quem está sentado, deitado, pulando, puxando ou correndo.
- **Troca de pose grande** (sentar, deitar, pular, triste, desesperado) leva 0,42 s com V05. As trocas pequenas continuam secas (0,24 s).
- Uma pose grande não passa para o plano seguinte se o plano não pedir.

## Expressões novas

| Código | `exp` | Desenho |
|---|---|---|
| E19 | `triste` | Olhos baixos com pálpebra caída inclinada, sobrancelhas com a ponta de dentro para cima, boca em arco para baixo, piscada lenta. |
| E20 | `chorando` | Olhos apertados em arco, dois riachos de lágrima azul e gotas caindo, boca aberta tremendo para baixo. |
| E21 | `desesperado` | Olhos arregalados com pupila tremendo, sobrancelhas bem inclinadas, boca de grito para baixo com dentes, gotas de suor saltando. O rosto treme. |

**Escada de emoção ligada à cena:** neutro → preocupado (E05) → triste (E19) → chorando (E20). No susto: neutro → choque (E04) → desesperado (E21). A troca continua seca, na palavra-chave.

## Física e luz (campo `vida` do plano)

| Código | Efeito | Como usar |
|---|---|---|
| FX55 | **Clarão** | `vida:{clarao:{t:1.2, forca:2.5, cor:'#ffd6a0', dur:1.4}}`. A exposição e uma luz ambiente sobem em 0,06 s (V08) e caem devagar (V04); os personagens clareiam junto. |
| FX56 | **Meteoro** | `vida:{meteoro:{de:[x,y,z], para:[x,y,z], t, dur, impacto:true, luz:10}}`. Núcleo branco, halo laranja, rastro de 22 brilhos e uma luz que se move e ilumina a rua e os personagens. Com `impacto`, o clarão vem no fim. Use em cena escura (`clima:'noite'`). |
| FX57 | **Algo chegando: a sombra cresce** | `vida:{queda:{x, z, de:16, t, tam}}` (caixa que cai com gravidade, achata e quica). Para qualquer objeto: `sombraChegando(obj, {raio})`. Longe, a sombra é grande e clara; perto, pequena e escura. Fica logo embaixo (convenção dos originais); `sol:1` faz cair na direção do sol. |
| FX58 | **Líquido que corre** | `rio(par, [[x,z],...], {largura, cor, vel, y})`: faixa que segue o caminho, com listras de corrente deslizando, ondulação no vértice e brilho. Para uma superfície existente (poça, suco, melaço): `liquidoVivo(mesh, {vel:[vx,vy]})`. |
| FX59 | **Boate** | `luzesBoate(par, x, y, z)` + `clima:'boate'`. Cinco canhões coloridos varrendo o chão com feixe visível, globo espelhado girando com reflexos flutuando, névoa roxa. Cada personagem fica da cor do canhão que passa por ele. |
| FX60 | **Luminária com cone de luz** | `luzCone(par, x, y, z, {alvo, forca})`: cúpula verde-oliva, lâmpada com halo, luz em cone com sombra mole, feixe translúcido e poeira flutuando dentro da luz. Feita para o ambiente quente. |
| — | Sombra de contato | Em climas com `sombraMole` (quente), o personagem não projeta sombra dura: fica uma mancha suave no pé, que cresce e clareia no pulo. |

## Climas novos
- **`quente`** (07-paleta, seção K): ambiente claro e quente, para interiores acolhedores.
- **`boate`**: noite índigo muito escura. Só as luzes coloridas desenham a cena.
