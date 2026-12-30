# grid3: aula séria, profissional e didática

Pedido de 30/12/2026, aprovado na prévia: estilo sério e profissional para o curso, mas chamativo e dinâmico; preto e branco com detalhes coloridos; ilustrações com detalhe (onde clicar, o que aparece), bem didático.

- Prévia estática aprovada: `proposta/` (`proposta.html`, `quadro-1..6.png`, `folha-proposta.jpg`).
- Prévia no motor (aula de monetização): `previa/folha-previa.jpg`, `previa/quadro-*.jpg`; roteiro em `videos/aula-monetizacao/build/roteiro_grid3.py` → `roteiro-grid3.js`.

## Como usar
No roteiro: `edicao:'grid3'`. Todos os tipos de cena do grid1 funcionam (motor em `motor/aula-grid3.js`). Comparador: `comparar_aula.py --edicao grid3` (ritmo do grid1, cor própria).

- `R.partes=[{t,nome}]`: parte da aula no topo ("Parte 1 · Visualizações") e as barrinhas de progresso.
- `R.legendas=[{t,f,txt}]`: legenda da fala embaixo, com `<em>` nas palavras-chave (números, requisitos, nomes das ferramentas). O `roteiro_grid3.py` gera a partir de `palavras.json` e corrige nomes (AdSense, Husky, PIN).
- `cena.passo='1 de 3'`: aparece no canto de cima no lugar das barrinhas.
- `cena.chamadas=[{t,x,y,w?,h?,titulo,texto}]`: chamadas numeradas ①②③. Em telas (Studio, YouTube, canal, vídeo, Claude…), x,y são da janela (0..1620 × 0..948); a janela encolhe para a esquerda e as chamadas ficam numa coluna à direita, ligadas por linha. Com `w`, uma caixa amarela marca o alvo (x,y = começo do texto). A chamada mais nova fica acesa; as anteriores ficam verdes e apagadas. Ache x,y com a sonda (`node sonda.js roteiro.js <t> "texto1|texto2"`, `motor/sonda.js`, rode da raiz do repositório) ou olhando a prévia.
- `cena.cliques=[{t,x,y}]`: anel de clique extra.
- Textos das chamadas: `<b>` branco, `<span class="v">` verde (certo/completo), `<span class="a">` amarelo (foco).

## Visual
- Fundo `#0a0a0b` com pontinhos discretos; cartões `#131316`/`#1b1b1f` com borda fina; texto branco e cinza `#a1a1aa`.
- Amarelo-laranja `#ffb21e` (curso) só no foco; verde `#22c55e` no que é bom/completo (requisitos, valor novo); vermelho só no risco do valor antigo.
- Moldura fixa: cantos finos, topo em mono, legenda da fala. O conteúdo das cenas fica 8 % menor para caber a moldura.
- Didático: cada tela mostra o caminho (onde clicar, o que aparece), comparação lado a lado, linha do tempo com datas, conta mostrada.

## Cenas próprias do grid3 (30/12/2026, iguais às fotos da prévia aprovada)
A primeira prévia no motor só escureceu as cenas do grid1 e o usuário achou pior que as fotos da proposta. Por isso o grid3 tem cenas próprias, e o `roteiro_grid3.py` converte as do grid1 sozinho:
- `g3abertura` (título grande à esquerda + "Nesta aula" numerado): `rotulo, titulo, sub, itens:[{titulo,sub,icone}], emAtivo`
- `g3secao` (abertura de parte, número vazado gigante): ← `titulo`
- `g3frase` (frase de destaque à esquerda com barra): ← `palavra`
- `g3dado` (cartão com ícone, rótulo e valor contando): ← `numero`
- `g3lista` (cartões numerados com selo ✓/✗): ← `icones`, `numeros`
- `g3linha` (linha do tempo com ícone, número, título, explicação e data; conta opcional): ← `fluxo`
- `g3regras` (duas colunas, regra atual × regra nova, valor antigo riscado, novo verde com 2×): ← `ladoalado`, `compara`
- `g3dados` (capa do vídeo + números + gráfico que se desenha com anotação + conta)
- Todas aceitam `sobre` (rótulo mono amarelo) e `manchete` (título à esquerda), como na prévia.
- Calendário fica escuro (como no grid2). As telas e os vídeos continuam os do grid1, com as chamadas numeradas.
