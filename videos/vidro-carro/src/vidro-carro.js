/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: As bolinhas pretas no vidro do carro (biblioteca: CEN-124 carro na rua, CEN-125 para-brisa em corte) =================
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

/* ================= Cenários do roteiro 35 "As bolinhas pretas no vidro do carro": CEN-124 carro na rua, CEN-125 para-brisa em corte ================= */
const sombraV=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.asfalto=cvs(512,512,(g,w,h)=>{g.fillStyle='#4a4c52';g.fillRect(0,0,w,h);for(let i=0;i<14000;i++){const v=sr()*60;g.fillStyle=`rgba(${60+v},${62+v},${68+v},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let i=0;i<12;i++){g.strokeStyle='rgba(20,20,24,.35)';g.lineWidth=2;g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=(sr()-.5)*60;y+=(sr()-.5)*60;g.lineTo(x,y)}g.stroke()}});
TXC.calcada=cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=sr()*20;g.fillStyle=`rgb(${190+v},${184+v},${172+v})`;g.fillRect(x*s,y*s,s,s)}g.strokeStyle='#8a847a';g.lineWidth=3;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s,h);g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}suja(g,w,h,.25)});
TXC.casa=cvs(256,256,(g,w,h)=>{g.fillStyle='#F2D6A8';g.fillRect(0,0,w,h);for(let i=0;i<2500;i++){g.fillStyle=`rgba(180,130,80,${sr()*.12})`;g.fillRect(sr()*w,sr()*h,3,3)}[[30,60],[150,60]].forEach(([x,y])=>{g.fillStyle='#3a6a8a';g.fillRect(x,y,70,70);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x+6,y+6,20,58);g.strokeStyle='#ffffff';g.lineWidth=6;g.strokeRect(x,y,70,70);g.beginPath();g.moveTo(x+35,y);g.lineTo(x+35,y+70);g.stroke()});g.fillStyle='#8a4a2a';g.fillRect(100,160,56,96)});
/* faixa cerâmica do para-brisa: borda preta + bolinhas cada vez menores (tudo pintado, sem marca) */
const fritTex=(semBolas)=>cvs(1024,512,(g,w,h)=>{g.clearRect(0,0,w,h);const B=60;g.fillStyle='#111114';g.fillRect(0,0,w,B*.7);g.fillRect(0,h-B,w,B);g.fillRect(0,0,B,h);g.fillRect(w-B,0,B,h);
 if(semBolas)return;const rows=[[13,26],[10,26],[7,26],[4.5,26]];
 rows.forEach(([r,sp],k)=>{const off=B+14+k*24;for(let x=off;x<w-off;x+=sp){g.beginPath();g.arc(x+(k%2)*sp/2,h-off,r,0,7);g.fill()}for(let y=off;y<h-off;y+=sp){[off,w-off].forEach(xx=>{g.beginPath();g.arc(xx,y+(k%2)*sp/2,r,0,7);g.fill()})}})});
TXC.frit=fritTex(false);
TXC.vidroRef=cvs(512,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,w,h);gr.addColorStop(0,'rgba(200,230,255,.55)');gr.addColorStop(.5,'rgba(120,170,210,.35)');gr.addColorStop(1,'rgba(190,220,250,.5)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.moveTo(w*.15,0);g.lineTo(w*.32,0);g.lineTo(w*.12,h);g.lineTo(0,h);g.fill();g.fillStyle='rgba(255,255,255,.25)';g.beginPath();g.moveTo(w*.4,0);g.lineTo(w*.46,0);g.lineTo(w*.3,h);g.lineTo(w*.24,h);g.fill()});
/* ---------- carro compacto genérico (sem logo) ---------- */
function carro(cor){const c=new T.Group();const pint=std({color:cor,roughness:.25,metalness:.35}),preto=std({color:'#1c1c22',roughness:.6}),cromo=std({color:'#dfe4ea',metalness:.9,roughness:.2});
 const base=new T.Mesh(new T.BoxGeometry(1.9,.62,4.0,2,2,4),pint);base.position.y=.62;c.add(base);
 const cap=new T.Mesh(new T.BoxGeometry(1.62,.62,2.0),pint);cap.position.set(0,1.22,-.25);c.add(cap);
 const capo=box(1.86,.06,1.1,pint,0,.95,1.35,c);capo.rotation.x=.08;
 /* para-brisa inclinado com a faixa preta e as bolinhas */
 const ws=new T.Group();const vidro=plane(1.6,.95,std({map:TXC.vidroRef,transparent:true,roughness:.05,metalness:.3,side:T.DoubleSide}),ws);const fr=plane(1.6,.95,new T.MeshBasicMaterial({map:TXC.frit,transparent:true,side:T.DoubleSide}),ws);fr.position.z=.004;
 ws.position.set(0,1.22,.98);ws.rotation.x=-.85;c.add(ws);c.userData.ws=ws;
 [-1,1].forEach(k=>{const jl=plane(1.5,.5,std({map:TXC.vidroRef,transparent:true,side:T.DoubleSide}),c);jl.rotation.y=k*PI/2;jl.position.set(k*.815,1.25,-.3);
  const jt=plane(1.4,.48,std({map:TXC.vidroRef,transparent:true,side:T.DoubleSide}),c);jt.position.set(0,1.25,-1.26);jt.rotation.y=PI});
 [[-.86,1.25],[.86,1.25],[-.86,-1.3],[.86,-1.3]].forEach(([x,z])=>{const r=new T.Group();const pn=cyl(.36,.36,.26,preto,0,0,0,r,20);pn.rotation.z=PI/2;const ar=cyl(.2,.2,.27,cromo,0,0,0,r,16);ar.rotation.z=PI/2;r.position.set(x,.36,z);c.add(r);(c.userData.rodas=c.userData.rodas||[]).push(r)});
 [-.62,.62].forEach(x=>{const f=cyl(.14,.14,.05,emis('#fff6d8',1.2),x,.72,2.01,c,16);f.rotation.x=PI/2;const g2=glowSpr('#fff2c8',.5,.5);g2.position.set(x,.72,2.08);c.add(g2);const t=box(.3,.12,.04,emis('#ff3030',.8),x,.75,-2.01,c)});
 box(1.0,.16,.05,preto,0,.5,2.01,c);box(1.95,.14,.12,preto,0,.36,2.0,c);box(1.95,.14,.12,preto,0,.36,-2.0,c);
 [-1,1].forEach(k=>{box(.05,.06,.18,cromo,k*.96,.82,.2,c);box(.12,.08,.16,pint,k*1.0,1.05,.65,c)});
 return sombraV(c)}
function rua(gp){const ch=plane(40,40,bump(std({map:rep(TXC.asfalto,10,10),roughness:.6}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-8;
 [-2.6,2.6].forEach(x=>{const f=plane(.12,40,std({color:'#f4f0e6',roughness:.6}),gp);f.rotation.x=-PI/2;f.position.set(x,.005,-8)});for(let z=6;z>-26;z-=2){const f=plane(.12,1.0,std({color:'#F2C230',roughness:.6}),gp);f.rotation.x=-PI/2;f.position.set(0,.005,z)}
 [-1,1].forEach(k=>{box(.25,.18,40,std({color:'#c8c2b6',roughness:.7}),k*4.1,.09,-8,gp);const c=plane(4,40,std({map:rep(TXC.calcada,4,30),roughness:.8}),gp);c.rotation.x=-PI/2;c.position.set(k*6.2,.18,-8);
  for(let z=4;z>-26;z-=5){const h=2.8+sr()*1.5;box(4,h,4.4,std({map:rep(TXC.casa,1,1),roughness:.8}),k*10.4,h/2,z,gp);const tel=new T.Mesh(new T.ConeGeometry(3.2,1.4,4),std({color:'#C8602C',roughness:.7}));tel.rotation.y=PI/4;tel.position.set(k*10.4,h+.7,z);gp.add(tel)}
  for(let z=2;z>-24;z-=4.5){cyl(.08,.1,1.4,std({color:'#6a4a2a'}),k*5.0,.9,z,gp,8);for(let i=0;i<3;i++){const f=new T.Mesh(new T.SphereGeometry(.7-i*.12,12,8),std({color:['#4E9A3E','#5EAA4A','#3E8A34'][i],roughness:.9,flatShading:true}));f.position.set(k*5.0+(sr()-.5)*.4,1.9+i*.35,z+(sr()-.5)*.4);gp.add(sombraV(f))}}
  for(let z=-1;z>-24;z-=7){cyl(.05,.05,3.2,std({color:'#3a3f4a',metalness:.6}),k*4.6,1.6,z,gp,8);box(.8,.08,.12,std({color:'#3a3f4a'}),k*4.3,3.2,z,gp)}});
 [[3.2,-6,'#E0303A'],[-3.2,-11,'#3EAA6E']].forEach(([x,z,cr])=>{const o=carro(cr);o.position.set(x,0,z);o.scale.setScalar(.95);gp.add(o)})}

/* ---------- CEN-124: carro na rua (sol forte) ---------- */
mkEnv('ruaC',gp=>{rua(gp);CT.car=carro('#2F6FB0');CT.car.position.set(-1.3,0,-1.5);gp.add(CT.car);
 CT.solS=glowSpr('#fff6d0',4,1);CT.solS.position.set(-8,14,-20);gp.add(CT.solS);
 const hemi=new T.HemisphereLight('#e8f2ff','#6a6050',.85);gp.add(hemi);const lu=dirL(gp,'#fff2dc',2.0,v3(-6,10,4),v3(0,0,-3),14,2048);
 return{nome:'Carro na rua',ceu:'dia',bg:'#8FC6F5',hemi,sol:lu,expo:.64,realce:{dofB:.25,refl:.2,bloom:.4,lim:.82}}});

/* ---------- CEN-125: para-brisa em corte (painel grande de vidro) ---------- */
TXC.calorDuro=cvs(512,256,(g,w,h)=>{g.fillStyle='rgba(60,140,255,.55)';g.fillRect(0,0,w,h);g.fillStyle='rgba(255,40,20,.85)';const B=30;g.fillRect(0,h-B,w,B);g.fillRect(0,0,w,B*.7);g.fillRect(0,0,B,h);g.fillRect(w-B,0,B,h)});
TXC.calorMacio=cvs(512,256,(g,w,h)=>{g.fillStyle='rgba(60,140,255,.55)';g.fillRect(0,0,w,h);const B=30,L=60;const lg=(x0,y0,x1,y1)=>{const gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,'rgba(255,40,20,.85)');gr.addColorStop(.35,'rgba(255,120,30,.7)');gr.addColorStop(.7,'rgba(200,120,200,.5)');gr.addColorStop(1,'rgba(60,140,255,0)');return gr};
 g.fillStyle=lg(0,h,0,h-B-L);g.fillRect(0,h-B-L,w,B+L);g.fillStyle=lg(0,0,0,B+L);g.fillRect(0,0,w,B+L);g.fillStyle=lg(0,0,B+L,0);g.fillRect(0,0,B+L,h);g.fillStyle=lg(w,0,w-B-L,0);g.fillRect(w-B-L,0,B+L,h)});
mkEnv('corteV',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(30,32,16),std({color:'#efe2cc',side:T.BackSide}));gp.add(fundo);
 /* oficina clara ao fundo: piso, bancada e prateleiras para dar profundidade */
 const ch=plane(30,30,bump(std({map:rep(TXC.piso||TXC.asfalto,6,6),color:'#9aa4b0',roughness:.35}),.02),gp);ch.rotation.x=-PI/2;ch.position.y=-.6;
 const pa=plane(30,8,std({map:rep(TXC.parede||TXC.calcada,6,2),color:'#e8d4b8',roughness:.8}),gp);pa.position.set(0,3.4,-7);
 for(let x=-6;x<=6;x+=2.4){box(2,.08,.6,std({color:'#6a7a8a'}),x,1.8,-6.6,gp);for(let i=0;i<4;i++)box(.3,.4,.3,std({color:['#E0303A','#2F6FB0','#F2C230','#3EAA6E'][(i+x)&3]}),x-.6+i*.4,2.04,-6.6,gp)}
 for(let i=0;i<5;i++){const l=glowSpr('#fff2c8',.8,.6);l.position.set(-6+i*3,4.2,-6.5);gp.add(l)}
 /* moldura da lataria (aro do para-brisa) */
 const pint=std({color:'#2F6FB0',roughness:.25,metalness:.35});const W=2.6,Hh=1.5,y0=1.2,z0=-1.5;
 [[0,-Hh/2-.12,W+.5,.24],[0,Hh/2+.12,W+.5,.24]].forEach(([x,y,w,hh])=>box(w,hh,.3,pint,x,y0+y,z0-.2,gp));[-1,1].forEach(k=>box(.24,Hh+.48,.3,pint,k*(W/2+.12),y0,z0-.2,gp));
 box(W+.5,Hh+.5,.05,std({color:'#1f2a3a',roughness:.8}),0,y0,z0-.36,gp);
 /* cordão de cola (amarelo) ao redor da borda, atrás do vidro */
 const colaM=std({color:'#F2C230',roughness:.5,emissive:'#3a2a00',emissiveIntensity:.3});CT.colaM=colaM;CT.cola=new T.Group();
 const cord=(x0,y00,x1,y11)=>{const L=Math.hypot(x1-x0,y11-y00);const m=new T.Mesh(new T.CylinderGeometry(.06,.06,L,10),colaM);m.position.set((x0+x1)/2,(y00+y11)/2,0);m.rotation.z=Math.atan2(x1-x0,y11-y00)*-1;CT.cola.add(m)};
 cord(-W/2+.1,-Hh/2+.1,W/2-.1,-Hh/2+.1);cord(-W/2+.1,Hh/2-.1,W/2-.1,Hh/2-.1);cord(-W/2+.1,-Hh/2+.1,-W/2+.1,Hh/2-.1);cord(W/2-.1,-Hh/2+.1,W/2-.1,Hh/2-.1);
 CT.cola.position.set(0,y0,z0-.06);gp.add(CT.cola);
 /* rachaduras da cola (aparecem quando o sol a enfraquece) */
 CT.rachas=[];for(let i=0;i<14;i++){const r=box(.012,.1,.13,std({color:'#3a2a10'}),-W/2+.3+i*(W-.6)/13,y0-Hh/2+.1,z0-.06,gp);r.rotation.z=(sr()-.5)*.8;r.visible=false;CT.rachas.push(r)}
 /* o vidro: plano segmentado (para entortar) + camada preta + camada de calor + bolinhas */
 CT.vid=new T.Group();const geo=new T.PlaneGeometry(W,Hh,32,16);CT.vidGeo=geo;CT.vidPos0=geo.attributes.position.array.slice();
 const vm=new T.Mesh(geo,std({map:TXC.vidroRef,transparent:true,roughness:.05,metalness:.3,side:T.DoubleSide}));CT.vid.add(vm);
 CT.banda=new T.Mesh(geo,new T.MeshBasicMaterial({map:fritTex(true),transparent:true,side:T.DoubleSide}));CT.banda.position.z=.006;CT.vid.add(CT.banda);
 CT.calor=new T.Mesh(geo,new T.MeshBasicMaterial({map:TXC.calorDuro,transparent:true,opacity:0,side:T.DoubleSide,depthWrite:false}));CT.calor.position.z=.012;CT.vid.add(CT.calor);
 /* bolinhas: 4 fileiras na borda de baixo e nas laterais, cada vez menores */
 CT.bolas=[];const bm=new T.MeshBasicMaterial({color:'#111114'});const B=W*60/1024;
 [[.026,.0],[.02,1],[.014,2],[.009,3]].forEach(([r,k])=>{const off=B+.05+k*.075;for(let x=-W/2+off;x<W/2-off;x+=.085){const m=new T.Mesh(new T.CircleGeometry(r*2.2,12),bm);m.position.set(x+(k%2)*.04,-Hh/2+off,.009);CT.vid.add(m);CT.bolas.push({m,k,o:(x+W/2)/W})}
  for(let y=-Hh/2+off+.085;y<Hh/2-off-.2;y+=.085)[-1,1].forEach(s2=>{const m=new T.Mesh(new T.CircleGeometry(r*2.2,12),bm);m.position.set(s2*(W/2-off),y+(k%2)*.04,.009);CT.vid.add(m);CT.bolas.push({m,k,o:(y+Hh/2)/Hh})})});
 CT.vid.position.set(0,y0,z0+.03);gp.add(CT.vid);
 /* raios de sol (setas amarelas) vindo do alto e da frente */
 CT.raios=[];for(let i=0;i<7;i++){const a=new T.Group();const hs=cyl(.025,.025,1.4,emis('#FFD23A',1.6),0,.7,0,a,8);const pt=new T.Mesh(new T.ConeGeometry(.07,.18,10),emis('#FFD23A',1.6));pt.position.y=-.05;pt.rotation.x=PI;a.add(pt);
  a.position.set(-1.1+i*.37,y0-Hh/2+.12,z0+.12);a.rotation.x=-.55;a.visible=false;gp.add(a);CT.raios.push(a)}
 CT.sol=glowSpr('#FFE27A',2.2,0);CT.sol.position.set(0,4.2,2.6);gp.add(CT.sol);
 const hemi=new T.HemisphereLight('#f4f8ff','#7a8490',.9);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.4,v3(3,6,6),v3(0,1,-1.5),8,2048);
 return{nome:'Para-brisa em corte',bg:'#efe2cc',hemi,sol:lu,expo:.6,realce:{dofB:.2,refl:.15,bloom:.3,lim:.88}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const vidReset=()=>{const p=CT.vidGeo.attributes.position;p.array.set(CT.vidPos0);p.needsUpdate=true};
const reset=()=>{CT.vid.position.set(0,1.2,-1.47);CT.vid.rotation.set(0,0,0);vidReset();CT.banda.material.opacity=1;CT.banda.visible=true;CT.calor.material.opacity=0;CT.calor.material.map=TXC.calorDuro;
 CT.bolas.forEach(b=>b.m.visible=true);CT.raios.forEach(r=>{r.visible=false;r.scale.set(1,1,1)});CT.sol.material.opacity=0;CT.colaM.color.set('#F2C230');CT.rachas.forEach(r=>r.visible=false);CT.cola.scale.set(1,1,1);
 CT.car.position.set(-1.3,0,-1.5);CT.car.userData.rodas.forEach(r=>r.rotation.x=0)};
const semBolas=()=>CT.bolas.forEach(b=>b.m.visible=false);
const raios=(t,ate)=>{CT.sol.material.opacity=.9;CT.raios.forEach((r,i)=>{r.visible=true;const k=CV.V05.f(cl01((t-.1-i*.05)/.6));r.scale.y=Math.max(.01,k*(ate||1));r.position.y=.57+(1-k)*.6})};
Object.assign(FX,{
 limpa:{s(){reset()}},
 semBolas:{s(){reset();semBolas();CT.banda.visible=false}},
 sobe:{s(){reset();semBolas();CT.banda.visible=false},u(t){const k=CV.V11.f(cl01((t-.2)/.8));CT.vid.position.set(0,1.2+k*.9,-1.47+k*1.1);CT.vid.rotation.x=-k*.35}},
 solCola:{s(){reset();semBolas();CT.banda.visible=false},u(t){raios(t);const k=cl01((t-.7)/1.6);CT.colaM.color.set('#F2C230').lerp(new T.Color('#8a8478'),k);CT.rachas.forEach((r,i)=>r.visible=k>i/14)}},
 banda:{s(){reset();semBolas()},u(t){const k=CV.V08.f(cl01((t-.3)/.4));CT.banda.material.opacity=k;CT.banda.scale.set(1,1,1);CT.vid.position.z=-1.47+(t>.7&&t<1?Math.sin((t-.7)*30)*.01:0)}},
 sombra:{s(){reset();semBolas()},u(t){raios(t,.62);CT.colaM.color.set('#F2C230')}},
 gruda:{s(){reset();semBolas()},u(t){const k=CV.V09.f(cl01((t-.2)/.6));CT.cola.scale.set(1,1,1);CT.cola.children.forEach(m=>m.scale.set(1+.4*k,1,1+.4*k));CT.vid.position.z=-1.47-.03*k}},
 calor:{s(){reset();semBolas()},u(t){CT.calor.material.opacity=CV.V05.f(cl01((t-.2)/.8))}},
 deforma:{s(){reset();semBolas();CT.calor.material.opacity=1},u(t){const k=CV.V04.f(cl01((t-.2)/.8));const p=CT.vidGeo.attributes.position,a=p.array,a0=CT.vidPos0;for(let i=0;i<a.length;i+=3){const x=a0[i],y=a0[i+1];const ed=Math.max(0,1-Math.min(Math.abs(Math.abs(x)-1.2),Math.abs(y+.7))/.35);a[i+2]=a0[i+2]+k*ed*.12*Math.sin(x*9+t*14)}p.needsUpdate=true}},
 bolas:{s(){reset();CT.calor.material.opacity=.0},u(t){const D=Math.max(1,SH.dur-.3);CT.bolas.forEach(b=>{const tt=(b.k*.25+b.o*.4)*D*.9;const k=CV.V11.f(cl01((t-tt)/.3));b.m.visible=k>.01;b.m.scale.setScalar(Math.max(.01,k))})}},
 calorMacio:{s(){reset();CT.calor.material.map=TXC.calorMacio;CT.calor.material.needsUpdate=true},u(t){CT.calor.material.opacity=CV.V05.f(cl01((t-.1)/.6))}},
 dirige:{s(){reset()},u(t){const x=-1.3+0;CT.car.position.z=-1.5+t*2.0;CT.car.userData.rodas.forEach(r=>r.rotation.x=t*2.2/.36)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
