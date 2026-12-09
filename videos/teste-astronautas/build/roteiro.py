# Roteiro v2 (elenco original Pipo, Dora, Baltazar) no formato do vídeo de referência "Astronautas".
# Decupagem com os códigos da biblioteca (cerebro): expressões E.., movimentos M.., câmera C.., cenários CEN-.., efeitos FX..
# transicao: corte (padrão) | fusao (passagem de tempo, 0,42 s) | chicote (C11) | flash (C08 através do objeto)
# kw: a ação acontece na palavra-chave da narração (troca seca de expressão, 03-expressoes regra 1).
P,D,B='pipo','dora','balta'
def a(p,**k): k['p']=p; return k
ROT=[
 # 01 gancho · CEN banheiro · C01 push-in · Pipo E02 convencido, M01
 dict(txt="Na nave Aurora, até a descarga tem horário.",env='banheiro',cam='push',sel=P,luz='dia',acoes=[a(P,exp='deboche',pose='cintura',look=0,vis=True,x=-0.3),a(D,vis=False),a(B,vis=False)]),
 # 02 C08 através do vaso (clarão curto) · exterior · C03 órbita
 dict(txt="Porque tudo que desce pelo vaso vai parar lá fora.",env='exterior',cam='orbita',transicao='flash',luz='dia'),
 # 03 C11 chicote · sala de controle · C01 · Dora aperta o botão (M03), E01
 dict(txt="E quem decide a hora é a sala de controle.",env='controle',cam='push',sel=D,tela='mapa',luz='dia',transicao='chicote',acoes=[a(D,exp='neutro',pose='botao',look=1,vis=True),a(P,exp='neutro',pose='parado',vis=True),a(B,exp='neutro',pose='parado',vis=True)]),
 # 04 C02 recuo revelador do rosto da Dora para o telão · E01 → E02 em "liberado"; Baltazar E03 acena
 dict(txt="Todo dia, a contagem termina em liberado.",cam='revela',sel=D,tela='contagem',acoes=[a(B,exp='feliz',pose='acenando'),a(D,exp='deboche',kw='liberado')]),
 # 05 C15 contra-plongée · luz de alerta · Dora E15 → E07 em "proibido"; coro E16 (M11)
 dict(txt="Mas hoje, a ordem foi clara: proibido!",cam='contra',sel=D,tela='alerta',luz='alerta',acoes=[a(D,exp='determinado',pose='parado',look=0),a(D,exp='grito',pose='punho',kw='proibido'),a(P,exp='espanto',kw='proibido'),a(B,exp='espanto',kw='proibido')]),
 # 06 corte seco · refeitório · close médio · Pipo E09 → revira em "revirou"; Dora E18 desconfiada
 dict(txt="O recruta Pipo revirou os olhos.",env='refeitorio',cam='close',sel=P,luz='dia',acoes=[a(P,exp='tedio',pose='bebendo',look=-1,vis=True),a(P,exp='revira',kw='revirou'),a(D,exp='desconfiado',pose='cruzados',vis=True),a(B,exp='tedio',pose='parado',vis=True)]),
 # 07 C05 dolly · Pipo E02
 dict(txt="Para ele, era só uma descarguinha.",cam='dolly',acoes=[a(P,exp='deboche',pose='cintura',look=0)]),
 # 08 FUSÃO (passagem de tempo) · dormitório à noite · plano geral · todos E17
 dict(txt="Então ele esperou todo mundo dormir.",env='dormitorio',cam='geral',luz='noite',transicao='fusao',acoes=[a(P,exp='sono',pose='parado',vis=True),a(D,exp='sono',pose='parado',vis=True),a(B,exp='sono',pose='parado',vis=True),a(P,exp='malicia',kw='dormir')]),
 # 09 C01 · Pipo M05 flutua, sorriso malicioso
 dict(txt="Saiu flutuando bem devagar…",cam='push',sel=P,acoes=[a(P,exp='malicia',pose='encolhido',float=True,look=1)]),
 # 10 corte · banheiro à noite · close · M07 esforço E08
 dict(txt="e deu descarga.",env='banheiro',cam='close',sel=P,luz='noite',acoes=[a(P,exp='esforco',pose='puxando',float=False,look=0,vis=True),a(D,vis=False),a(B,vis=False)]),
 # 11 close · E13 aliviado
 dict(txt="Ufa.",cam='close',sel=P,acoes=[a(P,exp='alivio',pose='parado')],min=1.3),
 # 12 C08 clarão · exterior · C03 órbita · FX cristais
 dict(txt="Lá fora, a água congelou na mesma hora,",env='exterior',cam='orbita',transicao='flash',luz='dia',cristais=True),
 # 13 C04 sobrevoo
 dict(txt="e virou milhares de cristais brilhando ao lado da nave.",cam='sobe'),
 # 14 FUSÃO "na manhã seguinte" · cúpula · C01 · Dora E01
 dict(txt="Na manhã seguinte, a comandante olhou pela janela,",env='cupula',cam='push',sel=D,transicao='fusao',luz='dia',acoes=[a(D,exp='neutro',pose='parado',look=0,vis=True),a(P,exp='tedio',pose='parado',vis=True),a(B,exp='neutro',pose='parado',vis=True)]),
 # 15 close · Dora E16 espanto em "viu"; coro E04 choque
 dict(txt="e viu estrelas novas por toda parte.",cam='close',sel=D,acoes=[a(D,exp='espanto',kw='viu'),a(P,exp='choque',kw='viu'),a(B,exp='choque',kw='viu')]),
 # 16 C11 chicote · controle · close · Baltazar aponta E15; Dora E18; Pipo E05
 dict(txt="O problema? A nave navega pelas estrelas.",env='controle',cam='close',sel=B,transicao='chicote',tela='mapa',luz='dia',acoes=[a(B,exp='determinado',pose='apontando',look=-1,vis=True),a(D,exp='desconfiado',pose='cruzados',vis=True),a(P,exp='preocupado',pose='encolhido',vis=True)]),
 # 17 C01 · alerta · Baltazar E08 no botão → E05 em "verdade"
 dict(txt="E o computador não sabia mais quais eram de verdade.",cam='push',sel=B,tela='alerta',luz='alerta',acoes=[a(B,exp='esforco',pose='botao'),a(B,exp='preocupado',kw='verdade')]),
 # 18 C15 · Dora E07 → E12 fúria (fumaça) em "rota"
 dict(txt="A Aurora estava saindo da rota!",cam='contra',sel=D,acoes=[a(D,exp='grito',pose='punho',look=0),a(D,exp='furia',kw='rota')]),
 # 19 C11 chicote para o culpado · Pipo E05 · coro vira em "olhou" (E06)
 dict(txt="Todo mundo olhou para o recruta.",cam='close',sel=P,transicao='chicote',acoes=[a(P,exp='preocupado',pose='encolhido',look=0),a(D,exp='bravo',look=-1,kw='olhou'),a(B,exp='bravo',look=-1,kw='olhou')]),
 # 20 FUSÃO · exterior · C03 · FX cristais (explicação)
 dict(txt="No vácuo, a água ferve e congela ao mesmo tempo.",env='exterior',cam='orbita',transicao='fusao',luz='dia',cristais=True),
 # 21 vista pela nave até a Terra
 dict(txt="E cada cristal reflete o sol, igualzinho a uma estrela.",cam='janela'),
 # 22 C11 chicote · controle · plano geral · contagem
 dict(txt="Por isso, a descarga só é liberada",env='controle',cam='geral',transicao='chicote',tela='contagem',luz='dia',acoes=[a(D,exp='neutro',pose='botao',look=1),a(B,exp='neutro',pose='parado'),a(P,exp='tedio',pose='parado')]),
 # 23 close · Dora E02 aponta
 dict(txt="quando ninguém está usando as estrelas para navegar.",cam='close',sel=D,acoes=[a(D,exp='deboche',pose='apontando',look=0)]),
 # 24 FUSÃO · cúpula · Pipo sozinho E09
 dict(txt="E o castigo do Pipo?",env='cupula',cam='push',sel=P,transicao='fusao',acoes=[a(P,exp='tedio',pose='parado',look=0,vis=True,x=0),a(D,vis=False),a(B,vis=False)]),
 # 25 close · Pipo conta as estrelas E05 (suor) → E14 nervoso em "verdade"
 dict(txt="Contar, uma por uma, quais estrelas são de verdade.",cam='close',sel=P,acoes=[a(P,exp='preocupado',pose='apontando',look=1),a(P,exp='nervoso',kw='verdade')]),
 # 26 final seco · exterior · C05 travelling com a nave
 dict(txt="Até agora, ele contou três.",env='exterior',cam='dolly',motores=True),
]
