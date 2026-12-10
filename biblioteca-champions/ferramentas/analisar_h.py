# Análise quadro a quadro (vídeos horizontais 16:9). Lê TODOS os quadros.
import cv2, numpy as np, json, sys, os, csv
cv2.setNumThreads(1)
src, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(f"{out}/{name}", exist_ok=True)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
orb = cv2.ORB_create(600)
prev=prevh=None; prevkp=None; rows=[]; thumbs={}
i=0
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f,(320,180), interpolation=cv2.INTER_AREA); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
    hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); h=cv2.calcHist([hsv],[0,1],None,[30,16],[0,180,0,256]); cv2.normalize(h,h)
    r={"f":i,"t":round(i/fps,3),"bright":round(float(g.mean()),2),"sat":round(float(hsv[...,1].mean()),2),
       "dark_frac":round(float((g<30).mean()),3)}
    kp,des=orb.detectAndCompute(g,None)
    if prev is not None:
        r["diff"]=round(float(np.abs(g.astype(int)-prev.astype(int)).mean()),2)
        r["hist"]=round(float(cv2.compareHist(prevh,h,cv2.HISTCMP_BHATTACHARYYA)),3)
        tx=ty=0; sc=1; rot=0; inl_n=0
        if prevkp[1] is not None and des is not None and len(kp)>10:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(prevkp[1],des)
            if len(m)>10:
                p1=np.float32([prevkp[0][x.queryIdx].pt for x in m]); p2=np.float32([kp[x.trainIdx].pt for x in m])
                M,inl=cv2.estimateAffinePartial2D(p1,p2)
                if M is not None:
                    sc=float(np.hypot(M[0,0],M[1,0])); rot=float(np.degrees(np.arctan2(M[1,0],M[0,0]))); tx=float(M[0,2]); ty=float(M[1,2]); inl_n=int(inl.sum())
        r.update(tx=round(tx,2),ty=round(ty,2),scale=round(sc,4),rot=round(rot,3),inliers=inl_n)
    rows.append(r)
    if i%12==0: thumbs[i]=s.copy()
    prev=g; prevh=h; prevkp=(kp,des); i+=1
cap.release(); n=i
# held frames (animação "em 2s"): quadro idêntico ao anterior
for r in rows[1:]: r["held"]= int(r["diff"]<0.35)
cuts=[0]
for r in rows[1:]:
    if r["hist"]>0.30 or r["diff"]>35:
        if r["f"]-cuts[-1]>=4: cuts.append(r["f"])
bounds=list(zip(cuts,cuts[1:]+[n]))
need=set()
for a,b in bounds: need.update([a,(a+b)//2,b-1])
cap=cv2.VideoCapture(src); full={}; j=0
os.makedirs(f"{out}/{name}/quadros-chave",exist_ok=True)
while True:
    ok,f=cap.read()
    if not ok: break
    if j in need: full[j]=f
    j+=1
from sklearn.cluster import KMeans
shots=[]
for k,(a,b) in enumerate(bounds):
    seg=rows[a+1:b]
    zoom=float(np.prod([x.get("scale",1) for x in seg])) if seg else 1
    mid=full[(a+b)//2]
    px=cv2.resize(mid,(96,54)).reshape(-1,3).astype(float)
    km=KMeans(6,n_init=3,random_state=0).fit(px)
    cnt=np.bincount(km.labels_,minlength=6); order=np.argsort(-cnt)
    pal=[("#%02x%02x%02x"%tuple(int(c) for c in km.cluster_centers_[o][::-1]), round(cnt[o]/len(px),3)) for o in order]
    cv2.imwrite(f"{out}/{name}/quadros-chave/p{k:03d}_f{(a+b)//2:05d}.jpg", cv2.resize(mid,(960,540),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,82])
    held=float(np.mean([x["held"] for x in seg])) if seg else 0
    shots.append(dict(plano=k,q0=a,q1=b-1,t0=round(a/fps,2),t1=round(b/fps,2),dur=round((b-a)/fps,2),
        pan_x=round(sum(x.get("tx",0) for x in seg),1),pan_y=round(sum(x.get("ty",0) for x in seg),1),
        zoom=round(zoom,3),rot=round(sum(x.get("rot",0) for x in seg),2),
        diff_medio=round(float(np.mean([x["diff"] for x in seg])) if seg else 0,2),
        quadros_repetidos=round(held,2),brilho=round(float(np.mean([x["bright"] for x in rows[a:b]])),1),
        saturacao=round(float(np.mean([x["sat"] for x in rows[a:b]])),1),paleta=pal))
json.dump(dict(video=name,fps=fps,quadros=n,planos=shots),open(f"{out}/{name}/planos.json","w"),ensure_ascii=False,indent=1)
with open(f"{out}/{name}/metricas_por_quadro.csv","w",newline="") as fh:
    keys=["f","t","bright","sat","dark_frac","diff","hist","tx","ty","scale","rot","inliers","held"]
    w=csv.DictWriter(fh,fieldnames=keys); w.writeheader()
    for r in rows: w.writerow({k:r.get(k,"") for k in keys})
# folhas de contato: 1 quadro a cada 12 (2 por segundo), grade 6x6
os.makedirs(f"{out}/{name}/folhas",exist_ok=True)
keys=sorted(thumbs); per=36; cutset=set(cuts)
for si in range(0,len(keys),per):
    grid=np.full((6*200,6*320,3),20,np.uint8)
    for idx,fr in enumerate(keys[si:si+per]):
        y,x=divmod(idx,6); cell=np.full((200,320,3),20,np.uint8); cell[20:]=thumbs[fr]
        cv2.putText(cell,f"q{fr} {fr/fps:6.2f}s",(4,15),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,255,255),1)
        grid[y*200:(y+1)*200,x*320:(x+1)*320]=cell
    cv2.imwrite(f"{out}/{name}/folhas/folha_{si//per:03d}.jpg",grid,[cv2.IMWRITE_JPEG_QUALITY,78])
print(name,n,"quadros",len(shots),"planos",flush=True)
