import cv2,sys,numpy as np
# args: out.jpg  src:frame:x0:y0:x1:y1(fractions) ...
out=sys.argv[1]; tiles=[]
for spec in sys.argv[2:]:
    src,fr,x0,y0,x1,y1=spec.split(':'); cap=cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_FRAMES,int(fr)); ok,f=cap.read()
    h,w=f.shape[:2]; c=f[int(float(y0)*h):int(float(y1)*h),int(float(x0)*w):int(float(x1)*w)]
    c=cv2.resize(c,(500,int(500*c.shape[0]/c.shape[1]))); c=cv2.resize(c,(500,500)) if True else c
    cv2.putText(c,f"f{fr}",(5,20),0,0.6,(0,255,255),2); tiles.append(c)
while len(tiles)%3: tiles.append(np.zeros_like(tiles[0]))
rows=[np.hstack(tiles[i:i+3]) for i in range(0,len(tiles),3)]
cv2.imwrite(out,np.vstack(rows))
