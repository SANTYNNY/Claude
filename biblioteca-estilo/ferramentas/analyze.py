import cv2, numpy as np, json, sys, os
from sklearn.cluster import KMeans
src, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(f"{out}/{name}/key", exist_ok=True); os.makedirs(f"{out}/{name}/sheets", exist_ok=True)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
orb = cv2.ORB_create(500)
prev=None; prevh=None; prevkp=None; rows=[]; thumbs={}
i=0
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f,(180,320)); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
    hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); h=cv2.calcHist([hsv],[0,1],None,[30,16],[0,180,0,256]); cv2.normalize(h,h)
    r={"f":i,"t":round(i/fps,3),"bright":float(g.mean()),"sat":float(hsv[...,1].mean())}
    if prev is not None:
        r["diff"]=float(np.abs(g.astype(int)-prev.astype(int)).mean())
        r["hist"]=float(cv2.compareHist(prevh,h,cv2.HISTCMP_BHATTACHARYYA))
        # global motion
        kp,des=orb.detectAndCompute(g,None)
        tx=ty=0; sc=1; rot=0
        if prevkp[1] is not None and des is not None and len(kp)>10:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(prevkp[1],des)
            if len(m)>10:
                p1=np.float32([prevkp[0][x.queryIdx].pt for x in m]); p2=np.float32([kp[x.trainIdx].pt for x in m])
                M,inl=cv2.estimateAffinePartial2D(p1,p2)
                if M is not None:
                    sc=float(np.hypot(M[0,0],M[1,0])); rot=float(np.degrees(np.arctan2(M[1,0],M[0,0]))); tx=float(M[0,2]); ty=float(M[1,2])
        r.update(tx=tx,ty=ty,scale=sc,rot=rot); prevkp=(kp,des)
    else:
        kp,des=orb.detectAndCompute(g,None); prevkp=(kp,des)
    rows.append(r)
    if i%10==0: thumbs[i]=cv2.resize(f,(180,320))
    prev=g; prevh=h; i+=1
cap.release()
n=i
# cuts
cuts=[0]
for r in rows[1:]:
    if r["hist"]>0.35 or r["diff"]>40:
        if r["f"]-cuts[-1]>=3: cuts.append(r["f"])
shots=[]
cap=cv2.VideoCapture(src)
frames_needed=set()
bounds=list(zip(cuts,cuts[1:]+[n]))
for a,b in bounds:
    frames_needed.update([a,(a+b)//2,b-1])
full={}
j=0
while True:
    ok,f=cap.read()
    if not ok: break
    if j in frames_needed: full[j]=f
    j+=1
for k,(a,b) in enumerate(bounds):
    seg=rows[a+1:b]
    def agg(key): return float(np.sum([x.get(key,0) for x in seg])) if seg else 0
    zoom=float(np.prod([x.get("scale",1) for x in seg])) if seg else 1
    mid=full[(a+b)//2]
    px=cv2.resize(mid,(90,160)).reshape(-1,3).astype(float)
    km=KMeans(6,n_init=3,random_state=0).fit(px)
    cnt=np.bincount(km.labels_); order=np.argsort(-cnt)
    pal=[("#%02x%02x%02x"%tuple(int(c) for c in km.cluster_centers_[o][::-1]), round(cnt[o]/len(px),3)) for o in order]
    for tag,fr in (("a",a),("m",(a+b)//2),("z",b-1)):
        cv2.imwrite(f"{out}/{name}/key/s{k:02d}_{tag}_f{fr:04d}.jpg", full[fr],[cv2.IMWRITE_JPEG_QUALITY,85])
    shots.append(dict(shot=k,start=a,end=b-1,t0=round(a/fps,2),t1=round(b/fps,2),dur=round((b-a)/fps,2),
        pan_x=round(agg("tx"),1),pan_y=round(agg("ty"),1),zoom=round(zoom,3),rot=round(agg("rot"),2),
        mean_diff=round(float(np.mean([x["diff"] for x in seg])) if seg else 0,2),palette=pal))
json.dump(dict(name=name,fps=fps,frames=n,shots=shots,rows=rows),open(f"{out}/{name}/analysis.json","w"))
# contact sheets: every 10th frame, 6x5 grid, labeled
keys=sorted(thumbs); per=30
for si in range(0,len(keys),per):
    grid=np.zeros((5*340,6*180,3),np.uint8)
    for idx,fr in enumerate(keys[si:si+per]):
        y,x=divmod(idx,6); t=thumbs[fr].copy()
        cell=np.zeros((340,180,3),np.uint8); cell[20:]=t
        cv2.putText(cell,f"f{fr} {fr/fps:.2f}s",(3,15),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,255,255),1)
        grid[y*340:(y+1)*340,x*180:(x+1)*180]=cell
    cv2.imwrite(f"{out}/{name}/sheets/sheet_{si//per:02d}.jpg",grid,[cv2.IMWRITE_JPEG_QUALITY,80])
print(name,n,"frames",len(shots),"shots")
for s in shots: print(s["shot"],s["t0"],s["t1"],"pan",s["pan_x"],s["pan_y"],"zoom",s["zoom"],"rot",s["rot"],"md",s["mean_diff"])
