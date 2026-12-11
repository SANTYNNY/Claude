# A fórmula do estilo (em uma página)

Estilo de **sitcom animada adulta 2D sobre futebol**: caricaturas de jogadores e técnicos vivendo juntos numa mansão, no formato de **reality show / falso documentário**. Tudo é 2D (personagens e cenários). Não existe 3D neste estilo.

Fonte: 5 episódios de referência, 36.378 quadros lidos um a um (ver `../5-referencias/`).

## 1. Desenho
- **Traço vetorial limpo, espessura uniforme**, cor quase preta e quente (`#1F150C` a `#2E1C13`, token `TR-CONTORNO`).
  - Espessura em 1080p: ~4–5 px em close, ~2–3 px em plano médio, ~1,5 px em plano geral. O traço é do desenho, então afina quando o personagem fica pequeno.
  - Linhas internas (rugas, cabelo, dobras de roupa, joelho) são **mais finas** que o contorno externo (~60%).
- **Cor chapada + 1 tom de sombra** (cel shading de 2 tons). A sombra é uma mancha recortada, mais escura e levemente mais saturada que a base, sob o queixo, nas axilas, no lado oposto à luz e sob o cabelo.
- **Texturas desenhadas, nunca fotográficas:**
  - barba por fazer em pontilhado
  - olheiras como mancha de pele mais escura
  - fios de cabelo em linhas finas
  - papel de parede com padrão tom sobre tom
- **Sem degradê nos personagens.** Degradê suave só em céu, luz de abajur, fundo da cartela dourada e efeitos (brilho, luz de festa).

## 2. Personagens
- **Caricatura semi-realista**: 6,5 a 7 cabeças de altura. A cabeça é um pouco maior que o real, e os traços marcantes de cada um são exagerados (nariz, queixo, cabelo, sobrancelha, orelhas).
- **Olhos:** esclera branca grande, pupila preta pequena e redonda (ponto), pálpebra superior em traço grosso. Íris colorida é rara.
- **Sobrancelhas grossas e muito móveis**: são o motor da expressão.
- **Boca:** quando aberta, mostra faixa de dentes brancos, interior vinho escuro e língua rosa.
- **Figurino de futebol realista:** camisa do clube com escudo, short, meião, **chinelo slide com meia** (marca registrada dentro de casa). Técnicos usam agasalho com iniciais bordadas ou terno.
- Detalhe completo em `../2-personagens/`.

## 3. Cenários
- **2D desenhado, com perspectiva correta e muito detalhe:** mansão luxuosa, salas com papel de parede, molduras, troféus, lustres, cortinas de veludo.
- O traço do cenário é o mesmo do personagem, só mais fino. As cores são um pouco **menos saturadas** que as do personagem, para ele se destacar.
- **Profundidade:** o fundo distante pode ser desfocado (desfoque de lente) em closes e planos com câmera rápida.
- Detalhe completo em `../4-cenarios/`.

## 4. Animação
- **Animação limitada "em 2s":** cerca de 12 desenhos novos por segundo, e cada desenho segura 2 quadros a 24 qps. O corpo fica parado; mexem só boca, sobrancelha, olhos e um braço por vez.
- **Gestos de mão constantes** em quem fala: dedo em riste, palma aberta, mão no peito, encolher de ombros. Há uma pose de gesto a cada 1–2 s de fala.
- **Câmera:** fica parada em 70% dos quadros. Nos confessionários faz push-in ou pull lento. Nas trocas de lugar e nos gags usa o **chicote** (whip pan com borrão de movimento, 0,2 s).
- Detalhe em `../3-movimento/04-movimentos.md`.

## 5. Formato e ritmo
- **Tela:** 16:9 (1920×1080), 24 qps.
- **Plano médio:** dura 2,5–3 s (mediana 2,1–3,0 s). Os planos de diálogo duram de 1 a 9 s.
- **Estrutura fixa** (ver `../6-historia/estrutura-narrativa.md`):
  1. abertura com tour na mansão e narração-pergunta
  2. cartelas douradas apresentando os personagens com uma piada cada
  3. história em 3 atos intercalada com confessionários
  4. piada final
  5. créditos
- **Confessionário:** personagem sentado, olhando para a câmera, com placa dourada de nome no canto inferior esquerdo.
- Detalhe em `08-edicao-ritmo.md`.

## 6. Humor
- Sátira de notícias reais do futebol: lesões, fama de "time que amarela", rivalidades, dinheiro, transferências, redes sociais.
- Cada personagem tem **uma obsessão** que gera todas as piadas dele.
- **Gags visuais:** choque elétrico com raio-x de esqueleto, explosão com cabelo frito e fuligem, tela vermelha de raiva, inserção gráfica explicativa (livro, celular).
