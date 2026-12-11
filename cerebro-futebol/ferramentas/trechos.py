# Detecta cortes e trechos a partir das métricas por quadro; resume cada trecho (duração, luz, cor, movimento de câmera, paleta).
import sys, csv, json, numpy as np, subprocess, cv2
from sklearn.cluster import KMeans
name=sys.argv[1]; src=f'v/{name}.mp4'
R=list(csv.DictReader(open(f'out/dados/{name}_metricas_por_quadro.csv')))
A={k:np.array([float(r[k]) for r in R]) for k in R[0]}
n=len(R); fps=round(1/(A['t'][1]-A['t'][0]))
hd=A['hist_dist']; dif=A['dif']
# limiar adaptativo: pico local acima de mediana móvel + valor absoluto
cuts=[0]
minlen=max(2,int(fps*0.08))
for i in range(1,n):
    lo=max(0,i-int(fps)); loc=np.median(hd[lo:i]) if i>lo else 0
    if (hd[i]>0.32 and hd[i]>loc*3+0.12) or (dif[i]>45 and hd[i]>0.2):
        if i-cuts[-1]>=minlen: cuts.append(i)
cuts.append(n)
# flashes brancos
flashes=[int(i) for i in range(1,n-1) if A['luma'][i]>175 and A['luma'][i]-A['luma'][i-1]>40]
def cam(a,b):
    if b-a<3: return 'curto',{}
    dx=A['dx'][a+1:b]; dy=A['dy'][a+1:b]; z=A['zoom'][a+1:b]; rt=A['rot'][a+1:b]
    sx,sy,sz=dx.sum(),dy.sum(),np.log1p(z).sum()
    jit=float(np.std(np.diff(dx))+np.std(np.diff(dy)))
    d={'pan_x_px':round(float(sx),1),'tilt_y_px':round(float(sy),1),'zoom_total_%':round(float(np.expm1(sz)*100),2),'tremor':round(jit,2),'rot_total_graus':round(float(rt.sum()),2)}
    lab=[]
    if abs(sz)>0.03: lab.append('zoom-in' if sz>0 else 'zoom-out')
    if abs(sx)>40: lab.append('pan-esq' if sx>0 else 'pan-dir')   # conteúdo indo p/ direita = câmera p/ esquerda
    if abs(sy)>40: lab.append('tilt-cima' if sy>0 else 'tilt-baixo')
    if jit>3: lab.append('tremor/shake')
    if not lab: lab.append('parado' if jit<0.8 else 'leve-deriva')
    return '+'.join(lab),d
cap=cv2.VideoCapture(src)
tr=[]
for k in range(len(cuts)-1):
    a,b=cuts[k],cuts[k+1]; m=(a+b)//2
    cap.set(cv2.CAP_PROP_POS_FRAMES,m); ok,img=cap.read()
    pal=[]
    if ok:
        sm=cv2.resize(img,(96,int(96*img.shape[0]/img.shape[1]))).reshape(-1,3)[:,::-1]
        km=KMeans(5,n_init=2,random_state=0).fit(sm); cnt=np.bincount(km.labels_,minlength=5)
        for c in np.argsort(-cnt): pal.append(['#%02x%02x%02x'%tuple(int(x) for x in km.cluster_centers_[c]),round(cnt[c]/cnt.sum(),2)])
    lab,d=cam(a,b)
    tr.append({'trecho':k+1,'q_ini':a,'q_fim':b-1,'t_ini':round(a/fps,2),'t_fim':round(b/fps,2),'dur_s':round((b-a)/fps,2),
      'luma':round(float(A['luma'][a:b].mean()),1),'sat':round(float(A['sat'][a:b].mean()),1),'frac_pb':round(float(A['frac_pb'][a:b].mean()),2),
      'amarelo_baixo':round(float(A['frac_amarelo_baixo'][a:b].mean()),3),'camera':lab,**d,'paleta':pal})
durs=np.array([t['dur_s'] for t in tr])
res={'video':name,'fps':fps,'quadros':n,'duracao_s':round(n/fps,2),'cortes':len(tr)-1,'cortes_por_min':round((len(tr)-1)/(n/fps)*60,1),
 'plano_medio_s':round(float(durs.mean()),2),'plano_mediano_s':round(float(np.median(durs)),2),'p10_s':round(float(np.percentile(durs,10)),2),'p90_s':round(float(np.percentile(durs,90)),2),
 'flashes_brancos_t':[round(i/fps,2) for i in flashes],'trechos':tr}
json.dump(res,open(f'out/dados/{name}_trechos.json','w'),ensure_ascii=False,indent=1)
print(name,{k:v for k,v in res.items() if k not in('trechos','flashes_brancos_t')},'flashes',len(flashes))
