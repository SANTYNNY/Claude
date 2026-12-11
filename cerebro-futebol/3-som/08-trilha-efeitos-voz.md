# 08 · Trilha sonora, efeitos sonoros e voz (SOM / SFX / VOZ)

Medido em todo o áudio de cada vídeo (`ferramentas/audio.py`, `trilha.py`, `audio_x_cortes.py`; dados em `5-referencias/dados/*_audio.json` e `*_trilha_trechos.json`).

**Limite importante:** a análise mede volume, ritmo, tom e eventos, mas **não identifica o nome das músicas**. Para escolher trilha, use as características abaixo (andamento, tom, energia) e uma biblioteca livre de direitos (YouTube Audio Library, Epidemic, Artlist etc.).

## Medidas gerais

| Vídeo | Loudness (LUFS) | Variação (LRA) | Andamento estimado | Ataques/s | Parte harmônica | Brilho médio (centróide) | Palavras/min |
|---|---|---|---|---|---|---|---|
| E1 documentário | **−7,7 (muito alto)** | 7,0 | 125 BPM | 6,1 | 0,36 | 1778 Hz | 155 |
| E2 tática | −12,3 | 3,2 | 125 BPM | 6,6 | 0,38 | 1586 Hz | 141 |
| E3 lances | −13,7 | 2,1 | 104 BPM | 6,5 | 0,36 | 1738 Hz | 167 |
| L2 longo | −14,0 | 2,2 | 144 BPM | 5,4 | 0,43 | 1400 Hz | 207 |
| L1 longo | −19,9 (baixo) | 6,0 | 125 BPM | 5,8 | 0,42 | 1517 Hz | 212 |

Leitura:
- **Parte percussiva maior que a harmônica (~60/40)** em todos: trilha com batida marcada, pouca melodia.
- **Variação baixa (2–3 LU)** nos vídeos E2, E3 e L2: volume quase constante, a voz sempre na frente.
- Para o YouTube, mire em **−14 LUFS** (L2 e E3 estão aí). E1 está saturado (−7,7) e L1 baixo demais (−19,9).

## Trilha (SOM)

| Código | Nome | Características medidas | Onde |
|---|---|---|---|
| `SOM-01` | Cama contínua sob a voz | Música do começo ao fim, **6–7 dB abaixo da voz** (pausas da fala ficam em −13 a −15 dB contra −7,5 dB na fala). Praticamente sem silêncio: 0 silêncios de mais de 0,3 s em E1–E3, 2 em cada longo | Todos |
| `SOM-02` | Troca de faixa a cada 20–35 s | Trechos de trilha com mediana de **22 s (E1), 37 s (E2), 16 s (E3), 20 s (L2), 22 s (L1)**. A troca acompanha mudança de assunto/capítulo | Todos |
| `SOM-03` | Tom menor (tensão) | L2: 21 de 21 trechos em tom menor; L1: 26 de 32; E1: 6 de 9 | Narrativa dramática, queda, mistério |
| `SOM-04` | Tom maior (alegria/epicidade) | E3: 2 de 3; L1 abre em Lá maior | Gol, festa, abertura empolgante |
| `SOM-05` | Andamento médio-rápido | Maioria entre **108 e 144 BPM** (L1: 117 e 129 dominam; L2: 144 é o mais comum) | Cortes caem na batida |
| `SOM-06` | Trilha cinematográfica/épica | Faixas com mais parte harmônica (cordas, pads), andamento lento (86–99 BPM) | Momentos de reflexão, veredito, final |
| `SOM-07` | Batida tipo trap/hip-hop escura | Grave forte, caixa marcada, 129–144 BPM, tom menor | Ascensão, lances, ritmo de lista |

Estilo provável (pelo som medido + folhas): mistura de **trap/hip-hop instrumental escuro** nos trechos de ritmo e **trilha épica/cinematográfica** nos momentos dramáticos; nos longos, faixas tipo "lo-fi/beat" mais leves sob o apresentador.

