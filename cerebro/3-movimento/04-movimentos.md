# 04. Movimentos (personagens e câmera)

## A. Movimento dos personagens

Os bonecos são "recortes" (cut-out): o corpo inteiro é um cartão que **desliza, gira e balança** no espaço 3D. Braços e pernas (traços) mudam de pose em poucos quadros.

| Código | Movimento | Como é feito | Exemplo |
|---|---|---|---|
| M01 | **Respiração/idle** | Leve sobe e desce do corpo e da cabeça (1–3% da altura) | Quase todo personagem parado |
| M02 | **Caminhada** | Pernas de palito alternam em tesoura, o corpo quica levemente, o cartão desliza pelo chão | Preso entrando na cela, chefe à noite |
| M03 | **Gesto de braço** | O braço vira para cima e aponta com o dedo ou a bolinha da mão; segura objeto | Diretor "dedo para cima", cientista com cronômetro |
| M04 | **Inclinar/curvar** | O cartão inteiro inclina 10–20° | Chefe se inclinando na janela do carro, golpista mancando |
| M05 | **Flutuar** | Sobe devagar, leve rotação | Novato saindo do saco de dormir |
| M06 | **Segurar objeto 3D** | O objeto é 3D e a mão 2D fica "colada" nele | Machado, pincel, cronômetro, sextante, binóculo, celular |
| M07 | **Ação de esforço** | Pose repetida em 2–3 quadros-chave (machado, serrote, queda de braço) + tremor | Soldado cortando a árvore |
| M08 | **Ser arremessado/cair** | Gira no ar, entra em cena por baixo | Presos jogados na cela |
| M09 | **Sentar/dirigir** | Só a parte de cima aparece, mãos no volante, o corpo balança com o carro | Motoristas |
| M10 | **Comemoração** | Braços para cima, pulinhos | Golpista no dinheiro, multidão |
| M11 | **Sincronia de coro** | Grupo com o mesmo movimento ou levemente defasado | Soldados alemães carregando escada |
| M12 | **Aparecer por dissolução** | O personagem surge em fusão (crossfade) junto com a mudança de tempo | Noite → dia |
| M13 | **Golpe com ferramenta** | Alto → golpe em 2 quadros com rastro → contato segurado com lascas (`pose:'golpe'`/`'golpe1'`) | Machado, marreta (ref 11) |
| M14 | **Cavar com pá** | Enfia, ergue com terra, joga (`pose:'cavando'`) | Cavar a cova (ref 09) |
| M15 | **Carregar andando** | Objeto na barriga + caminhada (`pose:'carregando'` + `walk`) | Caixas, baldes (ref 07, 06) |
| M16 | **Carregar a dois** | Braços baixos, objeto 3D comprido (`pose:'carregando_baixo'`) | Escada (ref 11) |
| M17 | **Empurrar** | Cartão inclinado 8° para a frente, pés firmes (`pose:'empurrando'`) | Canhão (ref 11) |
| M18 | **Girar válvula/botão** | Um quarto de volta por vez (`pose:'girando'`) | Câmara (ref 12) |
| M19 | **Bater/martelar** | Sobe devagar, desce em 2 quadros (`pose:'batendo'`) | Porta, prego |
| M20 | **Comer** | À boca em 2 quadros, mordida de uma vez, mastiga (`pose:'comendo'`) | Fruta (ref 08) |
| M21 | **Beber da caneca** | Cabeça para trás (`pose:'bebendo_caneca'`) | Pirata (ref 13) |
| M22 | **Arremessar** | Prepara, solta em 2 quadros, acompanha (`pose:'arremessando'`) | Bola, pedra |
| M23 | **Binóculo/luneta** | Duas mãos no rosto (`pose:'binoculo'`) | Vigia (ref 11) |
| M24 | **Pendurado** | Pernas em pêndulo (`pose:'pendurado'`) | Corda e contrapeso (ref 13) |
| M25 | **Arrastar alguém** | Inclinado para trás, o outro deitado (`pose:'arrastando'`) | Médico arrastado (ref 09) |
| M26 | **Levar um golpe** | Amasso para trás e rebote V11, estrela (`pose:'atingido'`) | Ovo, caneca (ref 07, 13) |
| M27 | **Correr** | Passo de 8 quadros, joelho alto, inclinado (`pose:'correndo'`) | Correr para o mar (ref 08) |
| M28 | **Digitar/escrever** | Toques alternados (`pose:'digitando'`) | Escritório |
| M29 | **Gags de corpo** | Pernas para fora do lixo, nadar com objeto, close de mão gigante | Ref 10, 12 |
| M30 | **Pintar com pincel** | Pincelada sobe e desce (`pose:'pintando'`, `prop:'pincel'`) | Pintar o tanque (roteiro 50) |

