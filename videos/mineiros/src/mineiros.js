/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Os 33 mineiros (biblioteca: CEN-112 mina, CEN-113 abrigo, CEN-114 deserto, CEN-119 corte da terra) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo, no padrão das referências 06–10:
   cenários cheios, chão que reflete, luz quente pontual, luz de persiana, contraluz. */
const CT={};
{
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const sombra=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
/* ---------- texturas ---------- */
const TXC={
 piso:cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=226+sr()*14;g.fillStyle=`rgb(${v},${v-4},${v-10})`;g.fillRect(x*s,y*s,s,s)}g.fillStyle='#b9b2a6';for(let i=0;i<=8;i++){g.fillRect(i*s-2,0,4,h);g.fillRect(0,i*s-2,w,4)}suja(g,w,h,.2)}),
 azulejo:cvs(512,512,(g,w,h)=>{const s=42.6;for(let y=0;y<12;y++)for(let x=0;x<12;x++){const v=sr()*14;g.fillStyle=`rgb(${38+v},${150+v},${158+v})`;g.fillRect(x*s,y*s,s,s);g.fillStyle='rgba(255,255,255,.18)';g.fillRect(x*s+4,y*s+4,s*.4,4)}g.fillStyle='#e8efe9';for(let i=0;i<=12;i++){g.fillRect(i*s-1.5,0,3,h);g.fillRect(0,i*s-1.5,w,3)}}),
 parede:cvs(512,512,(g,w,h)=>{g.fillStyle='#F3E6CF';g.fillRect(0,0,w,h);for(let i=0;i<4000;i++){g.fillStyle=`rgba(${sr()<.5?255:180},${sr()<.5?240:160},200,.06)`;g.fillRect(sr()*w,sr()*h,2,2)}}),
 asfalto:cvs(512,512,(g,w,h)=>{g.fillStyle='#4a4d55';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=50+sr()*60;g.fillStyle=`rgba(${v},${v},${v+6},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}suja(g,w,h,.5)}),
 calcada:cvs(512,512,(g,w,h)=>{g.fillStyle='#d9d2c4';g.fillRect(0,0,w,h);const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=200+sr()*30;g.fillStyle=`rgb(${v},${v-6},${v-16})`;g.fillRect(x*s+2,y*s+2,s-4,s-4)}suja(g,w,h,.3)}),
 madeira:cvs(512,512,(g,w,h)=>{for(let y=0;y<8;y++){const v=sr()*20;g.fillStyle=`rgb(${150+v},${96+v},${58+v})`;g.fillRect(0,y*64,w,64);g.strokeStyle='rgba(60,30,10,.25)';for(let k=0;k<6;k++){g.beginPath();g.moveTo(0,y*64+8+k*9);g.bezierCurveTo(w*.3,y*64+4+k*9,w*.6,y*64+14+k*9,w,y*64+8+k*9);g.stroke()}g.fillStyle='#5a3a22';g.fillRect(0,y*64,w,3);g.fillRect((y*173)%w,y*64,3,64)}}),
 tapete:cvs(512,512,(g,w,h)=>{g.fillStyle='#C8442C';g.fillRect(0,0,w,h);g.strokeStyle='#F2C230';g.lineWidth=18;g.strokeRect(30,30,w-60,h-60);g.strokeStyle='#2F5E9E';g.lineWidth=10;g.strokeRect(70,70,w-140,h-140);g.fillStyle='#F2C230';for(let i=0;i<5;i++){g.beginPath();g.arc(w/2,h/2,40+i*30,0,7);g.globalAlpha=.25;g.fill()}g.globalAlpha=1}),
 pata:cvs(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='rgba(60,40,30,.75)';g.beginPath();g.ellipse(64,80,26,22,0,0,7);g.fill();[[34,44],[54,30],[76,30],[96,44]].forEach(([x,y])=>{g.beginPath();g.ellipse(x,y,10,13,0,0,7);g.fill()})})};
/* ---------- placas (placas de texto 3D com pop V11) ---------- */
const placa=(txt,w,h,o)=>{const p=textPlane(txt,w,h,Object.assign({W:1024,cast:false,fs:Math.min(260,Math.round(1300/Math.max(4,txt.length)))},o));p.visible=false;return p};
const pop=(m,t,t0=.15,d=.4)=>{if(m.userData.s0==null)m.userData.s0=m.scale.x>.01?m.scale.x:1;m.visible=t>=t0;m.scale.setScalar(m.userData.s0*Math.max(.001,CV.V11.f(cl01((t-t0)/d))))};
CT.todas=[];const reg=p=>{CT.todas.push(p);return p};

/* ---------- texturas novas ---------- */
const sala3=(gp,W,D,H,pM,o={})=>{const fl=plane(W,D,o.piso||bump(std({map:rep(TXC.madeira,3,3),roughness:.35}),.02),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#e8e0d4',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});return fl};
/* parede do fundo com vão de janela (x0..x1, y0..y1) */
const paredeJanela=(gp,W,H,z,pM,x0,x1,y0,y1)=>{const P=(w,h,x,y)=>{const m=plane(w,h,pM,gp);m.position.set(x,y,z)};
 P(x0+W/2,H,(-W/2+x0)/2,H/2);P(W/2-x1,H,(x1+W/2)/2,H/2);P(x1-x0,y0,(x0+x1)/2,y0/2);P(x1-x0,H-y1,(x0+x1)/2,(y1+H)/2);
 const fM=std({color:'#f4f1ea',roughness:.5});box(x1-x0+.16,.1,.18,fM,(x0+x1)/2,y0,z,gp);box(x1-x0+.16,.1,.14,fM,(x0+x1)/2,y1,z,gp);[x0,(x0+x1)/2,x1].forEach(x=>box(.08,y1-y0,.12,fM,x,(y0+y1)/2,z,gp));box(x1-x0,.06,.1,fM,(x0+x1)/2,(y0+y1)/2,z,gp)};
/* prédios 3D lá fora: janelas acesas (noite) ou fachada clara (dia) */

/* ================= Cenários do roteiro 32 "Os 33 mineiros": CEN-112 mina, CEN-113 abrigo, CEN-114 deserto, CEN-119 corte da terra ================= */
TXC.rocha=cvs(512,512,(g,w,h)=>{g.fillStyle='#6a5a4c';g.fillRect(0,0,w,h);for(let i=0;i<500;i++){const v=sr()*50;g.fillStyle=`rgba(${80+v},${66+v},${54+v*.8},.6)`;g.beginPath();g.ellipse(sr()*w,sr()*h,8+sr()*30,6+sr()*20,sr()*3,0,7);g.fill()}
 g.strokeStyle='rgba(30,20,14,.5)';g.lineWidth=3;for(let i=0;i<14;i++){g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=(sr()-.5)*80;y+=sr()*50;g.lineTo(x,y)}g.stroke()}suja(g,w,h,.4)});
TXC.areia=cvs(512,512,(g,w,h)=>{g.fillStyle='#D9A86A';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*40;g.fillStyle=`rgba(${200+v},${150+v},${90+v},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}g.strokeStyle='rgba(160,110,60,.25)';g.lineWidth=4;for(let y=20;y<h;y+=40){g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,y+Math.sin(x/30+y)*6);g.stroke()}});
TXC.estratos=cvs(512,1024,(g,w,h)=>{const cs=['#E0B070','#C8894A','#A86A3A','#8A5A3A','#7a6a5a','#5E5048','#4A4040','#3A3236'];let y=0;cs.forEach((c,i)=>{const hh=h/cs.length;g.fillStyle=c;g.beginPath();g.moveTo(0,y);for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x/60+i)*10);g.lineTo(w,y+hh+12);g.lineTo(0,y+hh+12);g.fill();y+=hh});
 for(let i=0;i<700;i++){g.fillStyle=`rgba(0,0,0,${.05+sr()*.12})`;g.beginPath();g.ellipse(sr()*w,sr()*h,3+sr()*12,2+sr()*7,sr()*3,0,7);g.fill()}
 /* túnel em zigue-zague descendo (a rampa da mina) */
 g.strokeStyle='#241a16';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(360,0);[[110,150],[390,290],[120,430],[400,580],[130,720],[330,880]].forEach(([x,y])=>g.lineTo(x,y));g.stroke()});
