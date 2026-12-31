# Capas do Canetando (regras validadas)

Todas as capas feitas estão em `6-acervo/capas/<projeto>/`, e a folha com as miniaturas em `6-acervo/folhas/capas.jpg`.
O código de cada estilo está em `7-motor/capas/`.

## Regras fixas (do usuário)
- **1280×720, sem a logo do canal.**
- A capa **completa o título, não repete**. São de 2 a 4 palavras. Exemplo: título "O City pode cair, e o Haaland vai junto?" com capa "O FIM DO CITY?".
- Um rosto só, grande (40–60% da altura), com expressão forte; o olhar vai em direção ao texto.
  - Não espelhe foto com escudo ou letras na roupa: mude o jogador de lado.
- O jogador com a **roupa do clube do assunto**: o usuário pediu "coloque o Haaland com roupa do City".
- Foto em alta resolução sempre que houver. Quando a foto for pequena, avise e peça uma maior.
- Confira sempre a versão de 320 px (como aparece no celular).
- Não use foto com marca d'água de outro canal (não se corta a marca).
- Entregue de 2 a 3 versões e indique uma favorita, com o motivo.

## Modelos que o usuário mandou copiar

| Modelo | Como é | Exemplo nosso |
|---|---|---|
| **Gustavo Marques: rosto perto** | Rosto ocupando metade da tela, texto grosso (Inter Black comprimida 80%) branco + palavra em vermelho, ou **tarja vermelha** inclinada com texto branco | `haaland-gaiola/capa_K.png` "O FIM DO CITY?" (a mais aprovada), `capa_I2/I3`, `musiala/capa_N1` |
| **Gustavo Marques: tela dividida** | Duas fotos lado a lado (antes x depois, sorriso x desespero) e **caixa preta** com linha amarela + linha branca | `haaland-gaiola/capa_J`, `musiala/capa_Q1`, `capa_P3` |
| **Muniz Fut: foto de jogo** | Foto real cheia e escurecida para o azul, **frase minúscula** branca no topo (Nunito 1000, sombra suave), **seta amarela desenhada à mão** apontando o jogador | `haaland-gaiola/capa_G`, `musiala/capa_N2`, `capa_R1` |
| **Muniz Fut: fundo branco** | Fundo branco, frase **serifada preta** (DM Serif Display) terminando em ponto ou "?", seta vermelha à mão, recortes, escudos com X vermelho e check verde | `haaland-gaiola/capa_H`, `musiala/capa_N4` |
| **Victorando** | Fundo escuro vermelho com brilho, recorte grande com contorno branco + brilho, 1–2 palavras gigantes, escudo rachado | `haaland-gaiola/capa_A`, `capa_C`, `musiala/capa_P1`, `capa_N3` (com linha de batimento) |
| **Daily Dose Of Football** (canal que o usuário modelou; o vídeo "How Guardiola TRAPPED The Best Striker..." fez 319 mil views) | Rosto frontal grande e centralizado, fundo cinza ou escuro liso com degradê, texto branco grossíssimo com contorno preto dos dois lados do rosto ("IT'S [rosto] OVER"), **X vermelho à mão nos olhos**; ou um número gigante + 1 palavra vermelha ("0€ WONDERKID"); ou uma frase empilhada alternando vermelho e branco ("HATED BECAUSE...") | `haaland-gaiola/capa_D1` "É O [XX] FIM", `capa_D2` "2034 PRESO", `capa_D3` (`7-motor`: `capa_d.py`) |
| **"HOW BAD?"** (referência que o usuário mandou) | Foto real, rosto enorme à esquerda (do ombro para cima), estádio escuro desfocado com luzes, pele viva e nítida, 2 linhas sem contorno, só com sombra suave: palavra branca + palavra vermelha com "?" | `haaland-gaiola/capa_H1` "SEM SAÍDA?" (`7-motor/capas/capa_how_bad.py`) |
| **Colagem (igual ao vídeo)** | Kraft, polaroid com fita, escudo adesivo, carimbo vermelho, marca-texto | `haaland-gaiola/capa_E`, `musiala/capa_P2` |
| **Preto e branco + vermelho** | Foto dramática em P&B, círculo vermelho à mão no jogador, tarja vermelha | `musiala/capa_R2` |

