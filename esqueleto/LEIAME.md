# Esqueleto 2D (rig de recorte)

Um boneco de ossos que anima os gestos e, depois, recebe as peças recortadas da imagem de um personagem. O personagem não muda: as peças só giram e se movem.

## Arquivos
- `esqueleto.js`: os ossos, a cinemática (FK) e o IK de braço ("mão na testa", "mão na boca do outro").
- `desenho.js`: desenha o esqueleto de teste (volumes simples, juntas laranja, rosto de conferência).
- `movimentos.js`: a linha do tempo dos 16 movimentos tirados do vídeo de referência do usuário.
- `index.html`: abre no navegador e mostra a animação em loop.
- `render.js`: render quadro a quadro em MP4.

## Como renderizar
```bash
node esqueleto/render.js esqueleto/saida/teste-movimentos.mp4 <pasta-com-quadros-de-referencia> 1280
```
A pasta de referência é opcional (01.jpg … 16.jpg, um quadro por movimento).

## Regras do rig
- Todo movimento usa uma curva V01–V17 (`cerebro/7-motor/ferramentas/curvas.js`): troca de pose V10, chegada/reação V04, olhar V07, ciclos V06, deslocamento V05.
- Ação sobreposta: antebraço, mão e cabeça chegam um pouco depois (`ATRASO` em `esqueleto.js`).
- Rosto: piscar seco (3 quadros) e boca de fala em 3 formas (fechada, meia, aberta), com troca seca. Na fase 2, cada forma vira um recorte.

## Fase 2: vestir com um personagem
Imagem pedida: corpo inteiro, de frente, braços afastados do corpo, pernas um pouco abertas, fundo liso.
Peças: cabeça (+ olhos abertos/fechados, 3 bocas), tronco, braço, antebraço, mão (aberta, punho, apontando), coxa, canela, pé.

## Kit de personagem (3 folhas)
`personagens/<nome>/kit.json` aponta para `corpo.jpg` (frente com braços afastados, perfil, 3/4), `rostos.jpg` (9 cabeças) e `maos.jpg` (6 formas de mão, esquerda e direita), com as juntas e os pontos de pulso e ponta de cada mão.
```bash
python3 esqueleto/ferramentas/recortar_kit.py esqueleto/personagens/<nome>
node esqueleto/render.js esqueleto/saida/teste.mp4 "" 1280 <nome>
```
- Fala: boca fechada → E → A → O (troca seca). Piscar: rosto de olhos fechados por 3 quadros.
- Cabeça: |giro| > 0,3 usa a vista 3/4, > 0,62 o perfil (espelhados conforme o lado). Falando, fica de frente.
- Mão com forma (aberta, punho, aponta, polegar, dedo, segura) troca a mão do corpo pela da folha, girada para o osso da mão.

## Corpo desenhado (só cabeça e mãos das folhas)
`corpo.js` desenha o corpo em vetor sobre um esqueleto de proporção mais realista (~4,9 cabeças): camisa listrada, calção, meias, chuteiras, braços e pernas sem emenda nas juntas. Das folhas, vêm só as cabeças (rostos, 3/4, perfil) e as mãos com forma.
```bash
node esqueleto/render.js esqueleto/saida/teste.mp4 "" 1280 <nome> desenhado
```
No navegador: `index.html?pele=<nome>&corpo=desenhado`.
