# Análise de edição: "Eu concordo com os posturologistas" (síndrome cruzada superior)

**Arquivo:** `guiroxkow_Dg0Dp7sAoI4.mp4` · 176,8 s · 720×1280 (9:16) · 30 fps · **5.301 quadros**
**Formato:** apresentador em tela cheia **o tempo todo**, com elementos gráficos **flutuando por cima do vídeo**: cartões escuros, prints de artigo, painéis ilustrados, adesivos de texto e ícones. Termina numa tela final de chamada. É diferente do vídeo 06 (`analises/06-agachamento-polia/`), que dividia a tela e usava fundo creme.

## Como foi analisado
- **Todos os 5.301 quadros** passaram por script (brilho, diferença entre quadros, histograma, movimento): `dados/metricas_por_quadro.csv`.
- **99 cortes internos** (jump cuts) detectados por pico de diferença entre quadros: `dados/cortes.json`.
- **18 folhas de contato** com 1 quadro a cada 10 (3 por segundo): `folhas-de-contato/`.
- **Enquadramento de cada trecho entre cortes** (primeiro e último quadro lado a lado): `quadros/enquadramento-por-trecho-1/2.jpg`.
- **Elementos em resolução cheia:** `quadros/elementos-1..3.jpg` e `quadros/cta-final.jpg`. **Transições quadro a quadro:** `quadros/transicoes.jpg`.
- **Narração** com tempo de cada palavra: `dados/transcricao.json`.

---

## 1. A fórmula em uma página
| Item | Como é |
|---|---|
| Base | Um único plano do apresentador (câmera fixa, luz natural, parede verde-oliva, boné e camiseta branca). O vídeo **nunca sai de tela**; tudo entra por cima. |
| Cortes | **99 jump cuts em 173 s**: um a cada 1,75 s em média, e muitos a cada **2,9 s cravados** (87 quadros). Em cerca de metade dos cortes o enquadramento alterna entre **normal** e **fechado (zoom de ~1,2–1,3×)**, um "punch-in". Não há zoom lento contínuo. |
| Ritmo da fala | **3,5 palavras/s**. Respiros todos cortados (só 2 pausas acima de 0,3 s, a maior de 0,34 s). |
| Cobertura gráfica | **~80% do tempo** tem algum elemento na tela. O apresentador fica "limpo" só em trechos curtos de 1–4 s, que servem de respiro visual. |
| Legenda | 1–3 palavras, MAIÚSCULAS, branca, sem serifa extra-negrito com contorno preto. **Uma palavra-chave por legenda vem em laranja** (POSTUROLOGISTAS, CRUZADA, SUPERIOR, DOR, FORTE, NADA…). Tamanho menor que no vídeo 06, a ~72% da altura (no peito). |
| Áudio | Voz na frente, com **trilha de fundo contínua** e grave marcado sob toda a fala (os graves ficam 8–10 dB acima de uma gravação só de voz). Só música na tela final. |
| Final | Tela de chamada de 3,6 s com fundo escuro e brilho laranja: "SE CADASTRA NA MENTORIA ASAP", @ do perfil, print do perfil e seta "link na bio". |

## 2. Paleta (medida nos quadros)
| Uso | Cor |
|---|---|
| Laranja da marca (etiquetas, borda dos cartões, palavra-chave da legenda, setas) | `#FF7D19` |
| Cartão escuro | `#191919` · painel ilustrado `#0F0F19` |
| Borda dos cartões | laranja 2–3 px (vermelho `#EB3737` nos cartões "PROBLEMA") |
| Vermelho (músculo encurtado, ❌, "PROBLEMA", adesivo "CONTROLE") | `#EB3737` |
| Azul (músculo fraco/inibido) | `#2D7DEB` |
| Verde (etiqueta ✅ dos gráficos) | `#19A555` |
| Boneco ilustrado | bege `#EBE1D7`, braço/sombra `#D7CDB9` |
| Marca-texto no print do artigo | amarelo `#FFD77D` (o que o autor diz de bom) · rosa `#FCACAC` (a ressalva) |
| Fundo da tela final | quase preto `#05050F` com brilho radial laranja |

