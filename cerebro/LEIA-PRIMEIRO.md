# Cérebro do estilo: cartoon 2D em cenário 3D

Tudo o que é preciso para recriar este estilo **fielmente**, com **qualquer tema** (futebol, agricultura, Bíblia, corpo humano, história, produto...), está nesta pasta.

**Regra de ouro:** o tema muda, o estilo nunca muda.

**Referência principal:** sempre os vídeos de inspiração **originais** (`5-referencias/`), nunca os vídeos que já fizemos. Os nossos servem só como código. O processo completo, passo a passo, está na skill `.claude/skills/video-cartoon-2d-3d/SKILL.md`.

## Comece por aqui

| Preciso de... | Abra |
|---|---|
| As regras que nunca mudam | [regra-do-estilo.md](regra-do-estilo.md) |
| **Achar qualquer elemento pela imagem** (rosto, pose, curva, cenário, cor, personagem) | [biblioteca-visual.html](biblioteca-visual.html): abra no navegador e busque por código ou palavra |
| O mesmo catálogo em dados (para código e para o Claude) | [indice.json](indice.json) (178 itens) e [biblioteca.json](biblioteca.json) (tokens, proporções) |
| Transformar um tema novo em cenários, elenco e telas | [6-temas/temas.md](6-temas/temas.md) |
| Estilo de caricatura com diálogo (referência 07, futebol) | [1-estilo/10-linha-b-caricatura-dialogo.md](1-estilo/10-linha-b-caricatura-dialogo.md) |
| Começar um vídeo novo | [7-motor/LEIAME.md](7-motor/LEIAME.md) e `7-motor/novo_projeto.py` |

## Mapa da pasta

```
cerebro/
├─ LEIA-PRIMEIRO.md          este mapa
├─ regra-do-estilo.md        a regra completa (o CLAUDE.md resume e aponta para cá)
├─ biblioteca-visual.html    catálogo visual pesquisável (abre offline)
├─ biblioteca-visual/        imagens do catálogo: rostos/ poses/ curvas/
├─ indice.json               cada código → nome, descrição, documento, imagem, nome no motor
├─ biblioteca.json           tokens de cor, proporções, paletas, legenda, ritmo
├─ 1-estilo/                 a fórmula, paleta/luz/texturas, edição/legendas/ritmo
│    01-estilo-geral.md · 07-paleta-luz-texturas.md · 08-edicao-legendas-ritmo.md
├─ 2-personagens/            molde, expressões e elenco
│    02-personagens.md · 03-expressoes.md · elenco.md · fichas/ (todas as expressões e poses de cada um)
├─ 3-movimento/              movimentos M, câmera C e curvas V
│    04-movimentos.md · 09-curvas-de-movimento.md · curvas-velocidade-estudo.webp · curvas-implementadas.png
├─ 4-cenarios/               cenários CEN e objetos/efeitos FX
│    05-cenarios.md · 06-objetos-e-elementos.md · miniaturas/ (render de cada cenário já construído)
├─ 5-referencias/            análise dos 5 vídeos de referência
│    LEIAME-analise.md · decupagem/ · folhas-de-contato/ · quadros-chave/ · detalhes/ · dados/
├─ 6-temas/                  como traduzir qualquer tema para o estilo
│    temas.md
└─ 7-motor/                  o motor e as ferramentas
     LEIAME.md · novo_projeto.py · ferramentas/ (curvas.js, fichas.js, comparar_referencia.py, gerar_biblioteca_visual.py, análise)

.claude/skills/video-cartoon-2d-3d/SKILL.md   o processo completo, passo a passo (fora desta pasta, na raiz do projeto)
```

## Códigos (use sempre na decupagem)

| Prefixo | O quê | Onde |
|---|---|---|
| `E01–E18` | Expressões | 2-personagens/03-expressoes.md |
| `M01–M12` | Movimentos de personagem | 3-movimento/04-movimentos.md |
| `C01–C15` | Movimentos de câmera | 3-movimento/04-movimentos.md |
| `V01–V17` | Curvas de velocidade | 3-movimento/09-curvas-de-movimento.md |
| `CEN-01…` | Cenários | 4-cenarios/05-cenarios.md |
| `FX01…` | Efeitos | 4-cenarios/06-objetos-e-elementos.md |
| `POSE-…` | Poses do motor | 3-movimento/04-movimentos.md |
| `PER-…` | Personagens do elenco | 2-personagens/elenco.md |
| `PAL-…` / `COR-…` | Paletas e tokens de cor | 1-estilo/07-paleta-luz-texturas.md |

## Fluxo: da ideia ao vídeo

1. **Tema → mundo:** em [6-temas/temas.md](6-temas/temas.md), escolha 3 a 5 tipos de ambiente e o elenco (2 a 4 personagens originais no molde).
2. **Roteiro (≈60 s):** use a estrutura de 7 blocos de `1-estilo/08-edicao-legendas-ritmo.md` (D). O gancho vem em até 3 s.
3. **Faltou algo?** Se um cenário, personagem ou efeito não existe, **acrescente primeiro à biblioteca** (doc + código novo). Depois gere de novo o índice: `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`.
4. **Decupagem:** monte plano a plano, com os códigos CEN · C · V · E · M · FX em cada plano.
5. **Motor:** `python3 cerebro/7-motor/novo_projeto.py <nome>` cria `videos/<nome>/`. Troque elenco, cenários e roteiro.
6. **Fichas:** gere as fichas do elenco novo com `fichas.js` e confira o desenho, expressão por expressão.
7. **Render e conferência:** quadro a quadro (33/33/34 ms). Depois rode `7-motor/ferramentas/comparar_referencia.py` (originais × novo) e compare a folha de contato com `5-referencias/folhas-de-contato/`.
8. **Atualize o cérebro:** copie as fichas novas para `2-personagens/fichas/` e as miniaturas novas para `4-cenarios/miniaturas/`. Depois rode o gerador de novo.
