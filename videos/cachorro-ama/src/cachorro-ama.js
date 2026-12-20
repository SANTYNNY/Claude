/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Raspar o cachorro no calor? (biblioteca: CEN-71 a CEN-74) =================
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

/* ---------- CEN-71: pet shop de banho e tosa ---------- */
mkEnv('petshop',gp=>{
 const piso=plane(14,12,std({map:rep(TXC.piso,4,4),color:'#c4bcb0',roughness:.22,metalness:.08}),gp);piso.rotation.x=-PI/2;piso.position.z=-1;
 const azM=bump(std({map:rep(TXC.azulejo,4,1),roughness:.25}),.01),pdM=std({map:rep(TXC.parede,3,1),color:'#F7B98A',roughness:.9});
 [[0,-4,0,14],[-5,-1,PI/2,12],[5,-1,-PI/2,12]].forEach(([x,z,r,w])=>{const a=plane(w,1.4,azM,gp);a.position.set(x,.7,z);a.rotation.y=r;const b=plane(w,2.8,pdM,gp);b.position.set(x,2.8,z);b.rotation.y=r;box(w,.08,.06,std({color:'#1E6E78'}),x,1.42,z,gp).rotation.y=r});
 const teto=plane(14,12,std({color:'#d9cbb8',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,4.2,-1);
 /* mesa de tosa inox (o cachorro fica em cima, y = 0,9) */
 const inox=std({color:'#c9d0d6',roughness:.18,metalness:.85});
 box(1.9,.08,.9,inox,0,.86,-1.3,gp);box(1.8,.02,.8,std({color:'#3a3d44',roughness:.6}),0,.91,-1.3,gp);[[-.8,-1.65],[.8,-1.65],[-.8,-.95],[.8,-.95]].forEach(([x,z])=>cyl(.035,.035,.84,inox,x,.42,z,gp,8));
 /* braço com laço de tosa e secador */
 beam(v3(.85,.9,-1.7),v3(.85,2.3,-1.7),.03,inox,gp);beam(v3(.85,2.3,-1.7),v3(.2,2.3,-1.5),.03,inox,gp);
 const sec=new T.Group();cyl(.16,.16,.5,std({color:'#E0303A',roughness:.35}),0,0,0,sec,20).rotation.z=PI/2;cyl(.09,.13,.25,std({color:'#2b2b2e'}),.35,0,0,sec,16).rotation.z=PI/2;sec.position.set(-1.6,2.6,-2.6);sec.rotation.y=.5;gp.add(sombra(sec));
 /* banheira inox no fundo, à esquerda, com chuveirinho */
 const ban=new T.Group();box(2,.9,1,inox,0,.45,0,ban);box(1.8,.1,.8,std({color:'#7fb8d6',roughness:.05,metalness:.2,transparent:true,opacity:.8}),0,.82,0,ban);cyl(.03,.03,.9,inox,.7,1.3,-.4,ban,8);cyl(.1,.06,.12,inox,.7,1.8,-.3,ban,12);ban.position.set(-3.2,0,-3.3);gp.add(sombra(ban));
 /* prateleiras cheias de frascos coloridos (parede direita) */
 const cs=['#E0303A','#2F8FD0','#F2C230','#3EAA6E','#E86AA8','#8A5AC8','#FF8A3A','#1E6E78'];
 [1.2,1.8,2.4].forEach((y,k)=>{box(.4,.05,3.6,std({color:'#8a5e38',roughness:.6}),4.75,y,-1.6,gp);for(let i=0;i<14;i++){const c=cs[(i+k*3)%8],h=.2+sr()*.16;cyl(.055,.06,h,std({color:c,roughness:.3}),4.72,y+.025+h/2,-3.2+i*.24,gp,10);cyl(.025,.025,.05,std({color:'#f2f0ea'}),4.72,y+.05+h,-3.2+i*.24,gp,8)}});
 /* espelho redondo e quadro de cachorros na parede do fundo */
 const esp=new T.Mesh(new T.CircleGeometry(.7,40),std({color:'#cfe3f0',roughness:.05,metalness:.9}));esp.position.set(-1.2,2.5,-3.96);gp.add(esp);const ar=new T.Mesh(new T.TorusGeometry(.72,.06,10,40),std({color:'#F2C230',roughness:.4}));ar.position.copy(esp.position);gp.add(ar);
 /* letreiro de neon "BANHO & TOSA" */
 const nl=textPlane('BANHO & TOSA',2.6,.55,{bg:'#1a1424',fg:'#FF6FB0',border:'#FF6FB0',cast:false,W:1024,fs:150});nl.material.emissive=new T.Color('#ff5fa8');nl.material.emissiveMap=nl.material.map;nl.material.emissiveIntensity=.9;nl.position.set(1.4,3.4,-3.95);gp.add(nl);
 const gl=glowSpr('#FF6FB0',3.4,.35);gl.position.set(1.4,3.4,-3.8);gp.add(gl);
 /* janela à direita do fundo, com céu e feixe de sol */
 box(1.6,1.5,.05,std({color:'#ffffff',emissive:'#fff6e0',emissiveIntensity:1.1}),3.4,2.6,-3.98,gp);[[3.4,2.6,1.7,.08],[3.4,3.37,1.7,.08],[3.4,1.83,1.7,.08]].forEach(([x,y,w,h])=>box(w,h,.1,std({color:'#f2f0ea'}),x,y,-3.95,gp));box(.08,1.6,.1,std({color:'#f2f0ea'}),3.4,2.6,-3.95,gp);
 feixe(gp,v3(3.4,2.6,-3.9),v3(1.6,0,-.6),.7,1.3,'#FFE2B0',.12);
 /* luminárias pendentes quentes */
 [-1.4,1.4].forEach(x=>{beam(v3(x,4.2,-1.3),v3(x,3.4,-1.3),.01,std({color:'#222'}),gp);cyl(.06,.32,.3,std({color:'#1E6E78',roughness:.4}),x,3.3,-1.3,gp,20);const b=new T.Mesh(new T.SphereGeometry(.1,12,8),emis('#FFD58A',3));b.position.set(x,3.18,-1.3);gp.add(b);const s=glowSpr('#FFC86A',1.2,.5);s.position.set(x,3.15,-1.3);gp.add(s)});
 const pl=new T.SpotLight('#FFD9A0',2.2,9,PI/3,.5,1);pl.position.set(0,3.6,-.6);pl.target.position.set(0,.9,-1.3);pl.castShadow=true;pl.shadow.mapSize.set(2048,2048);gp.add(pl,pl.target);
 /* toalhas empilhadas, vasos de planta, potinhos de petisco */
 ['#F2C230','#2F8FD0','#E86AA8','#3EAA6E'].forEach((c,i)=>box(.6,.1,.4,std({color:c,roughness:1}),-4.4,.05+i*.1,-.4,gp));
 const vaso=(x,z)=>{cyl(.22,.16,.4,std({color:'#C8642C',roughness:.8}),x,.2,z,gp,14);for(let i=0;i<7;i++){const f=new T.Mesh(new T.SphereGeometry(.22,10,8),std({color:i%2?'#3E8A3E':'#4FA24A',roughness:.9}));f.scale.set(.6,1.3,.6);f.position.set(x+(sr()-.5)*.3,.6+sr()*.3,z+(sr()-.5)*.3);f.rotation.z=(sr()-.5)*.8;f.castShadow=true;gp.add(f)}};vaso(-4.4,-3.4);vaso(2.2,-3.6);
 /* pegadas de pata no chão (decalque) */
 const pm=new T.MeshStandardMaterial({map:TXC.pata,transparent:true,depthWrite:false,roughness:.8});for(let i=0;i<6;i++){const p=new T.Mesh(new T.PlaneGeometry(.22,.22),pm);p.rotation.set(-PI/2,0,.3);p.position.set(-1.8+i*.42,.005,.8-i*.25+(i%2)*.15);gp.add(p)}
 /* placas da cena */
 CT.excecao=reg(placa('EXCEÇÃO',1.6,.5,{bg:'#FFD21F',fg:'#231819',border:'#231819'}));CT.excecao.position.set(0,2.75,-1.0);gp.add(CT.excecao);
 CT.proibido=reg(placa('PROIBIDO?',1.0,.32,{bg:'#E0303A',fg:'#ffffff',border:'#231819'}));CT.proibido.position.set(.2,2.3,-.5);gp.add(CT.proibido);
 CT.nao=reg(placa('NÃO!',.6,.32,{bg:'#3EAA6E',fg:'#ffffff',border:'#231819'}));CT.nao.position.set(.15,2.32,-.5);gp.add(CT.nao);
 CT.timeTosa=reg(placa('TIME TOSA',1.0,.32,{bg:'#F1BFAF',fg:'#231819',border:'#231819'}));CT.timeTosa.position.set(-.55,1.95,.3);gp.add(CT.timeTosa);
 CT.timePel=reg(placa('TIME PELÚCIA',1.0,.32,{bg:'#F2B25E',fg:'#231819',border:'#231819'}));CT.timePel.position.set(.55,1.95,.3);gp.add(CT.timePel);
 /* tufos de pelo caindo da mesa (FX) */
 CT.tufos=[];const tm=std({color:'#F2B25E',roughness:1});for(let i=0;i<40;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.05+sr()*.04,0),tm);m.visible=false;m.castShadow=true;gp.add(m);CT.tufos.push({m,x:(sr()-.5)*1.2,z:-1.3+(sr()-.5)*.5,v:.5+sr(),d:sr()*.8,r:sr()*6})}
 const hemi=new T.HemisphereLight('#fff4e6','#6a5a4a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d8',1.2,v3(4,8,-8),v3(0,0,-1),10,2048);
 gp.traverse(o=>{if(o.isMesh&&!(o.geometry.type==='PlaneGeometry'||o.geometry.type==='CircleGeometry')&&!o.material.transparent&&!o.material.emissiveIntensity)o.castShadow=o.receiveShadow=true;else if(o.isMesh)o.receiveShadow=!o.material.transparent});
 return{nome:'Pet shop de banho e tosa',bg:'#20262a',janela:true,hemi,sol:lu,expo:.58,realce:{dofB:.35,refl:.05,bloom:.3}}});

