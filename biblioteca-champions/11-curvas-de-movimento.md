# 11 · Curvas de movimento no estilo Champions (V01–V17)

**Regra:** todo movimento de personagem e de câmera usa uma das 17 curvas de velocidade. Nada se move em velocidade constante.

- **Imagem do estudo:** `curvas-velocidade-estudo.webp`. É a mesma do `cerebro/`, onde está a leitura completa de cada gráfico: `cerebro/3-movimento/09-curvas-de-movimento.md`.
- **Como ler o gráfico:** cada gráfico é a **velocidade** ao longo do tempo. Onde sobe, acelera; onde desce, freia. A posição é a área acumulada.
- **Código em Python:** `ferramentas/curvas.py`, com os mesmos números do `curvas.js`. Uso: `V('V02', u)` dá a posição de 0 a 1 para o tempo de 0 a 1, e `seg_v('V10', t, a, b)` aplica a curva num trecho. Rode `python3 ferramentas/curvas.py` para conferir os picos e os trechos.

## As 17 curvas em uma linha
| Código | Velocidade | Efeito na tela |
|---|---|---|
| V01 | agulha no meio | quase parado, dispara e para (chicote) |
| V02 | sino estreito no meio | calmo, forte no meio, calmo: o movimento profissional padrão |
| V03 | sobe devagar e despenca no fim | demora a sair e chega rápido (saída de cena) |
| V04 | dispara e freia em cauda longa | chegada e reação (crash zoom) |
| V05 | sino largo com pico em 1/3 | deslocamento longo e macio, deriva lenta |
| V06 | arco simétrico | ida e volta orgânica (ciclos, crossfade) |
| V07 | entrada em S e cauda longa | olhar, close |
| V08 | rampa que corta seco | acelera até o impacto |
| V09 | começa no máximo e cai em arco | rebote, sai embalado |
| V10 | exponencial que cai rápido | troca de pose (pose a pose) |
| V11 | como V10, passa e volta | aparece com pop; ponta do membro que assenta |
| V12 | reta | **só para o mecânico** (roda, rotação contínua) |
| V13 | dois sinos | avança, respira, avança |
| V14 / V15 | 2 ou 3 agulhas | degraus, contagem, gestos marcados |
| V16 | duas agulhas com pausa longa | olhar duplo |
| V17 | agulha e um calombo baixo | chega e assenta (travelling lateral, corpo se largando) |

## Onde usar no Champions
O Champions é animação de recorte **em 2s**: a curva define a posição, e o quadro repete de 2 em 2 (`dois(t)`). A curva continua obrigatória dentro do 2s.

### Personagens
| Ação | Curva | Duração |
|---|---|---|
| Troca de pose de braço (uma pose por frase) | **V10** | 6–8 quadros |
| Antecipação antes do gesto | **V06**, recuo pequeno (cerca de 12%) | 3 quadros antes |
| Antebraço e mão, depois do ombro (sobreposição) | **V11**, atrasado 2 quadros | 8 quadros |
| Personagem aparece (pop) | **V11** | 10 quadros |
| Personagem sai | **V03** | 7 quadros |
| Virar a cabeça ou o olhar | **V07** | 9 quadros |
| Andar de A a B | **V05** (ou **V04** se chegar freando) | o trecho todo |
| Largar o corpo no sofá, acomodar | **V17** | 12–20 quadros |
| Cair, bater, chutar (até o contato) | **V08**, depois **V09** no rebote | 4–6 + 8 quadros |
| Riso, respiração, balanço | **V06** em ciclo | 0,4 a 1,9 s |
| Expressão e boca | **troca seca**, sem curva (03-expressoes, 04-bocas) | — |

### Câmera (CH-C)
| Ação | Curva |
|---|---|
| Deriva lenta nos diálogos (CH-C01/C02) | **V05** |
| Push-in principal, aproximação da abertura | **V02** |
| Crash zoom de reação | **V04** |
| Travelling lateral | **V17** |
| Chicote ou zoom radial: borrão que entra (fim do plano) | **V08** |
| Chicote ou zoom radial: borrão que sai (começo do plano seguinte) | **V09** |
| Tarja (lower third): entra / sai | **V04** / **V03** |

No Champions, a câmera dos diálogos fica parada ou deriva devagar (01-estilo-geral). **Não** se aplica o balanço de mão do `cerebro/`.

## No código do episódio
Em `videos/<projeto>/build/ep.py`, as funções de curva já saem do `curvas.py`:

| Função | Curva |
|---|---|
| `inout` | V05 |
| `pushin` | V02 |
| `lateral` | V17 |
| `eout` | V04 |
| `ein` | V08 |
| `back` | V11 |
| `estalo` | V10 |
| `sai` | V03 |

Projeto novo: copie essas definições. Troca de pose no boneco é sempre `B.mistura(pose_a, pose_b, k)`, com `k` vindo de uma curva, e nunca troca seca de pose.
