# Refino v2 do motor (index.html), seguindo a biblioteca (cerebro).
# Cada troca confere se o trecho original existe uma única vez; roda só uma vez (marca "REFINO-V2").
import re,sys,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=f"{W}/index.html"
h=open(F).read()
if "REFINO-V2" in h: print("já aplicado");sys.exit(0)
def sub(old,new):
    global h
    n=h.count(old)
    assert n==1,(n,old[:90])
    h=h.replace(old,new)
def between(a,b):
    i=h.index(a);j=h.index(b,i);return i,j

# ---------- 1. Legenda: contorno preto, 1 a 3 palavras, sem animação de entrada (08-edicao C) ----------
sub('.cap{position:absolute;left:0;right:0;top:74%;transform:translateY(-50%);text-align:center;font-family:"Archivo Black","Arial Black",sans-serif;color:#fff;font-size:clamp(22px,5vh,60px);text-shadow:0 2px 2px #000c,0 0 18px #0009;pointer-events:none;padding:0 6%;letter-spacing:-.01em}',
    '.cap{position:absolute;left:0;right:0;top:74%;transform:translateY(-50%);text-align:center;font-family:"Archivo Black","Arial Black",sans-serif;color:#fff;font-size:clamp(22px,4.8vh,60px);-webkit-text-stroke:.17em #000;paint-order:stroke fill;text-shadow:0 .06em .1em #0009;pointer-events:none;padding:0 5%;letter-spacing:-.01em;white-space:nowrap}\n.fade{opacity:0;pointer-events:none}')
sub('.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;transition:opacity .26s cubic-bezier(1,0,.75,1)}.flash.out{transition:opacity .5s cubic-bezier(.35,0,0,1)}',
    '.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}')
sub('.cap span{display:inline-block;animation:pop .2s cubic-bezier(.34,1.3,.64,1) both}','.cap span{display:inline-block}')
sub('<div class="cap" id="cap"></div>',
    '<canvas class="fade" id="fade"></canvas><div class="cap" id="cap"></div><svg width="0" height="0" style="position:absolute"><filter id="mb" x="-10%" y="0" width="120%" height="100%"><feGaussianBlur id="mbg" stdDeviation="0 0"/></filter></svg>')

# ---------- 2. Renderer guarda o quadro (para a fusão) ----------
sub("const R=new T.WebGLRenderer({antialias:true});","/* REFINO-V2 */\nconst R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});")

# ---------- 3. Texturas: ruído, sujeira, bisel, Terra realista (07-paleta E) ----------
sub("TX.glow.wrapS=TX.glow.wrapT=T.ClampToEdgeWrapping;", r"""TX.glow.wrapS=TX.glow.wrapT=T.ClampToEdgeWrapping;
/* ruído de valor (fbm), contínuo na horizontal; semente fixa para o vídeo sair igual em todas as partes do render */
function mkNoise(sd,gw,gh){let s=sd;const r=()=>(s=(s*16807)%2147483647)/2147483647;const G=new Float32Array(gw*gh);for(let i=0;i<G.length;i++)G[i]=r();
 return(x,y)=>{x=((x%gw)+gw)%gw;y=((y%gh)+gh)%gh;const x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0,x1=(x0+1)%gw,y1=(y0+1)%gh,sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy);
  const a=G[y0*gw+x0],b=G[y0*gw+x1],c=G[y1*gw+x0],d=G[y1*gw+x1];return a+(b-a)*sx+(c-a)*sy+(a-b-c+d)*sx*sy}}
function fbm(n,u,v,oct=5){let s=0,a=.5,f=1,t=0;for(let i=0;i<oct;i++){s+=a*n(u*f+i*3.1,v*f+i*7.7);t+=a;a*=.5;f*=2}return s/t}
const smooth=(a,b,x)=>{const t=cl01((x-a)/(b-a));return t*t*(3-2*t)};
/* sujeira: manchas, riscos e escorridos (metal de nave usado) */
function suja(g,w,h,k=1){for(let i=0;i<70*k;i++){const x=sr()*w,y=sr()*h,r=10+sr()*55,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(0,0,0,${.04+sr()*.1})`);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
 g.lineWidth=1;for(let i=0;i<110*k;i++){g.strokeStyle=`rgba(255,255,255,${.03+sr()*.07})`;const x=sr()*w,y=sr()*h,l=6+sr()*34,a=sr()*.8-.4;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}
 for(let i=0;i<16*k;i++){const x=sr()*w,y=sr()*h,l=20+sr()*80,gr=g.createLinearGradient(0,y,0,y+l);gr.addColorStop(0,'rgba(0,0,0,.13)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x,y,2+sr()*3,l)}}
/* bisel: luz no alto/esquerda e sombra embaixo/direita de cada painel */
function bisel(g,w,h,nx,ny,m=4){const cw=w/nx,ch=h/ny;for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){const X=x*cw+m,Y=y*ch+m,CW2=cw-2*m,CH2=ch-2*m;g.fillStyle='rgba(255,255,255,.13)';g.fillRect(X,Y,CW2,3);g.fillRect(X,Y,3,CH2);g.fillStyle='rgba(0,0,0,.3)';g.fillRect(X,Y+CH2-3,CW2,3);g.fillRect(X+CW2-3,Y,3,CH2)}}
[[TX.grafite,2,4],[TX.navyPainel,2,2],[TX.claro,2,2]].forEach(([t,nx,ny])=>{const g=t.userData.g;bisel(g,512,512,nx,ny);suja(g,512,512);t.needsUpdate=true});
suja(TX.carpete.userData.g,512,512,.5);TX.carpete.needsUpdate=true;
/* Terra: oceano com plataforma clara, continentes verdes e secos, gelo nos polos */
TX.terra=(()=>{const w=1024,h=512,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),im=g.createImageData(w,h),d=im.data;
 const nL=mkNoise(11,10,40),nD=mkNoise(23,14,40);
 for(let y=0;y<h;y++){const lat=Math.abs(y/h*2-1);for(let x=0;x<w;x++){const u=x/w*10,v=y/h*5;const n=fbm(nL,u,v,6),dry=fbm(nD,u*1.4,v*1.4,4);let R,G,B;
  if(n>.54){const k=smooth(.54,.7,n);R=lp(74,58,k);G=lp(140,110,k);B=lp(66,52,k);const s=smooth(.5,.66,dry);R=lp(R,186,s);G=lp(G,160,s);B=lp(B,98,s)}
  else{const k=smooth(.38,.54,n);R=lp(10,40,k);G=lp(52,140,k);B=lp(138,214,k)}
  const ice=smooth(.8,.9,lat+(dry-.5)*.12);R=lp(R,240,ice);G=lp(G,246,ice);B=lp(B,252,ice);
  const i=(y*w+x)*4;d[i]=R;d[i+1]=G;d[i+2]=B;d[i+3]=255}}
 g.putImageData(im,0,0);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;t.wrapS=T.RepeatWrapping;return t})();
/* nuvens em espiral (camada própria, transparente) */
TX.nuvens=(()=>{const w=1024,h=512,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),im=g.createImageData(w,h),d=im.data;
 const nC=mkNoise(37,12,40),nW=mkNoise(41,8,40);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const u=x/w*12,v=y/h*6;const wu=fbm(nW,u*.5,v*.5,3)*4,wv=fbm(nW,u*.5+9,v*.5+4,3)*4;const n=fbm(nC,u+wu,v+wv,6);
  const a=smooth(.5,.68,n);const sh=smooth(.5,.8,n);const i=(y*w+x)*4;d[i]=lp(200,255,sh);d[i+1]=lp(210,255,sh);d[i+2]=lp(225,255,sh);d[i+3]=a*245}
 g.putImageData(im,0,0);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;t.wrapS=T.RepeatWrapping;return t})();""")