/* ---------- CEN-72: calçada com sol forte ---------- */
mkEnv('calcada',gp=>{
 const rua=plane(40,200,bump(std({map:rep(TXC.asfalto,8,40),roughness:.75}),.02),gp);rua.rotation.x=-PI/2;rua.position.set(-6,0,-60);
 [0,-1].forEach(k=>{for(let i=0;i<30;i++)box(.18,.01,1.6,std({color:'#F2C230',roughness:.6}),-6+k*.4,.005,8-i*4,gp)});
 const cal=plane(5,200,bump(std({map:rep(TXC.calcada,2,80),roughness:.8}),.02),gp);cal.rotation.x=-PI/2;cal.position.set(.5,.12,-60);box(.2,.14,200,std({color:'#bdb6a8',roughness:.8}),-2.05,.07,-60,gp);
 /* casas coloridas lado a lado, com portas, janelas, telhados e muros */
 const cores=['#F2C230','#E86A5A','#5AAAD8','#8AC86A','#F2A65A','#B48AD8'];
 for(let i=0;i<12;i++){const c=new T.Group(),w=4+sr()*1.5,h=3.2+sr()*1.6,z=4-i*5.6;box(w,h,4,std({color:cores[i%6],roughness:.85}),0,h/2,0,c);
  const tel=new T.Mesh(new T.ConeGeometry(w*.75,1.4,4),std({color:'#B0502E',roughness:.8}));tel.rotation.y=PI/4;tel.scale.z=.7;tel.position.y=h+.7;c.add(tel);
  box(.9,1.8,.06,std({color:'#5a3a22',roughness:.6}),-w*.25,.9,-2.02,c);[[w*.2,1.7],[w*.2,h-.8]].forEach(([x,y])=>{if(y<1.4)return;box(1.0,.8,.06,std({color:'#26314d',roughness:.1,metalness:.6}),x,y,-2.02,c);box(1.15,.1,.1,std({color:'#f2f0ea'}),x,y-.45,-2.05,c)});
  c.rotation.y=PI;c.position.set(5.6+w/2,0,z);gp.add(sombra(c));
  box(.2,1.0,5.4,std({color:'#f2ead8',roughness:.9}),3.1,.5,z,gp)}
 /* árvores na calçada e poste */
 const arv=(x,z,s)=>{cyl(.12*s,.18*s,2.6*s,std({color:'#6a4a2a',roughness:.9}),x,1.3*s,z,gp,8);for(let i=0;i<6;i++){const m=new T.Mesh(new T.IcosahedronGeometry((.9+sr()*.5)*s,1),std({color:sr()<.5?'#4FA24A':'#3E8A3E',roughness:.9}));m.position.set(x+(sr()-.5)*1.4*s,(2.8+sr()*1.1)*s,z+(sr()-.5)*1.4*s);m.castShadow=true;gp.add(m)}};
 [[1.8,-3,1],[1.9,-13,1.1],[1.8,-24,1],[1.9,-36,1.2],[-14,-20,1.4],[-14,-6,1.2]].forEach(a=>arv(...a));
 cyl(.07,.09,5,std({color:'#3a3d44',metalness:.6,roughness:.4}),-1.6,2.5,-7,gp,8);box(.8,.12,.3,std({color:'#3a3d44',metalness:.6}),-1.3,5,-7,gp);
 /* carro estacionado */
 const car=new T.Group();box(3.8,.9,1.7,std({color:'#2F8FD0',roughness:.25,metalness:.4}),0,.65,0,car);box(2.2,.7,1.5,std({color:'#26314d',roughness:.05,metalness:.7}),-.2,1.4,0,car);[[-1.2,.85],[1.2,.85],[-1.2,-.85],[1.2,-.85]].forEach(([x,z])=>{const r=cyl(.34,.34,.24,std({color:'#1b1b1e'}),x,.34,z,car,16);r.rotation.x=PI/2});
 car.rotation.y=PI/2;car.position.set(-3.4,0,-11);gp.add(sombra(car));
 /* isopor (FX "isopor"): caixa branca de isopor com tampa e etiqueta */
 const iso=new T.Group();const isoM=bump(std({map:cvs(256,256,(g,w,h)=>{g.fillStyle='#f6f6f2';g.fillRect(0,0,w,h);for(let i=0;i<1600;i++){g.fillStyle='rgba(180,180,170,.35)';g.beginPath();g.arc(sr()*w,sr()*h,2+sr()*2,0,7);g.fill()}}),roughness:.95}),.04);
 box(1.1,.7,.7,isoM,0,.35,0,iso);box(1.16,.16,.76,isoM,0,.78,0,iso);const et=textPlane('ISOPOR',.8,.24,{bg:'#2F8FD0',fg:'#ffffff',border:'#231819',cast:false,W:1024,fs:220});et.position.set(0,.4,.36);iso.add(et);
 iso.position.set(1.0,.12,-2.4);iso.rotation.y=-.3;iso.visible=false;gp.add(sombra(iso));CT.iso=iso;
 CT.igual=reg(placa('PELO = ISOPOR',2.1,.5,{bg:'#FFD21F',fg:'#231819',border:'#231819'}));CT.igual.position.set(.4,2.45,-2.4);gp.add(CT.igual);
 CT.suor=reg(placa('SUOR? QUASE ZERO',1.5,.36,{bg:'#ffffff',fg:'#2F8FD0',border:'#231819'}));CT.suor.position.set(.5,1.85,-2.7);gp.add(CT.suor);
 /* camarão desenhado (placa) */
 CT.camarao=reg(textPlane('',1.3,1.0,{bg:'#FFD21F',border:'#231819',cast:false,W:512}));{const g=CT.camarao.material.map.userData.g||CT.camarao.material.map.image.getContext('2d'),c=CT.camarao.material.map.image;const w=c.width,h=c.height;
  g.save();g.translate(w*.5,h*.5);g.strokeStyle='#231819';g.lineWidth=10;g.fillStyle='#FF7A55';for(let i=0;i<6;i++){const a=-1.2+i*.48,r=110-i*12;g.beginPath();g.ellipse(Math.cos(a)*r*.9,Math.sin(a)*r*.7,46-i*5,34-i*4,a,0,7);g.fill();g.stroke()}
  g.fillStyle='#231819';g.beginPath();g.arc(Math.cos(-1.2)*99+10,Math.sin(-1.2)*77-6,9,0,7);g.fill();g.lineWidth=5;g.beginPath();g.moveTo(40,-90);g.quadraticCurveTo(140,-180,200,-120);g.moveTo(30,-80);g.quadraticCurveTo(120,-140,210,-80);g.stroke();g.restore();CT.camarao.material.map.needsUpdate=true}
 CT.camarao.position.set(1.0,2.2,-2.0);CT.camarao.visible=false;gp.add(CT.camarao);
 /* pegadas úmidas no chão quente (FX patas) */
 CT.patas=[];const pm=new T.MeshStandardMaterial({map:TXC.pata,transparent:true,depthWrite:false,roughness:.2,color:'#5a7aa8'});for(let i=0;i<8;i++){const p=new T.Mesh(new T.PlaneGeometry(.3,.3),pm);p.rotation.set(-PI/2,0,.1);p.position.set(.2+(i%2)*.32,.125,-1.0-i*.42);p.visible=false;gp.add(p);CT.patas.push(p)}
 /* ondas de calor sobre o asfalto */
 const hemi=new T.HemisphereLight('#cfe6ff','#8a7a5a',.75);gp.add(hemi);const lu=dirL(gp,'#fff1d8',2.4,v3(-18,26,10),v3(0,0,-4),24);
 return{nome:'Calçada com sol forte',ceu:'dia',fog:['#cfe3f5',50,240],hemi,sol:lu,expo:.8,realce:{refl:.06}}});

