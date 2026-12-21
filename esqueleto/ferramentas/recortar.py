"""Recorta a folha de personagem em peças para o esqueleto.
uso: python3 esqueleto/ferramentas/recortar.py esqueleto/personagens/<nome>
Lê juntas.json (pontos das juntas na imagem) e grava pecas/*.png + pecas.json."""
import sys, os, json, numpy as np, cv2
D=sys.argv[1]; J=json.load(open(os.path.join(D,'juntas.json')))
im=cv2.imread(os.path.join(D,J['imagem'])); H,W=im.shape[:2]
out=os.path.join(D,'pecas'); os.makedirs(out,exist_ok=True)

def mascara(img):
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    bgish=((hsv[...,1]<28)&(hsv[...,2]>150)).astype(np.uint8)
    n,lab=cv2.connectedComponents(bgish,connectivity=4)
    borda=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    bg=np.isin(lab,borda[borda>0])
    fg=(~bg).astype(np.uint8)*255
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(fg)
    k=np.zeros_like(fg)
    for i in range(1,n):
        if st[i,4]>3000:k[lab==i]=255
    return k>0
M=mascara(im)
x0,y0,x1,y1=J['frente']; fr=np.zeros_like(M); fr[y0:y1,x0:x1]=True; MF=M&fr
j={k:np.array(v,float) for k,v in J['juntas'].items()}
OSSOS={ # osso: (junta início, junta fim, raio)
 'tronco':('quadril','pescocoBase',88),'quadril':('ancaE','ancaD',34),
 'bracoE':('ombroE','cotoveloE',30),'anteE':('cotoveloE','pulsoE',24),'maoE':('pulsoE','maoPontaE',26),
 'bracoD':('ombroD','cotoveloD',30),'anteD':('cotoveloD','pulsoD',24),'maoD':('pulsoD','maoPontaD',26),
 'coxaE':('ancaE','joelhoE',40),'canelaE':('joelhoE','tornozeloE',30),'peE':('tornozeloE','dedoPeE',30),
 'coxaD':('ancaD','joelhoD',40),'canelaD':('joelhoD','tornozeloD',30),'peD':('tornozeloD','dedoPeD',30)}
PAI_JUNTA={'anteE':'cotoveloE','maoE':'pulsoE','anteD':'cotoveloD','maoD':'pulsoD','canelaE':'joelhoE','peE':'tornozeloE','canelaD':'joelhoD','peD':'tornozeloD',
 'bracoE':'ombroE','bracoD':'ombroD','coxaE':'ancaE','coxaD':'ancaD'}
yy,xx=np.mgrid[0:H,0:W].astype(float)
def dseg(a,b):
    ab=b-a;t=np.clip(((xx-a[0])*ab[0]+(yy-a[1])*ab[1])/(ab@ab),0,1)
    return np.hypot(xx-(a[0]+t*ab[0]),yy-(a[1]+t*ab[1]))
cab=J['cabeca']; cy=cab['corte_y']
ehcab=MF&(yy<cy)&(xx>j['pescocoTopo'][0]-110)&(xx<j['pescocoTopo'][0]+110)
nomes=list(OSSOS); dist=np.stack([dseg(j[a],j[b])/r for a,b,r in OSSOS.values()])
dono=np.argmin(dist,0)
pecas={}
for i,n in enumerate(nomes):
    p=MF&~ehcab&(dono==i)
    if n in PAI_JUNTA:  # sobra na junta: a peça filha cobre a dobra
        c=j[PAI_JUNTA[n]];r=OSSOS[n][2]*1.05
        p|=MF&~ehcab&(np.hypot(xx-c[0],yy-c[1])<r)&(dist[i]<1.9)
    pecas[n]=p
pecas['cabeca']=ehcab

def salva(nome,rgb,alpha):
    ys,xs=np.nonzero(alpha>0)
    a,b,c,d=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    rgba=np.dstack([rgb[b:d,a:c],alpha[b:d,a:c]])
    cv2.imwrite(os.path.join(out,nome+'.png'),rgba)
    return {'png':'pecas/'+nome+'.png','x':int(a),'y':int(b)}
