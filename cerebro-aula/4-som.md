# Som

Medido separando voz e fundo do vídeo de referência (Demucs) e lendo o espectro (`referencia/espectros/`).

## O que a referência faz
1. **Narração contínua**, silêncios cortados (196 palavras/min). A voz domina: −17,8 dBFS.
2. **Trilha o tempo todo**, cerca de **17 dB abaixo da voz**, ~122 BPM, Ré maior, eletrônica leve (graves + pluck/sinos).
3. **A trilha conta a história**:
   - gancho com música alegre e melodia;
   - **corte seco da trilha** no "PROBLEMA" (0:09,2–0:10,3);
   - só grave pulsando durante o problema (tensão, sem melodia);
   - **riser** (subida de ruído) em 0:22 antes do "mas relaxa";
   - música nova na virada;
   - depois, **troca de trilha a cada "próximo passo"** (0:34, 0:51, 1:05, 2:09, 3:08, 4:05, 5:10, 6:29, 6:47, 7:43);
   - cortes de ~1 s na trilha antes de frases fortes.
4. **Poucos efeitos sonoros.** Só 3 % das transições têm efeito audível. Whoosh/impacto aparecem nas viradas de bloco; o resto é só trilha + voz.
5. Volume final −14 LUFS.

## Biblioteca (`sons/`, gerada por `motor/sons.py`, sem direitos autorais)

| Código | Arquivo | Uso | Automático em |
|---|---|---|---|
| SFX-01 | `whoosh` | troca de cena com empurrão, só quando pedida (`sfx:'whoosh'`) | — |
| SFX-02 | `whoosh-curto` | cartão/elemento voando | — |
| SFX-03 | `riser` | 1,6 s subindo, termina na virada | — |
| SFX-04 | `impacto` | grave + estalo (palavra gigante só com `sfx:'impacto'`) | `ent: orbe` |
| SFX-05 | `clique` | clique do cursor | cliques do `cursor` |
| SFX-06 | `pop` | ícone/selo aparecendo | — |
| SFX-07 | `digitar` | teclas (use pouco) | — |
| SFX-08 | `ding` | sucesso / ✓ | — |
| SFX-09 | `brilho` | cintilar do feixe | `ent: feixe` |
| SFX-10 | `contador` | número subindo | — |
| SFX-11 | `erro` | ✗ vermelho | — |
| TRI-01 | `trilha-animada` | gancho, virada, passos | — |
| TRI-02 | `trilha-neutra` | explicação longa | — |
| TRI-03 | `trilha-tensao` | problema / dor | — |
| TRI-04 | `trilha-aula` | **padrão para aula**: lo-fi calmo, 82 BPM, piano elétrico, baixo macio, bateria escovada | aula inteira |
| TRI-05 | `trilha-aula-calma` | o mesmo sem bateria | trechos de história/"antes" |
| TRI-07 | `trilha-abertura` | **abertura de aula (as duas edições)**: vinheta animada, 108 BPM em Mi maior, subida no 1º compasso, impacto, palmas, arpejo brilhante | gancho e fecho de toda aula |
| TRI-06 | `trilha-grid2` | **edição grid2**: 130 BPM em meio-tempo, pad Am F C G, sub-baixo, bateria macia, filtro em 5,2 kHz | aula grid2 (some no miolo) |
| SFX-12 | `whoosh-chicote` | whoosh da transição chicote (TR2-01), entra sozinho no mixador | cada chicote do grid2 |
| SFX-13 | `dinheiro` | ka-ching curto + moedas | efeito FX `dinheiro` (automático) |
| SFX-14 | `views` | tique de contador com brilho | efeito FX `views` (automático) |
| SFX-15 | `escrever` | lápis no papel | cada linha do caderno (L26, automático) |

**Aula narrada (24/12/2026):** comece com TRI-07 `abertura` (≈ −14 dB) no gancho — não use mais a `animada` aqui — e no resto da aula deixe TRI-04 `aula` bem baixinha (≈ −30 dB); no fecho, a `abertura` volta (≈ −13 dB). Antes: TRI-01 `animada` (≈ −15 dB) no gancho e passe para TRI-04 `aula` bem baixa (≈ −30 dB) com troca longa (`xf:3`, em s, no item da trilha que entra); no fim, a animada volta sozinha. Antes: TRI-04/05 a **−25 dB** da voz (pedido do usuário: música "de boa, pra aula, e baixa"). As trilhas animada/tensão (122 BPM) ficam para vídeos de ritmo de anúncio.

As trilhas sintetizadas funcionam, mas são simples. Para ficar no nível da referência, troque por faixas livres de direitos (mesmo clima, ~120 BPM): no roteiro, `som.trilhas[].arquivo`.

## No roteiro
```js
som:{
  trilhas:[{t:0,nome:'animada'},{t:9.2,nome:'tensao'},{t:23.6,nome:'animada'},{t:36,nome:'neutra'}],
  cortes:[{t:9.2,dur:1.1}],            // drop antes do "PROBLEMA"
  sfx:[{t:21.9,nome:'riser',db:-14}],  // extras; o resto sai das transições
  auto:true
}
```
`db` é relativo à voz (trilha padrão −17 dB). `mixar.py` normaliza o resultado a −14 LUFS.


## Certo e errado automáticos (24/12/2026)
Todo selo verde (✓) das cenas `icones`, `estilos` e `cartoes` toca `ding` (−21 dB) e todo selo vermelho (✗) toca `erro` (−20 dB) no momento em que aparece. `arrastar` toca `pop` quando o arquivo cai e `yttransc` toca `clique` ao abrir a transcrição. Para desligar numa aula: `som:{selosSom:false}`.
