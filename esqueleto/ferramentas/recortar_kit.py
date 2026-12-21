"""Recorta um KIT de personagem (3 folhas: corpo, rostos, mãos) em peças para o esqueleto.
uso: python3 esqueleto/ferramentas/recortar_kit.py esqueleto/personagens/<nome>
Lê kit.json e grava pecas/*.png, pecas.json e pecas.js (mesmo formato do recortar.py, mais 'maos')."""
import sys, os, json, numpy as np, cv2
D=sys.argv[1]; K=json.load(open(os.path.join(D,'kit.json')))
out=os.path.join(D,'pecas'); os.makedirs(out,exist_ok=True)

def mascara(img):
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    bgish=((hsv[...,1]<30)&(hsv[...,2]>200)).astype(np.uint8)
    n,lab=cv2.connectedComponents(bgish,connectivity=4)
    borda=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    fg=(~np.isin(lab,borda[borda>0])).astype(np.uint8)*255
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return fg>0
def salva(nome,rgb,alpha):
    ys,xs=np.nonzero(alpha>0);a,b,c,d=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    cv2.imwrite(os.path.join(out,nome+'.png'),np.dstack([rgb[b:d,a:c],alpha[b:d,a:c]]))
    return {'png':'pecas/'+nome+'.png','x':int(a),'y':int(b),'w':int(c-a),'h':int(d-b)}
def caixa(M,b):
    x,y,w,h=b;r=np.zeros_like(M);r[y:y+h,x:x+w]=M[y:y+h,x:x+w];return r

# ---------------- corpo ----------------
C=K['corpo'];im=cv2.imread(os.path.join(D,C['imagem']));H,W=im.shape[:2];M=mascara(im)
x0,y0,x1,y1=C['frente'];MF=caixa(M,[x0,y0,x1-x0,y1-y0])
j={k:np.array(v,float) for k,v in C['juntas'].items()}
OSSOS={'tronco':('quadril','pescocoBase',95),'quadril':('ancaE','ancaD',38),
 'bracoE':('ombroE','cotoveloE',34),'anteE':('cotoveloE','pulsoE',26),'maoE':('pulsoE','maoPontaE',26),
 'bracoD':('ombroD','cotoveloD',34),'anteD':('cotoveloD','pulsoD',26),'maoD':('pulsoD','maoPontaD',26),
 'coxaE':('ancaE','joelhoE',44),'canelaE':('joelhoE','tornozeloE',32),'peE':('tornozeloE','dedoPeE',34),
 'coxaD':('ancaD','joelhoD',44),'canelaD':('joelhoD','tornozeloD',32),'peD':('tornozeloD','dedoPeD',34)}
PAI={'anteE':'cotoveloE','maoE':'pulsoE','anteD':'cotoveloD','maoD':'pulsoD','canelaE':'joelhoE','peE':'tornozeloE','canelaD':'joelhoD','peD':'tornozeloD','bracoE':'ombroE','bracoD':'ombroD','coxaE':'ancaE','coxaD':'ancaD'}
yy,xx=np.mgrid[0:H,0:W].astype(float)
def dseg(a,b):
    ab=b-a;t=np.clip(((xx-a[0])*ab[0]+(yy-a[1])*ab[1])/(ab@ab),0,1)
    return np.hypot(xx-(a[0]+t*ab[0]),yy-(a[1]+t*ab[1]))
cy=C['corte_cabeca_y'];cab=MF&(yy<cy)
nomes=list(OSSOS);dist=np.stack([dseg(j[a],j[b])/r for a,b,r in OSSOS.values()]);dono=np.argmin(dist,0)
res={'juntas':C['juntas'],'cabeca':C['cabeca'],'pecas':{},'cabecas':{},'maos':{}}
for i,n in enumerate(nomes):
    p=MF&~cab&(dono==i)
    if n in PAI:
        c=j[PAI[n]];p|=MF&~cab&(np.hypot(xx-c[0],yy-c[1])<OSSOS[n][2]*1.05)&(dist[i]<1.9)
    res['pecas'][n]=salva(n,im,(p*255).astype(np.uint8))
