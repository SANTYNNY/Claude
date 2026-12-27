# Referência 14: câmera que atravessa o cenário ("spike no volante", 60 s)
Vídeo enviado pelo usuário para mostrar a regra: **criar o cenário inteiro onde a história se passa**, para a câmera poder ir de um lado para o outro, entrar e sair do carro. Folhas: `folhas-de-contato/14-movimento-pelo-cenario/`; quadros: `quadros-chave/14-movimento-pelo-cenario/`.

| Tempo | O que a câmera faz | Código |
|---|---|---|
| 0–0,6 s | Plano alto de dois carros na avenida, descendo | C29 |
| 0,6–1,4 s | Desce rente ao carro vermelho e entra pela janela até o close do motorista (volante na frente) | C30 |
| 1,4–2,4 s | Segura no motorista com balanço; sai pela lateral do carro | C30 |
| 2,4–5,0 s | Sobe sobre a avenida e o estacionamento cheio de carros; grua que gira mostrando a cidade | C29, C19 |
| 5,0–7,0 s | Voo de drone sobre os quarteirões, descendo para o cruzamento | C29, C20 |
| 7,0–9,4 s | Chega ao nível da rua, desliza entre placas de PARE e para no chefe de trânsito | C32 |
| 9,4–10,7 s | Close no interior do carro ("buckle up"), com os passageiros | C30 |
| 10,7–27 s | Travelling lateral pela rua de táxis amarelos (paralaxe com rodas e para-choques), push-in nos freios; à noite, rua com poste aceso | C05, C17 |
| 27–32 s | Mergulho no painel e no volante até o mecanismo do espinho (macro) | C31 |
| 32–43 s | Escritório, janela para a multidão lá fora; câmera sai pela janela | C30 |
| 38–44 s | Grua sobe da multidão pela fachada até o placar "dias sem acidente" | C33 |
| 44–55 s | Interior do carro pelo banco do passageiro, avenida, táxis no semáforo | C24, C05 |
| 55–60 s | Sai do interior pelo para-brisa até o plano geral do carro na rua | C30 |

**Medidas** (`medir_camera.py`): cerca de 15 cortes por minuto, plano médio de 4,3 s, trechos contínuos de até 12,5 s. Push-in em 8 de 14 trechos, recuo saindo de dentro em 3, travelling em 1.

**Como fazer no motor:** `cam:{caminho:[[x,y,z],...], olhar:[[x,y,z],...], c:'V03', fovs:[...]}` (realce.js). O caminho passa pelos pontos por arco (CatmullRom); a velocidade vem só da curva do plano. Para entrar no carro, o interior tem que estar modelado no mesmo lugar do exterior (portas e vidros abertos ou transparentes).
