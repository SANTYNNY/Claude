/* =====================================================================
   acoes-corpo.js: ações do corpo medidas quadro a quadro nos vídeos originais
   (cerebro/3-movimento/10-acoes-do-corpo.md, códigos M13–M27).

   Entra no montar.py depois de personagens.js/motor.js (igual a realce.js).
   Acrescenta poses novas ao campo `pose` do ROTEIRO, sem mudar as antigas:
     golpe / golpe1 (M13)   cavando (M14)        carregando (M15)
     carregando_baixo (M16) empurrando (M17)     girando (M18)
     batendo (M19)          comendo (M20)        bebendo_caneca (M21)
     arremessando (M22)     binoculo (M23)       pendurado (M24)
     arrastando (M25)       atingido (M26)       correndo (M27)
     digitando (M28)        pintando (M30, prop pincel)
   O objeto vem de `prop` (machado, marreta, martelo, pa, caixa, saco, balde,
   caneca, fruta, bola, chave_inglesa). Poses com final "1" ou de reação
   (golpe1, comendo, arremessando, atingido) rodam uma vez, contadas a partir
   da troca de pose (c.tr); as outras são ciclos.

   Regras medidas (todas a 30 qps):
   - Antecipação segura 3–5 quadros, golpe em 2 quadros (V08), contato
     segurado 5–8 quadros com lascas/estrela, volta em 6 quadros (V05).
   - Ciclos de esforço usam V05/V06, nunca V12 (proibida em personagem).
   - Rastro branco (smear) só no quadro do golpe. Tudo opaco: o cartão usa
     alphaTest .5, então nada de transparência.
   ===================================================================== */
(function(){
if(typeof pose!=='function'||typeof drawProp!=='function'){console.warn('acoes-corpo: motor sem pose/drawProp');return}
const SL=[184,432],SR=[328,432];
const DL=[[152,520],[158,600]],DR=[[360,520],[354,600]];
const LEG=[[[232,592],[218,742],[192,744]],[[280,592],[294,742],[320,744]]];
const FIRME=[[[232,592],[204,668],[178,742],[156,744]],[[280,592],[314,664],[302,742],[324,744]]];
const cv=n=>(CV[n]||CV.suave).f;
const L2=(a,b,k)=>a+(b-a)*k;
const mixA=(A,B,k)=>A.map((p,i)=>[L2(p[0],B[i][0],k),L2(p[1],B[i][1],k)]);
/* mistura duas poses-chave: {R:[cotovelo,mão], L:[...], fR, fL, lean, tilt, drop, ang, legs} */
function mixP(a,b,k){const o={};
 o.R=mixA(a.R||DR,b.R||DR,k);o.L=mixA(a.L||DL,b.L||DL,k);
 o.fR=k>.5?!!b.fR:!!a.fR;o.fL=k>.5?!!b.fL:!!a.fL;
 ['lean','tilt','drop','ang'].forEach(n=>o[n]=L2(a[n]||0,b[n]||0,k));
 const la=a.legs||LEG,lb=b.legs||LEG;
 o.legs=la.length===lb.length&&la[0].length===lb[0].length?[mixA(la[0],lb[0],k),mixA(la[1],lb[1],k)]:(k>.5?lb:la);
 return o}
/* K = [[tempo, poseChave, curva até a próxima], ...] ; u no tempo da sequência */
function chave(K,u){
 if(u<=K[0][0])return mixP(K[0][1],K[0][1],0);
 for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1];
  if(u<=b[0]){const k=cv(a[2]||'V07')((u-a[0])/Math.max(1e-6,b[0]-a[0]));return mixP(a[1],b[1],k)}}
 const z=K[K.length-1][1];return mixP(z,z,0)}
/* converte para o formato que o motor espera */
function saida(P,prop){const o={arms:[],front:[],tilt:P.tilt||0,lean:P.lean||0,drop:P.drop||0,legs:P.legs||LEG,hand:null};
 (P.fR?o.front:o.arms).push([SR,P.R[0],P.R[1]]);
 (P.fL?o.front:o.arms).push([SL,P.L[0],P.L[1]]);
 if(prop)o.prop=prop;return o}
