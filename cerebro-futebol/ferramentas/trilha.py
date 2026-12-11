# Estima trocas de trilha (novidade de croma no componente harmônico), tom e andamento por trecho
import sys, json, numpy as np, librosa, scipy.signal as ss
n=sys.argv[1]; y,sr=librosa.load(f'audio/{n}.wav',sr=11025)
H=librosa.effects.harmonic(y,margin=3)
hop=1024; C=librosa.feature.chroma_cqt(y=H,sr=sr,hop_length=hop)
fps=sr/hop; w=int(fps*1.0)
Cs=np.array([C[:,i:i+w].mean(1) for i in range(0,C.shape[1]-w,w)])  # 1 s
Cs=Cs/(np.linalg.norm(Cs,axis=1,keepdims=True)+1e-9)
L=8; nov=np.zeros(len(Cs))
for i in range(L,len(Cs)-L):
    a=Cs[i-L:i].mean(0); b=Cs[i:i+L].mean(0); nov[i]=1-np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-9)
pk,_=ss.find_peaks(nov,height=np.percentile(nov,90),distance=10)
keys=['Dó','Dó#','Ré','Ré#','Mi','Fá','Fá#','Sol','Sol#','Lá','Lá#','Si']
maj=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); mi=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
def key(v):
    best=max([(np.corrcoef(np.roll(maj,k),v)[0,1],keys[k]+' maior') for k in range(12)]+[(np.corrcoef(np.roll(mi,k),v)[0,1],keys[k]+' menor') for k in range(12)])
    return best[1]
bounds=[0]+list(pk)+[len(Cs)]; segs=[]
for a,b in zip(bounds[:-1],bounds[1:]):
    if b-a<4: continue
    sec=w/fps; a_s=a*sec; b_s=b*sec
    seg=y[int(a_s*sr):int(b_s*sr)]
    tempo=float(np.atleast_1d(librosa.beat.beat_track(y=seg,sr=sr)[0])[0])
    segs.append({'ini_s':round(a_s,1),'fim_s':round(b_s,1),'tom':key(Cs[a:b].mean(0)),'bpm':round(tempo)})
json.dump(segs,open(f'out/dados/{n}_trilha_trechos.json','w'),ensure_ascii=False)
print(n,'trechos de trilha',len(segs),'duração média',round(np.mean([s['fim_s']-s['ini_s'] for s in segs]),1),'s')
for s in segs[:40]: print(' ',s)
