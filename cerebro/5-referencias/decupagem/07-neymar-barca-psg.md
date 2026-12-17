# Referência 07: “Neymar quer sair do Barça” (cartoon de caricatura com diálogo)

| Item | Valor |
|---|---|
| Arquivo enviado | `Meu Vídeo3.mp4` (enviado pelo usuário em 17/12/2026) |
| Duração | 87,1 s |
| Formato | **1920×1080 horizontal (16:9)**, 60 fps, H.264 + AAC |
| Quadros lidos | 5.222 (todos, por script) |
| Planos | 26 · média 3,35 s · mediana 3,9 s · 17,9 cortes/min |
| Narração | **nenhuma**. Só diálogo entre personagens (15 falas) + som ambiente |
| Dados | `dados/07-neymar-barca-psg_metricas_por_quadro.csv`, `_planos.json` (movimento de câmera e paleta por plano), `_falas.json` (cada palavra com tempo) |
| Imagens | `quadros-chave/07-neymar-barca-psg/` (quadro central de cada plano), `folhas-de-contato/07-neymar-barca-psg/` (2 quadros/s), `detalhes/07-*` (boca quadro a quadro, closes) |

> **Atenção: é um estilo diferente das referências 01–05.** Lá: personagem de cabeça branca redonda (molde) em cenário 3D, vertical 9:16, com narrador. Aqui: **caricatura de jogadores reais**, cenário pintado 2D com desfoque, horizontal 16:9, **sem narrador**, contado só por diálogo. Ver o resumo do estilo em `1-estilo/10-linha-b-caricatura-dialogo.md`.

## Como ele é feito (conclusão das medidas)

- **Quase todo plano dura exatamente 4,00 s** (14 de 26). Os outros são esses mesmos clipes de 4 s aparados na fala. É a assinatura de **imagem gerada por IA → clipe de vídeo por IA de 4 s** (image-to-video), com sincronia labial feita por IA.
- **Corte seco** sempre. Nenhuma transição, exceto um “chicote” de 0,22 s (plano 13) do dedo na campainha.
- **Câmera sempre em movimento lento e contínuo dentro do plano** (um movimento só por plano): push-in de 7–20 % em 4 s na maioria; pull-out de 10–40 % para abrir cena ou fechar piada. Rotação quase nula (≤3°). Nunca câmera na mão tremida.
- **Fala → boca:** a boca começa a abrir ~0,25 s depois do início da palavra (`detalhes/07-boca-sincronia-messi.jpg`, 10 quadros/s). Movimento orgânico contínuo, não troca de 6 bocas: lábio superior quase fixo, queixo/lábio inferior descem, dentes de cima aparecem em vogais abertas (“a”, “e”), boca fecha nos “m/p/b”. Quem escuta fica com a boca fechada e pisca/olha para quem fala.
- **Ritmo de diálogo:** fala curta (1,2–3,8 s), resposta em 0,2–0,8 s. Cada fala ocupa um plano; plano de quem fala ou dois-planos com os dois.

## Decupagem plano a plano

