# Texturas reais (fotografadas), para o fundo 3D

Todas vêm da Poly Haven (polyhaven.com), com licença **CC0**: domínio público, uso livre, inclusive comercial, sem precisar dar crédito. Cada uma tem três mapas: cor (`_diff`), normal (`_nor`, padrão OpenGL) e rugosidade (`_rough`), reduzidos para 1024 e 512 px.

| Nome | Original na Poly Haven | Uso |
|---|---|---|
| lama | brown_mud_02 | terra de ninguém, estrada de terra molhada |
| barranco | brown_mud_rocks_01 | paredes de trincheira, barrancos, beira de rio |
| tabuas | wood_planks_dirt | piso de tábuas, convés, estrado |
| casca | bark_willow | troncos de árvore |
| estopa | hessian_230 | sacos de areia, sacos de grãos, lona |
| neve | snow_02 | neve pisada |
| pedra | rock_05 | pedras, rochas, muros de pedra |
| asfalto | asphalt_02 | rua, pátio |
| paralelepipedo | cobblestone_floor_04 | rua antiga de pedra, cais, praça |
| tijolo | red_brick_03 | casas e armazéns de tijolo |
| aco | rusty_metal_02 | tanque, chapa rebitada, ferro velho, trilho |

**Regra:** a textura de foto vai só **sobre objetos 3D do cenário**. Nunca use uma foto como fundo chapado, e nunca coloque textura de foto nos personagens, que continuam 2D chapados.

Para usar num projeto:
1. `python3 cerebro/7-motor/ferramentas/embutir_texturas.py videos/<projeto>/src/texturas-reais.js lama tabuas ...` embute as texturas escolhidas no projeto (o Chromium não carrega imagem `file://` no WebGL).
2. Monte o projeto com `texturas-reais.js` e `realismo-foto.js` (veja `07-paleta`, seção H).
