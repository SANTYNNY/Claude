# Mixa narração + efeitos sintetizados + música (tudo gerado aqui, nada copiado das referências)
import json,subprocess,numpy as np,os,wave,sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SR=48000
P=json.load(open(f"{W}/build/plano.json"));T=P['total']+0.6;N=int(T*SR)
rng=np.random.default_rng(7);db=lambda x:10**(x/20)
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()
voz=np.zeros(N);fx=np.zeros(N);mus=np.zeros(N)
def put(buf,x,t,g=1.0):
    i=int(t*SR);x=x[:max(0,N-i)];buf[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);ai=int(a*SR);ri=int(r*SR);e[:ai]=np.linspace(0,1,ai);e[-ri:]*=np.linspace(1,0,ri)**2;return e
def lowpass(x,cut):
    a=np.exp(-2*np.pi*cut/SR);y=np.zeros_like(x);s=0
    for i in range(len(x)):s=(1-a)*x[i]+a*s;y[i]=s
    return y
def whoosh(d=0.45,f0=600,f1=3000):
    n=int(d*SR);x=rng.standard_normal(n);t=np.linspace(0,1,n)
    # passa-faixa móvel aproximado: diferença de dois passa-baixas com corte que sobe e desce
    cut=f0+(f1-f0)*np.sin(np.pi*t);out=np.zeros(n);s1=s2=0
    for i in range(n):
        a=np.exp(-2*np.pi*cut[i]/SR);b=np.exp(-2*np.pi*cut[i]*0.35/SR);s1=(1-a)*x[i]+a*s1;s2=(1-b)*x[i]+b*s2;out[i]=s1-s2
    out*=np.sin(np.pi*t)**1.5;return out/np.abs(out).max()
def pop(f=900):
    n=int(.09*SR);t=np.arange(n)/SR;fr=f*np.exp(-t*25)+f*.5;ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-t*45)
def sparkle(d=1.6):
    n=int(d*SR);out=np.zeros(n)
    for _ in range(40):
        i=rng.integers(0,n-4000);f=rng.uniform(2500,6000);t=np.arange(3500)/SR
        out[i:i+3500]+=np.sin(2*np.pi*f*t)*np.exp(-t*30)*rng.uniform(.2,1)
    return out/np.abs(out).max()
def riser(d=.35):
    n=int(d*SR);x=rng.standard_normal(n);t=np.linspace(0,1,n);return lowpass(x,6000)*t**2
# voz
for s in P['plan']:put(voz,load(s['voz']),s['start']+0.08)
voz/=max(1e-9,np.abs(voz).max());voz*=db(-3)
W1,W2=whoosh(.4,500,2600),whoosh(.6,350,1800)
for k,s in enumerate(P['plan']):
    t=s['start']
    if s['flash']:put(fx,riser(),max(0,t-0.3),db(-14));put(fx,W2,t-0.05,db(-13))
    elif s.get('trans')=='chicote':put(fx,whoosh(.22,900,4200),t-0.1,db(-12))
    elif s.get('trans')=='fusao':put(fx,whoosh(.7,250,900),t-0.25,db(-20))
    elif k:put(fx,W1,t-0.12,db(-18))
    if s['exp_changes']:
        for j in range(min(2,s['exp_changes'])):put(fx,pop(800+250*j),t+0.15+0.12*j,db(-19))
    if s['cristais']:put(fx,sparkle(2.2),t+0.3,db(-17))
# música: pad em Ré menor (Dm–Bb–F–C), 70 bpm, 4 tempos por acorde
bpm=70;bar=4*60/bpm;chords=[[62,65,69],[58,62,65],[57,60,65],[55,60,64]]
hz=lambda m:440*2**((m-69)/12)
t=0;ci=0
while t<T:
    n=int(bar*SR);tt=np.arange(n)/SR;e=env(n,.4,.6);ch=chords[ci%4]
    x=sum(np.sin(2*np.pi*hz(m)*tt)+.3*np.sin(2*np.pi*2*hz(m)*tt) for m in ch)+.8*np.sin(2*np.pi*hz(ch[0]-12)*tt)
    # pulso leve em colcheias (marimba sintética)
    for b in range(8):
        i=int(b*bar/8*SR);k=np.arange(int(.25*SR));m=ch[(b*2)%3]+12
        if i+len(k)<n:x[i:i+len(k)]+=.9*np.sin(2*np.pi*hz(m)*k/SR)*np.exp(-k/SR*14)
    put(mus,x*e,t);t+=bar;ci+=1
mus/=np.abs(mus).max();mus*=db(-3-23)
mix=voz+fx+mus;mix/=max(1,np.abs(mix).max()/db(-1))
out=f"{W}/build/trilha.wav"
with wave.open(out,'w') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok",out,round(T,2),"s")