### Como a trilha acompanha o roteiro
- **Gancho:** faixa com energia alta já no primeiro segundo (L1 0:00–1:20 em Lá maior 129 BPM; L2 começa com batida).
- **Entrada do apresentador/inscrição:** troca de faixa ou queda de energia.
- **Cada capítulo/grupo:** faixa nova (é o que dá a sensação de "nova parte").
- **Patrocínio:** faixa própria, mais neutra.
- **Veredito/final:** faixa mais lenta e harmônica.

## Efeitos sonoros (SFX)

| Código | Nome | Medida | Quando |
|---|---|---|---|
| `SFX-01` | Whoosh (ar passando) | Ruído largo de 0,2–0,5 s. Cortes com whoosh: E1 21/67, E2 15/27, E3 14/40, L2 153/422, L1 175/1124 | Transições, entrada de texto, zoom rápido. **Volume baixo** (preferência do usuário: whoosh discreto) |
| `SFX-02` | Impacto grave (boom/soco) | Salto de energia grave >12 dB. L2: 86 cortes com impacto; L1: 110; E1: 47 eventos | Palavra-chave gigante, revelação, capítulo, placar |
| `SFX-03` | Riser (subida) | Ruído/tom que sobe antes da revelação, 1–2 s | Antes de "mas…", antes do gol, antes do capítulo |
| `SFX-04` | Flash/estalo | Clique/estalo curto junto do flash branco | `TR-02` |
| `SFX-05` | Glitch digital | Chiado picotado de 0,1–0,3 s | `TR-04` |
| `SFX-06` | Clique de mouse | Clique no botão de inscrição | `CENA-02` |
| `SFX-07` | Som de notificação/mensagem | Ping de celular | `CENA-04` (DMs) |
| `SFX-08` | Torcida / narração original | Grito da torcida e som do estádio do lance por baixo da trilha | Gol e reação (E3, L1, L2) |
| `SFX-09` | Caixa registradora / moedas | Som de dinheiro | Valor de contratação, patrocínio |

Observação: o detector de whoosh também dispara em pratos e ruídos da própria trilha, por isso as contagens totais de eventos (E1 234, L2 515) são maiores que o número real de whooshes. A contagem **por corte** é a mais confiável.

## Voz (VOZ)

| Código | Nome | Como é | Onde |
|---|---|---|---|
| `VOZ-01` | Narração de documentário | Voz grave e firme, ritmo constante (~140–170 palavras/min), frases curtas, pausas dramáticas antes da revelação ("Mas será mesmo?") | E1, E2, E3 |
| `VOZ-02` | Apresentador conversando | Rápido (~210 palavras/min), informal, primeira pessoa, gírias ("Valeu. Fui. Tchau.", "prepara o café"), humor, deixa erros e risadas | L1, L2 |
| `VOZ-03` | Leitura de número | Diminui a velocidade e marca cada número ("vinte e dois gols") | L2 capítulo 2, L1 estatísticas |
| `VOZ-04` | Pergunta ao público | Tom sobe no fim, pausa curta depois | Ganchos e finais |
| `VOZ-05` | Citação dramatizada | Lê a frase de outra pessoa como se fosse ela | E1 0:00, 2:38 |

Tratamento da voz (pelo som medido): voz comprimida e na frente, brilho médio de 1,4–1,8 kHz, sem reverb aparente, ruído de fundo limpo.

## Mixagem recomendada para o canal (a partir das medidas)
- Voz: pico de −6 a −3 dB, loudness final do vídeo **−14 LUFS**.
- Trilha: **−18 a −22 dB** abaixo da voz quando há fala (abaixar ~6–7 dB em relação ao volume sem voz); sobe nos trechos sem fala (lances, capítulos).
- Whoosh: **baixo**, 10–15 dB abaixo da voz; impacto grave só nos momentos fortes (no máximo 1 a cada 10–20 s nos longos).
- Nunca deixar silêncio total: sempre há cama de trilha ou som ambiente.
