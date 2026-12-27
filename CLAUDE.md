# Regras do projeto

## O cérebro do estilo: `cerebro/`
Tudo para recriar o estilo com **qualquer tema** (futebol, agricultura, Bíblia, história...) fica em `cerebro/`. Comece por `cerebro/LEIA-PRIMEIRO.md`. A regra completa está em `cerebro/regra-do-estilo.md`.
- **Para achar um elemento:**
  - procure o código ou a palavra em `cerebro/indice.json` (ou em `cerebro/biblioteca-visual.html`)
  - veja a imagem que o índice aponta (rostos, poses, curvas, miniaturas de cenário, fichas do elenco)
  - siga para o documento citado
- **Para tema novo:** `cerebro/6-temas/temas.md`. **Projeto novo:** `python3 cerebro/7-motor/novo_projeto.py <nome>`.
- **Depois de acrescentar algo** (personagem, cenário, ficha, miniatura), rode `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`.

## Referência principal (obrigatório)
- O padrão de qualidade são **sempre os vídeos de inspiração originais** (`cerebro/5-referencias/`). **Nunca use um vídeo nosso como referência visual.** Os vídeos já feitos servem só como código reutilizável. Assim a qualidade não cai a cada vídeo.
- O processo completo está na skill `video-cartoon-2d-3d` (`.claude/skills/video-cartoon-2d-3d/SKILL.md`). Use-a para todo vídeo novo ou refino.
- Antes de entregar, rode `python3 cerebro/7-motor/ferramentas/comparar_referencia.py <video.mp4> <saida.jpg>`. Uma medida "FORA" bloqueia a entrega.

## Antes de criar qualquer cena (obrigatório)
1. **Consulte sempre a biblioteca** em `cerebro/` antes de escrever roteiro, decupagem ou código de cena:
   - `2-personagens/02-personagens.md`: anatomia, proporções, contorno, cores
   - `2-personagens/elenco.md` e `fichas/`: elenco original, peças do motor, como criar personagens novos
   - `2-personagens/03-expressoes.md`: expressões E01–E18 e como elas mudam
   - `3-movimento/04-movimentos.md`: movimentos M01–M29, câmera C01–C28 e poses
   - `3-movimento/10-acoes-do-corpo.md`: ações do corpo medidas nos originais (golpe, cavar, carregar, empurrar, comer…) e as poses do motor (`7-motor/acoes-corpo.js`)
   - `3-movimento/09-curvas-de-movimento.md`: curvas de velocidade V01–V17 e onde usar cada uma
   - `4-cenarios/05-cenarios.md`: cenários CEN-01–CEN-36 (miniaturas em `4-cenarios/miniaturas/`)
   - `4-cenarios/06-objetos-e-elementos.md`: objetos e efeitos FX
   - `1-estilo/07-paleta-luz-texturas.md`: tokens de cor, paletas por clima, luz, texturas e acabamento
   - `1-estilo/08-edicao-legendas-ritmo.md`: cortes, transições, legenda, ritmo e estrutura do roteiro
   - `5-referencias/`: decupagem e folhas de contato dos vídeos de referência
   - `biblioteca.json` e `indice.json`: os mesmos dados para uso no código
2. **Siga exatamente** os personagens (molde e proporções), cenários, cores (tokens) e expressões da biblioteca. Não invente fora dela. Se algo faltar, acrescente primeiro à biblioteca e só depois use.
3. Na decupagem, cite os códigos da biblioteca (E.., M.., C.., CEN-.., FX.., V..) em cada plano.

