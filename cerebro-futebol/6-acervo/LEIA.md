# Acervo do Canetando

Todo material visual já usado nos vídeos e nas capas (sem os vídeos), organizado para reaproveitar. **Antes de pedir material ao usuário, procure aqui.**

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
├─ capas/<projeto>/        todas as capas feitas (aprovadas e alternativas)
├─ roteiros/<projeto>/     narração (txt/srt) e a lista de materiais de cada vídeo
├─ folhas/                 folhas de contato geradas
└─ acervo.json             índice
```

## Regras
- Nomes em minúsculas, sem acento, com hífen: `pessoas/vinicius-junior/`, `escudos/real-madrid.png`.
- **Vídeos não vão para o acervo** (nem fontes, nem trechos, nem o render final): cada vídeo fala de um assunto. Os links de onde baixar ficam no `MATERIAIS.md` do projeto, em `roteiros/`. A única exceção é a animação de inscreva-se (`animacoes/`), que entra em todo vídeo.
- Recorte novo: `python3 -I <script rembg> u2net_human_seg entrada.jpg saida.png` (exemplo em `7-motor/LEIA.md`).
