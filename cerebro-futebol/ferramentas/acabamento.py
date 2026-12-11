# Mede acabamento: vinheta (borda x centro), grão (ruído de alta frequência), contraste, saturação, clipping de pretos/brancos
import cv2, numpy as np, sys, csv
for n in sys.argv[1:]:
    cap=cv2.VideoCapture(f'v/{n}.mp4'); N=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); vig=[]; grain=[]; blk=[]; wht=[]
    for q in np.linspace(5,N-5,160).astype(int):
        cap.set(cv2.CAP_PROP_POS_FRAMES,q); ok,im=cap.read()
        if not ok: continue
        g=cv2.cvtColor(cv2.resize(im,(480,270)),cv2.COLOR_BGR2GRAY).astype(float)
        c=g[90:180,160:320].mean(); e=np.concatenate([g[:40,:60].ravel(),g[:40,-60:].ravel(),g[-40:,:60].ravel(),g[-40:,-60:].ravel()]).mean()
        if c>40: vig.append(e/c)
        hf=g-cv2.GaussianBlur(g,(0,0),1.2); lo=cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(g,(0,0),2),cv2.CV_64F)),(0,0),3)
        flat=lo<=np.percentile(lo,25); grain.append(hf[flat].std() if flat.sum()>50 else np.nan)
        blk.append((g<8).mean()); wht.append((g>247).mean())
    R=list(csv.DictReader(open(f'out/dados/{n}_metricas_por_quadro.csv')))
    L=np.array([float(r['luma']) for r in R]); S=np.array([float(r['sat']) for r in R]); C=np.array([float(r['contraste']) for r in R]); PB=np.array([float(r['frac_pb']) for r in R])
    print(f"{n:14s} luma {L.mean():.0f} (p10 {np.percentile(L,10):.0f} p90 {np.percentile(L,90):.0f}) | sat {S.mean():.0f} | contraste(dp) {C.mean():.0f} | vinheta borda/centro {np.median(vig):.2f} | grão {np.nanmedian(grain):.2f} | pretos<8 {np.mean(blk)*100:.1f}% | brancos>247 {np.mean(wht)*100:.1f}% | quadros quase P&B {(PB>0.6).mean()*100:.0f}%")
