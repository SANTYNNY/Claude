# Teste: fundo realista (referências 11–13)

Só imagens; nenhum vídeo foi renderizado de novo.

- `antes-depois.jpg`: em cima, o fundo como está hoje; embaixo, com `fundoRealista()` (céu pintado, sol baixo, relevo, pinheiros, montanhas, poças) e 3 planos com lente aberta baixa. Os quadros são da Trégua de Natal e de Togo.
- `zoom.jpg`: dois pares em tamanho maior.

O código fica em `cerebro/7-motor/fundo-realista.js` e as regras em `cerebro/1-estilo/07-paleta-luz-texturas.md` seção G. Para usar num vídeo, chame no fim do arquivo da cena, por exemplo:

```js
fundoRealista({ceu:true, sol:true, grade:true,
  relevo:{trilhaD:{amp:.35, trilhaZ:0}},
  pinheiros:{envs:['trilhaD'], cor:'1e4a34'},
  montanhas:{trilhaD:-75}});
```

## Prévia em vídeo
- `previa-comparacao.mp4`: 8 s de Togo (planos 11–15) lado a lado em 3 colunas: o vídeo como está, a nova versão (fundo realista e corte no movimento com `u0`/`u1` nos planos 12–15) e a referência 11.
- `previa-quadros.jpg`: 4 quadros da prévia, um embaixo do outro.