const sombraM=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
function torre(gp,x,z,h,cor){const m=std({color:cor,metalness:.5,roughness:.45}),t=new T.Group();const P=[[-.8,-.8],[.8,-.8],[.8,.8],[-.8,.8]];
 P.forEach(([a,b])=>beam(v3(a,0,b),v3(a*.18,h,b*.18),.05,m,t));for(let k=1;k<6;k++){const y=k*h/6,s=1-y/h*.82;for(let i=0;i<4;i++){const [a,b]=P[i],[c,d]=P[(i+1)%4];beam(v3(a*s,y,b*s),v3(c*s,y,d*s),.03,m,t);if(k<5){const s2=1-(k+1)*h/6/h*.82;beam(v3(a*s,y,b*s),v3(c*s2,y+h/6,d*s2),.025,m,t)}}}
 const roda=new T.Mesh(new T.TorusGeometry(.42,.05,8,24),std({color:'#2a2a2e',metalness:.6}));roda.position.set(0,h+.1,0);t.add(roda);t.position.set(x,0,z);gp.add(sombraM(t));return t}
function capsula(){const c=new T.Group(),bm=std({color:'#F2F0EA',metalness:.4,roughness:.35});cyl(.32,.32,2.2,bm,0,1.25,0,c,20);
 [0,1].forEach(k=>cyl(.335,.335,.12,std({color:'#2F6FB0',metalness:.4}),0,.5+k*1.5,0,c,20));const tp=new T.Mesh(new T.ConeGeometry(.34,.3,20),bm);tp.position.y=2.5;c.add(tp);cyl(.02,.02,6,std({color:'#222'}),0,5.6,0,c,4);
 const porta=box(.36,1.2,.04,std({color:'#cfd6de',metalness:.5,roughness:.3}),0,1.25,.32,c);c.userData.porta=porta;return sombraM(c)}
