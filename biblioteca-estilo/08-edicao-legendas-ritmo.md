# 08. Edição, legendas e ritmo

## A. Números medidos

| Vídeo | Duração | Planos visuais (contagem manual) | Duração mediana dos planos (detecção automática) | Câmera parada |
|---|---|---|---|---|
| 01 Astronautas | 61,2 s | ~34 | 2,1 s | 2,2% |
| 02 Árvore | 66,7 s | ~36 | 2,2 s | 1,8% |
| 03 Espinho | 60,2 s | ~38 | 1,3 s | 2,0% |
| 04 Dashcam | 62,2 s | ~30 | 2,7 s | 6,9% |
| 05 Cela rosa | 65,2 s | ~32 | 3,1 s | 2,4% |

A detecção automática junta planos ligados por movimento contínuo ou fusão. A contagem manual (pelas folhas de contato) dá **um plano novo a cada ~1,7–2,2 s**.

## B. Tipos de transição (frequência aproximada)

| Transição | Frequência | Descrição |
|---|---|---|
| **Corte seco** | ~55% | Na palavra-chave da narração |
| **Fusão (crossfade)** | ~20% | 0,3–0,5 s. Marca **passagem de tempo** ("that night", "next morning", "the next week") ou mudança de lugar. Exemplos: 01 · 14 s, 33,3 s; 02 · 16,5 s, 23,5 s; 03 · 10,7 s, 18,3 s; 04 · 10,3 s, 32,3 s; 05 · 3,7 s, 11,3 s, 22 s |
| **Chicote/zoom com motion blur** | ~15% | 3–6 quadros de borrão (os trechos de 0,1 s com diferença > 40 entre quadros) |
| **Através de objeto (match)** | ~10% | Entrar numa tela, cano, furo, janela ou escotilha e sair noutro cenário |

## C. Legendas (padrão exato)

- **Conteúdo:** 1 a 3 palavras por vez (às vezes uma frase curta: "Are you insane?", "Give it a month."), mantendo a pontuação original.
- **Troca:** a cada ~0,25–0,5 s, sincronizada à fala. Sem animação de entrada (aparece e some seco).
- **Fonte:** sem serifa, **pesadíssima e arredondada** (aparência de Poppins/Montserrat ExtraBold–Black).
- **Cor:** branco `#FFFFFF`, **contorno preto** de ~8–10% da altura da letra + sombra leve.
- **Tamanho:** altura das maiúsculas ≈ 3,5–4% da altura do quadro (≈ 45–70 px em 1080×1920).
- **Posição:** centralizada na horizontal, a **~72–76% da altura** (terço inferior, acima da área de UI do Shorts).
- **Caixa:** frase normal (maiúscula só no início de frase e em nomes); números em algarismos ("300 lbs", "20 feet", "15 minutes").
- A legenda nunca é colorida nem destacada; o destaque fica só na imagem.

## D. Estrutura narrativa (modelo dos 5 vídeos)

| Tempo | Bloco | Conteúdo | Exemplo (05 Cela rosa) |
|---|---|---|---|
| 0–3 s | **Gancho** | Ação absurda acontecendo já no 1º quadro + frase intrigante | Guarda pintando a cela de rosa |
| 3–12 s | **O quê/como** | Detalhe do processo, com close do mecanismo | Receita da tinta P-618, mistura |
| 12–25 s | **Teste/regra** | O protagonista aplica a ideia; regras específicas com números | "15 minutos", cronômetro, preso de 300 lb |
| 25–40 s | **Prova surpreendente** | Funciona de forma exagerada; reação de choque dos céticos | Queda de braço perdida em 2 s |
| 40–50 s | **Escala** | Vira fenômeno (mapa, multidão, país inteiro) | Prisões do país todo pintando |
| 50–60 s | **Reviravolta** | Efeito colateral ou limite inesperado | Depois de 15 min, piora |
| 60–65 s | **Fecho** | Frase de efeito + close do protagonista (E02) ou imagem-símbolo; corta sem respirar | Preso tricotando → furioso: "the exact opposite." |

## E. Regras de ritmo
1. **Nada fica na tela mais de ~3 s sem movimento novo** (câmera, pose ou efeito).
2. **Cada substantivo concreto da narração ganha imagem própria** (às vezes um plano de 0,5 s).
3. **Números viram objeto gráfico** (contagem 3-2-1, placar de dias, cronômetro, 5:47 no celular).
4. **Reações de plateia** pontuam a história (operadores, soldados, multidão, guardas).
5. **Final seco:** o vídeo termina na última palavra, sem tela final nem logo. Isso favorece o loop do Shorts.

## F. Nomes no motor (campo `transicao`)

| Transição | `transicao` | Como o motor faz |
|---|---|---|
| Corte seco | `corte` (padrão) | troca no mesmo quadro |
| Fusão | `fusao` | guarda o último quadro e dissolve em 0,42 s (Easy Ease) |
| Chicote | `chicote` | 0,1 s girando + borrão horizontal, corta, 0,13 s assentando |
| Através de objeto | `flash` | clarão curto (0,1 s sobe, 0,28 s desce) |

Meta de uso por vídeo: corte ~55%, fusão ~20% (passagem de tempo), chicote ~15%, através de objeto ~10%.
A legenda mostra blocos de 1 a 3 palavras (até ~13 caracteres), branca com contorno preto, sem animação de entrada.
