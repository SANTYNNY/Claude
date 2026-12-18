# Análise do vídeo de referência (aula "motion")

Vídeo analisado: tutorial de 8 min 58 s, 1920×1080, 50 fps, narrado em português ("Cancele CLAUDE/ChatGPT agora — cria qualquer estilo de vídeo, skill grátis").
O arquivo original **não fica no repositório** (228 MB). Ficam aqui as provas: `referencia/folhas-de-contato/` (um quadro a cada 3 s), `referencia/tiras-de-transicao/` (25 quadros/s nas transições), `referencia/quadros-chave/`, `referencia/espectros/` e `referencia/dados/` (transcrição com tempo por palavra, eventos de movimento, métricas).

## 1. Números medidos

| Medida | Valor | Como foi medido |
|---|---|---|
| Duração | 538 s | ffprobe |
| Cortes secos | **2** em 9 min | histograma + diferença de pixels quadro a quadro |
| Mudanças visuais (transições animadas) | 215, **28 por minuto** | sequências de quadros com diferença > 1,5 % |
| Intervalo entre mudanças | mediana **1,9 s** (média 2,5 s) | idem |
| Duração de uma transição | mediana **0,4–0,5 s**, maioria entre 0,2 e 0,7 s | idem |
| Quadros parados | 28 % (nos trechos só de motion, 30–50 %) | diferença < 0,2 % |
| Fala | **196 palavras/min**, só 26 pausas > 0,35 s em 9 min | Whisper com tempo por palavra |
| Volume final | −14 LUFS | ebur128 |
| Voz × trilha | voz −17,8 dBFS, trilha −34 dBFS → trilha **~17 dB abaixo** | separação de fontes (Demucs) |
| Trilha | ~122 BPM, Ré maior (D, A, G, E, F#) | autocorrelação do baixo, croma |
| Sincronia | o elemento visual entra **0,3–0,5 s antes** da palavra | "10×" aparece em 205,3 s, a palavra "10" é dita em 205,8 s |

**Conclusão:** não é um vídeo "de cortes". É uma narração contínua e sem respiro (silêncios removidos), com a tela mudando por **transições animadas a cada ~2 s**, sempre ilustrando literalmente o que está sendo dito.

## 2. A regra principal: ilustração literal

Cada substantivo importante dito vira um objeto na tela, uns 10 quadros antes de ser falado:

| Fala | O que aparece |
|---|---|
| "esse canal aqui" | página do canal com os vídeos em cartões |
| "ChatGPT", "Codex", "Blender", "GitHub", "Instagram" | o logo/ícone da ferramenta num bloco de vidro, com o nome embaixo |
| "10 vezes ou até 15 vezes" | número gigante "10×" que rola para "15×", com "até" em cima |
| "um problema" | palavra gigante **PROBLEMA** |
| "3 técnicas" | 3 blocos de ícone lado a lado (Frames / Movimento / Estilo) |
| "primeiros 15 segundos" | película com os quadros e contador "15 s", "53 / 360" |
| "manda esse prompt" | caixa de chat com o prompt sendo **digitado** e enviado |
| "você clica aqui" | tela do site com cursor que se move e clica |
| "biblioteca com personagens, articulações, expressões" | pastas com o personagem e os pedaços pousando dentro |
| "dez ideias de histórias" | lista numerada 01–10 em duas colunas |
| "um foi feito no Blender e o outro sem" | dois cartões lado a lado + "40 quadros" no meio + lupa nos detalhes |

## 3. Estrutura da aula (decupagem por trecho)

| Tempo | Bloco | Visual dominante | Trilha |
|---|---|---|---|
| 0:00–0:09 | **Gancho**: resultado + promessa ("milhões de views", "o novo modelo") | cartões dos vídeos em leque 3D, chat digitando, logo | música alegre com melodia |
| 0:09–0:23 | **Problema** | palavra PROBLEMA, apresentador, notebook pegando fogo, resultado ruim | **trilha corta seco** em 0:09, entra só grave de tensão |
| 0:23–0:36 | **Virada** ("mas relaxa") + pedido de inscrição | logo + cartões, botão "Inscrito" | riser em 0:22 → música nova |
| 0:36–1:28 | Passo 1–2: referências e análise | pasta de vídeos, chat, "Passo 02 / Câmera", contadores | troca em 0:34, 0:51, 1:05 |
| 1:28–2:12 | 3 técnicas | janela do app, frames, curva, paleta, "Frame / Tempo / Escala" | estável |
| 2:12–3:08 | Passo 3: narrativa | "PASSO 3", cartões com texto ao lado (gancho, tensão, revelação), lista de 10 | troca em 2:09–2:13 |
| 3:08–4:12 | Passo 4: cenas e biblioteca | Blender (logo), GitHub, 10×/15×, comparação, personagem com articulações | troca em 3:08 |
| 4:12–5:12 | Passo 5: primeiros 15 s | película, versões V2/V3/V4, câmera do apresentador | troca em 4:05, 4:47 |
| 5:12–6:30 | Passo 6: narração | "PASSO 6", ElevenLabs × Voicebox, onda de áudio, timeline, FFmpeg | troca em 5:10, 5:12 |
| 6:30–7:44 | Passo 7: reutilizar (skill + GitHub) | "Passo 7 / Reutilizar o processo", pastas, GitHub, chat | troca em 6:29, 6:47 |
| 7:44–8:45 | Postar e monetizar | ideia riscada (X vermelho), Instagram, celular, pastas | troca em 7:43 |
| 8:45–8:58 | **Fecho**: inscreva-se | apresentador, botão "Inscrito" | |

Padrão: **cada "próximo passo" troca a trilha** e abre com um título "Passo N". Antes de frase forte, a trilha some por ~1 s.

## 4. Camadas da imagem

1. **Fundo fixo de marca**: degradê azul (claro no alto ao centro, azul-marinho embaixo à esquerda, violeta no canto inferior direito), feixe de luz diagonal no alto à esquerda, cruzinhas "+" em grade e piso em grade com perspectiva. Nunca muda; dá unidade ao vídeo todo.
2. **Conteúdo** no centro: cartões verticais com cantos de ~34 px, blocos de vidro, janelas de app escuras, caixas de chat, números gigantes.
3. **Apresentador recortado** no canto inferior direito (≈ 1/3 da altura), entrando e saindo com deslize. Em ~20 % do tempo, o vídeo corta para ele em tela cheia (sala com luminária).
4. **Cursor** do mouse, quando a fala é "clica aqui".

## 5. O que muda numa aula só com áudio

A referência tem câmera do apresentador. Nas suas aulas só há a narração, então:
- os trechos de "apresentador em tela cheia" viram cenas de motion (ícone, número, palavra gigante);
- se quiser presença, dá para usar **uma foto sua recortada (PNG sem fundo)** no canto, com o mesmo deslize (`apresentador` no roteiro);
- por isso a saturação média do nosso vídeo fica mais alta que a da referência (a câmera da sala é pouco saturada); o comparador já considera isso.