## 3. Os 7 tipos de elemento gráfico
| Código | Elemento | Como é | Onde fica | Exemplos |
|---|---|---|---|---|
| G1 | **Adesivo de título** | 1–2 caixas de texto empilhadas (uma preta com texto branco, outra laranja ou vermelha com texto preto/branco), MAIÚSCULAS extra-negrito, **inclinadas de 2 a 4°**, às vezes com emoji | Topo (gancho) ou no meio da cena | "EU CONCORDO COM / OS POSTUROLOGISTAS 🫱", "SPIN", "HETEROGENEIDADE = INCONSISTÊNCIA", "CONTROLE = NADA", "MODELO CINESIOPATOLÓGICO / NÃO É VERDADEIRO", "MUDA A FOTO. NÃO MUDA A DOR." |
| G2 | **Cartão de informação** | Retângulo escuro arredondado com borda laranja. No canto, etiqueta laranja pequena (QUEM DESCREVEU / A REVISÃO / O QUE É SPIN / REFERÊNCIA). Título branco em negrito e 1–2 linhas cinza | Topo, sobre a cabeça (ou embaixo, no cartão de referência) | "Vladimir Janda · anos 70", "Apresentar o resultado de forma mais favorável…" |
| G2b | **Cartão de problema** | Igual ao G2, mas com borda e etiqueta vermelhas: "PROBLEMA 1…4" | Topo | "O avaliador da foto não era cego" |
| G3 | **Cartão de número** | G2 compacto com número laranja enorme | Topo-esquerda | "28 ensaios clínicos randomizados", "901 pacientes no total" |
| G4 | **Print do artigo** | Cartão branco com o recorte real do título/conclusão do artigo, trechos com marca-texto amarelo ou rosa, e uma etiqueta laranja acima | Topo, cobrindo até a boca | "META-ANÁLISE · 2026", "CONCLUSÃO DOS AUTORES" |
| G4b | **Print de gráfico** | Recorte do forest plot em cartão branco. Etiqueta verde **✅ ÂNGULO DA CABEÇA** ou vermelha **❌ DOR** | Topo | Ombro, cifose, dor, função, ativação muscular |
| G5 | **Painel ilustrado** | Painel escuro grande (~92% da largura, ~60% da altura) com borda laranja. Boneco de perfil chapado (bege), setas e etiquetas laranja, músculos em vermelho/azul. **Monta-se aos poucos, palavra por palavra** | Topo até a altura do peito | "SÍNDROME CRUZADA SUPERIOR", "A CRENÇA", "FOTO DO ANTES E DEPOIS" |
| G6 | **Ícone-selo** | Círculo laranja com emoji (🔍 💪 🧍 ❓) e legenda branca curtinha embaixo | Ao lado da cabeça, à direita | "UM POR UM", "VOLTARAM A FUNCIONAR", "POSTUROLOGIA MODERNA", "COMO E POR QUÊ" |

## 4. Animação e transições (vistas quadro a quadro)
| Código | O quê | Duração |
|---|---|---|
| A1 | **Entrada de cartão/painel:** aparece com fade + leve crescimento (de ~95% para 100%), quase sempre **no mesmo quadro de um jump cut** | 4–6 quadros |
| A2 | **Saída:** fade-out com leve encolhimento, geralmente também num corte | 5 quadros |
| A3 | **Troca de conteúdo no mesmo lugar** (gráfico ✅ → ❌, "antes" → "depois", nova marcação no artigo): o cartão **some rapidamente mostrando o vídeo e volta** com o conteúdo novo | ~8–10 quadros |
| A4 | **Montagem do painel:** cada etiqueta, seta ou músculo novo entra com um "flash" de fusão de 2–3 quadros, **na palavra dita** | 2–3 quadros |
| A5 | **Adesivo (G1):** entra com "pop" (escala + giro leve) e fica parado | 4 quadros |
| A6 | **Punch-in:** salto seco de enquadramento (normal ↔ fechado) no corte, sem animação | 0 |
| A7 | **Final:** o vídeo escurece até o preto (~3 quadros) e a tela de chamada entra em fade, com o texto laranja surgindo | ~8 quadros |
| A8 | **Abertura:** quadro 0 branco (flash) e o adesivo do gancho já presente no quadro 2 | 1–2 quadros |

