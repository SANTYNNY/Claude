# Cérebro do estilo "Ilha": análise do episódio de referência

Esta pasta guarda a **análise completa** do episódio que você mandou como referência (desenho 2D de reality show numa ilha, ep. 01, dublado). A ideia é reaproveitar personagens-molde, expressões, movimentos, cenários, paleta e montagem nas próximas animações, em vez de criar do zero.

**Nicho:** futebol. O elenco da referência é trocado por caricaturas de jogadores famosos: [2-personagens/04-jogadores.md](2-personagens/04-jogadores.md) (JOG-I01–I20).

**Status:** análise completa e elenco de jogadores desenhado no traço Ilha. Ainda não há vídeo nem cenário neste estilo. O `cerebro/` (estilo 2D em cenário 3D) e o `CLAUDE.md` continuam valendo até você decidir como usar este estilo (ver `1-estilo/01-estilo-geral.md`, "Decisão em aberto").

## Comece por aqui

| Preciso de... | Abra |
|---|---|
| O estilo em uma página e a diferença para o nosso estilo atual | [1-estilo/01-estilo-geral.md](1-estilo/01-estilo-geral.md) |
| Achar qualquer elemento pela imagem (personagem, expressão, cenário, objeto, efeito) | [biblioteca-visual.html](biblioteca-visual.html): abra no navegador e busque por código ou palavra |
| Os mesmos dados para código | [indice.json](indice.json) (154 itens) e [biblioteca.json](biblioteca.json) (tokens de cor, proporções, contorno, ritmo) |
| O episódio plano a plano | [5-referencias/decupagem/ep01-decupagem.md](5-referencias/decupagem/ep01-decupagem.md) e `5-referencias/folhas-de-planos/` |

## Mapa da pasta

```
cerebro-ilha/
├─ LEIA-PRIMEIRO.md            este mapa
├─ biblioteca-visual.html      catálogo pesquisável (offline)
├─ indice.json                 código → nome, descrição, documento, imagem
├─ biblioteca.json             tokens de cor, proporções, contorno, animação, câmera, edição
├─ 1-estilo/
│    01-estilo-geral.md        a fórmula (10 pilares) e as diferenças para o cerebro/
│    07-paleta-luz-texturas.md números de cor medidos, tokens, luz e texturas
│    08-edicao-ritmo.md        ritmo medido, gramática de montagem, estrutura do episódio
├─ 2-personagens/
│    02-personagens.md         anatomia, proporções, contorno, peles, catálogo PER-I01–I24 e animais
│    03-expressoes.md          kit do rosto, EI01–EI20 e como as expressões mudam
│    04-jogadores.md           elenco de futebol: JOG-I01–I20 (caricaturas), uniformes, papéis
│    jogadores/                jogadores.json, fichas/, svg/, elenco-jogadores.png
│    closes/                   1 quadro de cada personagem
│    expressoes/               folha-expressoes.jpg + individuais/EIxx.jpg
├─ 3-movimento/
│    04-movimentos.md          técnica de animação, MI01–MI17 (personagem) e CI01–CI16 (câmera)
├─ 4-cenarios/
│    05-cenarios.md            CEN-I01–I24 com elementos e paleta, mais clima e hora do dia
│    06-objetos-e-fx.md        OBJ-I01–I20, FX-I01–I16, transições TR-I01–I09 (medidas)
│    miniaturas/ objetos/ fx/  folhas e quadros individuais
├─ 5-referencias/
│    decupagem/ep01-decupagem.md   todos os 495 planos descritos
│    folhas-de-planos/             50 folhas: 10 planos por folha, 3 quadros cada (início, meio, fim)
│    folhas-de-contato/            73 folhas: 1 quadro a cada 15 (2 por segundo), com tempo
│    detalhes/folha-elenco-referencia.jpg
│    dados/                        métricas de TODOS os 39.070 quadros (CSV), planos.json,
│                                  transicoes.json, medidas-personagens.json, paletas-cenarios.json
└─ ferramentas/                analisar_episodio.py, medir_transicoes.py, medir_personagens.py,
                               folhas_de_catalogo.py, gerar_biblioteca_visual.py,
                               jogadores.js (desenha os jogadores)
```

## Códigos (use na decupagem)

| Prefixo | O quê | Onde |
|---|---|---|
| `PER-I01–I24`, `PER-IA01–08` | Personagens-molde e animais | 2-personagens/02-personagens.md |
| `JOG-I01–I20` | Jogadores (caricaturas) | 2-personagens/04-jogadores.md |
| `EI01–EI20` | Expressões | 2-personagens/03-expressoes.md |
| `MI01–MI17` | Movimentos de personagem | 3-movimento/04-movimentos.md |
| `CI01–CI16` | Câmera | 3-movimento/04-movimentos.md |
| `CEN-I01–I24` | Cenários | 4-cenarios/05-cenarios.md |
| `OBJ-I01–I20` | Objetos | 4-cenarios/06-objetos-e-fx.md |
| `FX-I01–I16` | Efeitos | 4-cenarios/06-objetos-e-fx.md |
| `TR-I01–I09` | Transições | 4-cenarios/06-objetos-e-fx.md |

O sufixo **I** ("Ilha") evita confusão com os códigos do `cerebro/` (E01, M01, C01, CEN-01...).

## Como a análise foi feita (e o limite dela)

1. **Leitura por script de todos os 39.070 quadros** (`ferramentas/analisar_episodio.py`), sem pular nenhum. Em cada quadro foram medidos:
   - brilho, saturação, matiz e densidade de bordas
   - diferença para o quadro anterior e distância de histograma (para achar os cortes)
   - deslocamento global de câmera, por correlação de fase

   Resultado: `5-referencias/dados/metricas_por_quadro.csv` e 495 planos em `planos.json`.
2. **Inspeção visual plano a plano.** Cada um dos 495 planos foi olhado no início, no meio e no fim (`folhas-de-planos/`) e descrito em `ep01-decupagem.md`.
3. **Medições finas:**
   - espessura e cor do contorno e paleta de 24 closes em resolução cheia (`medir_personagens.py`)
   - quadros misturados em cada um dos 494 cortes, para separar corte seco de dissolve (`medir_transicoes.py`)
   - cadência da animação pelas pausas entre gestos
   - paleta k-means de cada cenário

**Limite honesto:**
- A descrição escrita é **por plano e por mudança de pose ou expressão**, não uma linha para cada um dos 39.070 quadros. Os quadros intermediários de cada movimento estão nas métricas numéricas e nas folhas de contato (2 quadros por segundo).
- Este episódio vem de um upload com compressão e mistura de quadros (ghosting). Esses artefatos não fazem parte do estilo e foram descontados.
- O arquivo de vídeo não foi copiado para o projeto (100 MB). Para reanalisar, envie-o de novo e rode `ferramentas/analisar_episodio.py <video> <saida>`.

## Regra de identidade

O episódio é obra de outro criador. Use esta biblioteca para aprender o **molde** (traço, proporção, paleta, ritmo, gramática de gag) e os **arquétipos**. Na nossa animação, crie personagens, nomes, placas e logotipos **originais**. Nunca reproduza a combinação completa de um personagem da referência.