const fase=(t,per)=>pp(t,per/2,cv('V06'))*2-1;   /* −1…1, ciclo completo = per (V06 seno) */
const fr=x=>x-Math.floor(x);

/* ---------------- poses-chave (sistema antigo do motor: ombros em y=432) ---------------- */
const G={ /* M13 golpe com ferramenta de cabo (machado, marreta, picareta) */
 alto:{R:[[392,374],[378,298]],L:[[262,396],[356,308]],fL:1,ang:-1.35,lean:-.06,tilt:-.05},
 alto2:{R:[[386,366],[368,288]],L:[[256,390],[346,300]],fL:1,ang:-1.6,lean:-.09,tilt:-.07},
 bate:{R:[[384,462],[400,522]],L:[[296,474],[386,514]],fL:1,ang:1.0,lean:.09,tilt:.06,drop:8,legs:FIRME},
 rec:{R:[[382,456],[398,512]],L:[[294,468],[382,506]],fL:1,ang:.9,lean:.07,tilt:.05,drop:6,legs:FIRME}};
const CA={ /* M14 cavar com pá */
 pronto:{R:[[366,492],[380,542]],L:[[250,482],[326,478]],fL:1,ang:1.22,lean:.05},
 enfia:{R:[[372,522],[390,578]],L:[[258,504],[340,524]],fL:1,ang:1.32,lean:.1,drop:14,legs:FIRME},
 ergue:{R:[[362,470],[376,500]],L:[[246,460],[316,446]],fL:1,ang:.95,lean:-.02},
 joga:{R:[[386,404],[392,428]],L:[[262,424],[338,414]],fL:1,ang:-1.2,lean:.06}};
const BA={ /* M19 bater/martelar */
 alto:{R:[[392,410],[402,366]],ang:-1.25,tilt:-.02},
 bate:{R:[[396,452],[426,482]],ang:.55,lean:.04,tilt:.03}};
const CO={ /* M20 comer */
 segura:{R:[[392,470],[420,432]]},
 boca:{R:[[372,452],[324,360]],fR:1,tilt:.08,lean:.03}};
const AR={ /* M22 arremessar */
 pronto:{R:[[360,500],[392,540]]},
 atras:{R:[[402,388],[410,318]],L:[[200,450],[236,410]],fL:1,lean:-.08,tilt:-.08,legs:FIRME},
 solta:{R:[[404,414],[462,428]],L:[[170,500],[150,560]],lean:.1,tilt:.06,legs:FIRME},
 segue:{R:[[400,462],[446,520]],lean:.08,tilt:.04,legs:FIRME}};
const AT={ /* M26 levar um golpe */
 voa:{R:[[384,380],[420,326]],L:[[150,380],[126,326]],lean:-.09,tilt:-.16,drop:-6},
 base:{}};
/* estado do tempo de cada pose: ciclos usam t; únicas usam c.tr (tempo desde a troca de pose) */
const P={};
P.golpe=(c,t)=>{const per=.6,u=fr((t+(c.ph||0))/per)*per;
 const Pk=chave([[0,G.alto,'V07'],[.1,G.alto2,'V08'],[.167,G.bate,'V09'],[.24,G.rec,'V07'],[.4,G.rec,'V05'],[.6,G.alto]],u);
 return saida(Pk,ferr(c,Pk,u>.1&&u<.175?[G.alto2.ang,Pk.ang]:null,u>=.167&&u<.4?(u-.167)/.23:-1))};
P.golpe1=(c,t)=>{const u=c.tr||0;
 const Pk=chave([[0,G.alto,'V07'],[.25,G.alto2,'V08'],[.317,G.bate,'V09'],[.4,G.rec,'V07'],[2,G.rec]],u);
 return saida(Pk,ferr(c,Pk,u>.25&&u<.325?[G.alto2.ang,Pk.ang]:null,u>=.317&&u<.55?(u-.317)/.23:-1))};
