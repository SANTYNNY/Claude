# Roteiro 27: O pescador que ficou 438 dias perdido no mar (história real · sobrevivência)

**Duração:** cerca de 60 s · 9:16 · cerca de 30 planos
**Fórmula:**
1. Gancho com número absurdo: 438 dias à deriva num barquinho.
2. Uma pescaria que era pra durar um dia.
3. A tempestade e o motor morto.
4. Como ele sobreviveu (a parte "como assim?").
5. A solidão: o companheiro não aguenta.
6. A chegada numa ilha do outro lado do oceano.
7. Final que fecha o círculo: ele voltou a ter medo… de água.

## Fontes (história real e verificável)
- Wikipedia, "José Salvador Alvarenga", e o livro *438 Days*, de Jonathan Franklin (2015):
  - em novembro de 2012, Alvarenga saiu da costa de Chiapas, no México, para uma pescaria de cerca de 30 horas, num barco de uns 7 metros, com o jovem Ezequiel Córdoba;
  - uma tempestade matou o motor e o rádio, e o barco foi levado pelo Pacífico;
  - ele comeu peixe cru, aves e tartarugas, e bebeu água da chuva e, sem chuva, sangue de tartaruga e a própria urina;
  - Ezequiel morreu depois de cerca de quatro meses no mar;
  - em 30 de janeiro de 2014, o barco encalhou no atol de Ebon, nas Ilhas Marshall, a mais de 10 mil km de onde saiu.

### Escolhas para não errar os fatos
- As distâncias variam entre as fontes (de 9 mil a mais de 10 mil km). O roteiro diz "do outro lado do oceano".
- O tempo até a morte de Ezequiel é aproximado nas fontes. O roteiro diz "uns quatro meses".
- A urina e o sangue entram uma vez, sem detalhe gráfico.
- **Pessoas reais:** os dois são desenhos originais no molde da biblioteca, sem copiar o rosto de ninguém.

## Narração (≈ 150 palavras, para o ElevenLabs)
> Esse homem saiu pra pescar por um dia… e só voltou pra terra 438 dias depois.
>
> México, 2012. O pescador José Salvador Alvarenga saiu de barco com um ajudante, o Ezequiel. Era pra ser uma pescaria de trinta horas.
>
> Aí veio uma tempestade. O motor morreu. O rádio também. E o barco começou a ser levado pro meio do oceano.
>
> Sem comida, ele pescava com as mãos. Comia peixe cru, pássaro, tartaruga. Quando não chovia… bebia o que tinha.
>
> Depois de uns quatro meses, o Ezequiel não aguentou. E o Alvarenga ficou sozinho.
>
> Ele conversava com a lua. Contava as estrelas. E foi levado por mais de um ano.
>
> Até que, numa manhã, viu coqueiros. Era uma ilha do outro lado do oceano. Ele pulou na água e nadou até a areia.
>
> E sabe o mais curioso? Depois disso, ele passou a ter medo… do mar.

## Visual
**Sem escritas na tela:** a única letra é a legenda (sem placa de dias, sem nome de lugar).

- **Personagens** (molde da biblioteca, elenco original):
  - **Salvador:** o pescador. Camiseta vermelha desbotada, boné, bigode; com o tempo, barba crescendo e roupa rasgada (variações `salvador`, `salvadorB`).
  - **Ezequiel:** o ajudante jovem. Regata azul, cabelo curto.
- **Cenários novos** (entram na biblioteca antes de usar):
  - **CEN-100, vila de pescadores no México:** praia, barcos coloridos na areia, redes, casinhas, pôr do sol;
  - **CEN-101, barco no mar aberto:** barquinho de fibra branco no meio do oceano 3D, com três climas: tempestade (ondas altas, raios, chuva), sol forte (mar liso, calor) e noite (lua, estrelas, mar refletindo);
  - **CEN-102, praia de atol:** areia branca, coqueiros, água turquesa, o barco encalhado.
- **Reaproveita:** CEN-99, mapa-mesa (o barco atravessando o Pacífico, com rastro).

| # | Fala | Cena | Códigos |
|---|---|---|---|
| 1 | "saiu pra pescar por um dia…" | Barco saindo da praia ao amanhecer, Salvador acenando | CEN-100 · C20 drone · E03 |
| 2 | "…438 dias depois." | O mesmo barco sozinho no oceano, a câmera sobe até ele virar um pontinho | CEN-101 · C03 recuo (V03) |
| 3 | "México, 2012." | Vila de pescadores, barcos coloridos | CEN-100 · C05 travelling (V17) |
| 4 | "com um ajudante, o Ezequiel" | Os dois no barco, Ezequiel acenando | CEN-101 sol · C07 · E03 |
| 5 | "pescaria de trinta horas" | Rede sendo jogada, peixes pulando | C16 lente aberta · FX respingo |
| 6 | "Aí veio uma tempestade." | Céu escurece, raio, ondas altas, chuva | CEN-101 tempestade · C21 holandesa · FX chuva, raio (V08) |
| 7 | "O motor morreu." | Motor solta fumaça e para | C25 close · FX fumaça · E04 |
| 8 | "O rádio também." | Rádio chiando e apagando | C07 · E16 |
| 9 | "levado pro meio do oceano" | Mapa-mesa: o barquinho começa a deslizar com rastro | CEN-99 · C23 vista de cima · V05 |
| 10 | "pescava com as mãos" | Salvador pega peixe com a mão (pose esforço) | CEN-101 sol · C11 (V04) · E08 |
| 11 | "peixe cru, pássaro, tartaruga" | Três cortes rápidos com cada comida | C25 · E02, E05, E14 |
| 12 | "bebia o que tinha" | Salvador olha o céu sem nuvem, gota de suor | C07 · E05 · FX suor |
| 13 | "o Ezequiel não aguentou" | Barco à noite, só uma silhueta; a câmera se afasta devagar | CEN-101 noite · C03 recuo (V03) · E05 |
| 14 | "ficou sozinho" | Salvador sentado, abraçando os joelhos | C07 · E09 |
| 15 | "conversava com a lua" | Lua enorme, Salvador olhando pra cima | CEN-101 noite · C22 vertigem |
| 16 | "contava as estrelas" | Estrelas acendendo uma a uma (V11) | C23 vista de cima · FX brilho |
| 17 | "mais de um ano" | Mapa-mesa: o rastro cruza o oceano inteiro | CEN-99 · C20 drone |
| 18 | "viu coqueiros" | Salvador de barba, levanta a cabeça | CEN-101 sol · C25 · E16 |
| 19 | "uma ilha do outro lado do oceano" | Ilha com coqueiros no horizonte | CEN-102 · C02 push-in (V02) |
| 20 | "nadou até a areia" | Salvador cai na areia, alívio | CEN-102 · C11 (V04) · E13 |
| 21 | "medo… do mar" | Salvador na areia olha a onda chegando e recua | CEN-102 · C07 · E14 · V09 |

## Título para postar
**Principal:** Ele saiu pra pescar por 1 dia… e ficou 438 dias perdido no mar 🌊

**Alternativas:**
1. 438 dias à deriva no oceano: a história real do Alvarenga
2. Como alguém sobrevive mais de um ano perdido no mar?

**Hashtags:** #historiareal #sobrevivencia #curiosidades #oceano #animacao #fy #viral