## Estilo (inegociável)
- **Personagens 2D chapados**, com contorno preto de desenho (`#231819`, quase preto, cerca de 3% da largura da cabeça) **de espessura variável** (fino do lado da luz, grosso do lado da sombra e embaixo), sombra própria **suave em degradê** (lado da luz quente, lado oposto frio puxado para o azul-violeta; o toon de borda dura só vale sem o acabamento cinema), tronco um pouco mais comprido, cores limpas e saturadas, e tingidos pela luz da cena (`02-personagens.md`, "Traço de espessura variável e toon shading").
- **Acabamento cinema em todo vídeo** (aprovado no style frame, `07-paleta` seção J): `estiloCinema()` no fim da cena: sombra suave em degradê, rim e traço dourados do lado da luz, brancos no tom do ambiente, vinheta, sem granulação, câmera mais longe (enquadramento medido nos originais, `04-movimentos.md`). À noite, o clima `cinema`: ambiente índigo e roxo, foco dourado numa luz prática visível.
- **Clima e hora pela história** (`07-paleta` seção I, `clima.js`): dia, entardecer, noite, nublado, chuva, tempestade, neve ou neblina, plano a plano. História com fogo, fumaça, vapor ou explosão sempre mostra esses efeitos (FX51–FX53).
- **Nunca transforme os personagens em 3D.** Eles são sempre recortes 2D (billboard) inseridos no mundo 3D e projetam sombra nele.
- **O cenário é o mundo inteiro onde a história se passa** (referência 14): ruas ligadas, prédios com interior, veículos com interior. Cada vídeo tem pelo menos 2 tomadas contínuas em que a câmera viaja pelo cenário (C29–C33: do alto até o personagem, entrar e sair do carro ou da janela, mergulho no objeto, subida pela fachada).
- **O fundo é sempre 3D**, renderizado com luz, sombra e texturas, no padrão dos vídeos de referência. Nunca use fundo 2D, foto ou cor chapada no lugar do cenário.
- **Fundo vivo e realista** (referências 06–10): todo projeto usa `realce.js` (brilho, sol, desfoque de profundidade, gradação só no fundo, céus vivos). Ele é ligado sozinho pelo `novo_projeto.py`. Os cenários ficam cheios de objetos, com pontos de luz quente e chão que reflete (`07-paleta` seção F).
- **Animal de 4 patas (cachorro, gato, cavalo…) é desenhado como bicho de verdade:** de lado, corpo na horizontal, 4 patas, focinho para a frente e rabo atrás (`2-personagens/02-personagens.md`, "Animais de 4 patas", código `7-motor/cachorro-4-patas.js`). Nunca em pé como gente, com braço de palito ou segurando objeto.
- O design dos personagens segue o molde dos vídeos de referência (cabeça branca redonda, corpo de feijão sem pescoço, membros de palito com mão redonda, olhos de ponto oval), com **elenco original**: nunca copiar a identidade de um personagem de outro criador (nome, crachá, figurino idêntico).

## Corpo, física e luz (vida.js, `cerebro/3-movimento/11-corpo-fisica-luz.md`)
- **Luz pela história, plano a plano:** dia, noite, quente, boate… Se algo brilha (meteoro, explosão, raio), a cena fica escura o bastante e o brilho ilumina cenário e personagens (FX55, FX56).
- **Sem contorno dourado do lado da luz:** fica só a iluminação no degradê.
- **Física visível:** queda com gravidade, pulo em parábola, sombra que cresce quando algo se aproxima (FX57), líquido que corre (FX58).
- **Corpo sem bug (M40):** o passo segue a distância, quem se move anda sozinho, e sentar, deitar, pular e puxar usam M31–M36. As expressões seguem a cena (E19 triste, E20 chorando, E21 desesperado).

## Movimento (inegociável)
- **Todo movimento de personagem e de câmera usa uma das curvas de velocidade V01–V17** (`cerebro/3-movimento/09-curvas-de-movimento.md`, código em `cerebro/7-motor/ferramentas/curvas.js`), escolhida pela tabela "Onde usar". Nada se move em velocidade constante.
- **A curva constante (V12) é proibida em personagens e na câmera.** Ela só serve para rodas, veículos em cruzeiro, fundo que passa e rotação contínua.
- **Câmera variada** (referências 06–10): use também C16–C25 (lente aberta, primeiro plano desfocado, troca de foco, grua em arco, drone, holandesa, vertigem, vista de cima, por cima do ombro, close de lente aberta). Os campos estão em `04-movimentos.md`.
- Padrões: troca de pose V10 (6–8 quadros), personagem aparece V11, olhar V07, deslocamento V05, ciclos V06, push-in V02, close V07, chegada/reação V04, travelling lateral V17, impacto V08 e rebote V09.
- A troca de expressão continua seca (03-expressoes). A câmera nunca fica parada: depois da curva, segue o balanço de mão.

## Produção de vídeo
- Motor: `videos/<projeto>/index.html` (three.js). Render quadro a quadro com `build/render.js` (relógio pausado: `clock.pauseAt` + `runFor`). Avance o relógio em passos inteiros de 33/33/34 ms, nunca `runFor(1000/30)`: ele arredonda para 34 ms e a imagem adianta 2% em relação à narração.
- Antes de entregar, confira o vídeo pronto com uma folha de contato e com `comparar_referencia.py`, sempre contra os vídeos originais.
- **Todo vídeo pronto é entregue com o título para postar** (e 2 ou 3 alternativas e hashtags), salvo em `videos/<projeto>/titulo.md`.
