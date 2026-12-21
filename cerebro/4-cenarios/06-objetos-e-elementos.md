# 06. Objetos e elementos de cena

Todos os objetos são **3D** (não desenhados), com materiais simples e brilhantes. Os únicos elementos 2D são personagens, rostos, gotas de suor, fumaça de raiva e algumas linhas de efeito.

## Veículos
| Objeto | Descrição | Vídeo |
|---|---|---|
| Nave "LODESTAR" | Cilindro longo preto-grafite, faixa laranja, janelas amarelas iluminadas, painéis solares em disco azul, motores com chama azul-branca | 01 |
| Zepelim | Bege-claro, aletas, com cabo e carga pendurados | 02 |
| Canhão de campanha | Rodas de madeira com raios (azul no lado alemão) | 02 |
| Sedã vermelho | Vermelho vivo `#E90617`, brilhante | 03, 04 |
| Táxis | Amarelos, faixa xadrez, número "2207"/"2217", luminoso "TAXI" | 03 |
| SUV branco, caminhonete preta, perua com laterais de madeira, carro verde-limão esportivo (com laço vermelho), hatch verde-azulado, carro laranja, conversível vermelho | Carros de jogo, com reflexos fortes | 03, 04 |
| Caminhão de tinta rosa | Baú branco com logo "P-618" rosa | 05 |

## Objetos-chave de história (o "gimmick" de cada vídeo)
| Objeto | Descrição |
|---|---|
| Vaso sanitário espacial | Branco, tampa aberta, brilho azul |
| Árvore falsa | Tronco morto estilizado (fibras de madeira esculpidas, bege e marrom), oca, com tubo de aço dentro |
| Espinho de aço | Cone cromado parafusado no centro do volante; braço robótico laranja que parafusa |
| Lata de tinta P-618 | Galão branco com rótulo vermelho; tinta vermelha caindo em espiral no branco e virando rosa |
| Cartão de cor | Quadrado rosa com etiqueta "P-618" (e folha "BAKER-MILLER PINK, 1 PINT RED + 1 GALLON WHITE, EXACTLY!") |
| Dashcam | Caixinha preta com lente e LED vermelho, presa no para-brisa |
| Sextante | Latão dourado, ocular |
| Cronômetro | Analógico prateado com ponteiro vermelho |

## Objetos de cenário reutilizáveis
- **Interfaces/telas:** telão de missão (mapa, contagem 3-2-1, "GO" verde em círculo, "NO GO" vermelho), celular com mapa ("No GPS Signal", "Searching..."), tela de bloqueio "5:47", sobreposição de dashcam (● REC, data, MPH)
- **Celular 3D com tela de app (agendego-rafael):** corpo 3D com borda colorida e tela em `CanvasTexture` 540×1170 redesenhada a cada quadro (`MeshBasicMaterial`, sem tom); estados: abertura com logo, lista "Aproveite e adicione" com toque (círculo que se expande), item marcado e total que sobe com pulso, tela de bloqueio com notificação que desce (V04), chamada final com selo e botão que surgem (V11). Fica num suporte da bancada ou na mão do personagem; a câmera faz C01 até a tela e o corte em clarão é o mergulho. Telas de marca real: recriar fiel aos prints do usuário, nunca com dados de teste.
- **Prateleira de loja com estados:** cheia com etiquetas de preço (V11), realce quente por item citado (V04), "três meses depois" com pó, teia e grãos de poeira no feixe, etiqueta que entorta (V08 → V09), produtos vendidos que somem (V08) com etiqueta "VENDIDO" (V11).
- **Ficha que cai ("caiu a ficha"):** ficha dourada cai na cabeça (V08), quica (V09) e rola para o chão, com tremor de câmera.
- **Placas:** PARE (vermelha octogonal), "PLEASE", "ALL-WAY", "SPEED LIMIT 25", "SEAT BELT CHECKPOINT", "HEAD", "WASTE VENT", "POD C", "C-4"
- **Placar mecânico** de números de virar com moldura de lâmpadas (letreiro de cassino)
- **Mobília:** mesas de refeitório, bancos de metal, mesa de escritório, cadeira vermelha, consoles
- **Guerra:** sacos de areia, caixas de munição, escadas de madeira, estacas de arame farpado, lampiões, periscópio, mapa com miniaturas, serrote, machado, pá
- **Dinheiro:** maços de notas verdes (`#7FBF8A`), em pilhas ou em chuva

## Efeitos (VFX)
| Código | Efeito | Aparência | Uso |
|---|---|---|---|
| FX01 | **Gota de suor** | Gota azul 2D com contorno | Tensão (todos os vídeos) |
| FX02 | **Fumaça de raiva** | Nuvenzinhas brancas 2D saindo do topo da cabeça | Fúria |
| FX03 | **Faíscas de impacto** | Estrelinhas e cruzes amarelas, pedaços voando | Batidas leves |
| FX04 | **Fumaça/poeira 3D** | Nuvens cinzas volumétricas | Batidas, freadas, motor |
| FX05 | **Lascas de madeira** | Pedaços 3D bege girando | Machado, balas na árvore |
| FX06 | **Flash de disparo** | Estrela de luz amarela/branca | Tiros |
| FX07 | **Rastro de projétil** | Bala de cobre 3D + linhas de velocidade brancas | Câmera lenta |
| FX08 | **Partículas cintilantes** | Pó branco brilhante (purpurina) | Água congelada no espaço, estrelas |
| FX09 | **Bolha d'água** | Esfera transparente com faixa amarela → ferve (vapor) → congela (rachaduras brancas) → ícone de floco de neve hexagonal | Explicação científica |
| FX10 | **Chuva de dinheiro** | Notas verdes voando e soterrando a cena | Lucro |
| FX11 | **Rachaduras/veias vermelhas** | Linhas vermelhas brilhantes, ramificadas, saindo do personagem para a parede e o chão | Raiva/violência |
| FX12 | **Destruição em blocos** | Blocos de concreto rosa voando, poeira | Preso destruindo a cela |
| FX13 | **Splash/anéis d'água** | Anéis concêntricos na lama | Objeto caindo |
| FX14 | **Raio de luz volumétrico** | Feixe pela janela gradeada | Prisão |
| FX15 | **Bloom/halo** | Brilho em luzes, Sol, lâmpadas, telas | Constante |
| FX16 | **Chuva** | Riscos finos brancos + gotas no vidro | Cena de chuva |
| FX17 | **Chama de motor** | Cone azul-branco brilhante | Nave |
| FX18 | **Tinta em espiral** | Fluido vermelho girando no branco | Mistura de tinta |
