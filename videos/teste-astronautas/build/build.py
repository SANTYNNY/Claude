# Gera narração (piper, local), calcula durações e escreve o ROTEIRO no index.html
import json,subprocess,wave,re,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from roteiro import ROT
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=f"{W}/build/audio";os.makedirs(A,exist_ok=True)
MODEL=sys.argv[1]; PAD=0.22
t=0;plan=[]
for i,s in enumerate(ROT):
    f=f"{A}/v{i:02d}.wav"
    if not os.path.exists(f):
        subprocess.run([sys.executable,"-m","piper","-m",MODEL,"--length-scale","0.86","-f",f],input=s['txt'].encode(),check=True,capture_output=True)
    with wave.open(f) as w: d=w.getnframes()/w.getframerate()
    dur=max(round(d+PAD,2),s.get('min',1.2))
    # kw -> tempo da palavra-chave na narração (proporção do texto sobre a duração da fala)
    for ac in s.get('acoes',[]):
        if 'kw' in ac:
            k=ac.pop('kw');ac['t']=round(0.08+d*s['txt'].lower().index(k.lower())/len(s['txt']),2)
    sh={k:v for k,v in s.items() if k not in('txt','min')}; sh['dur']=dur; sh['legenda']=s['txt']
    plan.append(dict(i=i,start=round(t,3),dur=dur,voz=f,txt=s['txt'],cristais=s.get('cristais',False),flash=s.get('transicao')=='flash',trans=s.get('transicao','corte'),
        exp_changes=len(s.get('acoes',[]))))
    s['_js']=sh; t+=dur
json.dump(dict(total=round(t,3),plan=plan),open(f"{W}/build/plano.json","w"),ensure_ascii=False,indent=1)
js="const ROTEIRO=[\n"+",\n".join(" "+json.dumps(s['_js'],ensure_ascii=False) for s in ROT)+"\n];"
h=open(f"{W}/index.html").read()
h=re.sub(r"const ROTEIRO=\[.*?\n\];",lambda m:js,h,flags=re.S)
# legenda na posição medida nas referências (~74% da altura)
h=h.replace(".cap{position:absolute;left:0;right:0;top:35%;",".cap{position:absolute;left:0;right:0;top:74%;")
# tempo do plano conta desde o corte (o clarão não atrasa o roteiro); motores; gancho para render em partes
if "window.__rt" not in h:
    h=h.replace("  rtT=0;refresh();mark('cam',camMode)};","  if(s.motores!==undefined)motores=s.motores;refresh();mark('cam',camMode)};\n rtT=0;")
    h=h.replace("function rtStart(){","window.__rt=k=>{rtOn=true;rtI=k-1;nextShot()};\nfunction rtStart(){")
open(f"{W}/index.html","w").write(h)
print("total",round(t,2),"s,",len(ROT),"planos")
