# Acervo do Canetando

Todo material já usado nos vídeos e nas capas, organizado para reaproveitar. **Antes de pedir material ao usuário, procure aqui.**

- Índice para código e busca: `acervo.json` (arquivo, categoria, pessoa ou projeto, dimensão, se é transparente, duração).
- Miniaturas: `folhas/*.jpg` (uma folha por categoria).
- Para guardar algo novo: `python3 cerebro-futebol/7-motor/ferramentas/guardar.py <tipo> <arquivo> ...` (o índice e as folhas se atualizam sozinhos).

```
6-acervo/
├─ pessoas/<nome>/fotos/   fotos normais (alta resolução, com fundo)
├─ pessoas/<nome>/png/     recortes sem fundo (rembg u2net_human_seg), prontos para "recorte do tamanho da tela"
├─ escudos/                escudos de clubes, seleções e ligas (nome-do-clube.ext)
├─ logos/canetando/        logo do canal (usar no vídeo, nunca na capa)
├─ objetos/                ilustrações e objetos (gaiola, porta, chave, contrato...)
├─ animacoes/              animação de inscreva-se do usuário (fundo verde, usar com chroma)
├─ videos/trechos/         trechos de 6,5 s de cada lance ou entrevista já usado, com a marca d'água original intacta
├─ capas/<projeto>/        todas as capas feitas (aprovadas e alternativas)
├─ roteiros/<projeto>/     narração (txt/srt) e a lista de materiais de cada vídeo
├─ folhas/                 folhas de contato geradas
└─ acervo.json             índice
```

## Regras
- Nomes em minúsculas, sem acento, com hífen: `pessoas/vinicius-junior/`, `escudos/real-madrid.png`.
- Os vídeos de fonte inteiros (centenas de MB) **não** vão para o repositório. Guarde só os trechos usados, cortados com `ffmpeg -ss <ini> -t 6.5`. O link de onde baixar fica no `MATERIAIS.md` do projeto, em `roteiros/`.
- Trecho de canal de terceiro mantém a marca d'água inteira. Nunca corte nem tape.
- Recorte novo: `python3 -I <script rembg> u2net_human_seg entrada.jpg saida.png` (exemplo em `7-motor/LEIA.md`).