## 5. Decupagem
| # | Tempo | Elemento na tela (código) | Montagem / o que entra e quando | Narração (resumo) |
|---|---|---|---|---|
| 1 | 0,0–7,0 | **G1** "EU CONCORDO COM / OS POSTUROLOGISTAS" + 🫱 | Flash branco no quadro 0. Adesivo fixo no topo durante todo o gancho. Legenda com destaque laranja em POSTUROLOGISTAS, CRUZADA, SUPERIOR, CORRETIVOS | "Preciso admitir: os posturologistas estavam certos, a síndrome cruzada superior existe e os exercícios corretivos realmente funcionam." |
| 2 | 7,2–11,7 | **G4** "META-ANÁLISE · 2026": título do artigo | Amarelo em "strongly improve posture" e rosa em "but fail to produce consistent clinical or functional benefits" | "Provavelmente é o que se conclui dessa meta-análise, mas vamos ler o estudo…" |
| 3 | 11,7–14,6 | apresentador limpo (fechado) | — | "Antes de mais nada, pra quem não conhece…" |
| 4 | 14,6–24,6 | **G2** "QUEM DESCREVEU · Vladimir Janda · anos 70 · estudava poliomielite e paralisia cerebral" | Entra num corte e fica 10 s, atravessando 4 jump cuts | História de Janda |
| 5 | 26,0–38,4 | **G5** "SÍNDROME CRUZADA SUPERIOR" | Boneco curvado (26,0) → CABEÇA À FRENTE / OMBROS À FRENTE / CIFOSE (27,3) → PEITORAL vermelho (30,7) → TRAPÉZIO SUPERIOR + ELEVADOR DA ESCÁPULA (31,6) → RETRATORES DA ESCÁPULA azul (33,7) → FLEXORES PROFUNDOS DO PESCOÇO azul (35,3) → linhas tracejadas em X (36,7) → rodapé ENCURTADOS/TENSOS e FRACOS/INIBIDOS (37,3) | O modelo de Janda: peitoral e trapézio encurtados, retratores e flexores fracos |
| 6 | 38,6–45,1 | **G5** "A CRENÇA" | Boneco limpo com o X. "ALONGAR O ENCURTADO" (40,0), "FORTALECER O ALONGADO" (41,7), adesivo "= MENOS DOR?" (44,0) | "Alongar quem está encurtado e fortalecer quem está alongado resolveria a dor…" |
| 7 | 45,1–46,7 | limpo | — | "Então a revisão se concentrou em…" |
| 8 | 46,7–50,6 | **G3** "A REVISÃO · 28 ensaios clínicos randomizados" → "901 pacientes no total" (49,6) | Troca de número no mesmo cartão. Sai com fade (A2) | "28 ensaios… 901 pacientes, número bom, né?" |
| 9 | 50,6–53,0 | limpo (aberto) | — | "E de fato os resultados foram positivos…" |
| 10 | 53,0–61,2 | **G4b** em sequência: ✅ ÂNGULO DA CABEÇA (53,0) → ✅ ÂNGULO DO OMBRO (54,1) → ✅ CIFOSE (55,6) → ❌ DOR (57,0) → ❌ FUNÇÃO (58,7) → ❌ ATIVAÇÃO MUSCULAR (59,7) | Cada troca usa A3. O ritmo segue as palavras ("postura", "dor", "função", "ativação") | "…para a postura, avaliada por foto, mas não foi consistente na dor, na função e na ativação muscular." |
| 11 | 62,3–63,7 | **G1** "SPIN" laranja sobre a cabeça | Pop na palavra "spin" | "Na conclusão pareceu ter um spin muito forte…" |
| 12 | 64,3–70,0 | **G2** "O QUE É SPIN · Apresentar o resultado de forma mais favorável do que os dados permitem" | — | Definição de spin |
| 13 | 70,3–84,5 | **G4** "CONCLUSÃO DOS AUTORES": texto da conclusão | Amarelo em "strong, consistent improvements…" (70,7). Troca A3 em 75,6, com rosa em "However… very high heterogeneity" (76,0). Adesivo "HETEROGENEIDADE = INCONSISTÊNCIA" (83,7) | "Eles falam que houve uma melhora forte e consistente, mas logo em seguida: porém, alta heterogeneidade…" |
| 14 | 87,3–89,7 | **G6** 🔍 "UM POR UM" | Ícone à direita da cabeça | "…quando a gente vai olhar todos esses estudos um por um" |
| 15 | 92,9–95,2 | **G2b** "PROBLEMA 1 · O avaliador da foto não era cego" | — | Paciente não podia ser cego; o avaliador podia, mas não foi |
| 16 | 96,3–103,3 | **G5** "FOTO DO ANTES E DEPOIS": dois bonecos ANTES/DEPOIS | 👀 + barra vermelha "O AVALIADOR SABIA QUEM TREINOU" (99,6) | "Quem avaliava a foto… sabia se o indivíduo tinha feito os exercícios" |
| 17 | 103,6–105,1 | **G2b** "PROBLEMA 2 · Na maioria, o controle não fez nada" | — | "E falando sobre intervenção controle…" |
| 18 | 105,3–113,0 | **G4b** ✅ ÂNGULO DA CABEÇA com **caixa vermelha na coluna "Control group"** | Adesivo "CONTROLE = NADA" (111,0) | "…eram comparados com absolutamente nada" |
| 19 | 116,3–122,3 | **G2b** "PROBLEMA 3 · Com controle ativo, a vantagem sumiu" | — | "Os poucos estudos que compararam… o efeito sumiu" |
| 20 | 122,3–124,4 | **G2b** "PROBLEMA 4 · Postura melhorou, mas a ativação muscular não mudou" | — | "E o que eu achei mais gritante…" |
| 21 | 128,0–129,8 | **G6** 💪 "VOLTARAM A FUNCIONAR" | — | "…os músculos fracos e inibidos voltaram a funcionar melhor" |
| 22 | 130,3–136,4 | **G4b** ❌ ATIVAÇÃO MUSCULAR | — | "Só que a eletromiografia… não mostrou superioridade" |
| 23 | 139,3–147,0 | **G5** "FOTO DO ANTES E DEPOIS" com um boneco grande | ANTES curvado (139,3) → A3 → DEPOIS ereto (141,0). QUEIXO PRA DENTRO e PEITO ABERTO (141,7). Adesivo "3 s DE ISOMETRIA" (142,3) → "MUDA A FOTO. NÃO MUDA A DOR." (144,7) | "Concordo que eles conseguem mudar uma foto… mas 3 segundos de isometria não mudam o que o paciente sente" |
| 24 | 150,0–151,5 | **G6** 🧍 "POSTUROLOGIA MODERNA" | — | Conversa com os profissionais |
| 25 | 157,7–159,3 | **G6** ❓ "COMO E POR QUÊ" | — | "…apontar todos os comos e todos os porquês" |
| 26 | 162,6–165,7 | **G1** "MODELO CINESIOPATOLÓGICO / NÃO É VERDADEIRO" (vermelho + preto) | Pop | "Esse modelo cinesiopatológico… não é verdadeiro" |
| 27 | 168,7–173,1 | **G2** "REFERÊNCIA · Khorramroo, Rostami & Bafrouei · BMC Sports Sci Med Rehabil 2026;18:302 · meta-análise de 28 ECRs" | Embaixo, no peito, por cima da legenda | Fechamento: "…alguém mais instruído vai conquistar o teu aluno" |
| 28 | 173,1–176,8 | **Tela de chamada** | Escurece (A7). "SE CADASTRA NA" + adesivo laranja "MENTORIA ASAP" → "@perfil" → print do perfil → seta curva laranja → "link na bio / site" | Só música |

