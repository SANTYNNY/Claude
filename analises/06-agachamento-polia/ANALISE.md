# Análise de edição: "Agachamento na polia é pra glúteo?"

**Arquivo:** `oliver_santynny_Df5TP5csK7w.mp4` · 132,4 s · 720×1280 (9:16) · 30 fps · **3.968 quadros**
**Formato:** apresentador falando para a câmera + painéis de motion graphics explicativos (vídeo educativo de musculação).
> Atenção: este vídeo **não** é do estilo cartoon 2D/3D do `cerebro/`. É outro formato, então fica numa pasta separada e não entra como referência do cartoon.

## Como foi analisado
- **Todos os 3.968 quadros** passaram por script (`cerebro/7-motor/ferramentas/analyze.py`): brilho, saturação, diferença entre quadros, histograma (cortes) e movimento de câmera. Dados em `dados/metricas_por_quadro.csv` e `dados/cortes.json`.
- **Layout de cada quadro** classificado automaticamente (tela cheia do apresentador / tela dividida / gráfico em tela cheia): `dados/layout.json`.
- **Folhas de contato** com 1 quadro a cada 10 (3 por segundo), com número do quadro e tempo: `folhas-de-contato/sheet_00..13.jpg`.
- **Quadros em resolução cheia** dos momentos-chave: `quadros/g1..g5.jpg`. **Transições quadro a quadro:** `quadros/transicoes.jpg`.
- **Narração transcrita** com tempo de cada palavra: `dados/transcricao.json`.

---

## 1. A fórmula em uma página
| Item | Como é |
|---|---|
| Estrutura | Gancho visual sem fala (11,5 s) → apresentador → explicação com gráficos → resumo → 3 aplicações → veredito. Termina seco, sem chamada final. |
| Três layouts | **A. Apresentador em tela cheia** (40 s, 30%) · **B. Tela dividida**: gráfico em cima (0–600 px) e apresentador embaixo (600–1280 px) (47 s, 36%) · **C. Gráfico em tela cheia** (45 s, 34%) |
| Ritmo da fala | **3,9 palavras/s**. Os respiros foram todos cortados: a maior pausa é de 0,58 s e só há 10 pausas acima de 0,3 s. |
| Ritmo visual | Algo novo entra na tela a cada **~1,3 s** (cartão, seta, barra, emoji, etiqueta). Um layout dura em média 8 s, mas nunca fica parado. |
| Legenda | 1 a 3 palavras por vez, MAIÚSCULAS, branca, fonte sem serifa extra-negrito (tipo Montserrat Black) com contorno preto. Entra com um borrão rápido (~3 quadros). Fica centralizada. |
| Gráficos | Fundo creme liso, título preto MAIÚSCULO + subtítulo cinza pequeno, cartões brancos arredondados com sombra suave, bonecos de palito, setas coloridas e etiquetas em pílula. Tudo **se monta no ritmo da fala** (cada elemento entra na palavra que o cita). |
| Áudio | Gancho com música alta (−16 LUFS, sem fala). Depois só a voz (média −13,7 dB). Nas pausas o fundo fica entre −35 e −44 dB, ou seja, sem trilha perceptível. |

## 2. Paleta (medida nos quadros)
| Uso | Cor |
|---|---|
| Fundo dos gráficos | `#F4EFEB` (creme) |
| Cartões | `#FDFDFD` com sombra suave |
| Texto/título, boneco | `#111111` (preto) |
| Vermelho de destaque (etiquetas, barra "tradicional", seta da força, "MAIOR") | `#E1372A` |
| Azul-marinho (barra "quadril", pílulas escuras, "MENOR") | `#1E2A42` |
| Azul (seta "puxa pra frente") | `#2D63BC` |
| Verde (seta do atrito, check ✅, "pode ser uma boa opção") | `#2A7E5A` |
| Cinza (barra "na polia", subtítulos, pílula neutra) | `#7F7C79` |
| Cabo/coluna da polia | bege `#D8D2C8` + bola marinho |

## 3. Medidas de layout (em 720×1280)
- **Tela dividida:** painel gráfico de 720×600 no topo; vídeo do apresentador recortado para preencher 720×680 embaixo.
- **Título do gráfico:** a ~45–80 px do topo, ~30 px de altura, MAIÚSCULO extra-negrito. Subtítulo ~12 px cinza logo abaixo.
- **Legenda:** tela cheia do apresentador e gráfico em tela cheia a ~78–79% da altura (y ≈ 1000). Tela dividida a ~90% (y ≈ 1150, dentro da metade de baixo).
- **Emojis de reação:** canto superior direito (x ≈ 640, y ≈ 400–460), ~60 px.
- **Etiqueta-título vermelha** (caixa vermelha, texto branco em 2 linhas) no topo central, sobre o apresentador.