/* ---------- CEN-119: corte da terra (explicação visual: superfície, rampa, abrigo a 700 m, sonda e cápsula) ---------- */
mkEnv('corte',gp=>{const W=9,H=16;const laje=box(W,H,1.2,std({map:TXC.estratos,roughness:.9}),0,-H/2,-.6,gp);laje.material.map.wrapS=laje.material.map.wrapT=T.ClampToEdgeWrapping;
 [-1,1].forEach(k=>{const l=box(.4,H,1.3,std({map:rep(TXC.rocha,1,6),roughness:.95}),k*(W/2+.2),-H/2,-.6,gp)});
 const sup=plane(40,30,std({map:rep(TXC.areia,8,6),roughness:.9}),gp);sup.rotation.x=-PI/2;sup.position.set(0,0,-15);
 for(let i=0;i<7;i++){const m=new T.Mesh(new T.ConeGeometry(4+sr()*4,3+sr()*4,6),std({color:['#B07A4A','#9A6A40','#C8905A'][i%3],roughness:.9,flatShading:true}));m.position.set(-18+i*6,1.5,-24-sr()*6);gp.add(m)}
 torre(gp,1.2,-1.8,3,'#E0A020');[-2.6,-1.6].forEach((x,i)=>{const t=new T.Mesh(new T.ConeGeometry(.6,.8,4),std({color:['#E0303A','#2F8FD0'][i]}));t.position.set(x,.4,-2.4);t.rotation.y=PI/4;gp.add(t)});
 /* abrigo lá no fundo: buraco iluminado com 33 luzinhas */
 const ab=box(2.4,1.1,.2,std({color:'#1a120e',roughness:1}),.2,-13.3,.02,gp);const al=new T.PointLight('#FFC870',1.4,5,2);al.position.set(.2,-13.2,1.2);gp.add(al);
 CT.luzes=[];for(let i=0;i<33;i++){const s=glowSpr('#FFF0B0',.14,1);s.position.set(-.85+(i%11)*.2,-13.65+Math.floor(i/11)*.28,.15);gp.add(s);CT.luzes.push(s)}
 /* poço da sonda (linha escura) e a sonda com o bilhete */
 box(.08,13.0,.05,std({color:'#151010'}),1.2,-6.6,.03,gp);
 CT.sonda=new T.Group();cyl(.05,.05,2.0,std({color:'#8a8f98',metalness:.8,roughness:.3}),0,1.0,0,CT.sonda,8);const ponta=new T.Mesh(new T.ConeGeometry(.08,.2,8),std({color:'#caa65a',metalness:.9}));ponta.rotation.x=PI;ponta.position.y=-.1;CT.sonda.add(ponta);
 CT.papel=new T.Mesh(new T.PlaneGeometry(.2,.14),new T.MeshBasicMaterial({color:'#f4efe2',side:T.DoubleSide}));CT.papel.position.set(.12,.12,.06);CT.papel.rotation.z=.2;CT.sonda.add(CT.papel);CT.sonda.position.set(1.2,-12.6,.12);gp.add(CT.sonda);
 /* poço do resgate e a cápsula */
 box(.5,13.0,.05,std({color:'#151010'}),-.6,-6.6,.03,gp);CT.capC=capsula();CT.capC.scale.setScalar(.45);CT.capC.position.set(-.6,-12.8,.2);gp.add(CT.capC);
 const hemi=new T.HemisphereLight('#fff0dc','#5a4030',.9);gp.add(hemi);const lu=dirL(gp,'#fff0d8',1.6,v3(6,10,10),v3(0,-6,0),12,2048);
 return{nome:'Corte da terra',ceu:true,bg:'#8FC6F5',hemi,sol:lu,expo:.72,realce:{dofB:.3,refl:.04}}});

