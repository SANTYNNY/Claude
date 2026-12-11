# Lê TODOS os quadros de um vídeo horizontal: métricas por quadro, cortes, movimento de câmera, paleta por plano, folhas de contato.
import cv2, numpy as np, json, sys, os, csv
from sklearn.cluster import KMeans
src, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
D=f"{out}/{name}"; [os.makedirs(f"{D}/{d}",exist_ok=True) for d in ("key","sheets")]
cap=cv2.VideoCapture(src); fps=cap.get(cv2.CAP_PROP_FPS)
orb=cv2.ORB_create(400); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
prev=prevh=prevkp=None; rows=[]; thumbs={}; i=0
while True:
    ok,f=cap.read()
    if not ok: break
    s=cv2.resize(f,(320,180)); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
    hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); h=cv2.calcHist([hsv],[0,1],None,[30,16],[0,180,0,256]); cv2.normalize(h,h)
    r={"f":i,"t":round(i/fps,3),"bright":round(float(g.mean()),2),"sat":round(float(hsv[...,1].mean()),2),"diff":0,"hist":0,"tx":0,"ty":0,"scale":1,"rot":0}
    kp,des=orb.detectAndCompute(g,None)
    if prev is not None:
        r["diff"]=round(float(np.abs(g.astype(int)-prev.astype(int)).mean()),2)
        r["hist"]=round(float(cv2.compareHist(prevh,h,cv2.HISTCMP_BHATTACHARYYA)),3)
        if prevkp[1] is not None and des is not None and len(kp)>10 and len(prevkp[0])>10:
            m=bf.match(prevkp[1],des)
            if len(m)>10:
                p1=np.float32([prevkp[0][x.queryIdx].pt for x in m]); p2=np.float32([kp[x.trainIdx].pt for x in m])
                M,_=cv2.estimateAffinePartial2D(p1,p2)
                if M is not None:
                    r.update(scale=round(float(np.hypot(M[0,0],M[1,0])),4),rot=round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),3),tx=round(float(M[0,2]),2),ty=round(float(M[1,2]),2))
    prevkp=(kp,des); rows.append(r)
    if i%6==0: thumbs[i]=s.copy()
    prev=g; prevh=h; i+=1
cap.release(); n=i
cuts=[0]
for r in rows[1:]:
    if (r["hist"]>0.30 or r["diff"]>35) and r["f"]-cuts[-1]>=4: cuts.append(r["f"])
bounds=list(zip(cuts,cuts[1:]+[n]))
need=set()
for a,b in bounds: need.add((a+b)//2)
cap=cv2.VideoCapture(src); full={}; j=0
while True:
    ok,f=cap.read()
    if not ok: break
    if j in need: full[j]=cv2.resize(f,(960,540))
    j+=1
shots=[]
for k,(a,b) in enumerate(bounds):
    seg=rows[a+1:b]
    zoom=float(np.prod([x["scale"] for x in seg])) if seg else 1
    mid=full[(a+b)//2]; px=cv2.resize(mid,(160,90)).reshape(-1,3).astype(float)
    km=KMeans(6,n_init=3,random_state=0).fit(px); cnt=np.bincount(km.labels_,minlength=6); order=np.argsort(-cnt)
    pal=[("#%02x%02x%02x"%tuple(int(c) for c in km.cluster_centers_[o][::-1]),round(cnt[o]/len(px),3)) for o in order]
    cv2.imwrite(f"{D}/key/s{k:03d}_f{(a+b)//2:05d}.jpg",mid,[cv2.IMWRITE_JPEG_QUALITY,85])
    shots.append(dict(shot=k,start=a,end=b-1,t0=round(a/fps,2),t1=round(b/fps,2),dur=round((b-a)/fps,2),
      pan_x=round(sum(x["tx"] for x in seg),1),pan_y=round(sum(x["ty"] for x in seg),1),zoom=round(zoom,3),
      rot=round(sum(x["rot"] for x in seg),2),mean_diff=round(float(np.mean([x["diff"] for x in seg])) if seg else 0,2),palette=pal))
with open(f"{D}/{name}_metricas_por_quadro.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(dict(name=name,fps=fps,frames=n,shots=shots),open(f"{D}/{name}_planos.json","w"),indent=1)
keys=sorted(thumbs); per=48
for si in range(0,len(keys),per):
    grid=np.zeros((8*200,6*320,3),np.uint8)
    for idx,fr in enumerate(keys[si:si+per]):
        y,x=divmod(idx,6); cell=np.zeros((200,320,3),np.uint8); cell[20:]=thumbs[fr]
        mark=" CORTE" if fr in cuts else ""
        cv2.putText(cell,f"f{fr} {fr/fps:.2f}s{mark}",(3,15),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,255,255) if mark else (255,255,255),1)
        grid[y*200:(y+1)*200,x*320:(x+1)*320]=cell
    cv2.imwrite(f"{D}/sheets/sheet_{si//per:03d}.jpg",grid,[cv2.IMWRITE_JPEG_QUALITY,78])
print(name,n,"quadros",len(shots),"planos")
