# Lê TODOS os quadros de um vídeo (pipe do ffmpeg, 320 px de largura) e grava métricas por quadro.
import sys, subprocess, json, numpy as np, cv2, csv
src, out = sys.argv[1], sys.argv[2]
info = json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','json',src]))['streams'][0]
W0,H0 = info['width'], info['height']; num,den = map(int, info['r_frame_rate'].split('/')); fps=num/den
W=320; H=int(round(H0*W/W0/2)*2)
p = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=10**8)
orb = cv2.ORB_create(400)
prev=None; prevh=None; prevkp=None; i=0
f=open(out,'w',newline=''); w=csv.writer(f)
w.writerow(['quadro','t','luma','sat','colorido','frac_pb','frac_amarelo','frac_amarelo_baixo','frac_branco','contraste','nitidez','dif','hist_dist','dx','dy','zoom','rot','inliers'])
win = np.hanning(W)[None,:]*np.hanning(H)[:,None]
while True:
    buf = p.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    img = np.frombuffer(buf,np.uint8).reshape(H,W,3)
    hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    b,gg,r = [img[:,:,k].astype(np.float32) for k in range(3)]
    rg=r-gg; yb=0.5*(r+gg)-b; colorido=float(np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2))
    s=hsv[:,:,1]; v=hsv[:,:,2]; hch=hsv[:,:,0]
    amarelo=(hch>=20)&(hch<=35)&(s>150)&(v>170)
    hist=cv2.calcHist([hsv],[0,1],None,[30,32],[0,180,0,256]); cv2.normalize(hist,hist)
    dif=hd=dx=dy=zoom=rot=0.0; inl=0
    if prev is not None:
        dif=float(np.mean(cv2.absdiff(g,prev)))
        hd=float(cv2.compareHist(prevh,hist,cv2.HISTCMP_BHATTACHARYYA))
        kp,des=orb.detectAndCompute(g,None)
        if prevkp is not None and des is not None and prevkp[1] is not None and len(kp)>8:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(prevkp[1],des)
            if len(m)>8:
                a=np.float32([prevkp[0][x.queryIdx].pt for x in m]); bb=np.float32([kp[x.trainIdx].pt for x in m])
                M,mask=cv2.estimateAffinePartial2D(a,bb,method=cv2.RANSAC,ransacReprojThreshold=2.0)
                if M is not None:
                    sc=float(np.hypot(M[0,0],M[1,0])); zoom=sc-1; rot=float(np.degrees(np.arctan2(M[1,0],M[0,0])))
                    dx=float(M[0,2])*W0/W; dy=float(M[1,2])*W0/W; inl=int(mask.sum())
        prevkp=(kp,des)
    else:
        kp,des=orb.detectAndCompute(g,None); prevkp=(kp,des)
    w.writerow([i,round(i/fps,4),round(float(g.mean()),2),round(float(s.mean()),2),round(colorido,2),
        round(float((s<25).mean()),4),round(float(amarelo.mean()),4),round(float(amarelo[int(H*0.6):].mean()),4),
        round(float(((s<30)&(v>215)).mean()),4),round(float(g.std()),2),round(float(cv2.Laplacian(g,cv2.CV_64F).var()),1),
        round(dif,2),round(hd,4),round(dx,2),round(dy,2),round(zoom,5),round(rot,3),inl])
    prev=g; prevh=hist; i+=1
f.close(); print(src,'quadros lidos:',i)