/* ---------- CEN-112: túnel da mina ---------- */
mkEnv('mina',gp=>{const rm=bump(std({map:rep(TXC.rocha,3,1),roughness:.95}),.08);const L=24;
 const ch=plane(4,L,bump(std({map:rep(TXC.rocha,2,8),roughness:.9,color:'#8a7a6a'}),.05),gp);ch.rotation.x=-PI/2;ch.position.z=-L/2+3;
 [[-2,PI/2],[2,-PI/2]].forEach(([x,r])=>{const w=plane(L,3.2,rm,gp);w.rotation.y=r;w.position.set(x,1.6,-L/2+3)});const tt=plane(4,L,rm,gp);tt.rotation.x=PI/2;tt.position.set(0,3.2,-L/2+3);
 const mad=std({map:rep(TXC.madeira,1,2),color:'#8a5a32',roughness:.7});for(let z=1.5;z>-L+3;z-=2){box(.2,3.1,.2,mad,-1.8,1.55,z,gp);box(.2,3.1,.2,mad,1.8,1.55,z,gp);box(3.8,.22,.24,mad,0,3.0,z,gp)}
 for(let z=2;z>-L+3;z-=.6)box(1.4,.06,.18,mad,0,.03,z,gp);[-.5,.5].forEach(x=>box(.06,.08,L,std({color:'#6a6a70',metalness:.8,roughness:.35}),x,.08,-L/2+3,gp));
 for(let z=.5;z>-L+3;z-=4){const b=glowSpr('#FFC870',.5,.9);b.position.set(0,2.75,z);gp.add(b);const l=new T.PointLight('#FFB860',1.0,5,2);l.position.set(0,2.6,z);gp.add(l);cyl(.04,.04,.12,emis('#FFD27A',2),0,2.8,z,gp,8)}
 const car=new T.Group();box(1.0,.6,1.4,std({color:'#7a3a22',metalness:.4,roughness:.5}),0,.55,0,car);[[-.42,.5],[.42,.5],[-.42,-.5],[.42,-.5]].forEach(([x,z])=>{const r=cyl(.16,.16,.08,std({color:'#222'}),x,.2,z,car,12);r.rotation.z=PI/2});car.position.set(0,0,-4.5);gp.add(sombraM(car));
 CT.entulho=new T.Group();for(let i=0;i<26;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.3+sr()*.4,0),std({color:'#5a4a3e',roughness:1,flatShading:true}));r.position.set((sr()-.5)*3.6,sr()*2.6,(sr()-.5)*1.2);r.rotation.set(sr()*3,sr()*3,0);CT.entulho.add(r)}CT.entulho.position.set(0,0,-7);gp.add(sombraM(CT.entulho));
 CT.pedras=[];for(let i=0;i<20;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.08+sr()*.16,0),std({color:'#6a5a4c',flatShading:true}));r.visible=false;gp.add(r);CT.pedras.push({m:r,x:(sr()-.5)*3,z:-1-sr()*5,d:sr()*.8})}
 CT.poeira=[];for(let i=0;i<10;i++){const p=glowSpr('#b8a890',2.5,.0);p.material.blending=T.NormalBlending;p.position.set((sr()-.5)*3,1+sr()*1.5,-1.5-sr()*5);gp.add(p);CT.poeira.push(p)}
 const hemi=new T.HemisphereLight('#ffd8a8','#2a1e18',.5);gp.add(hemi);const lu=dirL(gp,'#ffd8a8',.5,v3(2,8,6),v3(0,0,-4),8,2048);
 return{nome:'Túnel da mina',bg:'#0a0806',hemi,sol:lu,expo:.85,realce:{dofB:.5,refl:.05}}});

