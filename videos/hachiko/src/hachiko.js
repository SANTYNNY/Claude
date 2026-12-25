/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O cachorro que esperou na estação (biblioteca: CEN-129 estação antiga, CEN-130 praça da estação) =================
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

/* ================= Cenários do roteiro 38 "O cachorro que esperou na estação": CEN-129 estação de trem antiga, CEN-130 praça da estação ================= */
const sombraK=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.tabuas=cvs(512,512,(g,w,h)=>{for(let y=0;y<16;y++){const v=sr()*30;g.fillStyle=`rgb(${150+v},${108+v*.7},${70+v*.4})`;g.fillRect(0,y*32,w,32);g.fillStyle='rgba(60,35,15,.5)';g.fillRect(0,y*32,w,3);for(let x=sr()*200;x<w;x+=180+sr()*120){g.fillRect(x,y*32,3,32)}}for(let i=0;i<500;i++){g.strokeStyle='rgba(90,55,25,.18)';g.lineWidth=1;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+30,y+sr()*2);g.stroke()}});
TXC.pedras=cvs(512,512,(g,w,h)=>{g.fillStyle='#8a8478';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<16;x++){const v=sr()*40;g.fillStyle=`rgb(${130+v},${124+v},${112+v})`;g.beginPath();g.roundRect(x*32+(y%2)*16+2,y*32+2,28,28,6);g.fill()}});
TXC.tijoloK=cvs(512,512,(g,w,h)=>{g.fillStyle='#d8c8b0';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<8;x++){const v=sr()*30;g.fillStyle=`rgb(${170+v},${90+v*.5},${60+v*.4})`;g.fillRect(x*64+(y%2)*32+3,y*32+3,58,26)}});
TXC.trilho=cvs(256,256,(g,w,h)=>{g.fillStyle='#6a6258';g.fillRect(0,0,w,h);for(let i=0;i<2500;i++){g.fillStyle=`rgba(${60+sr()*80},${55+sr()*70},${50+sr()*60},.8)`;g.fillRect(sr()*w,sr()*h,4,4)}for(let y=0;y<h;y+=42){g.fillStyle='#5a3a22';g.fillRect(0,y,w,16)}});
TXC.jornal=cvs(512,384,(g,w,h)=>{g.fillStyle='#efe8d8';g.fillRect(0,0,w,h);g.fillStyle='#2a2a2a';g.fillRect(30,24,w-60,30);for(let y=80;y<h-30;y+=16){if(y>110&&y<300){g.fillRect(30,y,190,7)}else g.fillRect(30,y,w-60,7)}
 g.fillStyle='#d8d0c0';g.fillRect(240,110,240,190);g.fillStyle='#8a6a3a';g.beginPath();g.ellipse(350,230,70,40,0,0,7);g.fill();g.beginPath();g.ellipse(420,180,34,30,0,0,7);g.fill();[[400,150],[440,150]].forEach(([x,y])=>{g.beginPath();g.moveTo(x-10,y+10);g.lineTo(x,y-14);g.lineTo(x+10,y+10);g.fill()});g.fillRect(300,250,14,40);g.fillRect(380,250,14,40)});