ys=np.nonzero(MF.any(1))[0];res['sola_y']=int(ys.max())
# cabeça do corpo (referência de tamanho e posição)
cx0=j['pescocoTopo'][0];hb=cab&(np.abs(xx-cx0)<170)
hy,hx=np.nonzero(hb);hx0,hx1,hy0=hx.min(),hx.max(),hy.min()
res['cabecas']['corpo']=salva('cab-corpo',im,(hb*255).astype(np.uint8))
b_,g_,r_=[im[...,i].astype(int) for i in range(3)]
azul=cv2.dilate((b_>r_+12).astype(np.uint8),np.ones((5,5),np.uint8))>0
for nome,v in C['vistas'].items():
    x,y,x2,y2=v['caixa'];m=caixa(M,[x,y,x2-x,y2-y])&~azul
    n_,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));big=1+np.argmax(st[1:,4]);m=lab==big
    my,mx=np.nonzero(m)
    # alinha: topo do cabelo e centro do crânio com a cabeça da frente
    dx=(hx0+hx1)/2-(mx.min()+mx.max())/2;dy=hy0-my.min()
    T=np.float32([[1,0,dx],[0,1,dy]])
    res['cabecas'][nome]=salva('cab-'+nome,cv2.warpAffine(im,T,(W,H)),cv2.warpAffine((m*255).astype(np.uint8),T,(W,H)))
    res['cabecas'][nome]['olha']=v['olha']

# ---------------- rostos: cabeças inteiras, no tamanho da cabeça do corpo ----------------
R=K['rostos'];ri=cv2.imread(os.path.join(D,R['imagem']));RM=mascara(ri)
bw=hx1-hx0
for nome,b in R['cabecas'].items():
    m=caixa(RM,b);my,mx=np.nonzero(m)
    s=bw/(mx.max()-mx.min())
    A=np.float32([[s,0,(hx0+hx1)/2-s*(mx.min()+mx.max())/2],[0,s,hy0-s*my.min()]])
    res['cabecas'][nome]=salva('cab-'+nome,cv2.warpAffine(ri,A,(W,H),flags=cv2.INTER_AREA),cv2.warpAffine((m*255).astype(np.uint8),A,(W,H),flags=cv2.INTER_AREA))
    print('rosto',nome,'escala %.3f'%s)

# ---------------- mãos: no tamanho da mão do corpo ----------------
Mo=K['maos'];mi=cv2.imread(os.path.join(D,Mo['imagem']));MM=mascara(mi)
ref=Mo['formas'][Mo['referencia']]['E'];lref=np.hypot(*np.subtract(ref['ponta'],ref['pulso']))
lcorpo=np.hypot(*(j['maoPontaE']-j['pulsoE']))
s=lcorpo/lref*1.25  # a mão do corpo está meio fechada; a aberta é maior
for forma,lados in Mo['formas'].items():
    res['maos'][forma]={}
    for l,v in lados.items():
        m=caixa(MM,v['caixa']);m=cv2.resize(m.astype(np.uint8)*255,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        rgb=cv2.resize(mi,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        info=salva('mao-%s-%s'%(forma,l),rgb,m)
        info['pulso']=[v['pulso'][0]*s,v['pulso'][1]*s];info['ponta']=[v['ponta'][0]*s,v['ponta'][1]*s]
        res['maos'][forma][l]=info
print('mãos escala %.3f'%s)
json.dump(res,open(os.path.join(D,'pecas.json'),'w'),indent=1)
nome=os.path.basename(os.path.normpath(D))
open(os.path.join(D,'pecas.js'),'w').write('/* gerado por recortar_kit.py */\n(window.PECAS=window.PECAS||{})[%r]=%s;\n'%(nome,json.dumps(res)))
cor=np.zeros_like(im);rng=np.random.RandomState(3)
for n in nomes:
    p=cv2.imread(os.path.join(D,res['pecas'][n]['png']),cv2.IMREAD_UNCHANGED);q=res['pecas'][n]
    cor[q['y']:q['y']+q['h'],q['x']:q['x']+q['w']][p[...,3]>0]=rng.randint(60,255,3)
vis=(im*.45+cor*.55).astype(np.uint8)
for k,v in C['juntas'].items():cv2.circle(vis,tuple(int(a) for a in v),5,(0,200,255),-1)
cv2.imwrite(os.path.join(D,'conferencia-pecas.jpg'),vis[y0:y1,x0:x1])
print('ok',len(res['pecas']),'peças',list(res['cabecas']))
