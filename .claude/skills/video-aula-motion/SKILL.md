---
name: video-aula-motion
description: Transforma a narração de uma aula/curso (só o áudio) em vídeo 16:9 de motion graphics no estilo analisado quadro a quadro (cartões, chat digitando, telas das plataformas, números gigantes, transições animadas a cada ~2 s, trilha que muda com a história). Use quando o usuário mandar o áudio de uma aula ou pedir para editar/refinar uma aula nesse estilo.
---

# Aula em motion graphics a partir do áudio

Tudo do estilo está em `cerebro-aula/` (comece por `cerebro-aula/LEIA-PRIMEIRO.md`). As regras do cartoon 2D/3D (`cerebro/`) **não** valem aqui, só o princípio: a referência é sempre o vídeo original (`cerebro-aula/referencia/`), nunca uma aula nossa.

## Edição
Há mais de uma edição (`cerebro-aula/edicoes.md`): **grid1** (fundo âmbar-laranja escuro, cartões, chat; documentos 1–5) e **grid2** (escura, acento amarelo-laranja, chicote com borrão; `cerebro-aula/grid2/LEIA-PRIMEIRO.md`). Use a que o usuário pedir; sem pedido, pergunte ou repita a da aula anterior do curso. Grave `edicao:'grid2'` no roteiro e passe `--edicao grid2` ao comparador. Cores, peças, movimento e som vêm do documento da edição; a referência é o vídeo original dela.

## Processo

0. **Paleta do curso** (`cerebro-aula/paleta-curso.md`): amarelo-laranja, preto e branco nas duas edições (já está no motor; não volte ao azul nem ao lima).
1. **Projeto com o nome da aula:** `videos/aula-<nome-da-aula>/` (o vídeo sai como `aula-<nome-da-aula>.mp4`) com `audio/narracao.<ext>`; no roteiro, `aula:{nome:'<nome da aula>',numero:'NN'}` mostra o selo com o nome da aula no começo (some em ~6,5 s). Se o usuário não disser o nome, tire do assunto da fala.
2. **Limpar a voz:** `python3 cerebro-aula/motor/limpar_voz.py videos/<aula>/audio/narracao-original.mp3 videos/<aula>/audio/narracao.mp3` (Demucs + redução de ruído, sem ruído de fundo).
   **Transcrever:** `python3 cerebro-aula/motor/transcrever.py videos/<aula>/audio/narracao.mp3 videos/<aula>/build` → `palavras.json` e `frases.txt`. Corrija nomes próprios (Claude, Claude Code, skill, MCP...).
3. **Mapear a aula** (`1-analise-referencia.md` §3): gancho, problema, virada, passos, fecho. Marque cada "próximo passo".
4. **Decupar** em `videos/<aula>/decupagem.md`: uma linha por cena, com tempo, frase, tipo L, transição TR, entrada EL e som. Regras:
   - **ilustração literal**: cada substantivo forte vira objeto na tela (ferramenta → `logo`/`icones`; número → `numero`/`numeros`; prompt → `chat`; arquivo → `janela`; lista → `lista`; comparação → `compara`);
   - **fala → cena** (pedido de 24/12/2026): "criar o roteiro" → `caderno` sendo escrito; "procurar no YouTube/assistir" → `youtube`/`ytvideo` com trecho do usuário tocando; "transcrever" → `yttransc`; "Google/pesquisa/foto" → `google` (fotos 16:9 tiradas dos trechos do usuário); "edição" → `editor` com vídeos; "capa" → `capaeditor` ou capas do usuário (16:9); app citado (Claude, ElevenLabs, Gemini, Photoshop) → logo de `cerebro-aula/logos/` ou a tela do app; "mandar arquivo/vídeo pro Claude ou pro editor" → `arrastar`; "vídeo 2D, 3D, dinâmico" → `estilos` com `videos-usuario/estilos/`; ✓/✗ tocam certo/errado sozinhos. A aula é de vídeo **longo**: tudo em 16:9 (nada de quadro vertical de short).
   - **ilustrar ao máximo** (pedido do usuário): algo novo a cada ~1,5–1,9 s; cena nova a cada 2–5 s, nenhuma parada mais de ~6 s sem elemento novo (divida a cena ou use `em`, `fx`, `marcas`, `foco`); prefira a tela real/animada da fala a ícones soltos; elemento entra 0,3–0,5 s **antes** da palavra;
   - cada passo abre com `titulo` ("Passo 0N");
   - use exemplos reais do usuário (`5-meus-projetos.md`) quando a fala for sobre o que dá para fazer com o Claude.
   - cena real da fala (`2-gramatica-visual.md` L23–L32): requisitos → painel do Studio; seja membro → página do canal; descrição/link/contato → página do vídeo rolando; datas → calendário; passos → caderno; alguém assistindo → escritório 3D; "dinheiro só das views" → `viewsgrana`; gravação de tela do usuário mostrando o YouTube → `gravacao` sincronizada, com zoom e caixas; narração com IA/ElevenLabs → `vozia`; capa gerada no Gemini → `geminiapp` (logos em `cerebro-aula/logos/`); efeitos `fx` de dinheiro e views só onde a fala fala disso;
   - vídeos e marcas do usuário: trechos em `videos-usuario/` (sem a logo), capas em `capas/`, logos em `logos/`; canal fictício com banner e foto aleatórios;
5. **Roteiro:** `videos/<aula>/roteiro.js` (`window.ROTEIRO = {base:'../', audio:'../../videos/<aula>/audio/narracao.mp3', duracao, cenas:[...], som:{...}, cursor:[...]}`). Modelo completo: `videos/aula-demo/roteiro.js` (grid1) ou `videos/aula-demo-grid2/roteiro.js` (grid2, com `edicao:'grid2'`). Caminhos são relativos a `cerebro-aula/`.
6. **Prévia:** fotos de instantes com `aula.html?r=...&t=<s>` (Playwright) e confira contra `referencia/quadros-chave/`.
7. **Som** (`4-som.md`): trilha `abertura` no gancho (≈ −14 dB, nunca a `animada`), `aula` baixinha no resto (≈ −30 dB, `xf:3`) e `abertura` no fecho; trilha muda nos passos, corte seco antes do problema/frases fortes, riser antes da virada, poucos efeitos.
8. **Montar:** `python3 cerebro-aula/motor/montar.py videos/<aula>/roteiro.js 30 4` (30 fps, ~7,5 quadros/s de render: aula de 8 min ≈ 35 min). Em segundo plano, dê limite de tempo de 1 h ou mais: as partes rodam em paralelo e, se a tarefa for interrompida, nada se aproveita. Antes, teste o ritmo num trecho de 60 s (`render.js ... 30 <ini> <fim> 4`) com `comparar_aula.py`.
9. **Conferir:** folha de contato e `python3 cerebro-aula/motor/comparar_aula.py [--edicao grid2] videos/<aula>/<aula>.mp4 videos/<aula>/comparativo-referencia.jpg`. Medida FORA bloqueia a entrega.
10. **Entregar** com `videos/<aula>/titulo.md` (título, 2–3 alternativas, hashtags).

Se faltar um tipo de cena, ícone ou efeito, acrescente primeiro em `cerebro-aula/` (motor + documento) e só depois use.
