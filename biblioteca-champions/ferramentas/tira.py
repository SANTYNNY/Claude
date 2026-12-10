# tira de quadros consecutivos: video q0 q1 x0 y0 x1 y1 saida [passo] [larg]
import cv2, numpy as np, sys
src,q0,q1,x0,y0,x1,y1,out=sys.argv[1:9]; step=int(sys.argv[9]) if len(sys.argv)>9 else 1; W=int(sys.argv[10]) if len(sys.argv)>10 else 200
q0,q1,x0,y0,x1,y1=map(int,(q0,q1,x0,y0,x1,y1))
cap=cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_FRAMES,q0); cells=[]; prev=None
for q in range(q0,q1+1):
    ok,f=cap.read()
    if not ok: break
    if (q-q0)%step: continue
    c=f[y0:y1,x0:x1]; H=int(W*(y1-y0)/(x1-x0)); c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)
    same = prev is not None and np.abs(c.astype(int)-prev.astype(int)).mean()<1.0
    prev=c.copy(); cell=np.full((H+16,W,3),20,np.uint8); cell[16:]=c
    cv2.putText(cell,f"q{q}"+(" =" if same else ""),(2,12),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,255,255) if same else (255,255,255),1)
    cells.append(cell)
per=12; rows=[]
for i in range(0,len(cells),per):
    r=cells[i:i+per]; r+= [np.full_like(cells[0],20)]*(per-len(r)); rows.append(np.hstack(r))
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,85]); print(out,len(cells))
