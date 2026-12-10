# Regra do estilo (inegociável)

Vale para todo vídeo, de qualquer tema. O `CLAUDE.md` do projeto resume estas regras e aponta para cá.

## 0. Referência principal: os vídeos ORIGINAIS
- O padrão de qualidade são **sempre os vídeos de inspiração originais** (`5-referencias/`: quadros-chave, folhas de contato, decupagem, medidas).
- **Nunca use um vídeo nosso como alvo.** Copiar a nossa cópia faz a qualidade cair a cada vídeo. Os vídeos já feitos servem só como **código reutilizável** (motor, peças, soluções técnicas).
- Toda entrega passa por `7-motor/ferramentas/comparar_referencia.py`. Uma medida “FORA” bloqueia a entrega.

## 1. Antes de criar qualquer cena
- **Consulte a biblioteca** (este cérebro) antes de escrever o roteiro, a decupagem ou o código de uma cena. Para achar rápido, use `biblioteca-visual.html` ou `indice.json`.
- **Siga exatamente** os personagens (molde e proporções), os cenários, as cores (tokens) e as expressões da biblioteca. Não invente nada fora dela.
- **Se algo faltar, acrescente primeiro à biblioteca** (doc + código novo, no mesmo formato de tabela) e só depois use. Gere de novo o índice visual.
- Na decupagem, **cite os códigos** (E, M, C, CEN, FX, V) em cada plano.

## 2. Personagens: sempre 2D
- **Recortes 2D chapados** (billboards) dentro do mundo 3D. **Nunca 3D.** Eles projetam sombra no chão 3D e são tingidos pela luz da cena: à noite, cabeça `#B4B6D3`.
- **Molde único:**
  - cabeça branca redonda (`#FCFBFE`, sombra `#D9D6E6`)
  - corpo de feijão sem pescoço, na cor do figurino
  - braços e pernas de palito, com mão redonda
  - olhos de ponto oval
  - sobrancelhas que fazem a atuação
  - boca como sinal
- **Contorno preto de desenho** `#231819`, com cerca de 3% da largura da cabeça. Cel shading de 2 tons. Nada de degradê.
- **Elenco original:** cor de figurino forte e diferente para cada um, um traço marcante (chapéu, cabelo, bigode, óculos) e um objeto que diga quem ele é. Nunca copie nome, crachá ou figurino de personagem de outro criador.
- **Expressões E01–E18:** a troca é **seca**, na palavra-chave da narração. A emoção sobe em 3 degraus (ex.: E05 → E13 → E02). O coro reage junto (E16). Gota de suor (FX01) na tensão.

## 3. Cenário: sempre 3D
- O fundo é **sempre 3D**, com luz, sombra e textura. **Nunca** use fundo 2D, foto ou cor chapada.
- **Acabamento** (07, “Acabamento no motor”):
  - bloom só nas luzes quentes
  - feixes volumétricos em janelas e lampiões
  - céu pintado
  - texturas de 1024 px com relevo (bump)
  - sombras nítidas (PCF, mapa de 4096)
  - granulação leve
- Janelas mostram um exterior 3D. Interiores de veículo aparecem dentro do cenário onde o veículo está.
- **Paleta:** base fria e escura, acentos quentes nos figurinos e alerta em vermelho saturado. Use as paletas por clima (dia, pôr do sol, entardecer, noite, espaço, chuva, interior rosa, institucional).

## 4. Movimento
- **Todo movimento de personagem e de câmera usa uma curva V01–V17**, escolhida pela tabela “Onde usar” (`3-movimento/09-curvas-de-movimento.md`, código em `7-motor/ferramentas/curvas.js`). Nada se move em velocidade constante.
- **Vale para todos os estilos do projeto.** O estilo Champions usa as mesmas curvas em Python (`biblioteca-champions/ferramentas/curvas.py`, regra em `biblioteca-champions/11-curvas-de-movimento.md`).
- **V12 (constante) é proibida em personagem e câmera.** Ela só serve para rodas, veículo em cruzeiro, fundo que passa e rotação contínua.
- **Padrões de curva:**

  | Movimento | Curva |
  |---|---|
  | Troca de pose (6–8 quadros) | V10 |
  | Personagem aparece | V11 |
  | Olhar | V07 |
  | Deslocamento | V05 |
  | Ciclo | V06 |
  | Push-in | V02 |
  | Close | V07 |
  | Chegada ou reação | V04 |
  | Travelling lateral | V17 |
  | Impacto | V08 |
  | Rebote | V09 |
- **A câmera nunca fica parada.** Depois da curva, segue o balanço de mão.

## 5. Edição, legenda e som
- Plano novo a cada 1,2–3 s, com cortes secos. Há pelo menos uma transição “através de objeto” (mergulho na tela, com clarão e recuo).
- **Legenda:**
  - 1 a 3 palavras por vez, branca, extra-bold (Montserrat Black)
  - contorno preto, sem caixa
  - altura da maiúscula de 3,5–4% do quadro, posição entre 72% e 76% da altura
- **Estrutura de cerca de 60 s:** gancho (0–3 s) → o quê/como → regra/teste → prova surpreendente → escala → reviravolta → fecho que resolve com o próprio tema.
- **Som:**
  - whoosh em todo movimento
  - pop em toda troca de expressão
  - música em Ré menor a −23 dB da voz, com ducking na virada

## 6. Produção
- Formato 9:16, 1080×1920, 30 fps.
- Motor: `videos/<projeto>/index.html` (three.js). Render quadro a quadro com o relógio pausado, em passos inteiros de **33/33/34 ms** (nunca `runFor(1000/30)`).
- **Antes de entregar:** `comparar_referencia.py` (originais × vídeo novo) e a folha de contato comparada com `5-referencias/folhas-de-contato/`.
