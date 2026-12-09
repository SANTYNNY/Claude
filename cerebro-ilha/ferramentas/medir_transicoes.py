"""Conta quantos quadros misturados há em cada corte (0-1 = corte seco; 4+ = dissolve).
Uso: python3 -I medir_transicoes.py <video.mp4> <pasta_da_analise>"""
import cv2, numpy as np, json, csv, sys
V=sys.argv[1]; D=sys.argv[2]
P=json.load(open(D+'/planos.json'))['planos']
rows=list(csv.DictReader(open(D+'/metricas_por_quadro.csv')))
diff=np.array([float(r['diff']) for r in rows])
cap=cv2.VideoCapture(V)
def frame(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,f=cap.read(); return f
# 1) transicoes: para cada corte, quantos quadros "misturados"
res=[]
for p in P[1:]:
    c=p['ini']
    if c<8 or c+8>=len(rows): continue
    A=cv2.resize(frame(c-6),(160,90)).astype(float); B=cv2.resize(frame(c+6),(160,90)).astype(float)
    n=0
    for k in range(c-5,c+6):
        F=cv2.resize(frame(k),(160,90)).astype(float)
        da=np.abs(F-A).mean(); db=np.abs(F-B).mean(); dab=np.abs(A-B).mean()
        if dab>15 and da>0.25*dab and db>0.25*dab: n+=1
    res.append((p['plano'],p['t0'],n))
from collections import Counter
print('quadros misturados por corte', Counter(min(x[2],11) for x in res))
json.dump(res,open(D+'/transicoes.json','w'))
