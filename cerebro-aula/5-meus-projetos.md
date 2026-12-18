# Projetos do usuário para ilustrar as aulas

Quando a aula fala do Claude (skills, Claude Code, bibliotecas, automação de vídeo), mostre **trabalho real** do usuário, como a referência mostra o canal que ela estuda. Use estes exemplos:

| Projeto | O que mostrar | Material pronto |
|---|---|---|
| Vídeos cartoon 2D em cenário 3D (este repositório) | cartões dos vídeos prontos, "antes/depois" | `projetos/quadros/urso-soldado_1..5.jpg`, `taxis-do-marne_1..5.jpg`, `teste-astronautas_1.jpg`; vídeos em `videos/*/` |
| Skill `video-cartoon-2d-3d` | janela com o `SKILL.md`, "três regras acima de tudo" | `.claude/skills/video-cartoon-2d-3d/SKILL.md` |
| O "cérebro" do estilo | pasta `cerebro/` com 178 itens, biblioteca visual, curvas V01–V17 | `cerebro/biblioteca-visual.html`, `cerebro/3-movimento/curvas-implementadas.png`, `cerebro/2-personagens/fichas/` |
| Roteiros com fontes | lista de roteiros, gancho/tensão/revelação | `roteiros/01..03-*.md` |
| Comparação com a referência | folha "original × nosso" | `videos/*/comparativo-referencia.jpg` |
| Este próprio estilo de aula | a análise quadro a quadro, a demo | `cerebro-aula/referencia/`, `videos/aula-demo/aula-demo.mp4` |
| Outros agentes (skills) do usuário | ícones/blocos com os nomes: Canetando (futebol), Mito Mistério, Cortai, KursoHub, AgendeGo | lista de skills da conta |

Regras:
- Use o material do usuário só quando ilustra o que está sendo falado.
- Para mostrar tela de arquivo/código, use `janela` com trechos reais (curtos) do arquivo.
- Para gerar quadros novos de um vídeo: `ffmpeg -ss <t> -i video.mp4 -frames:v 1 -vf scale=540:-2 cerebro-aula/projetos/quadros/<nome>.jpg`.