## 6. Estrutura do roteiro (para copiar com outro tema)
1. **Gancho de confissão invertida (0–7 s):** "Preciso admitir: [o lado que eu critico] estava certo." O adesivo repete a frase. Gera curiosidade porque o espectador sabe que vem uma virada.
2. **Prova na tela (7–12 s):** o print do artigo que "parece" confirmar, já com a ressalva marcada em rosa.
3. **Contexto/história (12–26 s):** quem criou a ideia e quando (cartão G2).
4. **O modelo ilustrado (26–45 s):** painel que se monta palavra por palavra e depois "a crença" resumida.
5. **Os números do estudo (45–51 s):** cartão de número.
6. **Resultados ✅ e ❌ (51–61 s):** gráficos reais em sequência rápida, primeiro os que favorecem e depois os que não.
7. **Conceito-chave (62–84 s):** "spin" (adesivo + definição) aplicado à conclusão dos autores, com os marca-textos.
8. **Problemas numerados (85–136 s):** PROBLEMA 1–4, cada um com prova visual.
9. **Volta ao gancho, com ironia (137–147 s):** "Então sim, concordo… eles mudam uma foto." Adesivo-síntese: "MUDA A FOTO. NÃO MUDA A DOR."
10. **Recado ao público profissional (147–173 s)** + cartão de referência.
11. **Tela de chamada (173–177 s).**

