# Gramática visual (tokens e tipos de cena)

## Tokens (medidos nos quadros da referência)

| Token | Valor | Onde |
|---|---|---|
| Azul claro (brilho do alto) | `#3674e8` | centro-alto do fundo |
| Azul médio | `#2550ba` | meio do fundo |
| Azul-marinho | `#133579` / `#0a1452` | base |
| Quase preto azulado | `#020925` | canto inferior esquerdo |
| Violeta | `#3a2bb8` | canto inferior direito |
| Rótulo | `#a9c8ff` | "Passo 02", "Frame", "Estimativa" |
| Texto | `#ffffff` | títulos e números |
| Janela de app | `#1c1d21`, barra `#232428` | telas de Codex/terminal |
| Caixa de chat | `#2b2b2f`, borda branca 12 % | prompt |
| Sucesso / erro | `#2ea043` / `#ef4444` | selos ✓ e ✗ |

**Tipografia:** Inter Display (instalada no sistema). Títulos 800, espaçamento negativo (−6 px em 150 px). Rótulos 600 em azul-claro. Números tabulares, vírgula decimal ("2,23×", "0,79 s"). Código em JetBrains Mono.

**Cartões:** cantos de 34 px, sombra longa azul-escura, filete branco de 2 px. Vertical 9:16 para vídeos curtos.
**Blocos de vidro:** quadrado com degradê azul translúcido, borda azul-clara, ícone branco no centro, rótulo embaixo.

Tudo isso está em `motor/aula.css` (variáveis no `:root`).

## Tipos de cena (L-xx) — `tipo` no roteiro

