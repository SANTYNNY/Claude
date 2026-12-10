# Prompts para gerar uniformes (estilo CH-)

**Fluxo:**
1. Gere na IA o **mesmo corpo do personagem** vestindo o uniforme do clube.
2. Na edição, eu recorto a imagem e coloco as cabeças do personagem (`jcab_00`–`09`).
   - A cabeça que a IA desenhar é descartada; só o pescoço para baixo é usado.

As cores oficiais de cada clube estão em `uniformes.json`.

## Como gerar
- **Anexe como referência** a arte do corpo (ex.: `videos/teste-champions/arte/juninho_corpo.jpg`). Use o modo "imagem de referência" / "image to image" com força média.
  - Assim a pose, as proporções e o traço ficam iguais.
- Peça **sempre as duas vistas** (frente e 3/4) na mesma imagem, com **fundo branco liso**.
- **Escudo simplificado:** escudo genérico nas cores do clube, sem marca de patrocinador nem logo de fabricante. Isso evita problema de direitos e também sai mais limpo.
- Se a IA errar uma cor, gere de novo ou me mande: eu corrijo a cor na edição.

## Prompt base (troque só o trecho [UNIFORME])
```
Same cartoon character as the reference image, same body, same pose, same proportions and same drawing style:
flat 2D cartoon, thick dark brown outline, soft cel shading, full body, front view and 3/4 view side by side,
plain white background. He is wearing [UNIFORME]. Simple generic shield crest on the chest in the club colors,
no sponsor logos, no brand logos, no text, no numbers on the front. Black football boots.
```

## Trechos [UNIFORME] prontos
| Código | Clube | Trecho |
|---|---|---|
| santos_casa | Santos (casa) | an all-white football kit: white short-sleeve shirt with thin black collar and black sleeve cuffs, white shorts with a thin black side stripe, white socks with a black band |
| santos_fora | Santos (fora) | a football shirt with vertical black and white stripes, black collar, black shorts, black socks with a white band |
| barcelona_casa | Barcelona (casa) | a football shirt with vertical deep garnet (#a50044) and royal blue (#004d98) stripes, gold collar trim, dark navy blue shorts, dark navy socks with a garnet band |
| inter_miami_casa | Inter Miami (casa) | a pastel pink (#f5b6cd) football shirt with black collar and black sleeve cuffs, pink shorts, pink socks with a black band |
| inter_miami_fora | Inter Miami (fora) | a black football shirt with pink collar and pink sleeve cuffs, black shorts, black socks with a pink band |
| brasil_casa | Seleção Brasileira | a canary yellow (#fedd00) football shirt with green collar and green cuffs, royal blue shorts, white socks |
| argentina_casa | Argentina | a football shirt with vertical light sky blue (#75aadb) and white stripes, black shorts, white socks |
| flamengo_casa | Flamengo | a football shirt with horizontal red and black hoops, white shorts, black socks with red bands |
| real_madrid_casa | Real Madrid | an all-white football kit with thin navy details, white shorts, white socks |
| psg_casa | PSG | a navy blue football shirt with a wide red vertical central stripe bordered in white, navy shorts, navy socks |
| man_city_casa | Manchester City | a sky blue football shirt with white collar, white shorts, sky blue socks |
| portugal_casa | Portugal | a deep red football shirt with green collar trim, red shorts, red socks |
| al_nassr_casa | Al-Nassr | a yellow football shirt with blue collar and cuffs, blue shorts, yellow socks |

Clube que não está na tabela: mande o nome e a temporada que eu escrevo o trecho e acrescento no `uniformes.json`.

## Detalhe de temporada (2026)
Os uniformes mudam a cada ano. Para acertar o modelo exato da temporada, mande **uma foto do uniforme real**. Eu ajusto o trecho do prompt (gola, tom, detalhes) e corrijo as cores no `uniformes.json`.

## Santos casa 2026 (a partir de foto do uniforme real)
Detalhes vistos na foto:
- camisa branca;
- gola V larga em cinza-claro, com padrão de zigue-zague;
- punhos das mangas com filete cinza-claro;
- escudo listrado preto e branco, com coroa e estrelas douradas em cima.

Patrocínios e marca foram tirados de propósito.
```
a white football shirt with a wide light grey V-neck collar with a subtle zigzag chevron pattern, thin light grey trim on the sleeve cuffs, a small shield crest on the left chest with vertical black and white stripes and a tiny gold crown with two gold stars above it, white shorts with a thin black side stripe, white socks with a black band
```

## Escudo real do clube
A IA não desenha escudo oficial com fidelidade: as letras saem tortas e os detalhes saem errados. O caminho é:
1. No prompt, pedir **"a small plain white circle patch on the left chest where the crest goes, no crest"**.
2. O usuário manda o escudo real em PNG, de preferência com fundo transparente.
3. Na edição, eu aplico o escudo no lugar do círculo:
   - na escala certa;
   - inclinado na vista 3/4;
   - com contorno e tinta da luz da cena;
   - acompanhando o corpo em todo quadro.

Patrocínios continuam fora, a não ser que o usuário peça.

## Barcelona casa — listras finas, mangas azuis (a partir de foto)
Detalhes vistos na foto:
- listras verticais finas, alternando grená `#8a2a3c` e azul-marinho `#33346a`;
- mangas raglan inteiras em azul-marinho;
- gola redonda/V curta azul-escura, com a faixinha da bandeira catalã (amarelo e vermelho) na nuca.

Escudo aplicado na edição (círculo branco reservado). Patrocínio e marca ficam fora.
```
a football shirt with many thin vertical stripes alternating deep garnet red (#8a2a3c) and navy blue (#33346a), solid navy blue raglan sleeves, a short dark navy V-neck collar with a tiny yellow and red striped tab at the back of the neck, a small plain white circle patch on the left chest where the crest goes (no crest), dark navy blue shorts, dark navy blue socks
```
