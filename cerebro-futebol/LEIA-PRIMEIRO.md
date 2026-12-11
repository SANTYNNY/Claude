# Cérebro da edição de futebol (canal Canetando)

> ## ⚑ Comece pelo estilo validado
> O estilo que o usuário **aprovou** (vídeo do Haaland, dez/2026) está em **[0-estilo-validado/ESTILO-CANETANDO.md](0-estilo-validado/ESTILO-CANETANDO.md)** e vale acima do resto desta pasta.
> - Capas: [0-estilo-validado/CAPAS.md](0-estilo-validado/CAPAS.md) · Roteiro: [0-estilo-validado/ROTEIRO.md](0-estilo-validado/ROTEIRO.md)
> - **Acervo** (fotos, PNGs, escudos, logos, trechos de vídeo, capas, roteiros): [6-acervo/LEIA.md](6-acervo/LEIA.md), índice em `6-acervo/acervo.json`, miniaturas em `6-acervo/folhas/`
> - **Motor** (código do vídeo e das capas, projeto novo, guardar no acervo): [7-motor/LEIA.md](7-motor/LEIA.md)
> - Processo completo: skill `edicao-canetando` (`.claude/skills/edicao-canetando/SKILL.md`)

Esta pasta é a **biblioteca do estilo de edição de futebol**, montada a partir dos 5 vídeos de referência que você enviou. Nas próximas edições, use os elementos daqui em vez de criar do zero.

> Esta biblioteca é diferente de `cerebro/` (cartoon 2D em cenário 3D). Aqui o estilo é o de **vídeo de futebol para YouTube**, com transmissão, fotos, recortes, motion graphics, quadro tático e apresentador.

**Status:** isto é só a análise e a biblioteca. O estilo **ainda não foi recriado**, como você pediu.

## Os 5 vídeos de referência

| Código | Arquivo | O que é | Duração | Formato | Quadros lidos |
|---|---|---|---|---|---|
| **L1** | A Champions 2026 tá UMA... | Vídeo longo com apresentador: ranking em 7 grupos | 17:27 | 1280×720, 60 qps | 62.820 |
| **L2** | A ESTRANHA QUEDA de IGOR THIAGO | Vídeo longo com apresentador: ascensão e queda em capítulos | 10:56 | 1280×720, 60 qps | 39.348 |
| **E1** | estilo_da_edicao.mp4 | Amostra do **Estilo 3** (motion graphics de documentário, narração em off) | 4:01 | 1920×1080, 24 qps | 5.784 |
| **E2** | edicao_formacao.mp4 | Amostra do **Estilo 2** (tática e formação) | 2:32 | 1920×1080, 24 qps | 3.645 |
| **E3** | lances_de_gols.mp4 | Amostra do **Estilo 1** (lances de gol) | 0:45 | 1920×1080, 24 qps | 1.070 |

Total: **112.667 quadros, todos lidos** por script (nenhum pulado) + transcrição completa das 5 narrações + análise de áudio.

## Comece por aqui

| Preciso de... | Abra |
|---|---|
| As regras que nunca mudam (resumo de tudo) | [regra-do-estilo.md](regra-do-estilo.md) |
| Formato, proporções, áreas da tela, marca d'água | [1-visual/01-formato-e-proporcoes.md](1-visual/01-formato-e-proporcoes.md) |
| Estilos de letra, legendas, títulos, etiquetas | [1-visual/02-letras-e-legendas.md](1-visual/02-letras-e-legendas.md) |
| Paleta (hex), luz, filtro, grão, vinheta, brilho | [1-visual/03-paleta-luz-filtro.md](1-visual/03-paleta-luz-filtro.md) |
| Elementos gráficos (recortes, polaroids, cards, setas, campo tático) | [1-visual/04-elementos-graficos.md](1-visual/04-elementos-graficos.md) |
| Tipos de cena e ambientes (cenários) | [2-cenas/05-tipos-de-cena-e-ambientes.md](2-cenas/05-tipos-de-cena-e-ambientes.md) |
| Movimento de câmera, animação dos elementos e transições | [2-cenas/06-movimento-animacao-transicoes.md](2-cenas/06-movimento-animacao-transicoes.md) |
| Pessoas na tela, expressões e como mudam | [2-cenas/07-personagens-e-expressoes.md](2-cenas/07-personagens-e-expressoes.md) |
| Trilha, músicas, efeitos sonoros e voz | [3-som/08-trilha-efeitos-voz.md](3-som/08-trilha-efeitos-voz.md) |
| **Como o gancho do início funciona** | [4-roteiro/09-gancho.md](4-roteiro/09-gancho.md) |
| **Storytelling e estrutura dos vídeos longos** | [4-roteiro/10-storytelling-e-estrutura.md](4-roteiro/10-storytelling-e-estrutura.md) |
| Modelo pronto para escrever o nosso roteiro | [4-roteiro/11-modelo-de-roteiro.md](4-roteiro/11-modelo-de-roteiro.md) |
| A análise vídeo a vídeo (decupagem com tempos) | [5-referencias/](5-referencias/LEIAME-analise.md) |
| Os mesmos dados para código | [biblioteca.json](biblioteca.json) e [indice.json](indice.json) |