| Código | `tipo` | Para quê | Exemplo na referência |
|---|---|---|---|
| L01 | `titulo` | abrir passo: "Passo 02" + título gigante (com cartão à esquerda opcional) | 1:06 "Passo 02 / Câmera" |
| L02 | `palavra` | palavra de impacto letra a letra | 0:10 "PROBLEMA" |
| L03 | `chat` | prompt digitado (~42 caracteres/s) e enviado (a seta voa) | 0:14, 1:00, 2:39 |
| L04 | `numeros` | 2–4 números contando + régua com bolinha | 2:00 "Frame / Tempo / Escala" |
| L05 | `numero` | número gigante que rola (10× → 15×) com rótulo acima/abaixo | 3:24 |
| L06 | `cartoes` | vídeos/imagens em leque 3D, linha ou carrossel; legendas e selos ✓/✗ | 0:03, 2:45, 4:06 |
| L07 | `icones` | 2–5 blocos de ícone com rótulo e setas | 1:48 "Frames / Movimento / Estilo" |
| L08 | `janela` | janela de app/terminal com código digitado | 1:51 `movimento.js` |
| L09 | `lista` | lista numerada em 1 ou 2 colunas com o prompt em cima | 2:48 dez histórias |
| L10 | `compara` | A × B com rótulos, etiquetas e valor no meio | 3:30 "40 quadros" |
| L11 | `imagem` | um cartão grande + frase ao lado (+ lupa) | 2:21 "Um texugo fugiu do abrigo." |
| L12 | `pasta` | pasta recebendo arquivos | 2:09 "Estudo-Zelva.zip", 6:36 |
| L13 | `tempo` | película com quadros, contador e luz de progresso | 4:21 "43,33 s", 4:36 "53 / 360" |
| L14 | `logo` | marca/ferramenta no centro com anéis | 4:57 logo do modelo |
| L15 | `fluxo` | etapas em pílulas ligadas por setas | 3:36 "Sculta simplifica → Blender renderiza" |
| L16 | `checklist` | itens que ganham ✓ verde um a um | — (variação útil para aula) |
| L17 | `resultados` | busca digitada + vídeos com views contando, destaque no viral | 0:00 página do canal com views |
| L18 | `youtube` | janela de navegador com YouTube: `pagina:'inicio'` (grade de capas, cursor clica em `escolha`, views contam), `'busca'` (digita `busca`, resultados, `filtro` com painel, `destaques` VIRAL), `'assistir'` (player trocando `imgs`, barra andando, `acao:'link'|'baixar'`). `agente:true` mostra "Claude está navegando" | quando a fala cita YouTube, vídeo, pesquisa, viral |
| L19 | `google` | busca digitada, resultados, `cliques` abrindo site por site, `emImagens` vira grade de fotos | "pesquisava no Google", "procurar uma foto" |
| L20 | `editor` | editor de vídeo: `clipes` arrastados para a linha do tempo, agulha andando, `relogio` de horas | edição manual, "parte por parte" |
| L21 | `claudeapp` | app do Claude: `pedido` digitado e enviado, `passos` com check, `saida` (`videos`, `links`, `texto`, `arquivos`), `anexo` | tudo que a IA faz pela pessoa |
| L22 | `capaeditor` | editor de imagem montando a capa camada por camada (`camadas`: fundo, img, texto, textura, seta, brilho) | capa, Photoshop |
| L23 | `ytstudio` | painel do YouTube Studio > Monetização: `itens` (rotulo, atual, meta, de, unid, `muda:{t,meta}`), barras enchendo em `em`, `aviso:{t,txt}`, `botao:{t,txt}` | requisitos para monetizar, regra que muda |
| L24 | `ytcanal` | página de canal: banner de **cor sólida** e foto de perfil da **mesma cor com uma logo aleatória** (`paleta`, `logo`, `slogan`); miniaturas **sempre das capas do usuário** (`capas/`), botão **Seja membro**; `emClique` abre os níveis (`niveis`), `escolha`/`emEscolha` | seja membro, canal, inscritos |
| L25 | `ytvideo` | página do vídeo tocando um trecho do usuário (`video`), rola (`emRolar`), clica em "…mais" (`emMais`) e marca a linha `destaque` da `desc` (`emDestaque`); `membro` mostra o botão Seja membro | descrição, link do produto, contato |
| L26 | `caderno` | caderno escrito à mão (fonte Caveat) com o lápis seguindo o traço: `titulo`, `itens`, `em`, `marca:'check'`, `destaque`/`emDestaque` (círculo) | passos, anotações, resumo |
| L27 | `calendario` | mês com `inicio` (dia da semana do dia 1), `dias`, `marcas` ({de,ate,t,rotulo} ou {dia,t,rotulo,circulo:true}); rótulos na legenda do rodapé | datas, prazos, calendário de pagamento |
| L28 | `mesa3d` | escritório em 3D (three.js, `motor/lib/three.min.js`): pessoa de costas no PC, o monitor toca o `video`; `emZoom` entra na tela; `capas` na coluna de sugeridos; `rotulo` | alguém assistindo, "o público assiste até o fim" |
| L29 | `viewsgrana` | vídeo tocando com as visualizações subindo (`de`→`ate`) e, ao lado, os ganhos em US$ (`rpm`) com gráfico; `carimbo:{t,txt}` | "o dinheiro só vem das views?", views viram dinheiro |
| L30 | `gravacao` | **gravação de tela do usuário** tocando sincronizada com a narração (quadros em `videos/<aula>/build/grav/`, 30 fps), dentro de uma janela de navegador; `foco:[{t,x,y,s}]` aproxima a câmera (coordenadas da gravação), `marcas:[{t,ate,x,y,w,h,rotulo,lado}]` desenha caixas lima com rótulo e escurece o resto; `etiqueta` no topo | o usuário manda o vídeo dele mostrando o YouTube por dentro (pesquisa, títulos, capas, views) |
| L31 | `vozia` | app de voz com IA (estilo ElevenLabs, tela clara): `modo:'tts'` (`texto` digitado, `voz` escolhida em `vozes`, `emGerar` → onda da fala tocando), `'vozes'` (biblioteca: `vozes:[{nome,tipo}]`, `emPlay`/`play`), `'clonar'` (microfone, `emGravar`/`durGravar` contando até 1:00, `emPronto` → "voz clonada"); `creditos:{de,ate,em,dur}` | narração com IA, ElevenLabs, clonar a voz, créditos |
| L32 | `geminiapp` | app de imagem com IA (estilo Gemini, tela escura): saudação, `pedido` digitado e enviado (`cursor:true`), estrela girando e as `imgs` (capas) aparecendo com brilho em `emImagem` | Gemini, gerar capa/miniatura com IA |
| L33 | `yttransc` | vídeo tocando no YouTube; o cursor clica em "Mostrar transcrição" (`emAbrir`), a aba abre ao lado e as `linhas` aparecem com o tempo; `emCopiar` seleciona o texto. Use quando a fala disser "transcrever o vídeo" |
| L34 | `arrastar` | pasta (Downloads) à esquerda e o Claude (`destino:'claude'`) ou o editor (`'editor'`) à direita; o cursor pega cada arquivo de `arquivos` em `em[i]` e solta no campo, que acende, e o arquivo entra com ✓ (som `pop`). Use para "mandar o arquivo/vídeo pro Claude ou pro editor" |
| L35 | `estilos` | grade de 2–3 vídeos 16:9 tocando (`itens:[{video,rotulo}]`), cada um destaca quando é dito (`em`); `selos` ✓/✗ com `emSelos`. Use para "vídeo 2D, 3D, dinâmico" com os exemplos em `videos-usuario/estilos/` |
| L36 | `voltaanos` | calendário de mesa com as folhas virando para trás ano a ano (`de` 2026 → `ate` 2021, `ini`, `dur`) e a escrita (`texto`, ex.: "há 5 anos atrás") entrando letra a letra; no fim o calendário brilha. Use para "há N anos" / "antigamente" (pedido do usuário: sem dia marcado) |