sub("const earth=new T.Mesh(new T.SphereGeometry(10,64,48),std({map:TX.terra,roughness:.8}));earth.position.set(2,-8,-26);S.add(earth);",
    "const earth=new T.Mesh(new T.SphereGeometry(10,96,64),std({map:TX.terra,roughness:.75,metalness:.05}));earth.position.set(2,-8,-26);S.add(earth);\nconst clouds=new T.Mesh(new T.SphereGeometry(10.12,96,64),std({map:TX.nuvens,transparent:true,depthWrite:false,roughness:1}));earth.add(clouds);")
sub("new T.MeshBasicMaterial({color:'#7cc0ff',transparent:true,opacity:.2,side:T.BackSide})","new T.MeshBasicMaterial({color:'#6fb6ff',transparent:true,opacity:.28,side:T.BackSide})")
# relevo nas paredes: a própria textura vira mapa de relevo (rejunte afunda, bisel salta)
sub("const bw=new T.Mesh(geo,std({map:rep(wallTex,1,1),roughness:.55,metalness:.3,side:T.DoubleSide}));",
    "const bw=new T.Mesh(geo,std({map:rep(wallTex,1,1),bumpMap:rep(wallTex,1,1),bumpScale:.025,roughness:.55,metalness:.3,side:T.DoubleSide}));")
sub("const sd=std({map:rep(wallTex,3.3,2),roughness:.55,metalness:.3,side:T.DoubleSide});",
    "const sd=std({map:rep(wallTex,3.3,2),bumpMap:rep(wallTex,3.3,2),bumpScale:.025,roughness:.55,metalness:.3,side:T.DoubleSide});")

# ---------- 4. Dormitório: sacos acolchoados (tecido com costura) e mais juntos (cabem os 3 no quadro) ----------
sub("const bagZ=-2.7;[['#2B47C8',-1.6],['#2FB85A',0],['#1FA99F',1.6]].forEach(([c,x])=>{const m=std({color:c,roughness:.8});",
    "const quilt=cvs(256,256,(g,w,h)=>{g.fillStyle='#e9e9ee';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=32){const gr=g.createLinearGradient(0,y,0,y+32);gr.addColorStop(0,'rgba(255,255,255,.35)');gr.addColorStop(.6,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.35)');g.fillStyle=gr;g.fillRect(0,y,w,32);g.strokeStyle='rgba(0,0,0,.45)';g.setLineDash([6,5]);g.lineWidth=2;g.beginPath();g.moveTo(0,y+31);g.lineTo(w,y+31);g.stroke();g.setLineDash([])}for(let i=0;i<3000;i++){g.fillStyle=`rgba(0,0,0,${sr()*.06})`;g.fillRect(sr()*w,sr()*h,2,2)}});\n"
    " const bagZ=-2.7;[['#2B47C8',-1.25],['#2FB85A',0],['#1FA99F',1.25]].forEach(([c,x])=>{const m=std({color:c,map:rep(quilt,2,1.4),bumpMap:rep(quilt,2,1.4),bumpScale:.03,roughness:.85});")
sub("pos:[[-1.6,bagZ],[0,bagZ],[1.6,bagZ]]","pos:[[-1.25,bagZ],[0,bagZ],[1.25,bagZ]]")

