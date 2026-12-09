# Traduzindo qualquer tema para o estilo

Todo vídeo do estilo usa os mesmos **6 tipos de ambiente**. Para cada tema, escolha de 3 a 5 deles e crie a versão do tema de cada um. Primeiro, procure em `4-cenarios/05-cenarios.md` um CEN que já sirva. Se não houver, **acrescente um CEN novo à biblioteca antes de usar**, no mesmo formato da tabela:

> | CEN-xx | **Nome** | elementos | luz/paleta |

A paleta segue o tipo de ambiente: base fria e escura, figurinos quentes, alerta em vermelho. O exterior pode ser claro, mas os interiores mantêm as bases da biblioteca.

## Os 6 tipos de ambiente

| Tipo | Função na história | Referências (CEN) | Futebol | Agricultura | Bíblia / história | Corpo humano |
|---|---|---|---|---|---|---|
| **Íntimo** | Gancho e transgressão | CEN-01 banheiro da nave · CEN-20 interior de carro · CEN-27 cela | Vestiário (armários, banco, chuteiras) | Galpão de ferramentas | Tenda / casa de pedra | Boca / estômago |
| **Controle** | A regra e o alerta (telão) | CEN-03 controle da missão · CEN-13 bunker/gabinete · CEN-32 | Cabine do VAR / banco com prancheta tática | Cooperativa com telão de clima e preço | Conselho / palácio | Cérebro como sala de controle |
| **Social** | Reação do grupo (coro E16) | CEN-04 tripulação · CEN-30 pavilhão · CEN-34 rua | Concentração / ônibus do time | Cozinha da fazenda | Mercado / praça | Corrente sanguínea como avenida |
| **Descanso** | Esperar todos dormirem | CEN-05 dormitório | Quarto do hotel | Casa à noite | Acampamento | Célula dormindo |
| **Revelação** | Ver o problema | CEN-06 cúpula · CEN-15 interior da árvore | Camarote de vidro sobre o estádio | Estufa de vidro | Torre de vigia | Olho / lente |
| **Exterior grande** | Escala e consequência | CEN-02 órbita · CEN-09 terra de ninguém · CEN-16 cidade do alto · CEN-33 · CEN-35 · CEN-36 | Estádio visto de cima | Lavoura com trator e silo | Cidade antiga / deserto | O corpo inteiro / órgão por fora |

## Telas e letreiros (o “telão” do controle)
Use sempre o texto grande e as cores de estado:

| Cor | Estado | Exemplos |
|---|---|---|
| verde-água | liberado | GOL CONFIRMADO · PLANTIO LIBERADO |
| vermelho | alerta | VAR: REVISÃO · ALERTA DE GEADA · RÉQUISITION |
| âmbar | relógios e contadores | — |

Os números viram placar: no Táxis do Marne, “600 TÁXIS” e “70.012 F”.

## Texturas novas por tema
- **Futebol:** gramado com listras de corte, linhas do campo, arquibancada com pontinhos coloridos.
- **Agricultura:** terra arada em fileiras, madeira de celeiro, palha.
- **Bíblia e história:** pedra, tecido de tenda.
- **Corpo humano:** tecido orgânico rosado com veias.

Desenhe sempre em canvas de 1024 px com relevo (bump), como a tábua, a lama e os sacos de areia de `1-estilo/07` (“Acabamento no motor”).

## Exemplo completo já feito: história (1ª Guerra)
**Os Táxis do Marne**
- Íntimo: CEN-20, táxi por dentro.
- Controle: CEN-13, gabinete do general com mapa.
- Social: CEN-34, rua de Paris.
- Exterior grande: CEN-35 Invalides, CEN-36 estrada e CEN-09 front.
- Elenco: `2-personagens/elenco.md`. Roteiro: `roteiros/01-taxis-do-marne.md`.

## Roteiro: a mesma estrutura em todo tema (≈60 s)

| Tempo | Bloco | Futebol (exemplo) | Agricultura (exemplo) |
|---|---|---|---|
| 0–3 s | Gancho absurdo | O goleiro passando vaselina na trave | Fazendeiro pintando as vacas de zebra |
| 3–12 s | O quê/como | Close do pote, a regra do jogo | Por que a mosca pica a vaca |
| 12–25 s | Regra/teste com números | “90 minutos”, placar | “metade do rebanho pintado” |
| 25–40 s | Prova surpreendente + choque (E04 / E16) | A bola escorrega 3 vezes | As moscas somem das pintadas |
| 40–50 s | Escala (mapa, multidão) | Todos os goleiros copiam | Fazendas do país inteiro |
| 50–60 s | Reviravolta | A regra muda | O efeito colateral |
| 60–65 s | Fecho com o próprio tema (E02 de lado) | — | — |

## O que nunca muda
- o molde e o traço dos personagens
- a gramática de expressões e as curvas V
- a câmera sempre viva, com cortes secos
- a transição através de objeto
- a legenda palavra por palavra
- a estrutura do roteiro
- o final que resolve o problema com o próprio tema
