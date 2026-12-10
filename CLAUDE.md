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

## Biblioteca de um segundo estilo: `biblioteca-champions/`
Análise quadro a quadro de outra série de referência, toda em 2D chapado e 16:9 (códigos com prefixo `CH-`). **É um estilo separado:** não se mistura com as regras do `cerebro/` acima. Use-a só quando o pedido for nesse estilo. Comece por `biblioteca-champions/LEIA-PRIMEIRO.md`. Os personagens dessa série são pessoas reais: crie sempre um elenco original.

- **Jogador novo no estilo Champions:** mande sempre o pacote completo de prompts (cabeça e corpo em pé em 4 vistas, corpo sentado e sentado relaxado em 4 vistas, expressões e bocas). A regra e os modelos estão em `biblioteca-champions/prompts-elenco-cabecas.md` (seção "REGRA: pacote de prompts de todo jogador novo").
- **Uniformes de time no estilo Champions:** em todo vídeo, quando um personagem vestir a camisa de um time, use sempre o uniforme salvo em `biblioteca-champions/uniformes/<time_ano>/` (folha e peças). Hoje existem `barcelona_2016`, `psg_2017`, `santos_2026`, `brasil_2026`, `argentina` e `inter_miami` (referência: a folha do jogador 2D vestido com o uniforme). Não redesenhe nem invente outro. Se o time ou a temporada ainda não tiver uniforme salvo, gere primeiro a folha com os prompts da seção "Uniformes" de `prompts-elenco-cabecas.md`, salve em `uniformes/` e só depois use. Escudo pode; patrocínio e marca de fornecedor, nunca.
- **Curvas de movimento no estilo Champions:** todo movimento de personagem e de câmera usa as curvas V01–V17 (`biblioteca-champions/11-curvas-de-movimento.md`, código em `biblioteca-champions/ferramentas/curvas.py`). Troca de pose V10 com antecipação e sobreposição, deslocamento V05, push-in V02, travelling lateral V17, reação V04, impacto V08 e rebote V09. Nada em velocidade constante; só expressão e boca trocam secas.
