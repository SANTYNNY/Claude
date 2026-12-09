# Regras do projeto

## Antes de criar qualquer cena (obrigatório)
1. **Consulte sempre a biblioteca** em `biblioteca-estilo/` antes de escrever roteiro, decupagem ou código de cena:
   - `02-personagens.md`: anatomia, proporções, contorno, cores
   - `03-expressoes.md`: expressões E01–E18 e como elas mudam
   - `04-movimentos.md`: movimentos M01–M12 e câmera C01–C15
   - `05-cenarios.md`: cenários CEN-01–CEN-36
   - `07-paleta-luz-texturas.md`: tokens de cor, paletas por clima, luz e texturas
   - `08-edicao-legendas-ritmo.md`: cortes, transições, legenda e ritmo
   - `biblioteca.json`: os mesmos dados para uso no código
2. **Siga exatamente** os personagens (molde e proporções), cenários, cores (tokens) e expressões da biblioteca. Não invente fora dela. Se algo faltar, acrescente primeiro à biblioteca e só depois use.
3. Na decupagem, cite os códigos da biblioteca (E.., M.., C.., CEN-.., FX..) em cada plano.

## Estilo (inegociável)
- **Personagens 2D chapados**, com contorno preto de desenho (`#231819`, quase preto, cerca de 3% da largura da cabeça), cel shading de 2 tons e tingidos pela luz da cena.
- **Nunca transforme os personagens em 3D.** Eles são sempre recortes 2D (billboard) inseridos no mundo 3D e projetam sombra nele.
- **O fundo é sempre 3D**, renderizado com luz, sombra e texturas, no padrão dos vídeos de referência. Nunca use fundo 2D, foto ou cor chapada no lugar do cenário.
- O design dos personagens segue o molde dos vídeos de referência (cabeça branca redonda, corpo de feijão sem pescoço, membros de palito com mão redonda, olhos de ponto oval), com **elenco original**: nunca copiar a identidade de um personagem de outro criador (nome, crachá, figurino idêntico).

## Produção de vídeo
- Motor: `videos/<projeto>/index.html` (three.js). Render quadro a quadro com `build/render.js` (relógio pausado: `clock.pauseAt` + `runFor`). Avance o relógio em passos inteiros de 33/33/34 ms, nunca `runFor(1000/30)`: ele arredonda para 34 ms e a imagem adianta 2% em relação à narração.
- Antes de entregar, confira o vídeo pronto com uma folha de contato e compare com a referência.
