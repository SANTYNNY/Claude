# CH-RIG · Boneco articulado de corpo inteiro (2.5D, escala real)

Código: `videos/saida-neymar/build/boneco.py`. Fichas de cada personagem ficam em `videos/saida-neymar/fichas/`.

## O que faz
1. **Analisa o corpo inteiro.** Parte da arte de frente, com os braços abaixados, que é o molde de todo o elenco. Pelo contorno acha as juntas: pescoço, ombros, cotovelos, pulsos, pélvis, quadris, joelhos e tornozelos. Recorta 10 partes (cabeça, tronco, braço, antebraço+mão, coxa, canela+pé), com sobra redonda nas juntas para não abrir fresta.
   - Ficha `<nome>_juntas.jpg`: juntas, ossos e partes coloridas.
2. **Esqueleto em metros.** O boneco tem 2,0 m em pé, com a cabeça grande de desenho. A pose dá a direção de cada osso e a cinemática direta põe as juntas no mundo 3D. Isso funciona com a mesma câmera do cenário three.js.
3. **Cada osso é projetado pela câmera.** A parte 2D é esticada entre as duas juntas projetadas:
   - osso que aponta para a câmera encurta, como a coxa de quem está sentado;
   - a largura segue a distância;
   - a ordem de desenho segue a profundidade.
4. **Física de tamanho.** `altura_pelvis_sentado()` põe a pélvis na altura exata para o pé tocar o chão. Os móveis são feitos nessa escala:
   - sofá com assento a 0,40–0,44 m e profundidade igual à coxa;
   - cama a 0,5 m.

   A sombra de contato fica sob os pés e sob o corpo, no assento.
5. **Cabeça do busto por cima.** A cabeça do corpo é trocada pela do busto, para manter a boca falando, as expressões E.. e as piscadas.
6. **Roupa.** `recolore()` troca o uniforme por outra roupa e mantém o traço e o sombreado; listras, número e escudo somem.

## Poses prontas (`POSES`)
`em_pe`, `sentado`, `sentado_largado`, `sentado_pensativo`, `mao_na_cabeca`, `maos_na_cabeca`, `bracos_cruzados`, `apontando`, `comemorando`, `deitado` e `deitado_relax`.

O deitado usa `roll=90` no esqueleto. As poses se misturam com `mistura(p1, p2, k)`, com `k` saindo de uma curva V10/V11. O gesto do roteiro levanta o braço do lado do outro personagem nas palavras de ênfase.

## Regras de câmera com o boneco
- **Sentado de frente, na altura dos olhos, não convence:** a coxa some e parece que está em pé. Para o plano de dois no sofá, use ângulo de 3/4, como nos seriados, com a câmera na altura de quem está em pé (1,6 m) olhando para baixo.
- **Closes:** cintura para cima.
- **De costas** (por trás do sofá): use o busto de nuca (`<quem>_casual_costas.png`) posto no pescoço do esqueleto. O encosto, na camada `fg`, cobre o resto.

## Limites conhecidos
- Só existe a arte de frente. De lado e de costas (corpo inteiro) ainda não há arte: pedir ao gerar personagens novos.
- O Clóvis, de jaqueta com o braço colado ao corpo, leva um pedaço da jaqueta quando levanta o braço.
- Personagem novo: arte de corpo inteiro de frente, braços abaixados e afastados do tronco, pernas paralelas. Depois rodar `python3 ficha_boneco.py <nome>`.

## Correções obrigatórias do boneco (valem para todas as cenas, atuais e futuras)
O corpo continua sendo a **arte desenhada** do personagem: o estilo não muda. `videos/saida-neymar/build/boneco.py` já aplica estas regras sozinho:
1. **Perna apontada para a câmera.** Quando a coxa ou a canela fica encurtada na tela (sentado de frente, deitado na direção da câmera), esticar a arte gerava um "calção de aba" achatado. Agora esse pedaço é redesenhado em volume (cápsula), com as mesmas cores da arte (calção, pele, meião, chuteira), 2 tons e o mesmo contorno escuro. Limites: coxa abaixo de 97% do comprimento, canela abaixo de 80%.
2. **Ombro sem aba.** Acima da junta do ombro, o tronco fica com o ombro arredondado. A manga inteira vai com o braço, que leva só uma bola acima da junta. Ao girar o braço, não sobra pedaço de camisa reto nem manga pendurada.
3. **Contorno no corte.** O corte entre tronco e braço ganha o mesmo traço da arte (o pescoço fica sem risco).
4. **Cabeça do busto só até o pescoço.** A gola e os ombros são sempre os do corpo, para não aparecer a camisa do busto por cima.

Conferência antes de usar um personagem novo: rode `python3 ficha_boneco.py` e olhe `fichas/<nome>_poses.jpg` (em pé, sentado, pensativo, braços cruzados, mãos na cabeça, apontando, comemorando, deitado). Nenhuma pose pode mostrar aba, fresta ou pedaço solto.

