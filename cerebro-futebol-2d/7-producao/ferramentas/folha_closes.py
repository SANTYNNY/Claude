import cv2,sys,numpy as np
# args: out.jpg  ep:segundo:x0:y0:x1:y1:rotulo ...
L={l.split('|')[0]:l.strip().split('|')[1] for l in open('lista.txt')}
out=sys.argv[1]; tiles=[]
for spec in sys.argv[2:]:
    ep,t,x0,y0,x1,y1,lab=spec.split(':'); cap=cv2.VideoCapture(L[ep]); cap.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000); ok,f=cap.read()
    h,w=f.shape[:2]; c=f[int(float(y0)*h):int(float(y1)*h),int(float(x0)*w):int(float(x1)*w)]
    c=cv2.resize(c,(480,480)); cv2.rectangle(c,(0,0),(480,26),(0,0,0),-1)
    cv2.putText(c,lab,(5,19),0,0.55,(0,255,255),1); tiles.append(c)
while len(tiles)%4: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,len(tiles),4)]),[cv2.IMWRITE_JPEG_QUALITY,85])
