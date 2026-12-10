import cv2, numpy as np, sys
for p in sys.argv[1:]:
    f=cv2.imread(p); g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    dark=(g<70).astype(np.uint8)
    runs=[]
    for arr in (dark, dark.T):
        for row in arr[::7]:
            d=np.diff(np.concatenate([[0],row,[0]])); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
            L=e-s; runs+=list(L[(L>=1)&(L<=14)])
    runs=np.array(runs); h=np.bincount(runs,minlength=15)
    # cor média dos pixels de traço
    lin=f[g<45]; c=np.median(lin,axis=0)[::-1] if len(lin) else [0,0,0]
    print(p.split('/')[-1],"espessura mediana",np.median(runs),"moda",h[1:].argmax()+1,"cor traço #%02x%02x%02x"%tuple(int(x) for x in c))
