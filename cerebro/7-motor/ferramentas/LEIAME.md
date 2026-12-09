# Ferramentas de análise

Scripts usados para gerar esta biblioteca. Servem para analisar novos vídeos de referência (requer `opencv-python-headless numpy scikit-learn`).

- `analyze.py VIDEO NOME SAIDA`: lê **todos** os quadros e gera métricas por quadro, trechos/cortes, movimento de câmera, paleta por trecho, quadros-chave e folhas de contato (1 a cada 10 quadros).
- `exprsheet.py SAIDA.jpg "rótulo|video|quadro|x0|y0|x1|y1" ...`: monta uma folha de recortes (por exemplo, de expressões).
- `grab.py`: recortes de detalhe. `sample.py`: amostra a cor de um pixel.