/* ---------- CEN-113: abrigo a 700 m ---------- */
mkEnv('abrigo',gp=>{const rm=bump(std({map:rep(TXC.rocha,2,1),roughness:.95}),.08);const W=6,D=6,H=2.8;
 const fl=plane(W,D,bump(std({map:rep(TXC.rocha,2,2),color:'#7a6a5a',roughness:.95}),.05),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;const te=plane(W,D,rm,gp);te.rotation.x=PI/2;te.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,rm,gp);w.rotation.y=r;w.position.set(x,H/2,-D/2+2)});const fu=plane(W,H,rm,gp);fu.position.set(0,H/2,-4);
 const cx=std({map:rep(TXC.madeira,1,1),color:'#a8784a',roughness:.7});[[-2.3,-3.5],[-2.3,-2.8],[-1.7,-3.5],[2.3,-3.4]].forEach(([x,z],i)=>box(.6,.5,.6,cx,x,.25+(i==1?0:0),z,gp));box(.6,.5,.6,cx,-2.3,.75,-3.5,gp);
 [[1.6,-3.6],[2.4,-2.6]].forEach(([x,z])=>cyl(.3,.3,.9,std({color:'#2F6FB0',roughness:.5}),x,.45,z,gp,16));
 [[-1.2,-1.0],[0.3,-3.2],[1.4,-1.6]].forEach(([x,z],i)=>{const m=plane(.9,1.8,std({color:['#2F8FD0','#3EAA6E','#E0A830'][i],roughness:.8}),gp);m.rotation.x=-PI/2;m.rotation.z=.2*i;m.position.set(x,.02,z)});
 /* caixa de comida pequena, latinha de atum com a colher, copinho de leite e biscoito */
 box(.9,.55,.6,cx,-.4,.275,-1.3,gp);box(.5,.3,.35,std({color:'#C8302C',roughness:.6}),-.6,.7,-1.4,gp);
 CT.atum=new T.Group();cyl(.11,.11,.07,std({color:'#c9ced6',metalness:.85,roughness:.25}),0,.035,0,CT.atum,24);cyl(.112,.112,.035,std({color:'#2F6FB0'}),0,.035,0,CT.atum,24);const t=cyl(.095,.095,.005,std({color:'#E8A87A',roughness:.6}),0,.071,0,CT.atum,24);
 const col=new T.Group();box(.03,.01,.2,std({color:'#d8dde4',metalness:.9,roughness:.2}),0,0,0,col);const cc=new T.Mesh(new T.SphereGeometry(.04,10,6),std({color:'#d8dde4',metalness:.9}));cc.scale.y=.3;cc.position.z=.12;col.add(cc);col.position.set(.16,.09,.05);col.rotation.set(-.4,.6,0);CT.atum.add(col);CT.atum.position.set(-.15,.555,-1.15);gp.add(sombraM(CT.atum));
 CT.leite=new T.Group();cyl(.05,.04,.1,std({color:'#F2F0EA',roughness:.4}),0,.05,0,CT.leite,16);cyl(.045,.045,.005,std({color:'#ffffff'}),0,.09,0,CT.leite,16);cyl(.06,.06,.015,std({color:'#D8A050',roughness:.8}),.16,.008,.02,CT.leite,16);CT.leite.position.set(-.65,.555,-1.15);gp.add(sombraM(CT.leite));
 const lt=new T.Group();cyl(.08,.1,.25,std({color:'#3a3a40',metalness:.6}),0,.125,0,lt,12);const gl=glowSpr('#FFD27A',.6,.9);gl.position.y=.2;lt.add(gl);lt.position.set(2.3,.5,-3.4);gp.add(lt);const ll=new T.PointLight('#FFB860',1.4,6,2);ll.position.set(2.2,1.0,-3.0);gp.add(ll);
 /* a broca que fura o teto */
 CT.broca=new T.Group();cyl(.09,.09,2.4,std({color:'#8a8f98',metalness:.8,roughness:.3}),0,1.2,0,CT.broca,10);const pb=new T.Mesh(new T.ConeGeometry(.16,.35,10),std({color:'#caa65a',metalness:.9,roughness:.25}));pb.rotation.x=PI;pb.position.y=-.17;CT.broca.add(pb);
 CT.broca.position.set(.9,H+.4,-2.2);gp.add(CT.broca);CT.bil=new T.Mesh(new T.PlaneGeometry(.22,.16),new T.MeshBasicMaterial({color:'#f4efe2',side:T.DoubleSide}));CT.bil.visible=false;gp.add(CT.bil);
 CT.faisca=[];for(let i=0;i<16;i++){const s=glowSpr('#FFC870',.12,1);s.visible=false;gp.add(s);CT.faisca.push({s,vx:(sr()-.5)*2,vy:sr()*1.5,vz:(sr()-.5)*2})}
 CT.cai=[];for(let i=0;i<10;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.05+sr()*.07,0),std({color:'#6a5a4c',flatShading:true}));r.visible=false;gp.add(r);CT.cai.push({m:r,x:.9+(sr()-.5)*.6,z:-2.2+(sr()-.5)*.6,d:sr()*.3})}
 const hemi=new T.HemisphereLight('#ffd8a8','#1a1210',.4);gp.add(hemi);const lu=dirL(gp,'#ffd0a0',.5,v3(-2,6,4),v3(0,0,-2),6,2048);
 return{nome:'Abrigo a 700 metros',bg:'#0a0806',hemi,sol:lu,expo:.95,realce:{dofB:.5,refl:.04}}});

