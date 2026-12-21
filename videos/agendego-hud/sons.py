# Trilha e efeitos sintetizados (originais) para o vídeo AgendeGo HUD.
import numpy as np, wave
SR=48000; DUR=59.7; N=int(SR*DUR)
rng=np.random.default_rng(3)
L=np.zeros(N); Rr=np.zeros(N)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*(1-pan)/1; Rr[i:i+n]+=sig[:n]*g*(1+pan)/1
def env(n,a,d):
    e=np.ones(n); na=int(a*SR); e[:na]=np.linspace(0,1,na); e*=np.exp(-np.arange(n)/(d*SR)); return e
def lp(x,k):  # passa-baixa simples
    y=np.zeros_like(x); a=k; acc=0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
def whoosh(d=.45,up=True):
    n=int(d*SR); x=rng.standard_normal(n); t=np.linspace(0,1,n)
    # filtro varrendo
    out=np.zeros(n); acc=0
    for i in range(n):
        k=.02+.25*(t[i] if up else 1-t[i]); acc+=k*(x[i]-acc); out[i]=acc
    return out*np.sin(np.pi*t)**1.5*1.6
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=900*np.exp(-t*30)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.03)*.6
def tap():
    n=int(.08*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*1800*t)*.4+rng.standard_normal(n)*.25)*env(n,.0005,.012)
def tick():
    n=int(.03*SR); return rng.standard_normal(n)*env(n,.0005,.004)*.5
def ding():
    n=int(1.2*SR); t=np.arange(n)/SR
    a=np.sin(2*np.pi*1318.5*t)*env(n,.002,.35); b=np.sin(2*np.pi*1760*t)*env(n,.002,.5)
    b[:int(.12*SR)]=0; return (a+b)*.35
def boom():
    n=int(1.6*SR); t=np.arange(n)/SR; f=110*np.exp(-t*3)+38
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.003,.5)
    s+=lp(rng.standard_normal(n),.05)*env(n,.001,.12)*1.5
    return s*.9
def coin():
    n=int(.6*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*2093*t)+.6*np.sin(2*np.pi*2637*t))*env(n,.001,.15)*.3
# ---- trilha: pad + pulso suave (≈100 bpm)
t=np.arange(N)/SR
chords=[[110,164.8,220,261.6],[87.3,130.8,174.6,220],[98,146.8,196,246.9],[82.4,123.5,164.8,207.7]]
pad=np.zeros(N); bar=2.4*4/4*2  # 4,8 s por acorde
for i in range(N//int(SR*4.8)+1):
    a=i*4.8; ch=chords[i%4]; i0=int(a*SR); i1=min(N,int((a+5.2)*SR))
    tt=t[i0:i1]-a; e=np.minimum(1,tt/1.2)*np.minimum(1,(5.2-tt)/1.0)
    for f in ch:
        pad[i0:i1]+=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*f*2.003*tt))*e*.12
pulse=np.zeros(N); beat=60/100
for k in range(int(DUR/beat)):
    tb=k*beat
    if tb<7.8 or tb>58.6: continue
    n=int(.25*SR); tt=np.arange(n)/SR; kick=np.sin(2*np.pi*np.cumsum(55*np.exp(-tt*25)+42)/SR)*env(n,.002,.08)
    i=int(tb*SR); m=min(n,N-i); pulse[i:i+m]+=kick[:m]*.55
    if k%2: h=rng.standard_normal(int(.04*SR))*env(int(.04*SR),.0005,.008)*.12; j=int((tb+beat/2)*SR); pulse[j:j+len(h)]+=h[:max(0,min(len(h),N-j))]
mus=pad+pulse
fade=np.minimum(1,t/1.5)*np.clip((59.6-t)/1.5,0,1)
L+=mus*fade*.5; Rr+=mus*fade*.5
# ---- efeitos
for w in [5.75,7.7,13.2,23.85,35.3,49.2,52.5]: add(whoosh(.5),w-.2,.55)
for w in [14.95,15.9,18.9,20.75]: add(whoosh(.35,False),w-.05,.35)
for p in [.58,1.62,2.5,3.5,4.62,10.3,11.75,13.6,21.75,22.95,40.9,42.2,43.8,45.2,47.4,49.5,50.9,57.6]: add(pop(),p,.5)
for p in [12.1,14.3,15.3,16.7,19.4,21.8,23.0,30.24,31.06,31.96,57.1]: add(tap(),p,.7)
for k in np.arange(9.5,10.6,.05): add(tick(),k+rng.uniform(-.01,.01),.5)
add(ding(),36.6,.8); add(coin(),33.4,.8)
for b in [7.8,24.3,54.7]: add(boom(),b,.8)
st=np.stack([L,Rr],1); st/=max(1e-9,np.abs(st).max())/0.5
w=wave.open('trilha_efeitos.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok')