# ---------- 5. Exterior: Terra longe, câmeras afastadas do casco (bug do painel gigante e da janela branca) ----------
sub("janela:null,bg:'#03040f',earth:v3(4,-12,-24)};","janela:null,bg:'#03040f',earth:v3(18,-15,-66)};")
i,j=between("function exShot(mode){","\n/* telão e relógios")
h=h[:i]+r"""function exShot(mode){const C=SHIP,w=winChars[CAST.indexOf(sel)]||winChars[0],wx=w?w.pl.getWorldPosition(v3()):v3(0,2.6,-4.9),L=(a,b,e)=>a.clone().lerp(b,e);
 switch(mode){
  case 'push':return e=>[v3(7-2.5*e,5.2-1.2*e,C.z+17-5*e),v3(-.6,2.4,C.z)];
  case 'dolly':return e=>[v3(-7+9*e,4.4,C.z+11),v3(-5+8*e,2.4,C.z)];
  case 'orbita':return e=>{const a=-1+1.6*e;return[v3(Math.sin(a)*15,5.5,C.z+Math.cos(a)*15),v3(0,2.4,C.z)]};
  case 'contra':return e=>[v3(-2+4*e,-2.8,C.z+8.5),v3(0,3,C.z)];
  case 'plonge':return e=>[v3(2-4*e,14,C.z+7),v3(0,0,C.z-2)];
  case 'close':return e=>[v3(wx.x+.3,wx.y+.08,wx.z+2.5-.6*e),wx.clone()];
  case 'janela':return e=>[v3(-4+3*e,5.2,C.z+15),v3(4,-1,-34)];
  case 'sobe':return e=>[v3(-6+3*e,2.4+7*e,C.z+14+4*e),v3(0,2.2,C.z)];
  case 'revela':return e=>[L(v3(wx.x+.3,wx.y+.08,wx.z+1.9),v3(5,6.5,C.z+19),e),L(wx,v3(0,2.2,C.z),e)];
  default:return e=>[v3(-5+5*e,7,C.z+24),v3(0,1,C.z-8)];
 }}
"""+h[j:]

# ---------- 6. Câmera de interior: close médio (cabeça inteira + tronco), recuo revelador C02, sobrevoo C04 ----------
sub("  case 'contra':return e=>[v3(m.x+.3,.32+.3*e,m.z+2.7-.6*e),v3(m.x,m.y+1.9,m.z)];",
    "  case 'contra':return e=>[v3(m.x+.3,.3+.25*e,m.z+2.9-.5*e),v3(m.x,m.y+1.55,m.z)];")
sub("  case 'close':return e=>[v3(m.x+.2,m.y+1.6,m.z+2.2-.6*e),v3(m.x,m.y+1.55,m.z)];",
    "  case 'close':return e=>[v3(m.x+.25,m.y+1.5,m.z+2.75-.5*e),v3(m.x,m.y+1.36,m.z)];\n"
    "  case 'revela':return e=>[L(v3(m.x+.15,m.y+1.55,m.z+1.9),v3(0,3.1,9.6),e),L(v3(m.x,m.y+1.45,m.z),v3(0,1.4,-1),e)];\n"
    "  case 'sobe':return e=>[v3(-1+2*e,1.5+3.4*e,8.8-1.4*e),v3(0,1.2-.3*e,-1)];")
sub("const CAMS=[['push','Push-in'],","const CAMS=[['revela','Recuo revelador (C02)'],['sobe','Sobrevoo (C04)'],['push','Push-in'],")
sub("const CAMDEF={push:'pico',","const CAMDEF={revela:'freio',sobe:'geo',push:'pico',")

# ---------- 7. Personagens: molde da referência (02-personagens A, 07 tokens) ----------
i,j=between("const OL='#1A1214',CW=512,CH=768;","function pose(c,t){")
h=h[:i]+r"""/* tokens da biblioteca (07-paleta A): contorno, olho, cabeça com 2 tons de cel shading */
const OL='#231819',EYE='#1A1214',CW=512,CH=832,GY=806,OLW=7.5,LW=11,HAND=12;
const TOK={cabeca:'#FCFBFE',sombra:'#D9D6E6',lingua:'#F07A8A',suor:'#8FD3F4',bochecha:'#F2A7B5',castanho:'#56362E',ruivo:'#C0562A'};
/* elenco original; roupas com cores-token da biblioteca (laranja de acento, marinho, bordô) */
const CAST=[
 {id:'pipo',nome:'Pipo',papel:'o recruta',cor:'#EC8E2F',esc:'#A85A17',exp:'deboche',pose:'cintura',hair:'espeto',badge:'RECRUTA',prop:'pouch'},
 {id:'dora',nome:'Dora',papel:'a comandante',cor:'#1F2F55',esc:'#121B33',exp:'neutro',pose:'cruzados',hair:'chanel',badge:'★',prop:'prancheta'},
 {id:'balta',nome:'Baltazar',papel:'o engenheiro',cor:'#7A2436',esc:'#4D1522',exp:'feliz',pose:'acenando',hair:'barba',badge:'⚙',prop:'chave'}];
/* expressões com os códigos da biblioteca (03-expressoes) */
const EXPS=[['neutro','E01 Neutro'],['deboche','E02 Convencido'],['feliz','E03 Feliz'],['choque','E04 Choque'],['preocupado','E05 Preocupado'],['bravo','E06 Raiva'],['grito','E07 Gritando'],['esforco','E08 Esforço'],['tedio','E09 Inexpressivo'],['possuido','E10 Possuído'],['descolado','E11 Descolado'],['furia','E12 Fúria'],['alivio','E13 Aliviado'],['nervoso','E14 Nervoso'],['determinado','E15 Determinado'],['espanto','E16 Espanto'],['sono','E17 Dormindo'],['desconfiado','E18 Desconfiado'],['revira','Revirando os olhos'],['malicia','Sorriso malicioso'],['piscada','Piscadela']];
const POSES=[['parado','Parado'],['cintura','Mão na cintura'],['acenando','Acenando'],['cruzados','Braços cruzados'],['apontando','Apontando'],['punho','Punho erguido'],['botao','Aperta o botão'],['bebendo','Bebendo (canudo)'],['segurando','Mostrando objeto'],['encolhido','Encolhido'],['puxando','Puxando (esforço)'],['comemora','Comemorando'],['erguendo','Erguendo ao céu']];
function ln(g,pts,w=11){g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.strokeStyle=OL;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()}
"""+h[j:]

