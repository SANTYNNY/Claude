# Extrai quadros exatos (por número) em 960 px e monta grades 2x2 para inspeção de detalhe
import sys, cv2, numpy as np, os
name=sys.argv[1]; qs=[int(x) for x in sys.argv[2].split(',')]; tag=sys.argv[3]
cap=cv2.VideoCapture(f'v/{name}.mp4'); fps=cap.get(cv2.CAP_PROP_FPS)
od='out/quadros-chave'; os.makedirs(od,exist_ok=True); ims=[]
for q in qs:
    cap.set(cv2.CAP_PROP_POS_FRAMES,q); ok,im=cap.read()
    if not ok: continue
    im=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{od}/{name}_q{q:06d}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,90])
    lab=f'{name} q{q} {int(q/fps//60)}:{q/fps%60:05.2f}'; t=im.copy()
    cv2.rectangle(t,(0,0),(len(lab)*11+8,24),(0,0,0),-1); cv2.putText(t,lab,(4,17),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),1,cv2.LINE_AA); ims.append(t)
for k in range(0,len(ims),4):
    g=ims[k:k+4]+[np.zeros_like(ims[0])]*(4-len(ims[k:k+4]))
    cv2.imwrite(f'out/grade_{tag}_{k//4}.jpg',np.vstack([np.hstack(g[:2]),np.hstack(g[2:])]),[cv2.IMWRITE_JPEG_QUALITY,85])
print('ok',len(ims))