## 4. Transições (vistas quadro a quadro em `quadros/transicoes.jpg`)
| Código | Transição | Duração | Onde aparece |
|---|---|---|---|
| T1 | **Fusão pelo branco**: o apresentador clareia e o gráfico surge por cima | ~8 quadros (0,27 s) | 21,1 s · 80,3 s · 123,7 s |
| T2 | **Empurrão vertical com motion blur**: o painel sobe borrado e o próximo título desce | ~6 quadros | 29,0 s · 46,0 s · 68,7 s · 88,6 s |
| T3 | **Empurrão horizontal com motion blur** (chicote) | ~6 quadros | 33,9 s · 48,6 s · 77,7 s · 116,1 s |
| T4 | **Fusão curta** entre cartões do mesmo tema | ~4 quadros | 61,7 s · 100,4 s · 107,5 s |
| T5 | **Entrada com borrão** (do gancho para o apresentador) | ~4 quadros | 11,6 s |

Não há corte seco entre layouts: toda troca de layout usa T1 a T4. Já dentro da fala do apresentador há cortes secos (jump cuts) escondidos pela legenda e pelos gestos.

## 5. Decupagem quadro a quadro
Layout: **A** = apresentador em tela cheia · **B** = tela dividida · **C** = gráfico em tela cheia.

