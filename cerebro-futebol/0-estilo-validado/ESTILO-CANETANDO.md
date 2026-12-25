# Estilo Canetando validado (edição híbrida: imagem real + colagem)

Este é **o estilo que o usuário aprovou** no vídeo "Haaland: a gaiola de ouro" (dezembro de 2026, 8:04).
Ele vale para todo vídeo novo do canal, com qualquer tema. Quando houver conflito com o resto de `cerebro-futebol/`
ou com o plugin `edicao-video-futebol-canal`, **vale este documento**.

- Referência visual: o vídeo **R3, "A La Liga acabou e eu te convenço em 13 min e 25 segundos"**. As folhas de contato estão em `5-referencias/folhas-de-contato/R3_laliga/`.
- Copiamos a linguagem desse vídeo (texturas, letras, animações, filtros, SFX, transições), nunca o material dele.
- A folha de contato do nosso vídeo pronto (`exemplos/haaland_video_completo_folha.jpg`) serve para lembrar o resultado aprovado. A régua de qualidade continua sendo o R3.
- Código pronto: `7-motor/` (cada técnica abaixo diz a função que a faz).

## 1. Como o usuário pediu, em ordem (as decisões que definiram o estilo)

1. "Use esse estilo de edição do vídeo pro nosso": texturas, filtros, desfoque, letras, efeitos sonoros e transições do R3, aplicados num estilo nosso.
2. "O vídeo vai ter as partes ilustradas com vídeo dos jogadores normal, lances etc., ilustração referente ao que está sendo falado, **e em algumas partes fica essa animação**."
   - A colagem não é o vídeo inteiro.
   - Imagem real (lances, entrevistas, fotos do que a narração diz) ocupa boa parte do vídeo.
   - A colagem entra em trechos escolhidos: números, contratos, linhas do tempo, explicações e viradas.
3. "Quando mostra o jogador em PNG está pequeno, **tem que ficar do tamanho da tela**."
4. "No começo tire a foto da gaiola e coloque **um vídeo ou foto do jogador**." O vídeo abre com o protagonista, não com uma metáfora.
5. "Em todos os vídeos que aparecem em tela toda coloque **uma vinheta de desfoque fraco**, igual ao vídeo de referência."
6. Logo do Canetando no canto superior direito **no vídeo**. **Nas capas, sem logo.**

No Haaland, a divisão ficou mais ou menos assim:
- **metade imagem real em tela cheia:** lances, entrevistas e fotos com zoom;
- **metade colagem:** que também traz vídeos colados com fita, recortes e fotos.

## 2. Os dois modos e quando usar cada um

| Modo | Quando | Como fica | Funções |
|---|---|---|---|
| **REAL** | Lance, gol, entrevista, reação, despedida, qualquer fato que tem imagem | Vídeo ou foto em tela cheia, cortes secos, grade quente, vinheta + desfoque fraco na borda, legenda amarela quando precisa | `cheio`, `cortes`, `fcheia`, `vertical` (vídeo vertical num card sobre cópia desfocada), `celular` (story) |
| **COLAGEM** | Números, datas, contratos, cláusulas, linha do tempo, comparação, explicação, "só que..." | Mesa de papel (kraft, creme, cortiça, lousa, tapete de corte, jeans, vermelho, marinho, preto), câmera deslizando, elementos caindo e escrevendo na hora | `cena(tl, fundo, kf)` + elementos abaixo |
| **RECORTE GIGANTE** | Apresentar ou reforçar o protagonista, frase forte sobre ele | PNG do jogador **do tamanho da tela** (altura 760–1100 px), com borda branca de adesivo, sobre fundo de cor ou papel, com palavra gigante atrás | `grande(nome, alt, cinza)`, `subir` |

A troca entre os modos acontece **na palavra** da narração. Nunca deixe a colagem "vazia" no começo de uma cena: o primeiro elemento entra no primeiro quadro (foi o único defeito encontrado na folha de contato do Haaland).

## 3. Imagem e filtro

- **1920×1080, 30 qps.** Relógio em passos de 33/33/34 ms: `tempo(i) = (i//3)*0.1 + [0, 0.033, 0.066][i%3]`.
- **Grade (`grade()`)** em todo quadro:
  - saturação 1,32, contraste 1,10, leve calor e bloom 0,32;
  - vinheta `VIN`;
  - **desfoque fraco na borda** `BORDA_DESF`: máscara radial que começa em 45% do raio, força máxima 0,75 e blur de 1,6 numa cópia a 1/4 da resolução.
  - O desfoque é fraco de propósito, para a marca d'água de outros canais nos cantos continuar legível.
- **Grão leve e balanço de mão** (`mao()`): a câmera nunca fica parada.
- **Logo** do Canetando em `W-135, 78`, com 95% de opacidade e sombra dupla (`acabar3`).
- **Vídeo de terceiro**: tela cheia **sem zoom** que corte a marca d'água, ou colado como card com fita (`video_colado`).
  - Nunca remova, tape ou corte marca d'água de outro canal.
- **Lição de memória:** guarde poucos clipes no cache, com quadros na resolução original (`clip_leve`, 3 clipes), e use `cobre()` para cobrir a tela mantendo a proporção.