P.cavando=(c,t)=>{const per=1,u=fr((t+(c.ph||0))/per)*per;
 const Pk=chave([[0,CA.pronto,'V05'],[.25,CA.enfia,'V04'],[.45,CA.ergue,'V08'],[.53,CA.joga,'V09'],[.7,CA.joga,'V05'],[1,CA.pronto]],u);
 const pr=ferr(c,Pk,null,-1,'pa');pr.carga=u>.25&&u<.53;pr.terra=u>=.53&&u<.9?(u-.53)/.37:-1;return saida(Pk,pr)};
P.carregando=(c,t)=>{const Pk={R:[[344,496],[306,540]],L:[[168,496],[206,540]],fR:1,fL:1,lean:-.03,drop:4};
 return saida(mixP(Pk,Pk,0),{k:c.prop||'caixa',x:256,y:548,maos:[[206,540],[306,540]]})};
P.carregando_baixo=(c,t)=>{const Pk={R:[[352,510],[372,582]],L:[[232,516],[300,586]],fL:1,lean:.03,drop:6};return saida(mixP(Pk,Pk,0))};
P.empurrando=(c,t)=>{const Pk={R:[[396,440],[460,452]],L:[[300,446],[440,458]],fL:1,lean:.14,drop:10,legs:c.walk?LEG:FIRME};
 return saida(mixP(Pk,Pk,0))};
P.girando=(c,t)=>{const per=.5,x=(t+(c.ph||0))/per,n=Math.floor(x),k=cv('V05')(Math.min(1,fr(x)/.7));
 const th=-.6+(n+k)*Math.PI/2,C=[300,470],r=34,h1=[C[0]+Math.cos(th)*r,C[1]+Math.sin(th)*r],h2=[C[0]-Math.cos(th)*r,C[1]-Math.sin(th)*r];
 const el=(s,h,o)=>[(s[0]+h[0])/2+o,(s[1]+h[1])/2+30];
 const Pk={R:[el(SR,h1,22),h1],L:[el(SL,h2,6),h2],fR:1,fL:1,lean:.04+.03*Math.sin(k*Math.PI),tilt:.03,legs:FIRME};
 return saida(mixP(Pk,Pk,0))};
P.batendo=(c,t)=>{const per=.4,u=fr((t+(c.ph||0))/per)*per;
 const Pk=chave([[0,BA.alto,'V07'],[.25,BA.alto,'V08'],[.317,BA.bate,'V09'],[.4,BA.alto]],u);
 const imp=u>=.317&&u<.4?(u-.317)/.15:-1;
 if(c.prop&&c.prop!=='nada')return saida(Pk,ferr(c,Pk,null,imp,c.prop||'martelo'));
 return saida(Pk,{k:'nada',x:Pk.R[1][0],y:Pk.R[1][1],imp,pontaV:1})};
P.comendo=(c,t)=>{const u=c.tr||0;
 const Pk=chave([[0,CO.segura,'V07'],[.25,CO.segura,'V08'],[.317,CO.boca,'V10'],[.55,CO.boca,'V04'],[.85,CO.segura]],u);
 if(u>.85)Pk.tilt+=fase(t,.26)*.03;   /* mastigando (V06) */
 return saida(Pk,{k:c.prop||'fruta',x:Pk.R[1][0]+6,y:Pk.R[1][1]-8,mordida:u>.32,straw:u>.3&&u<.7?1:0})};
P.bebendo_caneca=(c,t)=>{const Pk={R:[[362,452],[300,350]],fR:1,tilt:-.12,lean:-.04};
 return saida(mixP(Pk,Pk,0),{k:c.prop||'caneca',x:300,y:352,ang:-.9,straw:1})};