/* ---------- CEN-114: deserto do Atacama com a sonda / o resgate (dia e noite) ---------- */
const deserto=noite=>gp=>{const ch=plane(80,60,bump(std({map:rep(TXC.areia,14,10),roughness:.95}),.04),gp);ch.rotation.x=-PI/2;ch.position.z=-20;
 for(let i=0;i<10;i++){const m=new T.Mesh(new T.ConeGeometry(6+sr()*7,4+sr()*6,7),std({color:['#B07A4A','#9A6A40','#C8905A','#8a5a3a'][i%4],roughness:.95,flatShading:true}));m.position.set(-36+i*8,2,-34-sr()*10);gp.add(m)}
 /* torre de resgate sobre o buraco, cápsula, guincho e cerca */
 torre(gp,0,-3.2,5.5,'#E0A020');cyl(.55,.55,.12,std({color:'#3a3a40',metalness:.6}),0,.06,-3.2,gp,20);
 const cp=capsula();cp.position.set(0,0,-3.2);gp.add(cp);CT[noite?'capN':'capD']=cp;
 box(1.6,1.0,1.0,std({color:'#E0A020',metalness:.4,roughness:.5}),2.6,.5,-4.0,gp);cyl(.3,.3,1.0,std({color:'#2a2a2e',metalness:.6}),2.6,1.2,-4.0,gp,16).rotation.z=PI/2;
 for(let x=-4;x<=4;x+=.8){if(Math.abs(x)<1.6)continue;cyl(.03,.03,1.0,std({color:'#cfd6de',metalness:.6}),x,.5,-1.0,gp,6)}[-1,1].forEach(k=>box(2.6,.04,.04,std({color:'#cfd6de',metalness:.6}),k*2.9,.95,-1.0,gp));
 /* barracas, bandeiras coloridas genéricas, caminhão */
 [[-5,-6,'#E0303A'],[-3.4,-7.5,'#2F8FD0'],[4.2,-6.5,'#3EAA6E'],[5.6,-8,'#F2C230'],[-6.5,-9,'#F2F0EA']].forEach(([x,z,c])=>{const t=new T.Mesh(new T.ConeGeometry(1.1,1.4,4),std({color:c,roughness:.8}));t.position.set(x,.7,z);t.rotation.y=PI/4;gp.add(sombraM(t))});
 const fl=['#E0303A','#F2F0EA','#2F6FB0','#F2C230','#3EAA6E'];CT[noite?'bandN':'bandD']=[];for(let i=0;i<9;i++){const x=-6+i*1.5;if(Math.abs(x)<1.5)continue;cyl(.025,.025,2.2,std({color:'#ddd'}),x,1.1,-5.2,gp,6);const b=new T.Mesh(new T.PlaneGeometry(.6,.38),std({color:fl[i%5],side:T.DoubleSide,roughness:.7}));b.geometry.translate(.3,0,0);b.position.set(x,2.0,-5.2);gp.add(b);CT[noite?'bandN':'bandD'].push(b)}
 const cam2=new T.Group();box(2.2,1.2,1.4,std({color:'#E8E2D4',roughness:.6}),0,.9,0,cam2);box(1,1,1.4,std({color:'#2F6FB0',roughness:.5}),1.6,.8,0,cam2);[[-.7,.7],[.7,.7],[1.6,.7],[-.7,-.7],[.7,-.7],[1.6,-.7]].forEach(([x,z])=>{const r=cyl(.25,.25,.15,std({color:'#222'}),x,.25,z,cam2,12);r.rotation.x=PI/2});cam2.position.set(-4.5,0,-3.5);cam2.rotation.y=.4;gp.add(sombraM(cam2));
 CT[noite?'confN':'confD']=[];for(let i=0;i<50;i++){const m=new T.Mesh(new T.PlaneGeometry(.06,.09),new T.MeshBasicMaterial({color:fl[i%5],side:T.DoubleSide}));m.visible=false;gp.add(m);CT[noite?'confN':'confD'].push({m,x:(sr()-.5)*6,z:-1-sr()*3,d:sr()*1.5,r:sr()*6})}
 if(noite){[[-3,-2.4],[3.2,-2.2]].forEach(([x,z])=>{cyl(.05,.05,3.5,std({color:'#333'}),x,1.75,z,gp,6);const h=box(.6,.4,.2,emis('#fff6e0',2.5),x,3.5,z,gp);const sp=new T.SpotLight('#fff0d8',1.1,14,.5,.6,1.4);sp.position.set(x,3.5,z+.2);sp.target.position.set(0,0,-3.2);gp.add(sp,sp.target);const g2=glowSpr('#fff6e0',.8,.7);g2.position.set(x,3.5,z+.15);gp.add(g2)});
  [[-4,-4.5],[3.5,-5],[-1.8,-7]].forEach(([x,z])=>{const f=glowSpr('#FF9A3A',.9,1);f.position.set(x,.35,z);gp.add(f);const l=new T.PointLight('#FF9A3A',1.6,5,2);l.position.set(x,.6,z);gp.add(l);[0,1,2].forEach(k=>{const lg=box(.5,.06,.06,std({color:'#5a3a22'}),x,.05,z,gp);lg.rotation.y=k*1.05})});
  for(let i=0;i<40;i++){const v=glowSpr('#FFE2A0',.12,1);v.position.set(-8+sr()*16,.15,-4-sr()*6);gp.add(v)}
  const hemi=new T.HemisphereLight('#3a4a8a','#1a1418',.5);gp.add(hemi);const lu=dirL(gp,'#8fa6ff',.6,v3(-8,14,-6),v3(0,0,-3),10,2048);
  return{nome:'Atacama à noite',ceu:true,bg:'#0b0f22',hemi,sol:lu,expo:.58,realce:{dofB:.4,refl:.06}}}
 const hemi=new T.HemisphereLight('#fff0dc','#8a6a4a',.9);gp.add(hemi);const lu=dirL(gp,'#fff0d0',2.0,v3(8,12,9),v3(0,0,-3),12,2048);
 return{nome:'Atacama',ceu:true,bg:'#8FC6F5',hemi,sol:lu,expo:.68,realce:{dofB:.35,refl:.04}}};
