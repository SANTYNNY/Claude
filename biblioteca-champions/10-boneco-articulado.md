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