## Acabamento rico (pedido do usuário: "mais textura, cor, sombras")
Código: `7-motor/capas/capa_textura_rica.py`. Exemplos: `haaland-gaiola/capa_E1`, `capa_E2` e `capa_E3`.
- **Fundo:** a própria foto do jogador, com a pessoa apagada (inpaint) para não sobrar um rosto fantasma. A foto é desfocada e pintada em duas cores (azul do clube de um lado, vermelho do outro), com brilhos radiais, raios de luz, textura de concreto e poeira.
- **Jogador:** recorte com nitidez e saturação, **rim light** colorida nas bordas (a cor de cada lado combina com o fundo) e sombra projetada grande.
- **Letras:**
  - degradê vertical (branco→cinza, vermelho claro→escuro ou dourado);
  - textura arranhada e faixa de brilho no topo;
  - contorno preto e **extrusão 3D** na cor do tom;
  - sombra suave.
- **Final:** vinheta, curva de contraste e grão.

## Peças reutilizáveis (`capa_base.py`, `capa_muniz_gustavo.py`)
- `texto(txt, alt, cor, comp=0.8, contorno)`: texto grosso comprimido com sombra.
- `recorte(nome, alt)`: recorte PNG ampliado com nitidez e contraste.
- `contorno_luz(img, larg, cor, glow)`: contorno branco + brilho colorido.
- `escudo_rachado` / `rachar`: escudo com rachaduras.
- `fundo_vermelho`, `vinheta`, `grao`.
- `seta_mao(c, [p0, p1, p2], cor)`: seta curva desenhada à mão.
- `circulo_mao`: círculo à mão.
- `texto_sombra`: frase minúscula do modelo Muniz.
- `sombra_em(c, img, x, y)`: cola com sombra.
- `tarja(...)`: caixa vermelha com texto.

## Títulos
Dê de 6 a 8 opções em 3 grupos (mistério, gancho do tema e polêmica), todas com menos de 60 caracteres. Recomende 1 ou 2 e diga qual capa combina com cada título.

## Desempenho real (aprendizado)
- **Haaland "O FIM DO CITY?" (K) + título "O City pode cair, e o Haaland vai junto"**: com ~20 h, CTR de 1,2% e 62 views, mas duração média de 3:46 de 8:04 (~47%, acima dos outros vídeos). O roteiro segura; o problema é o clique.
  - Diagnóstico: a capa repetia o título (os dois diziam "o City vai cair"), e o título soava como notícia morna, sem número.
  - Troca proposta (dez/2026), para o teste A/B do YouTube ("Testar e comparar"):
    - título **HAALAND ASSINOU ATÉ 2034… E AGORA O CITY PODE CAIR**;
    - capas `capa_M1` "PRESO ATÉ 2034" (favorita), `capa_M2` "SEM SAÍDA" e `capa_M3` "GAIOLA DE OURO", com grade dourada atrás.
  - Mais 3 capas no modelo Daily Dose, com o título modelado **COMO O GUARDIOLA PRENDEU O MELHOR ATACANTE DO MUNDO NUM TIME QUE PODE CAIR**: D1, D2 e D3.
  - Capa feita para esse título: `capa_G1` "ARMADILHA" (favorita) e `capa_G2` "SEM SAÍDA", com o Guardiola sério à esquerda e o Haaland atrás de uma grade dourada, com o rosto livre entre as barras.
  - O usuário pediu "no estilo de antes" (modelo K). Fiz `capa_K2A` "ARMADILHA DO PEP" (favorita), `capa_K2B` "PRESO PELO PEP" e `capa_K2C` (com a foto frontal), com o Guardiola à esquerda (brilho azul) e o Haaland à direita (brilho vermelho).
  - **Título escolhido pelo usuário:** "Como o City PRENDEU o Melhor Atacante do Mundo Até 2034". Capas no modelo "HOW BAD?": `capa_H1` "SEM SAÍDA?" (favorita), `capa_H2` "PRA SEMPRE?" e `capa_H3` "ERRO FATAL?". Variações: `capa_H4` "TARDE DEMAIS?" (rosto à direita), `capa_H5` "ELE ESTÁ PRESO?" (zoom maior + brilho vermelho), `capa_H6` "VALEU A PENA?".
  - Resultado: ainda a registrar.

