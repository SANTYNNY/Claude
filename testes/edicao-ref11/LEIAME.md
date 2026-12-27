# Prévia: edição idêntica à referência 11 (sem áudio)

Os primeiros 22 s da referência 11 (a árvore falsa) refeitos com o nosso elenco e os cenários da Trégua de Natal, já com o fundo realista e o chão de lama (`fundoRealista`). É só para conferir a edição.

- **Copiado da referência:** os mesmos 12 planos, cortados no mesmo quadro: 0, 36, 86, 119, 176, 289, 374, 446, 501, 558, 604 e 637 (a 30 quadros/s).
- **Câmera:** os mesmos ângulos e movimentos, com as curvas medidas e as janelas `u0`/`u1` para o corte no movimento.
- `comparacao-edicao.mp4`: a referência à esquerda e a nossa à direita, com o tempo na tela.
- `previa-edicao.mp4`: só a nossa versão, em 1080×1920.
- `quadros.jpg`: 12 quadros lado a lado, um por plano.

| # | Tempo | Plano da referência | Nosso plano |
|---|---|---|---|
| 1 | 0,00–1,20 | lente aberta baixa: o soldado corta a árvore | C16 · V02 (u0 .4) · lascas voando |
| 2 | 1,20–2,87 | o balão desce a árvore falsa, a câmera inclina para baixo | V05 (u0 .1, u1 .9) · o tronco desce com V04 |
| 3 | 2,87–3,97 | close baixo da árvore falsa | V02 (u0 .45): começa embalado |
| 4 | 3,97–5,87 | drone sobre a terra de ninguém | C20 · V05 (u0 .3) |
| 5 | 5,87–9,63 | trincheira: a grua sobe e revela a árvore | C19 · V05 |
| 6 | 9,63–12,47 | dois soldados; um terceiro espia por cima | V02 (u0 .2) · y2 V04 |
| 7 | 12,47–14,87 | noite: o canhão atira, câmera baixa | C16 · V05 (u0 .3, u1 .8) · 3 clarões |
| 8 | 14,87–16,70 | soldado sentado junto ao lampião, a grua desce | V02 (u0 .35) |
| 9 | 16,70–18,60 | à noite, os homens chegam à árvore | V02 (u0 .3) |
| 10 | 18,60–20,13 | trocam a árvore: a falsa desce | V05 (u0 .15, u1 .85) |
| 11 | 20,13–21,23 | close de lente aberta: pintando a casca | C25 · V03 (u1 .7): acelera até o corte |
| 12 | 21,23–22,00 | chicote até a casca em macro | V10 |

Montagem: `testes/edicao-ref11/montar_previa.py` gera `videos/tregua-natal/index_ed11.html` com esses planos e `testes/edicao-ref11/cena_previa.js`.

## Versão realista (texturas de foto e chão espelhado)
- `comparacao-realista.mp4`: 3 colunas, com a referência 11, a prévia anterior e a versão realista.
- `previa-realista.mp4`: só a versão realista, em 1080×1920.
- `quadros-realista.jpg`: 6 quadros das 3 colunas.
- O que mudou:
  - texturas fotografadas CC0: lama, barranco, tábuas, casca, estopa e pedra;
  - lama molhada, com poças que espelham o céu, os personagens e as luzes (reflexo planar de verdade);
  - piso de tábuas úmido refletindo o lampião e o clarão do canhão;
  - sombra suave.
- O código está em `cerebro/7-motor/realismo-foto.js` e as regras em `07-paleta` seção H. Para gerar: `REAL=1 OUT=index_real11.html python3 montar_previa.py`. Os caminhos dentro do script apontam para a pasta temporária da sessão: ajuste-os antes de usar.

## Nova luz (luz de cinema)
- `comparacao-cinema.mp4`: 3 colunas, com a referência 11, a versão realista anterior e a nova luz.
- `previa-cinema.mp4`: só a nova versão.
- `quadros-cinema.jpg`: 6 quadros das 3 colunas.
- O que mudou:
  - oclusão de ambiente (cantos, base das paredes e pés mais escuros) e chão da frente escuro;
  - sombras nítidas e suaves, mais contraste, preenchimento frio;
  - desfoque de fundo mais forte, névoa baixa e poeira no ar;
  - noite de tempestade cinza-azulada no lugar da roxa.
