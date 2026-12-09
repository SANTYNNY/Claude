import cv2,sys,numpy as np
out=sys.argv[1]; tiles=[]
for spec in sys.argv[2:]:
    label,src,fr,x0,y0,x1,y1=spec.split('|'); cap=cv2.VideoCapture(src); cap.set(1,int(fr)); ok,f=cap.read(); h,w=f.shape[:2]
    c=f[int(float(y0)*h):int(float(y1)*h),int(float(x0)*w):int(float(x1)*w)]; c=cv2.resize(c,(360,360))
    cv2.rectangle(c,(0,0),(360,30),(0,0,0),-1); cv2.putText(c,label,(6,22),0,0.6,(255,255,255),2); tiles.append(c)
while len(tiles)%4: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,len(tiles),4)]),[cv2.IMWRITE_JPEG_QUALITY,85])