## 7. Receita para recriar
1. **Gravação:** um plano só, câmera fixa na altura dos olhos, enquadramento do peito para cima com folga em cima (espaço para os cartões), luz natural lateral, fundo limpo com uma cor forte (aqui, parede verde).
2. **Corte:** remova todos os respiros (pausas ≤ 0,3 s). A cada corte, alterne o enquadramento entre normal e fechado (~1,2–1,3×) em cerca de metade das vezes.
3. **Elementos:** use os 7 tipos (seção 3) em ~80% do tempo, deixando trechos de 1–4 s do apresentador limpo entre eles. Prefira prova real (print do artigo, gráfico) com marca-texto amarelo e rosa.
4. **Sincronia:** todo elemento entra **num corte e na palavra que ele cita**. Os painéis se montam peça por peça na fala.
5. **Legenda:** 1–3 palavras com uma palavra-chave em laranja, a ~72% da altura.
6. **Áudio:** trilha de fundo contínua, baixa e com grave, sob a voz. Só música na tela final.
7. **Fim:** cartão de referência do estudo + tela de chamada com a **sua** marca (o original divulga a mentoria e o perfil do autor; não copie nome, @ nem identidade visual dele).

## Arquivos desta pasta
- `folhas-de-contato/sheet_00..17.jpg`: 3 quadros por segundo, com número do quadro e tempo
- `quadros/elementos-1..3.jpg`: os tipos de elemento em resolução cheia · `quadros/cta-final.jpg` · `quadros/transicoes.jpg`: entrada, saída e troca quadro a quadro · `quadros/enquadramento-por-trecho-*.jpg`
- `dados/transcricao.json`: narração com tempo por palavra · `dados/cortes.json`: os 99 jump cuts · `dados/metricas_por_quadro.csv`
