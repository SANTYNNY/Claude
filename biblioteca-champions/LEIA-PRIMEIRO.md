# Biblioteca "Champions": análise dos vídeos de referência

Análise completa dos 5 episódios de **The Champions** (Bleacher Report) que você enviou, organizada para reaproveitar nas próximas animações em vez de criar do zero.

**Status:** é **só a análise**. O estilo ainda não foi copiado nem recriado, como você pediu.

> **Atenção: este é um estilo diferente do `cerebro/`.** O `cerebro/` descreve personagens 2D dentro de um cenário **3D** (vídeos verticais de curiosidades). The Champions é **100% 2D**: personagens e cenários desenhados e chapados, em formato horizontal 16:9. Por isso esta biblioteca fica numa pasta separada, com códigos próprios (prefixo `CH-`), para não misturar as regras. Antes de produzir algo neste estilo, decidimos juntos se ele vira um segundo estilo do projeto ou se adaptamos o cérebro atual.

> **Elenco:** os vídeos usam caricaturas de jogadores e técnicos **reais**. A biblioteca descreve **como** essas caricaturas são construídas (molde, proporção, traço, exagero), para criarmos um **elenco original** com a mesma linguagem. Não copiamos a identidade de ninguém (nome, rosto, escudo, número).

## Vídeos analisados

| # | Pasta / slug | Episódio | Duração | Quadros | Planos detectados |
|---|---|---|---|---|---|
| 01 | `01-t1e3-festa-obrigatoria` | Temporada 1, ep. 3 | 3 min 12 s | 4.603 | 106 |
| 02 | `02-t1e5-paintball` | Temporada 1, ep. 5 | 3 min 48 s | 5.476 | 77 |
| 03 | `03-t2e3-concurso-de-bolos` | Temporada 2, ep. 3 | 4 min 52 s | 7.004 | 118 |
| 04 | `04-t5e4-fliperama` | Temporada 5, ep. 4 | 6 min 43 s | 9.663 | 173 |
| 05 | `05-especial-copa` | Especial "Champions of the World" | 6 min 41 s | 9.632 | 155 |
| | | **Total** | **25 min 17 s** | **36.378** | **629** |

Todos em 1920×1080, 24 quadros por segundo.

## Como a análise foi feita

1. **Todos os 36.378 quadros** foram lidos por script, sem pular nenhum. Para cada quadro: brilho, saturação, fração escura, diferença para o anterior, distância de histograma (cortes), movimento global de câmera (deslocamento, zoom e rotação por pontos ORB) e se o quadro é **repetido** (animação "em 2s"). Dados em `dados/`.
2. **Planos:** os cortes detectados viram 629 trechos. Um quadro de cada trecho está em `quadros-chave/` e todos juntos, numerados, em `storyboard/` (uma folha mostra 36 planos).
3. **Folhas de contato:** 2 quadros por segundo de cada vídeo, com número do quadro e tempo (`folhas-de-contato/`).
4. **Quadro a quadro (24 qps) nos trechos-chave:** boca falando, piscada, virada de corpo, andar. As tiras mostram cada quadro e marcam com `=` os quadros repetidos (`detalhes/`).
5. **Falas:** transcrição automática com tempo por palavra (`transcricoes/`), cruzada com as trocas de boca e com os planos.
6. **Cor:** k-means de 6 cores no quadro central de cada plano (no `planos.json`) e amostras de pixel.

Limitação honesta: a descrição escrita é por cena, por plano e por mudança de pose, boca ou expressão, não uma linha para cada um dos 36 mil quadros. Os quadros intermediários estão cobertos pelas métricas numéricas e pelas tiras quadro a quadro.

## Índice

| Arquivo | Conteúdo |
|---|---|
| [01-estilo-geral.md](01-estilo-geral.md) | A fórmula do estilo em uma página |
| [02-personagens.md](02-personagens.md) | Molde da caricatura, proporções, contorno, cores e catálogo de todos os personagens |
| [03-expressoes.md](03-expressoes.md) | Expressões CH-E01–E24 e como elas mudam |
| [04-bocas-e-falas.md](04-bocas-e-falas.md) | Formas de boca CH-B01–B10, sincronia labial, ritmo da fala, piscadas |
| [05-corpo-bracos-pernas.md](05-corpo-bracos-pernas.md) | Gestos CH-G01–G12, braços, pernas, andar, viradas, animação em 2s |
| [06-camera-e-edicao.md](06-camera-e-edicao.md) | Câmera CH-C, transições CH-T, cortes, ritmo e foco |
| [07-cenarios.md](07-cenarios.md) | Cenários CH-CEN-01–26 |
| [08-objetos-e-efeitos.md](08-objetos-e-efeitos.md) | Objetos e efeitos CH-FX |
| [09-paleta-luz-texturas.md](09-paleta-luz-texturas.md) | Paleta (hex), luz, sombra, desfoque, texturas |
| [10-roteiro.md](10-roteiro.md) | Estrutura do episódio, fórmulas de piada, cena a cena dos 5 vídeos e **modelo para o nosso roteiro** |
| [12-som-efeitos-e-musica.md](12-som-efeitos-e-musica.md) | Som dos episódios: tipos de trilha CH-SOM-M01–M09 (BPM, tom, instrumentos, onde entram), efeitos CH-SOM-FX01–FX14, mixagem e receita; kit de sons próprio em `som/` |
| [biblioteca.json](biblioteca.json) | Os mesmos códigos em formato para código |
| `decupagem/` | Plano a plano de cada vídeo: tempo, câmera, fala e link do quadro |
| `transcricoes/` | Falas com tempo (`.md` legível e `.json` com tempo por palavra) |
| `storyboard/` | Um quadro de cada plano, numerado |
| `folhas-de-contato/` | 2 quadros por segundo |
| `quadros-chave/` | Quadro central de cada plano |
| `detalhes/` | Folhas de expressões, bocas, gestos e tiras quadro a quadro |
| `dados/` | Métricas por quadro (CSV compactado) e planos com paleta (JSON) |
| `ferramentas/` | Scripts usados (servem para analisar novos vídeos) |

