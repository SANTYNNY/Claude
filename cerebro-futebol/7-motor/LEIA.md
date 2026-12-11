# Motor do estilo Canetando

Código que fez o vídeo aprovado do Haaland e as capas. Para começar um vídeo novo:

```bash
python3 cerebro-futebol/7-motor/novo_projeto.py <nome-do-projeto>
```

O comando cria `videos-futebol/<nome>/` já com o motor. Depois:

1. **Narração** em `narracao/narracao.mp3` → `python3 cerebro-futebol/7-motor/ferramentas/transcrever_palavras.py narracao/narracao.mp3 palavras.json "Nomes, Próprios"`.
2. **Materiais:** procure primeiro em `cerebro-futebol/6-acervo/` e peça ao usuário só o que faltar. Vídeos vão em `fontes/V01.mp4...`, fotos e escudos em `imagens/`.
3. **Recortes PNG** em `recortes/` → `python3 -I cerebro-futebol/7-motor/ferramentas/recortar.py u2net_human_seg imagens/F01.jpg recortes/F01.png`.
4. **Planos:** copie `exemplo_video_completo_haaland.py` para `video.py` e troque `PLANOS` (cada plano tem nome, início e fim tirados das palavras). Os planos do exemplo servem de cardápio: há um de cada técnica.
5. **Teste em quadros soltos:** `python3 video.py recortes saida/teste.mp4 12.0,48.5,90.0` gera JPGs desses tempos.
6. **Render** em 4 partes: `python3 video.py recortes saida/p0.mp4 parte:0:3630` (e assim por diante), depois `concat`.
7. **Som:** `python3 video.py recortes saida/eventos.json eventos` → `python3 audio_completo.py saida/eventos.json saida/audio.wav`. Ajuste antes `BLOCOS`, `CORTES`, `IMPACTOS` e `DUR`. Rode da pasta do projeto.
8. **Junção** com `-af volume=-3dB`, crf 23, `+faststart`. Confira com `ebur128` (−14 LUFS) e uma folha de contato.
9. **Guarde no acervo** as imagens, PNGs, escudos, capas e o roteiro (ver `6-acervo/LEIA.md`). Vídeos de ilustração não se guardam; os nossos vídeos prontos ficam em `saida/`, em partes de até 95 MB.

## Arquivos
| Arquivo | O que tem |
|---|---|
| `modelo/motor_colagem.py` | Base: curvas, `grade()` com vinheta e desfoque de borda, texturas de papel, câmera da colagem (`mesa`, `caminho`, `por`) e todos os elementos (adesivo, gigante, máquina, post-it, polaroid, carimbo, tarja, marca-texto, risco, círculo, vídeo colado, luz vazada, flash, zoom blur), além dos planos de exemplo da prévia de colagem |
| `modelo/motor_hibrido.py` | Modo REAL e recorte gigante: `cheio`, `cortes`, `legenda`, `grande`, `subir`, a logo (`acabar3`), animação de inscreva-se, planos do primeiro minuto |
| `modelo/exemplo_video_completo_haaland.py` | Vídeo inteiro (8:04): cache leve, registro de eventos de som, `fcheia`, `cena`, `texto_tela`, `caixas`, `vertical`, `celular`, `botao_comente`, `C_fim` e ~100 planos de exemplo |
| `modelo/audio_previa.py`, `audio_previa_v2.py`, `audio_completo.py` | Trilha sintetizada por clima, ducking, cortes de silêncio, SFX (tecla, papel, toque, carimbo, caneta, brilho, whoosh, impacto, riser), −14 LUFS |
| `capas/` | Capas: `capa_base.py` (texto, recorte, contorno de luz, escudo rachado), `capa_estilos_def.py`, `capa_muniz_gustavo.py` (seta e círculo à mão, frase minúscula, tela dividida) e as capas do Musiala |
| `ferramentas/` | `gerar_acervo.py`, `guardar.py`, `recortar.py`, `transcrever_palavras.py`, `montar_acervo_haaland.py` (exemplo de como o acervo foi montado) |

Os caminhos das fontes (`../tipografia`) e da logo (`imagens/LOGO_canetando_extraida.png`) já batem com a estrutura que o `novo_projeto.py` cria.
