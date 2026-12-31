# As 25 técnicas no cenário do melaço: o que cada uma fez

Comparação foto a foto, com cada técnica desligada e ligada (as outras 24 ligadas):
- `tecnicas-01-06.jpg`, `tecnicas-07-12.jpg` e `tecnicas-13-18.jpg`: o quadro inteiro e um zoom do trecho que mais mudou.
- `antes-depois-25.jpg`: o vídeo como está (v4) e o vídeo com as 25 técnicas.

## Técnicas que mudam a imagem (1–18)
Mudança média por pixel no quadro em que a técnica mais aparece (0–255):

| Técnica | Mudança | Quadro |
|---|---|---|
| 5 Céu HDRI | 12,7 | colher |
| 18 Gradação de cor | 10,4 | onda |
| 8 Oclusão de ambiente | 9,1 | colher |
| 15 Profundidade de campo | 8,1 | colher |
| 11 Subsurface scattering | 6,4 | onda |
| 10 Refração | 6,0 | colher |
| 6 Luzes práticas | 5,4 | colher |
| 17 Bloom | 4,0 | onda |
| 1 Ruído procedural | 3,2 | tribunal |
| 14 Instâncias | 2,4 | onda |
| 16 Motion blur | 2,3 | onda |
| 13 Luz volumétrica | 2,2 | rua |
| 4 Rugosidade | 1,7 | tribunal |
| 3 Bump | 1,7 | tribunal |
| 12 Partículas | 1,2 | onda |
| 2 Normal maps | 1,2 | tribunal |
| 9 Reflexo planar | 1,2 | tribunal |
| 7 Sombras suaves | 1,1 | tribunal |

Nestes quadros quase não aparecem:
- **7 Sombras suaves:** quase não há borda de sombra nesses enquadramentos.
- **9 Reflexo planar:** já existia, e o chão molhado aparece pouco nesses quadros.

## Otimizações (19–25)
Medidas no render (swiftshader, 540×960):
- quadro "rua" = plano 8;
- quadro "calda" = plano 22.

| | Chamadas de desenho (rua / calda) | Triângulos (rua) | Tempo por quadro (rua / calda) |
|---|---|---|---|
| Todas as otimizações desligadas | 3744 / 3845 | 123 mil | 36,7 / 59,7 ms |
| Todas ligadas | 894 / 883 | 61 mil | 16,0 / 22,6 ms |
| **Ganho** | **−76%** | **−50%** | **2,3× a 2,6× mais rápido** |

Cada uma separada, com as outras ligadas:

**19 Frustum culling**
- Sem ela: 1907 chamadas e 44,7 ms. Com ela: 926 chamadas e 15,9 ms.
- É a que mais ajuda.

**20 Agrupamento de draw calls**
- 4595 peças paradas viraram 91 malhas.
- Sem ele: 1727 chamadas e 20,7 ms (rua). Com ele: 894 chamadas e 16,0 ms.
- Custo: guarda as peças originais para poder desfazer o grupo, então usa mais memória de malha.

**21 LOD**
- 87 peças redondas trocam de versão com a distância.
- Triângulos: 62,2 mil sem ele, 61,0 mil com ele (−2%). Ganho pequeno nesta cena.

**22 Luz pré-calculada**
- 54 lampiões viraram mapa de luz e as luzes reais saíram.
- Tempo: 19,2 ms sem ela, 15,9 ms com ela (rua). Também caem os programas de sombreamento.

**23 Reaproveitamento de objetos**
- Os passes de pós deixaram de criar cerca de 15 vetores por quadro: 359 → 344.
- O resto vem do código dos personagens e do clima, que não foi mexido.

**24 Quantização de malha**
- 8,2 MB a menos de memória de malha (normais em 8 bits, UVs em 16 bits).
- Ela compensa boa parte da memória extra do agrupamento.

**25 Tree shaking**
- Saíram as texturas que a cena não usa (aço e lama).
- O three.js passou de 603 KB para 531 KB e ficou embutido no arquivo.
- Página: 4,00 MB + 0,60 MB do CDN → 3,17 MB, e o render não depende mais da rede.

**Observação:** o tempo por quadro varia uns ±20% entre medições. As chamadas, os triângulos e a memória são exatos.
