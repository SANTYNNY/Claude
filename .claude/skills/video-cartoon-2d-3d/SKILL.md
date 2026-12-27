---
name: video-cartoon-2d-3d
description: Cria um vídeo curto (≈60 s, 9:16) no estilo validado de cartoon 2D em cenário 3D, sobre qualquer tema (futebol, agricultura, história, Bíblia, corpo humano, produto). Use quando o usuário mandar uma ideia, tema, roteiro ou narração para virar vídeo nesse estilo, ou pedir para refinar um vídeo do estilo.
---

# Vídeo no estilo cartoon 2D em cenário 3D

Este é o processo completo que produziu e refinou os vídeos validados (teste-astronautas e Os Táxis do Marne). Siga-o inteiro, toda vez.

## Três regras acima de tudo

1. **A biblioteca manda.** Antes de qualquer roteiro, decupagem ou código, consulte `cerebro/`:
   - comece por `cerebro/LEIA-PRIMEIRO.md` e `cerebro/regra-do-estilo.md`
   - para achar elementos, use `cerebro/indice.json` (ou `biblioteca-visual.html`)

   Siga exatamente o molde dos personagens, os tokens de cor, as expressões E, as câmeras C, as curvas V, os cenários CEN e os efeitos FX. Se algo faltar, **acrescente primeiro à biblioteca** e só depois use.
2. **A referência principal são os vídeos de inspiração ORIGINAIS.** Toda decisão de visual, ritmo, luz, textura, expressão e câmera se compara com `cerebro/5-referencias/`:
   - `quadros-chave/`
   - `folhas-de-contato/`
   - `decupagem/`
   - `dados/`

   **Nunca use um vídeo nosso como alvo de qualidade.** Copiar a nossa cópia faz a qualidade cair a cada vídeo. Os vídeos já feitos (`videos/*`) servem **só como código reutilizável**: motor, soluções técnicas, peças de personagem. Nunca servem como padrão visual.
3. **Estilo inegociável:**
   - personagens 2D chapados com contorno `#231819`, nunca 3D
   - fundo sempre 3D, com luz, sombra e textura
   - todo movimento com uma curva V01–V17 (V12 proibida em personagem e câmera)
   - elenco sempre original

## Processo

### 1. Tema → mundo
- Leia `cerebro/6-temas/temas.md`.
- Escolha de 3 a 5 tipos de ambiente (íntimo, controle, social, descanso, revelação, exterior grande) e mapeie cada um num CEN existente ou num CEN novo.
- Antes de criar um CEN novo, **olhe os quadros-chave originais** do tipo de ambiente correspondente (o índice liga cada CEN a um quadro de referência). Copie deles a densidade de detalhes, a luz e a paleta.
- Elenco: 2 a 4 personagens originais no molde (`cerebro/2-personagens/elenco.md`, “Como criar um personagem novo”). Animal de 4 patas usa o molde de bicho de verdade (02-personagens, "Animais de 4 patas"; `quad:true`), nunca o corpo de gente.

### 2. História e roteiro
- **Se for história real:** pesquise e guarde as fontes (pesquisa na web). Prefira um fato curioso com uma reviravolta.
- Escreva em `roteiros/NN-nome.md` com a estrutura de `cerebro/1-estilo/08-edicao-legendas-ritmo.md` (D):

  | Tempo | Bloco |
  |---|---|
  | 0–3 s | Gancho |
  | — | O quê/como |
  | — | Regra/teste com números |
  | — | Prova surpreendente |
  | — | Escala |
  | — | Reviravolta |
  | — | Fecho que resolve com o próprio tema |
- Cerca de 150 palavras para 60 s. Cada frase precisa virar uma imagem concreta (o “explicativo visual literal”).

### 3. Narração e tempos
- A narração vem do usuário (ex.: ElevenLabs) em `videos/<proj>/audio/narracao.mp3`.
- Gere `build/palavras.json` (`[{w,s,e}]`, tempo por palavra; por exemplo, faster-whisper com `word_timestamps=True`). Corrija a grafia das palavras pelo roteiro (dicionário `TXT` em `roteiro.py`).

### 4. Projeto e motor
```bash
python3 cerebro/7-motor/novo_projeto.py <nome>
```
O comando copia o motor mais recente. Depois troque:
- `src/personagens.js`: `CAST` e `hair()`
- `src/cenarios.js`: `ENVS` e `LUZ`
- `src/motor.js`: objetos e FX

O mapa de arquivos está em `cerebro/7-motor/LEIAME.md`.

