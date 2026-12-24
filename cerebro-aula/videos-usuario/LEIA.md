# Trechos de vídeo do usuário

Trechos de 6 s (960×540, sem áudio) dos vídeos do usuário, já **sem a logo do canal** (recorte do canto). Use quando a aula falar de um vídeo sendo assistido ou editado (telas do YouTube, editor, `mesa3d`, `viewsgrana`): `{video:'videos-usuario/<canal>/<nome>.mp4'}`. Os quadros para o motor saem em `_quadros/` (fora do git) com `python3 cerebro-aula/motor/clipe_quadros.py` (o `montar.py` já roda).

- `disruptivo/` (canal de curiosidade, documentário de marca): camisetas-comprar, estoque-galpao, fabrica, loja-roupas, navio-container, praia-guarda-sois, praia-por-do-sol, premiacao-surfe, surfe-onda
- `canetando/` (canal de futebol): 114-acusacoes, ano-2025, assinatura-contrato, clausula-dortmund, empresaria-depoimento, falta-de-proposta, gol-rede, pai-e-jogador, reporter-estadio
- `estilos/` (exemplos de estilo de vídeo que o usuário mandou em 24/12/2026, originais verticais recortados para 16:9, sem a marca d'água): `2d-a`, `2d-b` (2D ilustrado), `3d-a`, `3d-b` (personagens 2D em cenário 3D), `dinamico-a`, `dinamico-b` (edição dinâmica com colagem/recortes). Versões verticais originais 9:16: `2d-a-v`, `3d-a-v`, `dinamico-a-v` (cena `estilos` com `vertical:true`; o usuário pediu 9:16 só no começo da aula 01). Use quando a fala citar vídeo 2D, 3D ou com efeitos dinâmicos. A aula é de vídeo longo: sempre 16:9.
