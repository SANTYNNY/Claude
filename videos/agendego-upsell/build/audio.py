# Trilha de criativo + efeitos sintetizados (originais) e mixagem com a narração.
import numpy as np, subprocess, wave
SR=44100; DUR=44.3; N=int(SR*DUR)
rng=np.random.default_rng(7)
def t_(d): return np.arange(int(SR*d))/SR
def add(buf,x,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(x));
    if i<len(buf): buf[i:j]+=x[:j-i]*g
def env(n,a,r): e=np.ones(n); a=int(a*SR); r=int(r*SR); e[:a]=np.linspace(0,1,a) if a else 1; e[-r:]*=np.linspace(1,0,r) if r else 1; return e
def lp(x,k): # passa-baixa 1 polo
    y=np.zeros_like(x); a=k; s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
def lp_fast(x,cut):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(f/cut)**4); return np.fft.irfft(X,len(x))
def hp_fast(x,cut):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(cut/np.maximum(f,1))**4); return np.fft.irfft(X,len(x))
# ---------- instrumentos ----------
def kick():
    t=t_(0.45); f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-t*7)*1.0
def clap():
    t=t_(0.25); n=hp_fast(rng.standard_normal(len(t)),900); e=np.exp(-t*22)
    for d in (0.0,0.012,0.024): e+=np.exp(-np.maximum(0,t-d)*120)*(t>=d)*0.5
    return n*e*0.35
def hat(o=False):
    t=t_(0.25 if o else 0.06); return hp_fast(rng.standard_normal(len(t)),7000)*np.exp(-t*(14 if o else 70))*0.18
def sub(freq,d):
    t=t_(d); return np.tanh(1.6*np.sin(2*np.pi*freq*t))*env(len(t),0.005,0.08)*np.exp(-t*0.8)*0.5
def pad(freqs,d):
    t=t_(d); x=sum(np.sin(2*np.pi*f*t*m+rng.random()*6)*0.3/len(freqs) for f in freqs for m in (1,1.004,0.996))
    return x*env(len(t),0.4,0.6)
def pluck(freq,d=0.3):
    t=t_(d); x=(2*((freq*t)%1)-1); return lp_fast(x*np.exp(-t*9),2500)*0.12
# ---------- efeitos ----------
def whoosh(d=0.45,up=True):
    t=t_(d); n=rng.standard_normal(len(t)); e=np.sin(np.pi*t/d)**2
    if up: e=e*(t/d)**0.5
    return hp_fast(n,1200)*e*0.35
def impact():
    t=t_(0.9); f=38+70*np.exp(-t*12); b=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4)
    n=lp_fast(rng.standard_normal(len(t)),3000)*np.exp(-t*18)*0.4; return (b+n)*0.8
def pop(f0=500):
    t=t_(0.12); f=f0+900*t/0.12; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*0.45
def click():
    t=t_(0.03); return hp_fast(rng.standard_normal(len(t)),2500)*np.exp(-t*220)*0.5+np.sin(2*np.pi*1800*t)*np.exp(-t*300)*0.3
def ding():
    t=t_(0.5); return (np.sin(2*np.pi*1318*t)*np.exp(-t*9)+0.6*np.sin(2*np.pi*1760*t)*np.exp(-t*7)*(t>0.08))*0.22
def glitch(d=0.24):
    t=t_(d); n=rng.standard_normal(len(t)); g=(np.floor(t*30)%2==0); s=np.sign(np.sin(2*np.pi*90*t))
    return (n*0.3+s*0.25)*g*0.6
def swoosh_low():
    t=t_(0.35); n=lp_fast(rng.standard_normal(len(t)),700); return n*np.sin(np.pi*t/0.35)**2*0.9
def coin():
    t=t_(0.6); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in ((2093,6),(2637,7),(3136,8)))*0.12
def riser(d):
    t=t_(d); n=hp_fast(rng.standard_normal(len(t)),800); f=200+1800*(t/d)**2
    return (n*0.2+np.sin(2*np.pi*np.cumsum(f)/SR)*0.08)*(t/d)**2
