# 04. Movimentos dos personagens e da câmera

Dados por quadro: `../5-referencias/dados/metricas_por_quadro.csv`. Colunas `tx` e `ty` = deslocamento global da imagem em relação ao quadro anterior (px de 1280); `diff` = quanto a imagem mudou. Por plano: `planos.json` (`pan_x`, `pan_y`, `mov_medio`).

## A. Como a animação se move (técnica)

- **Animação digital de recorte (rig vetorial), com interpolação a cada quadro.** Entre as poses, o movimento é suave, a 30 qps, sem a "escadinha" da animação em 2 quadros. Os dados mostram `diff` > 0 em quase todos os quadros durante um gesto.
- **Pose a pose com pausas longas.** Depois de cada gesto, o personagem **para** e segura a pose (`diff` ≈ 0,0–0,1 por 10 a 30 quadros). Só a boca e um piscar continuam. Exemplo medido aos 576 s: gesto de 6 quadros, pausa de 15, novo gesto de 10, pausa de 15.
- **Partes que se movem:** cabeça (inclina, vira 3/4), braços (gesto), boca (troca de forma com a fala), olhos (piscar), sobrancelhas. O tronco e as pernas ficam quase sempre parados nos planos de diálogo.
- **Ações rápidas** (queda, salto, golpe) usam **smear**: o desenho se estica com borrão, e há linhas de velocidade e 1–2 quadros extremos.
- **Deslocamento pelo cenário:** caminhadas curtas em PG (chegada no cais) ou entrada e saída lateral de quadro. Em PP, o personagem quase nunca anda.

## B. Movimentos de personagem (códigos MI)

| Código | Nome | Como é | Onde ver |
|---|---|---|---|
| **MI01** | Entrar em quadro | Entra pela lateral ou por baixo, já em pose, e para com uma leve acomodação | P008 (APR), P079, P213 |
| **MI02** | Chegada com mala | Caminhada em PG pelo cais, mala na mão, para diante do APR | P101, P111, P156, P204 |
| **MI03** | Gesto de apresentador | Mão na cintura + dedo erguido, mão aberta "explicando" ou polegares para si | P004, P090–P092, P363 |
| **MI04** | Braços abertos | Abre os braços: "bem-vindos" ou "ta-dá" | P001–P002, P231 |
| **MI05** | Abraço e agarrão | Pula no pescoço ou levanta o outro no colo, espremendo | P095, P250–P251 |
| **MI06** | Queda / impacto | Cai sobre objeto ou na água, com splash ou malas voando. A pose de impacto segura | P143, P282, P307 |
| **MI07** | Salto com smear | Pulo longo com o corpo esticado e borrão, aterrissagem errada | P128, P280–P281 |
| **MI08** | Giro com objeto (gag repetida) | Vira com prancha ou mala longa e acerta quem está atrás, 2× | P185–P194 |
| **MI09** | Pulo de susto | Sobe na cama ou no colo de alguém, encolhe as pernas | P408, P414, P416 |
| **MI10** | Fala parada | Corpo fixo; troca boca, sobrancelha e 1 gesto por frase | todos os PP de diálogo |
| **MI11** | De costas para a câmera | Personagem de costas em primeiro plano, apontando para o fundo | P385, P470 |
| **MI12** | Arremesso / golpe | Machado erguido e golpe fora de quadro; cutelo voando e cravando | P418–P422, P465 |
| **MI13** | Desmaio | Amolece e cai de lado nos braços de alguém | P272 |
| **MI14** | Comemoração | Punhos erguidos, pulinhos | P247, P264–P270 |
| **MI15** | Espiar | Cabeças empilhadas no vão da porta | P407 |
| **MI16** | Interação de intimidação | Aperta bochecha, punho na cara, encara de perto | P200, P131 |
| **MI17** | Exibição | Pose de "fisiculturista" ou de modelo, mão no cabelo | P112, P195 |

## C. Câmera (códigos CI)

Medida: dos **385 planos reais**, **≈ 53% são estáticos**: deslocamento total menor que 20 px. **86 planos** têm pan ou tilt de mais de 120 px. A câmera é 2D: move o desenho (pan, tilt, zoom), com camadas em parallax nos movimentos grandes.

| Código | Nome | Como é | Onde ver |
|---|---|---|---|
| **CI01** | Plano fixo | Câmera parada, a cena acontece dentro do quadro. Padrão dos diálogos | maioria |
| **CI02** | Pan pela fila | Travelling lateral lento por uma fila de personagens (cenário largo) | P136, P264–P270, P289–P297 |
| **CI03** | Tilt-up de apresentação | Começa nos pés (sapato, botas) e sobe até o rosto. É assim que entra um personagem "especial" | P115, P117, P238 |
| **CI04** | Zoom-out de revelação | Do personagem no cais até a ilha inteira | P032–P034 |
| **CI05** | Whip pan | Giro rápido com borrão horizontal ou diagonal; serve de corte de gag ("enquanto isso...") | P220–P222, P331, P472 |
| **CI06** | Voo de câmera | Movimento rápido pelo cenário (troncos, pinheiros, lago) com borrão e parallax | abertura P042–P054 |
| **CI07** | Contra-plongée com céu | Câmera baixa, personagem contra o céu azul: chegada heroica, foto | P110, P125, P244, P298 |
| **CI08** | Plongée / holandês | Câmera alta ou inclinada: caos, perigo (barata, machado) | P408, P418 |
| **CI09** | Sobre o ombro / de costas | Nuca ou ombro em primeiro plano, interlocutor ao fundo | P109, P132, P470 |
| **CI10** | Close extremo | Olho ou boca enchendo a tela: ameaça, ênfase | P121, P438 |
| **CI11** | Moldura em primeiro plano | Pernas, porta ou bandeira enquadrando a cena | P382, P407, P344 |
| **CI12** | Câmera escondida | Fixa, frontal, PM, personagem sentado (confessionário) | P365–P378 |
| **CI13** | Trio de reação | 2–4 rostos em PP, lado a lado, reagindo juntos | P164–P167, P326–P330 |
| **CI14** | Tilt por objeto alto | Sobe por tronco ou totem até revelar algo | P016–P020, P028–P029 |
| **CI15** | Push-in leve | Aproximação lenta durante a fala do apresentador | P000, P320 |
| **CI16** | Plano e contraplano | Alterna PP de dois personagens (flerte, discussão) | P423–P428 |

### Velocidade dos movimentos de câmera
- **Pans de acompanhamento** (fila, chegada do iate): começam e terminam suavizados (ease in/out). No meio, velocidade aproximadamente constante.
- **Whip pans**: aceleração quase instantânea, 3–6 quadros de borrão, parada seca no destino.
- **Tilt-ups de apresentação**: ≈ 2–4 s, ease out ao chegar no rosto.
- Não há balanço de câmera na mão. Parada é parada.

## D. Enquadramentos (escala dos planos)

O episódio alterna sem parar:
- **PG do cais** com o apresentador e quem chega (corpo inteiro, cenário legível);
- **PM** de 1–3 personagens (cintura para cima), para o diálogo;
- **PP**: um rosto com ombros, para a piada e a reação;
- **Fila**: 5–8 personagens em PM, lado a lado, para a reação coletiva.

Os PPP (close extremo) são raros e servem de ênfase.
