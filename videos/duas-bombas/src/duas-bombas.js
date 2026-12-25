/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Ele sobreviveu a duas bombas (biblioteca: CEN-133 rua japonesa, CEN-134 trem por dentro, CEN-135 escritório, CEN-136 jardim em paz) =================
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

/* ================= Cenários do roteiro 40 "Ele sobreviveu a duas bombas": CEN-133 rua japonesa dos anos 40, CEN-134 trem de época por dentro, CEN-135 escritório da fábrica, CEN-136 jardim em paz ================= */
const sombraD=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.tabuaD=cvs(512,512,(g,w,h)=>{for(let y=0;y<16;y++){const v=sr()*30;g.fillStyle=`rgb(${120+v},${84+v*.7},${54+v*.4})`;g.fillRect(0,y*32,w,32);g.fillStyle='rgba(50,30,14,.5)';g.fillRect(0,y*32,w,3)}for(let i=0;i<400;i++){g.strokeStyle='rgba(70,40,18,.18)';const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+30,y+sr()*2);g.stroke()}});
TXC.terraD=cvs(512,512,(g,w,h)=>{g.fillStyle='#b8a080';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){const v=sr()*40;g.fillStyle=`rgba(${120+v},${100+v},${70+v},.5)`;g.fillRect(sr()*w,sr()*h,3,3)}});
TXC.shoji=cvs(256,256,(g,w,h)=>{g.fillStyle='#f4ecd8';g.fillRect(0,0,w,h);g.strokeStyle='#6a4a2e';g.lineWidth=8;for(let x=0;x<=w;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}for(let y=0;y<=h;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}});
TXC.paisagem=cvs(1024,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#a8d0f0');gr.addColorStop(.55,'#e0eef8');gr.addColorStop(.56,'#7aa860');gr.addColorStop(1,'#4a7a3a');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<8;i++){g.fillStyle=['#6a8aa8','#7a9ab8'][i%2];g.beginPath();const x=i*140;g.moveTo(x-80,140);g.lineTo(x+40,60+sr()*30);g.lineTo(x+160,140);g.fill()}for(let i=0;i<40;i++){g.fillStyle='#3a6a2e';g.beginPath();g.arc(sr()*w,150+sr()*20,10+sr()*14,0,7);g.fill()}for(let i=0;i<10;i++){g.fillStyle='#d8c8a8';g.fillRect(sr()*w,170+sr()*30,30,18);g.fillStyle='#5a3a2a';g.fillRect(0,0,0,0)}});
TXC.planta=cvs(512,384,(g,w,h)=>{g.fillStyle='#2a5a9a';g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=3;g.beginPath();g.moveTo(40,250);g.lineTo(420,250);g.quadraticCurveTo(480,250,470,200);g.lineTo(60,200);g.closePath();g.stroke();g.strokeRect(180,140,140,60);g.strokeRect(220,100,60,40);for(let x=60;x<460;x+=40){g.beginPath();g.moveTo(x,200);g.lineTo(x,250);g.stroke()}g.lineWidth=1;g.strokeStyle='rgba(255,255,255,.3)';for(let x=0;x<w;x+=32){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}for(let y=0;y<h;y+=32){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}});
function casaJ(gp,x,z,r,ry){const c=new T.Group();const mad=std({map:rep(TXC.tabuaD,1,1),roughness:.8});box(3,2.2,2.6,mad,0,1.1,0,c);for(let i=0;i<3;i++)box(.8,1.4,.04,std({map:TXC.shoji,roughness:.7}),-1+i*1,1.2,1.32,c);
 const tel=new T.Mesh(new T.CylinderGeometry(.01,2.4,1.1,4,1),std({color:'#3a3a44',roughness:.6}));tel.rotation.y=PI/4;tel.scale.set(1.35,1,1.15);tel.position.y=2.75;c.add(tel);box(3.6,.08,3.2,std({color:'#2e2e36'}),0,2.25,0,c);
 c.scale.setScalar(r);c.position.set(x,0,z);c.rotation.y=ry||0;gp.add(sombraD(c));return c}
function poste(gp,x,z){cyl(.07,.09,5,std({color:'#5a4030'}),x,2.5,z,gp,6);box(1.0,.06,.06,std({color:'#5a4030'}),x,4.6,z,gp)}
function pombas(gp,n){const L=[];for(let i=0;i<n;i++){const p=new T.Group();const cor=std({color:'#f4f4f0',roughness:.6});const b=new T.Mesh(new T.SphereGeometry(.12,10,8),cor);b.scale.set(1,.8,1.6);p.add(b);[-1,1].forEach(k=>{const w=new T.Mesh(new T.PlaneGeometry(.3,.14),new T.MeshStandardMaterial({color:'#ffffff',side:T.DoubleSide}));w.position.x=k*.16;p.add(w)});p.userData={a:sr()*6,r:2+sr()*4,h:2+sr()*3,v:.4+sr()*.4};gp.add(p);L.push(p)}return L}

/* ---------- CEN-133: rua de cidade japonesa dos anos 40 ---------- */
mkEnv('ruaJ',gp=>{const ch=plane(80,80,bump(std({map:rep(TXC.terraD,10,10),roughness:.95}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 [-1,1].forEach(k=>{for(let i=0;i<9;i++)casaJ(gp,k*(4.6+sr()*.6),6-i*4,1+sr()*.2,k>0?-PI/2:PI/2);for(let i=0;i<5;i++)poste(gp,k*2.8,4-i*8)});
 box(.08,.08,80,std({color:'#8a8e96',metalness:.7,roughness:.3}),-.5,.04,-10,gp);box(.08,.08,80,std({color:'#8a8e96',metalness:.7,roughness:.3}),.5,.04,-10,gp);
 CT.bonde=new T.Group();box(2.0,2.2,5,std({color:'#c8a040',roughness:.5}),0,1.5,0,CT.bonde);box(2.04,.6,5.04,std({color:'#3a6a4a',roughness:.5}),0,.6,0,CT.bonde);for(let j=0;j<5;j++)[-1,1].forEach(k=>box(.03,.6,.7,std({color:'#cfe4f0',roughness:.1,metalness:.3}),k*1.01,1.9,-1.8+j*.9,CT.bonde));box(2.1,.1,5.1,std({color:'#5a4a3a'}),0,2.65,0,CT.bonde);CT.bonde.position.set(0,0,-14);gp.add(sombraD(CT.bonde));
 for(let i=0;i<8;i++){const a=new T.Group();cyl(.12,.16,2.2,std({color:'#5a3a24'}),0,1.1,0,a,8);const f=new T.Mesh(new T.IcosahedronGeometry(1.1,0),std({color:['#4E8A3A','#5a9a44'][i%2],flatShading:true,roughness:.9}));f.position.y=2.6;a.add(f);a.position.set((i%2?1:-1)*(7.5+sr()),0,4-i*5);gp.add(sombraD(a))}
 CT.poeiraJ=[];for(let i=0;i<40;i++){const p=glowSpr('#c8b8a0',.8,0);p.material.blending=T.NormalBlending;gp.add(p);CT.poeiraJ.push({p,x:(sr()-.5)*8,z:-sr()*12+2,v:.2+sr()*.5})}
 const hemi=new T.HemisphereLight('#fff4e0','#7a6a50',.85);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.9,v3(-8,16,8),v3(0,0,-4),20,2048);CT.hemiJ=hemi;CT.solJ=lu;
 return{nome:'Rua japonesa dos anos 40',ceu:'dia',bg:'#a8d0f0',fog:['#e0e8f0',30,150],hemi,sol:lu,expo:.58,realce:{dofB:.25,refl:.1,bloom:.35,lim:.86},
  upd(t){CT.poeiraJ.forEach(o=>{o.p.position.set(o.x+Math.sin(t*o.v+o.z)*.3,.3+((t*o.v*.5+o.z*.1)%2),o.z)})}}});

/* ---------- CEN-134: trem de época por dentro ---------- */
mkEnv('tremD',gp=>{const mad=std({map:rep(TXC.tabuaD,2,6),roughness:.75});const pi=plane(3.2,14,mad,gp);pi.rotation.x=-PI/2;pi.position.z=-4;
 [-1,1].forEach(k=>{const pa=box(.1,2.6,14,std({color:'#5a7a5a',roughness:.7}),k*1.6,1.3,-4,gp);for(let i=0;i<6;i++){box(.12,.8,1.3,std({color:'#cfe4f0',transparent:true,opacity:.25,roughness:.05}),k*1.58,1.55,1-i*2.0,gp)}
  for(let i=0;i<6;i++){const b=new T.Group();box(1.1,.1,.6,mad,0,.5,0,b);box(1.1,.8,.08,mad,0,.95,-.28,b);b.position.set(k*.95,0,1-i*2.0);gp.add(sombraD(b))}});
 box(3.2,.1,14,std({color:'#e8e0c8'}),0,2.6,-4,gp);for(let i=0;i<4;i++){const l=new T.Mesh(new T.SphereGeometry(.1,10,8),std({color:'#fff0c0',emissive:'#ffd890',emissiveIntensity:1.2}));l.position.set(0,2.5,1-i*3.5);gp.add(l)}
 CT.pais=[];[-1,1].forEach(k=>{const p=plane(40,4,std({map:rep(TXC.paisagem,3,1),emissive:'#ffffff',emissiveMap:TXC.paisagem,emissiveIntensity:.5}),gp);p.rotation.y=k*-PI/2;p.position.set(k*3.5,1.6,-4);CT.pais.push(p)});
 const hemi=new T.HemisphereLight('#fff4e0','#5a4a3a',.9);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.4,v3(-6,8,2),v3(0,0,-4),10,2048);
 return{nome:'Trem de época por dentro',ceu:'dia',bg:'#c8d8e0',fog:['#d8e0e0',20,80],hemi,sol:lu,expo:.58,realce:{dofB:.3,refl:.15,bloom:.4,lim:.84},
  upd(t){CT.pais.forEach(p=>{p.material.map.offset.x=(t*.25)%1;p.material.emissiveMap=p.material.map})}}});

/* ---------- CEN-135: escritório da fábrica ---------- */
mkEnv('escrit',gp=>{const pi=plane(14,14,std({map:rep(TXC.tabuaD,4,4),roughness:.7}),gp);pi.rotation.x=-PI/2;pi.position.z=-3;
 box(14,3.4,.2,std({color:'#e8dcc0',roughness:.85}),0,1.7,-5,gp);[-1,1].forEach(k=>box(.2,3.4,10,std({color:'#e0d4b8',roughness:.85}),k*4.5,1.7,-1,gp));box(14,.1,10,std({color:'#f0e8d8'}),0,3.4,-1,gp);
 CT.janE=box(3.6,1.8,.05,std({color:'#bfe0f4',emissive:'#bfe0f4',emissiveIntensity:.6,roughness:.1}),0,1.9,-4.88,gp);[-1.8,0,1.8].forEach(x=>box(.1,1.9,.1,std({color:'#6a4a2e'}),x,1.9,-4.85,gp));box(3.8,.1,.12,std({color:'#6a4a2e'}),0,1.9,-4.85,gp);
 const porto=plane(30,8,std({map:rep(TXC.paisagem,1,1),emissive:'#ffffff',emissiveMap:TXC.paisagem,emissiveIntensity:.6}),gp);porto.position.set(0,2,-9);
 const mesa=new T.Group();const m2=std({color:'#7a4e2c',roughness:.6});box(2.2,.08,1.1,m2,0,.8,0,mesa);[-1,1].forEach(x=>[-1,1].forEach(z=>box(.07,.8,.07,m2,x*1.0,.4,z*.48,mesa)));const pl=plane(.9,.65,std({map:TXC.planta,roughness:.8}),mesa);pl.rotation.x=-PI/2;pl.position.set(-.3,.85,0);
 const rolo=cyl(.06,.06,.9,std({color:'#e8e0c8'}),.6,.88,.2,mesa,10);rolo.rotation.z=PI/2;box(.4,.25,.3,std({color:'#3a3a3a'}),.75,.95,-.3,mesa);mesa.position.set(0,0,-2.2);gp.add(sombraD(mesa));
 [[-3.4,-4],[3.4,-4]].forEach(([x,z])=>{const e=new T.Group();box(1.0,2.2,.4,std({color:'#6a4a2e'}),0,1.1,0,e);for(let i=0;i<4;i++)box(.9,.04,.36,std({color:'#5a3a22'}),0,.4+i*.5,0,e);for(let i=0;i<10;i++)box(.07,.36,.25,std({color:['#8a2a2a','#2a4a8a','#3a6a3a'][i%3]}),-.4+i*.09,.6+Math.floor(i/5)*.5,0,e);e.position.set(x,0,z);gp.add(sombraD(e))});
 CT.planta=box(.3,.5,.3,std({color:'#8a5a32'}),-3.6,.25,-1,gp);const fo=new T.Mesh(new T.IcosahedronGeometry(.45,0),std({color:'#4E8A3A',flatShading:true}));fo.position.set(-3.6,.8,-1);gp.add(fo);
 const hemi=new T.HemisphereLight('#fff4e0','#6a5a44',.85);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.6,v3(2,8,-12),v3(0,0,-1),10,2048);CT.hemiE=hemi;CT.solE=lu;
 return{nome:'Escritório da fábrica',ceu:'dia',bg:'#d8e4ec',fog:['#e8e8e0',20,80],hemi,sol:lu,expo:.58,realce:{dofB:.3,refl:.15,bloom:.4,lim:.84}}});

/* ---------- CEN-136: jardim em paz ---------- */
mkEnv('jardim',gp=>{const ch=plane(80,80,bump(std({map:rep(TXC.chaoMata||TXC.terraD,10,10),color:'#9ac070',roughness:.9}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 const tri=plane(2,40,std({map:rep(TXC.terraD,1,16),roughness:.95}),gp);tri.rotation.x=-PI/2;tri.position.set(0,.02,-10);
 for(let i=0;i<14;i++){const a=new T.Group();cyl(.14,.2,2.4,std({color:'#5a3a24'}),0,1.2,0,a,8);for(let j=0;j<4;j++){const f=new T.Mesh(new T.IcosahedronGeometry(.9,0),std({color:['#F0B8C8','#E8A0B8','#F4C8D4','#5a9a44'][j],flatShading:true,roughness:.9}));f.position.set((sr()-.5)*1.4,2.6+sr()*.6,(sr()-.5)*1.4);a.add(f)}a.position.set((i%2?1:-1)*(2.4+sr()*3),0,4-i*3);gp.add(sombraD(a))}
 const sino=new T.Group();[-.7,.7].forEach(x=>cyl(.08,.08,2.6,std({color:'#7a3a2a'}),x,1.3,0,sino,8));box(1.8,.12,.2,std({color:'#7a3a2a'}),0,2.6,0,sino);const sn=new T.Mesh(new T.CylinderGeometry(.18,.32,.5,16,1,true),std({color:'#b08840',metalness:.8,roughness:.3,side:T.DoubleSide}));sn.position.y=2.2;sino.add(sn);sino.position.set(1.6,0,-5);gp.add(sombraD(sino));
 const banco=new T.Group();box(1.6,.08,.45,std({color:'#8a5a32'}),0,.45,0,banco);[-.7,.7].forEach(x=>box(.08,.45,.4,std({color:'#5a3a22'}),x,.22,0,banco));banco.position.set(-1.4,0,-2);gp.add(sombraD(banco));
 CT.pombas=pombas(gp,10);CT.petalas=[];for(let i=0;i<40;i++){const p=new T.Mesh(new T.CircleGeometry(.05,6),new T.MeshBasicMaterial({color:'#F8C8D8',side:T.DoubleSide}));p.userData={x:(sr()-.5)*8,z:-sr()*10+2,y0:sr()*4,v:.3+sr()*.3};gp.add(p);CT.petalas.push(p)}
 const hemi=new T.HemisphereLight('#fff0d8','#6a7a4a',.85);gp.add(hemi);const lu=dirL(gp,'#ffd8a0',1.8,v3(10,10,6),v3(0,0,-4),20,2048);
 return{nome:'Jardim em paz',ceu:'alvorada',bg:'#f8d8b8',fog:['#f8e0c8',30,150],hemi,sol:lu,expo:.6,realce:{dofB:.3,refl:.1,bloom:.5,lim:.82},
  upd(t){CT.pombas.forEach(p=>{const u=p.userData;const a=u.a+t*u.v;p.position.set(Math.cos(a)*u.r,u.h+Math.sin(t*1.3+u.a)*.4+(SH.voa?t*.8:0),-5+Math.sin(a)*u.r);p.rotation.y=-a;p.children.forEach((w,k)=>{if(k)w.rotation.z=(k===1?1:-1)*Math.sin(t*12+u.a)*.7})});
   CT.petalas.forEach(p=>{const u=p.userData;p.position.set(u.x+Math.sin(t+u.z)*.4,4-((t*u.v+u.y0)%4),u.z);p.rotation.set(t*2+u.x,t*1.5,0)})}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const claraoM=new T.Mesh(new T.PlaneGeometry(4,4),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthTest:false,depthWrite:false,toneMapped:false}));claraoM.renderOrder=999;claraoM.frustumCulled=false;cam.add(claraoM);claraoM.position.set(0,0,-.3);if(!cam.parent)S.add(cam);const clarao={style:{set opacity(v){claraoM.material.opacity=+v;claraoM.visible=v>0}}};
const rstF=()=>{clarao.style.opacity=0;CT.bonde.position.z=-14;CT.poeiraJ.forEach(o=>o.p.material.opacity=0);CT.hemiJ.intensity=.85;CT.solJ.intensity=1.9;CT.solJ.color.set('#fff0d0');CT.janE.material.emissiveIntensity=.6};
const flash=(t,t0)=>{const k=t-t0;clarao.style.opacity=k<0?0:(k<.12?k/.12:Math.max(0,1-CV.V03.f(cl01((k-.12)/1.2))))};
Object.assign(FX,{
 limpa:{s(){rstF()}},
 bonde:{s(){rstF()},u(t){CT.bonde.position.z=-14+t*1.2}},
 clarao:{s(){rstF()},u(t){flash(t,tR('fl'))}},
 claraoRua:{s(){rstF()},u(t){const t0=tR('fl');flash(t,t0);if(t>t0){CT.solJ.intensity=4;CT.solJ.color.set('#ffffff')}}},
 poeira:{s(){rstF();CT.hemiJ.intensity=.55;CT.solJ.intensity=.8;CT.solJ.color.set('#d8b890');CT.poeiraJ.forEach(o=>o.p.material.opacity=.45)}},
 janela:{s(){rstF()},u(t){const t0=tR('fl');flash(t,t0);CT.janE.material.emissiveIntensity=t>t0-.2?.6+Math.min(8,(t-t0+.2)*30):.6}},
 voa:{s(){rstF()}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
