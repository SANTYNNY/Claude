# um quadro (o do meio) de cada plano, numerado: visão de TODOS os planos
import cv2, numpy as np, json, sys, os, glob
out=sys.argv[1]; name=sys.argv[2]
d=json.load(open(f"{out}/{name}/planos.json")); os.makedirs(f"{out}/{name}/storyboard",exist_ok=True)
cells=[]
for p in d['planos']:
    fn=glob.glob(f"{out}/{name}/quadros-chave/p{p['plano']:03d}_*.jpg")[0]
    im=cv2.resize(cv2.imread(fn),(320,180),interpolation=cv2.INTER_AREA)
    c=np.full((198,320,3),20,np.uint8); c[18:]=im
    cv2.putText(c,f"P{p['plano']:03d} {p['t0']:.1f}s {p['dur']:.1f}s",(3,13),cv2.FONT_HERSHEY_SIMPLEX,0.42,(255,255,255),1)
    cells.append(c)
per=36
for i in range(0,len(cells),per):
    ch=cells[i:i+per]; ch+=[np.full_like(cells[0],20)]*(per-len(ch))
    g=np.vstack([np.hstack(ch[r*6:(r+1)*6]) for r in range(6)])
    cv2.imwrite(f"{out}/{name}/storyboard/sb_{i//per:02d}.jpg",g,[cv2.IMWRITE_JPEG_QUALITY,75])
print(name,len(cells))
