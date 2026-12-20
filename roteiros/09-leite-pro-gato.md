# Roteiro 09: Leite pro Gato? (mito do dia a dia, cuidado com pet)

**Modelo estudado (só a estrutura, sem copiar):** Reel enviado pelo usuário ("raspar o cachorro no calor", 55 s). Animais fofos em 3D, uma pergunta sobre um hábito comum e a correção dele.
- **Estrutura do modelo:**
  1. Pergunta-gancho sobre um hábito comum ("Você fez X?")
  2. "Parece óbvio…"
  3. "Só que…" com uma comparação do dia a dia (pelo = garrafa térmica)
  4. Explicação com diagrama
  5. A consequência, com uma imagem engraçada ("vira camarão")
  6. "Então não pode?" e as exceções
  7. O jeito certo de fazer
  8. Chamada para comentar ("time A ou time B?") e para compartilhar ("manda pra quem…")
- **O que é nosso:**
  - outro tema
  - elenco original 2D (gata e tutora) em cenário 3D
  - a comparação própria (leite = caixa trancada; lactase = a chave)
  - o "explicativo visual literal" dentro da barriga da gata
  - a câmera, as curvas, a legenda palavra por palavra e o acabamento da biblioteca

**Duração:** cerca de 50 a 55 s · **Formato:** 9:16 · **Planos:** cerca de 26

