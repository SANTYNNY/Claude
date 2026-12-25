/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Por que a tampa do bueiro é redonda (biblioteca: CEN-127 rua com bueiro, CEN-128 bueiro em corte) =================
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

/* ================= Cenários do roteiro 37 "Por que a tampa do bueiro é redonda": CEN-127 rua com bueiro, CEN-128 bueiro em corte ================= */
const sombraB=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.asfalto=cvs(512,512,(g,w,h)=>{g.fillStyle='#4a4c52';g.fillRect(0,0,w,h);for(let i=0;i<14000;i++){const v=sr()*60;g.fillStyle=`rgba(${60+v},${62+v},${68+v},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let i=0;i<12;i++){g.strokeStyle='rgba(20,20,24,.35)';g.lineWidth=2;g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=(sr()-.5)*60;y+=(sr()-.5)*60;g.lineTo(x,y)}g.stroke()}});
TXC.calcada=cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=sr()*20;g.fillStyle=`rgb(${190+v},${184+v},${172+v})`;g.fillRect(x*s,y*s,s,s)}g.strokeStyle='#8a847a';g.lineWidth=3;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s,h);g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}suja(g,w,h,.25)});
TXC.predio=cvs(256,512,(g,w,h)=>{g.fillStyle='#d8c8a8';g.fillRect(0,0,w,h);for(let y=20;y<h-40;y+=56)for(let x=18;x<w-30;x+=58){g.fillStyle='#3a5a7a';g.fillRect(x,y,36,40);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x+3,y+3,12,34);g.strokeStyle='#f4f0e6';g.lineWidth=4;g.strokeRect(x,y,36,40)}g.fillStyle='#6a4a3a';g.fillRect(w/2-24,h-60,48,60);suja(g,w,h,.3)});
TXC.tampaF=cvs(512,512,(g,w,h)=>{const c=w/2;g.fillStyle='#3a3c42';g.fillRect(0,0,w,h);g.fillStyle='#5a5c62';g.beginPath();g.arc(c,c,c-4,0,7);g.fill();g.strokeStyle='#2a2c30';g.lineWidth=10;g.beginPath();g.arc(c,c,c-14,0,7);g.stroke();
 g.strokeStyle='#6e7078';g.lineWidth=8;for(let r=40;r<c-30;r+=34){g.beginPath();g.arc(c,c,r,0,7);g.stroke()}for(let a=0;a<PI*2;a+=PI/8){g.beginPath();g.moveTo(c+Math.cos(a)*30,c+Math.sin(a)*30);g.lineTo(c+Math.cos(a)*(c-30),c+Math.sin(a)*(c-30));g.stroke()}
 g.fillStyle='rgba(255,255,255,.12)';g.beginPath();g.ellipse(c-60,c-70,90,30,-.6,0,7);g.fill();suja(g,w,h,.3)});
TXC.tampaQ=cvs(512,512,(g,w,h)=>{g.fillStyle='#5a5c62';g.fillRect(0,0,w,h);g.strokeStyle='#2a2c30';g.lineWidth=12;g.strokeRect(10,10,w-20,h-20);g.strokeStyle='#6e7078';g.lineWidth=8;for(let x=50;x<w-30;x+=36){g.beginPath();g.moveTo(x,40);g.lineTo(x,h-40);g.stroke()}suja(g,w,h,.3)});
TXC.solo=cvs(512,512,(g,w,h)=>{const cs=['#8a6a4a','#7a5a3c','#6a4a30','#5a4030'];let y=0;cs.forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.moveTo(0,y);for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x/50+i)*8);g.lineTo(w,y+h/4+10);g.lineTo(0,y+h/4+10);g.fill();y+=h/4});for(let i=0;i<500;i++){g.fillStyle=`rgba(${sr()<.5?40:150},${sr()<.5?30:120},20,.35)`;g.beginPath();g.ellipse(sr()*w,sr()*h,3+sr()*9,2+sr()*6,sr()*3,0,7);g.fill()}});
TXC.tijoloB=cvs(512,512,(g,w,h)=>{g.fillStyle='#6a5a50';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<8;x++){const v=sr()*30;g.fillStyle=`rgb(${120+v},${80+v*.6},${60+v*.5})`;g.fillRect(x*64+(y%2)*32+3,y*32+3,58,26)}});
/* tampa redonda (disco de ferro fundido) e tampa quadrada */
const tRed=()=>{const t=new T.Group();const m=std({color:'#ffffff',map:TXC.tampaF,roughness:.45,metalness:.5}),lado=std({color:'#3a3c42',roughness:.5,metalness:.6});const d=new T.Mesh(new T.CylinderGeometry(.5,.5,.06,48),[lado,m,m]);t.add(d);return sombraB(t)};
const tQua=()=>{const t=new T.Group();const m=std({map:TXC.tampaQ,roughness:.45,metalness:.5}),lado=std({color:'#3a3c42',roughness:.5,metalness:.6});box(.92,.06,.92,[lado,lado,m,m,lado,lado],0,0,0,t);return sombraB(t)};
/* barra de medida (amarela, sem números) */
const regua=(L)=>{const g=new T.Group();box(L,.03,.03,std({color:'#F2C230',emissive:'#F2C230',emissiveIntensity:.4}),0,0,0,g);[-1,1].forEach(k=>box(.03,.12,.03,std({color:'#F2C230',emissive:'#F2C230',emissiveIntensity:.4}),k*L/2,0,0,g));return g};
function rua(gp,buraco){const ch=plane(30,30,bump(std({map:rep(TXC.asfalto,8,8),roughness:.7}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-8;
 [-2.5,2.5].forEach(x=>{const f=plane(.12,30,std({color:'#f4f0e6',roughness:.6}),gp);f.rotation.x=-PI/2;f.position.set(x,.005,-8)});for(let z=4;z>-22;z-=2){const f=plane(.12,1.0,std({color:'#F2C230',roughness:.6}),gp);f.rotation.x=-PI/2;f.position.set(0,.005,z)}
 [-1,1].forEach(k=>{box(.25,.18,30,std({color:'#c8c2b6',roughness:.7}),k*4.1,.09,-8,gp);const c=plane(4,30,std({map:rep(TXC.calcada,4,24),roughness:.8}),gp);c.rotation.x=-PI/2;c.position.set(k*6.2,.18,-8);
  for(let z=0;z>-22;z-=4.5){const h=4+sr()*4;const p=box(4,h,4,std({map:rep(TXC.predio,1,h/4),roughness:.8}),k*10.4,h/2,z,gp)}
  for(let z=1;z>-20;z-=5){cyl(.08,.1,1.4,std({color:'#6a4a2a'}),k*5.0,.9,z,gp,8);const f=new T.Mesh(new T.SphereGeometry(.8,12,8),std({color:'#4E9A3E',roughness:.9,flatShading:true}));f.position.set(k*5.0,2.0,z);gp.add(sombraB(f))}
  for(let z=-2;z>-20;z-=7){cyl(.05,.05,3.2,std({color:'#3a3f4a',metalness:.6}),k*4.6,1.6,z,gp,8);box(.8,.08,.12,std({color:'#3a3f4a'}),k*4.3,3.2,z,gp);const l=glowSpr('#fff2c0',.3,.6);l.position.set(k*4.0,3.12,z);gp.add(l)}});
 /* cones e poça */
 [[-1.4,-.6],[1.3,-.9],[-1.0,-2.6],[1.5,-2.3]].forEach(([x,z])=>{const c=new T.Group();const cm=new T.Mesh(new T.ConeGeometry(.16,.5,16),std({color:'#F27A22',roughness:.5}));cm.position.y=.27;c.add(cm);cyl(.11,.13,.06,std({color:'#ffffff'}),0,.28,0,c,16);box(.36,.03,.36,std({color:'#F27A22'}),0,.015,0,c);c.position.set(x,0,z);gp.add(sombraB(c))});
 const poca=plane(1.6,.9,std({color:'#6a7a9a',roughness:.05,metalness:.8}),gp);poca.rotation.x=-PI/2;poca.position.set(1.8,.006,.6);
 /* aro do bueiro */
 const aro=new T.Mesh(new T.TorusGeometry(.53,.04,8,48),std({color:'#2a2c30',metalness:.6,roughness:.4}));aro.rotation.x=PI/2;aro.position.set(0,.01,-1.5);gp.add(aro);
 if(buraco){const fu=new T.Mesh(new T.CircleGeometry(.5,40),new T.MeshBasicMaterial({color:'#0a0a0c'}));fu.rotation.x=-PI/2;fu.position.set(0,.008,-1.5);gp.add(fu)}}

/* ---------- CEN-127: rua com bueiro ---------- */
mkEnv('ruaB',gp=>{rua(gp,true);CT.tr=tRed();CT.tr.position.set(0,.04,-1.5);gp.add(CT.tr);
 CT.tr2=tRed();CT.tr2.visible=false;gp.add(CT.tr2);
 CT.poeira=[];for(let i=0;i<12;i++){const p=glowSpr('#c8c0b0',.25,0);p.material.blending=T.NormalBlending;gp.add(p);CT.poeira.push({p,a:i/12*PI*2})}
 const hemi=new T.HemisphereLight('#e8f2ff','#6a6050',.85);gp.add(hemi);const lu=dirL(gp,'#fff2dc',1.8,v3(6,10,8),v3(0,0,-3),14,2048);
 return{nome:'Rua com bueiro',ceu:'dia',bg:'#8FC6F5',hemi,sol:lu,expo:.66,realce:{dofB:.25,refl:.15,bloom:.35,lim:.85}}});

/* ---------- CEN-128: bueiro em corte ---------- */
mkEnv('corteB',gp=>{const W=7;
 /* rua por cima (só a faixa da frente, cortada) */
 const top=box(W,.25,3,std({map:rep(TXC.asfalto,3,1),roughness:.7}),0,-.125,-1.5,gp);
 /* bloco de terra em corte, com o poço no meio (paredes de tijolo) */
 const solo=std({map:rep(TXC.solo,2,1),roughness:.95}),tij=std({map:rep(TXC.tijoloB,1,2),roughness:.9});
 box((W-1.2)/2,3.6,3,solo,-(W/2+.6)/2,-2.05,-1.5,gp);box((W-1.2)/2,3.6,3,solo,(W/2+.6)/2,-2.05,-1.5,gp);
 box(1.2,3.6,1.2,solo,0,-2.05,-2.6,gp);box(1.2,.2,3,solo,0,-3.95,-1.5,gp);
 [-1,1].forEach(k=>box(.1,3.6,1.6,tij,k*.55,-2.05,-1.5,gp));box(1.1,3.6,.1,tij,0,-2.05,-2.25,gp);
 for(let y=-.6;y>-3.6;y-=.32){const d=new T.Mesh(new T.TorusGeometry(.12,.02,6,12,PI),std({color:'#8a8f98',metalness:.7}));d.position.set(0,y,-2.17);gp.add(d)}
 const aro=new T.Mesh(new T.TorusGeometry(.53,.04,8,48),std({color:'#2a2c30',metalness:.6}));aro.rotation.x=PI/2;aro.position.set(0,.02,-1.5);gp.add(aro);
 const lt=new T.PointLight('#ffc870',1.2,4,2);lt.position.set(.2,-2.6,-1.2);gp.add(lt);
 /* tampas e réguas */
 CT.cr=tRed();CT.cr.position.set(0,1.1,-1.5);gp.add(CT.cr);CT.cq=tQua();CT.cq.position.set(0,1.1,-1.5);gp.add(CT.cq);
 CT.rgT=regua(1.0);CT.rgT.position.set(0,.06,0);CT.cr.add(CT.rgT);CT.rgB=regua(1.02);CT.rgB.position.set(0,.08,-.9);gp.add(CT.rgB);
 CT.rgQ=regua(1.3);CT.rgQ.rotation.y=PI/4;CT.rgQ.position.y=.06;CT.cq.add(CT.rgQ);
 /* prédios e céu ao fundo */
 for(let x=-8;x<=8;x+=3.2){const h=4+sr()*4;box(3,h,3,std({map:rep(TXC.predio,1,h/4),roughness:.8}),x,h/2,-8,gp)}
 const hemi=new T.HemisphereLight('#e8f2ff','#5a4a3a',.85);gp.add(hemi);const lu=dirL(gp,'#fff2dc',1.6,v3(5,9,8),v3(0,-1,-1.5),10,2048);
 return{nome:'Bueiro em corte',ceu:'dia',bg:'#8FC6F5',hemi,sol:lu,expo:.66,realce:{dofB:.2,refl:0,bloom:.3,lim:.85}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{CT.tr.position.set(0,.04,-1.5);CT.tr.rotation.set(0,0,0);CT.tr2.visible=false;CT.poeira.forEach(o=>o.p.material.opacity=0);
 CT.cr.visible=false;CT.cq.visible=false;CT.rgB.visible=false;CT.cr.position.set(0,1.1,-1.5);CT.cr.rotation.set(0,0,0);CT.cq.position.set(0,1.1,-1.5);CT.cq.rotation.set(0,0,0)};
Object.assign(FX,{
 limpa:{s(){reset()}},
 ergue:{s(){reset()},u(t){const k=CV.V09.f(cl01((t-.6)/.5));CT.tr.position.y=.04+k*.18+Math.sin(t*30)*.006*k;CT.tr.rotation.z=k*.15}},
 paira:{s(){reset();CT.cr.visible=true},u(t){CT.cr.position.y=1.1+Math.sin(t*2)*.05;CT.cr.rotation.x=1.0;CT.cr.rotation.z=.15*Math.sin(t*1.5)}},
 quadra:{s(){reset();CT.cq.visible=true},u(t){const k=CV.V11.f(cl01((t-.1)/.5));CT.cq.scale.setScalar(Math.max(.01,k));CT.cq.rotation.set(1.0,t*.6,0);CT.cq.position.y=1.1+Math.sin(t*2)*.04}},
 diagonal:{s(){reset();CT.cq.visible=true;CT.cq.scale.setScalar(1)},u(t){const k=CV.V10.f(cl01((t-.2)/.6));CT.cq.rotation.set(lp(1.0,0,k),PI/4,k*PI/2);CT.cq.position.y=1.1}},
 despenca:{s(){reset();CT.cq.visible=true;CT.cq.scale.setScalar(1);CT.cq.rotation.set(0,PI/4,PI/2)},u(t){const t0=tR('caiT');const k=t<t0?0:(t-t0);CT.cq.position.y=1.1-4.9*k*k*1.2;CT.cq.rotation.x=k*2}},
 redonda:{s(){reset();CT.cr.visible=true;CT.cr.scale.setScalar(1)},u(t){const k=CV.V11.f(cl01((t-.05)/.5));CT.cr.scale.setScalar(Math.max(.01,k));CT.cr.rotation.set(1.0,t*.6,0);CT.cr.position.y=1.1}},
 gira:{s(){reset();CT.cr.visible=true;CT.cr.scale.setScalar(1);CT.rgB.visible=true},u(t){CT.cr.rotation.set(0,t*1.2,PI/2*CV.V10.f(cl01(t/.6)));CT.cr.position.y=1.1}},
 naoCabe:{s(){reset();CT.cr.visible=true;CT.cr.scale.setScalar(1);CT.rgB.visible=true},u(t){const k=CV.V04.f(cl01((t-.2)/.7));CT.cr.rotation.set(0,1.2+t*.5,PI/2);CT.cr.position.y=lp(1.1,.52,k)+(t>.9?Math.abs(Math.sin((t-.9)*14))*.04*Math.exp(-(t-.9)*4):0)}},
 rola:{s(){reset()},u(t){const k=CV.V05.f(cl01(t/Math.max(.8,SH.dur)));const R2=SH.rx||[-2.4,1.8];const x=lp(R2[0],R2[1],k);CT.tr.position.set(x,.5,-1.0);CT.tr.rotation.set(PI/2,0,0);CT.tr.rotation.z=0;CT.tr.rotateY(0);CT.tr.rotation.y=-x/.5}},
 giraEncaixe:{s(){reset()},u(t){CT.tr.position.set(0,.6+Math.sin(t*2)*.04,-1.5);CT.tr.rotation.set(.25*Math.sin(t*1.7),t*2.2,.2)}},
 encaixa:{s(){reset()},u(t){const k=CV.V08.f(cl01((t-.05)/.35));CT.tr.position.set(0,lp(.6,.04,k),-1.5);CT.tr.rotation.set(lp(.25,0,k),2.2*k+t*.3*(1-k),lp(.2,0,k));
  const kk=t-.4;CT.poeira.forEach(o=>{o.p.material.opacity=kk>0?Math.max(0,.6-kk*.8):0;const r=.5+Math.max(0,kk)*.6;o.p.position.set(Math.cos(o.a)*r,.05+Math.max(0,kk)*.1,-1.5+Math.sin(o.a)*r)})}},
 drone:{s(){reset()}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