# ---------- música ----------
BPM=112; beat=60/BPM; mus=np.zeros(N)
roots=[55.0,43.65,49.0,41.2]  # A1 F1 G1 E1 (lá menor, escuro)
chords=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,207.7,246.9]]
STOP_A,STOP_B=10.65,11.3; DROP=11.3
nb=int(DUR/beat)+1
for b in range(nb):
    tb=b*beat; bar=b//4; ch=bar%4; pos=b%4
    if STOP_A-0.05<tb<STOP_B: continue
    drop=tb>=DROP
    if pos in (0,2) or (drop and pos==3 and b%8==7): add(mus,kick(),tb,0.9)
    if drop and pos in (1,3): add(mus,clap(),tb,1.0)
    for h in range(2 if not drop else 4):
        add(mus,hat(o=(drop and h==2)),tb+h*beat/(2 if not drop else 4),0.9 if h%2==0 else 0.6)
    if pos==0: add(mus,sub(roots[ch],beat*1.9),tb,0.8); add(mus,sub(roots[ch],beat*1.5),tb+beat*2.5,0.6)
    if pos==0: add(mus,pad(chords[ch],beat*4),tb,0.55 if drop else 0.4)
    if drop:
        for k,m in enumerate([0,2,1,2]): add(mus,pluck(chords[ch][m]*2),tb+k*beat/4*1.0,0.8)
# parada de fita ("o corte para.")
i=int(STOP_A*SR); seg=mus[i-int(0.4*SR):i].copy(); idx=np.cumsum(np.linspace(1,0.05,len(seg))); idx=idx[idx<len(seg)].astype(int)
mus[i-int(0.4*SR):i-int(0.4*SR)+len(idx)]=seg[idx]*np.linspace(1,0.2,len(idx)); mus[i-int(0.4*SR)+len(idx):int(STOP_B*SR)]=0
add(mus,riser(STOP_A-9.4),9.4,0.9)
mus[int((DUR-0.6)*SR):]*=np.linspace(1,0,N-int((DUR-0.6)*SR))
# ---------- efeitos na linha do tempo ----------
fx=np.zeros(N)
for T in (4.50,11.00,20.70,25.70,31.20,39.40): add(fx,whoosh(0.35),T-0.3,0.9); add(fx,impact(),T,0.5)
for T in (2.85,7.80,18.80,23.15,35.00): add(fx,swoosh_low(),T-0.25,1.0); add(fx,impact(),T,0.4)
add(fx,whoosh(0.4),28.10-0.32,1.0); add(fx,impact(),28.10,0.7)
for T in (13.00,41.92): add(fx,whoosh(0.3,False),T-0.15,0.8)
add(fx,glitch(),22.91,0.7)
for k in range(9): add(fx,pop(400+k*40),0.15+k*0.1,0.45)
for k in range(12): add(fx,click(),2.95+k*0.11,0.6)
for k in range(8): add(fx,whoosh(0.25,False),5.3+k*0.06,0.15)
for T in (4.62,7.85,9.92,12.1,14.3,14.95,15.8,16.95,18.85,20.75,21.5,21.85,22.2,26.25,35.05,40.95): add(fx,pop(),T,0.7)
add(fx,impact(),11.3,0.9); add(fx,ding(),11.3,1.2)
for T in (19.95,20.3,42.38): add(fx,click(),T,1.0); add(fx,pop(900),T+0.05,0.4)
for T in (20.05,20.4): add(fx,coin(),T,0.8)
add(fx,whoosh(0.25,False),26.9,0.8)
for k in np.arange(27.15,27.95,0.08): add(fx,click(),k,0.35)
add(fx,coin(),27.95,1.4)
for T in (29.1,30.5,41.1): add(fx,whoosh(0.25,False),T,0.8)
for k in range(4): add(fx,whoosh(0.3),33.25+k*0.2,0.5); add(fx,coin(),33.45+k*0.2,0.7)
for k in range(5): add(fx,pop(300+k*120),37.84+k*0.12,0.5)
add(fx,coin(),38.9,1.2)
# ---------- narração + duck ----------
nar=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','build/narracao.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
v=np.zeros(N); v[:min(N,len(nar))]=nar[:N]; v/=np.abs(v).max()+1e-9
e=np.abs(v); w=int(0.08*SR); e=np.convolve(e,np.ones(w)/w,'same'); e=np.clip(e/0.08,0,1)
duck=1-0.45*e
mix=v*0.9+mus*0.30*duck+fx*0.42
mix/=np.abs(mix).max()/0.95
for name,x in (('build/trilha.wav',mus*0.3+fx*0.42),('build/mix.wav',mix)):
    y=(np.clip(x/max(1e-9,np.abs(x).max())*0.95 if name.endswith('trilha.wav') else x,-1,1)*32767).astype(np.int16)
    with wave.open(name,'w') as wf: wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(y.tobytes())
print('ok')
