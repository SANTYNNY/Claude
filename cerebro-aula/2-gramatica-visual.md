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

**Telas (L18–L22):** a câmera de tela (`foco:[{t,x,y,s}]`) aproxima no que importa: na caixa enquanto digita, no resultado que vai ser clicado, no número que sobe. Elas ficam fora das batidas e da trava de enquadramento (o `foco` manda). Capas de vídeo são desenhadas pelo motor (`capa()`: campo, estádio à noite, cores, número, seta) ou usam foto dos projetos; nunca capa de terceiros. Regra: **se a fala cita uma plataforma, mostre a plataforma** (YouTube, Google, Claude), não um ícone.

Ícones prontos (`icone`): claude, pasta, arquivo, terminal, codigo, git, camera, play, mic, onda, ok, x, raio, cerebro, engrenagem, livro, imagem, filme, usuario, seta, nuvem, chave, grafico, estrela, foguete, chat, lupa, relogio, dinheiro, cadeado, tesoura, musica, alvo, bola, celular, computador, link, download, equipe, calendario, youtube, editor, roteiro, marca, nicho. Texto como ícone: `txt:Ps`. Em `icones`, cada item aceita `selo:'ok'|'x'` e `sub`. `compara` aceita `icone`+`texto` no lugar de `img`. Qualquer PNG/SVG também serve (caminho do arquivo).

## Regras de composição
- Um assunto por tela; no máximo 5 elementos.
- Conteúdo centralizado, respirando; nada encosta na borda (margem ≥ 90 px).
- O fundo nunca é trocado por cor chapada ou foto.
- Logos de marcas reais só para **ilustrar** a ferramenta citada; nada de imitar a página oficial de alguém.