## Santos 2027 (dez/2026)
Código: `7-motor/capas/santos_capa_s.py` (roda dentro de `videos-futebol/santos-2027/capa/`). Foto: `F02_neymar_comemora` (Neymar de braços abertos, capitão, camisa do Santos), com a torcida da própria foto (Neymar apagado por inpaint) como fundo.
- `capa_S1` "MEDO" + tarja "2027" (modelo Victorando, igual ao vídeo que modelamos), com fundo vermelho, recorte com contorno branco e escudo. **Favorita.** Combina com o título "O SANTOS QUASE CAIU… E AGORA PODE ASSUSTAR O BRASIL EM 2027", que não diz "medo".
- `capa_S2` "AGORA / É SÉRIO?" (modelo "HOW BAD?"). Combina com "DE 1 PONTO DO Z-4 À LIBERTADORES: O SANTOS VAI DAR MEDO?" e serve para o teste A/B.
- `capa_S3` caixa preta "QUASE CAIU… / AGORA ASSUSTA" (modelo Gustavo Marques). Combina com "O SANTOS 2027 PODE DAR MEDO (E O PROBLEMA NÃO É O CAMPO)".
- **Escolha do usuário:** título "O SANTOS QUASE CAIU… E AGORA PODE ASSUSTAR O BRASIL EM 2027" + `capa_S1` (MEDO 2027).
- Correção técnica: a sombra em `cola()` não pode usar `ImageChops.offset`, porque ele dá a volta na borda e cria uma faixa escura no topo ou na lateral.
- Resultado: ainda a registrar.

## Pesquisa de capas virais (17/12/2026)
Folhas: `0-estilo-validado/referencias-capas/capas_virais_1.jpg` e `capas_virais_2.jpg`. São os 40 vídeos mais recentes de Victorando, Gustavo Marques, Daily Dose e Muniz Fut, e entraram os que fizeram de 3x a 13x a média do próprio canal.
- **Um rosto enorme olhando para a câmera + 1 a 3 palavras gigantes** (branco + vermelho), com fundo escuro liso. É o padrão mais repetido. Exemplos: Daily Dose "INSUFERABLE BRAT" e "MODERN SLAVERY"; Gustavo "UM EM UM BILHÃO".
- **Metáfora desenhada no próprio jogador:** Bernardo com cicatriz de Frankenstein em "PEP CREATED A MONSTER" (3,1x); Richarlison chorando com "FODID*" escrito na testa (5,1x).
- **Cena simbólica do fim:** Victorando "FIM" com o Haaland caído, o escudo do City rachado e a taça ao lado (5,8x). É o tema do nosso vídeo do Haaland.
- **Frase entre aspas com 1 palavra vermelha:** Gustavo "SÓ EXISTE POR MINHA CAUSA" (9,6x). Só use com citação real.
- **Confronto de 2 pessoas** com gesto forte: Muniz, Blatter x CR7 (5,9x).
- **Diagnóstico da capa do Haaland que está no ar** (CTR de 1,2%): o Guardiola domina e o Haaland aparece pequeno dentro de um papel; o texto "PRESO ATÉ 2034" fica ilegível a 320 px; a cena tem muitos elementos. Nenhuma capa viral tem o rosto principal pequeno.
- **Capas feitas a partir da pesquisa** (Haaland, título "Como o Guardiola PRENDEU o Haaland Num Time Que Pode Ser Rebaixado"). Código: `7-motor/capas/capa_viral_n.py`, com corrente e cadeado desenhados e escudo rachado.
  - `capa_N1` "SEM SAÍDA / ATÉ 2034": rosto gigante e fundo escuro liso. **Favorita**, porque é a mais legível a 320 px.
  - `capa_N2` "OBRA / DO PEP": correntes e cadeado no peito, a metáfora no próprio jogador.
  - `capa_N3` "ACABOU?": escudo do City rachado e fundo vermelho, a cena do fim no estilo do Victorando.
  - Resultado: ainda a registrar.

