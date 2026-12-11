# Fluxo de produção: das fotos geradas ao vídeo animado

Neste estilo as imagens são geradas por IA a partir dos prompts, e eu animo por cima delas. Não existe cenário 3D.

## Etapas

| # | Etapa | Quem | Entrega |
|---|---|---|---|
| 1 | Roteiro com os 10 blocos (`../6-historia/estrutura-narrativa.md`) e decupagem com códigos | Claude | `roteiros/NN-nome.md` |
| 2 | Prompts das imagens (fichas → bocas → fundos → poses) | Claude | `roteiros/NN-nome-prompts.md` |
| 3 | Gerar as imagens com a ficha como referência | usuário | PNGs com o código no nome |
| 4 | Vozes (gravadas ou geradas) | usuário ou Claude | 1 arquivo de áudio por fala, ou 1 faixa por personagem |
| 5 | Recorte, montagem e animação | Claude | vídeo 1920×1080, 24 qps |
| 6 | Conferência com folha de contato contra os quadros-chave **originais** (`../5-referencias/quadros-chave/`) | Claude | folha de contato |

## Por que pedir camadas separadas (fundo vazio + pose sobre verde)
- A boca, os olhos e os braços só podem ser animados se o personagem estiver separado do fundo.
- A câmera (push, chicote) mexe no fundo e no personagem em velocidades diferentes, o que dá profundidade.
- O mesmo fundo serve para vários planos, e a mesma pose serve para cartela e confessionário. Menos imagens para gerar.

## Técnicas de animação sobre imagem (como reproduzir a referência)

| Referência faz | Eu faço sobre a imagem gerada |
|---|---|
| Boca troca a cada 2 quadros | recorto as 8 bocas da folha `BOCAS-*`, alinho na boca da pose e troco conforme os fonemas do áudio (sílaba tônica = forma mais aberta) |
| Piscada de 2–4 quadros | olhos meio fechados e fechados da folha de bocas, a cada 2–5 s |
| Olhar de lado | pupilas da folha (linha 3) ou deslocamento da pupila desenhada |
| Sobrancelha sobe na tônica | deformação local (malha) de 2–4 px na região da sobrancelha |
| Gesto chegando e segurando | deformação de malha no braço com curva `V04` + segurar 0,5–1,5 s; troca de pose seca quando há outra imagem |
| Corpo parado | respiração mínima (0,5% de escala vertical no tronco, a cada 3 s) para não parecer foto |
| Tremor e choque | alternar 2 desenhos ou deslocar ±3 px a cada quadro (`MV07`) |
| Câmera | push e pull com `V02`, chicote de 5 quadros com borrão horizontal, zoom de impacto com `V08`, tremor |
| Sombra no chão | elipse escura a 20% sob os pés (planos de corpo inteiro) |
| Luz da cena | tingir o personagem com a cor de luz do fundo: noite azulada, festa roxa |

**Ritmo de atualização:** boca, olhos e poses mudam em passos de 2 quadros (12 qps), como na referência. Câmera e deformações suaves rodam a 24 qps.

## Ferramentas
- Análise de vídeo de referência: `ferramentas/analisar_h.py <video> <nome> <saida>` (todos os quadros, cortes, câmera, paleta, folhas de contato)
- Grade de planos: `ferramentas/grade_planos.py <nome>`
- Folha de closes: `ferramentas/folha_closes.py`
- Transcrição das falas: `ferramentas/transcrever.py` (Whisper)
- Curvas de movimento: `../../cerebro/7-motor/ferramentas/curvas.js`

## Checklist antes de entregar
- [ ] Todo plano cita os códigos da biblioteca (FU, PO, EX, GE, MV, CA, TR, GR, FX)
- [ ] Placa de nome na primeira fala de cada personagem
- [ ] Confessionário a cada 30–45 s
- [ ] Plano médio entre 2 e 3 s, sem plano parado sem fala por mais de 1,5 s
- [ ] Boca em BO-X nas pausas, piscadas presentes
- [ ] Contorno, paleta e proporções iguais às fichas em todos os planos
- [ ] Folha de contato comparada com os quadros-chave originais
