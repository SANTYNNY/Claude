# 12 · Som: trilha, efeitos e mixagem (CH-SOM)

Análise do áudio dos 5 episódios de referência, com 25 min de som ao todo.

**Como foi medido:**
- **Detector de sons:** PANNs Cnn14, com 527 classes AudioSet e uma leitura a cada 10 ms.
- **Fala:** tempos das palavras da transcrição.
- **Cortes:** os cortes de `dados/*_planos.json`.
- **Música:** volume, andamento (BPM) e tom de cada trecho.
- **Arquivos:**
  - os dados de cada vídeo estão em `dados/som/<vídeo>.json`;
  - a linha do tempo (fala, trilha, efeitos e cortes) está em `dados/som/<vídeo>_linha.png`;
  - o script é `ferramentas/analisar_som.py`.

> **Uso:** a trilha e os efeitos dos vídeos de referência têm dono. Aqui guardamos **como** eles são usados: tipo, instrumento, andamento, lugar no roteiro e volume. Os sons que entram nos nossos vídeos são **nossos**, gerados com `ferramentas/kit_som.py` (pasta `som/`) a partir desta análise. Nunca recortamos áudio dos episódios para usar.

## A. Números gerais

| Vídeo | Tem fala | Tem trilha | Fala e trilha juntas | Silêncio | Trechos de trilha | Efeitos detectados |
|---|---|---|---|---|---|---|
| 01 festa | 59% | 67% | 31% | 4% | 19 | 12 |
| 02 paintball | 66% | 64% | 38% | 5% | 15 | 5 |
| 03 bolos | 65% | 77% | 47% | 3% | 18 | 12 |
| 04 fliperama | 51% | 78% | 37% | 2% | 17 | 21 |
| 05 especial | 58% | 58% | 27% | 13% | 25 | 20 |

**O que isso mostra:**
1. **A trilha toca quase o tempo todo** (58–78%), inclusive por baixo da fala. Quase nunca há silêncio (2–5%). O especial é a exceção, com 13%: são as pausas de piada.
2. **Os efeitos são poucos e pontuais.** São 5 a 21 por episódio, cerca de 1 a cada 15–40 s. Cada efeito "conta" uma piada ou uma ação. Não há efeito em todo gesto.
3. **A trilha anda junto com a edição.** Dos 94 trechos de música:
   - 57% começam a menos de 0,7 s de um corte e 46% terminam a menos de 0,7 s de um corte;
   - a música troca junto com a cena.

## B. Mixagem (volumes)

- **Fala:** RMS mediano de cerca de −22 dBFS. É sempre o elemento mais alto.
- **Trilha sozinha (sem fala):** −20 a −28 dBFS. Ela sobe nas pausas, na abertura e nos créditos (−16 a −19 dBFS).
- **Trilha por baixo da fala:** fica cerca de 8–10 dB abaixo da voz ("ducking"). O trecho com fala soa ~5 dB mais alto que o trecho só de música, porque a voz domina a soma.
- **Efeitos:** no nível da fala ou até 3 dB acima por um instante (vidro quebrando, cavalo, derrapagem).

**Regra para os nossos vídeos (CH-SOM-MIX):**

| Elemento | Nível |
|---|---|
| Voz | −22 dBFS RMS |
| Trilha sob a voz | −31 dBFS |
| Trilha sem fala | −25 dBFS |
| Abertura e créditos | −18 dBFS |
| Efeito | −22 a −19 dBFS |
| Pico final | −1 dBFS |

A trilha sobe e desce com rampa de 0,25–0,4 s (curva V05), nunca de golpe.

## C. Os tipos de trilha (CH-SOM-M01–M09)

| Código | Tipo | Como soa (instrumentos detectados) | BPM e tom medidos | Onde aparece | Duração típica |
|---|---|---|---|---|---|
| CH-SOM-M01 | **Tema de abertura/créditos** | pop/hip hop cantado, bateria eletrônica, baixo forte, clima de festa | **91 BPM, Si maior**, igual em todos os episódios | 0:10–0:37 (abertura) e os últimos 28–66 s (créditos) | 17–66 s |
| CH-SOM-M02 | **Batida de abertura fria** | bateria eletrônica e "dubstep" curto, sem melodia | 91 BPM, Mi menor | 0–8 s, sob a fala do narrador | 1–8 s |
| CH-SOM-M03 | **Cama cômica leve** | marimba, xilofone, glockenspiel, pizzicato de cordas ("música infantil") | 107–156 BPM, tons menores brincalhões | diálogos de bastidor, situação constrangedora | 2–24 s |
| CH-SOM-M04 | **Groove hip hop / reggae** | batida hip hop, baixo, guitarra, voz ao fundo | 85–117 BPM | cenas de turma, chegada, festa, "a gente é foda" | 5–41 s |
| CH-SOM-M05 | **Drama falso (piano/cordas)** | piano, violino, violoncelo, orquestra suave ("sad/tender") | 71–104 BPM, menor | momento "emocionante" que vira piada, confissão triste | 1,5–19 s |
| CH-SOM-M06 | **Orquestra de ação/épico** | orquestra, percussão, metais | 134–139 BPM | competição, desafio, entrada triunfal | 2–6 s |
| CH-SOM-M07 | **Rock de ação** | guitarra elétrica, baixo, bateria ("angry/exciting") | 89 BPM | perseguição, briga, clímax | 30 s |
| CH-SOM-M08 | **Eletrônica/disco de festa** | sintetizador, disco, techno | 129–156 BPM | balada, fliperama, comemoração | 7–37 s |
| CH-SOM-M09 | **Ferrão (sting)** | 1 acorde ou glissando curto: metais tristes ("wah-wah"), pizzicato, sino | — | fecha uma piada; corte seco para silêncio | 1–3 s |