**Efeitos FX em qualquer cena:** `fx:[{tipo:'dinheiro',t,x,y,n},{tipo:'views',t,de,ate,x,y,fmt:'mi',dur}]`. O mixador põe o som sozinho (SFX-13 `dinheiro`, SFX-14 `views`); o caderno ganha SFX-15 `escrever`, o calendário um `pop` por marca, e os cliques das telas L23–L25 um `clique`. Use pouco: só onde a fala fala de dinheiro ou de views.

**Vídeos do usuário:** `videos-usuario/<canal>/<nome>.mp4` (trechos de 6 s, já sem a logo do canal). Em qualquer capa: `{video:'videos-usuario/...mp4'}`. Os quadros saem em `videos-usuario/_quadros/` (fora do git) com `motor/clipe_quadros.py`, que o `montar.py` roda sozinho. Em vídeo longo use estes trechos; em short, um projeto do usuário.

**Gravação de tela com a narração (L30):** quando o usuário manda um vídeo em que ele mesmo mostra o YouTube por dentro e explica, o áudio desse vídeo é a narração (limpe com `limpar_voz.py`) e a imagem vira a cena `gravacao` nos trechos em que a fala aponta para a tela. Extraia os quadros com `ffmpeg -i <video> -vf fps=30 -q:v 4 videos/<aula>/build/grav/%05d.jpg` (fora do git). Nas outras falas use as peças da edição. As capas que aparecem na gravação podem ser recortadas para `videos/<aula>/imgs/` e comparadas lado a lado (`g_capas`). Exemplo: `videos/aula-modelar-videos/`.

**Logos:** `logos/` (Photoshop, Husky, Remessa Online). Ícone `logo:logos/x.png` preenche o quadrado; `img:logos/x.png` fica dentro do quadrado escuro.

**Telas (L18–L22):** a câmera de tela (`foco:[{t,x,y,s}]`) aproxima no que importa: na caixa enquanto digita, no resultado que vai ser clicado, no número que sobe. Elas ficam fora das batidas e da trava de enquadramento (o `foco` manda). Capas de vídeo são desenhadas pelo motor (`capa()`: campo, estádio à noite, cores, número, seta) ou usam foto dos projetos; nunca capa de terceiros. Regra: **se a fala cita uma plataforma, mostre a plataforma** (YouTube, Google, Claude), não um ícone.

Ícones prontos (`icone`): claude, pasta, arquivo, terminal, codigo, git, camera, play, mic, onda, ok, x, raio, cerebro, engrenagem, livro, imagem, filme, usuario, seta, nuvem, chave, grafico, estrela, foguete, chat, lupa, relogio, dinheiro, cadeado, tesoura, musica, alvo, bola, celular, computador, link, download, equipe, calendario, youtube, editor, roteiro, marca, nicho. Texto como ícone: `txt:Ps`. Em `icones`, cada item aceita `selo:'ok'|'x'` e `sub`. `compara` aceita `icone`+`texto` no lugar de `img`. Qualquer PNG/SVG também serve (caminho do arquivo).

## Regras de composição
- Um assunto por tela; no máximo 5 elementos.
- Conteúdo centralizado, respirando; nada encosta na borda (margem ≥ 90 px).
- O fundo nunca é trocado por cor chapada ou foto.
- Logos de marcas reais só para **ilustrar** a ferramenta citada; nada de imitar a página oficial de alguém.
| L37 | `ladoalado` | comparação lado a lado (antes → agora, A vs B); o B em destaque verde/amarelo, `risca` risca o A | qualquer comparação de valores |
| L38 | `duracao` | vídeo tocando com a duração embaixo animando entre tempos (`tempos=[{em,seg,rotulo}]`) | quando fala da duração do vídeo |

Regras de 24/12/2026: comparação sempre lado a lado; nada de carimbo/quadro vermelho; requisitos do YouTube em verde (`ytstudio verde=True`, `numero cor`); vídeo viral do canal → `ytcanal viral={i,t,de,ate}`.
