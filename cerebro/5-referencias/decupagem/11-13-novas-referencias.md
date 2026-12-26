# Referências 11–13: fundo mais realista e câmera que corta no movimento

Três vídeos novos enviados pelo usuário em 26/12/2026, junto com 06, 09 e 10. Esses três são idênticos byte a byte aos que já estavam na biblioteca, por isso não foram duplicados. O pedido foi estudar quadro a quadro o fundo (iluminação, brilho, cor, contraste), o contorno, a câmera e os ângulos. O objetivo é deixar os nossos vídeos com o mesmo realismo atrás e o personagem 2D na frente.

- **Folhas de contato** (2 quadros/s): `folhas-de-contato/<pasta>/`.
- **Quadros-chave** (1 a cada 2 s): `quadros-chave/<pasta>/`.
- **Dados de todos os quadros** (brilho, saturação, diferença, histograma, deslocamento x/y, zoom e giro da câmera): `dados/<pasta>_metricas_por_quadro.csv` e `dados/<pasta>_trechos.json`.

| # | Pasta | Assunto | Duração | Quadros |
|---|---|---|---|---|
| 11 | `11-arvore-de-mentira` | a árvore falsa de observação da 1ª Guerra: terra de ninguém, trincheiras, bunker, tempestade, pôr do sol | 66,8 s | 2.000 |
| 12 | `12-camara-de-mergulho` | a câmara de mergulho de saturação: convés de navio, câmara cheia de objetos, sino no fundo do mar, dentro do sangue | 63,6 s | 1.904 |
| 13 | `13-balas-de-canhao` | as balas de canhão dos piratas: convés, ilhas de pedra em arco, forno de balas em brasa, pôr do sol roxo, explosões | 63,6 s | 1.905 |

## Medidas

Medido nos quadros-chave. O contraste é o desvio-padrão da luminância. "Quente−frio" é o vermelho médio menos o azul médio.

| Vídeo | Brilho | Saturação | Contraste | Quente−frio | Cortes/min | Duração média do plano |
|---|---|---|---|---|---|---|
| 11 | 0,48 | 0,38 | **0,26** | +0,063 | 27,9 | 1,80 s |
| 12 | 0,47 | **0,50** | 0,20 | 0,000 | 28,4 | 1,79 s |
| 13 | 0,48 | 0,48 | 0,18 | **+0,081** | 30,2 | 1,64 s |
| *nossos (Togo, trégua)* | *0,49–0,55* | *0,33–0,37* | — | — | *31–34* | *1,75–1,94 s* |

**Conclusão:** o brilho deles é parecido com o nosso, ou um pouco menor. A diferença está em três pontos:
1. **Mais cor no fundo** (saturação 0,38–0,50).
2. **Mais contraste entre luz e sombra** (0,26 no 11).
3. **Fundo puxado para o quente:** sol e terra laranja, com sombras azuladas.

## Fundo: o que faz parecer "real"

1. **Céu pintado de nuvens grandes.**
   - As nuvens cobrem metade do céu, com borda definida.
   - O topo é branco-quente e a base, cinza-azulada.
   - No 11 elas parecem pinceladas e ocupam o quadro inteiro na lente aberta (0–6 s).
   - Na tempestade o céu fica azul-ardósia, com nuvens pesadas (12–20 s).
   - No pôr do sol a faixa do horizonte fica laranja e o alto, roxo (13 · 30–48 s).
2. **Sol baixo, quente e com sombras longas.**
   - Quase todo exterior é de fim de tarde.
   - As sombras dos personagens e dos objetos cruzam o chão em diagonal.
   - O lado escuro dos objetos é azulado (11 · 50–60 s; 13 · 40–48 s).
3. **Chão com relevo e material de verdade.**
   - Lama com poças que refletem o céu, e marcas, sulcos e pedras (11 · 0–10 s).
   - Tábuas de convés com veio e junta (12, 13), azulejo, metal com reflexo.
   - O chão **nunca** é uma placa lisa de uma cor só.
4. **Muitos objetos com material.**
   - Madeira com veio entalhado e metal com reflexo (o tronco falso no 11 · 25–30 s).
   - Painéis, canos, parafusos e luminárias (12).
   - Barris, cordas, canhões e caixotes (13).
   - O cenário é cheio até o fundo do quadro.
5. **Profundidade de ar.**
   - O fundo distante fica mais claro e puxado para a cor do céu (névoa).
   - Montanhas e ilhas em camadas: as rochas em arco no 13 e a fumaça das fábricas ao longe no 11.