res={'juntas':J['juntas'],'cabeca':cab,'pecas':{},'cabecas':{}}
for n,p in pecas.items():
    if n=='cabeca':continue
    al=(p*255).astype(np.uint8);res['pecas'][n]=salva(n,im,al)
alc=(pecas['cabeca']*255).astype(np.uint8)
res['cabecas']['neutra']=salva('cab-neutra',im,alc)

# ---- rostos: cola o rosto de cada expressão na cabeça da frente (cabelo e orelhas iguais) ----
rt=J['rosto_troca']
tpl=cv2.cvtColor(im[62:150,440:600],cv2.COLOR_BGR2GRAY)
for nome,(a,b,c,d) in J['expressoes'].items():
    sub=cv2.cvtColor(im[b:d,a:c],cv2.COLOR_BGR2GRAY);best=None
    for s in np.arange(.86,1.16,.01):
        t=cv2.resize(tpl,None,fx=s,fy=s)
        r=cv2.matchTemplate(sub,t,cv2.TM_CCOEFF_NORMED);_,v,_,loc=cv2.minMaxLoc(r)
        if not best or v>best[0]:best=(v,s,loc)
    v,s,loc=best
    # mapa: ponto da frente (x,y) -> expressão: a+loc+ (x-440)*s
    A=np.float32([[s,0,a+loc[0]-440*s],[0,s,b+loc[1]-62*s]])
    Ainv=cv2.invertAffineTransform(A)
    warp=cv2.warpAffine(im,Ainv,(W,H),flags=cv2.INTER_CUBIC)
    el=np.zeros((H,W),np.uint8);cv2.ellipse(el,tuple(rt['centro']),(rt['rx'],rt['ry']),0,0,360,255,-1)
    el=cv2.GaussianBlur(el,(0,0),4).astype(float)/255
    mix=(im*(1-el[...,None])+warp*el[...,None]).astype(np.uint8)
    res['cabecas'][nome]=salva('cab-'+nome,mix,alc);print(nome,'encaixe %.3f escala %.3f'%(v,s))

# ---- perfil ----
a,b,c,d=J['perfil']['caixa'];dx,dy=J['perfil']['desloca']
Mp=np.zeros_like(M);Mp[b:d,a:c]=M[b:d,a:c];Mp&=(yy<cy)
b_,g_,r_=[im[...,i].astype(int) for i in range(3)];azul=(b_>r_+12)  # camisa azul/marinho
azul=cv2.dilate(azul.astype(np.uint8),np.ones((5,5),np.uint8))>0
Mp&=~azul
T=np.float32([[1,0,dx],[0,1,dy]])
pim=cv2.warpAffine(im,T,(W,H));pal=cv2.warpAffine((Mp*255).astype(np.uint8),T,(W,H))
res['cabecas']['perfil']=salva('cab-perfil',pim,pal)
ys=np.nonzero(MF.any(1))[0];res['sola_y']=int(ys.max())
json.dump(res,open(os.path.join(D,'pecas.json'),'w'),indent=1)
nome=os.path.basename(os.path.normpath(D))
open(os.path.join(D,'pecas.js'),'w').write('/* gerado por recortar.py */\n(window.PECAS=window.PECAS||{})[%r]=%s;\n'%(nome,json.dumps(res)))

# folha de conferência: cada peça numa cor
cor=np.zeros_like(im);rng=np.random.RandomState(3)
for n,p in pecas.items():cor[p]=rng.randint(60,255,3)
vis=(im*.45+cor*.55).astype(np.uint8)[y0:y1,x0:x1]
for k,v in J['juntas'].items():cv2.circle(vis,(int(v[0]-x0),int(v[1]-y0)),4,(0,0,0),-1);cv2.circle(vis,(int(v[0]-x0),int(v[1]-y0)),3,(0,200,255),-1)
cv2.imwrite(os.path.join(D,'conferencia-pecas.jpg'),vis)
print('ok',len(res['pecas']),'peças',list(res['cabecas']))
