# Cérebro do estilo: sitcom 2D de futebol (reality show na mansão)

É a biblioteca do **segundo estilo** do projeto: animação 2D adulta de caricaturas de futebol, no formato de reality show com confessionários. Ela foi feita a partir da análise quadro a quadro de 5 episódios de referência (36.378 quadros).

O primeiro estilo ("cartoon 2D em cenário 3D") continua em `../cerebro/`. **Escolha o cérebro pelo estilo do vídeo e não misture os dois.**

## Comece por aqui

| Preciso de... | Abra |
|---|---|
| As regras que nunca mudam | [regra-do-estilo.md](regra-do-estilo.md) |
| A fórmula em 1 página | [1-estilo/01-estilo-geral.md](1-estilo/01-estilo-geral.md) |
| Ver o estilo com os olhos | `5-referencias/detalhes/` (expressões, corpos e efeitos, cenários) e `5-referencias/quadros-chave/` |
| Como as histórias funcionam | [6-historia/estrutura-narrativa.md](6-historia/estrutura-narrativa.md) |
| Prompts para gerar imagens | [7-producao/prompts-imagem.md](7-producao/prompts-imagem.md) |
| Como eu animo as fotos | [7-producao/fluxo-foto-para-animacao.md](7-producao/fluxo-foto-para-animacao.md) |
| Os mesmos dados em formato para código | [biblioteca.json](biblioteca.json) |

## Mapa

```
cerebro-futebol-2d/
├─ LEIA-PRIMEIRO.md · regra-do-estilo.md · biblioteca.json
├─ 1-estilo/        01-estilo-geral · 07-paleta-luz-texturas · 08-edicao-ritmo (TR, GR)
├─ 2-personagens/   02-anatomia-e-personagens (molde, AR-01…15) · 03-expressoes-bocas-olhos (EX, BO, OL) · elenco (PER)
├─ 3-movimento/     04-movimentos (GE, MV, CA)
├─ 4-cenarios/      05-cenarios (CN-01…25) · 06-objetos-e-fx (OB, FX)
├─ 5-referencias/   LEIAME-analise · decupagem/ · quadros-chave/ · folhas-de-contato/ · detalhes/ · dados/ · transcricoes/
├─ 6-historia/      estrutura-narrativa (10 blocos + receita)
└─ 7-producao/      fluxo-foto-para-animacao · prompts-imagem · ferramentas/
```

## Códigos

| Prefixo | O quê | Onde |
|---|---|---|
| `AR-` / `PER-` | arquétipos da referência / nosso elenco original | 2-personagens |
| `EX` / `BO` / `OL` | expressões / bocas para sincronia labial / olhos | 2-personagens/03 |
| `GE` / `MV` / `CA` | gestos / movimentos de corpo / câmera | 3-movimento/04 |
| `CN` / `OB` / `FX` | tipos de cenário / objetos / efeitos | 4-cenarios |
| `TR` / `GR` | transições / grafismos (placa de nome, cartela, título) | 1-estilo/08 |
| `PAL-` / tokens | paletas e cores fixas | 1-estilo/07 |
| `FU-` / `PO-` | imagens de um episódio: fundo / pose | roteiro-prompts de cada episódio |

## Episódios deste estilo
- `../roteiros/02-mansao-dos-craques-ep01-a-dancinha.md` (roteiro) e `…-prompts.md` (43 prompts)