Detalhes medidos quadro a quadro, tempos e uso no motor de M13–M29: `10-acoes-do-corpo.md` (código `7-motor/acoes-corpo.js`).

Observação: personagens **projetam sombra no chão 3D** e são encobertos por objetos 3D (bancadas, sacos de areia, portas, janelas de carro). Isso vende a integração.

## B. Movimento de câmera

Medição automática em todos os quadros: a câmera fica praticamente parada em só **1,8–6,9%** dos quadros. A diferença média entre quadros fica entre 9 e 14 (escala 0–255).

| Código | Movimento | Descrição | Duração típica | Exemplos (vídeo · tempo) |
|---|---|---|---|---|
| C01 | **Empurrão lento (push-in)** | Aproxima 5–20% durante o plano; é o "estado padrão" | 2–5 s | Todos; bunker do general (02 · 31 s) |
| C02 | **Recuo revelador (pull-back)** | Começa num detalhe e abre para revelar o contexto | 1–3 s | Tela da missão que vira pôster na parede (01 · 9,7 s); cronômetro → cientista (05 · 20 s) |
| C03 | **Órbita** | Gira em volta do objeto ou personagem (30–90°) | 2–6 s | Cabine de vidro da nave (01 · 20–24 s); árvore falsa (02 · 48 s) |
| C04 | **Sobrevoo/drone (crane-up)** | Sobe e se afasta em vista aérea da cidade, campo ou estrada | 2–6 s | Cidade (03 · 4–7 s); terra de ninguém (02 · 4–6 s); prisões no país (05 · 39–42 s) |
| C05 | **Travelling acompanhando veículo** | Segue o carro ou a nave lateralmente ou por trás | 1–4 s | Carros na estrada (04 · 1–5 s); casco da nave (01 · 30 s) |
| C06 | **Câmera subjetiva (POV)** | Visão do motorista, do periscópio, do binóculo, do celular | 1–4 s | Painel do SUV (04 · 5 s); celular sem GPS (01 · 56 s) |
| C07 | **Macro/close de objeto** | Bem perto de um mecanismo, com leve deslocamento | 1–3 s | Espinho sendo parafusado (03 · 20 s); tinta misturando (05 · 6 s) |
| C08 | **Atravessar objeto ("through")** | A câmera entra num buraco, cano, tela ou janela e sai em outra cena | 0,5–2 s | Cano → túnel → espaço (01 · 37–40 s); furo de bala → árvore oca (02 · 48 s) |
| C09 | **Corte transversal (cutaway)** | O chão, a árvore ou a parede "abrem" em seção para mostrar o interior | 2–5 s | Bunker subterrâneo (02 · 27–31 s); túnel sob a árvore (02 · 53 s) |
| C10 | **Inclinação (tilt)** | Sobe ou desce mostrando algo alto | 1–2 s | Árvore gigante (02 · 0 s); placar "dias sem batida" (03 · 32 s) |
| C11 | **Chicote/zoom rápido** | Movimento muito rápido com motion blur, 2–4 quadros; serve de transição | 0,1–0,2 s | Os trechos de 0,1 s detectados (diferença > 40) em todos os vídeos |
| C12 | **Moldura de dispositivo** | A imagem passa a ter a interface do aparelho (REC, data, MPH; mira de sextante; tela de celular) | 2–5 s | Dashcam (04 · 55–60 s); sextante "LOCK" (01 · 59,7 s) |
| C13 | **Câmera lenta dramática** | Projétil ou objeto em câmera lenta com rastro | 1–2 s | Bala de cobre atravessando a lama (02 · 42,7 s) |
| C14 | **Leve tremor** | Shake curto em impacto ou explosão | 0,2–0,5 s | Batidas de carro, tiro no capacete |
| C15 | **Contra-plongée heroico** | Câmera baixa olhando o personagem ou objeto de baixo | 1–3 s | Soldado e árvore (02 · 0 s); chefe com placas de PARE (03 · 8 s) |
| C16 | **Lente aberta baixa (grande-angular)** | Câmera a 0,3–0,6 m do chão, lente de 70–85°, avançando entre fileiras ou no corredor. As linhas correm para o centro | 1,5–3 s | Corredor de máquinas (06 · 5–10 s); túnel do laboratório (07 · 2–5 s); rua na neve (09 · 18 s) |
| C17 | **Primeiro plano desfocado** | Um objeto (folha, garrafa, bicicleta, gato) a menos de 1 m da câmera fica borrado e emoldura o personagem nítido | 1,5–3 s | Beco com gato e bicicleta (06 · 29–37 s); máquina na frente (07 · 12–17 s) |
| C18 | **Troca de foco (rack focus)** | O foco passa do primeiro plano para o personagem (ou o contrário) durante o plano | 1,5–2,5 s | Folha com seiva → fundo (08 · 21–24 s) |
| C19 | **Grua em arco** | A câmera sobe por cima do personagem ou objeto e desce do outro lado (caminho curvo) | 2–3 s | Sino no túmulo (09 · 2–5 s) |
| C20 | **Drone que mergulha** | Da vista aérea (cidade, ilha, floresta) desce até a altura do rosto, com a lente fechando | 2–4 s | Cidade de neon (06 · 2–4,5 s); ilha (08 · 3–6 s, ao contrário) |
| C21 | **Inclinação holandesa** | A câmera gira 6–10° no próprio eixo: tensão, susto, algo errado | 1–2 s | Close do chefe furioso (07 · 5 s) |
| C22 | **Zoom de vertigem** | A câmera chega perto enquanto a lente abre: o personagem fica do mesmo tamanho e o fundo "estica" | 1,5–2,5 s | Momento da descoberta (07 · 33 s) |
| C23 | **Vista de cima** | Câmera alta (50–70°) com giro lento; o personagem continua de frente (é recorte 2D: nunca 90°) | 1,5–3 s | Lixeira (10 · 11 s); quadro de avisos (10 · 46–51 s) |
| C24 | **Por cima do ombro** | Um personagem bem perto, na beira do quadro, e o outro no foco | 1,5–3 s | Pescador de chapéu e caixa (10 · 6–9 s) |
| C25 | **Close extremo de lente aberta** | O rosto enche o quadro com lente de 65–80°; o fundo se curva | 1–2 s | Chefe gritando (07 · 5–6 s); caixa (10 · 2–6 s) |
| C26 | **Corte no movimento** | O plano é um pedaço de um movimento maior: começa embalado e freia (`u0`≈.35) ou corta acelerando (`u1`≈.7). Dois planos seguidos continuam o mesmo movimento | 0,7–1,5 s | 74% dos planos de 06–13 (09-curvas, "Curvas medidas") |
| C27 | **Céu no fundo, de baixo** | Câmera a 0,5 m do chão, lente de 80–85°, olhando para cima: o personagem contra o céu pintado de nuvens | 1–2,5 s | Árvore falsa (11 · 0–6 s, 50–60 s) |
| C28 | **Corte em seção** | O objeto (tubo, sino, navio, corpo) aparece cortado ao meio, com o interior iluminado e o personagem dentro | 2–4 s | Câmara e sino (12 · 6–10 s, 24–28 s) |
| C29 | **Voo contínuo pelo cenário** | Uma tomada só, de 6 a 12 s, cobrindo várias frases: do alto da cidade desce até a rua, passa por objetos e termina no personagem (ou o caminho inverso). `cam:{caminho:[[x,y,z],...], olhar:[...], c:'V03'}` | Abertura, apresentar o mundo, ligar dois lugares sem corte (ref. 14, 0–10 s) |
| C30 | **Entrar e sair do carro (ou janela, porta)** | A câmera atravessa a janela do carro até o close do motorista, ou sai do interior pelo para-brisa até o plano geral. Exige o interior modelado no mesmo lugar do exterior | Passar de fora para dentro, intimidade, revelar quem está dentro (ref. 14, 0,5–2 s e 55–60 s) |
| C31 | **Mergulho no objeto** | Push-in contínuo até o detalhe (volante, painel, mecanismo), terminando em macro | Explicar como algo funciona (ref. 14, 27–32 s) |
| C32 | **Travessia por primeiro plano** | A câmera desliza rente a objetos do cenário (placas, carros, postes) que passam na frente e revelam o personagem atrás, com paralaxe | Chegar ao personagem no meio do mundo (ref. 14, 8–9,5 s) |
| C33 | **Subida pela fachada** | Grua que sobe da multidão na calçada até a placa ou janela do prédio | Revelar um letreiro, um número ou quem está lá em cima (ref. 14, 38–44 s) |

