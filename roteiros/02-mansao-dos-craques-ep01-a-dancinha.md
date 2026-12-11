# A Mansão dos Craques, episódio 1: "A Dancinha"

- **Estilo:** `cerebro-futebol-2d/`. 2D, 16:9, 1920×1080, 24 qps.
- **Duração:** cerca de 2 min 20 s.
- **Estrutura:** os 10 blocos de `cerebro-futebol-2d/6-historia/estrutura-narrativa.md`.
- **Elenco:** `PER-01` Tadeu, `PER-02` Kaique, `PER-03` Bené, `PER-04` Juninho, `PER-05` goleiro rival (`cerebro-futebol-2d/2-personagens/elenco.md`).
- **Sátira:** jogador que se preocupa mais com a comemoração viral do que com o jogo.
- **Virada irônica:** o goleiro medroso vira o rei da dancinha sem querer.

**Legenda dos códigos:**
- `FU`: fundo (imagem de cenário vazio)
- `PO`: pose de personagem (imagem sobre fundo verde)
- `EX`: expressão
- `GE`: gesto
- `MV`: movimento de corpo
- `CA`: câmera
- `TR`: transição
- `GR`: grafismo
- `FX`: efeito
- `CN`: tipo de cenário da biblioteca

Os prompts de cada imagem estão em `02-mansao-dos-craques-ep01-prompts.md`.

---

## Bloco 1: Abertura (0:00–0:10)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P01 | 0:00–0:06 | `FU-01` | Tour aéreo pela mansão no morro sobre o mar. `CA06`: push lento + pan da direita para a esquerda (`V02`). Fanfarra | **NARRADOR** (voz grave de trailer): "O que acontece quando os craques mais mimados do futebol moram todos... na mesma casa?" |
| P02 | 0:06–0:10 | `FU-01` (aproximado na fachada) | `TR02` chicote, depois push rápido na fachada | **NARRADOR:** "Eles param de ser educados... e começam a ser verdadeiros." |

## Bloco 2: Cartelas (0:10–0:34)
Fundo `CN-08` (cartela dourada, gerada por mim no motor). Em cada personagem:
1. close dele falando (`PO-x1`), 2,5 s
2. `TR02` chicote
3. corpo inteiro com o nome em cursiva dourada (`GR02`, `PO-x2`), 2 s
4. `TR03` flash dourado

| Plano | Tempo | Imagem | Ação | Fala |
|---|---|---|---|---|
| P03 | 0:10–0:15 | `PO-T1` → `PO-T2` | Tadeu: `EX02` (olhos fechados, orgulho), `GE01`. Corpo inteiro de braços cruzados `GE06` | **TADEU:** "Eu já ganhei tudo no futebol. Em 94. No videogame... mas ganhei." |
| P04 | 0:15–0:20 | `PO-K1` → `PO-K2` | Kaique: `EX09`, pisca para a câmera. Corpo inteiro em pose de herói `GE13` | **KAIQUE:** "Eu não driblo o zagueiro. O zagueiro é que me pede selfie." |
| P05 | 0:20–0:27 | `PO-B1` → `PO-B2` | Bené: `EX10` calmo, depois `EX15` ao listar os medos. No corpo inteiro, encolhido e tímido | **BENÉ:** "Eu não tenho medo de pênalti. Tenho medo de pombo, de escuro, de elevador... de pênalti, não." |
| P06 | 0:27–0:31 | `PO-J1` → `PO-J2` | Juninho: `EX13`, sorriso de aparelho. Corpo inteiro dando tchau | **JUNINHO:** "Eu sou da base. A minha mãe ainda passa o meu uniforme." |
| P07 | 0:31–0:34 | `PO-T2` + `PO-K2` + `PO-B2` + `PO-J2` em fila | Título `GR03` "A MANSÃO DOS CRAQUES" em dourado, com o elenco em fila. `CA03` pull lento | **NARRADOR:** "Isto é... A Mansão dos Craques!" |

## Bloco 3: Gancho (0:34–0:42)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P08 | 0:34–0:39 | `FU-02` + `PO-K3` + `PO-J3` + `PO-B3` | Sala de estar. Kaique grava selfie dançando (`MV06`, ciclo de 2 poses). Juninho imita atrás, sempre meio tempo atrasado. Bené espia de trás do sofá cobrindo os olhos. `CA01` + balanço | **KAIQUE:** "Três, dois, um... gravando! A Dança do Tubarão!" |
| P09 | 0:39–0:42 | `FU-02` (close) + `PO-B3` | Corte para Bené: reação muda `EX08` | **BENÉ** (sussurrando): "Isso é dança ou é um ataque?" |

## Bloco 4: O plano (0:42–0:58)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P10 | 0:42–0:51 | `FU-03` + `PO-K1` | **Confessionário** Kaique. Placa `GR01` "KAIQUE DOURADO / Real Tubarão". `CA02` push lento. Gestos `GE02`, depois `GE03` | **KAIQUE:** "O patrocinador vai dar um contrato milionário pra melhor comemoração de gol da casa. Eu tenho dois milhões de seguidores. Três, se contar os meus perfis falsos." |
| P11 | 0:51–0:58 | `FU-04` + `PO-J1` | **Confessionário** Juninho. Placa "JUNINHO PIPOCA / E.C. Gaivota". `EX13`, depois `EX17` | **JUNINHO:** "Eu sigo ele em todos os perfis. Até nos falsos. Fui eu que criei." |