P.arremessando=(c,t)=>{const u=c.tr||0;
 const Pk=chave([[0,AR.pronto,'V03'],[.3,AR.atras,'V07'],[.4,AR.atras,'V08'],[.467,AR.solta,'V09'],[.6,AR.segue,'V07'],[2,AR.segue]],u);
 return saida(Pk,u<.45?{k:c.prop||'bola',x:Pk.R[1][0],y:Pk.R[1][1]-6,rastro2:u>.4}:null)};
P.binoculo=(c,t)=>{const Pk={R:[[350,432],[298,336]],L:[[206,432],[240,336]],fR:1,fL:1,tilt:-.03};
 return saida(mixP(Pk,Pk,0),{k:c.prop||'binoculo',x:269,y:330,straw:1})};
P.pendurado=(c,t)=>{const s=fase(t+(c.ph||0),1.4)*10;
 const legs=[[[236,592],[228+s,668],[224+s*1.6,736],[214+s*1.6,744]],[[276,592],[280+s,670],[286+s*1.6,738],[298+s*1.6,744]]];
 const Pk={R:[[396,360],[364,284]],L:[[300,404],[358,330]],fL:1,tilt:s*.004,legs};return saida(mixP(Pk,Pk,0))};
P.arrastando=(c,t)=>{const Pk={R:[[378,520],[430,598]],lean:-.08,tilt:-.05,drop:6,legs:FIRME};return saida(mixP(Pk,Pk,0))};
P.atingido=(c,t)=>{const u=c.tr||0;
 const Pk=chave([[0,AT.voa,'V07'],[.1,AT.voa,'V11'],[.6,AT.base]],u);
 return saida(Pk,u<.3?{k:'estrela',x:356,y:250,k2:u/.3,straw:1}:null)};
P.correndo=(c,t)=>{const f=fase(t+(c.ph||0),.5),m=Math.max(0,f),n=Math.max(0,-f);
 const legs=[[[236,592],[236+52*f,664-22*m],[226+44*f,744-30*m],[250+44*f,744-30*m]],[[276,592],[276-52*f,664-22*n],[266-44*f,744-30*n],[290-44*f,744-30*n]]];
 const Pk={R:[[336-32*f,506],[360-56*f,548-34*Math.abs(f)]],L:[[176+32*f,506],[166+56*f,548-34*Math.abs(f)]],fL:f>0,lean:.12,tilt:.04,drop:10*Math.abs(f),legs};
 return saida(mixP(Pk,Pk,0))};
/* M30 pintar com pincel: braço estendido para o lado, sobe devagar e desce (V06), corpo acompanha */
P.pintando=(c,t)=>{const f=fase(t+(c.ph||0),.9),y=470-60*f;
 const Pk={R:[[392,y+10],[438,y-24]],L:[[214,480],[236,540]],lean:.04,tilt:.03*f,drop:4+4*Math.abs(f),legs:FIRME};
 return saida(mixP(Pk,Pk,0),{k:c.prop||'pincel',x:Pk.R[1][0],y:Pk.R[1][1],ang:-1.05+.12*f})};
P.digitando=(c,t)=>{const f=fase(t+(c.ph||0),.18);
 const Pk={R:[[352,500],[316,520-10*Math.max(0,f)]],L:[[176,500],[226,520-10*Math.max(0,-f)]],fR:1,fL:1,tilt:.06,lean:.03};return saida(mixP(Pk,Pk,0))};

/* objeto de cabo preso à mão direita, com rastro (smear) e impacto */
function ferr(c,Pk,rastro,imp,k){return{k:k||c.prop||'machado',x:Pk.R[1][0],y:Pk.R[1][1],ang:Pk.ang,rastro,imp,lasca:c.lasca}}

