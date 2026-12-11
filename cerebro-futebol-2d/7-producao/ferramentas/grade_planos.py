import cv2,json,sys,glob,numpy as np,os
name=sys.argv[1]; D=f"an/{name}"; J=json.load(open(f"{D}/{name}_planos.json"))
keys=sorted(glob.glob(f"{D}/key/*.jpg")); os.makedirs(f"{D}/grades",exist_ok=True)
per=30
for g in range(0,len(keys),per):
    grid=np.zeros((6*204,5*360,3),np.uint8)
    for i,k in enumerate(keys[g:g+per]):
        s=J["shots"][g+i]; im=cv2.resize(cv2.imread(k),(360,184))
        cell=np.zeros((204,360,3),np.uint8); cell[20:]=im
        z=s["zoom"]; mv=("push" if z>1.04 else "pull" if z<0.96 else "")+(" pan%+d"%s["pan_x"] if abs(s["pan_x"])>25 else "")+(" tilt%+d"%s["pan_y"] if abs(s["pan_y"])>25 else "")
        cv2.putText(cell,f"#{s['shot']} {s['t0']:.1f}s {s['dur']:.1f}s {mv}",(3,15),0,0.45,(0,255,255),1)
        y,x=divmod(i,5); grid[y*204:(y+1)*204,x*360:(x+1)*360]=cell
    cv2.imwrite(f"{D}/grades/grade_{g//per:02d}.jpg",grid,[cv2.IMWRITE_JPEG_QUALITY,80])
print(name,len(keys))
