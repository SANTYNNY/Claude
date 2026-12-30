# Edições da aula motion

Algumas aulas têm edição diferente. Cada edição tem um nome, a própria referência original e as próprias faixas no comparador. O motor (`motor/`) é o mesmo.

| Edição | Visual | Referência original | Documentos | Aula feita |
|---|---|---|---|---|
| **grid1** | fundo âmbar-laranja escuro com luz (paleta do curso; era azul na referência), cartões claros, chat digitando, números gigantes, telas animadas (YouTube, Google, Claude), troca de cena a cada 2–5 s, trilha lo-fi baixa | tutorial ChatGPT/Codex (`referencia/`) | `1-analise-referencia.md` … `5-meus-projetos.md` | `videos/aula-claude/`, `videos/aula-modelar-videos/` (com gravação de tela do usuário) |
| **grid2** | fundo quase preto com luz radial, acento amarelo-laranja único (paleta do curso; era lima na referência), ícones em quadrados escuros, serifada itálica + rótulos mono, chicote horizontal com borrão, trilha que some no miolo | "Esqueça CLAUDE Essa IA Cria Qualquer ESTILO…" (`grid2/referencia/`) | `grid2/LEIA-PRIMEIRO.md` | `videos/aula-monetizacao/` |
| **grid3** | séria e didática: fundo preto com pontinhos, cartões cinza-escuro, amarelo-laranja só no foco e verde no que está certo, moldura fixa (parte da aula no topo, "Passo N de M", legenda da fala com palavras-chave), chamadas numeradas ①②③ ligadas por linha ao ponto da tela (onde clicar, o que aparece); mesmos tipos de cena e ritmo do grid1 | ritmo: a do grid1 (`referencia/`); visual: prévia aprovada `grid3/proposta/` | `grid3/LEIA-PRIMEIRO.md` | prévia em `videos/aula-monetizacao/roteiro-grid3.js` |

## Como escolher
- O usuário diz a edição ("faz em grid2"). Se não disser, pergunte ou use a da última aula do mesmo curso.
- No roteiro: `edicao:'grid1'`, `edicao:'grid2'` ou `edicao:'grid3'` (sem o campo, vale grid1).
- No comparador: `--edicao grid2` ou `--edicao grid3` (sem a opção, vale grid1).
- Ajuste por aula: `cfg:{...}` no roteiro sobrepõe a câmera e os tempos do motor (`batGap`, `deriva`, `respira`, `trK` = multiplica a duração das transições, `animK` = das entradas de elemento). No grid1, a entrada `zoom` quase não aparece no fundo azul e o comparador mede transição curta demais: prefira `subir` e `feixe` (a aula `aula-modelar-videos` passou com `cfg:{trK:1.4}`).

## Nova edição (grid3, …)
1. Analise o vídeo original quadro a quadro e salve em `cerebro-aula/grid<N>/referencia/` (folhas, quadros-chave, tiras, `dados/metricas.json` com `comparar_aula.py --medir-referencia <video> --edicao grid<N>`).
2. Escreva `grid<N>/LEIA-PRIMEIRO.md` (números, estrutura, cores, peças, movimento, som).
3. Acrescente as faixas em `motor/comparar_aula.py` e a linha nesta tabela.
- **Paleta do curso nas duas edições** (`paleta-curso.md`): amarelo-laranja, preto e branco. Só a cor mudou; a gramática de cada edição é a mesma.
- **Toda aula nova:** trilha `abertura` no gancho (≈ −14 dB) e `aula` bem baixa no resto (≈ −30 dB), `abertura` de novo no fecho; `aula:{nome,numero}` no roteiro (selo com o nome da aula no começo) e a pasta/arquivo com o nome da aula (`videos/aula-<nome>/aula-<nome>.mp4`); ilustrar ao máximo (ver a skill `video-aula-motion`).