/* ---------- CEN-73: o pelo em corte (pelo de cobertura, subpelo e pele) ---------- */
mkEnv('corte',gp=>{
 const W=8,D=2.4;
 const chao=plane(80,80,std({color:'#2a3f6a',roughness:.6,metalness:.1}),gp);chao.rotation.x=-PI/2;chao.position.y=-1.6;
 const cic=cvs(64,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#0e1638');gr.addColorStop(.45,'#1f3f86');gr.addColorStop(.8,'#2f6fb0');gr.addColorStop(1,'#2a3f6a');g.fillStyle=gr;g.fillRect(0,0,w,h)});
 const fundo=new T.Mesh(new T.CylinderGeometry(22,22,30,48,1,true,PI*.6,PI*.8),new T.MeshStandardMaterial({map:cic,side:T.BackSide,roughness:.9,emissive:'#ffffff',emissiveMap:cic,emissiveIntensity:.55}));fundo.position.set(0,12,4);gp.add(fundo);
 for(let i=0;i<40;i++){const b=glowSpr(i%3?'#7fb8ff':'#ffd58a',.25+sr()*.5,.35);b.position.set((sr()-.5)*30,sr()*14,-10-sr()*6);gp.add(b)}
 /* músculo, pele e camada de cima, como um bloco cortado */
 box(W,.9,D,std({color:'#C8484A',roughness:.6}),0,-1.05,0,gp);
 CT.peleM=std({color:'#F4B8A8',roughness:.5});box(W,.6,D,CT.peleM,0,-.3,0,gp);
 const fr=std({color:'#F6D2C4',roughness:.6});box(W,.04,D,fr,0,.0,0,gp);
 /* subpelo: centenas de bolinhas fofas creme */
 const sub=new T.InstancedMesh(new T.IcosahedronGeometry(.14,1),std({color:'#F2D29A',roughness:1}),700);const _m=new T.Matrix4(),_q=new T.Quaternion(),_s=v3(),_p=v3();
 CT.subB=[];for(let i=0;i<700;i++){_p.set((sr()-.5)*(W-.2),.08+sr()*.55,(sr()-.5)*(D-.2));const k=.7+sr()*.6;_s.set(k,k*.8,k);_m.compose(_p,_q.setFromEuler(new T.Euler(sr()*3,sr()*3,0)),_s);sub.setMatrixAt(i,_m);CT.subB.push({x:_p.x,m:_m.clone()})}
 CT.subSet=f=>{const z=new T.Matrix4().makeScale(0,0,0);CT.subB.forEach((b,i)=>sub.setMatrixAt(i,f(b)?b.m:z));sub.instanceMatrix.needsUpdate=true};sub.castShadow=sub.receiveShadow=true;gp.add(sub);CT.sub=sub;
 /* pelo de cobertura: fios longos laranja, levemente inclinados */
 const N=260;const fio=new T.InstancedMesh(new T.CylinderGeometry(.018,.05,1.9,6).translate(0,.95,0),std({color:'#E07F22',roughness:.55}),N);CT.fio=fio;CT.fioB=[];
 for(let i=0;i<N;i++){const x=-W/2+.15+((i*37)%N)/N*(W-.3),z=(sr()-.5)*(D-.3),a=.25+(sr()-.5)*.25,b=(sr()-.5)*.25;CT.fioB.push({x,z,a,b,h:.85+sr()*.3})}
 CT.fioSet=(fx)=>{CT.fioB.forEach((f,i)=>{const s=fx(f,i);_p.set(f.x,.02,f.z);_q.setFromEuler(new T.Euler(f.b,0,-f.a));_s.set(1,Math.max(.001,s*f.h),1);_m.compose(_p,_q,_s);fio.setMatrixAt(i,_m)});fio.instanceMatrix.needsUpdate=true};CT.fioSet(()=>1);
 fio.castShadow=fio.receiveShadow=true;gp.add(fio);
 /* rótulos com traço */
 const rot=(t,y,c)=>{const p=reg(placa(t,1.1,.34,{bg:c,fg:'#231819',border:'#231819'}));p.position.set(-1.3,y,1.45);gp.add(p);return p};
 CT.rPelo=rot('PELO',1.5,'#F2B25E');CT.rSub=rot('SUBPELO',.4,'#FBE3B8');CT.rPele=rot('PELE',-.3,'#F4B8A8');
 /* setas de calor (tubos com ponta) que se desenham aos poucos */
 const seta=(pts,cor)=>{const cv=new T.CatmullRomCurve3(pts.map(p=>v3(...p))),geo=new T.TubeGeometry(cv,60,.07,8,false),m=new T.Mesh(geo,emis(cor,.9));const ponta=new T.Mesh(new T.ConeGeometry(.17,.4,12),emis(cor,.9));gp.add(m,ponta);
  const s={m,ponta,cv,n:geo.index.count,set(k){k=cl01(k);m.visible=ponta.visible=k>0.001;geo.setDrawRange(0,Math.floor(s.n*k/6)*6);const p=cv.getPointAt(Math.max(.01,k)),tg=cv.getTangentAt(Math.max(.01,k));ponta.position.copy(p);ponta.quaternion.setFromUnitVectors(v3(0,1,0),tg)}};s.set(0);return s};
 CT.setaFrio=[-2.4,0,2.4].map(x=>seta([[x,-.2,.9],[x+.1,.7,.9],[x+.6,.95,.9],[x+.9,.5,.9],[x+.8,-.1,.9]],'#FF4A3A'));
 CT.setaSol=[-2.6,-.4,1.8].map(x=>seta([[x+2.4,4.6,1.0],[x+.9,2.1,1.0],[x+.6,1.95,1.0],[x+1.4,3.6,1.0],[x+2.0,4.8,1.0]],'#FFC21F'));
 CT.setaPele=[-2.6,-.4,1.8].map(x=>seta([[x+2.4,4.6,1.0],[x+1.2,2.0,1.0],[x+.4,.1,1.0]],'#FFC21F'));
 /* neve (FX frio) */
 CT.neve=[];const nm=std({color:'#ffffff',roughness:1});for(let i=0;i<120;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.05,0),nm);m.visible=false;gp.add(m);CT.neve.push({m,x:(sr()-.5)*12,z:(sr()-.5)*4+.5,y0:sr()*7,v:.6+sr()*.5})}
 /* máquina de tosa 3D (FX raspa / rente) */
 const maq=new T.Group();box(.5,.35,1.4,std({color:'#2F5E9E',roughness:.35}),0,.35,0,maq);box(.6,.1,.5,std({color:'#c9d0d6',metalness:.8,roughness:.2}),0,.1,-.85,maq);maq.rotation.x=-.25;maq.visible=false;gp.add(sombra(maq));CT.maq=maq;
 CT.xis=reg(placa('NUNCA RENTE À PELE',2.2,.42,{bg:'#E0303A',fg:'#ffffff',border:'#231819'}));CT.xis.position.set(-.5,2.25,1.3);gp.add(CT.xis);
 /* tesoura 3D (FX pontas) */
 const tes=new T.Group();[-1,1].forEach(s=>{const l=new T.Mesh(new T.BoxGeometry(.06,.05,1.3),std({color:'#d0d4d8',metalness:.85,roughness:.2}));l.position.z=-.5;const h=new T.Group();h.add(l);const an=new T.Mesh(new T.TorusGeometry(.16,.04,8,20),std({color:'#F2C230'}));an.position.set(s*.12,0,.32);an.rotation.x=PI/2;h.add(an);h.userData.s=s;tes.add(h)});tes.visible=false;gp.add(sombra(tes));CT.tes=tes;
 CT.restos=[];for(let i=0;i<30;i++){const m=new T.Mesh(new T.BoxGeometry(.03,.14,.03),std({color:'#E07F22'}));m.visible=false;gp.add(m);CT.restos.push({m,x:-1.8+sr()*3.4,z:(sr()-.5)*1.6,d:sr()*.8})}
 const sol=glowSpr('#FFE08A',5,1);sol.position.set(3.8,5.6,-1.5);sol.material.fog=false;gp.add(sol);const solN=new T.Mesh(new T.SphereGeometry(.6,24,16),emis('#FFD23A',2.2));solN.position.copy(sol.position);gp.add(solN);CT.solN=solN;
 const hemi=new T.HemisphereLight('#dfeeff','#a08a7a',.9);gp.add(hemi);const lu=dirL(gp,'#fff1d8',1.8,v3(10,20,14),v3(0,0,0),10,2048);
 return{nome:'O pelo em corte',bg:'#0e1638',hemi,sol:lu,sun:sol,expo:.78,realce:{dofB:.15,refl:.04}}});

