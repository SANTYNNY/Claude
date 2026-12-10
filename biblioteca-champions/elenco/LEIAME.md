# Elenco: folhas de vistas
Cada jogador tem uma pasta com as folhas originais (`folha_cabeca.jpg`, `folha_corpo.jpg`). A subpasta `vistas/` guarda os recortes com fundo transparente: `<cabeca|corpo>_<frente|tres_quartos|lado|costas>.png`.

Para recortar uma folha nova:
`python3 biblioteca-champions/ferramentas/recortar_vistas.py <folha.jpg> biblioteca-champions/elenco/<nome>/vistas <cabeca|corpo>`

| Jogador | Cabeça (4 vistas) | Corpo (4 vistas) |
|---|---|---|
| Messi | ok | ok (Barça, 10) |
| Neymar | ok (cacheado loiro, tatuagens no pescoço) | ok (Barça, sem número) |
| Coutinho | ok (sorrindo) | ok (uniforme branco liso; falta a versão do Barça) |
| Luis Enrique | ok | ok (terno) |
| Cristiano Ronaldo | ok | ok (branco, 7; tirar o logo das chuteiras) |
| Corpo padrão (sem rosto) | n/a | ok: molde para jogadores novos |
