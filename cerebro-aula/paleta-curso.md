# Paleta do curso (vale nas duas edições)

Pedido do usuário (24/12/2026): as aulas usam a paleta do curso dele, **amarelo meio laranja, preto e branco**. A gramática de cada edição (ritmo, cenas, transições, movimento, som) não muda: só a cor.

| Token | Hex | Onde |
|---|---|---|
| amarelo-laranja (acento) | `#ffb21e` | grid2: no lugar do lima (`LIMA` em `aula-grid2.js`); grid1 e telas: caixas de destaque, etiquetas, contornos, pílula de views, selo do nome da aula (`ACC` em `aula-cenas2.js`) |
| rótulo claro | `#ffc95c` | grid1: rótulos e legendas pequenas (`--rotulo`) |
| laranja forte | `#f27a0c` / luz `#4d2a07` | grid1: a luz radial do fundo (no lugar do azul) e o início da régua |
| fundo grid1 | `#261404` → `#170c03` → `#0b0602` → `#040201` | grid1: degradê quase preto de cima para baixo (pedido de 24/12, três vezes: amarelo-laranja mais escuro, quase como o fundo escuro do grid2, mas quente e com luz âmbar no alto); piso em grade e partículas em âmbar claro |
| blocos grid1 | `rgba(62,40,14,.92)` → `rgba(18,12,6,.96)`, borda `rgba(255,190,90,.4)` | grid1: quadrados de ícone e itens (vidro escuro quente) |
| preto | `#0d0803` / `#141008` | fundos, texto sobre o amarelo |
| branco | `#ffffff` | títulos, números, ícones |
| grid2 | fundo escuro da referência mantido | só o acento mudou |

Fica de fora (são cores da cena, não da paleta): telas das plataformas (YouTube, Google, Gemini, ElevenLabs, Claude), notas de dinheiro verdes, ✓ verde e ✗ vermelho.

O comparador (`motor/comparar_aula.py`) mede a matiz e a saturação do grid1 contra esta paleta (`PALETA`), não contra o azul da referência. Ritmo, transição, intervalo, parado e LUFS continuam contra a referência.
