# 04. Movimentos (personagens e câmera)

## A. Movimento dos personagens

Os bonecos são "recortes" (cut-out): o corpo inteiro é um cartão que **desliza, gira e balança** no espaço 3D. Braços e pernas (traços) mudam de pose em poucos quadros.

| Código | Movimento | Como é feito | Exemplo |
|---|---|---|---|
| M01 | **Respiração/idle** | Leve sobe e desce do corpo e da cabeça (1–3% da altura) | Quase todo personagem parado |
| M02 | **Caminhada** | Pernas de palito alternam em tesoura, o corpo quica levemente, o cartão desliza pelo chão | Preso entrando na cela, chefe à noite |
| M03 | **Gesto de braço** | O braço vira para cima e aponta com o dedo ou a bolinha da mão; segura objeto | Diretor "dedo para cima", cientista com cronômetro |
| M04 | **Inclinar/curvar** | O cartão inteiro inclina 10–20° | Chefe se inclinando na janela do carro, golpista mancando |
| M05 | **Flutuar** | Sobe devagar, leve rotação | Novato saindo do saco de dormir |
| M06 | **Segurar objeto 3D** | O objeto é 3D e a mão 2D fica "colada" nele | Machado, pincel, cronômetro, sextante, binóculo, celular |
| M07 | **Ação de esforço** | Pose repetida em 2–3 quadros-chave (machado, serrote, queda de braço) + tremor | Soldado cortando a árvore |
| M08 | **Ser arremessado/cair** | Gira no ar, entra em cena por baixo | Presos jogados na cela |
| M09 | **Sentar/dirigir** | Só a parte de cima aparece, mãos no volante, o corpo balança com o carro | Motoristas |
| M10 | **Comemoração** | Braços para cima, pulinhos | Golpista no dinheiro, multidão |
| M11 | **Sincronia de coro** | Grupo com o mesmo movimento ou levemente defasado | Soldados alemães carregando escada |
| M12 | **Aparecer por dissolução** | O personagem surge em fusão (crossfade) junto com a mudança de tempo | Noite → dia |

Observação: personagens **projetam sombra no chão 3D** e são encobertos por objetos 3D (bancadas, sacos de areia, portas, janelas de carro). Isso vende a integração.

## B. Movimento de câmera

Medição automática em todos os quadros: a câmera fica praticamente parada em só **1,8–6,9%** dos quadros. A diferença média entre quadros fica entre 9 e 14 (escala 0–255).