## 4. Letras (pasta `videos-futebol/tipografia/`)

| Uso | Fonte | Função |
|---|---|---|
| Palavra/número gigante preto, letra por letra, linha de base fixa | **Anton** | `gigante()` (usa `glifo()`) |
| Rótulos, tarjas, notas | **Bebas Neue** | `rotulo`, `tarja`, `nota` |
| Título pequeno de máquina de escrever no topo | **Courier Prime Bold** | `maquina()` |
| Letra de mão vermelha no post-it | **Permanent Marker** | `postit()` |
| Legenda de polaroid | **Caveat** (peso 700) | `polaroid()` |
| Legenda amarela na imagem real; textos das capas | **Inter Black** (`/usr/share/fonts/opentype/inter/`) | `legenda`, `texto_tela`, capas |
| Frase minúscula nas capas (modelo Muniz) | **Nunito** peso 1000 | capas |
| Frase serifada sobre fundo branco nas capas | **DM Serif Display** | capas |

Paleta: preto `(22,20,20)`, branco, vermelho `(214,30,30)`, amarelo `(255,214,10)`, creme `(244,238,222)` e tinta `(200,24,30)`.

## 5. Elementos da colagem (todos em `motor_colagem.py`)

| Elemento | O que faz | Som |
|---|---|---|
| `adesivo` + `cair` | Escudo ou recorte com borda branca e sombra que cai de cima, escala de 1,6 para 1 com desfoque | papel |
| `gigante` | Palavra ou número pop letra por letra | tecla/impacto |
| `maquina` | Título digitado no topo | teclas |
| `contador` | Número subindo, com caixa preta opcional | teclas |
| `tarja_preta` | Tarja preta rasgada com texto | papel |
| `marca_texto` | Rótulo com fundo de marca-texto amarelo | caneta |
| `nota` | Papel de anotação com linhas | papel |
| `postit` | Post-it amarelo escrito à mão, letra por letra | caneta |
| `polaroid` | Foto com borda e legenda à mão | papel |
| `carimbo` + `tremer` | Carimbo vermelho batendo e sacudindo a tela | carimbo |
| `tracar`, `circulo`, `tracos` | Risco de caneta, seta, círculo e tracinhos de contagem | caneta |
| `video_colado` | Vídeo dentro de um card branco com fita | toque |
| `luz_vazada`, `flash`, `desfocar`, `zoom_blur` | Transições | brilho/whoosh |

Cada cena ocupa o mundo `BW=W+900 × BH=H+600`, e a câmera percorre keyframes com suavização (`caminho`).

## 6. Som (`audio_completo.py`)

- Narração comprimida; final em **−14 LUFS** (mixe e aplique `-af volume=-3dB` na junção estéreo; confira com `ebur128`).
- **Trilha sintetizada por clima de bloco:** tensa, épica, suspense, emocional. Ela fica ~17 LU abaixo da voz, com ducking de ~60%.
- **Silêncio curto antes de cada virada** ("só que...") e impacto na volta.
- **SFX baixos** vêm dos eventos do vídeo. Rode o vídeo em modo `eventos`; cada elemento anota quando entra:
  - teclas da máquina, papel, toque, carimbo, caneta, brilho;
  - whoosh, impacto e riser antes das viradas.
- O usuário reclama de whoosh alto: mantenha baixo.

## 7. Abertura e fechamento

- **0–3 s:** vídeo ou foto do protagonista em tela cheia, com legenda amarela da frase de gancho.
- **CTA de inscrição** na hora em que a narração pede, com a animação do usuário (`6-acervo/animacoes/inscreva-se_fundo_verde.mp4`, chroma) sobre papel ou ao lado do recorte gigante.
- **Botão "COMENTE"** (`botao_comente`) quando a narração pede comentário.
- **Fim:** logo grande + animação de inscreva-se + fade (`C_fim`).

## 8. Render e entrega

1. Planos contíguos com o tempo de início e fim tirado da transcrição por palavra (faster-whisper small, `word_timestamps`). Um `assert` confere que não há buraco.
2. Render em 4 partes paralelas: `python3 video.py <recortes> <saida_parte.mp4> parte:a:b`. Junte com `concat` e o áudio. Para corrigir um trecho, renderize só aquele intervalo e emende os quadros.
3. **Folha de contato** do vídeo pronto antes de entregar: procure papel vazio, texto cortado, rosto tapado, marca d'água ilegível.
4. Loudness −14 LUFS, H.264 crf 23, `maxrate 8M`, `+faststart`, abaixo de 400 MB.
5. Entregue com a tabela de blocos (tempo, assunto, clima da música) e os cortes de música.

## 9. Depois de cada vídeo (obrigatório)

Guarde tudo o que foi feito: fotos, PNGs, escudos, logos, objetos, animações, capas, roteiro, narração, código e os nossos vídeos prontos (prévias e final, em `videos-futebol/<projeto>/saida/`, em partes de até 95 MB).
**Só os vídeos de ilustração não se guardam** (lances, entrevistas e compilações de outros canais): cada vídeo fala de um assunto.
Depois rode `gerar_acervo.py` e registre neste documento o que o usuário aprovou ou reprovou.