TXC.chuva=cvs(256,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<240;i++){g.strokeStyle=`rgba(220,235,255,${.25+sr()*.4})`;g.lineWidth=1.5;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+40);g.stroke()}});
TXC.neve=cvs(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<160;i++){g.fillStyle=`rgba(255,255,255,${.5+sr()*.5})`;g.beginPath();g.arc(sr()*w,sr()*h,1.5+sr()*2.5,0,7);g.fill()}});
/* ---------- trem de época genérico (sem nome nem marca) ---------- */
function tremK(){const t=new T.Group();const verde=std({color:'#2E5A44',roughness:.5,metalness:.2}),preto=std({color:'#1c1c22',roughness:.5,metalness:.4}),cobre=std({color:'#c9a66a',metalness:.8,roughness:.3});
 const loco=new T.Group();const cal=cyl(.7,.7,4,preto,0,1.5,0,loco,20);cal.rotation.x=PI/2;box(1.8,1.8,1.8,std({color:'#6a2a22',roughness:.5}),0,1.9,-2.4,loco);cyl(.25,.32,1.0,preto,0,2.6,1.4,loco,12);cyl(.2,.2,.4,cobre,0,2.3,.2,loco,12);
 const fr=cyl(.35,.35,.1,std({color:'#fff4c0',emissive:'#fff0a0',emissiveIntensity:1.2}),0,1.5,2.05,loco,16);fr.rotation.x=PI/2;box(1.9,.3,4.6,preto,0,.75,-.5,loco);
 for(let i=0;i<3;i++)[-1,1].forEach(k=>{const r=cyl(.45,.45,.1,std({color:'#8a2a22'}),k*.95,.5,1.2-i*1.2,loco,18);r.rotation.z=PI/2});t.add(loco);t.userData.chamine=v3(0,3.2,1.4);
 for(let c=0;c<3;c++){const v=new T.Group();box(2.0,1.9,6,verde,0,1.85,0,v);box(2.1,.15,6.2,std({color:'#3a3a3a'}),0,2.85,0,v);box(2.04,.12,6,cobre,0,1.3,0,v);
  for(let j=0;j<6;j++)[-1,1].forEach(k=>{const w=box(.04,.6,.6,std({color:'#ffe8b0',emissive:'#ffd890',emissiveIntensity:.5}),k*1.01,2.15,-2.4+j*.95,v)});
  [-1,1].forEach(k=>box(.05,1.3,.7,std({color:'#1F3A2C'}),k*1.02,1.5,2.4,v));for(let i=0;i<2;i++)[-1,1].forEach(k=>{const r=cyl(.35,.35,.1,preto,k*.95,.4,-2+i*4,v,14);r.rotation.z=PI/2});
  box(1.9,.3,6,preto,0,.75,0,v);v.position.z=-5.4-c*6.4;t.add(v)}
 return sombraK(t)}
function plataforma(gp){const pl=box(4,.9,40,std({map:rep(TXC.tabuas,2,20),roughness:.7}),0,.45,-6,gp);pl.receiveShadow=true;box(.2,.05,40,std({color:'#F2C230'}),-1.85,.92,-6,gp);
 const lt=plane(5,60,std({map:rep(TXC.trilho,2,20),roughness:.95}),gp);lt.rotation.x=-PI/2;lt.position.set(-4.4,.01,-6);[-5.1,-3.7].forEach(x=>box(.12,.14,60,std({color:'#8a8e96',metalness:.8,roughness:.3}),x,.08,-6,gp));
 /* cobertura com colunas, lampiões, banco, relógio sem números */
 for(let z=6;z>-26;z-=4){cyl(.1,.12,3.2,std({color:'#5a3a22'}),1.6,2.5,z,gp,10);const l=new T.Group();cyl(.03,.03,.6,std({color:'#2a2a2a'}),0,0,0,l,6);const lb=new T.Mesh(new T.SphereGeometry(.14,10,8),std({color:'#fff0c0',emissive:'#ffd890',emissiveIntensity:1.4}));lb.position.y=-.35;l.add(lb);l.position.set(1.0,3.6,z);gp.add(l);const gl=glowSpr('#ffd890',.6,.5);gl.position.set(1.0,3.25,z);gp.add(gl)}
 const tet=box(4.6,.15,34,std({color:'#7a3a2a',roughness:.7}),.3,4.15,-10,gp);tet.rotation.z=-.08;
 box(3,4.2,34,std({map:rep(TXC.tijoloK,3,12),roughness:.8}),3.5,2.1,-10,gp);for(let z=4;z>-24;z-=4.5){box(.05,1.4,1.0,std({color:'#6a8aa8',roughness:.1,metalness:.4}),1.98,2.0,z,gp);box(.08,2.0,1.0,std({color:'#5a3a22'}),1.98,1.0,z-2,gp)}
 const banco=new T.Group();box(1.6,.06,.45,std({map:TXC.madeira||TXC.tabuas,color:'#8a5a32'}),0,.45,0,banco);box(1.6,.4,.05,std({color:'#8a5a32'}),0,.7,.22,banco);[-.7,.7].forEach(x=>box(.05,.45,.4,std({color:'#2a2a2a'}),x,.22,0,banco));banco.position.set(.9,.9,-2.5);banco.rotation.y=PI/2;gp.add(sombraK(banco));CT.banco=banco;
 const rel=new T.Group();cyl(.45,.45,.1,std({color:'#f4f0e6'}),0,0,0,rel,32).rotation.x=PI/2;const ar=new T.Mesh(new T.TorusGeometry(.45,.05,8,32),std({color:'#2a2a2a'}));rel.add(ar);CT.pont1=box(.03,.3,.02,std({color:'#231819'}),0,.13,.06,rel);CT.pont2=box(.22,.03,.02,std({color:'#231819'}),.09,0,.06,rel);
 rel.position.set(1.0,3.0,-6);rel.rotation.y=-PI/2;gp.add(rel);CT.relogio=rel;
 [[-1.0,.95,1.0,'#7a4a2a'],[-.4,.95,-14,'#3a5a7a']].forEach(([x,y,z,c])=>{box(.5,.35,.35,std({color:c}),x+1.8,y+.15,z,gp)})}

