# Classifica cada 0,25 s como "apresentador (facecam)" ou "inserção" comparando com quadros de referência do cenário do apresentador
import sys, cv2, numpy as np, json
name=sys.argv[1]; refs=[int(x) for x in sys.argv[2].split(',')]
cap=cv2.VideoCapture(f'v/{name}.mp4'); fps=cap.get(cv2.CAP_PROP_FPS); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
def H(im):
    im=cv2.resize(im,(160,90)); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    # só as bordas (cenário), o centro tem o rosto/gestos
    m=np.ones((90,160),np.uint8); m[15:,40:120]=0
    h=cv2.calcHist([hsv],[0,1],m,[30,16],[0,180,0,256]); cv2.normalize(h,h); return h
R=[]
for q in refs:
    cap.set(cv2.CAP_PROP_POS_FRAMES,q); ok,im=cap.read(); R.append(H(im))
step=int(round(fps/4)); lab=[]; i=0
cap.set(cv2.CAP_PROP_POS_FRAMES,0)
while True:
    ok=cap.grab()
    if not ok: break
    if i%step==0:
        ok,im=cap.retrieve(); s=max(cv2.compareHist(r,H(im),cv2.HISTCMP_CORREL) for r in R); lab.append(1 if s>0.80 else 0)
    i+=1
lab=np.array(lab); dt=step/fps
# suaviza (remove blips de 1 amostra)
for k in range(1,len(lab)-1):
    if lab[k-1]==lab[k+1]!=lab[k]: lab[k]=lab[k-1]
runs=[]; st=0
for k in range(1,len(lab)+1):
    if k==len(lab) or lab[k]!=lab[st]: runs.append((int(lab[st]),round(st*dt,2),round((k-st)*dt,2))); st=k
fc=[r[2] for r in runs if r[0]==1]; br=[r[2] for r in runs if r[0]==0]
out={'video':name,'tela_apresentador_%':round(lab.mean()*100,1),'blocos_apresentador':len(fc),'apresentador_bloco_mediano_s':float(np.median(fc)),'apresentador_bloco_medio_s':round(float(np.mean(fc)),1),
 'insercoes':len(br),'insercao_mediana_s':float(np.median(br)),'insercao_media_s':round(float(np.mean(br)),1),'blocos':runs}
json.dump(out,open(f'out/dados/{name}_apresentador_x_insercoes.json','w'))
print({k:v for k,v in out.items() if k!='blocos'})
# primeiros 2 min
print([r for r in runs if r[1]<120])