| # | Tempo | Quadros | Layout | O que aparece e quando | Narração | Saída |
|---|---|---|---|---|---|---|
| 1 | 0,00–11,57 | 0–346 | Gancho (react) | Vídeo de academia de terceiros (moça fazendo agachamento na polia, marca d'água do TikTok) de fundo. O apresentador está recortado no canto inferior direito, olhando o vídeo, sério. No topo, uma faixa de 6 imagens anatômicas (glúteo/quadríceps). Os ✅ surgem um a um: 1,0 s · 2,0 s · 4,0 s · 9,3 s. "ISSO É PRA GLÚTEO?" + 🤔 em 1,0 s. Pílula vermelha "SERÁ MESMO?" em 7,0 s. | Sem fala. Música alta, que baixa em 9,5 s. A voz entra em ~11,1 s, antes do corte (J-cut). | T5 |
| 2 | 11,57–21,10 | 347–632 | A | Etiqueta vermelha "ISSO É PRA GLÚTEO MESMO?" no topo até ~13,9 s. Apresentador segurando o microfone de lapela como objeto de cena, com gestos fortes. | "Se você já viu algum conteúdo como esse, falando que esse exercício é pra glúteo, então esse vídeo é pra você. A variação desse agachamento… pela diferença da orientação da força, né?" | T1 |
| 3 | 21,10–29,07 | 633–871 | C | **ORIENTAÇÃO DA FORÇA** / "agachamento livre × na polia". Cartão 1 com boneco + peso (21,3 s). Seta vermelha para baixo (24,0 s) e pílula vermelha "só pra baixo" (24,3 s). Cartão 2 "cabo" desliza (25,7 s). Seta vermelha para baixo (27,0 s). Seta azul para frente + pílula azul "pra baixo + pra frente" (27,7 s). | "No agachamento tradicional a gente tem um peso livre, que a força é diretamente pra baixo. Já na polia, além de ser pra baixo, ele também vai puxar você pra frente." | T2 |
| 4 | 29,07–33,87 | 872–1015 | B | **PUXADA PRA FRENTE** / "o que ela aumenta". Cartão "🔺 torque na coluna" (31,3 s), "🔺 flexão do tronco" (33,0 s), ⚠️ (33,3 s). | "Essa puxada pra frente aumenta o torque tanto pra coluna e induz uma maior flexão ali do tronco." | T3 |
| 5 | 33,87–39,60 | 1016–1187 | A | Fala direta. Emoji 🤨 no canto superior direito em 39,0 s, na palavra "errado". | "Mas se a gente olhar só a força de resistência, que seria o cabo, a gente vai estar um pouco errado." | Título desce (T2) |
| 6 | 39,60–46,03 | 1188–1380 | B | **O QUE MUITA GENTE ACHA** / "olhando só o cabo". Pílula marinho "🤔 mais torque no quadril?" (42,7 s). Linha de base (43,7 s). Barra "quadril" marinho cresce (44,0 s). Barra "joelho" cinza pequena (45,3 s). | "Porque a gente acredita que ele gere um maior torque pro quadril do que pro joelho." | T2 |
| 7 | 46,03–48,67 | 1381–1459 | A | Emoji ☝️ no canto superior direito (46,3–48,6 s). | "Só que o corpo da gente também tem uma forma de reagir pra isso." | T3 (vem da direita) |
| 8a | 48,67–61,67 | 1460–1850 | C | **O CORPO REAGE** / "o que o cabo faz no seu apoio". Boneco agachado com cabo e chão hachurado. Seta azul "puxa pra frente" (49,7 s). Seta verde "atrito empurra o pé pra trás" (52,0 s). **Brilho vermelho pulsando no joelho** (56,3 s). Pílula "torque flexor de joelho" (57,0 s). Cartão "🔺 ênfase no joelho" (58,3 s). Cartão "🔻 ênfase no quadril" (60,3 s). | "Como ele está sendo puxado pra frente pelo cabo, a gente vai ter que ter uma força de atrito maior empurrando esse pé pra trás… gera um torque flexor de joelho, que aumenta a ênfase nessa articulação e diminui a do quadril." | T4 |
| 8b | 61,67–68,73 | 1851–2061 | C | **RESUMINDO** / "polia × agachamento livre". Linhas: "🔻🍑 quadril MENOR" (65,0 s), "🔺🦵 joelho MAIOR" (66,3 s), "🔺🦴 coluna MAIOR" (67,0 s). | "Então, resumindo, com o uso do cabo o torque vai ser menor pro quadril e maior pro joelho e pra coluna, comparado ao agachamento normal." | T2 com borrão |
| 9a | 68,73–77,67 | 2062–2330 | B | **QUANTO MAIS LONGE DA POLIA**. Pílula vermelha "maior a diferença" (69,7 s). **O boneco se afasta e o cabo fica mais deitado** (70–72 s, animado). Seta azul "te joga pra frente" (74,7 s). | "E essas diferenças são maiores quanto mais você afastar o aluno da polia, porque o vetor de força vai continuar te jogando pra frente." | T3 |
| 9b | 77,67–80,27 | 2331–2407 | B | **FATOR LIMITANTE** / "não dá pra usar tanta carga". Anilha 20 kg (78,3 s) → 3 anilhas (78,7 s) → ❌ vermelho em 2 delas (79,7 s) → pílula "menos carga" (80,0 s). | "Só que existe um fator limitante: não é possível a gente usar tanta carga nesse agachamento." | T1 |
| 10 | 80,37–88,63 | 2411–2658 | C | **TORQUE NO JOELHO** / "mesmo com mais ênfase relativa". Base (80,7 s). Barra cinza "na polia" cresce (82,7 s). Pílula "menos carga" (83,7 s). Barra vermelha "tradicional", mais alta, cresce (86,7 s). Pílula vermelha "ainda é MAIOR" (88,0 s). | "Então, por mais que ele tenha mais ênfase no joelho do que no quadril, provavelmente o torque oferecido no agachamento tradicional ainda é maior." | T2 (sobe) |
| 11 | 88,73–91,33 | 2662–2739 | A | Etiqueta vermelha "APLICAÇÕES PRÁTICAS" no topo. | "Então, baseando nisso, a gente pode pensar em aplicações práticas." | T3 |
| 12 | 91,33–100,37 | 2740–3010 | B | Cabeçalho vermelho "APLICAÇÕES PRÁTICAS". Cartão grande "① Aprender o movimento / quem ainda não tem técnica". "🎓 usar pra aprender o agachamento" (95,3 s). Pílula cinza "tem opções melhores" (97,7 s). "💻 consultoria online" (99,7 s). | "Uma pessoa que não tem tanta técnica… poderia usar pra que ela aprenda esse movimento. Apesar de eu achar que tem opções melhores, ou até mesmo pra uma consultoria online." | T4 |
| 13 | 100,53–107,43 | 3016–3222 | B | "② Ênfase no quadríceps / aproximando da polia". "📍 mais perto da polia" (105,0 s). "🏋️ move um pouco mais de carga" (106,7 s). | "Segundo ponto: ênfase pro quadríceps. Aí você aproximaria mais da polia e consegue mover um pouco mais de carga." | T4 |
| 14 | 107,57–116,07 | 3227–3481 | B | "③ Pouca estrutura / academia com pouca variedade". "academia de bairro" (111,3 s), "condomínio" (112,3 s) lado a lado. Pílula verde "pode ser uma boa opção" (115,0 s). | "Terceiro ponto: a academia que não tem tanta estrutura, de bairro, de condomínio… poderia ser uma boa opção também." | T3 |
| 15 | 116,07–123,70 | 3482–3710 | A | Fala de opinião. Emoji 🤷 no canto superior direito (121,3 s). | "Mas, tendo em vista as características desse exercício, eu ainda não vejo muita aplicação pra ele. Ele deixa muito a desejar quando a gente compara com outras opções, tá?" | T1 |
| 16 | 123,70–132,40 | 3711–3967 | C | **VEREDITO** / "de modo geral". Pílula marinho "agachamento convencional" (124,7 s). "+ variações" (126,3 s). "bem mais interessantes pra:" (128,0 s). "✅💪 produção de força" (129,0 s), "✅🧠 aprendizagem motora" (130,0 s), "✅📈 hipertrofia" (131,0 s). | "De modo geral, o agachamento convencional e as outras variações dele ainda podem ser bem mais interessantes pra produção de força, aprendizagem motora e pra hipertrofia." | Fim seco |

## 6. Estrutura do roteiro (para copiar com outro tema)
1. **Gancho visual (0–11 s):** um vídeo viral de outra pessoa + pergunta polêmica na tela ("ISSO É PRA GLÚTEO?" + 🤔) + "SERÁ MESMO?". Só música, sem fala: o espectador lê e fica curioso.
2. **Promessa (11–15 s):** "Se você já viu… então esse vídeo é pra você."
3. **Base técnica (15–34 s):** explica o conceito com um gráfico de comparação lado a lado (A × B).
4. **O equívoco comum (34–46 s):** "a gente vai estar um pouco errado" + gráfico do "que muita gente acha".
5. **A virada (46–68 s):** "só que o corpo reage" + a animação principal e mais longa (20 s) + resumo em tabela.
6. **Nuance (68–88 s):** o que aumenta o efeito e qual é o limite, com gráfico de barras.
7. **Aplicações práticas (88–116 s):** 3 itens numerados, um cartão por item.
8. **Opinião sincera (116–124 s):** "eu ainda não vejo muita aplicação".
9. **Veredito (124–132 s):** checklist final com ✅ e fim seco.

## 7. Receita para recriar
1. **Gravação:** apresentador em quarto escuro com objetos ao fundo (violões, estante), luz quente lateral, câmera vertical na altura dos olhos e enquadramento do peito para cima. Segure o microfone de lapela na mão como objeto de cena.
2. **Corte da fala:** remova todos os respiros e erros, deixando pausas de 0,3 s no máximo, para chegar a ~3,9 palavras/s.
3. **Gancho:** 10–12 s de um clipe do exercício. Use **gravação própria ou com licença**: o original usa um vídeo de terceiros com marca d'água do TikTok, e copiar isso tem risco de direito autoral. Coloque o apresentador recortado no canto, a faixa de imagens com ✅, a pergunta + emoji e uma pílula vermelha. Use música alta e faça a voz entrar 0,5 s antes do corte.
4. **Gráficos:** monte um painel por ideia (título + subtítulo + montagem progressiva). Cada elemento entra **na palavra que o cita**, com escala/deslize de ~6 quadros. Use bonecos de palito, setas com rótulo, barras que crescem, pílulas e cartões com emoji.
5. **Alternância de layout:** ~30% A / 36% B / 34% C. A animação mais importante fica em tela cheia (C). Listas e itens que se acumulam ficam na tela dividida (B). Opiniões e frases de virada ficam com o apresentador em tela cheia (A), com um emoji de reação.
6. **Transições:** só T1–T5 (seção 4), nunca corte seco entre layouts.
7. **Legenda:** 1–3 palavras, MAIÚSCULAS, branca com contorno preto, entrada com borrão, posição conforme a seção 3.
8. **Final:** checklist de veredito e fim seco, sem pedir inscrição.

## Arquivos desta pasta
- `folhas-de-contato/`: 14 folhas, 3 quadros por segundo, com número do quadro e tempo
- `quadros/g1–g5.jpg`: momentos-chave em resolução cheia · `quadros/transicoes.jpg`: 6 transições quadro a quadro
- `dados/transcricao.json`: narração com tempo por palavra · `dados/layout.json`: layout A/B/C por trecho · `dados/cortes.json`: trechos e cortes detectados · `dados/metricas_por_quadro.csv`: métricas dos 3.968 quadros