### Padrões de uso
- **Abertura (0–1,5 s):** C01 ou C15 já com ação (machado, batida, pintura, freada) + a primeira palavra.
- **Exposição de contexto:** C04 sobrevoo ou C02 recuo.
- **Explicação de mecanismo:** C07 macro → C08 atravessar → C09 corte transversal.
- **Clímax/reviravolta:** C08 ou C11 rápido + close de reação.
- **Ritmo das referências 11–13:** cerca de 70% dos planos com corte no movimento (C26), 1 em cada 3 com lente aberta baixa (C16/C27).
- **Ritmo das referências 06–10:** a cada 3 ou 4 planos, um plano com lente aberta (C16/C25) ou primeiro plano desfocado (C17). Use C20 para abrir um cenário novo e C21 ou C22 no susto ou na descoberta.
- **Final:** C01 lento em close do protagonista com E02 (convencido), ou C05 com o veículo saindo de cena.

## Nomes no motor (campo `cam`)

| Código | `cam` | Observação |
|---|---|---|
| C01 | `push` | padrão; curva Pico |
| C02 | `revela` | parte do rosto do personagem e abre para o cenário; curva Freio longo |
| C03 | `orbita` | curva Avança e respira |
| C04 | `sobe` | sobe e se afasta; curva Geo |
| C05 | `dolly` | travelling lateral; curva Freia e deriva |
| C08 | `mergulho` / transição `flash` | entra na tela, janela ou vaso e sai em outro cenário |
| C11 | transição `chicote` | giro rápido de 0,23 s com borrão horizontal |
| C15 | `contra` | câmera baixa; curva Freio longo |
| — | `close` | close médio (cabeça inteira + tronco), como os closes da referência |
| — | `plonge`, `geral`, `janela` | câmera alta, plano geral, vista pela janela |