| # | Tempo | Cenário | Plano / câmera (medido) | O que acontece | Fala |
|---|---|---|---|---|---|
| 1 | 0,0–4,0 | Estádio à noite, vista aérea (quase foto) | Drone descendo e entrando: push-in +87 %, desce | Estabelece o local. Torcida, refletores | — (ambiente de torcida) |
| 2 | 4,0–8,0 | Telão do estádio | Push-in +40 % no placar | Placar **1 × 3, 90:00**: o problema em 1 imagem | — |
| 3 | 8,0–12,0 | Gramado, fim de jogo | Plano médio de 2, pull-out −17 % | Neymar e Messi tristes; Messi coça a testa, suor; rivais comemoram ao fundo | — |
| 4 | 12,0–16,0 | Gramado | Perfil de Neymar, leve arco (+4°) e pull-out | Olha para cima (arquibancada), depois baixa a cabeça | — |
| 5 | 16,0–20,0 | Túnel de concreto | Quase fixo (−2 %), plano médio frontal | Neymar caminha e passa a mão na parede, cabisbaixo | — |
| 6 | 20,0–23,5 | Vestiário (armários de madeira) | Dois-planos no banco, fixo/respira | Messi encosta no ombro de Neymar | Messi: “Que cara de enterro é essa, parceiro?” |
| 7 | 23,5–26,4 | Vestiário | Push-in +33 % em Neymar (corte pelo lado) | Neymar sério, olhar baixo | Neymar: “Tô pensando em sair do Barça, cara.” |
| 8 | 26,4–31,5 | Vestiário | Dois-planos, pull-out leve | Messi grita surpreso; Neymar tapa a boca dele | Messi: “Vai sair do Barça?” · Neymar: “Shhh, fala baixo, vestiário tem ouvido.” |
| 9 | 31,5–35,5 | Vestiário | Over-the-shoulder, push-in +19 % | Neymar cochicha com a mão; Messi concorda | Neymar: “Mais tarde eu passo na sua casa, lá a gente conversa.” |
| 10 | 35,5–39,5 | Mansão ao pôr do sol (exterior) | Plano geral, push-in +20 % | Carro preto chega pela entrada com palmeiras | — (motor, pássaros) |
| 11 | 39,5–42,8 | Mansão | Plano médio, push-in +18 % | Messi de moletom, admirado com a casa | Messi: “Essa casa tem até CEP próprio.” |
| 12 | 42,8–44,0 | Porta | Plano detalhe | Dedo na campainha | — |
| 13 | 44,0–44,2 | — | Chicote (pan rápido) | Transição de 0,22 s | — |
| 14 | 44,2–46,8 | Porta | Close de Messi, pull-out −26 % | Messi aponta e olha de lado (impaciente) | — (campainha) |
| 15 | 46,8–50,8 | Porta aberta | Dois-planos, pull-out −13 % | Neymar abre de camiseta branca e controle na mão | Neymar: “Chegou na hora, tô perdendo pro computador.” |
| 16 | 50,8–54,2 | Sala de jogos | De costas, push-in +15 % | Os dois no sofá jogando futebol no telão | — (som do jogo) |
| 17 | 54,2–57,2 | Sala | Frontal, push-in +14 % | Messi pergunta sem tirar o olho do jogo | Messi: “E aí, vai falar por que quer sair?” |
| 18 | 57,2–64,0 | Sala | Frontal, push-in +16 % (6,8 s: 2 clipes colados) | Neymar explica, gesticula | Neymar: “A diretoria e eu não chegamos a um acordo. É contrato, é dinheiro. Travou tudo, irmão.” |
| 19 | 64,0–64,8 | Sala | Mesmo enquadramento | Respiro | — |
| 20 | 64,8–67,7 | Mesa de centro | Plano detalhe, quase fixo | Celular vibra na mesa (pipoca, latas); mão de Neymar vira a tela | Messi: “E você, vai pra onde?” (fora de quadro) |
| 21 | 67,7–71,4 | Sala | Frontal, push-in +10 % | Neymar responde com orgulho | Neymar: “Paris me liga todo dia.” · Messi: “Você nem sabe falar francês.” |
| 22 | 71,4–73,8 | Sala | Push-in +8 % | Neymar sorri, despedida | Neymar: “Bonjour, vou sentir sua falta, irmão.” |
| 23 | 73,8–77,8 | Centro de treino de dia (novo clube) | Plano geral, pull-out −20 % | Neymar de óculos escuros chega; 2 colegas se aquecem | — |
| 24 | 77,8–81,8 | Treino | Dois-planos dos colegas, push-in +7 % | Um cochicha, o outro faz “shhh” (eco da piada do vestiário) | Colega: “Vixi, olha o traidor.” · Outro: “Shhh, fala baixo.” |
| 25 | 81,8–83,0 | Treino | **Close** de Neymar, push-in +8 % | Baixa os óculos e encara a câmera | — |
| 26 | 83,0–87,0 | Treino | Plano geral, pull-out −40 % | Colegas disfarçam se alongando (piada final) | — |

## Estrutura narrativa (o que funciona para retenção)

1. **0–8 s, gancho sem palavra:** lugar grande (estádio) + o problema num número (placar 1 × 3).
2. **8–20 s, emoção muda:** tristeza mostrada só por rosto e corpo (cabisbaixo, túnel). Sem fala: o silêncio cria curiosidade.
3. **20–35 s, segredo:** a revelação vem como fofoca (“tô pensando em sair”) + gag física (tapar a boca) + frase de efeito (“vestiário tem ouvido”).
4. **35–73 s, intimidade e o porquê:** cenário íntimo (casa, videogame), piadas de cotidiano (“até CEP próprio”, “perdendo pro computador”), explicação curta (contrato, dinheiro) e o destino (“Paris me liga todo dia”).
5. **73–87 s, consequência + callback:** novo clube, a piada do “shhh” volta invertida, close de olhar desafiador e gag final.

Fórmula: **fato real do futebol → bastidor imaginado e engraçado → diálogo curto em gíria brasileira → callback no final.**

## Continuidade: erros do original (não copiar)

- O **vestiário muda entre planos**: armários de madeira clara (pl. 6), escuros com camisas penduradas (pl. 7), de madeira com toalhas (pl. 9). Mesma cena, três cenários.
- Tatuagens, barba e cabelo variam de um plano para outro (cada clipe é gerado de novo).
- O túnel (pl. 5) não liga visualmente ao vestiário.

Regra nossa: **dentro de uma cena, o cenário e o figurino ficam idênticos** (mesma imagem-base de cenário para todos os planos da cena; só a câmera muda). Troca só quando a história muda de lugar.