### Registro de aprovações
- **dez/2026, Haaland: a gaiola de ouro**
  - Aprovado: híbrido real + colagem, recorte do tamanho da tela, abrir com o jogador, desfoque fraco na borda.
  - Reprovado: v2 só de colagem; PNG pequeno; abrir com a foto da gaiola.
- **dez/2026, Santos 2027: medo ou empolgação** (`videos-futebol/santos-2027/video.py`)
  - Aprovado ("ficou perfeito"): a prévia do 1º minuto no mesmo híbrido. Funcionou: pódio de escudos com 1º/2º/3º, contador de pontos na lousa com carimbo, recorte grande do jogador ao lado de palavra gigante (nunca atrás da cabeça), card com borda branca para vídeo com marca d'água (ge), post-its na cortiça para listar motivos.
  - Pedido do usuário: quando o assunto for mercado, citar os nomes que estão sendo falados no momento (ex.: Ganso, Danilo), não só sondagens antigas. Pesquisar o mercado na semana do vídeo.
  - Técnica: planos no tempo da narração original; trechos regravados entram por `emendar.py` + `dados/emendas.json`, e o motor desloca tudo sozinho.
- **dez/2026, E se o Messi fosse brasileiro?** (`videos-futebol/messi-brasileiro/video.py`), pedidos do usuário na prévia, que valem daqui em diante:
  - **Legendas** (caixa amarela + faixa preta) **centralizadas** na tela, abrindo do centro para os lados (`legenda` do video.py).
  - **Vídeos em tela cheia com vinheta de desfoque mais forte** em volta (bordas desfocadas e um pouco escuras) e **filtro próprio, natural**: sombras levemente frias, luzes quentes, pouco mais de contraste e saturação (`filtro_video`).
  - **Logo do canal com ~20% de opacidade** (`acabar_logo`).
  - **Fotos com efeito 3D (2.5D)**: pessoa recortada (u2net) na frente, fundo sem a pessoa (inpaint) atrás; o fundo anda devagar para um lado e a pessoa cresce e anda para o outro (`foto3d`, arquivos em `recortes/3d/<nome>_frente.png` e `_fundo.jpg`).
  - "E se": vídeo real em P&B até a revelação, que vem em cor ("é amarela").
  - **Sem selo "IMAGEM GERADA POR IA" na tela** (o usuário não quer). Em troca, marcar "conteúdo alterado ou sintético" no YouTube Studio ao publicar.
  - **Legenda amarela/preta só em momentos-chave**: nome de jogador, cidade ou algo muito importante. Não colocar em toda cena.
  - **Parte do "se inscreva"/like: só um vídeo rodando** (qualquer cena do vídeo) com o botão de inscrição por cima. Sem foto, sem PNG.
  - Número importante com foto do momento: "8 Bolas de Ouro" mostra o Messi segurando a Bola de Ouro.
  - **Música agitada** (~140 bpm, bumbo em todo tempo) do começo até o pedido de inscrição (`'agitada'` no audio_completo.py).
  - Mudar só o que o usuário pedir; o que ele aprovou (ex.: movimento 3D das fotos) fica como está.
  - Marca d'água de outros canais: não remover; trocar o trecho por outra fonte ou por colagem (V22 virou polaroids).

### Moldura amarela/preta (correção de 25/12/2026, Messi brasileiro)
- **Só aparece em cidade, estádio ou jogo/competição importante** (ex.: BARCELONA, VILA BELMIRO, MARACANÃ, MINEIRÃO, PEQUIM 2008, QUARTAS 2010, RÚSSIA 2018, OITAVAS 2026).
- **Não** usar em nome de jogador (Ronaldo, Neymar, Henry, Götze, Haaland...) nem em frase descritiva (idade, doença, apelido).
- No código: lista `LEGENDA_OK` em `videos-futebol/messi-brasileiro/video.py`; a função `legenda()` ignora o que não estiver nela.

### Companheiros do Neymar no Santos (dez/2026, `videos-futebol/companheiros-neymar-santos/video.py`)
- Prévia do 1º minuto aprovada ("ficou bom"): híbrido, fotos 3D, polaroids, post-its, legenda só em estádio/jogo importante.
- **Vídeos sem moldura/card branco** (pedido do usuário): sempre "só o vídeo", com o desfoque e o filtro (`cheio` + `filtro_video`).
  - Vídeo 16:9: tela cheia.
  - Vídeo 4:3 com marca d'água de outro canal: inteiro na altura da tela, por cima de uma cópia dele mesmo desfocada, com borda suave, sem moldura (`inteiro()`, lista `FIT`). Assim nada é cortado e a marca continua lá.
  - O card com borda branca (`card`, `cseq`) **não se usa mais**.
- Marca d'água de outros canais continua sem ser removida (o usuário pediu "tire alguma marca"; a regra do canal é não remover). Quando incomodar, troca-se o trecho.
- Narração: pausas maiores só nas trocas de assunto (`dados/pausas.py`); pausa de 7 s com o som original do gol (lista `ORIG` no `audio_completo.py`).