/* ---------------- liga no motor ---------------- */
const poseBase=pose;
pose=function(c,t){const f=P[c.pose];return f?f(c,t):poseBase(c,t)};
if(typeof POSES!=='undefined')[['golpe','M13 Golpe (ciclo)'],['golpe1','M13 Golpe único'],['cavando','M14 Cavando'],['carregando','M15 Carregando no colo'],
 ['carregando_baixo','M16 Carregando a dois'],['empurrando','M17 Empurrando'],['girando','M18 Girando válvula'],['batendo','M19 Batendo/martelando'],
 ['comendo','M20 Comendo'],['bebendo_caneca','M21 Bebendo da caneca'],['arremessando','M22 Arremessando'],['binoculo','M23 Binóculo/luneta'],
 ['pendurado','M24 Pendurado'],['arrastando','M25 Arrastando'],['atingido','M26 Levando um golpe'],['correndo','M27 Correndo'],['digitando','M28 Digitando'],['pintando','M30 Pintando com pincel']].forEach(p=>{if(!POSES.some(q=>q[0]===p[0]))POSES.push(p)});

/* ---------------- desenho dos objetos (coordenadas já no molde novo) ---------------- */
const MA=(x,y)=>mA([x,y],1);
function cabo(g,x,y,a,ini,fim,w,cor){const c=Math.cos(a),s=Math.sin(a);g.lineCap='round';
 g.strokeStyle=OL;g.lineWidth=w+9;g.beginPath();g.moveTo(x-c*ini,y-s*ini);g.lineTo(x+c*fim,y+s*fim);g.stroke();
 g.strokeStyle=cor;g.lineWidth=w;g.beginPath();g.moveTo(x-c*ini,y-s*ini);g.lineTo(x+c*fim,y+s*fim);g.stroke();
 return[x+c*fim,y+s*fim]}