## Bloco 5: Escalada (0:58–1:30)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P12 | 0:58–1:04 | `FU-02` + `PO-T3` | Tadeu entra apitando e aponta (`GE05`, `EX05`). `CA07` zoom de impacto no apito | **TADEU:** "Chega de dancinha! Amanhã é a final do Torneio da Mansão. E vai ter pênalti!" |
| P13 | 1:04–1:09 | `FU-02` + `PO-B3` | Bené levanta de trás do sofá em pânico (`EX15`, `MV04`) | **BENÉ:** "Pênalti? À noite? No escuro?" |
| P14 | 1:09–1:13 | `FU-02` + `PO-T3` | Tadeu, seco | **TADEU:** "Tem refletor, Bené." / **BENÉ** (fora de quadro, agudo): "Refletor também me assusta." |
| P15 | 1:13–1:21 | `FU-03` + `PO-T1` | **Confessionário** Tadeu. Placa "PROF. TADEU BIGODE / Técnico". `EX02`, depois `GE01` | **TADEU:** "No meu tempo, gol se comemorava com um aperto de mão. E com bigode. Muito bigode." |
| P16 | 1:21–1:30 | `FU-05` + `PO-T4` + `PO-K4` + `PO-J4` + `PO-B4` | Treino no campinho de dia. Kaique corre para a bola dançando e chuta longe (`MV06` + `MV10`). Juninho imita e cai sentado (`MV05`). Bené pula de olhos fechados gritando. `TR02` entre as 3 batidas (repetição em 3) | **TADEU:** "Kaique! É pra bater, não pra rebolar!" / **KAIQUE:** "Professor, isso é conteúdo." |

## Bloco 6: Clímax (1:30–2:00)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P17 | 1:30–1:35 | `FU-06` + `PO-T6` + `PO-K1` | Noite, refletores. Placa desenhada "4 x 4" (`GR05`). Tadeu, de mãos na cintura, fala com Kaique. `CA02` | **TADEU:** "Último pênalti. Kaique, é com você. E SEM dancinha." / **KAIQUE:** "Confia, professor." |
| P18 | 1:35–1:40 | `FU-06` + `PO-K4` → `PO-K5` | Kaique corre... e começa a dançar no meio da corrida. Escorrega, voa (`MV05`) e cai (`CA08` tremor) | (efeito: escorregão, "crec") |
| P19 | 1:40–1:44 | `FU-07` + `PO-K5` | Kaique no chão, segurando a coxa (`EX08`) | **KAIQUE:** "Puxei a coxa... e a música!" |
| P20 | 1:44–1:48 | `FU-07` (close) + `PO-T5` | **Tela vermelha de raiva** `FX01` + `MV07` | **TADEU:** "E AGORA, QUEM VAI BATER?!" |
| P21 | 1:48–1:53 | `FU-07` + `PO-B2` + `PO-J5` | Todos olham para o Bené: `CA07` zoom de impacto nele. `EX15` | **BENÉ:** "Eu?! Eu sou goleiro!" / **JUNINHO:** "Vai, Bené! Fecha o olho e chuta!" |
| P22 | 1:53–2:00 | `FU-06` + `PO-B5` + `PO-G1` → `PO-G2` | Bené corre de olhos fechados e chuta. A bola bate no travessão, **na cabeça do goleiro rival** e entra. Silêncio de 1 s | (efeitos: "tóim", "plóc", rede) |

## Bloco 7: Virada irônica (2:00–2:12)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P23 | 2:00–2:06 | `FU-07` + `PO-B6a`/`PO-B6b` + `PO-J5` | Bené treme sem parar, de braços para cima (alterna 2 poses a cada 2 quadros, `MV07`). Juninho filma empolgado | **JUNINHO:** "Gente... ele tá dançando!" / **BENÉ:** "Não é dança, é medo!" |
| P24 | 2:06–2:12 | `FU-07` + `PO-K5` | Kaique no chão, apontando | **KAIQUE:** "Ele roubou a minha dancinha!" |

## Bloco 8: Piada final / botão (2:12–2:28)

| Plano | Tempo | Imagem | Ação e câmera | Fala |
|---|---|---|---|---|
| P25 | 2:12–2:18 | `FU-03` + `PO-K6` | **Confessionário** Kaique, com bolsa de gelo na cabeça, mostrando o celular (tela desenhada por mim: "DANÇA DO MEDO, 50 mi de visualizações") | **KAIQUE:** "Cinquenta milhões de visualizações. E o patrocinador contratou... ele." |
| P26 | 2:18–2:23 | `FU-04` + `PO-B7` | **Confessionário** Bené, segurando o contrato e tremendo de leve | **BENÉ:** "Eu fiquei tão feliz... que tô tremendo de novo." |
| P27 | 2:23–2:28 | `FU-03` + `PO-T1` | **Confessionário** Tadeu. `EX02` | **TADEU:** "Eu sempre disse: pênalti é coisa de goleiro. Desde 94." |

## Bloco 9: Créditos e cartela final (2:28–2:40)
- `TR07` fade, créditos sobre fundo preto em letra dourada.
- Cartela "Inscreva-se" (`GR06`): fundo dourado com Juninho (`PO-J3`) tentando a "Dança do Medo".
  - **JUNINHO:** "Se inscreve aí! Eu tô treinando a dança do Bené!"

---

## Vozes (4 personagens + narrador)

| Personagem | Tipo de voz |
|---|---|
| Narrador | grave, de trailer de reality |
| Tadeu | rouco, 60 anos |
| Kaique | jovem e animado |
| Bené | grave e suave, que vira falsete no susto |
| Juninho | adolescente agudo |

As vozes podem ser gravadas por você e amigos, ou geradas em uma ferramenta de voz. Eu monto a sincronia labial a partir do áudio.
