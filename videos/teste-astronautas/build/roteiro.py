# Roteiro original (elenco Pipo, Dora, Baltazar) no formato do vídeo de referência "Astronautas".
# Cada plano: narração (= legenda), ambiente, câmera, luz, ações.  V = visível, I = invisível.
P,D,B='pipo','dora','balta'
def a(p,**k): k['p']=p; return k
ROT=[
 dict(txt="Na nave Aurora, até a descarga tem horário.",env='banheiro',cam='push',sel=P,luz='dia',acoes=[a(P,exp='deboche',pose='cintura',look=0,vis=True,x=-0.3),a(D,vis=False),a(B,vis=False)]),
 dict(txt="Porque tudo que desce pelo vaso vai parar lá fora.",env='exterior',cam='dolly',transicao='flash',luz='dia'),
 dict(txt="E quem decide a hora é a sala de controle.",env='controle',cam='push',sel=D,tela='mapa',luz='dia',acoes=[a(D,exp='neutro',pose='botao',look=1,vis=True),a(P,exp='neutro',pose='parado',vis=True),a(B,exp='neutro',pose='parado',vis=True)]),
 dict(txt="Todo dia, a contagem termina em liberado.",cam='geral',tela='contagem',acoes=[a(D,exp='deboche',pose='botao'),a(B,exp='feliz',pose='acenando')]),
 dict(txt="Mas hoje, a ordem foi clara: proibido!",cam='contra',sel=D,tela='alerta',luz='alerta',acoes=[a(D,exp='grito',pose='punho',look=0),a(P,exp='espanto'),a(B,exp='espanto')]),
 dict(txt="O recruta Pipo revirou os olhos.",env='refeitorio',cam='close',sel=P,transicao='flash',luz='dia',acoes=[a(P,exp='revira',pose='bebendo',look=-1,vis=True),a(D,exp='bravo',pose='cruzados',vis=True),a(B,exp='tedio',pose='parado',vis=True)]),
 dict(txt="Para ele, era só uma descarguinha.",cam='dolly',acoes=[a(P,exp='deboche',pose='cintura',look=0)]),
 dict(txt="Então ele esperou todo mundo dormir.",env='dormitorio',cam='dolly',luz='noite',acoes=[a(P,exp='sono',pose='parado',vis=True),a(D,exp='sono',pose='parado',vis=True),a(B,exp='sono',pose='parado',vis=True)]),
 dict(txt="Saiu flutuando bem devagar…",cam='push',sel=P,acoes=[a(P,exp='malicia',pose='encolhido',float=True,look=1)]),
 dict(txt="e deu descarga.",env='banheiro',cam='close',sel=P,transicao='flash',luz='noite',acoes=[a(P,exp='esforco',pose='puxando',float=False,look=0,vis=True),a(D,vis=False),a(B,vis=False)]),
 dict(txt="Ufa.",cam='close',sel=P,acoes=[a(P,exp='alivio',pose='parado')],min=1.3),
 dict(txt="Lá fora, a água congelou na mesma hora,",env='exterior',cam='orbita',transicao='flash',luz='dia',cristais=True),
 dict(txt="e virou milhares de cristais brilhando ao lado da nave.",cam='geral'),
 dict(txt="Na manhã seguinte, a comandante olhou pela janela,",env='cupula',cam='push',sel=D,transicao='flash',luz='dia',acoes=[a(D,exp='neutro',pose='parado',look=0,vis=True),a(P,exp='tedio',pose='parado',vis=True),a(B,exp='neutro',pose='parado',vis=True)]),
 dict(txt="e viu estrelas novas por toda parte.",cam='close',sel=D,acoes=[a(D,exp='espanto'),a(P,exp='espanto'),a(B,exp='espanto')]),
 dict(txt="O problema? A nave navega pelas estrelas.",env='controle',cam='close',sel=B,transicao='flash',tela='mapa',luz='dia',acoes=[a(B,exp='neutro',pose='apontando',look=-1,vis=True),a(D,exp='bravo',pose='cruzados',vis=True),a(P,exp='flagrado',pose='encolhido',vis=True)]),
 dict(txt="E o computador não sabia mais quais eram de verdade.",cam='push',sel=B,tela='alerta',luz='alerta',acoes=[a(B,exp='esforco',pose='botao')]),
 dict(txt="A Aurora estava saindo da rota!",cam='contra',sel=D,acoes=[a(D,exp='grito',pose='punho',look=0)]),
 dict(txt="Todo mundo olhou para o recruta.",cam='close',sel=P,acoes=[a(P,exp='flagrado',pose='encolhido',look=0),a(D,exp='bravo',look=-1),a(B,exp='bravo',look=-1)]),
 dict(txt="No vácuo, a água ferve e congela ao mesmo tempo.",env='exterior',cam='orbita',transicao='flash',luz='dia',cristais=True),
 dict(txt="E cada cristal reflete o sol, igualzinho a uma estrela.",cam='janela'),
 dict(txt="Por isso, a descarga só é liberada",env='controle',cam='geral',transicao='flash',tela='contagem',luz='dia',acoes=[a(D,exp='neutro',pose='botao',look=1),a(B,exp='neutro',pose='parado'),a(P,exp='tedio',pose='parado')]),
 dict(txt="quando ninguém está usando as estrelas para navegar.",cam='close',sel=D,acoes=[a(D,exp='deboche',pose='apontando',look=0)]),
 dict(txt="E o castigo do Pipo?",env='cupula',cam='push',sel=P,transicao='flash',acoes=[a(P,exp='tedio',pose='parado',look=0,vis=True),a(D,vis=False),a(B,vis=False)]),
 dict(txt="Contar, uma por uma, quais estrelas são de verdade.",cam='close',sel=P,acoes=[a(P,exp='esforco',pose='apontando',look=1)]),
 dict(txt="Até agora, ele contou três.",env='exterior',cam='dolly',transicao='flash',motores=True),
]