**Acabamento obrigatório** (`cerebro/1-estilo/07-paleta-luz-texturas.md`, “Acabamento no motor” e seção F):
- `realce.js` ligado (o `novo_projeto.py` já faz isso). Ele cuida do brilho nas luzes, do sol com raios e reflexo de lente, do desfoque de profundidade, da gradação só no fundo, da vinheta e dos céus vivos. Os personagens ficam fora pela máscara.
- `fundoRealista({...})` no fim do arquivo da cena (referências 11–13, `07-paleta` seção G): céu pintado de nuvens grandes, sol baixo e quente, chão com relevo, montanhas na névoa, poças. 1 em cada 3 planos com lente aberta baixa (C16/C27).
- `realismo-foto.js` (07-paleta seção H): texturas reais CC0 nos objetos 3D (`texReal`), chão molhado espelhado (`espelho` + `molhar`). Nunca nos personagens.
- `acoes-corpo.js` (3-movimento/10-acoes-do-corpo.md, M13–M28): ações do corpo medidas nos originais. Golpe com ferramenta em 4 tempos (antecipação 3–5 q, golpe 2 q com rastro, contato 5–8 q com lascas, volta 6 q), cavar, carregar andando, empurrar, girar válvula, comer, arremessar, levar um golpe, correr. Use `pose:'golpe1'` + `prop:'machado'` etc. e ponha o contato no tempo da palavra. Todo contato tem resposta física (lasca, estrela, terra).
- `clima.js` (07-paleta seção I): `clima({cenario:'sol'|'nublado'|'chuva'|'noite'|...})` no fim da cena e `clima:` por plano. Escolha a hora e o tempo pela história (tristeza: nublado/chuva; mistério: noite/neblina; fecho feliz: sol). Fogo e fumaça com `fogo()`/`fumaca()` sempre que a história tiver incêndio, fogueira, vela, chaminé, motor ou trem.
- **Corpo, física e luz** (`vida.js`, 3-movimento/11-corpo-fisica-luz.md): use as poses M31–M39 (sentar, deitar, pular, puxar, triste, desesperado) e as expressões E19–E21 onde a cena pede; a luz de cada plano vem da história (FX55 clarão, FX56 meteoro em cena escura, FX59 boate, clima `quente` com FX60), com física visível (FX57 sombra que cresce, FX58 líquido que corre). Nada de contorno dourado do lado da luz.
- **Cenário completo e câmera que viaja** (04-movimentos C29–C33, referência 14): construa o lugar inteiro onde a história se passa (ruas ligadas, interiores, veículos com interior) e planeje pelo menos 2 tomadas contínuas com `cam:{caminho:[...], olhar:[...], c:'V03'}`: a abertura do alto até o personagem e uma de entrar ou sair (carro, janela, porta).
- `estiloCinema({recuo:1.3})` depois de `clima()` (07-paleta J, aprovado): acabamento cinema em qualquer hora. Ao recuar a câmera, confira cada plano no vídeo pronto (a câmera pode entrar numa parede ou num toldo; corrija com `recuo` no `cam` do plano). Enquadramento-alvo: cabeça com cerca de 0,14 da altura do quadro, personagem inteiro dentro do quadro, cabeça perto do meio (04-movimentos, "Enquadramento medido nos originais"); confira com `medir_enquadramento.py`.
- Traço de espessura variável e toon shading nos personagens (02-personagens): já vêm no `montar.py` do projeto-base; confira na ficha e num quadro de 1080 px.
- **Corte no movimento (C26):** cerca de 70% dos planos mostram só um pedaço de um movimento maior. Na câmera, use `u0`/`u1` (`09-curvas`, "Curvas medidas nos originais"). O movimento completo, do repouso ao repouso, fica para a abertura, o final e as revelações.
- cenário cheio, no padrão das referências 06–10:
  - noite fria com janelas e lampiões quentes;
  - chão que reflete;
  - luz entrando por janela ou persiana;
  - contraluz no pôr do sol.
- granulação
- feixes volumétricos
- céu pintado
- texturas de 1024 px com bump
- sombras PCF com mapa de 4096
- câmera com `far` de 700 (o céu precisa caber)
- janelas com exterior 3D
- interiores de veículo hospedados no exterior

### 5. Personagens: fichas antes de animar
```bash
node cerebro/7-motor/ferramentas/fichas.js videos/<proj>/index.html cerebro/2-personagens/fichas <proj>-
```
Olhe cada ficha **ao lado de** `cerebro/5-referencias/detalhes/folha-expressoes.jpg` (rostos originais). Confira:
- contorno
- olhos de ponto
- sobrancelhas que atuam
- traço marcante legível
- nenhuma semelhança com personagem de outro criador

### 6. Decupagem (`build/roteiro.py`)
- Um plano a cada 1,2–3 s, com corte na palavra.
- Cada plano cita `CEN · C · V · E · M · FX` no campo `cena`. A câmera usa a curva da tabela `CAMV`:

  | Câmera | Curva |
  |---|---|
  | C01 | V02 |
  | C02 | V04 |
  | C04 | V05 |
  | C05 | V17 |
  | C06, C07 | V07 |
  | C10 | V02 |
  | C11 | V04 |
  | C15 | V04 |
  | C16 lente aberta baixa, C22 vertigem, C23 de cima | V02 |
  | C17 primeiro plano desfocado, C18 troca de foco, C24 por cima do ombro | V07 |
  | C19 grua em arco | V03 |
  | C20 drone que mergulha | V05 |
  | C21 holandesa, C25 close de lente aberta | V04 |
