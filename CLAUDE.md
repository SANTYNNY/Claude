# Regras do projeto

## O cérebro do estilo: `cerebro/`
Tudo para recriar o estilo com **qualquer tema** (futebol, agricultura, Bíblia, história...) fica em `cerebro/`. Comece por `cerebro/LEIA-PRIMEIRO.md`. A regra completa está em `cerebro/regra-do-estilo.md`.
- **Para achar um elemento:**
  - procure o código ou a palavra em `cerebro/indice.json` (ou em `cerebro/biblioteca-visual.html`)
  - veja a imagem que o índice aponta (rostos, poses, curvas, miniaturas de cenário, fichas do elenco)
  - siga para o documento citado
- **Para tema novo:** `cerebro/6-temas/temas.md`. **Projeto novo:** `python3 cerebro/7-motor/novo_projeto.py <nome>`.
- **Depois de acrescentar algo** (personagem, cenário, ficha, miniatura), rode `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`.

## Canetando: estilo validado e acervo (obrigatório)
- **Antes de qualquer edição, capa ou título do canal Canetando**, consulte a biblioteca e siga o estilo validado. Use a skill `edicao-canetando` (`.claude/skills/edicao-canetando/SKILL.md`).
- O estilo aprovado pelo usuário está em `cerebro-futebol/0-estilo-validado/ESTILO-CANETANDO.md`; capas em `CAPAS.md`; roteiro em `ROTEIRO.md`. Eles valem acima do resto de `cerebro-futebol/` e do plugin `edicao-video-futebol-canal`.
- **Procure o material no acervo** (`cerebro-futebol/6-acervo/`, índice `acervo.json`, miniaturas em `folhas/`) antes de pedir ao usuário.
- Vídeo novo: `python3 cerebro-futebol/7-motor/novo_projeto.py <nome>` (motor em `cerebro-futebol/7-motor/`).
- **Depois de cada vídeo ou capa, guarde tudo no acervo**:
  - o quê: fotos, PNGs, escudos, logos, objetos, capas, roteiro e narração e os nossos vídeos prontos; só os vídeos de ilustração (lances e entrevistas de outros canais) não se guardam;
  - como: `python3 cerebro-futebol/7-motor/ferramentas/guardar.py`;
  - registre o que foi aprovado ou reprovado em `ESTILO-CANETANDO.md`.

## Edição de vídeos de futebol (canal): `cerebro-futebol/`
Biblioteca separada, montada a partir dos 5 vídeos de referência de edição de futebol (lances, tática, documentário, vídeos longos com apresentador). Comece por `cerebro-futebol/LEIA-PRIMEIRO.md` e `cerebro-futebol/regra-do-estilo.md`. Roteiro: `cerebro-futebol/4-roteiro/` (gancho, storytelling, modelo). Códigos FMT/TXT/COR/GFX/CENA/MOV/TR/EXP/SOM/SFX/GAN/EST/RET em `cerebro-futebol/indice.json`. As regras do cartoon 2D/3D acima não se aplicam a esses vídeos.

## Referência principal (obrigatório)
- O padrão de qualidade são **sempre os vídeos de inspiração originais** (`cerebro/5-referencias/`). **Nunca use um vídeo nosso como referência visual.** Os vídeos já feitos servem só como código reutilizável. Assim a qualidade não cai a cada vídeo.
- O processo completo está na skill `video-cartoon-2d-3d` (`.claude/skills/video-cartoon-2d-3d/SKILL.md`). Use-a para todo vídeo novo ou refino.
- Antes de entregar, rode `python3 cerebro/7-motor/ferramentas/comparar_referencia.py <video.mp4> <saida.jpg>`. Uma medida "FORA" bloqueia a entrega.

## Antes de criar qualquer cena (obrigatório)
1. **Consulte sempre a biblioteca** em `cerebro/` antes de escrever roteiro, decupagem ou código de cena:
   - `2-personagens/02-personagens.md`: anatomia, proporções, contorno, cores
   - `2-personagens/elenco.md` e `fichas/`: elenco original, peças do motor, como criar personagens novos
   - `2-personagens/03-expressoes.md`: expressões E01–E18 e como elas mudam
   - `3-movimento/04-movimentos.md`: movimentos M01–M12, câmera C01–C15 e poses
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
- **Personagens 2D chapados**, com contorno preto de desenho (`#231819`, quase preto, cerca de 3% da largura da cabeça), cel shading de 2 tons e tingidos pela luz da cena.
- **Nunca transforme os personagens em 3D.** Eles são sempre recortes 2D (billboard) inseridos no mundo 3D e projetam sombra nele.
- **O fundo é sempre 3D**, renderizado com luz, sombra e texturas, no padrão dos vídeos de referência. Nunca use fundo 2D, foto ou cor chapada no lugar do cenário.
- O design dos personagens segue o molde dos vídeos de referência (cabeça branca redonda, corpo de feijão sem pescoço, membros de palito com mão redonda, olhos de ponto oval), com **elenco original**: nunca copiar a identidade de um personagem de outro criador (nome, crachá, figurino idêntico).

## Movimento (inegociável)
- **Todo movimento de personagem e de câmera usa uma das curvas de velocidade V01–V17** (`cerebro/3-movimento/09-curvas-de-movimento.md`, código em `cerebro/7-motor/ferramentas/curvas.js`), escolhida pela tabela "Onde usar". Nada se move em velocidade constante.
- **A curva constante (V12) é proibida em personagens e na câmera.** Ela só serve para rodas, veículos em cruzeiro, fundo que passa e rotação contínua.
- Padrões: troca de pose V10 (6–8 quadros), personagem aparece V11, olhar V07, deslocamento V05, ciclos V06, push-in V02, close V07, chegada/reação V04, travelling lateral V17, impacto V08 e rebote V09.
- A troca de expressão continua seca (03-expressoes). A câmera nunca fica parada: depois da curva, segue o balanço de mão.

## Produção de vídeo
- Motor: `videos/<projeto>/index.html` (three.js). Render quadro a quadro com `build/render.js` (relógio pausado: `clock.pauseAt` + `runFor`). Avance o relógio em passos inteiros de 33/33/34 ms, nunca `runFor(1000/30)`: ele arredonda para 34 ms e a imagem adianta 2% em relação à narração.
- Antes de entregar, confira o vídeo pronto com uma folha de contato e com `comparar_referencia.py`, sempre contra os vídeos originais.
