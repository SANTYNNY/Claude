# Folhas de contato: 1 quadro a cada N (lê o vídeo sequencialmente, sem pular decodificação). Rótulo = nº do quadro e tempo.
import sys, cv2, numpy as np, os
name, step, cols, rows, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
q0=int(sys.argv[6]) if len(sys.argv)>6 else 0; q1=int(sys.argv[7]) if len(sys.argv)>7 else 10**9; tag=sys.argv[8] if len(sys.argv)>8 else ""
cap=cv2.VideoCapture(f'v/{name}.mp4'); fps=cap.get(cv2.CAP_PROP_FPS)
od=f'out/folhas-de-contato/{name}{tag}'; os.makedirs(od,exist_ok=True)
th=None; buf=[]; sheet=0; i=0
def flush():
    global buf,sheet
    if not buf: return
    h,w=buf[0].shape[:2]; S=np.full((rows*h,cols*w,3),20,np.uint8)
    for k,im in enumerate(buf): S[(k//cols)*h:(k//cols+1)*h,(k%cols)*w:(k%cols+1)*w]=im
    cv2.imwrite(f'{od}/folha_{sheet:03d}.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,82]); sheet+=1; buf=[]
while True:
    ok,img=cap.read()
    if not ok: break
    if i>q1: break
    if i>=q0 and (i-q0)%step==0:
        h=int(img.shape[0]*tw/img.shape[1]); t=cv2.resize(img,(tw,h),interpolation=cv2.INTER_AREA)
        lab=f'q{i} {int(i/fps//60)}:{i/fps%60:05.2f}'
        cv2.rectangle(t,(0,0),(len(lab)*7+6,15),(0,0,0),-1); cv2.putText(t,lab,(3,11),cv2.FONT_HERSHEY_SIMPLEX,0.38,(255,255,255),1,cv2.LINE_AA)
        buf.append(t)
        if len(buf)==cols*rows: flush()
    i+=1
flush(); print(name,'quadros',i,'folhas',sheet)