### Campos novos de `cam` (motor com `realce.js`, desde o teste das referências 06–10)
| Campo | Exemplo | Para |
|---|---|---|
| `fov` número ou `[início, fim]` | `fov=80`, `fov=[24, 66]` | C16/C25 lente aberta; C22 vertigem (a lente abre enquanto a câmera chega perto) |
| `m=[x,y,z]` | `m=[0, 5.5, 2.4]` | C19: o caminho passa por este ponto (Bézier) |
| `arc=[graus0, graus1]` | `arc=[-18, 18]` | C03/C23: gira em volta do ponto olhado |
| `roll` número ou `[início, fim]` | `roll=[-2, -9]` | C21 inclinação holandesa |
| `foco` número ou `[perto, longe]` | `foco=[.75, 3.0]` | C17/C18: distância em foco (padrão: o ponto olhado) |
| `ab` | `ab=1.6` | abertura: mais alto = menos profundidade de campo (closes, C17, C24) |
| FX `ppFolhas` | `fx=['ppFolhas']` | C17: folhas presas na frente da câmera, que o desfoque borra |

Curvas (tabela `CAMV` do `roteiro.py`): C16 V02 · C17 V07 · C18 V07 · C19 V03 · C20 V05 · C21 V04 · C22 V02 · C23 V02 · C24 V07 · C25 V04.

## Poses no motor (campo `pose`)

Poses acrescentadas para "Os Táxis do Marne". Elas seguem o molde: braços de palito com mão redonda, e os objetos são desenhados em linha fina.

