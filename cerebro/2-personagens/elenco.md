# Elenco original e como criar personagens novos

Todos os personagens seguem o **molde** de `02-personagens.md`:
- cabeça branca redonda
- corpo de feijão sem pescoço
- membros de palito com mão redonda
- olhos de ponto oval
- contorno `#231819`

Só mudam **a cor do figurino, um traço marcante e um objeto**. As fichas em `fichas/` mostram cada personagem com **todas as expressões (E01–E18 + 3 extras) e as 13 poses**. Elas foram desenhadas pelo próprio motor, então são exatamente o que aparece no vídeo.

## Elenco já criado

### Projeto `astro` — teste-astronautas (CEN-01…06)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-astro-pipo | Pipo | o recruta | `#EC8E2F` / `#A85A17` laranja | `espeto` (cabelo espetado) | crachá RECRUTA, bolsinha | `fichas/astro-pipo.png` |
| PER-astro-dora | Dora | a comandante | `#1F2F55` / `#121B33` azul-marinho | `chanel` (castanho) | crachá ★, prancheta | `fichas/astro-dora.png` |
| PER-astro-balta | Baltazar | o engenheiro | `#7A2436` / `#4D1522` vinho | `barba` (ruiva) + boné | crachá ⚙, chave | `fichas/astro-balta.png` |

### Projeto `taxis` — Os Táxis do Marne (CEN-09, 11, 13, 20, 34–36)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-taxis-lulu | Lulu | o taxista | `#7A2436` / `#4D1522` vinho | `chofer` (boné de chofer) | `peito:'cachecol'` | `fichas/taxis-lulu.png` |
| PER-taxis-gallieni | Gallieni | o general | `#1F2F55` / `#121B33` azul | `kepi` (quepe com galões) | `peito:'botoes'`, bigode branco, pince-nez | `fichas/taxis-gallieni.png` |
| PER-taxis-soldado | Soldado | soldado francês | `#3F4E7E` / `#2A3558` | `kepi_sold` | `peito:'cinto'`, calça vermelha `#C8302C` | `fichas/taxis-soldado.png` |
| PER-taxis-alemao | Alemão | soldado alemão | `#6F7C8C` / `#4F5A68` cinza | `pickel` (capacete de ponta) | `peito:'cinto'` | `fichas/taxis-alemao.png` |
| PER-taxis-ministro | Ministro | o ministro | `#2A2630` / `#17141B` | `cartola` | `peito:'colete'`, bigode escuro | `fichas/taxis-ministro.png` |

### Projeto `fantasma` — O Exército Fantasma (CEN-37…41, CEN-13)

| Código | Nome | Papel | Figurino (`cor` / `esc`) | Traço (`hair`) | Extras | Ficha |
|---|---|---|---|---|---|---|
| PER-fantasma-teo | Teo | o soldado-artista | `#5C6B3A` / `#3B4626` oliva | `m1` (capacete M1 com rede) | `peito:'tinta'` (mancha de tinta), pincel na orelha | `fichas/fantasma-teo.png` |
| PER-fantasma-sarge | Sargento Nico | o sargento do som | `#4A5530` / `#2F3720` | `fones` (capacete com fones) | `peito:'cinto'` | `fichas/fantasma-sarge.png` |
| PER-fantasma-ciclista | Ciclista | francês de bicicleta | `#2F5E9E` / `#1E3F6B` | `boina` | bigode `#3a2a22`, `peito:'listras'` | `fichas/fantasma-ciclista.png` |
| PER-fantasma-vigia | Vigia | oficial alemão de binóculo | `#6B7563` / `#474F42` cinza-campo | `stahlhelm` | `peito:'cinto'`, binóculo | `fichas/fantasma-vigia.png` |

Fotos do elenco: `fichas/astro-elenco.png` e `fichas/taxis-elenco.png`.

## Peças disponíveis no motor (para montar personagens novos)

| Campo | Valores já desenhados | Arquivo |
|---|---|---|
| `hair` | `espeto`, `chanel`, `barba` (astronautas); `chofer`, `kepi`, `kepi_sold`, `pickel`, `cartola` (táxis) | função `hair()` em `src/personagens.js` |
| `peito` | `cachecol`, `botoes`, `cinto`, `colete` | `drawChar` |
| `bigode` | cor do bigode (ex.: `#F4F2EC`) | `drawChar` |
| `oculos` | `true` (pince-nez) | `drawChar` |
| `calca` | cor da calça (sem ela, pernas de palito) | `drawChar` |
| `badge` | texto do crachá (ex.: `RECRUTA`, `★`) | motor dos astronautas |
| `prop` | objeto na mão (`pouch`, `prancheta`, `chave`…) | `drawPropBase` |
| `exp` / `pose` | E01–E18 + extras / 13 poses (ver `biblioteca-visual.html`) | `EXPS`, `POSES` |

## Como criar um personagem novo (qualquer tema)

1. **Papel na história:**
   - o “esperto” que quebra a regra
   - a autoridade que impõe a regra
   - o cético ou vítima
   - o coro (grupo que reage junto)
2. **Cor do figurino:** use um token forte de `1-estilo/07-paleta-luz-texturas.md` (A), diferente da cor dos outros. `esc` é a mesma cor cerca de 35% mais escura (sombra do cel shading).
3. **Um traço marcante na cabeça:** chapéu, cabelo, capacete, véu ou coroa. Desenhe em `hair()` com o contorno `OL`, com cerca de 10 px de linha no canvas de 512.
4. **Um objeto que conta quem ele é:** bola, enxada, cajado, prancheta.
5. **Registre antes de usar:**
   - acrescente a linha nesta página e em `02-personagens.md`
   - gere a ficha: `node cerebro/7-motor/ferramentas/fichas.js videos/<proj>/index.html cerebro/2-personagens/fichas <proj>-`
   - rode `python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py`
6. **Confira a ficha:**
   - contorno igual ao dos outros
   - olhos de ponto
   - o traço marcante lido de longe
   - nenhuma semelhança com personagem de outro criador

### Ideias de elenco por tema (sempre original)
- **Futebol:**
  - o craque (camisa de time fictício, cabelo marcante, bola)
  - o técnico (agasalho, boné, prancheta)
  - o juiz (preto, apito, cartão)
- **Agricultura:**
  - o agricultor novato (macacão, chapéu de palha, enxada)
  - a agrônoma (jaleco, óculos, tablet)
  - o veterano (barba, boné, espiga)
- **Bíblia e história:** túnica na cor do personagem, mais barba, véu ou coroa, e cajado, pergaminho ou lâmpada.
- **Corpo humano:** células e órgãos no molde (cabeça branca, corpo na cor da célula).
