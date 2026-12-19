# Neymar no túnel (animação das imagens enviadas pelo usuário)

Modo diferente do motor three.js: aqui as imagens pintadas que o usuário mandou são o cenário, e o Neymar é recortado da ficha dele.

- `imagens/`: imagens originais do usuário (estádio aéreo, placar, entrada do túnel, túnel, fichas do Messi e do Neymar)
- `build/recortes.py`: recorta frente, costas e busto triste da ficha (fundo transparente) para `recortes/`
- `build/animar.py`: câmera com as curvas V (V02, V05, V07, V08, V17), balanço de mão, FX (refletores, flashes, fumaça de sinalizador, poeira, clarão), relógio do placar correndo, ciclo de caminhada do Neymar, gradação de contraste. Teste: `python3 animar.py saida.jpg --quadros 100,400 --escala 0.5`
- `build/audio.py`: torcida, whoosh, cliques de câmera, passos com eco e música em Ré menor
- Montagem: `python3 animar.py video_sem_som.mp4 && python3 audio.py && ffmpeg -i video_sem_som.mp4 -i trilha.wav -c:v copy -c:a aac -shortest -movflags +faststart ../neymar-tunel.mp4`

Planos (30 s, 1920×1080): estádio aéreo → mosaico → gramado | placar (geral → torcida → placar 82:14–82:18) | jogadores entrando → boca do túnel → mergulho com clarão | túnel: Neymar vem pelo corredor → plano médio | close triste | de costas até o vestiário, entra na luz, fade.