/* ---------- CEN-129: estação de trem antiga ---------- */
mkEnv('estacao',gp=>{const ch=plane(80,80,std({map:rep(TXC.pedras,16,16),roughness:.9}),gp);ch.rotation.x=-PI/2;ch.position.z=-10;plataforma(gp);
 for(let i=0;i<12;i++){const h=4+sr()*5;box(4,h,4,std({map:rep(TXC.tijoloK,1,h/4),roughness:.85}),-12-sr()*3,h/2,6-i*5,gp)}
 CT.trem=tremK();CT.trem.position.set(-4.4,0,30);gp.add(CT.trem);
 CT.vapor=[];for(let i=0;i<14;i++){const p=glowSpr('#f4f4f4',.8,0);p.material.blending=T.NormalBlending;gp.add(p);CT.vapor.push({p,d:i/14})}
 CT.chapeu=new T.Group();cyl(.18,.18,.14,std({color:'#5a3a24'}),0,.07,0,CT.chapeu,16);cyl(.3,.3,.02,std({color:'#5a3a24'}),0,0,0,CT.chapeu,20);CT.chapeu.position.set(.9,1.37,-2.3);CT.chapeu.scale.setScalar(1.5);gp.add(sombraK(CT.chapeu));
 CT.jornal=plane(.8,.6,std({map:TXC.jornal,roughness:.8,side:T.DoubleSide}),gp);CT.jornal.position.set(.4,1.4,-1.8);
 CT.chuva=[];for(let i=0;i<4;i++){const c=plane(16,12,new T.MeshBasicMaterial({map:rep(TXC.chuva,4,2),transparent:true,depthWrite:false}),gp);c.position.set(-1,4,2-i*2.5);CT.chuva.push(c)}
 CT.neve=[];for(let i=0;i<4;i++){const c=plane(16,12,new T.MeshBasicMaterial({map:rep(TXC.neve,4,3),transparent:true,depthWrite:false}),gp);c.position.set(-1,4,2-i*2.5);CT.neve.push(c)}
 CT.neveChao=plane(80,80,std({color:'#f4f8ff',roughness:.6,transparent:true,opacity:.85}),gp);CT.neveChao.rotation.x=-PI/2;CT.neveChao.position.set(0,.03,-10);
 CT.neveTopo=box(4,.06,40,std({color:'#f8fbff',roughness:.6}),0,.93,-6,gp);
 const hemi=new T.HemisphereLight('#fff2dc','#6a5a4a',.8);gp.add(hemi);const lu=dirL(gp,'#ffe6c0',1.8,v3(-10,14,6),v3(0,0,-6),24,2048);CT.hemiE=hemi;CT.solE=lu;
 return{nome:'Estação de trem antiga',ceu:'dia',bg:'#f0d8b0',fog:['#f0dcc0',30,140],hemi,sol:lu,expo:.6,realce:{dofB:.25,refl:.15,bloom:.4,lim:.82},
  upd(t){CT.chuva.forEach((c,i)=>c.material.map.offset.y=(t*(2+i*.3))%1);CT.neve.forEach((c,i)=>c.material.map.offset.set(Math.sin(t*.5+i)*.05,(t*(.25+i*.05))%1))}}});