i,j=between("let gestCurve='estalo',gestDur=.24;","function buildWinChars(){")
old=h[i:j]
dp=old[old.index("function drawProp("):old.index("function hair(")]
hr_=old[old.index("function hair("):old.index("/* gramática de expressões")]
hr_=hr_.replace("g.fillStyle='#eceef5';","g.fillStyle=TOK.castanho;").replace("g.fillStyle='#d9662b';","g.fillStyle=TOK.ruivo;")
new=r"""let gestCurve='estalo',gestDur=.24;
/* o desenho das poses continua no sistema antigo; aqui ele é levado para o molde novo:
   ombros e quadris no corpo de feijão, braços ~0,85 cabeça, pernas ~1,25 cabeça (altura total ≈ 3 cabeças) */
const SH0=[[184,432],[328,432]],SH1=[[186,352],[326,352]],HP0=[[232,592],[280,592]],HP1=[[236,492],[276,492]];
const mA=(p,i)=>[SH1[i][0]+(p[0]-SH0[i][0])*1.2,SH1[i][1]+(p[1]-SH0[i][1])*1.2];
const mL=(p,i)=>[HP1[i][0]+(p[0]-HP0[i][0])*1.1,HP1[i][1]+(p[1]-HP0[i][1])*2.03];
const BODY={cx:256,y:286,w:176,h:216};
function beanPath(g,cx,y0,w,h){g.beginPath();g.moveTo(cx,y0);g.bezierCurveTo(cx+w*.42,y0,cx+w*.5,y0+h*.33,cx+w*.5,y0+h*.6);g.bezierCurveTo(cx+w*.5,y0+h*.93,cx+w*.3,y0+h,cx,y0+h);
 g.bezierCurveTo(cx-w*.3,y0+h,cx-w*.5,y0+h*.93,cx-w*.5,y0+h*.6);g.bezierCurveTo(cx-w*.5,y0+h*.33,cx-w*.42,y0,cx,y0);g.closePath()}
/* cabeça: círculo levemente mais largo em cima */
function headPath(g,hx,hy,r){g.beginPath();for(let i=0;i<=72;i++){const a=i/72*PI*2,k=1+.06*Math.max(0,-Math.sin(a))-.02*Math.max(0,Math.sin(a));const x=hx+Math.cos(a)*r*1.03*k,y=hy+Math.sin(a)*r*k;i?g.lineTo(x,y):g.moveTo(x,y)}g.closePath()}
function drawChar(g,c,t,dt=0){
 g.clearRect(0,0,CW,CH);
 if(c.pose!==c.pp){c.from=c.last||null;c.tr=0;c.pp=c.pose}
 if(c.exp!==c.pe){c.et=0;c.pe=c.exp}   /* troca de expressão seca (sem pop): 03-expressoes, regra 1 */
 c.tr=(c.tr||0)+dt;c.et=(c.et||0)+dt;
 const tg=limbs(c,t);let o=tg;
 if(c.from&&gestDur>0&&c.tr<gestDur)o=mixL(c.from,tg,CV[gestCurve].f(c.tr/gestDur));
 c.last=o;
 const br=(pp(t+c.ph,1.5,CV.easy.f)*2-1)*7;   /* M01 respiração ≈ 2% da altura */
 g.save();g.translate(256,GY);g.rotate(o.lean);g.translate(-256,-GY);g.translate(0,o.drop);
 /* pernas de palito longas (M02 caminhada, M05 flutuar) */
 let legs=o.Lg.map((l,i)=>l.map(p=>mL(p,i)));
 if(c.walk){const s=(pp(t,.4,CV.easy.f)*2-1)*50;legs=[[[236,492],[226+s,798],[202+s,800]],[[276,492],[286-s,798],[310-s,800]]];g.translate(0,-pp(t,.2,CV.suave.f)*12)}
 if(c.float){const s=(pp(t+c.ph,1.2,CV.easy.f)*2-1)*16;legs=[[[236,492],[212+s,768],[188+s,784]],[[276,492],[262-s,780],[240-s,798]]]}
 legs.forEach(l=>ln(g,l,LW));
 const arms=o.A.map((a,i)=>a.map(p=>mA(p,i)));
 const fw=(a,i)=>c.float?a.map((p,j)=>j>1?[p[0],p[1]-(pp(t+i,1.3,CV.easy.f)*2-1)*14]:p):a;
 const arm=i=>{const a=fw(arms[i],i);ln(g,a,LW);const e=a[a.length-1];dot(g,e[0],e[1],HAND)};   /* mão = bolinha escura */
 [0,1].forEach(i=>{if(!o.F[i])arm(i)});
 /* corpo de feijão, sem pescoço, cel shading de 2 tons */
 const B=BODY,by=B.y+br;
 g.fillStyle=c.esc;beanPath(g,B.cx,by,B.w,B.h);g.fill();
 g.save();beanPath(g,B.cx,by,B.w,B.h);g.clip();g.fillStyle=c.cor;g.beginPath();g.ellipse(B.cx-B.w*.16,by+B.h*.38,B.w*.58,B.h*.64,0,0,7);g.fill();g.restore();
 g.lineWidth=OLW;g.strokeStyle=OL;beanPath(g,B.cx,by,B.w,B.h);g.stroke();
 /* bandeira, crachá e botões em linha fina (≈55% do contorno) */
 g.save();g.translate(196,by+70);g.fillStyle='#1d9a48';g.lineWidth=4;g.strokeStyle=OL;g.fillRect(0,0,34,22);g.strokeRect(0,0,34,22);g.fillStyle='#ffd23f';g.beginPath();g.moveTo(17,3);g.lineTo(31,11);g.lineTo(17,19);g.lineTo(3,11);g.fill();g.fillStyle='#1e3f9e';g.beginPath();g.arc(17,11,5,0,7);g.fill();g.restore();
 g.fillStyle='#fff';g.strokeStyle=OL;g.lineWidth=4;
 if(c.badge.length>2){g.beginPath();g.roundRect(240,by+68,76,26,5);g.fill();g.stroke();g.fillStyle=OL;g.font='900 12px "Archivo Black",sans-serif';g.textAlign='center';g.fillText(c.badge,278,by+86)}
 else{g.beginPath();g.arc(292,by+82,19,0,7);g.fill();g.stroke();g.fillStyle=c.cor;g.font='900 22px Archivo,sans-serif';g.textAlign='center';g.fillText(c.badge,292,by+90)}
 g.textAlign='left';[0,1,2].forEach(i=>dot(g,222,by+124+i*26,5));
 [0,1].forEach(i=>{if(o.F[i])arm(i)});
 const mp=p=>{const q=mA([p.x,p.y],1);return Object.assign({},p,{x:q[0],y:q[1],straw:p.straw?[262,244+br*.6]:null})};
 if(o.prop&&!o.prop.straw)drawProp(g,mp(o.prop),t);
 if(c.pose==='parado'&&c.prop==='chave')drawProp(g,{k:'chave',x:150,y:548},t);
 /* cabeça grande (≈1/3 da altura), sobrepõe o corpo; desenhada no sistema antigo e reduzida */
 const hx=256,hy=226,hr=148,HS=.81,NY=322+br*.6,HY=196+br*.6;
 g.save();g.translate(256,NY);g.rotate(o.tilt+(c.float?(pp(t+c.ph,1.6,CV.easy.f)*2-1)*.06:0));g.translate(-256,-NY);
 g.translate(256,HY);g.scale(HS,HS);g.translate(-hx,-hy);
 g.fillStyle=TOK.sombra;headPath(g,hx,hy,hr);g.fill();
 g.save();headPath(g,hx,hy,hr);g.clip();g.fillStyle=TOK.cabeca;g.beginPath();g.ellipse(hx-hr*.08,hy-hr*.14,hr*1.0,hr*.94,0,0,7);g.fill();g.restore();
 g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();
 if(c.look!==c.lkT){c.lkF=c.lookV||0;c.lkT=c.look;c.lkt=0}c.lkt=(c.lkt||0)+dt;c.lookV=lp(c.lkF||0,c.look||0,CV.suave.f(cl01(c.lkt/.3)));
 hair(g,c,hx,hy,hr);g.save();g.translate(c.lookV*26,0);face(g,c,hx,hy,t);
 if(c.hair==='chanel'&&c.exp!=='descolado'){g.lineWidth=6;g.strokeStyle=OL;[-1,1].forEach(s=>{g.beginPath();g.arc(hx+s*46,hy-4,27,0,7);g.stroke()});ln(g,[[hx-19,hy-6],[hx+19,hy-6]],6)}
 g.restore();
 g.restore();
 if(o.prop&&o.prop.straw)drawProp(g,mp(o.prop),t);
 g.restore();
 }
const dot=(g,x,y,r=12)=>{g.fillStyle=OL;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
"""+dp+hr_+r"""/* rostos: o "kit" de peças da biblioteca (03-expressoes) e os códigos E01–E18 */
function face(g,c,hx,hy,t){
 const e=c.exp,ex=46,ey=hy-6,my=hy+56,blink=((t+c.ph)%3.6)<.12,et=c.et||0;
 const L=(pts,w=9,col=EYE)=>{g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.strokeStyle=col;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()};
 const Q=(x1,y1,cx,cy,x2,y2,w=9)=>{g.lineWidth=w;g.lineCap='round';g.strokeStyle=EYE;g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo(cx,cy,x2,y2);g.stroke()};
 /* sobrancelha: o=ponta de fora, i=ponta de dentro (positivo = desce) */
 const brow=(s,o,i,w=15)=>L([[hx+s*(ex+22),ey-44+o],[hx+s*(ex-16),ey-44+i]],w);
 const brows=(o,i,w)=>{brow(-1,o,i,w);brow(1,o,i,w)};
 const oval=(s,dx=0,dy=0,k=1,col=EYE)=>{g.fillStyle=col;g.beginPath();g.ellipse(hx+s*ex+dx,ey+dy,9.5*k,12.5*k,0,0,7);g.fill()};
 const shut=s=>L([[hx+s*ex-14,ey+2],[hx+s*ex+14,ey+2]],8);
 const eyes=(dx=0,dy=0)=>{if(blink){shut(-1);shut(1)}else{oval(-1,dx,dy);oval(1,dx,dy)}};
 const circ=(s,R=24,pr=8,dx=0,dy=0)=>{g.fillStyle='#fff';g.strokeStyle=EYE;g.lineWidth=7;g.beginPath();g.arc(hx+s*ex,ey,R,0,7);g.fill();g.stroke();g.fillStyle=EYE;g.beginPath();g.arc(hx+s*ex+dx,ey+dy,pr,0,7);g.fill()};
 const lid=(s,dx=0,dy=4)=>{g.save();g.beginPath();g.rect(hx+s*ex-22,ey-1,44,30);g.clip();oval(s,dx,dy,1.05);g.restore();L([[hx+s*ex-16,ey-1],[hx+s*ex+16,ey-1]],8)};
 const happy=s=>{g.lineWidth=9;g.lineCap='round';g.strokeStyle=EYE;g.beginPath();g.arc(hx+s*ex,ey+9,14,PI*1.12,PI*1.88);g.stroke()};
 const down=s=>{g.lineWidth=8;g.lineCap='round';g.strokeStyle=EYE;g.beginPath();g.arc(hx+s*ex,ey-8,14,PI*.15,PI*.85);g.stroke()};
 const vee=s=>L([[hx+s*ex-s*14,ey-11],[hx+s*ex+s*8,ey],[hx+s*ex-s*14,ey+11]],8);
 const mLine=(w=22,dy=0,tl=0)=>L([[hx-w,my+dy+tl],[hx+w,my+dy-tl]],9);
 const smirk=()=>Q(hx-26,my+2,hx+4,my+16,hx+32,my-12);
 const smile=(w=28)=>Q(hx-w,my-4,hx,my+20,hx+w,my-4);
 const oMouth=(rx=15,ry=20)=>{g.fillStyle=EYE;g.beginPath();g.ellipse(hx,my+10,rx,ry,0,0,7);g.fill();g.save();g.beginPath();g.ellipse(hx,my+10,rx,ry,0,0,7);g.clip();g.fillStyle=TOK.lingua;g.beginPath();g.ellipse(hx,my+10+ry*.75,rx*.75,ry*.45,0,0,7);g.fill();g.restore()};
 const grid=(w=74,h=32,dy=0,cols=4)=>{const x=hx-w/2,y=my-h/2+dy;g.fillStyle='#fff';g.strokeStyle=EYE;g.lineWidth=7;g.beginPath();g.roundRect(x,y,w,h,9);g.fill();g.stroke();for(let i=1;i<cols;i++)L([[x+w*i/cols,y+3],[x+w*i/cols,y+h-3]],4);L([[x+4,y+h/2],[x+w-4,y+h/2]],4)};
 const dOpen=(w=50,hh=60,o=0)=>{const P=()=>{g.beginPath();g.moveTo(hx-w,my-14);g.lineTo(hx+w,my-14);g.quadraticCurveTo(hx+w*.92,my+hh+o,hx,my+hh+o);g.quadraticCurveTo(hx-w*.92,my+hh+o,hx-w,my-14);g.closePath()};
  P();g.fillStyle='#3a0d14';g.fill();g.save();P();g.clip();g.fillStyle='#fff';g.fillRect(hx-w,my-14,w*2,16);g.fillStyle=TOK.lingua;g.beginPath();g.ellipse(hx,my+hh+o-6,w*.48,15,0,0,7);g.fill();g.restore();P();g.lineWidth=7;g.strokeStyle=EYE;g.stroke()};
 const wavy=(w=26,a=4,dy=0)=>{g.lineWidth=8;g.strokeStyle=EYE;g.lineCap='round';g.beginPath();for(let x=-w;x<=w;x+=3)g.lineTo(hx+x,my+dy+Math.sin(x/w*PI*2)*a);g.stroke()};
 /* gota de suor: aparece de repente (pop) e fica */
 const sweat=()=>{const s=CV.passa.f(cl01(et/.22)),d=Math.min(et*6,12);g.save();g.translate(hx+122,hy-74+d);g.scale(s,s);g.fillStyle=TOK.suor;g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(0,-30);g.quadraticCurveTo(22,8,0,15);g.quadraticCurveTo(-22,8,0,-30);g.fill();g.stroke();g.fillStyle='#fff';g.beginPath();g.ellipse(-6,3,4,6,0,0,7);g.fill();g.restore()};
 const blush=()=>{g.fillStyle=TOK.bochecha;[-1,1].forEach(s=>{g.beginPath();g.ellipse(hx+s*(ex+38),my-16,20,11,0,0,7);g.fill()})};
 const steam=()=>{for(let k=0;k<3;k++){const u=((t*.9+k/3)%1),x=hx+(k-1)*70+Math.sin(t*3+k)*8,y=hy-150-u*90,r=18+u*20;g.globalAlpha=1-u;g.fillStyle='#fff';g.strokeStyle=OL;g.lineWidth=5;[[0,0],[r*.8,-r*.3],[-r*.7,-r*.2]].forEach(([a,b])=>{g.beginPath();g.arc(x+a,y+b,r*.6,0,7);g.fill();g.stroke()});g.globalAlpha=1}};
 switch(e){
 case 'neutro':eyes();brows(0,-2,13);mLine(20);break;                                         /* E01 */
 case 'deboche':lid(-1);lid(1);brow(-1,0,2);brow(1,-16,-10);smirk();break;                    /* E02 convencido */
 case 'feliz':happy(-1);happy(1);brows(-8,-12,12);smile(26);blush();break;                   /* E03 */
 case 'choque':circ(-1,27,7);circ(1,27,7);brows(-20,-24,13);oMouth(18,25);break;              /* E04 */
 case 'flagrado':case 'preocupado':circ(-1,23,8,Math.sin(t*18)*1.5);circ(1,23,8,Math.sin(t*18)*1.5);brows(8,-14,13);wavy(26,4);sweat();break; /* E05 */
 case 'bravo':circ(-1,23,9,0,3);circ(1,23,9,0,3);brows(-10,16,16);grid(74,32);break;          /* E06 */
 case 'grito':eyes(0,2);brows(-10,16,16);dOpen(52,66,Math.abs(Math.sin(t*11))*10);break;      /* E07 */
 case 'esforco':vee(-1);vee(1);brows(-4,10,15);dOpen(40,36,Math.abs(Math.sin(t*14))*4);sweat();break; /* E08 */
 case 'tedio':lid(-1,0,6);lid(1,0,6);brows(0,0,12);mLine(18);break;                           /* E09 */
 case 'possuido':{g.save();headPath(g,hx,hy,148);g.clip();g.fillStyle='rgba(40,10,30,.55)';g.fillRect(hx-160,ey-70,320,60);g.restore();
  [-1,1].forEach(s=>{oval(s,0,0,1.15,'#ff2a2a');g.fillStyle='#fff';g.beginPath();g.arc(hx+s*ex-3,ey-4,3.5,0,7);g.fill()});brows(-12,18,17);grid(110,30,0,6);
  L([[hx-110,hy-60],[hx-90,hy-82],[hx-96,hy-104]],4,'#d8202a');L([[hx+100,hy-40],[hx+118,hy-70]],4,'#d8202a');break}  /* E10 */
 case 'descolado':{g.fillStyle='#0f0f14';g.strokeStyle=OL;g.lineWidth=6;[-1,1].forEach(s=>{g.beginPath();g.roundRect(hx+s*ex-30,ey-20,60,38,12);g.fill();g.stroke();g.fillStyle='rgba(90,220,140,.75)';g.beginPath();g.moveTo(hx+s*ex-18,ey-14);g.lineTo(hx+s*ex-4,ey-14);g.lineTo(hx+s*ex-20,ey+8);g.closePath();g.fill();g.fillStyle='#0f0f14'});
  L([[hx-16,ey-6],[hx+16,ey-6]],6);L([[hx-ex-30,ey-10],[hx-ex-60,ey-18]],5);L([[hx+ex+30,ey-10],[hx+ex+60,ey-18]],5);
  g.fillStyle='#fff';g.strokeStyle=EYE;g.lineWidth=7;g.beginPath();g.moveTo(hx-40,my-10);g.quadraticCurveTo(hx,my-2,hx+42,my-14);g.quadraticCurveTo(hx+28,my+28,hx-4,my+26);g.quadraticCurveTo(hx-34,my+22,hx-40,my-10);g.fill();g.stroke();L([[hx-36,my+2],[hx+38,my-4]],4);break} /* E11 */
 case 'furia':eyes(0,4);brows(-14,22,18);grid(84,34);steam();break;                           /* E12 */
 case 'alivio':down(-1);down(1);brows(4,-6,12);wavy(22,3);sweat();break;                      /* E13 */
 case 'nervoso':oval(-1);shut(1);brow(-1,-12,-4);brow(1,8,2);grid(68,26);sweat();break;      /* E14 */
 case 'determinado':eyes();if(!blink){g.fillStyle='#fff';[-1,1].forEach(s=>{g.beginPath();g.arc(hx+s*ex-3,ey-5,3.5,0,7);g.fill()})}brows(-4,9,15);mLine(14);break; /* E15 */
 case 'espanto':circ(-1,31,7);circ(1,31,7);brows(-26,-30,12);g.fillStyle=EYE;g.beginPath();g.ellipse(hx,my+12,10,14,0,0,7);g.fill();break; /* E16 */
 case 'sono':down(-1);down(1);mLine(14);{g.fillStyle='#9fb5ff';g.strokeStyle=OL;g.lineWidth=4;g.font='900 46px "Archivo Black",sans-serif';const z=(t*.8)%1;g.globalAlpha=1-z;g.strokeText('z',hx+120,hy-110-z*50);g.fillText('z',hx+120,hy-110-z*50);g.globalAlpha=1}break; /* E17 */
 case 'desconfiado':g.save();g.beginPath();g.rect(hx-ex-22,ey,44,20);g.clip();oval(-1,0,2);g.restore();L([[hx-ex-16,ey],[hx-ex+16,ey]],8);oval(1);brow(-1,8,10);brow(1,-18,-12);L([[hx-20,my+4],[hx+22,my-5]],9);break; /* E18 */
 case 'revira':{const r=Math.sin(t*3);[-1,1].forEach(s=>oval(s,r*6,-14,.85));brows(-14,-10,13);mLine(18,0,3);break}
 case 'malicia':lid(-1,8);lid(1,8);brows(-12,8,14);grid(92,26,0,5);break;
 case 'piscada':oval(-1);happy(1);brow(-1,-8,-10);brow(1,4,4);smile(26);break;
 }}
"""
h=h[:i]+new+h[j:]