**Padrões de uso:**
- **Troca de trilha = troca de cena.** Cada cena nova traz outro tipo de música ou outra parte da mesma música.
- **Trechos curtos (36% têm menos de 3 s)** servem de pontuação: um sting de 1–2 s depois da piada e, em seguida, silêncio ou música nova.
- **A piada boa ganha silêncio:** a música corta seco no corte, a fala da piada fica "no seco" e só depois entra o sting ou a música seguinte. É o caso do especial, com 13% de silêncio.
- **Mesma paleta de BPM:** 91 (tema), 107–125 (cama), 134–156 (agito).
- **Humor detectado** na maioria dos trechos: *tender* (leve), *funny* e *exciting*. *Sad* só nos trechos de drama falso.

## D. Efeitos sonoros (CH-SOM-FX01–FX14)

Os efeitos encontrados nos 5 episódios (tempo em `dados/som/*.json`):

| Código | Efeito | Exemplos medidos (vídeo, tempo) | Quando usar |
|---|---|---|---|
| CH-SOM-FX01 | **Vidro quebrando / taças** | 01, 64,8 s e 67,5 s (taça cai e quebra, logo depois do corte) | acidente, constrangimento |
| CH-SOM-FX02 | **Talheres, pratos** | 01, 78,0 s | jantar, mesa, cozinha |
| CH-SOM-FX03 | **Bip de censura** | 03, 281,8 s, 288,8 s e 291,0 s (por cima da fala) | palavrão ou nome proibido, como piada |
| CH-SOM-FX04 | **Telefone tocando** | 04, 48,8 s | chamada, notícia, interrupção |
| CH-SOM-FX05 | **Passarinhos** | 04, 53,2 s | amanhecer, "tudo calmo", silêncio constrangedor |
| CH-SOM-FX06 | **Derrapagem de carro** | 04, 125,2 s (junto com o corte) | freada, chegada brusca, "parou tudo" |
| CH-SOM-FX07 | **Cavalo relinchando** | 05, 66,2 s | piada visual de entrada, exagero |
| CH-SOM-FX08 | **Tiros / rajada (paintball)** | 03, 61,2 s e 02 | ação, susto |
| CH-SOM-FX09 | **Pancada surda (thunk)** | 01, 155 s; 05, 154,2 s e 169,5 s (no corte) | queda, porta, objeto batendo, fim de piada |
| CH-SOM-FX10 | **Risadinha / gemido** | 02, 180 s; 05, 128,5 s; 03 e 04 "groan" | reação, vergonha |
| CH-SOM-FX11 | **Corte/faca** | 04, 57,5 s; 02, 197,8 s | cozinha, ou "golpe" figurado |
| CH-SOM-FX12 | **Plop / pop** | 04, 400 s | aparecer, sumir, final |
| CH-SOM-FX13 | **Líquido / água** | 05, 315,5 s | servir bebida, barco, banho |
| CH-SOM-FX14 | **Chicote ("whip") e golpe de ar na transição** | 05, 235,5 s; e o pico de energia em 41–60% dos cortes | troca de cena com chicote de câmera (CH-T) |

**Padrões de uso:**
- **O efeito cai no corte ou logo depois dele** (menos de 0,4 s na maioria): o corte mostra a consequência e o som confirma.
- **Os efeitos raramente ficam por cima da fala.** Quando ficam, são de propósito (bip de censura).
- **Muitos cortes ganham "golpe" sonoro:**
  - 41–60% dos cortes têm um pico de energia (fluxo espectral acima de 3 desvios);
  - esse pico é uma batida da música, um chicote ou o próprio efeito.
- Um efeito por piada. Não se empilham efeitos.

## E. Receita de som para um episódio nosso

1. **Abertura (0–12 s):** batida M02 sob o narrador, entrada do tema M01 (91 BPM) no sobrevoo. O logo vem com sting M09.
2. **Cada cena:** escolha um tipo de trilha pela emoção da cena:

   | Emoção da cena | Trilha |
   |---|---|
   | Bastidor | M03 |
   | Turma | M04 |
   | Drama falso | M05 |
   | Ação | M06 ou M07 |
   | Festa | M08 |

   A trilha começa no corte de entrada e para no corte de saída.
3. **A trilha fica por baixo da voz** (CH-SOM-MIX) e sobe nas pausas.
4. **Piada principal da cena:** a música corta no corte, a fala fica no seco e entra um sting M09 ou um efeito FX.
5. **Efeitos:** 1 a cada 15–40 s, sempre ligados a uma ação ou piada, no corte ou até 0,4 s depois dele.
6. **Transições com chicote de câmera** ganham um golpe de ar (FX14).
7. **Créditos:** tema M01 alto (−18 dBFS) até o fim.

## F. Kit de sons próprio (`som/`)

`python3 ferramentas/kit_som.py` gera, com síntese própria (sem nenhuma amostra dos episódios):
- os efeitos `som/fx/CH-SOM-FXnn_*.wav`;
- as trilhas em loop `som/trilha/CH-SOM-Mnn_*.wav`, que seguem o BPM, o tom e os instrumentos da tabela C.

Para usar num vídeo:
- leia o arquivo;
- ajuste o nível pela tabela B;
- posicione o som no corte certo.