/* ---------- CEN-74: sala de casa na sombra, com luz de persiana ---------- */
mkEnv('salaCasa',gp=>{
 const piso=plane(12,10,bump(std({map:rep(TXC.madeira,3,3),roughness:.35}),.02),gp);piso.rotation.x=-PI/2;
 const pdM=std({color:'#9FC7C2',roughness:.9});[[0,-3.5,0,12],[-4.5,0,PI/2,10],[4.5,0,-PI/2,10]].forEach(([x,z,r,w])=>{const p=plane(w,4,pdM,gp);p.position.set(x,2,z);p.rotation.y=r});
 const tap=plane(3.4,2.4,std({map:TXC.tapete,roughness:1}),gp);tap.rotation.x=-PI/2;tap.position.set(0,.01,-.6);
 /* sofá, almofadas, mesinha, luminária de chão, planta, quadros */
 const sofa=new T.Group(),sM=std({color:'#E86A5A',roughness:.95});box(3,.5,1,sM,0,.45,0,sofa);box(3,.8,.3,sM,0,.9,-.4,sofa);[-1.5,1.5].forEach(x=>box(.3,.7,1,sM,x,.6,0,sofa));['#F2C230','#2F8FD0'].forEach((c,i)=>{const a=box(.55,.5,.18,std({color:c,roughness:1}),-.8+i*1.6,.95,-.2,sofa);a.rotation.z=(i?-1:1)*.15});sofa.position.set(-1.6,0,-2.7);gp.add(sombra(sofa));
 cyl(.4,.4,.05,std({color:'#8a5e38',roughness:.4}),1.4,.5,-1.8,gp,24);cyl(.04,.04,.5,std({color:'#3a2a1a'}),1.4,.25,-1.8,gp,8);
 cyl(.03,.03,1.8,std({color:'#222'}),3.6,.9,-2.9,gp,8);cyl(.3,.18,.35,std({color:'#F2E6C8',emissive:'#FFD58A',emissiveIntensity:.5}),3.6,1.9,-2.9,gp,16);
 [[-3.8,-3.45,'#F2C230'],[1.0,-3.45,'#2F5E9E']].forEach(([x,z,c])=>{box(.9,.7,.04,std({color:'#f2f0ea'}),x+1.4,2.4,z,gp);box(.75,.55,.05,std({color:c,roughness:.8}),x+1.4,2.4,z+.01,gp)});
 cyl(.25,.2,.45,std({color:'#f2f0ea'}),-4,.22,-1,gp,14);for(let i=0;i<8;i++){const f=new T.Mesh(new T.SphereGeometry(.25,10,8),std({color:'#3E8A3E',roughness:.9}));f.scale.set(.5,1.5,.5);f.position.set(-4+(sr()-.5)*.4,.8+sr()*.4,-1+(sr()-.5)*.4);f.rotation.z=(sr()-.5)*.9;f.castShadow=true;gp.add(f)}
 /* janela com persiana na parede direita: céu claro e listras de luz no chão */
 box(.05,1.8,2.2,std({color:'#ffffff',emissive:'#fff6e0',emissiveIntensity:1.2}),4.47,2,0,gp);for(let i=0;i<12;i++)box(.08,.06,2.3,std({color:'#f2f0ea',roughness:.6}),4.42,1.15+i*.15,0,gp);
 const lst=cvs(512,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<10;i++){const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'rgba(255,226,170,0)');gr.addColorStop(.2,'rgba(255,226,170,.9)');gr.addColorStop(.8,'rgba(255,226,170,.9)');gr.addColorStop(1,'rgba(255,226,170,0)');g.fillStyle=gr;g.fillRect(0,i*51,w,26)}});
 const lz=new T.Mesh(new T.PlaneGeometry(2.6,2.6),new T.MeshBasicMaterial({map:lst,transparent:true,opacity:.55,blending:T.AdditiveBlending,depthWrite:false}));lz.rotation.set(-PI/2,0,.35);lz.position.set(2.6,.02,.3);gp.add(lz);
 feixe(gp,v3(4.4,2,0),v3(2.4,0,.3),.9,1.4,'#FFE2B0',.1);
 /* tigela de água (FX agua: a superfície ondula) */
 const tg=new T.Group();cyl(.32,.26,.16,std({color:'#2F8FD0',roughness:.3}),0,.08,0,tg,28);const ag=new T.Mesh(new T.CircleGeometry(.27,32),std({color:'#8fd0f0',roughness:.02,metalness:.3,transparent:true,opacity:.85}));ag.rotation.x=-PI/2;ag.position.y=.15;tg.add(ag);
 tg.position.set(.7,0,-.3);gp.add(sombra(tg));CT.agua=ag;CT.tigela=tg;
 const hemi=new T.HemisphereLight('#e6f0ff','#6a5040',.75);gp.add(hemi);const lu=dirL(gp,'#ffe8c8',1.1,v3(10,5,1),v3(0,0,0),8,2048);
 return{nome:'Sala na sombra',bg:'#1c2024',janela:true,hemi,sol:lu,expo:.72,realce:{dofB:.35,refl:.05}}});