function forma(g,pts,cor,lw=6){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fillStyle=cor;g.fill();g.strokeStyle=OL;g.lineWidth=lw;g.lineJoin='round';g.stroke()}
const TAM={machado:108,marreta:104,martelo:76,pa:128,picareta:104,chave_inglesa:70};
const PR={
 machado(g,p){const tp=cabo(g,p.x,p.y,p.ang,26,TAM.machado,11,'#9a6a3a');g.translate(tp[0],tp[1]);g.rotate(p.ang);
  forma(g,[[-16,-6],[12,-6],[22,34],[-24,38]],'#b7bfc8');g.strokeStyle='#eef2f5';g.lineWidth=4;g.beginPath();g.moveTo(-20,32);g.lineTo(18,29);g.stroke();
  forma(g,[[-9,-6],[9,-6],[7,-18],[-7,-18]],'#6f7680',5);return tp},
 marreta(g,p){const tp=cabo(g,p.x,p.y,p.ang,26,TAM.marreta,11,'#9a6a3a');g.translate(tp[0],tp[1]);g.rotate(p.ang);forma(g,[[-16,-28],[16,-28],[16,28],[-16,28]],'#4a4d55');return tp},
 picareta(g,p){const tp=cabo(g,p.x,p.y,p.ang,26,TAM.picareta,11,'#9a6a3a');g.translate(tp[0],tp[1]);g.rotate(p.ang);forma(g,[[-6,-44],[6,-8],[6,8],[-6,44],[4,8],[4,-8]],'#5a5f68');return tp},
 martelo(g,p){const tp=cabo(g,p.x,p.y,p.ang,14,TAM.martelo,9,'#a8743f');g.translate(tp[0],tp[1]);g.rotate(p.ang);forma(g,[[-9,-20],[9,-20],[9,14],[-9,14]],'#5b6069',5);forma(g,[[-6,14],[6,14],[2,26],[-2,26]],'#5b6069',4);return tp},
 chave_inglesa(g,p){const tp=cabo(g,p.x,p.y,p.ang,10,TAM.chave_inglesa,13,'#a9b2bc');g.translate(tp[0],tp[1]);g.rotate(p.ang);forma(g,[[-4,-18],[16,-18],[16,-6],[6,-6],[6,6],[16,6],[16,18],[-4,18]],'#a9b2bc',5);return tp},
 pa(g,p){const tp=cabo(g,p.x,p.y,p.ang,22,TAM.pa,10,'#9a6a3a');g.translate(tp[0],tp[1]);g.rotate(p.ang);
  forma(g,[[-4,-22],[44,-24],[70,0],[44,24],[-4,22]],'#98a2ad');g.strokeStyle='#d6dde4';g.lineWidth=4;g.beginPath();g.moveTo(6,-14);g.lineTo(40,-16);g.stroke();
  if(p.carga){forma(g,[[4,-20],[30,-34],[52,-22],[60,-6],[8,-8]],'#6b4a2e',5)}return[tp[0]+Math.cos(p.ang)*62,tp[1]+Math.sin(p.ang)*62]},
 caixa(g,p){const W=140,H=104;forma(g,[[p.x-W/2,p.y-H/2],[p.x+W/2,p.y-H/2],[p.x+W/2,p.y+H/2],[p.x-W/2,p.y+H/2]],'#c8955b');
  g.fillStyle='#a8743f';g.fillRect(p.x-W/2+3,p.y-H/2+3,W-6,10);g.fillStyle='#e6cf9c';g.fillRect(p.x-12,p.y-H/2+3,24,H-6);maos(g,p)},
 saco(g,p){g.save();g.translate(p.x,p.y);forma(g,[[-62,-30],[-40,-56],[0,-48],[42,-58],[64,-28],[58,40],[0,52],[-58,40]],'#d8c8a0');g.strokeStyle='#a89870';g.lineWidth=4;g.beginPath();g.moveTo(-30,-10);g.lineTo(-16,20);g.moveTo(20,-18);g.lineTo(30,14);g.stroke();g.restore();maos(g,p)},
 balde(g,p){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=5;g.beginPath();g.arc(0,30,34,Math.PI,0);g.stroke();
  forma(g,[[-38,30],[38,30],[30,96],[-30,96]],'#8f9aa6');g.fillStyle='#5aa9d6';g.fillRect(-34,34,68,8);g.restore()},
 caneca(g,p){g.save();g.translate(p.x,p.y);g.rotate(p.ang||0);forma(g,[[-22,-30],[22,-30],[20,30],[-20,30]],'#d9a441');
  g.strokeStyle=OL;g.lineWidth=12;g.beginPath();g.arc(26,0,14,-1.3,1.3);g.stroke();g.strokeStyle='#d9a441';g.lineWidth=5;g.stroke();
  forma(g,[[-24,-30],[-18,-44],[0,-38],[16,-46],[24,-30]],'#fffaf0',5);g.restore()},
 fruta(g,p){g.save();const R=30;
  if(p.mordida){g.beginPath();g.rect(0,0,CW,CH);g.arc(p.x-R*.9,p.y-R*.3,R*.55,0,7,true);g.clip('evenodd')}
  g.beginPath();g.arc(p.x,p.y,R,0,7);g.fillStyle='#8fbf4a';g.fill();g.strokeStyle=OL;g.lineWidth=6;g.stroke();
  g.fillStyle='#b9dc78';g.beginPath();g.arc(p.x+9,p.y-10,8,0,7);g.fill();g.restore();
  if(p.mordida){g.save();g.beginPath();g.arc(p.x,p.y,R,0,7);g.clip();g.beginPath();g.arc(p.x-R*.9,p.y-R*.3,R*.55,0,7);g.fillStyle='#f3f0d6';g.fill();g.strokeStyle=OL;g.lineWidth=5;g.stroke();g.restore()}
  g.strokeStyle=OL;g.lineWidth=5;g.beginPath();g.moveTo(p.x,p.y-R);g.lineTo(p.x+4,p.y-R-14);g.stroke()},
 bola(g,p){g.beginPath();g.arc(p.x,p.y,24,0,7);g.fillStyle=p.cor||'#2e2f33';g.fill();g.strokeStyle=OL;g.lineWidth=6;g.stroke();g.fillStyle='#7d8088';g.beginPath();g.arc(p.x-8,p.y-8,6,0,7);g.fill()},
 binoculo(g,p){[-22,22].forEach(d=>{forma(g,[[p.x+d-16,p.y-26],[p.x+d+16,p.y-26],[p.x+d+18,p.y+24],[p.x+d-18,p.y+24]],'#2e2f33');g.fillStyle='#6fa7c9';g.beginPath();g.arc(p.x+d,p.y+24,10,0,7);g.fill()});
  forma(g,[[p.x-8,p.y-8],[p.x+8,p.y-8],[p.x+8,p.y+8],[p.x-8,p.y+8]],'#2e2f33',4)},
 estrela(g,p){const k=p.k2||0,r=34+30*k;g.save();g.translate(p.x+20*k,p.y-16*k);g.rotate(k*.6);
  const pts=[];for(let i=0;i<16;i++){const a=i*Math.PI/8,rr=i%2?r*.45:r;pts.push([Math.cos(a)*rr,Math.sin(a)*rr])}forma(g,pts,'#fff3a8',5);g.restore()},
 pincel(g,p){const a=p.ang??-1.2,tp=cabo(g,p.x,p.y,a,14,48,10,'#b07a44');g.translate(tp[0],tp[1]);g.rotate(a);
  forma(g,[[0,-9],[10,-9],[10,9],[0,9]],'#9aa2aa',4);forma(g,[[10,-12],[34,-10],[40,0],[34,10],[10,12]],p.tinta||'#6a3a1a',5);return tp},
 nada(g,p){return[p.x,p.y]}};