## Códigos

| Prefixo | O quê | Onde |
|---|---|---|
| `CH-E01–E24` | Expressões | 03-expressoes.md |
| `CH-B01–B10` | Formas de boca | 04-bocas-e-falas.md |
| `CH-G01–G12` | Gestos de mão e braço | 05-corpo-bracos-pernas.md |
| `CH-M01–M10` | Movimentos de corpo | 05-corpo-bracos-pernas.md |
| `CH-C01–C12` | Câmera | 06-camera-e-edicao.md |
| `CH-T01–T08` | Transições | 06-camera-e-edicao.md |
| `CH-CEN-01–26` | Cenários | 07-cenarios.md |
| `CH-FX01–FX16` | Efeitos | 08-objetos-e-efeitos.md |
| `CH-ARQ-01–10` | Arquétipos de personagem | 02-personagens.md |
| `CH-PIADA-01–12` | Fórmulas de piada | 10-roteiro.md |

## Para reanalisar ou acrescentar um vídeo

```bash
python3 biblioteca-champions/ferramentas/analisar_h.py VIDEO.mp4 nome pasta_saida
python3 biblioteca-champions/ferramentas/storyboard.py pasta_saida nome
python3 biblioteca-champions/ferramentas/transcrever.py audio.wav saida.json
python3 biblioteca-champions/ferramentas/tira.py VIDEO.mp4 q0 q1 x0 y0 x1 y1 saida.jpg
```

Requer `opencv-python-headless scikit-learn faster-whisper` e o áudio em WAV mono 16 kHz (`ffmpeg -i video.mp4 -ac 1 -ar 16000 audio.wav`).

## Uniformes de clubes reais
- `uniformes.json`: cores de cada clube (casa/fora).
- `prompts-uniformes.md`: prompts para gerar o personagem com o uniforme do clube; na edição troco a cabeça.

## Corpo padrão e vistas dos jogadores
- `10-boneco-articulado.md`: esqueleto, poses e escala real (CH-RIG).
- `prompts-corpo-e-vistas.md`: prompts para o corpo padrão em 4 vistas (gerado uma vez) e a cabeça de cada jogador em frente, 3/4, lado e costas, mais as tatuagens.
- `prompts-elenco-cabecas.md`: prompts prontos (cabeça em 4 vistas, expressões, bocas e tatuagens) de Neymar, Messi, Cristiano Ronaldo, Luis Enrique (técnico) e Coutinho.
- `13-referencia-desenho-animado.md`: estudo de acabamento de um desenho animado 2D (cortes secos, cor, luz, fundo nítido, corpo sem emenda) e o que já foi aplicado no motor.
- `prompts-elenco-2d.md`: elenco refeito em 2D chapado para combinar com o cenário 2D (Neymar primeiro), com a imagem de estilo `elenco/neymar-2d/ref_estilo_cenario.jpg`.
- `treinadores/`: biblioteca de treinadores em 2D (Luis Enrique primeiro), com índice e modelo de prompts para treinador novo.

## Uniformes de time (obrigatório)
Todo personagem que vestir camisa de time usa o uniforme salvo em `uniformes/<time_ano>/` (`barcelona_2016`, `psg_2017`...). Não se redesenha a camisa em cada vídeo. Time ou temporada novos: gere a folha antes (prompts em `prompts-elenco-cabecas.md`, seção "Uniformes"), salve em `uniformes/` e atualize `uniformes/LEIAME.md`.

## Curvas de movimento (obrigatório)
Todo movimento de personagem e de câmera usa uma curva V01–V17 (`11-curvas-de-movimento.md`, código em `ferramentas/curvas.py`). Nada em velocidade constante, e nenhuma troca de pose seca. Só expressão e boca trocam secas.