- **Variedade de câmera (referências 06–10):** a cada 3 ou 4 planos, um plano C16, C17 ou C25. Abra cenário novo com C20. Use C21 ou C22 no susto ou na descoberta. Os campos de `cam` (`fov`, `m`, `arc`, `roll`, `foco`, `ab`) estão em `04-movimentos.md`.
- **Expressões:** troca seca na palavra-chave (`kw`), escada de emoção em 3 degraus, coro E16 junto, gota de suor FX01 na tensão.
- **Poses e entradas:**

  | Ação | Curva |
  |---|---|
  | Troca de pose | V10 |
  | Aparecer | V11 |
  | Olhar | V07 |
  | Deslocamento | V05 |
  | Impacto | V08 |
  | Rebote | V09 |
- Inclua pelo menos uma transição através de objeto (mergulho na tela, com clarão).

Monte e veja:
```bash
cd videos/<proj>/build && python3 roteiro.py && python3 montar.py
```

### 7. Diagnóstico rápido antes do render final
- Renderize 1 quadro de vários planos em 540×960 e monte uma folha.
- Compare com os quadros-chave **originais** do mesmo tipo de ambiente.
- Procure:
  - céu ausente
  - objetos flutuando
  - câmera bloqueada
  - bloom leitoso (as cabeças não podem brilhar; céu e nuvens brancas também não)
  - desfoque escondendo o personagem (o primeiro plano deve emoldurar, não tapar)
  - textura “rabiscada”
  - personagem sem sombra ou sem tingimento de luz

Corrija e repita até o quadro aguentar a comparação lado a lado.

### 8. Som
```bash
python3 audio.py ../audio/narracao.mp3
```
- whoosh em todo movimento
- pop em toda troca de expressão
- música em Ré menor a −23 dB, com ducking na virada

Refaça a trilha sempre que os tempos do roteiro mudarem.

### 9. Render final (1080×1920, 30 fps)
- Divida em 3 trechos paralelos (`seg.txt`: plano inicial e número de quadros) e rode `node render.js ../index.html <saida> <n> 1080 1920 <plano>`.
- O relógio fica pausado e avança em **passos inteiros de 33/33/34 ms**, nunca `runFor(1000/30)`.
- O Chromium precisa de `--use-gl=angle --use-angle=swiftshader` e do proxy do ambiente.
- Junte os quadros com ffmpeg (`-crf 17`, `yuv420p`, áudio AAC, `+faststart`).

### 10. Conferência contra os ORIGINAIS (obrigatória)
```bash
python3 cerebro/7-motor/ferramentas/comparar_referencia.py videos/<proj>/<proj>.mp4 videos/<proj>/comparativo-referencia.jpg
```
- Olhe a folha: em cima os originais, embaixo o nosso.
- Leia os avisos de brilho, saturação, contraste, nitidez e cortes por minuto. **Medida “FORA” bloqueia a entrega:** corrija e renderize de novo.
- Faça também a folha de contato do vídeo (1 quadro a cada 1,5 s). Compare com `cerebro/5-referencias/folhas-de-contato/` em densidade de detalhes, leitura das expressões e câmera viva.
- Não use “ficou igual ao vídeo anterior” como critério de aprovação.

### 11. Atualizar o cérebro
- Copie as fichas novas para `cerebro/2-personagens/fichas/` e as miniaturas dos cenários novos para `cerebro/4-cenarios/miniaturas/CEN-xx_nome.jpg`.
- Acrescente aos documentos as técnicas novas que funcionaram (07 “Acabamento no motor”, 05, 06).
- Rode `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`.
- As miniaturas nossas são **catálogo de peças**. O quadro de referência de cada CEN continua sendo o original.

### 12. Entrega
- Faça o commit e o push no branch de trabalho (os mp4 com `git add -f`).
- Se o usuário usar o repositório de vídeos, copie para lá também.
- Envie o vídeo e a folha comparativa.
- **Sempre entregue o vídeo pronto com o título para postar** (curto, chamativo, em português, no estilo dos Reels que viralizam), junto com 2 ou 3 alternativas e as hashtags. Salve tudo em `videos/<projeto>/titulo.md`.
- Responda em português, em poucas frases: o que mudou, a duração e o resultado da comparação com os originais.

## Armadilhas já resolvidas (não repetir)

| Sintoma | Causa e solução |
|---|---|
| Imagem adianta 2% em relação à voz | Usar passos de 33/33/34 ms |
| O céu não aparece | `far` da câmera menor que o raio do céu; usar 700 |
| Sombras moles e borradas | `PCFSoftShadowMap`; usar `PCFShadowMap`, mapa de 4096 |
| Bloom deixa tudo leitoso | O limiar pegou as cabeças brancas; aplicar bloom só onde vermelho > azul |
| A troca de plano não avança | Checar `rtT>=dur` no loop, carregando o excesso de tempo |
| `CAST is not defined` no Playwright | O script fica dentro de um bloco `{}`; expor com `window.__kit` (`montar.py` já faz) |
| A página não carrega o three.js no Playwright | Passar `proxy: {server: process.env.HTTPS_PROXY}` |
| Objeto aparece onde não devia | Deixar objetos escondidos por padrão e ligar só no plano |
