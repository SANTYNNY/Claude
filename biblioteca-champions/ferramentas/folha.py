# folha de recortes rotulados: SAIDA COLUNAS ALTURA "rotulo|video|quadro|x0|y0|x1|y1" ...
import cv2, numpy as np, sys
out=sys.argv[1]; cols=int(sys.argv[2]); H=int(sys.argv[3]); tiles=[]; caps={}
for spec in sys.argv[4:]:
    lab,src,fr,x0,y0,x1,y1=spec.split('|'); fr,x0,y0,x1,y1=map(int,(fr,x0,y0,x1,y1))
    cap=caps.setdefault(src,cv2.VideoCapture(src)); cap.set(cv2.CAP_PROP_POS_FRAMES,fr); ok,f=cap.read()
    c=f[y0:y1,x0:x1]; W=int(H*1.25); s=min(W/(x1-x0),H/(y1-y0)); w2,h2=int((x1-x0)*s),int((y1-y0)*s); c=cv2.resize(c,(w2,h2),interpolation=cv2.INTER_AREA)
    t=np.full((H+28,W,3),25,np.uint8); ox=(W-w2)//2; t[28:28+h2,ox:ox+w2]=c
    cv2.putText(t,lab,(4,20),cv2.FONT_HERSHEY_SIMPLEX,0.55,(255,255,255),1,cv2.LINE_AA); tiles.append(t)
Wmax=max(t.shape[1] for t in tiles); tiles=[np.pad(t,((0,0),(0,Wmax-t.shape[1]),(0,0)),constant_values=25) for t in tiles]
while len(tiles)%cols: tiles.append(np.full_like(tiles[0],25))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]),[cv2.IMWRITE_JPEG_QUALITY,88]); print(out)
