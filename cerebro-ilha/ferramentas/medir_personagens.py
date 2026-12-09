"""Extrai um close de cada personagem (tempos em s), mede contorno e paleta e monta a folha do elenco.
Uso: python3 -I medir_personagens.py <video.mp4> <pasta_saida>"""
import cv2, numpy as np, json, sys, os
from sklearn.cluster import KMeans
L=[("PER-I01","apresentador",165.5),("PER-I02","gotica",226.8),("PER-I03","punk",323.9),("PER-I04","morena-arrogante",288.6),
("PER-I05","oculos-aparelho",297.0),("PER-I06","cozinheiro",1162.5),("PER-I07","grandalhao-loiro",657.0),("PER-I08","loira-bandana",1143.0),
("PER-I09","atleta-rabo",625.5),("PER-I10","garota-grande",531.8),("PER-I11","nerd-teclado",377.0),("PER-I12","ruiva",930.8),
("PER-I13","emo",883.5),("PER-I14","cauboi",1101.2),("PER-I15","surfista",445.0),("PER-I16","atleta-vermelho",1140.0),
("PER-I17","chanel",742.0),("PER-I18","gorro",580.0),("PER-I19","moreno-gala",691.8),("PER-I20","amiga-magra",892.8),
("PER-I21","amiga-gordinha",928.8),("PER-I22","grandao-bandana",924.8),("PER-I23","novato-dente",603.8),("PER-I24","rapaz-colete",900.8)]
cap=cv2.VideoCapture(sys.argv[1]); fps=cap.get(5); out=[]; O=sys.argv[2]; os.makedirs(O,exist_ok=True)
for code,name,t in L:
    cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*fps)); ok,f=cap.read()
    cv2.imwrite(f"{O}/{code}_{name}.jpg",f,[cv2.IMWRITE_JPEG_QUALITY,90])
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    line=(g<50).astype(np.uint8)
    dt=cv2.distanceTransform(line,cv2.DIST_L2,3)
    # espessura: 2x maximo local do transform em pixels de linha (esqueleto aproximado)
    k=cv2.dilate(dt,np.ones((3,3)))
    ridge=(dt>=k-1e-6)&(dt>0.9)
    w=np.median(dt[ridge])*2 if ridge.any() else 0
    lc=np.median(f[line>0].reshape(-1,3),axis=0)[::-1] if line.any() else [0,0,0]
    px=cv2.resize(f,(320,180)).reshape(-1,3).astype(float)
    km=KMeans(8,n_init=3,random_state=0).fit(px); cnt=np.bincount(km.labels_); o=np.argsort(-cnt)
    pal=["#%02x%02x%02x"%tuple(int(c) for c in km.cluster_centers_[x][::-1]) for x in o]
    out.append(dict(codigo=code,nome=name,t=t,espessura_linha_px=round(float(w),1),cor_linha="#%02x%02x%02x"%tuple(int(c) for c in lc),paleta_quadro=pal))
    print(code,name,round(float(w),1),out[-1]['cor_linha'],pal)
json.dump(out,open(O+'/medidas.json','w'),ensure_ascii=False,indent=1)
# folha
thumbs=[]
for code,name,t in L:
    im=cv2.resize(cv2.imread(f"{O}/{code}_{name}.jpg"),(384,216))
    cv2.rectangle(im,(0,0),(384,22),(0,0,0),-1); cv2.putText(im,f"{code} {name}",(4,16),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)
    thumbs.append(im)
rows=[np.hstack(thumbs[i:i+4]) for i in range(0,24,4)]
cv2.imwrite(f"{O}/folha-elenco-referencia.jpg",np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,85])
