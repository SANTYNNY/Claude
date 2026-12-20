# Roteiro 11: Quem dorme tarde todo dia (mesmo vídeo do modelo, com outras palavras)

**Modelo:** o Reel que o usuário enviou (44 s, lista de 6 problemas de quem dorme tarde). Este roteiro mantém o assunto, a ordem, os 6 itens e o fechamento do modelo, e reescreve todas as frases para não copiar o texto. A chamada final não cita o canal do modelo.

**Duração:** cerca de 44 s · **Formato:** 9:16 · **Planos:** cerca de 22

## Narração (para o ElevenLabs, ≈ 115 palavras)

> Dormir tarde todo dia cobra seis preços. E o último é a raiz de todos os outros.
>
> Manda esse vídeo pra aquele amigo que só deita de madrugada.
>
> Um: pavio curto. Qualquer coisinha já tira do sério.
>
> Dois: explosão. Estoura por pouca coisa, e na hora.
>
> Três: memória falhando. Não some tudo, mas some o detalhe.
>
> Quatro: cabeça dispersa. Não consegue ficar numa coisa só.
>
> Cinco: desânimo. Nada dá vontade.
>
> Seis: exaustão. Passa o dia moído, porque o corpo e a cabeça nunca têm tempo de recarregar.
>
> Faz o teste: uma semana deitando mais cedo, e repara na mudança.
>
> E aí, qual número é você? Escreve aqui embaixo.

## Fala por fala: o modelo e a nossa versão
| Modelo | Nossa versão |
|---|---|
| Quem dorme tarde todo dia tem esses seis problemas | Dormir tarde todo dia cobra seis preços |
| E o último explica todos os outros | E o último é a raiz de todos os outros |
| Manda … pro amigo que só dorme de madrugada | Manda … pro amigo que só deita de madrugada |
| 1. Mau humor: qualquer coisinha já irrita | 1. Pavio curto: qualquer coisinha já tira do sério |
| 2. Agressividade: explode por tudo e rapidinho | 2. Explosão: estoura por pouca coisa, e na hora |
| 3. Memória fraca: não esquece tudo, mas esquece as coisas pequenas | 3. Memória falhando: não some tudo, mas some o detalhe |
| 4. Distração: não consegue focar numa coisa só | 4. Cabeça dispersa: não consegue ficar numa coisa só |
| 5. Tristeza: não tem vontade de fazer nada | 5. Desânimo: nada dá vontade |
| 6. Cansaço: … nunca têm tempo de se recuperar | 6. Exaustão: … nunca têm tempo de recarregar |
| Dorme mais cedo uma semana e vê a diferença | Faz o teste: uma semana deitando mais cedo |
| Qual desses é você? Comenta o número | Qual número é você? Escreve aqui embaixo |

## Visual (as mesmas cenas do modelo, no nosso estilo)
O personagem é 2D, chapado e original, no molde da biblioteca. Os cenários são 3D com `realce.js`.

**Personagem:**
- **Caio**, o notívago. Moletom de capuz mostarda `#E5A92E` com cordão, cabelo bagunçado escuro e olheiras roxas.
- As olheiras somem no final.
- É diferente do modelo, que usa moletom verde. Usa só expressões da biblioteca (E01–E18).

**Cenários** (os novos entram na biblioteca antes de usar):

| Código | Cenário | Situação |
|---|---|---|
| CEN-75 (novo) | Quarto à noite | janela com prédios acesos e lua, cama de edredom azul, criado-mudo com relógio digital vermelho |
| CEN-75 (manhã) | Quarto | o mesmo quarto de manhã: sol na janela, despertador marcando 07:00 |
| CEN-76 (novo) | Cozinha de manhã | bancada verde-água, azulejos creme, torradeira vermelha, caneca e janela com sol |
| CEN-21 | Escritório (versão em casa) | notebook, notificações voando, prateleira de livros coloridos |
| CEN-74 | Sala de casa | versão chuva: janela com chuva e sofá rosa |
| CEN-18 | Rua comercial | prédios coloridos, para o cansaço andando |

**Elementos fixos:**
- **Lista lateral 1–6** no canto esquerdo. Cada item aparece por escrito quando é falado (V11).
- **Bateria** no canto direito, do item 6 em diante.
- **Legenda** palavra por palavra.

