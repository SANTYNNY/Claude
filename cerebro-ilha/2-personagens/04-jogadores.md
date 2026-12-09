# 04. Elenco de jogadores (caricaturas no traço Ilha)

O nicho é futebol: o elenco-molde da referência (PER-I01–I24) é trocado por **caricaturas de jogadores famosos**. Cada jogador usa a anatomia, o contorno e as expressões de `02-personagens.md` e `03-expressoes.md`; o que muda são os traços de caricatura (cabelo, barba, pele, altura, ombro, queixo, dentes) e o uniforme.

- Folha do elenco: `jogadores/elenco-jogadores.png`
- Ficha de cada jogador (corpo inteiro + 6 expressões EI01, EI02, EI04, EI07, EI09, EI20): `jogadores/fichas/JOG-Ixx_nome.png`
- Desenho vetorial de corpo inteiro, pronto para animação: `jogadores/svg/JOG-Ixx_nome.svg`
- Dados (fonte única): `jogadores/jogadores.json`
- Gerador: `../ferramentas/jogadores.js`

```bash
node ferramentas/jogadores.js 2-personagens/jogadores/jogadores.json 2-personagens/jogadores            # todos
node ferramentas/jogadores.js 2-personagens/jogadores/jogadores.json 2-personagens/jogadores JOG-I03    # um só
```

## Regras do elenco

1. **Caricatura respeitosa.** Exagere o que o público reconhece de longe (penteado, barba, altura, físico, sorriso, número). Nada de deformar para ridicularizar. As gags vêm de momentos famosos e públicos do jogador.
2. **Uniforme só com cores e número.** Use as cores da seleção (ou do clube) e o número; **sem escudo de federação ou clube, sem marca de fornecedor e sem patrocínio**. Os uniformes ficam em `jogadores.json` → `uniformes` (ARG, POR, BRA, FRA, FRA98, NOR, ESP, ENG, EGY, POL, CRO, BEL).
3. **Traço igual para todos:** contorno preto puro (≈ 3,6% da largura do rosto), cor chapada de 1 tom por área, sem sombra, olho de ponto, sobrancelha grossa, nariz em L, rosto de quinas. A barba é um 2º tom chapado, como a barba por fazer do apresentador da referência.
4. **Pele:** tokens medidos de `02-personagens.md`, mais `PELE-MARROM-ESCURA-QUENTE #74472B` (acrescentado aqui: o token medido `#7B5402` fica esverdeado em rosto grande).
5. **Leitura de longe:** cada jogador tem pelo menos 2 marcas que o identificam sozinhas (ex.: Ronaldo = tufo triangular + 9 amarelo; Haaland = coque loiro + altura).
6. **Jogador novo:** copie um bloco em `jogadores.json`, ajuste cabelo (polígono `pts`, cachos `bolhas`, coque `circ`), pele, queixo, altura, ombro, barba e uniforme, rode o gerador e confira a ficha. Depois rode `python3 ferramentas/gerar_biblioteca_visual.py`.

## Elenco

