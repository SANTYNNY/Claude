# Biblioteca de treinadores (estilo Champions 2D)

Treinadores do elenco no mesmo traço 2D chapado dos jogadores (`prompts-elenco-2d.md`):
- contorno fino escuro;
- cel shading de 2 tons;
- rosto sempre por cima da gola.

São caricaturas nossas: nunca copie a arte de outra série. Escudo de clube pode; patrocínio e marca de fornecedor, nunca.

## Índice

| Treinador | Pasta | Tem | Falta |
|---|---|---|---|
| Luis Enrique | `luis_enrique/` | cabeça e suéter em pé (4 vistas); sentado relaxado (4 vistas); 8 expressões; 8 bocas | agasalho Barça 2017 e PSG; terno de coletiva; gestos |

Arte antiga (estilo anterior) continua em `elenco/luis_enrique/`. Use a pasta daqui nas cenas novas em 2D.

## Organização de cada pasta
- `folha_cabeca.jpg` e `vistas_cabeca/<nome>_cabeca_{frente,tres_quartos,lado,costas}.png`
- `corpo_<roupa>.jpg` e `vistas_<roupa>/<nome>_<roupa>_{...}.png`
- Recorte de 4 vistas: `python3 ferramentas/recortar_vistas.py <folha> <pasta_saida> <prefixo>`
- Recorte de folha com fundo verde (expressões, bocas, gestos): `python3 ferramentas/recortar_verde.py <folha> <pasta_saida> <prefixo> <nome1,nome2,...>`, com os nomes na ordem de leitura

## Pacote de prompts de treinador novo (Gemini)
Comece cada prompt pelo bloco de estilo de `prompts-elenco-2d.md` e troque `<TREINADOR>` pela descrição física (cabelo, barba, formato do rosto, idade). Peça sempre:
- fundo verde liso;
- 4 vistas lado a lado (frente, 3/4, lado, costas);
- mesma escala, sem texto.

1. **Cabeça (4 vistas).** "Folha de personagem 2D chapado de <TREINADOR>, só cabeça e pescoço, expressão neutra, contorno fino escuro, cel shading de 2 tons."
2. **Corpo em pé, roupa do dia a dia** (suéter ou camisa social).
3. **Corpo em pé, agasalho do clube.** Cor e escudo do clube, sem patrocínio nem marca.
4. **Corpo em pé, terno de coletiva.**
5. **Sentado** (banco de reservas ou mesa de coletiva) em 4 vistas.
6. **Gestos de beira de campo:**
   - braços cruzados;
   - apontando;
   - mãos na cabeça;
   - aplaudindo;
   - gritando com a mão na boca.
7. **Expressões de frente:**
   - neutro;
   - sério;
   - bravo;
   - surpreso;
   - sorrindo;
   - preocupado.
8. **Bocas:** A, E, O, M/B/P, F/V, fechada e sorriso.