## Decupagem
| # | Tempo | Fala | Cena | Códigos |
|---|---|---|---|---|
| 1 | 0,0–1,8 | "Dormir tarde todo dia" | Close no relógio do criado-mudo, 03:00 piscando em vermelho; a câmera recua e mostra o quarto escuro | CEN-75 noite · C01 push-out · V02 · FX relógio |
| 2 | 1,8–3,6 | "cobra seis preços." | Caio deitado, sentado na cama, rosto iluminado pelo celular, olheiras; aparece a lista 1–6 vazia | CEN-75 · C07 · E04 · M01 · V07 · lista V11 |
| 3 | 3,6–5,8 | "E o último é a raiz de todos os outros." | Caio arregala os olhos para o celular | CEN-75 · C25 · E02 · V04 |
| 4 | 5,8–8,6 | "Manda esse vídeo pra aquele amigo" | Mergulho na tela: conversa com "Amigo, online" e "ainda acordado?" | C08 mergulho · V02 · FX tela |
| 5 | 8,6–9,8 | "que só deita de madrugada." | Chega um vídeo na conversa: "6 preços de quem dorme tarde", 03:12 | FX tela (V11) |
| 6 | 9,8–11,0 | "Um: pavio curto." | Cozinha de manhã, Caio emburrado com caneca; o item 1 entra na lista | CEN-76 · C07 · E05 · V07 · lista V11 |
| 7 | 11,0–13,0 | "Qualquer coisinha já tira do sério." | O café respinga na roupa; ele franze a testa | CEN-76 · C21 holandesa · E09 · FX respingo V08 |
| 8 | 13,0–14,4 | "Dois: explosão." | A torradeira solta fumaça e a torrada queima | CEN-76 · C17 primeiro plano · FX fumaça · lista V11 |
| 9 | 14,4–16,6 | "Estoura por pouca coisa, e na hora." | Caio fica vermelho de raiva, com fumaça saindo da cabeça e tremor | CEN-76 · C11 · E15 · FX tremor V08 |
| 10 | 16,6–18,2 | "Três: memória falhando." | Caio parado na porta, com um "?" amarelo em cima da cabeça | CEN-75 corredor · C05 · E16 · FX "?" V11 · lista |
| 11 | 18,2–20,0 | "Não some tudo," | Close no rosto confuso | C07 · E16 · V07 |
| 12 | 20,0–21,8 | "mas some o detalhe." | As chaves esquecidas brilham na mesinha, com estrelinhas | C16 lente aberta · FX brilho V11 |
| 13 | 21,8–23,6 | "Quatro: cabeça dispersa." | Caio no notebook, notificações pulando em volta | CEN-21 casa · C18 troca de foco · E04 · FX notificações V11 · lista |
| 14 | 23,6–25,6 | "Não consegue ficar numa coisa só." | O olhar pula de uma notificação para outra | CEN-21 · C19 grua em arco · E04 · olhar V07 |
| 15 | 25,6–27,0 | "Cinco: desânimo." | Caio largado no sofá rosa, chuva na janela | CEN-74 chuva · C03 · E10 · lista |
| 16 | 27,0–28,6 | "Nada dá vontade." | Ele afunda no sofá | CEN-74 · C07 · E10 · V05 |
| 17 | 28,6–30,0 | "Seis: exaustão." | Caio andando na rua, se arrastando; bateria em 5% | CEN-18 · C05 · E11 · M02 lento · bateria · lista |
| 18 | 30,0–34,2 | "Passa o dia moído, porque o corpo e a cabeça nunca têm tempo de recarregar." | A bateria cai para 4%; corta para a cama às 07:00, com o despertador tocando e a bateria em 35% | CEN-18 → CEN-75 · C20 drone · FX bateria |
| 19 | 34,2–37,4 | "Faz o teste: uma semana deitando mais cedo," | Relógio às 22:00, Caio dormindo tranquilo, "Z" subindo, bateria enchendo até 45% | CEN-75 noite · C01 · E13 dormindo · FX Z (V06) |
| 20 | 37,4–39,6 | "e repara na mudança." | Manhã: Caio acorda e se espreguiça de braços para cima, sem olheiras, bateria em 100% | CEN-75 manhã · C22 vertigem · E01 · V04 · bateria V11 |
| 21 | 39,6–42,0 | "E aí, qual número é você?" | Caio aponta para a câmera e a lista completa brilha | CEN-75 manhã · C25 · E14 · M09 apontar |
| 22 | 42,0–44,0 | "Escreve aqui embaixo." | Balão de fala "QUAL DESSES É VOCÊ? COMENTA O NÚMERO" | C07 · FX balão V11 |

**Títulos amarelos no topo:**
- "6 PREÇOS DE DORMIR TARDE"
- "1 · PAVIO CURTO"
- "2 · EXPLOSÃO"
- "3 · MEMÓRIA FALHANDO"
- "4 · CABEÇA DISPERSA"
- "5 · DESÂNIMO"
- "6 · EXAUSTÃO"
- "FAZ O TESTE"

## Título para postar (sugestão)
- **Principal:** Dormir tarde todo dia cobra 6 preços 😴 (o último explica todos)
- **Alternativas:**
  - Você dorme depois da meia-noite? Olha o que isso faz com você 🌙
  - O 6º problema de quem dorme tarde explica todos os outros 😳
- **Hashtags:** #sono #dormirbem #saude #curiosidades #vocesabia #madrugada #animacao #reels #fy