| Código | Jogador | Nº · uniforme | Pele · altura · queixo | Caricatura | Expressões-assinatura | Gesto / gag |
|---|---|---|---|---|---|---|
| **JOG-I01** | Messi | 10 · ARG | PELE-CLARA · baixo · queixo pontudo | Baixinho, barba cheia castanha, cabelo jogado de lado, braço tatuado. Tímido, fala pouco. | EI01 (neutro), EI02 (sorriso) | aponta os dois indicadores para o céu ao comemorar |
| **JOG-I02** | Cristiano Ronaldo | 7 · POR | PELE-MORENA-CLARA · alto · queixo quadrado | Alto e musculoso, cabelo curto com gel e topete, rosto liso de queixo quadrado. Confiante. | EI04 (convencido), EI02 (sorriso) | salta, gira no ar e cai de braços abertos para baixo (comemoração do pulo) |
| **JOG-I03** | Neymar | 10 · BRA | PELE-MORENA-CLARA · médio · queixo pontudo | Magro, laterais raspadas e topete descolorido, barbicha rala. Brincalhão, cai fácil (gag de rolar no chão). | EI02 (sorriso), EI12 (grito de medo/dor) | rola no chão segurando a perna; dança e faz coração com as mãos |
| **JOG-I04** | Mbappé | 10 · FRA | PELE-MARROM · médio · queixo medio | Cabeça raspada, orelhas marcadas, sorriso largo. Velocista. | EI02 (sorriso), EI05 (desdém) | para de braços cruzados e cara séria depois do gol |
| **JOG-I05** | Haaland | 9 · NOR | PELE-ROSADA · alto · queixo quadrado | Gigante, loiro de cabelo puxado para trás em coque, queixo quadrado. Grita ao marcar. | EI07 (grito), EI01 (neutro) | senta de pernas cruzadas e medita (pose zen) depois do gol |
| **JOG-I06** | Vini Jr. | 7 · BRA | PELE-MARROM-ESCURA-QUENTE · médio · queixo pontudo | Esguio, cabelo curto de twists, sorriso aberto. Dribla e dança. | EI20 (alegria), EI02 (sorriso) | dança na bandeira de escanteio |
| **JOG-I07** | Lamine Yamal | 19 · ESP | PELE-MORENA-CLARA · médio · queixo pontudo | Garoto magrelo, laterais raspadas e cachos no alto. Jovem prodígio, ar debochado. | EI04 (convencido), EI02 (sorriso) | corre com o dedo nos lábios e sorriso de lado |
| **JOG-I08** | Bellingham | 10 · ENG | PELE-MORENA · médio · queixo quadrado | Ombros largos, cabelo curto de linha reta, barba fina. Líder confiante. | EI04 (convencido), EI02 (sorriso) | abre os braços parado, peito estufado |
| **JOG-I09** | Salah | 10 · EGY | PELE-MORENA · médio · queixo medio | Black power cacheado e barba cheia escura. Sorriso calmo. | EI02 (sorriso), EI01 (neutro) | ergue um braço apontando para a torcida |
| **JOG-I10** | Kane | 9 · ENG | PELE-ROSADA · médio · queixo quadrado | Cabelo castanho curto repartido, rosto liso, cara séria. Artilheiro sem taça (gag). | EI01 (neutro), EI08 (constrangido) | corre com o punho fechado, sem sorrir |
| **JOG-I11** | Lewandowski | 9 · POL | PELE-CLARA · alto · queixo quadrado | Alto, cabelo curto castanho com franja de lado, barba por fazer, nariz longo. Frio e preciso. | EI01 (neutro), EI02 (sorriso) | faz um coração com as mãos ou aponta para o número |
| **JOG-I12** | Modric | 10 · CRO | PELE-ROSADA · baixo · queixo pontudo | Franzino, cabelo liso comprido até o queixo, repartido ao meio. Veterano calmo, maestro. | EI01 (neutro), EI02 (sorriso) | passe de trivela com a parte de fora do pé |
| **JOG-I13** | De Bruyne | 7 · BEL | PELE-ROSADA · médio · queixo medio | Ruivo de cabelo curto, sardas, barba ruiva por fazer. Reclama com os braços abertos. | EI18 (dúvida), EI07 (grito) | abre os braços reclamando do passe que ninguém entendeu |
| **JOG-I14** | Pelé | 10 · BRA | PELE-MARROM-ESCURA-QUENTE · médio · queixo medio | Lenda de 1970: cabelo preto bem curto, sorriso enorme. Soco no ar. | EI20 (alegria), EI02 (sorriso) | salta e dá um soco no ar |
| **JOG-I15** | Maradona | 10 · ARG | PELE-MORENA-CLARA · baixo · queixo largo | Lenda de 1986: baixinho e troncudo, cabelo preto encaracolado volumoso. Malandro. | EI04 (convencido), EI20 (alegria) | levanta a mão aberta com cara de inocente (gag da mão) |
| **JOG-I16** | Ronaldinho | 10 · BRA | PELE-MARROM · médio · queixo largo | Cabelo comprido cacheado com faixa, sorrisão de dentes grandes. Alegria e drible. | EI02 (sorriso), EI20 (alegria) | faz o 'hang loose' (polegar e mindinho) sorrindo |
| **JOG-I17** | Ronaldo Fenômeno | 9 · BRA | PELE-MORENA · médio · queixo largo | Lenda de 2002: cabeça raspada com o tufo triangular na frente, sorriso de dentes separados. | EI02 (sorriso), EI20 (alegria) | corre de braços abertos balançando o dedo |
| **JOG-I18** | Zidane | 10 · FRA98 | PELE-CLARA · alto · queixo quadrado | Lenda de 1998: careca no alto, laterais escuras curtas, nariz comprido. Elegante e sério. | EI05 (desdém), EI01 (neutro) | giro com a bola (roleta) e voleio |
| **JOG-I19** | Kaká | 8 · BRA | PELE-CLARA · médio · queixo pontudo | Cabelo castanho curto arrumado, sorriso de bom moço. Arrancada em velocidade. | EI02 (sorriso), EI01 (neutro) | aponta os dois braços para o céu |
| **JOG-I20** | Romário | 11 · BRA | PELE-MORENA-CLARA · baixo · queixo medio | Lenda de 1994: baixinho, cabelo preto curto encaracolado, ar de deboche. Mata no peito e finaliza de bico. | EI04 (convencido), EI02 (sorriso) | embala um bebê imaginário nos braços |

## Como trocar o elenco da referência pelos jogadores

O episódio de referência funciona com **papéis**. Use o mapa abaixo para escalar os jogadores nos mesmos papéis de comédia (e nas mesmas expressões-assinatura):

| Papel na referência | Quem faz no futebol |
|---|---|
| Apresentador sádico (PER-I01, EI02) | Narrador ou técnico original (criar), ou um jogador lendário como anfitrião (Pelé JOG-I14, Ronaldinho JOG-I16) |
| Convencido (PER-I03, EI04) | Cristiano Ronaldo JOG-I02, Romário JOG-I20, Maradona JOG-I15 |
| Desdém (PER-I02, EI05) | Zidane JOG-I18, Mbappé JOG-I04 |
| Grandalhão (PER-I07, EI20) | Haaland JOG-I05 |
| Brincalhão escandaloso (PER-I05, EI03) | Neymar JOG-I03, Vini Jr. JOG-I06 |
| Tímido calado (PER-I24) | Messi JOG-I01, Kane JOG-I10 |
| Reclamão (EI18, EI07) | De Bruyne JOG-I13 |
| Veterano sábio | Modric JOG-I12, Kaká JOG-I19 |
| Novato | Lamine Yamal JOG-I07 |

## Ainda não feito

- Poses de gesto (comemorações) e ciclos de corrida e chute: por enquanto as fichas mostram a pose parada de frente. O gesto de cada um está descrito na tabela para virar pose no motor.
- Vista de perfil e de costas (número nas costas).
- Elenco de apoio original: técnico, juiz, narrador, torcedor.