## Códigos (cite sempre no roteiro e na decupagem)

| Prefixo | O quê | Documento |
|---|---|---|
| `FMT-` | Formatos e layouts de tela | 1-visual/01 |
| `TXT-` | Estilos de letra e legenda | 1-visual/02 |
| `COR-` / `PAL-` / `FLT-` | Tokens de cor, paletas e filtros de acabamento | 1-visual/03 |
| `GFX-` | Elementos gráficos | 1-visual/04 |
| `CENA-` | Tipos de cena e ambientes | 2-cenas/05 |
| `MOV-` / `TR-` | Movimentos de câmera e animação / transições | 2-cenas/06 |
| `PES-` / `EXP-` | Como as pessoas aparecem / expressões | 2-cenas/07 |
| `SOM-` / `SFX-` / `VOZ-` | Trilha / efeitos sonoros / voz | 3-som/08 |
| `GAN-` | Tipos de gancho | 4-roteiro/09 |
| `EST-` / `RET-` | Estruturas de roteiro / recursos de retenção | 4-roteiro/10 |

## Mapa da pasta

```
cerebro-futebol/
├─ LEIA-PRIMEIRO.md           este mapa
├─ regra-do-estilo.md         a regra completa, em uma página
├─ biblioteca.json            tokens de cor, ritmo, tipografia, áudio (para código)
├─ indice.json                cada código → nome, descrição, documento, imagem de exemplo
├─ 1-visual/                  formato, letras, paleta/filtro, elementos gráficos
├─ 2-cenas/                   tipos de cena, movimento/transições, pessoas e expressões
├─ 3-som/                     trilha, efeitos sonoros, voz
├─ 4-roteiro/                 gancho, storytelling, modelo de roteiro
├─ 5-referencias/
│    LEIAME-analise.md        como a análise foi feita (e os limites dela)
│    decupagem/               <video>.md comentada (o que aparece, com códigos) + <video>_planos.md (TODOS os planos: tempo, câmera, cor, som, fala)
│    transcricoes/            narração completa com tempo (txt + json com tempo por palavra)
│    folhas-de-contato/       quadros numerados (E3 a cada 2 quadros; E1/E2 a cada 6; L1/L2 a cada 2 s + gancho a cada 0,25 s)
│    quadros-chave/           quadros em 960 px dos momentos de letra, cor e gráfico
│    detalhes/                grades 2×2 de detalhe (letras e elementos ampliados)
│    dados/                   métricas por quadro (csv.gz), cortes, áudio, trilha, apresentador × inserções
└─ ferramentas/               os scripts usados (analisar novos vídeos do mesmo jeito; gerar_indice.py e gerar_biblioteca.py refazem os JSON)
```

## Como usar numa edição nova

1. Leia [regra-do-estilo.md](regra-do-estilo.md).
2. Escreva o roteiro com [4-roteiro/11-modelo-de-roteiro.md](4-roteiro/11-modelo-de-roteiro.md): gancho (`GAN-`), estrutura (`EST-`) e recursos de retenção (`RET-`).
3. Para cada fala, escolha a cena (`CENA-`), o gráfico (`GFX-`), a letra (`TXT-`), o movimento (`MOV-`), a transição (`TR-`) e o som (`SFX-`).
4. Compare o resultado com as folhas de contato dos **originais** (`5-referencias/folhas-de-contato/`), nunca com um vídeo nosso.
5. Faltou algo? Acrescente primeiro aqui (linha nova na tabela do documento, com código) e rode `python3 ferramentas/gerar_indice.py` e `python3 ferramentas/gerar_biblioteca.py`. Só depois use.
