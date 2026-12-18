# Movimento e transições

## Curvas (CV-xx) — em `motor/aula.js`, objeto `EZ`

| Código | Nome | Bézier | Uso | Medida na referência |
|---|---|---|---|---|
| CV-01 | `aula` | (0,6; 0; 0,15; 1) | troca de cena, cartões entrando | 0:48: arranca em 0,25 s até ~65 px/quadro e desacelera numa cauda de ~0,4 s |
| CV-02 | `sai` | (0,16; 1; 0,3; 1) | elemento pousando (desfoque → nítido) | títulos e números |
| CV-03 | `entra` | (0,7; 0; 0,84; 0) | elemento indo embora | seta do chat voando |
| CV-04 | `suave` | (0,45; 0; 0,55; 1) | deriva lenta da câmera, contadores | cartões flutuando |
| CV-05 | `mola` | exponencial com rebote | pop de ícone/selo | selos ✓ |

Nada se move em velocidade constante, exceto as partículas do fundo.

## Transições entre cenas (TR-xx) — campo `ent` da cena que entra

| Código | `ent` | Duração | Como é | Na referência |
|---|---|---|---|---|
| TR-01 | `subir` | 0,7 s | a cena velha sobe para fora e a nova sobe de baixo (empurrão vertical) | 0:48 app → YouTube |
| TR-02 | `lado` | 0,7 s | empurrão horizontal | 0:20 notebook → cartão |
| TR-03 | `zoom` | 0,55 s | a velha cresce e desfoca, a nova vem de 86 % e desfoca para nítido | padrão da maioria das trocas |
| TR-04 | `orbe` | 0,6 s | bola de luz branca se expande, a cena nova aparece por trás | 0:09,3 antes de "PROBLEMA" |
| TR-05 | `feixe` | 0,6 s | feixe de luz diagonal atravessa a tela | 4:30, 7:36 |
| TR-06 | `dissolve` | 0,45 s | fusão com leve desfoque | — |
| TR-07 | `corte` | 0 | corte seco (só 2 vezes no vídeo todo) | — |

**Proporção sugerida:** zoom 50 %, subir/lado 30 %, orbe/feixe 10 % (só em virada de bloco), corte quase nunca.

## Entradas de elementos (EL-xx) — helper `anim()`

| `tipo` | Como | Uso |
|---|---|---|
| `sobe` | sobe 70 px com desfoque 14 → 0 | rótulos, legendas, itens de lista |
| `blur` | 112 % → 100 % com desfoque 26 → 0 | números e títulos |
| `pop` | 55 % → 100 % com rebote | ícones, selos |
| `baixo` | sobe 900 px (CV-01) | cartões |
| `direita` / `esquerda` | entra de lado (CV-01) | número que chega empurrando o resto |
| `zoom` | 70 % → 100 % | janelas, caixa de chat |

Escalonamento: 0,08–0,14 s entre irmãos. Texto gigante entra **letra a letra** (0,028–0,035 s por letra).

## Vida contínua (o que tira o "slide parado")
- Câmera de cada cena: empurrão leve e deriva lateral durante toda a cena (`deriva`, padrão 0,1).
- Elementos pousados flutuam (±10 px, ±0,5°).
- Fundo: degradê e feixe derivando; partículas de luz subindo.
- Algo novo a cada **~1,9 s** (um item, um número, uma lupa, um selo). Cena de 4 s precisa de pelo menos 1 acontecimento interno.

## Sincronia com a fala
- O elemento entra **0,3–0,5 s antes** da palavra que ele ilustra.
- Troca de cena no começo da frase, não no meio da palavra.
- Digitação do chat: ~42 caracteres/s; código: 60–90 caracteres/s.
