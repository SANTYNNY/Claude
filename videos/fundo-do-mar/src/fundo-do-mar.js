/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: 3 dias no fundo do mar (biblioteca: CEN-139 tempestade, CEN-140 cabine afundada, CEN-141 fundo do mar, CEN-145 amanhecer) =================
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

/* ================= Cenários do roteiro 42 "3 dias no fundo do mar": CEN-139 mar em tempestade à noite, CEN-140 cabine afundada, CEN-141 fundo do mar, CEN-145 mar calmo ao amanhecer ================= */
const sombraF=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.areia=cvs(512,512,(g,w,h)=>{g.fillStyle='#C8B48A';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*50;g.fillStyle=`rgba(${150+v},${130+v},${90+v*.6},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let y=0;y<h;y+=22){g.strokeStyle='rgba(120,100,60,.35)';g.lineWidth=4;g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,y+Math.sin(x/40+y)*6);g.stroke()}});
TXC.ferrugem=cvs(512,512,(g,w,h)=>{g.fillStyle='#E87A2A';g.fillRect(0,0,w,h);for(let i=0;i<500;i++){g.fillStyle=`rgba(${120+sr()*60},${50+sr()*30},20,${sr()*.4})`;g.beginPath();g.ellipse(sr()*w,sr()*h,4+sr()*20,3+sr()*10,sr()*3,0,7);g.fill()}for(let y=0;y<h;y+=64){g.fillStyle='rgba(60,30,10,.4)';g.fillRect(0,y,w,3)}for(let x=0;x<w;x+=32)for(let y=10;y<h;y+=64){g.fillStyle='rgba(60,30,10,.5)';g.beginPath();g.arc(x,y,3,0,7);g.fill()}});
TXC.chapa=cvs(512,512,(g,w,h)=>{g.fillStyle='#d8d4c8';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){g.fillStyle=`rgba(120,110,90,${sr()*.1})`;g.fillRect(sr()*w,sr()*h,3,3)}for(let y=0;y<h;y+=128){g.fillStyle='rgba(90,80,60,.4)';g.fillRect(0,y,w,3)}for(let x=0;x<w;x+=128){g.fillRect(x,0,3,h)}for(let x=12;x<w;x+=40)for(let y=12;y<h;y+=128){g.fillStyle='rgba(80,70,50,.6)';g.beginPath();g.arc(x,y,3,0,7);g.fill()}});
TXC.chuva=cvs(256,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<260;i++){g.strokeStyle=`rgba(220,235,255,${.25+sr()*.4})`;g.lineWidth=1.5;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x-6,y+40);g.stroke()}});
TXC.caust=cvs(512,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.strokeStyle='rgba(180,240,255,.55)';g.lineWidth=5;for(let i=0;i<60;i++){g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++)g.quadraticCurveTo(x+(sr()-.5)*120,y+(sr()-.5)*120,x+(sr()-.5)*160,y+(sr()-.5)*160);g.stroke()}});
/* ---------- rebocador genérico laranja e branco (sem nome nem logo) ---------- */
function rebocador(){const b=new T.Group();const casco=std({map:rep(TXC.ferrugem,2,1),roughness:.6}),branco=std({map:rep(TXC.chapa,1,1),roughness:.5}),preto=std({color:'#1c1c22'});
 const shp=new T.Shape();shp.moveTo(-1.1,0);shp.lineTo(1.1,0);shp.lineTo(1.25,.9);shp.lineTo(-1.25,.9);shp.closePath();
 const h=new T.Mesh(new T.ExtrudeGeometry(shp,{depth:5.6,bevelEnabled:false}),casco);h.position.z=-2.8;b.add(h);
 const proa=new T.Mesh(new T.ConeGeometry(1.25,1.8,4,1),casco);proa.rotation.set(PI/2,PI/4,0);proa.scale.set(1,1,.55);proa.position.set(0,.5,3.6);b.add(proa);
 box(2.5,.12,5.6,std({color:'#7a2a1a'}),0,.95,0,b);box(2.52,.22,5.7,preto,0,.08,0,b);
 const ponte=box(1.7,1.2,2.0,branco,0,1.6,.2,b);box(1.4,.8,1.4,branco,0,2.6,.4,b);
 [-1,1].forEach(k=>{for(let i=0;i<3;i++){const j=box(.04,.3,.36,emis('#ffd88a',1.2),k*.86,1.75,-.4+i*.6,b)}});for(let i=0;i<3;i++)box(.36,.3,.04,emis('#ffd88a',1.2),-.45+i*.45,2.7,1.11,b);
 cyl(.18,.22,1.0,std({color:'#E87A2A'}),0,3.4,-.3,b,12);box(.04,1.2,.04,preto,.3,3.6,.6,b);const lz=glowSpr('#ffffff',.5,.9);lz.position.set(.3,4.25,.6);b.add(lz);
 const pn=[];[-1,1].forEach(k=>{for(let i=0;i<4;i++){const p=new T.Mesh(new T.TorusGeometry(.18,.08,8,14),preto);p.rotation.y=PI/2;p.position.set(k*1.27,.6,-2+i*1.3);b.add(p)}});
 cyl(.25,.3,.5,preto,0,1.2,-2.2,b,12);
 return sombraF(b)}

/* ---------- CEN-139: mar em tempestade à noite ---------- */
TXC.mar=cvs(512,512,(g,w,h)=>{g.fillStyle='#16304a';g.fillRect(0,0,w,h);for(let i=0;i<1400;i++){g.strokeStyle=`rgba(${120+sr()*100},${170+sr()*60},${210+sr()*45},${.1+sr()*.25})`;g.lineWidth=1+sr()*3;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+10,y-4,x+24+sr()*20,y);g.stroke()}});
function mar(gp,cor,amp){const geo=new T.PlaneGeometry(80,80,100,100);geo.rotateX(-PI/2);const m=new T.Mesh(geo,std({map:rep(TXC.mar,10,10),color:cor,roughness:.25,metalness:.2,flatShading:true}));m.position.z=-10;m.receiveShadow=true;gp.add(m);
 const p0=geo.attributes.position.array.slice();return{m,ondas(t,A,onda){const a=geo.attributes.position.array;for(let i=0;i<a.length;i+=3){const x=p0[i],z=p0[i+2];let y=A*(Math.sin(x*.35+t*1.3)*.6+Math.sin(z*.42+t*1.1+x*.1)*.5+Math.sin((x+z)*.9+t*2.4)*.18);
   if(onda){const d=(z-10)-onda.z;y+=onda.h*Math.exp(-d*d/(onda.w*onda.w))}a[i+1]=y}geo.attributes.position.needsUpdate=true;geo.computeVertexNormals()}}}
mkEnv('tempestade',gp=>{CT.mar=mar(gp,'#ffffff',1);CT.reb=rebocador();CT.reb.position.set(0,.2,-4);gp.add(CT.reb);
 CT.chuva=[];for(let i=0;i<5;i++){const c=plane(30,24,new T.MeshBasicMaterial({map:rep(TXC.chuva,4,2),transparent:true,depthWrite:false}),gp);c.position.set(0,8,-2-i*3);CT.chuva.push(c)}
 const nv=std({color:'#2a3048',roughness:1});for(let i=0;i<16;i++){const n=new T.Mesh(new T.SphereGeometry(3+sr()*3,10,8),nv);n.position.set((sr()-.5)*60,14+sr()*6,-30-sr()*20);n.scale.y=.5;gp.add(n)}
 CT.raio=new T.DirectionalLight('#dfe8ff',0);CT.raio.position.set(-10,20,-10);gp.add(CT.raio);
 CT.raioL=new T.Group();let x=-6,y=20;const rm=new T.MeshBasicMaterial({color:'#eef4ff'});for(let i=0;i<9;i++){const nx=x+(sr()-.5)*2.4,ny=y-2.4;const L=Math.hypot(nx-x,ny-y);const s2=new T.Mesh(new T.CylinderGeometry(.06,.06,L,5),rm);s2.position.set((x+nx)/2,(y+ny)/2,-28);s2.rotation.z=Math.atan2(nx-x,y-ny);CT.raioL.add(s2);x=nx;y=ny}CT.raioL.visible=false;gp.add(CT.raioL);
 const hemi=new T.HemisphereLight('#6a80b0','#0a1420',.7);gp.add(hemi);const lu=dirL(gp,'#9ab0e0',.9,v3(6,12,6),v3(0,0,-4),14,2048);
 const holo=new T.SpotLight('#ffe8b0',2.0,20,.5,.6,1);holo.position.set(0,4.4,-3.4);holo.target.position.set(0,0,4);gp.add(holo,holo.target);
 return{nome:'Mar em tempestade à noite',ceu:'noite',bg:'#0e1a2e',fog:['#18263e',8,60],hemi,sol:lu,expo:.75,realce:{dofB:.2,refl:.25,bloom:.5,lim:.75},
  upd(t){const A=SH.amp!=null?SH.amp:1;CT.mar.ondas(t,A,SH.onda?{z:lp(-18,-4,CV.V04.f(cl01((t-.1)/1.4))),h:SH.onda*CV.V04.f(cl01((t-.1)/1.2)),w:3}:null);
   if(!SH.viraT){CT.reb.rotation.z=Math.sin(t*1.4)*.12*A;CT.reb.rotation.x=Math.sin(t*1.1)*.08*A;CT.reb.position.y=.2+Math.sin(t*1.3)*.25*A}
   CT.chuva.forEach((c,i)=>{c.visible=A>.6;c.material.map.offset.y=(t*(2+i*.3))%1});
   const fl=SH.raios?((t*1.7)%2.3<.12||((t*1.7)%2.3>.3&&(t*1.7)%2.3<.36)):false;CT.raio.intensity=fl?3:0;CT.raioL.visible=fl}}});

/* ---------- CEN-140: cabine do rebocador (de pé ou de ponta-cabeça, com água) ---------- */
mkEnv('cabineF',gp=>{CT.cab=new T.Group();const W=3.2,H=2.6,D=3.6;const pm=std({map:rep(TXC.chapa,2,1),roughness:.6}),mad=std({map:rep(TXC.madeira,1,1),color:'#a8784a',roughness:.6});
 const ch=box(W,.1,D,std({color:'#5a6a5a',roughness:.8}),0,-H/2,0,CT.cab);const te=box(W,.1,D,pm,0,H/2,0,CT.cab);
 box(W,H,.1,pm,0,0,-D/2,CT.cab);[-1,1].forEach(k=>box(.1,H,D,pm,k*W/2,0,0,CT.cab));
 /* beliche, mesinha, pia com espelho, porta, escotilha */
 box(.9,.12,2.0,mad,-W/2+.5,-H/2+.5,-.6,CT.cab);box(.8,.14,1.9,std({color:'#2F6FB0'}),-W/2+.5,-H/2+.62,-.6,CT.cab);box(.9,.12,2.0,mad,-W/2+.5,-H/2+1.6,-.6,CT.cab);box(.8,.14,1.9,std({color:'#E0303A'}),-W/2+.5,-H/2+1.72,-.6,CT.cab);
 box(.8,.06,.6,mad,.9,-H/2+.8,-1.2,CT.cab);cyl(.04,.04,.8,std({color:'#555'}),.9,-H/2+.4,-1.2,CT.cab,6);
 box(.5,.12,.4,std({color:'#e8eef4',roughness:.2}),W/2-.32,-H/2+1.0,.6,CT.cab);box(.03,.5,.4,std({color:'#cfe6ff',metalness:.8,roughness:.05}),W/2-.06,-H/2+1.5,.6,CT.cab);
 box(.9,2.0,.06,std({color:'#8a6a4a'}),.6,-H/2+1.0,-D/2+.06,CT.cab);cyl(.04,.04,.06,std({color:'#c9a66a',metalness:.9}),.95,-H/2+1.0,-D/2+.1,CT.cab,8).rotation.x=PI/2;
 const esc=new T.Mesh(new T.TorusGeometry(.26,.05,8,20),std({color:'#c9a66a',metalness:.8,roughness:.3}));esc.rotation.y=PI/2;esc.position.set(-W/2+.06,.3,1.0);CT.cab.add(esc);const vj=new T.Mesh(new T.CircleGeometry(.24,20),new T.MeshBasicMaterial({color:'#0c1a30'}));vj.rotation.y=PI/2;vj.position.set(-W/2+.07,.3,1.0);CT.cab.add(vj);
 const lamp=box(.5,.06,.2,emis('#fff2c8',1.4),0,H/2-.08,0,CT.cab);CT.cabLuz=new T.PointLight('#ffe6b0',1.2,6,2);CT.cabLuz.position.set(0,H/2-.3,0);CT.cab.add(CT.cabLuz);
 [[-.9,-H/2+.2,-1.5,'#E0303A'],[-.5,-H/2+.15,-1.55,'#3EAA6E']].forEach(([x,y,z,c])=>box(.3,.3,.3,std({color:c}),x,y,z,CT.cab));
 CT.cab.position.set(0,H/2,-1.5);gp.add(sombraF(CT.cab));
 /* água: superfície que sobe, volume escuro por baixo */
 CT.agua=new T.Mesh(new T.PlaneGeometry(W-.15,D-.15,24,24),std({color:'#1a5a7a',transparent:true,opacity:.88,roughness:.1,metalness:.4,side:T.DoubleSide}));CT.agua.rotation.x=-PI/2;CT.agua.position.set(0,.05,-1.5);gp.add(CT.agua);
 CT.aguaV=new T.Mesh(new T.BoxGeometry(W-.16,1,D-.16),std({color:'#0e3a52',transparent:true,opacity:.6,depthWrite:false}));CT.aguaV.position.set(0,0,-1.5);gp.add(CT.aguaV);
 CT.bolha=new T.Mesh(new T.SphereGeometry(.7,24,16,0,PI*2,0,PI/2),std({color:'#dff2ff',transparent:true,opacity:.18,metalness:.9,roughness:.05,side:T.DoubleSide}));CT.bolha.position.set(1.0,2.2,-.6);CT.bolha.scale.set(1,.5,1);gp.add(CT.bolha);
 CT.bolhaG=glowSpr('#cfefff',1.8,0);CT.bolhaG.position.set(1.0,2.35,-.6);gp.add(CT.bolhaG);
 CT.bols=[];for(let i=0;i<30;i++){const m=new T.Mesh(new T.SphereGeometry(.03+sr()*.03,8,6),std({color:'#e8f8ff',transparent:true,opacity:.7,metalness:.6}));gp.add(m);CT.bols.push({m,x:(sr()-.5)*2.6,z:-1.5+(sr()-.5)*3,d:sr()})}
 CT.lanterna=glowSpr('#fff6c8',1.3,0);CT.lanterna.material.depthTest=false;gp.add(CT.lanterna);CT.lantL=new T.PointLight('#fff2c0',0,4,2);gp.add(CT.lantL);
 CT.rosto=new T.SpotLight('#9fc8e8',0,6,.5,.6,1);CT.rosto.position.set(1.6,2.6,1.2);gp.add(CT.rosto,CT.rosto.target);
 const fundo=new T.Mesh(new T.SphereGeometry(20,24,12),std({color:'#0c1a2a',side:T.BackSide}));gp.add(fundo);
 CT.cabHemi=new T.HemisphereLight('#fff0dc','#3a4a5a',.7);gp.add(CT.cabHemi);const lu=dirL(gp,'#fff2dc',.5,v3(2,5,5),v3(0,1,-1.5),6,1024);CT.cabSol=lu;
 return{nome:'Cabine do rebocador',bg:'#0c1a2a',hemi:CT.cabHemi,sol:lu,expo:.72,realce:{dofB:.2,refl:.2,bloom:.45,lim:.8}}});

/* ---------- CEN-141: fundo do mar ---------- */
mkEnv('fundo',gp=>{const ch=plane(60,60,bump(std({map:rep(TXC.areia,8,8),color:'#7aa8b8',roughness:.9}),.05),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 const cau=plane(60,60,new T.MeshBasicMaterial({map:rep(TXC.caust,6,6),transparent:true,opacity:.35,blending:T.AdditiveBlending,depthWrite:false}),gp);cau.rotation.x=-PI/2;cau.position.set(0,.02,-10);CT.caust=cau;
 for(let i=0;i<40;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.2+sr()*.6,0),std({color:['#4a5a6a','#5a6a72','#3a4a58'][i%3],roughness:.9,flatShading:true}));r.position.set((sr()-.5)*30,.1,-2-sr()*24);r.scale.y=.6;gp.add(sombraF(r))}
 CT.algas=[];for(let i=0;i<34;i++){const a=new T.Group();const hh=.8+sr()*1.4;for(let k=0;k<5;k++){const s2=new T.Mesh(new T.CylinderGeometry(.04,.06,hh/5,6),std({color:['#2E8A5A','#3EAA6E','#5a8a3a'][i%3],roughness:.8}));s2.position.y=hh/10+k*hh/5;a.add(s2)}a.position.set((sr()-.5)*24,0,-1-sr()*20);gp.add(a);CT.algas.push(a)}
 CT.peixes=[];for(let i=0;i<14;i++){const f=new T.Group();const c=['#F2C230','#E8742A','#9fd0ff'][i%3];const bd=new T.Mesh(new T.SphereGeometry(.14,10,8),std({color:c,roughness:.5}));bd.scale.set(1.6,1,.6);f.add(bd);const tl=new T.Mesh(new T.ConeGeometry(.1,.18,4),std({color:c}));tl.rotation.z=PI/2;tl.position.x=-.28;f.add(tl);f.position.set((sr()-.5)*14,1+sr()*4,-3-sr()*12);gp.add(f);CT.peixes.push({f,v:.3+sr()*.5,y:f.position.y,ph:sr()*7})}
 /* raios de luz lá de cima */
 for(let i=0;i<8;i++){const c=new T.Mesh(new T.CylinderGeometry(.3,1.4,18,12,1,true),new T.MeshBasicMaterial({color:'#9fe0ff',transparent:true,opacity:.07,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));c.position.set(-8+i*2.4+(sr()-.5),8,-6-sr()*10);c.rotation.z=.2;gp.add(c)}
 /* o rebocador virado no fundo */
 CT.rebF=rebocador();CT.rebF.position.set(.5,1.25,-7);CT.rebF.rotation.set(0,.5,PI*.55);gp.add(CT.rebF);
 CT.nuvem=[];for(let i=0;i<16;i++){const p=glowSpr('#c8b48a',1.2,0);p.material.blending=T.NormalBlending;gp.add(p);CT.nuvem.push({p,a:i/16*PI*2})}
 CT.bF=[];for(let i=0;i<40;i++){const m=new T.Mesh(new T.SphereGeometry(.05+sr()*.06,8,6),std({color:'#e8f8ff',transparent:true,opacity:.6,metalness:.6}));gp.add(m);CT.bF.push({m,x:(sr()-.5)*4,z:-7+(sr()-.5)*3,d:sr()})}
 CT.lantF=glowSpr('#fff6c8',1.0,0);gp.add(CT.lantF);CT.lantFL=new T.SpotLight('#fff2c0',0,12,.4,.5,1);gp.add(CT.lantFL,CT.lantFL.target);
 const hemi=new T.HemisphereLight('#5ac0e0','#0a2a3a',.9);gp.add(hemi);const lu=dirL(gp,'#9fe0ff',1.1,v3(3,14,4),v3(0,0,-6),16,2048);CT.fundoHemi=hemi;CT.fundoSol=lu;
 return{nome:'Fundo do mar',bg:'#11506a',fog:['#11506a',4,34],hemi,sol:lu,expo:.78,realce:{dofB:.3,refl:0,bloom:.45,lim:.78},
  upd(t){CT.caust.material.map.offset.set(t*.02,t*.015);CT.algas.forEach((a,i)=>{a.rotation.z=Math.sin(t*1.2+i)*.12;a.rotation.x=Math.cos(t+i)*.08});CT.peixes.forEach(o=>{o.f.position.x=((o.f.position.x+7+o.v/30)%14)-7;o.f.position.y=o.y+Math.sin(t*1.5+o.ph)*.1})}}});

/* ---------- CEN-145: mar calmo ao amanhecer ---------- */
mkEnv('amanhecer',gp=>{CT.mar2=mar(gp,'#ffc8a0',.35);const reb2=rebocador();reb2.position.set(-6,.1,-14);reb2.rotation.y=.9;gp.add(reb2);
 const sol=glowSpr('#ffd27a',8,1);sol.position.set(4,4,-50);gp.add(sol);
 const hemi=new T.HemisphereLight('#ffd8b8','#3a4a6a',.9);gp.add(hemi);const lu=dirL(gp,'#ffc890',1.6,v3(6,6,-14),v3(0,0,-2),14,2048);
 return{nome:'Mar calmo ao amanhecer',ceu:'alvorada',bg:'#f0b890',fog:['#f0c0a0',12,70],hemi,sol:lu,expo:.68,realce:{dofB:.2,refl:.35,bloom:.5,lim:.8},
  upd(t){CT.mar2.ondas(t,.35,null)}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const nivel=y=>{CT.agua.position.y=y;CT.aguaV.scale.y=Math.max(.01,y);CT.aguaV.position.y=y/2;CT.agua.visible=y>.02;CT.aguaV.visible=y>.02};
const reset=()=>{CT.cab.rotation.set(0,0,0);nivel(0);CT.bolha.visible=false;CT.bolhaG.material.opacity=0;CT.bols.forEach(b=>b.m.visible=false);CT.lanterna.material.opacity=0;CT.lantL.intensity=0;CT.rosto.intensity=0;
 CT.cabLuz.intensity=1.2;CT.cabHemi.intensity=.7;CT.cabSol.intensity=.5;
 CT.reb.rotation.set(0,0,0);CT.reb.position.set(0,.2,-4);CT.rebF.position.set(.5,1.25,-7);CT.rebF.rotation.set(0,.5,PI*.55);CT.nuvem.forEach(o=>o.p.material.opacity=0);CT.bF.forEach(b=>b.m.visible=false);CT.lantF.material.opacity=0;CT.lantFL.intensity=0;CT.fundoHemi.intensity=.9;CT.fundoSol.intensity=1.1};
const afundada=(esc)=>{CT.cab.rotation.z=PI;nivel(2.05);CT.bolha.visible=true;CT.cabLuz.intensity=0;CT.cabHemi.intensity=esc?.18:.45;CT.cabSol.intensity=esc?.05:.25};
const bolhasCab=t=>CT.bols.forEach(b=>{b.m.visible=true;const k=(t*.4+b.d)%1;b.m.position.set(b.x+Math.sin(t*3+b.d*9)*.05,k*2.0,b.z)});
Object.assign(FX,{
 limpa:{s(){reset()}},
 calmo:{s(){reset()}},
 madrugada:{s(){reset()}},
 ondaG:{s(){reset()}},
 vira:{s(){reset()},u(t){const k=CV.V08.f(cl01((t-.2)/.9));CT.reb.rotation.z=k*PI*.95;CT.reb.position.y=.2-k*1.1}},
 seca:{s(){reset()}},
 enche:{s(){reset();CT.cabLuz.intensity=.6},u(t){const k=CV.V08.f(cl01((t-.05)/.5));CT.cab.rotation.z=k*PI;const kk=CV.V05.f(cl01((t-.45)/Math.max(.6,SH.dur-.6)));nivel(kk*1.8);if(kk>0)bolhasCab(t);CT.cabLuz.intensity=t%0.5<.08?0:.8}},
 afundada:{s(){reset();afundada(false)},u(t){bolhasCab(t)}},
 bolhaAr:{s(){reset();afundada(false)},u(t){bolhasCab(t);CT.bolhaG.material.opacity=.4+.25*Math.sin(t*4);CT.bolha.material.opacity=.18+.08*Math.sin(t*3)}},
 escuro:{s(){reset();afundada(true);CT.rosto.intensity=1.2;CT.rosto.target.position.set(1.0,2.0,-.6)},u(t){bolhasCab(t)}},
 luzAgua:{s(){reset();afundada(true);CT.rosto.intensity=.8;CT.rosto.target.position.set(1.0,2.0,-.6)},u(t){const k=CV.V05.f(cl01((t-.2)/Math.max(.8,SH.dur)));CT.lanterna.material.opacity=.9*cl01(t/.4);CT.lanterna.position.set(lp(-1.2,.2,k),1.2+Math.sin(t*2)*.1,lp(-2.6,-1.0,k));CT.lantL.position.copy(CT.lanterna.position);CT.lantL.intensity=1.6}},
 resgate:{s(){reset();afundada(true);CT.lanterna.material.opacity=.9;CT.lanterna.position.set(.3,2.5,-.2);CT.lantL.position.set(.3,2.5,-.2);CT.lantL.intensity=2.2}},
 afunda:{s(){reset()},u(t){const k=CV.V05.f(cl01(t/Math.max(1,SH.dur)));CT.rebF.position.set(.5,lp(12,6,k),-7);CT.rebF.rotation.z=PI*.55+Math.sin(t*.8)*.08;CT.bF.forEach(b=>{b.m.visible=true;const kk=(t*.35+b.d)%1;b.m.position.set(b.x+.5,CT.rebF.position.y+kk*5,b.z)})}},
 pousa:{s(){reset()},u(t){const k=CV.V08.f(cl01((t-.1)/1.0));CT.rebF.position.set(.5,lp(5,1.25,k),-7);const kk=t-1.1;CT.nuvem.forEach(o=>{o.p.material.opacity=kk>0?Math.max(0,.7-kk*.25):0;const r=1.5+Math.max(0,kk)*1.5;o.p.position.set(.5+Math.cos(o.a)*r,.4+Math.max(0,kk)*.3,-7+Math.sin(o.a)*r*.6)})}},
 silencio:{s(){reset();CT.fundoHemi.intensity=.5;CT.fundoSol.intensity=.6},u(t){CT.bF.forEach(b=>{b.m.visible=true;const kk=(t*.15+b.d)%1;b.m.position.set(b.x+.5,1.6+kk*6,b.z)})}},
 lanternaLonge:{s(){reset();CT.fundoHemi.intensity=.45;CT.fundoSol.intensity=.5},u(t){const k=CV.V05.f(cl01(t/Math.max(1,SH.dur)));CT.lantF.material.opacity=.95;CT.lantF.position.set(lp(-9,-4,k),2.2+Math.sin(t*1.5)*.2,lp(-14,-9,k));CT.lantFL.intensity=2.5;CT.lantFL.position.copy(CT.lantF.position);CT.lantFL.target.position.set(.5,1,-7)}},
 mergLuz:{s(){reset();CT.fundoHemi.intensity=.55},u(t){CT.lantF.material.opacity=.95;const c=CB('merg');if(c){CT.lantF.position.set(c.x+.05,(c.y||0)+1.95,c.z+.1);CT.lantFL.intensity=2.5;CT.lantFL.position.copy(CT.lantF.position);CT.lantFL.target.position.set(.5,1,-7)}}},
 sobem:{s(){reset()},u(t){CT.bF.forEach(b=>{b.m.visible=true;const kk=(t*.4+b.d)%1;b.m.position.set(b.x,1+kk*7,b.z+4)})}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