/* ---------- efeitos ---------- */
const esconde=()=>{CT.todas.forEach(p=>p.visible=false);CT.iso.visible=false;CT.camarao.visible=false;CT.patas.forEach(p=>p.visible=false);CT.tufos.forEach(f=>f.m.visible=false);
 [...CT.setaFrio,...CT.setaSol,...CT.setaPele].forEach(s=>s.set(0));CT.neve.forEach(n=>n.m.visible=false);CT.maq.visible=false;CT.tes.visible=false;CT.restos.forEach(r=>r.m.visible=false);CT.peleM.color.set('#F4B8A8');CT.fioSet(()=>1);CT.subSet(()=>1);if(CT.agua)CT.agua.scale.setScalar(1)};
const tufosU=(t,x0)=>{CT.tufos.forEach((f,i)=>{const k=t-f.d;f.m.visible=k>0&&k<2.2;if(!f.m.visible)return;f.m.position.set(x0+f.x+Math.sin(k*3+i)*.1,Math.max(.03,1.05+.5*k-2.6*k*k*f.v),f.z+.2);f.m.rotation.set(k*f.r,k*f.r*.6,0)})};
Object.assign(FX,{
 limpa:{s(){esconde()}},
 tufos:{s(){esconde()},u(t){tufosU(t,0)}},
 isopor:{s(){esconde()},u(t){pop(CT.iso,t,.1,.4);pop(CT.igual,t,.55,.4)}},
 cortePop:{s(){esconde()},u(t){pop(CT.rPelo,t,.3,.35);pop(CT.rSub,t,.7,.35);pop(CT.rPele,t,1.1,.35)}},
 subpelo:{s(){esconde()},u(t){const k=1+.12*Math.sin(t*6)*cl01(t);CT.sub.scale.set(1,k,1)},e(){CT.sub.scale.set(1,1,1)}},
 frio:{s(){esconde()},u(t){CT.neve.forEach(n=>{n.m.visible=true;n.m.position.set(n.x+Math.sin(t+n.y0)*.2,((n.y0-t*n.v)%7+7)%7-.2,n.z)});CT.setaFrio.forEach((s,i)=>s.set(CV.V05.f(cl01((t-.2-i*.15)/1.2))))}},
 calor:{s(){esconde()},u(t){CT.setaSol.forEach((s,i)=>s.set(CV.V05.f(cl01((t-.1-i*.15)/1.4))))}},
 raspa:{s(){esconde();CT.maq.visible=true},u(t){const x=lp(-4.0,4.0,CV.V05.f(cl01(t/2.1)));CT.maq.position.set(x,.15,.2);CT.fioSet(f=>f.x<x?0:1);CT.subSet(b=>b.x>x)},e(){CT.maq.visible=false}},
 queima:{s(){esconde();CT.fioSet(()=>0);CT.subSet(()=>0)},u(t){CT.fioSet(()=>0);CT.setaPele.forEach((s,i)=>s.set(CV.V05.f(cl01((t-.1-i*.12)/.9))));CT.peleM.color.set('#F4B8A8').lerp(new T.Color('#E0402E'),cl01((t-.9)/.8))}},
 rente:{s(){esconde();CT.maq.visible=true;CT.subSet(b=>b.x>0)},u(t){CT.fioSet(f=>f.x<0?.05:1);CT.maq.position.set(lp(-2.6,-.2,CV.V04.f(cl01(t/.8))),.05,.2);pop(CT.xis,t,.6,.35);if(t>.6&&t<.65&&!tremor)tremor=[t,.3]},e(){CT.maq.visible=false}},
 pontas:{s(){esconde();CT.tes.visible=true},u(t){const x=lp(-1.8,1.6,CV.V05.f(cl01(t/1.3)));CT.tes.position.set(x,1.9,1.0);CT.tes.children.forEach(h=>h.rotation.y=h.userData.s*Math.abs(Math.sin(t*14))*.35);CT.fioSet(f=>f.x<x?.86:1);
  CT.restos.forEach(r=>{const xr=r.x;const k=t-(xr+1.8)/3.4*1.3;r.m.visible=k>0&&k<1.5;if(r.m.visible)r.m.position.set(xr,Math.max(.1,1.8-3*k*k),r.z)})},e(){CT.tes.visible=false}},
 casaco:{s(){esconde()}},
 suor:{s(){esconde()},u(t){pop(CT.suor,t,.3,.4)}},
 patas:{s(){esconde()},u(t){CT.patas.forEach((p,i)=>{p.visible=t>.1+i*.16;p.material.opacity=1})}},
 camarao:{s(){esconde()},u(t){pop(CT.camarao,t,.5,.35);if(t>.5&&t<.55&&!tremor)tremor=[t,.3]}},
 proibido:{s(){esconde()},u(t){pop(CT.proibido,t,.6,.4)}},
 nao:{s(){esconde()},u(t){const k=cl01((t-.05)/.14);CT.nao.visible=t>.05;CT.nao.scale.setScalar((CT.nao.userData.s0??(CT.nao.userData.s0=1))*lp(2.2,1,CV.V08.f(k)));if(k>=1&&!tremor)tremor=[t,.3]}},
 escova:{s(){esconde()},u(t){tufosU(t%2.2,0)}},
 excecao:{s(){esconde()},u(t){pop(CT.excecao,t,.5,.4)}},
 agua:{s(){esconde()},u(t){CT.agua.scale.setScalar(1+.04*Math.sin(t*10))}},
 times:{s(){esconde()},u(t){pop(CT.timeTosa,t,.15,.35);pop(CT.timePel,t,.9,.35)}}
});
}
/* ---------- título amarelo no topo (como no vídeo-modelo): troca por bloco, entra com V11 ---------- */
const titEl=document.getElementById('tit');let titT0=-9;
function titSet(txt){if(txt===undefined)return;titEl.textContent=txt;titEl.style.opacity=txt?1:0;titT0=rtT}
{const _r=realceRender;realceRender=function(){titEl.style.setProperty('--s',Math.max(.001,CV.V11.f(cl01((rtT-titT0)/.35))).toFixed(3));_r()}}
