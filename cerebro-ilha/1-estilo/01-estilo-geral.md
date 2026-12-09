# 01. A fórmula do estilo "Ilha" em uma página

**Status:** este documento é só **análise**. O estilo ainda não foi recriado nem misturado ao `cerebro/` (estilo 2D em cenário 3D).

## Em uma frase
**Cartoon 2D vetorial de "reality show": adolescentes angulosos de traço preto grosso e cor chapada, sobre cenários pintados em tons terrosos sem contorno, contados em planos curtos de fala e reação, com gags físicas e um apresentador sádico.**

## Os 10 pilares

1. **Traço:** contorno preto puro, uniforme, ≈ 3% da largura da cabeça. Fecha o personagem e os objetos de cena. Linhas internas mais finas.
2. **Cor do personagem:** chapada, sem sombreamento, sem tingimento pela luz da cena, sem sombra no chão.
3. **Design:** rostos geométricos (queixo em V ou mandíbula quadrada), olhos de ponto (rapazes) ou de íris colorida (moças), sobrancelhas grossas, bocas grandes. Corpo de ≈ 4,5–5 cabeças, pernas longas, pés grandes.
4. **Silhueta por arquétipo:** cada personagem é legível pela silhueta do cabelo e por um acessório-assinatura.
5. **Cenário:** pintura 2D chapada sem contorno preto, formas estilizadas (pinheiros triangulares, morros ondulados, nuvens em recorte), cores terrosas e pouco saturadas, com turquesa e azul-claro como pontos de cor.
6. **Contraste:** personagem mais saturado que o fundo, sempre.
7. **Animação:** rig digital interpolado a 30 qps, pose a pose com pausas longas. Fala com o corpo parado. Smear nas ações rápidas.
8. **Câmera:** maioria de planos fixos (≈ 53%). Pans pela fila, tilt-up de apresentação, whip pans de gag. Contra-plongée com céu para entradas.
9. **Montagem:** situação → fala → reação. Plano mediano de 2,5 s. Corte seco (51%) ou dissolve curto (33%). Flash branco, wipe com objeto e estática de TV como transições de marca.
10. **Comédia:** gag em 3 tempos (preparação, execução, reação), repetição de gag, violência fora de quadro, confessionário com câmera escondida.

## Diferenças em relação ao nosso estilo atual (`cerebro/`)

| Aspecto | `cerebro/` (2D em cenário 3D) | Esta referência ("Ilha") |
|---|---|---|
| Fundo | 3D renderizado com luz e sombra | 2D pintado, chapado, sem contorno |
| Personagem | Cabeça branca redonda, corpo de feijão, membros de palito | Adolescente anguloso, 4,5–5 cabeças, pele colorida, figurino detalhado |
| Sombreamento | Cel shading de 2 tons, tingido pela luz | Nenhum: cor chapada |
| Sombra projetada | Sim | Não |
| Contorno | `#231819` quase preto | `#000000` preto puro |
| Formato | 9:16, ≈ 60 s | 16:9, ≈ 22 min |
| Câmera | Nunca parada (balanço de mão) | Parada em mais da metade dos planos |

**Decisão em aberto (sua):**
- adotar este estilo como um segundo estilo do projeto;
- ou misturar elementos (por exemplo, o design de personagem daqui com o fundo 3D do `cerebro/`).

Até essa decisão, o `CLAUDE.md` e o `cerebro/` continuam valendo para os vídeos novos.