# geometria do cartão: mesma altura no mundo, proporção nova do canvas
sub("const m=new T.Mesh(new T.PlaneGeometry(1.4,2.1),new T.MeshStandardMaterial({map:c.tex,transparent:true,alphaTest:.5,roughness:.9,side:T.DoubleSide}));m.geometry.translate(0,1.05,0);",
    "const m=new T.Mesh(new T.PlaneGeometry(2.1*CW/CH,2.1),new T.MeshBasicMaterial({map:c.tex,transparent:true,alphaTest:.5,side:T.DoubleSide,toneMapped:false}));m.geometry.translate(0,1.05-(CH-GY)/CH*2.1,0);")
sub("tx.repeat.set(.62,.42);tx.offset.set(.19,.58);","tx.repeat.set(.6,.4);tx.offset.set(.2,.58);")
# tingimento pela luz da cena (02-personagens: cabeça lavanda à noite, rosada no alerta)
sub("Object.values(ENVS).forEach(v=>v.ceilL.forEach(m=>m.material.emissiveIntensity=n?.25:1.6));",
    "Object.values(ENVS).forEach(v=>v.ceilL.forEach(m=>m.material.emissiveIntensity=n?.25:1.6));CAST.forEach(c=>c.mesh&&c.mesh.material.color.set(n?'#B6B9D6':a?'#FFD8D6':'#FFFFFF'));")

