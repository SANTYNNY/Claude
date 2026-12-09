import cv2,sys
for spec in sys.argv[1:]:
    label,src,fr,x,y=spec.split('|'); cap=cv2.VideoCapture(src); cap.set(1,int(fr)); ok,f=cap.read(); h,w=f.shape[:2]
    px,py=int(float(x)*w),int(float(y)*h); p=f[py-2:py+3,px-2:px+3].reshape(-1,3).mean(0)
    print(f"{label:28s} #{int(p[2]):02x}{int(p[1]):02x}{int(p[0]):02x}")
