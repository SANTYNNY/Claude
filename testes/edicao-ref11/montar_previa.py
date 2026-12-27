S='/tmp/claude-0/s/832606172790/scratchpad/'
import json,re
V='/home/user/Claude/videos/tregua-natal/'
s=open(V+'index.html').read()
F=[0,36,86,119,176,289,374,446,501,558,604,637,660]
G=1.5
def H(p,**k): d=dict(p=p,vis=True,exp='neutro',look=1);d.update(k);return d
P=[
 dict(env='terraD',luz='dia',ed=1,cena='REF11 P1 · C16 lente aberta baixa · corta a árvore',acoes=[H('tom',x=2.15,y=G,z=-8.9,look=-1,exp='determinado',pose='erguendo')],cam=dict(p=[2.5,1.78,-7.0,2.4,1.82,-7.25],l=[1.3,2.7,-9],fov=84,c='V02',u0=.4)),
 dict(env='terraD',luz='dia',ed=2,cena='REF11 P2 · balão desce a árvore falsa, tilt para baixo',acoes=[H('tom',x=2.4,y=G,z=-8.6,look=-1,exp='espanto')],cam=dict(p=[-1.8,3.6,-2.6,-1.7,3.4,-2.9],l=[1.2,6.5,-9,1.2,2.6,-9],fov=72,c='V05',u0=.1,u1=.9)),
 dict(env='terraD',luz='dia',ed=3,cena='REF11 P3 · close baixo da árvore falsa (V09)',acoes=[H('tom',x=2.0,y=G,z=-8.7,look=-1)],cam=dict(p=[2.4,1.7,-6.4,2.05,1.75,-7.4],l=[1.3,2.9,-9],fov=72,c='V02',u0=.45,foco=1.2)),
 dict(env='terraD',luz='dia',ed=4,cena='REF11 P4 · drone sobre a terra de ninguém',acoes=[],cam=dict(p=[0,3.0,-1.2,.4,4.4,-5.2],l=[1.2,2.0,-12,1.2,2.3,-14],fov=72,c='V05',u0=.3)),
 dict(env='terraD',luz='dia',ed=5,cena='REF11 P5 · trincheira: grua sobe e revela a árvore',acoes=[H('s1',x=-2.3,y=.4,z=-.2,look=1),H('s2',x=-1.45,y=.4,z=-.3,look=-1)],cam=dict(p=[-.4,1.15,2.6,1.2,3.7,3.1],l=[-1.9,1.4,0,1.0,2.2,-9],fov=64,c='V05')),
 dict(env='terraD',luz='dia',ed=6,cena='REF11 P6 · dois soldados, um terceiro espia por cima',acoes=[H('s1',x=-.55,y=.4,z=.3,look=1),H('s2',x=.55,y=.4,z=.25,look=-1,exp='preocupado'),H('s3',x=1.25,y=.4,z=-.75,look=-1,exp='desconfiado'),dict(p='s3',y2=1.15,dy2=.5,t=1.0)],cam=dict(p=[0,2.15,4.3,0,2.15,3.9],l=[0,1.7,-.6],fov=56,c='V02',u0=.2)),
 dict(env='trinchN',luz='noite',ed=7,cena='REF11 P7 · noite, canhão atira, câmera baixa no chão molhado',acoes=[H('s1',x=-2.4,y=.01,z=2.1,look=1,exp='nervoso')],cam=dict(p=[1.7,.42,3.1,1.05,.46,2.5],l=[-.9,.8,.9],fov=76,c='V05',u0=.3,u1=.8)),
 dict(env='trinchN',luz='noite',ed=8,cena='REF11 P8 · soldado sentado junto ao lampião, grua desce',acoes=[H('tom',x=0,y=.32,z=.7,look=1,exp='desconfiado',pose='encolhido')],cam=dict(p=[.7,3.2,3.5,.45,1.95,2.45],l=[0,1.7,.6,0,1.45,.6],fov=56,c='V02',u0=.35)),
 dict(env='trinchN',luz='noite',ed=9,cena='REF11 P9 · à noite, os homens rastejam até a árvore',acoes=[H('s1',x=.25,y=G,z=-8.7,look=1,exp='nervoso'),H('s2',x=2.15,y=G,z=-8.7,look=-1,exp='preocupado'),H('tom',x=-.45,y=G,z=-8.1,look=1,exp='determinado')],cam=dict(p=[1.2,2.35,-5.4,1.2,2.3,-6.2],l=[1.2,2.5,-9],fov=62,c='V02',u0=.3)),
 dict(env='trinchN',luz='noite',ed=10,cena='REF11 P10 · trocam a árvore: a falsa desce, tilt',acoes=[H('s1',x=.2,y=G,z=-8.6,look=1,exp='esforco'),H('s2',x=2.2,y=G,z=-8.6,look=-1,exp='esforco')],cam=dict(p=[1.2,1.75,-5.9,1.2,1.78,-6.15],l=[1.2,4.6,-9,1.2,2.6,-9],fov=72,c='V05',u0=.15,u1=.85)),
 dict(env='trinchN',luz='noite',ed=11,cena='REF11 P11 · close de lente aberta: pinta a casca (V08 até o corte)',acoes=[H('tom',x=.5,y=G,z=-8.85,look=1,exp='determinado',pose='apontando')],cam=dict(p=[-.05,2.6,-7.75,.2,2.58,-8.2],l=[.6,2.7,-9],fov=80,c='V03',u1=.7)),
 dict(env='trinchN',luz='noite',ed=12,cena='REF11 P12 · chicote até a casca em macro',acoes=[],cam=dict(p=[.45,2.4,-8.0,.65,2.45,-8.35],l=[-1.6,2.3,-8.8,1.1,2.5,-8.75],fov=70,c='V10')),
]
for k,p in enumerate(P):
    p['t0']=F[k]/30; p['dur']=(F[k+1]-F[k])/30; p['fx']=['limpa']; p['cap']=[]
    for a in p['acoes']: a.setdefault('vis',True)
i=s.index('const ROTEIRO=');j=s.index('\n',i)
mod=open('/home/user/Claude/cerebro/7-motor/fundo-realista.js').read()
js=open('/tmp/claude-0/s/832606172790/scratchpad/ed11_cena.js').read()
import os
if os.environ.get('REAL'):
    mod=open(S+'txr.js').read()+'\n'+mod+'\n'+open('/home/user/Claude/cerebro/7-motor/realismo-foto.js').read()
    js=js+'\n'+open(S+'ed11_real.js').read()
out=os.environ.get('OUT','index_ed11.html')
s=s[:i]+'const ROTEIRO='+json.dumps(P,ensure_ascii=False)+';\n'+mod+'\n'+js+s[j:]
open(V+out,'w').write(s);print('ok',F[-1])