mkEnv('deserto',deserto(false));mkEnv('desertoNoite',deserto(true));

/* ---------- efeitos (FX) ---------- */
let SH={};
const tRel=k=>SH[k]!=null?SH[k]:.4;
const esconde=()=>{CT.pedras.forEach(p=>p.m.visible=false);CT.poeira.forEach(p=>p.material.opacity=0);CT.entulho.visible=true;CT.entulho.scale.setScalar(1);
 CT.broca.position.y=3.2;CT.bil.visible=false;CT.faisca.forEach(f=>f.s.visible=false);CT.cai.forEach(c=>c.m.visible=false);CT.sonda.position.y=-12.6;CT.papel.visible=false;CT.capC.position.y=-12.8;
 [CT.confD,CT.confN].forEach(L=>L.forEach(c=>c.m.visible=false));[CT.capD,CT.capN].forEach(c=>{c.position.y=0;c.userData.porta.position.x=0;c.visible=true});CT.luzes.forEach(s=>s.visible=true)};
const conf=(L,t,t0=0)=>L.forEach(c=>{const k=t-c.d-t0;c.m.visible=k>0;c.m.position.set(c.x+Math.sin(k*2+c.r)*.15,4.2-((k*1.0)%4.2),c.z);c.m.rotation.set(k*3+c.r,k*2,c.r)});
Object.assign(FX,{
 limpa:{s(){esconde()}},
 luzes:{s(){esconde()},u(t){CT.luzes.forEach((s,i)=>s.scale.setScalar(.12+.04*Math.sin(t*4+i)))}},
 desaba:{s(){esconde();CT.entulho.visible=false},u(t){const t0=tRel('desT'),k=t-t0;CT.entulho.visible=k>.3;CT.entulho.scale.setScalar(Math.max(.001,CV.V08.f(cl01((k-.3)/.5))));
  CT.pedras.forEach(p=>{const kk=k-p.d;p.m.visible=kk>0&&kk<1.4;p.m.position.set(p.x,Math.max(.1,3.0-4.9*kk*kk),p.z);p.m.rotation.x=kk*5});
  CT.poeira.forEach((p,i)=>{p.material.opacity=k>0?Math.min(.55,k*.8)*(1-cl01((k-2.5)/2)):0;p.scale.setScalar(2.5+k*.6)})}},
 poeira:{s(){esconde()},u(t){CT.poeira.forEach(p=>{p.material.opacity=.25;p.position.y+=Math.sin(t+p.position.x)*.001})}},
 broca:{s(){esconde()},u(t){const k=t-tRel('brocaT');CT.broca.position.y=3.2-Math.max(0,CV.V08.f(cl01(k/.4)))*1.6+(k>0&&k<.4?Math.sin(t*90)*.01:0);CT.broca.rotation.y=t*14;
  CT.faisca.forEach(f=>{const kk=k-.3;f.s.visible=kk>0&&kk<.8;f.s.position.set(.9+f.vx*kk,2.75+f.vy*kk-3*kk*kk,-2.2+f.vz*kk)});CT.cai.forEach(c=>{const kk=k-.3-c.d;c.m.visible=kk>0&&kk<1;c.m.position.set(c.x,Math.max(.05,2.75-4.9*kk*kk),c.z)})}},
 bilheteSobe:{s(){esconde();CT.papel.visible=true},u(t){const k=CV.V05.f(cl01(t/Math.max(.5,SH.dur-.2)));CT.sonda.position.y=-12.6+k*12.3;CT.papel.rotation.z=.2+Math.sin(t*6)*.15}},
 bilhete:{s(){esconde()},u(t){const c=CB('eng');if(!c)return;CT.bil.visible=false;const m=CT.bilD;if(m){m.visible=true;m.position.set(c.x+.22,1.25+.05*Math.sin(t*3),c.z+.15)}}},
 festa:{s(){esconde()},u(t){conf(SH.env==='desertoNoite'?CT.confN:CT.confD,t);(SH.env==='desertoNoite'?CT.bandN:CT.bandD).forEach((b,i)=>b.rotation.y=.4*Math.sin(t*4+i))}},
 capsulaCorte:{s(){esconde()},u(t){const per=.9,k=(t%per)/per;CT.capC.position.y=-12.8+12.3*(k<.5?CV.V05.f(k*2):1-CV.V05.f((k-.5)*2));const n=Math.min(33,Math.floor(t/per*4));CT.luzes.forEach((s,i)=>s.visible=i>=n)}},
 capsulaDesce:{s(){esconde()},u(t){CT.capN.position.y=-CV.V05.f(cl01(t/Math.max(.5,SH.dur)))*2.4}},
 sai:{s(){esconde()},u(t){const c=SH.env==='desertoNoite'?CT.capN:CT.capD,k=CV.V04.f(cl01((t-.1)/.5));c.userData.porta.position.x=k*.5;conf(SH.env==='desertoNoite'?CT.confN:CT.confD,t,.4)}},
 ceu:{s(){esconde()}}
});
/* papel do bilhete na mão da engenheira (dobrado, sem letra) */
CT.bilD=new T.Mesh(new T.PlaneGeometry(.26,.18),new T.MeshBasicMaterial({color:'#f4efe2',side:T.DoubleSide}));CT.bilD.visible=false;ENVS.deserto.gp.add(CT.bilD);
const _esc=esconde;
window.onShot=s=>{SH=s;CT.bilD.visible=false};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