| Código | Movimento | Descrição | Duração típica | Exemplos (vídeo · tempo) |
|---|---|---|---|---|
| C01 | **Empurrão lento (push-in)** | Aproxima 5–20% durante o plano; é o "estado padrão" | 2–5 s | Todos; bunker do general (02 · 31 s) |
| C02 | **Recuo revelador (pull-back)** | Começa num detalhe e abre para revelar o contexto | 1–3 s | Tela da missão que vira pôster na parede (01 · 9,7 s); cronômetro → cientista (05 · 20 s) |
| C03 | **Órbita** | Gira em volta do objeto ou personagem (30–90°) | 2–6 s | Cabine de vidro da nave (01 · 20–24 s); árvore falsa (02 · 48 s) |
| C04 | **Sobrevoo/drone (crane-up)** | Sobe e se afasta em vista aérea da cidade, campo ou estrada | 2–6 s | Cidade (03 · 4–7 s); terra de ninguém (02 · 4–6 s); prisões no país (05 · 39–42 s) |
| C05 | **Travelling acompanhando veículo** | Segue o carro ou a nave lateralmente ou por trás | 1–4 s | Carros na estrada (04 · 1–5 s); casco da nave (01 · 30 s) |
| C06 | **Câmera subjetiva (POV)** | Visão do motorista, do periscópio, do binóculo, do celular | 1–4 s | Painel do SUV (04 · 5 s); celular sem GPS (01 · 56 s) |
| C07 | **Macro/close de objeto** | Bem perto de um mecanismo, com leve deslocamento | 1–3 s | Espinho sendo parafusado (03 · 20 s); tinta misturando (05 · 6 s) |
| C08 | **Atravessar objeto ("through")** | A câmera entra num buraco, cano, tela ou janela e sai em outra cena | 0,5–2 s | Cano → túnel → espaço (01 · 37–40 s); furo de bala → árvore oca (02 · 48 s) |
| C09 | **Corte transversal (cutaway)** | O chão, a árvore ou a parede "abrem" em seção para mostrar o interior | 2–5 s | Bunker subterrâneo (02 · 27–31 s); túnel sob a árvore (02 · 53 s) |
| C10 | **Inclinação (tilt)** | Sobe ou desce mostrando algo alto | 1–2 s | Árvore gigante (02 · 0 s); placar "dias sem batida" (03 · 32 s) |
| C11 | **Chicote/zoom rápido** | Movimento muito rápido com motion blur, 2–4 quadros; serve de transição | 0,1–0,2 s | Os trechos de 0,1 s detectados (diferença > 40) em todos os vídeos |
| C12 | **Moldura de dispositivo** | A imagem passa a ter a interface do aparelho (REC, data, MPH; mira de sextante; tela de celular) | 2–5 s | Dashcam (04 · 55–60 s); sextante "LOCK" (01 · 59,7 s) |
| C13 | **Câmera lenta dramática** | Projétil ou objeto em câmera lenta com rastro | 1–2 s | Bala de cobre atravessando a lama (02 · 42,7 s) |
| C14 | **Leve tremor** | Shake curto em impacto ou explosão | 0,2–0,5 s | Batidas de carro, tiro no capacete |
| C15 | **Contra-plongée heroico** | Câmera baixa olhando o personagem ou objeto de baixo | 1–3 s | Soldado e árvore (02 · 0 s); chefe com placas de PARE (03 · 8 s) |

### Padrões de uso
- **Abertura (0–1,5 s):** C01 ou C15 já com ação (machado, batida, pintura, freada) + a primeira palavra.
- **Exposição de contexto:** C04 sobrevoo ou C02 recuo.
- **Explicação de mecanismo:** C07 macro → C08 atravessar → C09 corte transversal.
- **Clímax/reviravolta:** C08 ou C11 rápido + close de reação.
- **Final:** C01 lento em close do protagonista com E02 (convencido), ou C05 com o veículo saindo de cena.

## Nomes no motor (campo `cam`)

| Código | `cam` | Observação |
|---|---|---|
| C01 | `push` | padrão; curva Pico |
| C02 | `revela` | parte do rosto do personagem e abre para o cenário; curva Freio longo |
| C03 | `orbita` | curva Avança e respira |
| C04 | `sobe` | sobe e se afasta; curva Geo |
| C05 | `dolly` | travelling lateral; curva Freia e deriva |
| C08 | `mergulho` / transição `flash` | entra na tela, janela ou vaso e sai em outro cenário |
| C11 | transição `chicote` | giro rápido de 0,23 s com borrão horizontal |
| C15 | `contra` | câmera baixa; curva Freio longo |
| — | `close` | close médio (cabeça inteira + tronco), como os closes da referência |
| — | `plonge`, `geral`, `janela` | câmera alta, plano geral, vista pela janela |

## Poses no motor (campo `pose`)

Poses acrescentadas para "Os Táxis do Marne". Elas seguem o molde: braços de palito com mão redonda, e os objetos são desenhados em linha fina.

| Movimento | `pose` | Como fica |
|---|---|---|
| M09 Sentar/dirigir | `dirigindo` | As duas mãos à frente do peito, na altura do volante, com balanço leve |
| M02 com objeto | `mala` | Braço direito para baixo segurando uma mala de couro que balança |
| M10 variação | `contando` | As duas mãos à frente segurando um leque de notas de 100 F |
