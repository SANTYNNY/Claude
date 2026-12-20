# cachorro-tosa — "Raspar o cachorro no calor?"

Criado a partir de `onoda` com `cerebro/7-motor/novo_projeto.py`. Roteiro: `roteiros/10-raspar-cachorro-no-calor.md`. Narração: `audio/narracao.mp3` (70,6 s).

- Cenários: CEN-71 pet shop, CEN-72 calçada no sol, CEN-73 corte da pelagem, CEN-74 sala de casa.
- Elenco: Thor e as raças no **molde de 4 patas** (`quad:true`, `cerebro/7-motor/cachorro-4-patas.js`) e Rê, a tosadora (molde humano).
- Fundo com `realce.js`. Gradação final no ffmpeg: `curves=all='0/0 0.25/0.16 0.5/0.37 0.75/0.65 1/0.95',eq=saturation=1.12`.

Refazer:
```
python3 build/roteiro.py && python3 build/montar.py
python3 build/audio.py audio/narracao.mp3
```
Render: um processo por plano (`node build/render.js ../index.html <pasta> <quadros> 1080 1920 <plano>`, 4 em paralelo), depois ffmpeg com a gradação acima e `build/trilha.wav`.

Comparação com os originais (`comparacao.jpg`): brilho 0,541, saturação 0,430, contraste 0,195, nitidez 0,048, 25 cortes/min. Nenhuma medida FORA.