function maos(g,p){(p.maos||[]).forEach(m=>{const q=MA(m[0],m[1]);g.fillStyle=OL;g.beginPath();g.arc(q[0],q[1],HAND,0,7);g.fill()})}
/* rastro do golpe: setor branco opaco entre o ângulo de antes e o de agora */
function rastro(g,p,len){const[a0,a1]=p.rastro;if(Math.abs(a1-a0)<.05)return;const r0=len*.45,r1=len+8;
 g.beginPath();g.arc(p.x,p.y,r1,a0,a1,a1<a0);g.arc(p.x,p.y,r0,a1,a0,a1>=a0);g.closePath();g.fillStyle='#ffffff';g.fill();g.strokeStyle=OL;g.lineWidth=3;g.stroke()}
/* impacto: estrela que abre e lascas que voam com gravidade */
function impacto(g,q,k,cor){if(k<0||k>1)return;
 if(k<.45){const r=18+40*k;const pts=[];for(let i=0;i<12;i++){const a=i*Math.PI/6+.3,rr=i%2?r*.42:r;pts.push([q[0]+Math.cos(a)*rr,q[1]+Math.sin(a)*rr])}forma(g,pts,'#fff6c8',4)}
 for(let i=0;i<6;i++){const a=-2.6+i*.55,v=70+18*(i%3);const x=q[0]+Math.cos(a)*v*k,y=q[1]+Math.sin(a)*v*k+70*k*k;
  g.save();g.translate(x,y);g.rotate(k*6+i);forma(g,[[-7,-4],[7,-4],[7,4],[-7,4]],cor||'#d9a86b',3);g.restore()}}
function terra(g,q,k){if(k<0||k>1)return;for(let i=0;i<5;i++){const a=-1.9+i*.32,v=90+20*(i%2);const x=q[0]+Math.cos(a)*v*k,y=q[1]+Math.sin(a)*v*k+120*k*k;
 g.beginPath();g.arc(x,y,9-i%3*2,0,7);g.fillStyle='#6b4a2e';g.fill();g.strokeStyle=OL;g.lineWidth=3;g.stroke()}}
const dpBase=drawProp;
drawProp=function(g,p,t){const f=PR[p.k];if(!f)return dpBase(g,p,t);
 if(p.rastro&&p.ang!==undefined)rastro(g,p,TAM[p.k]||100);
 g.save();const tip=f(g,p,t);g.restore();
 const q=p.pontaV?[p.x+30,p.y]:(tip||[p.x,p.y]);
 if(p.imp!==undefined)impacto(g,q,p.imp,p.lasca);
 if(p.terra!==undefined)terra(g,q,p.terra)};
})();
