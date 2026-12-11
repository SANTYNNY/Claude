# 01 · Formato, proporções e layouts de tela

## Formato técnico medido

| Vídeo | Resolução | Quadros/s | Áudio | Bitrate de vídeo |
|---|---|---|---|---|
| L1, L2 (longos com apresentador) | 1280×720 (baixado em 720p; o original provavelmente é 1080p) | 60 | AAC 44,1 kHz estéreo | ~2,5–3,1 Mb/s |
| E1, E2, E3 (amostras de edição) | 1920×1080 | 24 | AAC 44,1 kHz estéreo | ~8,2 Mb/s |

**Regra:** entregar em **1920×1080, 16:9**. Use **24 qps** nas peças de motion graphics e lances (dá a cadência "cinema" dos flashes de 3 quadros) e **30 ou 60 qps** quando houver apresentador gravado em câmera.

## Áreas da tela (medidas nos quadros-chave, em % da largura × altura)

```
┌──────────────────────────────────────────────────────┐
│                                      [MARCA] 86–96% x│  ← FMT-04: canto sup. direito, 4–8% y
│   ZONA DE TÍTULO GIGANTE (TXT-03): 5–30% y            │
│                                                      │
│          SUJEITO / RECORTE no centro (35–65% x)      │
│                                                      │
│   ZONA DE LEGENDA (TXT-01/07): 80–95% y, centralizada│
└──────────────────────────────────────────────────────┘
```

- **Legenda do gancho (TXT-01):** centralizada, linha de base a ~88% da altura, altura das letras ~8% da tela.
- **Caixa amarela de fato (TXT-07):** centralizada ou levemente à direita, base a ~93–96% da altura.
- **Barra de nome (TXT-09):** terço inferior, centrada no sujeito, base a ~95%.
- **Títulos gigantes (TXT-03):** ocupam 80–100% da largura, na faixa de 5–35% da altura, **atrás** do recorte.
- **Margem de segurança:** nada importante fora de 3–97% em x e 4–96% em y.

## Layouts recorrentes (FMT)

| Código | Nome | Onde aparece | Descrição |
|---|---|---|---|
| `FMT-01` | Tela cheia de transmissão | E3, L1, L2 | O vídeo do jogo ocupa 100% da tela. Recorte e zoom para tirar placar e logos quando possível |
| `FMT-02` | Apresentador centralizado (facecam) | L1, L2 | Apresentador no centro, microfone de braço entrando pela direita, cenário cheio de objetos de futebol atrás. Dois enquadramentos: médio (ombros e mãos) e close (rosto e microfone) |
| `FMT-03` | Card de vídeo com borda branca arredondada sobre fundo preto | E1 (3:31–3:43), E2 (2:28) | Vídeo ou foto em moldura branca de cantos arredondados, com sombra/brilho branco, sobre fundo preto/cinza escuro com partículas. Às vezes dois cards lado a lado ligados por linha branca |
| `FMT-04` | Marca d'água do canal | todos | Texto branco pequeno no canto superior direito (~6–8% da largura), sempre presente nas peças editadas. Nos longos, a marca não aparece; o apresentador é a marca |
| `FMT-05` | Tela preta de título de capítulo | L1, L2, E1 | Fundo preto com grade fina cinza; título branco grande centralizado + subtítulo amarelo menor embaixo |
| `FMT-06` | Composição em camadas (motion graphics) | E1 | Fundo (estádio P&B/escuro) + palavra gigante + recorte do personagem + elementos (escudos, troféus, fotos) + marca |
| `FMT-07` | Quadro tático em perspectiva | E2 | Campo desenhado em vista de cima inclinada, câmera virtual se movendo |
| `FMT-08` | Tela de encerramento (end screen) | L1, L2 | Últimos ~20 s: fundo cinza-escuro com área vermelha à direita, "INSCREVA-SE AGORA!", círculo para o botão do canal, retângulo "VÍDEO NOVO" e "@canal" com ícones de redes |
| `FMT-09` | Captura de tela (print) | L1, L2 | Print de notícia, de mensagem no celular, de placar do Google, de página do YouTube, sobre fundo escuro com grade ou sobre o próprio jogo desfocado |

## Proporções dos elementos

- **Recorte de pessoa (GFX-01):** ocupa 60–95% da altura. Quando é "cabeção" (GFX-02), a cabeça ocupa 50–70% da altura.
- **Contorno branco do recorte:** ~0,6–1% da altura da tela (6–10 px em 1080p), com brilho branco suave de mais ~1–2%.
- **Bolinhas de jogador no quadro tático (GFX-12):** diâmetro ~9–12% da altura em close e ~4–5% com o campo inteiro; borda branca de ~8% do diâmetro.
- **Polaroid / foto com moldura (GFX-04):** moldura branca de ~2–3% da largura da foto, inclinada 2–8°.