6. **Luz prática quente em interiores:** lâmpada nua no bunker (11 · 32 s), luminárias na câmara (12) e o forno em brasa (13 · 18–22 s), com brilho em volta.
7. **Debaixo d'água:** raios de luz vindos de cima, partículas e peixes, e o azul escurecendo com a profundidade (12 · 20–30 s).
8. **Estilo do fundo.**
   - 11 e 12 são mais realistas: luz de motor de jogo, reflexos, texturas.
   - O 13 é "cartoon 3D": texturas pintadas à mão, formas arredondadas, cores puras.
   - Nos três, o fundo tem **luz e volume de verdade**, e o personagem continua chapado.

## Personagem sobre o fundo realista

- **Mesmo molde de sempre:** cabeça branca redonda, corpo de feijão, membros de palito.
- **Contorno:** marrom quase preto (#231819), fino (cerca de 3% da cabeça) e do mesmo peso em tudo.
- **Tingido pela luz da cena:**
  - fica rosado e alaranjado no pôr do sol (13 · 40 s);
  - azulado na tempestade (11 · 15 s);
  - amarelado sob a lâmpada (11 · 32 s).
- **Chapéus, capacetes e objetos de mão têm um pouco mais de volume** (degradê e brilho) que o corpo. Exemplo: o capacete do 11 · 15 s.
- **O personagem projeta sombra real** no chão 3D, alongada pelo sol baixo.

## Câmera e ângulos

- **Lente muito aberta (80–100°).**
  - A câmera fica a menos de 1 m do chão ou do personagem.
  - O horizonte curva e as bordas esticam (11 · 0–6 s; 12 · 17–19 s, dentro do tubo).
  - É o ângulo mais marcante dos três vídeos.
- **Contra-plongée com céu atrás:** personagem visto de baixo, com as nuvens enchendo o fundo (11 · 50–60 s).
- **Holandesa leve (5–15°)** nos momentos de ação (11 · 1–4 s; 13 · 8–10 s).
- **Drone que mergulha ou passa:** navio no mar (12 · 33 s) e a ilha (13 · 13 s).
- **Corte em seção:** o tubo da câmara e o sino vistos em corte (12 · 6–10 s, 24–28 s).
- **Primeiro plano desfocado e close extremo de objeto:** o olho no binóculo (11 · 53 s) e a lata de bebida (12 · 33 s).

### Curvas de velocidade medidas nos originais (06–13, 196 planos)

**Método:**
1. Somar o deslocamento da câmera quadro a quadro (pontos ORB: x, y, zoom e giro).
2. Normalizar a posição acumulada do plano de 0 a 1.
3. Comparar com a posição de cada curva V01–V17 (`7-motor/ferramentas/curvas.js`).

Detalhes e a tabela de uso estão em `3-movimento/09-curvas-de-movimento.md`, seção "Curvas medidas nos originais".

| Família | Curvas | Planos | % |
|---|---|---|---|
| **Corte no movimento:** o plano começa ou termina com a câmera embalada | V08, V12, V09, V10, V03, V11, V04 | 146 | **74%** |
| Movimento completo, sai e chega parado | V06, V02, V05, V07, V13 | 33 | 17% |
| Parado, só com balanço de mão | — | 8 | 4% |
| Outros (degraus, olhar duplo) | V14, V15, V16, V17, V01 | 6 | 3% |

**Nos nossos vídeos (Togo e trégua, mesmo método)**, a família "movimento completo" domina: V05, V07, V04, V02 e V03 em 35 de 57 planos. Por isso o nosso ritmo parece mais calmo que o dos originais, mesmo com mais cortes por minuto.

## O que muda nos nossos vídeos

Regras em `1-estilo/07-paleta-luz-texturas.md` (seção G), `3-movimento/04-movimentos.md` (C26–C28) e `3-movimento/09-curvas-de-movimento.md`. O código está em `7-motor/fundo-realista.js` e `7-motor/realce.js`.

1. Céu pintado de nuvens grandes, de borda definida.
2. Sol baixo e quente, com menos luz ambiente, para as sombras ficarem fundas e azuladas.
3. Chão com relevo, mais poças ou reflexos.
4. Montanhas, ilhas ou prédios em camadas na névoa.
5. Mais cor e mais contraste quente/frio, só no fundo.
6. Lente aberta e baixa em 1 de cada 3 planos.
7. **Corte no movimento** em cerca de 70% dos planos.