# ---------- 8. Transições (08-edicao B): corte seco, fusão 0,42 s, chicote com borrão, clarão curto ----------
sub("let flashOn=false;function doFlash(mid){flashOn=true;flashEl.classList.remove('out');flashEl.style.opacity=1;setTimeout(()=>{mid&&mid();setTimeout(()=>{flashEl.classList.add('out');flashEl.style.opacity=0;flashOn=false},90)},270)}",
r"""/* transições guiadas pelo relógio da cena (não por CSS), para o render quadro a quadro sair igual */
const fadeCv=document.getElementById('fade'),fadeCx=fadeCv.getContext('2d'),mbg=document.getElementById('mbg');let trn=null;
function startTrn(k,go,dir=1){if(!k||k==='corte'){go&&go();trn=null;return}
 trn={k,t:0,go,done:false,dir};
 if(k==='fusao'){fadeCv.width=R.domElement.width;fadeCv.height=R.domElement.height;fadeCx.drawImage(R.domElement,0,0);fadeCv.style.opacity=1;go&&go();trn.done=true}}
function trnUpdate(dt){if(!trn)return;trn.t+=dt;const t=trn.t;
 if(trn.k==='fusao'){const u=cl01(t/.42);fadeCv.style.opacity=1-CV.easy.f(u);if(u>=1){fadeCv.style.opacity=0;trn=null}return}
 if(trn.k==='flash'){const A=.1,B=.28;if(t<A)flashEl.style.opacity=CV.arranque.f(t/A);else{if(!trn.done){trn.done=true;trn.go&&trn.go()}const u=cl01((t-A)/B);flashEl.style.opacity=1-CV.suave.f(u);if(u>=1){flashEl.style.opacity=0;trn=null}}return}
 if(trn.k==='chicote'){const A=.1,B=.13;let off,bl;if(t<A){const u=t/A;off=trn.dir*.5*u*u;bl=22*u}else{if(!trn.done){trn.done=true;trn.go&&trn.go()}const u=cl01((t-A)/B);off=-trn.dir*.5*(1-u)*(1-u);bl=22*(1-u);if(u>=1){off=0;bl=0;trn=null}}
  cam.rotateY(off);mbg.setAttribute('stdDeviation',bl.toFixed(1)+' 0');R.domElement.style.filter=bl>.4?'url(#mb)':'none'}}
let flashOn=false;function doFlash(mid){startTrn('flash',mid)}""")
sub("if(u>=.94&&!flashOn){","if(u>=.94&&!trn){")
sub("earth.rotation.y+=dt*.01;camUpdate(dt,t);R.render(S,cam);",
    "earth.rotation.y+=dt*.01;clouds.rotation.y+=dt*.006;camUpdate(dt,t);trnUpdate(dt);R.render(S,cam);")
