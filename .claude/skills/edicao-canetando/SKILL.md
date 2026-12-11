---
name: edicao-canetando
description: Cria vídeos, capas e títulos do canal de futebol Canetando no estilo que o usuário validou (edição híbrida de imagem real + colagem de papel, modelo R3 "A La Liga acabou..."), reaproveitando o acervo local de fotos, PNGs, escudos, logos, objetos e capas. Use para todo vídeo, prévia, refino, capa ou título do Canetando, ou quando o usuário mandar narração, roteiro ou material de futebol.
---

# Edição Canetando (estilo validado)

O cérebro local fica em `cerebro-futebol/`. **Sempre consulte a biblioteca antes de editar** e siga o estilo validado. Nunca invente um estilo novo.
Este processo vale acima do plugin `edicao-video-futebol-canal` quando houver conflito.

## 0. Leia antes de começar (sempre)
1. `cerebro-futebol/0-estilo-validado/ESTILO-CANETANDO.md`: o estilo aprovado, as funções do motor e o registro do que foi aprovado ou reprovado.
2. `cerebro-futebol/0-estilo-validado/CAPAS.md` (se houver capa ou título) e `ROTEIRO.md` (se houver roteiro).
3. `cerebro-futebol/6-acervo/acervo.json` e `6-acervo/folhas/*.jpg`: o que já existe (pessoas, PNGs, escudos, logos, objetos, capas).
4. `cerebro-futebol/7-motor/LEIA.md`: como usar o código.
5. A referência visual é o vídeo R3 (`5-referencias/folhas-de-contato/R3_laliga/`). Nosso vídeo pronto serve só como código reutilizável e lembrete do aprovado.

## 1. Vídeo novo
1. `python3 cerebro-futebol/7-motor/novo_projeto.py <nome>`.
2. Narração em `narracao/narracao.mp3`, depois `transcrever_palavras.py` (tempos por palavra).
3. **Blocos:** divida a narração em blocos e marque cada um como **REAL** (lances, entrevistas, fotos do que é dito), **COLAGEM** (números, datas, contratos, explicações, viradas) ou **RECORTE GIGANTE** (protagonista).
   - Mostre a tabela de blocos ao usuário.
4. **Material:** procure primeiro no acervo; preencha o `MATERIAIS.md` com o que já existe.
   - Peça só o que faltar, com código (V01, F01, E01).
   - Links só de canais de fã ou compilação, nunca de grandes detentores de direitos.
5. **Recortes** com `recortar.py`, salvos em `recortes/`.
6. **Prévia** dos primeiros ~60 s; espere a aprovação do usuário. Depois faça o vídeo completo.
7. **Planos:** parta de `exemplo_video_completo_haaland.py`. Cada plano começa numa palavra, sem buracos (assert).
   - Nenhuma cena de colagem começa vazia.
   - O vídeo abre com vídeo ou foto do protagonista.
   - Recorte sempre do tamanho da tela.
   - Desfoque fraco na borda de toda imagem em tela cheia.
   - Logo no canto superior direito.
8. **Teste em quadros soltos**, depois render em 4 partes e eventos de som.
   - `audio_completo.py` com `BLOCOS`, `CORTES` e `IMPACTOS` do vídeo novo; whoosh baixo.
9. **Confira antes de entregar:**
   - folha de contato do vídeo inteiro: papel vazio, texto cortado, rosto tapado, marca d'água legível;
   - −14 LUFS, abaixo de 400 MB.
   - Entregue com a tabela de blocos e os cortes de música.
10. **Guarde no acervo** (passo 4 abaixo).

## 2. Capas e títulos
- 1280×720, **sem logo**, 2–4 palavras que **completam** o título, um rosto grande com a roupa do clube do assunto.
- Use os modelos de `CAPAS.md` (Gustavo Marques: rosto perto e tela dividida; Muniz Fut: foto de jogo e fundo branco; Victorando; colagem; P&B + vermelho) e o código de `7-motor/capas/`.
- Confira a versão de 320 px. Entregue 2–3 versões e indique uma favorita.
- Títulos: 6–8 opções em 3 grupos, todos com menos de 60 caracteres. Recomende 1 ou 2 e diga qual capa combina com cada um.

## 3. Regras que nunca mudam
- Nunca remova, corte ou tape marca d'água de outro canal (tela cheia sem zoom, ou card).
- Não invente fatos nem citações. Use "segundo a imprensa..." no que não está confirmado.
- Avise uma vez sobre risco de Content ID em trechos de transmissão.
- Commit e push no branch de trabalho; vídeos de ilustração (fontes de outros canais) não vão para o git; nossos vídeos prontos vão, em partes de até 95 MB.

## 4. Depois de cada entrega (obrigatório, sem o usuário pedir)
1. Guarde tudo com `python3 cerebro-futebol/7-motor/ferramentas/guardar.py <tipo> <arquivo> ...`:
   - fotos → `foto <arq> <pessoa>`; recortes → `png <arq> <pessoa>`; escudos → `escudo <arq> <clube>`;
   - **não guarde vídeos de ilustração** (lances, entrevistas de outros canais): cada vídeo fala de um assunto;
   - guarde os nossos vídeos prontos (prévias e final) em `videos-futebol/<projeto>/saida/`, em partes de até 95 MB (`ffmpeg -c copy -f segment -segment_time 125`);
   - capas → `capa <arq> <projeto>`; narração e MATERIAIS → `roteiro <arq> <projeto>`.
2. Rode `gerar_acervo.py` (o `guardar.py` já roda).
3. Se o usuário aprovou ou reprovou algo novo, acrescente ao "Registro de aprovações" em `ESTILO-CANETANDO.md`, à seção certa de `CAPAS.md` e, se for técnica nova, ao motor (`7-motor/`).
4. Commit e push.