| Movimento | `pose` | Como fica |
|---|---|---|
| M09 Sentar/dirigir | `dirigindo` | As duas mãos à frente do peito, na altura do volante, com balanço leve |
| M02 com objeto | `mala` | Braço direito para baixo segurando uma mala de couro que balança |
| M10 variação | `contando` | As duas mãos à frente segurando um leque de notas de 100 F |

## Enquadramento medido nos originais (13 vídeos, 1 quadro a cada 0,5 s)
Ferramenta: `7-motor/ferramentas/medir_enquadramento.py <video.mp4> --folha f.jpg` (mede a altura da cabeça na tela, a posição dela e quantas cabeças aparecem). Dados em `5-referencias/dados/enquadramento_originais.json`.

| Escala (altura da cabeça / altura do quadro) | Tempo nos originais |
|---|---|
| CLOSE (≥ 0,30) | 10% |
| MÉDIO-CLOSE (0,17–0,30) | 21% |
| MÉDIO (0,10–0,17) | 27% |
| INTEIRO, corpo todo (0,05–0,10) | 18% |
| GERAL ou sem personagem (< 0,05) | 24% |

- **Tamanho típico da cabeça:** mediana 0,14 da altura do quadro (metade dos planos entre 0,09 e 0,22). O personagem fica de corpo inteiro ou do joelho para cima, com chão e cenário em volta.
- **Altura da cabeça no quadro:** centro entre 0,40 e 0,58 da altura (perto do meio). Nunca colada na borda de baixo.
- **Personagem inteiro dentro do quadro:** nos originais quase nunca é cortado pela borda (só no por cima do ombro, C24). Cabeça cortada embaixo ou meio corpo saindo pelo lado é erro.
- **Profundidade:** a câmera fica longe da parede de trás; atrás do personagem aparece espaço (rua, sala, horizonte). Parede chapada enchendo o quadro só em close de objeto.
- **Ângulos:** a maioria na altura do peito ou dos olhos, em 3/4, com leve contra-plongée nos planos de corpo inteiro; plongée e drone para abrir cenário; close de reação rápido (menos de 1,5 s).
- **No motor:** `window.CAM_RECUO` (padrão 1) afasta todas as câmeras do ponto olhado; `recuo` no `cam` do plano faz o mesmo num plano só. No melaço, 1,3–1,35 deixou a escala na faixa dos originais. Ao recuar, confira cada plano: a câmera pode entrar numa parede (o plano 0 do melaço bateu).

## Câmera que atravessa o cenário (referência 14)
Ferramenta: `7-motor/ferramentas/medir_camera.py <video.mp4>` (cortes e tipo de movimento por plano, pelo fluxo óptico). Decupagem: `5-referencias/decupagem/14-movimento-pelo-cenario.md`.
- **O cenário é o mundo inteiro onde a história se passa**, não um fundo atrás do personagem: ruas ligadas, prédios com fachada e interior, carros com interior, objetos de verdade nos lugares. Só assim a câmera pode ir de um lado para o outro, entrar e sair.
- **Tomadas longas:** a referência 14 tem trechos de 8 a 12 s sem corte em que a câmera viaja (média de 4,3 s por plano, contra 1,5–3 s nos outros originais). O corte cai na troca de lugar ou dentro de um movimento rápido.
- **Movimentos medidos:** push-in é o mais comum (8 de 14 trechos), depois recuo saindo de dentro (3) e travelling lateral com paralaxe (1). A câmera quase nunca fica parada.
- **Por vídeo:** planeje pelo menos 2 tomadas contínuas (C29–C33): uma na abertura (do alto até o personagem) e uma de entrar ou sair (carro, janela, porta). O resto segue a regra normal de cortes.

## M31–M40: sentar, deitar, pular, puxar e a lógica do corpo
Veja `11-corpo-fisica-luz.md`: M31 `sentando`, M32 `sentado`, M33 `levantando`, M34 `deitando`/`deitado`, M35 `pulando` (parábola com g = 9,8), M36 `puxando_corda`, M37 `agachado`, M38 `triste`, M39 `desesperado`. M40 é a lógica do corpo: o passo segue a distância (sem pé escorregando), quem se move anda sozinho, e a troca de pose grande leva 0,42 s com V05.