sub("if(rtOn&&rtI>=0){rtT+=dt;if(rtT>=ROTEIRO[rtI].dur)nextShot()}",
    "if(rtOn&&rtI>=0){rtT+=dt;if(pend.length)pend=pend.filter(a=>{if(rtT>=a.t){applyA(a);return false}return true});if(rtT>=ROTEIRO[rtI].dur)nextShot()}")
# cristais maiores no exterior (a câmera agora fica longe)
sub("glit.material.size=.1+Math.sin(t*12)*.03;","glit.material.size=(envKey==='exterior'?.3:.1)+Math.sin(t*12)*.03;")

# ---------- 9. Legenda em blocos de 1 a 3 palavras ----------
sub("function playCaption(text,ms,keep){clearInterval(capTimer);const w=String(text).trim().split(/\\s+/).filter(Boolean);let i=0;",
    "function capChunks(text){const out=[];let cur=[];String(text).trim().split(/\\s+/).filter(Boolean).forEach(x=>{if(cur.length&&(cur.join(' ')+' '+x).length>13){out.push(cur.join(' '));cur=[]}cur.push(x);if(cur.length>=3||/[.,!?…:;]$/.test(x)){out.push(cur.join(' '));cur=[]}});if(cur.length)out.push(cur.join(' '));return out}\n"
    "function playCaption(text,ms,keep){clearInterval(capTimer);const w=capChunks(text);let i=0;")