## Fontes (informação de saúde animal verificável)
- [PDSA (veterinários, Reino Unido): "Can cats drink milk?"](https://www.pdsa.org.uk/what-we-do/blog/vet-qa-can-cats-drink-milk): a maioria dos gatos não tem lactase suficiente para digerir o açúcar do leite. Pode dar diarreia, vômito e dor de barriga.
- [Cats Protection](https://cats.org.uk/cats-blog/are-cats-lactose-intolerant): depois do desmame (6 a 8 semanas), o corpo do filhote passa a produzir menos lactase.
- [WebMD Pets](https://www.webmd.com/cats/guide/cats-and-dairy-get-the-facts): diarreia de 8 a 12 horas depois. Alguns gatos toleram, e o leite próprio para gatos (sem lactose) é a alternativa. Filhote órfão precisa de substituto de leite feito para filhotes.
- [Chewy (educação veterinária)](https://www.chewy.com/education/cat/health-and-wellness/are-cats-lactose-intolerant): não há porcentagem exata, mas a maioria dos especialistas concorda que a maioria dos gatos tem algum grau de intolerância.

### Escolhas para não errar
- A narração diz "a maioria dos gatos adultos", nunca "todos".
- Ela também deixa claro que "alguns até aguentam", porque varia de gato para gato.
- O leite de vaca não é chamado de "veneno". O problema é a barriga.
- O vídeo não substitui o veterinário. Uma frase manda procurar um se a diarreia continuar.

## Narração completa (≈ 135 palavras, para o ElevenLabs)

> Você dá leite pro seu gato? Pode estar dando dor de barriga pra ele.
>
> Parece óbvio: gato ama leite, igual nos desenhos.
>
> Só que, pra barriga do gato, leite é uma caixa trancada. E a chave se chama lactase.
>
> Filhote nasce com a chave, pra mamar. Mas depois que desmama, a maioria dos gatos vai perdendo ela.
>
> Sem chave, o açúcar do leite não é digerido. Ele fica parado na barriga… e vira gás e diarreia, horas depois.
>
> Então nunca pode? Alguns gatos até aguentam um pouquinho. Mas não vale o risco.
>
> O certo é água fresca todo dia. E se quiser agradar, existe leite próprio pra gato, sem lactose. Filhote sem mãe toma fórmula de filhote. E se a diarreia não passar, veterinário.
>
> Comenta aí: seu gato é time leite ou time água?
>
> Manda pra quem ainda dá leite pro gato.

## Elenco (original, molde da biblioteca)
| Personagem | Papel | Desenho |
|---|---|---|
| **Mimi** (gata, variação animal do molde, como o urso Wojtek) | a gata | cabeça cinza-clara com orelhas pontudas e focinho pequeno rosado, bigodes de risco, corpo-feijão cinza com barriga branca, rabo de palito com ponta redonda; objeto: tigela |
| **Bia** (tutora) | quem dá o leite | moletom laranja `#E07A2E`, rabo de cavalo, caixa de leite na mão |
| **Mimi filhote** | a parte do filhote | versão menor (escala .6) com olhos maiores, laço vermelho |
| **Doutor Lúcio** (veterinário, aparição curta) | o "veterinário" do fim | jaleco verde-água, estetoscópio |

## Cenários (acrescentar à biblioteca antes de usar)
| Código | Cenário | Uso |
|---|---|---|
| CEN-67 | Cozinha de apartamento (bancada, geladeira, janela com sol da manhã, piso de ladrilho, tigela no chão, caixa de leite) | gancho, "parece óbvio", o jeito certo |
| CEN-68 | Dentro da barriga da gata (explicação visual: túnel rosa limpo, a "caixa de leite trancada" com cadeado, a chave "LACTASE", bolhas de gás) | a explicação, a consequência |
| CEN-69 | Ninho do filhote (cesto com manta, mãe gata ao fundo, luz quente) | "filhote nasce com a chave" |
| CEN-70 | Sala com caixa de areia (a piada da diarreia sem nada nojento: a gata olha a caixa e foge, E04) | a consequência |

## Decupagem resumida
| Bloco | Fala | Plano (códigos) |
|---|---|---|
| Gancho | "Você dá leite pro seu gato?" | CEN-67 · C04 descendo (V05) · Bia despeja leite na tigela, Mimi E03 |
| Virada | "dor de barriga pra ele" | CEN-67 · C07 · Mimi E05, gota de suor FX01 · barriga ronca (tremor leve) |
| Parece óbvio | "gato ama leite, igual nos desenhos" | CEN-67 · C01 · Bia E03 · placa "GATO ❤ LEITE?" que se apaga |
| Só que | "leite é uma caixa trancada" | CEN-68 · mergulho com clarão (transição através da tigela) · C04 · caixa com cadeado (V11) |
| A chave | "a chave se chama lactase" | CEN-68 · C07 · chave dourada "LACTASE" gira (V10) |
| Filhote | "Filhote nasce com a chave" | CEN-69 · C01 · Mimi filhote E03 segurando a chave · placa "0–8 SEMANAS" |
| Perde a chave | "vai perdendo ela" | CEN-69 → CEN-67 · C05 · Mimi cresce (troca de cartão) e a chave some (V11 invertido) · E16 |
| Sem chave | "não é digerido… vira gás" | CEN-68 · C01 · bolhas de gás sobem (FX, V06) · a caixa treme |
| Consequência | "diarreia, horas depois" | CEN-70 · C07 · Mimi E04 olha a caixa de areia e foge (M02, V05) · relógio "+8 h" |
| Exceção | "Alguns até aguentam um pouquinho" | CEN-67 · C07 · Mimi E11 com bigode de leite · placa "ARRISCADO" |
| O certo | "água fresca todo dia" | CEN-67 · C01 · Bia troca o leite por água (V10), Mimi E03 |
| Alternativas | "leite próprio pra gato, sem lactose… fórmula de filhote" | CEN-67 · C05 · duas caixinhas surgem (V11): "SEM LACTOSE" e "FÓRMULA FILHOTE" |
| Veterinário | "veterinário" | CEN-67 · C07 · Doutor Lúcio aparece (V11) com polegar pra cima, E03 |
| Comenta | "time leite ou time água?" | CEN-67 · C01 · tela dividida: Mimi E02 com leite / Mimi E03 com água · placas "TIME LEITE" × "TIME ÁGUA" |
| Compartilha | "Manda pra quem ainda dá leite pro gato." | CEN-67 · C07 · Mimi E02 empurra a tigela de leite pra fora do quadro · piscada |

## Título sugerido (para quando o vídeo ficar pronto)
"Você dá LEITE pro seu gato? 🥛🐱 Pode estar fazendo mal"

## Outros temas no mesmo formato (para os próximos)
1. Dar banho no cachorro toda semana: tira a oleosidade que protege a pele.
2. Dar osso cozido pro cachorro: o osso cozido lasca.
3. Deixar o pet no carro "só 5 minutinhos": o carro esquenta muito rápido.
4. Uva pro cachorro: pode fazer mal aos rins.
5. Gato "sempre cai de pé": nem sempre, e janela sem tela é perigo.