/* ---------- CEN-130: praça da estação ---------- */
mkEnv('praca',gp=>{const ch=plane(80,80,std({map:rep(TXC.pedras,16,16),roughness:.9}),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 /* fachada da estação ao fundo */
 const fa=box(16,6,3,std({map:rep(TXC.tijoloK,4,2),roughness:.8}),0,3,-14,gp);const tt=new T.Mesh(new T.ConeGeometry(9.5,2.4,4),std({color:'#5a3a2a',roughness:.7}));tt.rotation.y=PI/4;tt.scale.z=.3;tt.position.set(0,7.2,-14);gp.add(tt);
 for(let i=0;i<5;i++){box(1.6,2.6,.1,std({color:'#3a2a1a'}),-6+i*3,1.3,-12.45,gp);const a=new T.Mesh(new T.CircleGeometry(.8,20,0,PI),std({color:'#6a8aa8',roughness:.1}));a.position.set(-6+i*3,2.6,-12.44);gp.add(a)}
 const rel=new T.Group();cyl(.8,.8,.1,std({color:'#f4f0e6'}),0,0,0,rel,32).rotation.x=PI/2;rel.add(new T.Mesh(new T.TorusGeometry(.8,.08,8,32),std({color:'#2a2a2a'})));box(.05,.5,.02,std({color:'#231819'}),0,.22,.07,rel);box(.4,.05,.02,std({color:'#231819'}),.17,0,.07,rel);rel.position.set(0,5.2,-12.4);gp.add(rel);
 /* prédios, árvores, canteiros de flores, postes */
 [-1,1].forEach(k=>{for(let i=0;i<4;i++){const h=4+sr()*4;box(5,h,5,std({map:rep(TXC.tijoloK,1,h/4),color:['#f0e8d8','#e0d0b8','#d8e0e8'][i%3],roughness:.85}),k*13,h/2,-6+i*6,gp)}
  for(let i=0;i<3;i++){const g2=new T.Group();cyl(.12,.16,1.8,std({color:'#6a4a2e'}),0,.9,0,g2,8);for(let j=0;j<4;j++){const f=new T.Mesh(new T.IcosahedronGeometry(.8,0),std({color:['#E8A0B8','#F0B8C8','#4E8A3A'][j%3],roughness:.9,flatShading:true}));f.position.set((sr()-.5)*1.2,2.2+sr()*.6,(sr()-.5)*1.2);g2.add(f)}g2.position.set(k*7.5,0,-2-i*4);gp.add(sombraK(g2))}
  const ct=box(2.4,.3,1.0,std({color:'#8a7a68'}),k*4,.15,1.5,gp);for(let j=0;j<10;j++){const fl=new T.Mesh(new T.SphereGeometry(.09,8,6),std({color:['#E0303A','#F2C230','#F28CB0'][j%3]}));fl.position.set(k*4-1+j*.22,.38,1.5+(sr()-.5)*.6);gp.add(fl)}
  cyl(.05,.05,3,std({color:'#2a2a2a'}),k*5.5,1.5,-6,gp,8);const gl=glowSpr('#ffe0a0',.6,.6);gl.position.set(k*5.5,3.1,-6);gp.add(gl)});
 /* pedestal da estátua */
 CT.ped=new T.Group();box(1.6,1.0,1.0,std({color:'#b8b0a0',roughness:.6}),0,.5,0,CT.ped);box(1.8,.12,1.2,std({color:'#a8a090'}),0,1.04,0,CT.ped);CT.ped.position.set(0,0,-3);gp.add(sombraK(CT.ped));
 CT.passantes=[];
 const hemi=new T.HemisphereLight('#fff2dc','#6a5a4a',.8);gp.add(hemi);const lu=dirL(gp,'#ffe0b0',1.8,v3(10,12,8),v3(0,0,-4),24,2048);CT.hemiP=hemi;CT.solP=lu;
 return{nome:'Praça da estação',ceu:'dia',bg:'#f0d8b0',fog:['#f0dcc0',30,140],hemi,sol:lu,expo:.6,realce:{dofB:.25,refl:.15,bloom:.4,lim:.82}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const trilhaZ=z=>{CT.trem.position.z=z;const c=CT.trem.userData.chamine;CT.vapor.forEach(o=>{})};
const reset=()=>{CT.ped.visible=!!SH.est;CT.trem.visible=true;CT.trem.position.z=60;CT.vapor.forEach(o=>o.p.material.opacity=0);CT.chapeu.visible=false;CT.jornal.visible=false;CT.chuva.forEach(c=>c.visible=false);CT.neve.forEach(c=>c.visible=false);CT.neveChao.visible=false;CT.neveTopo.visible=false;
 CT.hemiE.intensity=.8;CT.solE.intensity=1.8;CT.solE.color.set('#ffe6c0');CT.hemiP.intensity=.8;CT.solP.intensity=1.8;CT.solP.color.set('#ffe0b0')};
const vapor=(t)=>{const z0=CT.trem.position.z+1.4;CT.vapor.forEach(o=>{const k=(t*.6+o.d)%1;o.p.material.opacity=.7*(1-k);o.p.position.set(-4.4+k*.6,3.2+k*2.2,z0+k*2.5);o.p.scale.setScalar(.6+k*1.6)})};
Object.assign(FX,{
 limpa:{s(){reset()}},
 tremPassa:{s(){reset()},u(t){CT.trem.position.z=lp(22,-26,cl01(t/Math.max(1,SH.dur)));vapor(t)}},
 tremSai:{s(){reset()},u(t){const k=CV.V05.f(cl01((t-.2)/Math.max(1,SH.dur)));CT.trem.position.z=lp(2,-22,k);vapor(t)}},
 tremChega:{s(){reset()},u(t){const k=CV.V04.f(cl01(t/Math.max(.8,SH.dur*.8)));CT.trem.position.z=lp(-30,2,k);vapor(t)}},
 tremParado:{s(){reset()},u(t){CT.trem.position.z=2;vapor(t)}},
 semTrem:{s(){reset();CT.trem.visible=false}},
 chapeu:{s(){reset();CT.trem.visible=false;CT.chapeu.visible=true;CT.hemiE.intensity=.55;CT.solE.intensity=.9;CT.solE.color.set('#c8c8d8')}},
 sol:{s(){reset();CT.trem.visible=false;CT.solE.intensity=2.4}},
 chuva:{s(){reset();CT.trem.visible=false;CT.chuva.forEach(c=>c.visible=true);CT.hemiE.intensity=.5;CT.solE.intensity=.5;CT.solE.color.set('#a8b8d0')}},
 neve:{s(){reset();CT.trem.visible=false;CT.neve.forEach(c=>c.visible=true);CT.neveChao.visible=true;CT.neveTopo.visible=true;CT.hemiE.intensity=.9;CT.solE.intensity=.9;CT.solE.color.set('#d8e4f8')}},
 relogio:{s(){reset()},u(t){const k=CV.V04.f(cl01(t/Math.max(.8,SH.dur*.8)));CT.trem.position.z=lp(-30,2,k);vapor(t);CT.pont2.rotation.z=-t*.3}},
 jornal:{s(){reset();CT.trem.visible=false;CT.jornal.visible=true},u(t){const k=CV.V11.f(cl01((t-.1)/.5));CT.jornal.scale.setScalar(Math.max(.01,k));CT.jornal.rotation.y=(1-k)*.8}},
 fimTarde:{s(){reset();CT.trem.visible=false;CT.hemiE.intensity=.6;CT.solE.intensity=1.6;CT.solE.color.set('#ffb070')}},
 dourado:{s(){reset();CT.hemiP.intensity=.7;CT.solP.intensity=1.8;CT.solP.color.set('#ffc080')}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