# ---------- 10. Roteiro: transição por plano + ações na palavra-chave ----------
i,j=between("function nextShot(){","window.__rt=")
h=h[:i]+r"""let pend=[];
function applyA(a){const c=CAST.find(x=>x.id===a.p);if(!c)return;if(a.vis!==undefined&&a.vis!==c.vis){c.vis=a.vis;c.vt=0}['exp','pose','look','float','walk','x','z'].forEach(k=>{if(a[k]!==undefined)c[k]=a[k]})}
function nextShot(){rtI++;if(rtI>=ROTEIRO.length){rtOn=false;$('rot').setAttribute('aria-pressed',false);return}
 const s=ROTEIRO[rtI],go=()=>{if(s.env&&s.env!==envKey)setEnv(s.env);if(s.luz){luz=s.luz;applyLuz();mark('luz',luz)}
  pend=[];(s.acoes||[]).forEach(a=>{if(a.t>0)pend.push(a);else applyA(a)});
  if(s.sel)sel=CAST.find(x=>x.id===s.sel)||sel;camMode=s.cam||'push';camCurve=s.curva||'auto';camDur=s.dur*1.15;camT=0;snap=true;shotDir=1;
  if(s.tela){screenState=s.tela;screenT=0}if(s.cristais)burst();if(s.legenda)playCaption(s.legenda,Math.max(250,s.dur*1000/capChunks(s.legenda).length*.92),true);
  if(s.motores!==undefined)motores=s.motores;refresh();mark('cam',camMode)};
 rtT=0;startTrn(s.transicao||'corte',go,rtI%2?1:-1)}
"""+h[j:]
open(F,"w").write(h);print("ok",len(h))
