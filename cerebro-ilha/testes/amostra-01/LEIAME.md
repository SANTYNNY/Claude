# Amostra 01: Neymar e o pênalti (estilo Ilha)

23 s, 1280×720, 30 qps, com som. Mostra o fluxo completo: roteiro com falas, decupagem com câmera do episódio, boca sincronizada pelo áudio, efeitos sonoros.

**Roteiro:** Neymar se apresenta ("Fala, galera! Hoje eu vou mostrar como se bate um pênalti perfeito") → corre e chuta → comemora antes da hora → a bola bate na trave e volta na cara dele → cai rolando ("Ai! Foi pênalti!") → "Calma... isso foi só o aquecimento" com cara de convencido.

**Limitações conhecidas:**
- Voz provisória: sintetizador em inglês (flite, do ffmpeg) lendo o texto escrito de forma fonética. Só serve para testar a sincronia da boca; no vídeo de verdade entra a voz gravada ou gerada pelo usuário.
- Boca escolhida pela intensidade e pelo timbre do áudio (`bocas()` em `amostra.py`), sem ferramenta de fonemas.
- Personagem em imagens inteiras do Gemini (sem boneco em peças): as poses deslizam e trocam a seco; braços e pernas ainda não se mexem separados.

Gerar de novo: `python3 amostra.py audio <pasta_quadros>` e depois `ffmpeg -framerate 30 -i <pasta>/q%05d.png -i <pasta>/trilha.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest amostra.mp4`.