## Santos 2027: segunda rodada, modelada na pesquisa (17/12/2026)
Folha: `referencias-capas/capas_virais_santos.jpg`, com as capas virais sobre Santos e Neymar.
- O que viralizou:
  - Victorando "Yes, I'm afraid of Santos 2027" (1,2 mi, 7x a média): o **elenco junto**, Neymar no centro fazendo "shh", fogo atrás e nenhum texto;
  - SoccerJM "Pior temporada da história" (1,9 mi): seta vermelha para baixo e o logo da Série B;
  - Gustavo "12 jogadores destruídos por Neymar" (4,7 mi, 18,8x): rosto + o lance, em tela dividida;
  - Muniz "É por isso que batem tanto no Neymar" (1,3 mi, 18,4x): foto de jogo com círculo no rosto machucado.
- Código: `7-motor/capas/santos_capa_t.py` (fogo procedural com brasas, gráfico da campanha com seta).
  - `capa_T1` "2027": elenco (Cebolinha, Gabigol, Neymar, Arthur e Coutinho) sobre fogo. **Favorita.**
  - `capa_T2` "EM 6 MESES": curva vermelha caindo até o Z-4 e verde subindo até o logo da Libertadores, com o Neymar ao lado.
  - `capa_T3` "CUIDADO, / BRASIL": rosto grande e fundo escuro.
- Resultado: ainda a registrar.

## Companheiros do Neymar no Santos (dez/2026)
Título: "O QUE ACONTECEU COM OS COMPANHEIROS DO NEYMAR NO SANTOS?". Código: `7-motor/capas/companheiros_capa_c.py` (roda em `videos-futebol/companheiros-neymar-santos/capa/`).
- `capa_C1` "15 ANOS DEPOIS... / O QUE SOBROU?": tela dividida (Gustavo Marques), 2010 em cor à esquerda; HOJE à direita com Danilo e Alex Sandro na Seleção (check verde) e André e Zé Love em P&B (X vermelho).
- `capa_C2` "QUEM VINGOU?": Neymar e Ganso de 2010 gritando, recorte grande sobre estádio escuro, texto branco + vermelho embaixo (modelo "HOW BAD?"). **Favorita**: a mais legível a 320 px e a que puxa a pergunta do título.
- `capa_C3` "15 DESTINOS": Neymar jovem no centro com contorno branco sobre fundo vermelho, André e Zé Love em P&B dos lados (Victorando).
- Sem o Robinho com ❌ na capa (tema sensível).
- Resultado: ainda a registrar.
- **Publicado (31/12/2026)** com o título "O DESTINO CRUEL DO SANTOS DE 2011" e uma capa do usuário: 5 rostos do mesmo tamanho (Robinho, Ganso, Neymar, Danilo, Arouca) e o título repetido em letra pequena embaixo.
  - Em 1 dia e 15 h: 94 views, **CTR de 1,4%**, duração média de 3:00 (de 7:38).
  - Diagnóstico: nenhum rosto domina, a capa repete o título e o texto some a 320 px.
- Capas novas para o teste A/B (código `companheiros_capa_d.py`):
  - `capa_D1` "DO TOPO / À PRISÃO": tela dividida; Neymar e Ganso em cor sobre dourado; Robinho em P&B atrás de uma grade. **Favorita**: contraste forte e o "destino cruel" explicado sem palavras.
  - `capa_D2` "QUEM VINGOU?": 5 rostos redondos com check verde (Neymar, Danilo, Ganso) e X vermelho (André, Zé Love).
  - `capa_D3` "15 ANOS / DEPOIS...": Neymar jovem gigante sobre estádio escuro.
- **Reprovado pelo usuário ("horrível"):** D1, D2, D3. O que incomodou foi o texto e a ideia, não a montagem.
- Ideia nova (`companheiros_capa_e.py`), no formato "por onde andam": painéis lado a lado, cada rosto com o destino numa etiqueta (SELEÇÃO / REALITY / VOLTOU / PAROU / PRESO). O enquadramento é feito pelo rosto (`enquadra`).
  - `capa_E1`: só os rostos. Recomendada com o título "O QUE ACONTECEU COM OS PARCEIROS DO NEYMAR NO SANTOS?".
  - `capa_E2`: time campeão de 2011 em cima e "HOJE" embaixo.
  - Resultado: ainda a registrar.
