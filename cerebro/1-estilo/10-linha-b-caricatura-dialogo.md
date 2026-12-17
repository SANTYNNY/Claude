# Linha B: cartoon de caricatura com diálogo (análise da referência 07)

Fonte: `5-referencias/decupagem/07-neymar-barca-psg.md` (5.222 quadros medidos). Este documento descreve **como o vídeo enviado é feito**. Ele **não** substitui a `regra-do-estilo.md` (Linha A: molde de cabeça branca em cenário 3D) enquanto o usuário não decidir qual linha o canal de futebol vai usar.

## A fórmula em uma frase
Fato real do futebol → bastidor imaginado e engraçado, contado **só por diálogo** entre caricaturas dos jogadores, em clipes de 4 s com câmera lenta e contínua, formato horizontal.

## 1. Personagens
| Aspecto | Como é |
|---|---|
| Tipo | Caricatura semirrealista de pessoa real (estilo “animação adulta americana”): rosto reconhecível, não molde genérico |
| Proporção | Cabeça grande: ~1 : 3,5 do corpo sentado; ombros largos; mãos com 5 dedos e nós desenhados |
| Contorno | Preto quase puro (`#0c0d0c`–`#161612`, levemente quente), ~4 px em 1080p no rosto e silhueta, linhas internas mais finas (rugas, orelha, nariz) |
| Sombreado | Cel shading de 2 tons na pele e roupa + um leve rubor em degradê nas bochechas/nariz; barba e cabelo com textura de traço (hachura) |
| Olhos | Íris castanha com brilho, pálpebra desenhada; **sobrancelhas grossas fazem a atuação** (tristeza = pontas internas para cima) |
| Traços que identificam | Cabelo (topete loiro cacheado / corte lateral), barba (castanha / ruiva), tatuagens nos braços e pescoço, brinco, corrente, número da camisa |
| Figurino por cena | Uniforme do clube (campo, vestiário) → roupa de casa (camiseta branca + corrente / moletom preto) → uniforme do clube novo |
| Atuação | Pequena e constante: piscar, respirar, olhar de lado, coçar a testa, tapar a boca, cochichar com a mão, apontar. Nada de pulos ou exagero de “squash & stretch” |

## 2. Cenário
- **Pintura digital 2D detalhada com profundidade de campo** (fundo desfocado, personagem nítido). Não é 3D renderizado e não tem contorno preto no fundo.
- Abertura (0–8 s) quase fotográfica (estádio aéreo e telão) e depois tudo vira cartoon.
- Lugares: estádio à noite → túnel → vestiário → mansão ao pôr do sol → sala com videogame → CT de treino de dia. Cada lugar com **luz própria e paleta própria**:

| Cenário | Paleta medida (do mais ao menos presente) |
|---|---|
| Estádio à noite | `#2c3b4d` `#1a2228` `#556750` `#ba977a` `#874638` `#dde1e2` (azul-noite, gramado, pele, grená) |
| Vestiário | `#251a13` `#7a4e3b` `#4d3727` `#23334b` `#9e7e5f` `#d0a178` (madeira quente, luz de teto amarela) |
| Mansão pôr do sol | `#564f32` `#9a766f` `#c78f75` `#d4b597` (lilás, rosa, dourado) |
| Sala à noite | `#4d4a45` `#212423` `#7c7165` `#cba076` `#e4e3dc` (cinza + abajur quente + LED azul) |
| CT de dia | `#273742` `#78874f` `#cee2e6` `#8dc2df` (céu azul, gramado, montanhas) |

- Brilho médio sobe ao longo do vídeo (50 → 140): começa escuro/triste, termina claro/dia nova fase. A luz conta a história.

## 3. Câmera
- **Um movimento por plano, lento e contínuo, sempre suavizado** (entra e sai devagar): push-in de 7–20 % em 4 s (o mais comum, em fala e emoção), pull-out de 10–40 % (abrir lugar ou fechar piada), drone aéreo descendo na abertura.
- Enquadramentos usados: aéreo, plano geral, dois-planos (o mais usado no diálogo), plano médio frontal, perfil, over-the-shoulder, plano detalhe (campainha, celular), close (óculos).
- Corte sempre seco. Um único chicote (0,22 s) para pular de ação.

## 4. Boca e voz
- Sincronia labial por IA, contínua: abertura proporcional ao volume da sílaba, lábio inferior e queixo se mexem, dentes de cima aparecem nas vogais abertas, fecha em m/p/b.
- Atraso medido: boca ~0,25 s atrás do início da palavra (aceitável; o nosso deve ficar ≤ 0,1 s).
- Quem ouve: boca fechada, olhos em quem fala, pisca.
- Vozes diferentes por personagem, gíria brasileira (“parceiro”, “irmão”, “vixi”, “cara”).

## 5. Som
- Sem narrador e sem música dominante: ambiente de cada lugar (torcida, eco do túnel, carro, campainha, som do videogame, pássaros) e as falas na frente (−15 a −20 dB RMS nas falas, −30 a −40 nos silêncios).

## 6. Ritmo
- 26 planos em 87 s (17,9 cortes/min; média 3,35 s). Planos de 4 s quando não há fala; aparados na fala quando há.
- 20 s iniciais sem palavra nenhuma (gancho visual), depois uma fala a cada ~3 s.

## 7. Como produzir (no nosso fluxo)
1. **Folha de personagem fixa** (frente, 3/4, perfil, 6 expressões) de cada caricatura, gerada uma vez e usada como referência em todos os planos.
2. **Uma imagem-base por cenário** (mesma para todos os planos da cena; só muda enquadramento/câmera). Isso corrige o maior erro do original (vestiário diferente a cada plano).
3. Cada plano: imagem inicial (personagem + cenário) → clipe de 4–5 s por IA com o movimento de câmera pedido.
4. Vozes (ElevenLabs ou gravadas) → sincronia labial por IA sobre o clipe.
5. Montagem com corte seco, som ambiente por cenário e conferência contra esta referência (folha de contato + medidas).

## 8. Cuidados (direito de imagem e marca)
- Caricatura de jogador real em sátira é comum no YouTube, mas: deixar claro que é **ficção/humor** (aviso na descrição e no começo), não pôr na boca deles nada difamatório nem crime, e não fingir que é fala real.
- **Evitar escudos e logos reais** (Nike, escudo do clube, patrocinadores, Champions): usar cores do clube com escudo genérico. Reduz risco de reclamação de marca e de desmonetização.