## Princípios de movimento (como aplicar no boneco)
Base de toda animação de personagem no estilo Champions. O corpo continua sendo a arte desenhada; os princípios só mudam **as juntas e o tempo**.

1. **Linha de ação.** Antes de posar as juntas, defina uma curva única de cabeça → quadril. No boneco: incline `tronco` e `cabeca` para o mesmo lado (arco em C) ou em sentidos opostos (arco em S). Evite a pose "reta e simétrica", com os dois braços iguais.
2. **Articulações e proporções.** Os ângulos ficam sempre dentro do limite: o joelho e o cotovelo dobram para um só lado, e o ombro não sobe acima da orelha. O comprimento dos segmentos não muda: só a projeção encurta, e a correção 1 cuida do volume.
3. **Poses-chave e intermediárias.** Primeiro as 2 ou 3 poses que contam a ação (`POSES`). As intermediárias saem da `mistura` com uma curva V (troca de pose V10, gesto V05, chegada V04), nunca linear. Para sentar, use as folhas `vistas/sentado*.png` como poses-chave de referência.
4. **Peso, equilíbrio e antecipação.**
   - Todo gesto grande começa com um contra-movimento curto (2 a 4 quadros) na direção oposta.
   - Ao terminar, o corpo assenta, com leve passagem e retorno (V09).
   - Sentado, o peso fica no quadril: ombros e cabeça "afundam" 1 a 2% ao relaxar.
5. **Coordenação de membros.** As partes não chegam juntas: o tronco lidera, o ombro segue 1 a 2 quadros depois, o antebraço e a mão 2 a 3 quadros depois (sobreposição). Braços e pernas opostos se compensam, e a cabeça olha antes de o corpo virar (V07).

## Bases sentadas (elenco)
`elenco/<jogador>/folha_sentado.jpg` e `folha_sentado_relaxado.jpg`, recortadas em `vistas/sentado_{frente,tres_quartos,lado,costas}.png` e `vistas/sentado_relaxado_*.png`. Já existem para **Messi** e **Neymar** (roupa casual). O recorte usa `ferramentas/recortar_vistas.py`, que separa por desenho conectado: um braço apoiado que invade a coluna vizinha não junta duas vistas.

## Correções de encaixe (v4 do "Adeus do Camisa 11")

Bugs vistos na v3 e a regra que os corrige (código em `videos/saida-neymar/build/boneco.py`):

1. **"Outro corpo saindo do corpo" no close.**
   - **Causa:** o busto inteiro (cabeça, ombros e camisa) era colado por cima do esqueleto, e os dois troncos não batiam.
   - **Regra:** um corpo só. No close, desenha-se o esqueleto com a cabeça do busto. Do busto entram só a cabeça e o pescoço (`so_cabeca_e_pescoco`).
2. **Luz de recorte (rim light).**
   - **Causa:** ela pintava uma faixa clara deslocada na borda do personagem, o que também parecia um segundo contorno.
   - **Regra:** desligada. No estilo Champions o personagem não tem sombreado próprio: a luz vem só da gradação da cena (09-paleta).
3. **Pescoço.**
   - **Causa:** a emenda entre a cabeça do busto e o tronco do corpo aparecia.
   - **Regra:**
     - abaixo do pescoço, o busto guarda só pele, sem gola nem camisa;
     - o pescoço do busto é alargado linha a linha até a largura do pescoço do corpo;
     - a pele do pescoço e do decote do tronco é repintada na cor chapada do pescoço da cabeça (`tronco_com_pescoco`);
     - a base do busto some num degradê curto.
4. **Braço que sobe.**
   - **Causa:** o braço girava por cima do ombro e deixava a aba da manga solta.
   - **Regra:**
     - braço caído (até cerca de 30° da vertical): vai na frente do tronco, e a manga cobre o corte;
     - braço levantado ou aberto: vai atrás do tronco e "sai de dentro da manga";
     - o risco da lateral do tronco só aparece no lado em que o braço saiu.
5. **Ampliação.**
   - **Causa:** peças ampliadas mais de 1,15× ficavam borradas.
   - **Regra:** essas peças usam a versão nítida 3× (`nitida`), com bicúbica em alfa pré-multiplicado, cor achatada por filtro bilateral (mais desenho animado) e borda do recorte firme.
6. **Roupa recolorida.**
   - **Causa:** o escudo, o número e o patrocínio da camisa original ficavam como manchas.
   - **Regra:** o miolo do peito vira camisa lisa.

Teste rápido de poses (em pé, andando, braços cruzados, apontando, comemorando, sentado, mão na cabeça e close): `python3 <script de teste>` com `ep3_base.boneco` e `ep3_base.close` num fundo liso. Confira o pescoço e os ombros em close antes de renderizar.
