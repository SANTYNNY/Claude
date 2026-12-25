/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Ela caiu do céu (biblioteca: CEN-120T céu de tempestade, CEN-131 floresta amazônica, CEN-132 rio na selva) =================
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

/* ================= Cenários do roteiro 31 "O homem que plantou uma floresta": CEN-109 banco de areia no rio, CEN-110 floresta densa (ilha no rio), CEN-111 rio de barco ================= */
const sombraJ=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.areia=cvs(512,512,(g,w,h)=>{g.fillStyle='#E6D2A4';g.fillRect(0,0,w,h);for(let i=0;i<10000;i++){const v=sr()*50;g.fillStyle=`rgba(${190+v},${170+v},${120+v*.6},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let y=0;y<h;y+=26){g.strokeStyle='rgba(160,130,80,.3)';g.lineWidth=4;g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,y+Math.sin(x/45+y)*6);g.stroke()}});
TXC.chaoMata=cvs(512,512,(g,w,h)=>{g.fillStyle='#4a5a2a';g.fillRect(0,0,w,h);for(let i=0;i<1600;i++){g.fillStyle=['#6a7a3a','#8a7a3a','#3a4a22','#a08a4a','#5a6a2a'][i%5];g.beginPath();g.ellipse(sr()*w,sr()*h,4+sr()*8,2+sr()*4,sr()*3,0,7);g.fill()}});
TXC.rio=cvs(512,512,(g,w,h)=>{g.fillStyle='#5a8a9a';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.strokeStyle=`rgba(${200+sr()*55},${230},${240},${.1+sr()*.25})`;g.lineWidth=1+sr()*2;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+20+sr()*30,y);g.stroke()}});
TXC.bambu=cvs(64,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'#5a8a2a');gr.addColorStop(.4,'#9ac84a');gr.addColorStop(1,'#4a7a22');g.fillStyle=gr;g.fillRect(0,0,w,h);for(let y=30;y<h;y+=60){g.fillStyle='#3a5a1a';g.fillRect(0,y,w,5);g.fillStyle='rgba(255,255,255,.3)';g.fillRect(0,y+5,w,2)}});
TXC.casca=cvs(128,256,(g,w,h)=>{g.fillStyle='#6a4a2e';g.fillRect(0,0,w,h);for(let i=0;i<70;i++){g.strokeStyle=`rgba(${40+sr()*30},${25+sr()*20},10,.6)`;g.lineWidth=2+sr()*3;const x=sr()*w;g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+8,h*.3,x-8,h*.6,x+4,h);g.stroke()}});
/* ---------- bichos de 4 patas desenhados como bichos de verdade (de lado, corpo horizontal, 4 patas, rabo atrás) ---------- */
const OLJ='#231819';
function bicho(tipo){return cvs(512,384,(g,w,h)=>{g.clearRect(0,0,w,h);g.lineJoin='round';g.lineCap='round';g.strokeStyle=OLJ;g.lineWidth=8;
 const C={elefante:['#9a9aa8','#7a7a88'],rino:['#9a8e80','#7a6e60'],tigre:['#E8862A','#C0661A'],veado:['#B07A4A','#8a5a32']}[tipo];
 const perna=(x,y0,y1,lw,c)=>{g.fillStyle=c;g.beginPath();g.roundRect(x-lw/2,y0,lw,y1-y0,lw*.3);g.fill();g.stroke()};
 if(tipo==='elefante'){perna(150,230,350,44,C[1]);perna(340,230,350,44,C[1]);g.fillStyle=C[0];g.beginPath();g.ellipse(230,210,150,100,0,0,7);g.fill();g.stroke();g.fillStyle=C[1];g.beginPath();g.ellipse(230,262,120,40,0,0,PI);g.fill();
  perna(120,240,355,46,C[0]);perna(310,240,355,46,C[0]);g.beginPath();g.moveTo(84,200);g.quadraticCurveTo(50,230,60,270);g.stroke();
  g.fillStyle=C[0];g.beginPath();g.ellipse(380,160,72,70,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(430,170);g.quadraticCurveTo(470,230,450,330);g.lineTo(424,326);g.quadraticCurveTo(440,240,404,200);g.closePath();g.fill();g.stroke();
  g.fillStyle=C[1];g.beginPath();g.ellipse(340,170,50,70,-.2,0,7);g.fill();g.stroke();g.fillStyle='#f4f0e6';g.beginPath();g.moveTo(420,210);g.quadraticCurveTo(450,240,470,236);g.lineTo(462,224);g.quadraticCurveTo(444,224,428,200);g.closePath();g.fill();g.stroke();
  g.fillStyle=OLJ;g.beginPath();g.ellipse(402,140,7,10,0,0,7);g.fill()}
 if(tipo==='rino'){perna(150,230,340,40,C[1]);perna(330,230,340,40,C[1]);g.fillStyle=C[0];g.beginPath();g.ellipse(240,210,150,85,0,0,7);g.fill();g.stroke();g.fillStyle=C[1];g.beginPath();g.ellipse(240,255,120,34,0,0,PI);g.fill();
  perna(125,240,345,42,C[0]);perna(305,240,345,42,C[0]);g.beginPath();g.moveTo(92,200);g.quadraticCurveTo(70,220,78,250);g.stroke();
  g.fillStyle=C[0];g.beginPath();g.moveTo(350,160);g.quadraticCurveTo(470,170,480,250);g.quadraticCurveTo(440,280,380,270);g.quadraticCurveTo(330,240,350,160);g.closePath();g.fill();g.stroke();
  g.fillStyle='#e8e0d0';g.beginPath();g.moveTo(450,220);g.quadraticCurveTo(470,160,482,140);g.quadraticCurveTo(488,190,474,236);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(420,196);g.quadraticCurveTo(430,170,440,162);g.quadraticCurveTo(446,190,436,204);g.closePath();g.fill();g.stroke();
  g.fillStyle=C[0];g.beginPath();g.ellipse(370,150,14,26,-.3,0,7);g.fill();g.stroke();g.fillStyle=OLJ;g.beginPath();g.ellipse(404,206,6,9,0,0,7);g.fill()}
 if(tipo==='tigre'||tipo==='veado'){const lw=tipo==='tigre'?30:20,yb=tipo==='tigre'?200:190;perna(160,yb+10,345,lw,C[1]);perna(330,yb+10,345,lw,C[1]);g.fillStyle=C[0];g.beginPath();g.ellipse(245,yb,135,62,0,0,7);g.fill();g.stroke();
  g.fillStyle=tipo==='tigre'?'#f8f2e6':'#e8d8c0';g.beginPath();g.ellipse(245,yb+40,100,22,0,0,PI);g.fill();
  if(tipo==='tigre'){g.fillStyle=OLJ;for(let x=150;x<350;x+=34){g.beginPath();g.moveTo(x,yb-58);g.quadraticCurveTo(x+14,yb-20,x+2,yb+10);g.lineTo(x+12,yb-20);g.closePath();g.fill()}}
  perna(140,yb+14,350,lw,C[0]);perna(312,yb+14,350,lw,C[0]);
  g.strokeStyle=OLJ;g.lineWidth=tipo==='tigre'?22:14;g.beginPath();g.moveTo(112,yb-10);g.quadraticCurveTo(50,yb+10,60,yb+90);g.stroke();g.strokeStyle=C[0];g.lineWidth=tipo==='tigre'?12:6;g.stroke();g.strokeStyle=OLJ;g.lineWidth=8;
  g.fillStyle=C[0];g.beginPath();g.ellipse(390,yb-50,56,48,0,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(436,yb-34,34,24,0,0,7);g.fill();g.stroke();
  if(tipo==='tigre'){g.fillStyle='#f8f2e6';g.beginPath();g.ellipse(440,yb-26,26,16,0,0,7);g.fill();[[360,yb-92],[404,yb-94]].forEach(([x,y])=>{g.fillStyle=C[0];g.beginPath();g.arc(x,y,16,0,7);g.fill();g.stroke()});g.fillStyle=OLJ;[[378,yb-60],[372,yb-36]].forEach(([x,y])=>{g.beginPath();g.moveTo(x,y);g.lineTo(x+20,y-6);g.lineTo(x+20,y+4);g.closePath();g.fill()})}
  else{[[370,yb-96],[398,yb-100]].forEach(([x,y],k)=>{g.fillStyle=C[0];g.beginPath();g.ellipse(x,y,10,22,k?.4:-.4,0,7);g.fill();g.stroke()});g.strokeStyle='#8a6a4a';g.lineWidth=7;g.beginPath();g.moveTo(380,yb-96);g.lineTo(366,yb-150);g.moveTo(372,yb-128);g.lineTo(350,yb-140);g.moveTo(392,yb-98);g.lineTo(410,yb-150);g.moveTo(404,yb-130);g.lineTo(426,yb-140);g.stroke();g.strokeStyle=OLJ}
  g.fillStyle=OLJ;g.beginPath();g.ellipse(466,yb-40,8,6,0,0,7);g.fill();g.beginPath();g.ellipse(408,yb-58,6,9,0,0,7);g.fill()}
 })}
function mkBicho(tipo,esc){const m=new T.Mesh(new T.PlaneGeometry(1.33*esc,esc),std({map:bicho(tipo),transparent:true,alphaTest:.5,side:T.DoubleSide,roughness:.8}));m.geometry.translate(0,esc/2,0);m.castShadow=true;m.userData.esc=esc;return m}
/* ---------- vegetação ---------- */
const BAM=std({map:TXC.bambu,roughness:.6}),FOL=['#2E7A2E','#3E8A34','#1E6A2A','#4E9A3A'].map(c=>std({color:c,roughness:.85,flatShading:true})),TRO=std({map:TXC.casca,roughness:.9});
function moita(gp,x,z,n,hh){const g2=new T.Group();for(let i=0;i<n;i++){const hb=hh*(.7+sr()*.5);const c=new T.Mesh(new T.CylinderGeometry(.05,.07,hb,8),BAM);c.position.set((sr()-.5)*.6,hb/2,(sr()-.5)*.6);c.rotation.z=(sr()-.5)*.15;g2.add(c);
  for(let k=0;k<4;k++){const f=new T.Mesh(new T.ConeGeometry(.18,.7,4),FOL[k%4]);f.position.set(c.position.x+(sr()-.5)*.5,hb*(.6+k*.1),c.position.z+(sr()-.5)*.5);f.rotation.set(sr()*2,sr()*3,sr()*2);g2.add(f)}}g2.position.set(x,0,z);gp.add(g2);return g2}
function arvore(gp,x,z,hh){const g2=new T.Group();const tr=new T.Mesh(new T.CylinderGeometry(.12*hh/3,.2*hh/3,hh*.6,8),TRO);tr.position.y=hh*.3;g2.add(tr);for(let k=0;k<4;k++){const f=new T.Mesh(new T.IcosahedronGeometry(hh*(.22+sr()*.1),0),FOL[k%4]);f.position.set((sr()-.5)*hh*.3,hh*(.62+sr()*.2),(sr()-.5)*hh*.3);g2.add(f)}g2.position.set(x,0,z);gp.add(g2);return g2}
/* ilha de floresta vista do alto: copas instanciadas */
function ilha(gp,cx,cz,R,n,ex){const geo=new T.IcosahedronGeometry(1,0);FOL.forEach((m,k)=>{const im=new T.InstancedMesh(geo,m,Math.floor(n/4));const d=new T.Object3D();for(let i=0;i<im.count;i++){let x,z;let q=0;do{x=(sr()-.5)*2;z=(sr()-.5)*2;q++}while((x*x+z*z>1||(ex&&Math.hypot(cx+x*R*1.4-ex[0],cz+z*R-ex[1])<ex[2]))&&q<50);d.position.set(cx+x*R*1.4,1.5+sr()*3,cz+z*R);const s2=1.2+sr()*1.6;d.scale.set(s2,s2*.8,s2);d.rotation.set(sr()*3,sr()*3,0);d.updateMatrix();im.setMatrixAt(i,d.matrix)}im.castShadow=true;im.receiveShadow=true;gp.add(im)});
 const chao=new T.Mesh(new T.CircleGeometry(1,40),std({map:rep(TXC.chaoMata,8,8),roughness:.9}));chao.rotation.x=-PI/2;chao.scale.set(R*1.45,R*1.05,1);chao.position.set(cx,.02,cz);gp.add(chao);
 const borda=new T.Mesh(new T.RingGeometry(1,1.08,48),std({map:rep(TXC.areia,4,1),roughness:.9}));borda.rotation.x=-PI/2;borda.scale.set(R*1.45,R*1.05,1);borda.position.set(cx,.03,cz);gp.add(borda)}
function rio(gp){const r=plane(400,400,std({map:rep(TXC.rio,60,60),color:'#8ab8c8',roughness:.1,metalness:.3}),gp);r.rotation.x=-PI/2;r.position.y=-.05;return r}


/* ================= roteiro 39 "Ela caiu do céu": CEN-120T céu de tempestade com avião de hélice, CEN-131 floresta amazônica, CEN-132 rio na selva ================= */
TXC.nuvemE=cvs(256,256,(g,w,h)=>{const gr=g.createRadialGradient(128,128,10,128,128,128);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.6,'rgba(255,255,255,.6)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
TXC.chuva=cvs(256,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<240;i++){g.strokeStyle=`rgba(220,235,255,${.25+sr()*.4})`;g.lineWidth=1.5;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+40);g.stroke()}});
TXC.rioM=cvs(512,512,(g,w,h)=>{g.fillStyle='#8a6a40';g.fillRect(0,0,w,h);for(let i=0;i<400;i++){g.strokeStyle=`rgba(${200+sr()*55},${170+sr()*50},${120+sr()*40},${.08+sr()*.15})`;g.lineWidth=2;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+20,y-4,x+50,y);g.stroke()}});
TXC.raiz=cvs(256,512,(g,w,h)=>{g.fillStyle='#6a5236';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=14){g.strokeStyle=`rgba(40,28,16,${.3+sr()*.3})`;g.lineWidth=3+sr()*4;g.beginPath();g.moveTo(x,0);for(let y=0;y<h;y+=40)g.lineTo(x+(sr()-.5)*10,y);g.stroke()}for(let i=0;i<200;i++){g.fillStyle=`rgba(90,140,60,${sr()*.4})`;g.fillRect(sr()*w,sr()*h,8,6)}});
const FOLA=['#2F7A3A','#3E9A48','#24602E','#58B050'].map(c=>std({color:c,roughness:.85,flatShading:true,side:T.DoubleSide}));
/* folha gigante (costela-de-adão / bananeira): plano curvo */
function folhaG(gp,x,y,z,s,ry,rx){const sh=new T.Shape();sh.moveTo(0,0);sh.quadraticCurveTo(.5,.4,.12,1.2);sh.quadraticCurveTo(0,1.3,-.12,1.2);sh.quadraticCurveTo(-.5,.4,0,0);const f=new T.Mesh(new T.ShapeGeometry(sh,8),FOLA[Math.floor(sr()*4)]);f.scale.setScalar(s);f.position.set(x,y,z);f.rotation.set(rx??-.6,ry,0);f.castShadow=true;gp.add(f);return f}
/* árvore gigante com sapopemas (raízes em tábua) e cipós */
function arvG(gp,x,z,hh,r){const g2=new T.Group();const tro=std({map:rep(TXC.raiz,1,3),roughness:.9});cyl(r*.75,r,hh,tro,0,hh/2,0,g2,12);
 for(let k=0;k<5;k++){const a=k/5*PI*2+sr();const sp=box(r*2.2,r*2.6,.12,tro,Math.cos(a)*r*1.1,r*1.2,Math.sin(a)*r*1.1,g2);sp.rotation.y=-a;sp.scale.y=1;sp.geometry.translate(0,0,0)}
 for(let k=0;k<6;k++){const f=new T.Mesh(new T.IcosahedronGeometry(hh*(.14+sr()*.06),0),FOLA[k%4]);f.position.set((sr()-.5)*hh*.4,hh*(.92+sr()*.15),(sr()-.5)*hh*.4);f.scale.y=.55;g2.add(f)}
 for(let k=0;k<3;k++){const c=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([v3(0,hh*.9,0),v3((sr()-.5)*2,hh*.55,(sr()-.5)*2+1),v3((sr()-.5)*3,hh*.2,(sr()-.5)*3+1.5)]),20,.03,5),std({color:'#4a5a2a',roughness:.9}));g2.add(c)}
 g2.position.set(x,0,z);gp.add(g2);return sombraJ(g2)}
function borboletas(gp,n){const L=[];for(let i=0;i<n;i++){const b=new T.Group();[-1,1].forEach(k=>{const w=new T.Mesh(new T.CircleGeometry(.07,10),new T.MeshBasicMaterial({color:'#2a8cff',side:T.DoubleSide}));w.position.x=k*.06;w.scale.y=1.3;b.add(w)});b.userData={x:(sr()-.5)*6,y:.8+sr()*1.8,z:-1-sr()*4,ph:sr()*6};gp.add(b);L.push(b)}return L}
const voaB=(L,t)=>L.forEach(b=>{const u=b.userData;b.position.set(u.x+Math.sin(t*.6+u.ph)*.8,u.y+Math.sin(t*1.3+u.ph)*.25,u.z+Math.cos(t*.5+u.ph)*.6);b.children.forEach((w,k)=>w.rotation.y=(k?1:-1)*Math.abs(Math.sin(t*14+u.ph))*1.2)});
function raiosLuz(gp,n,x0,dx,z0,cor,op){const L=[];for(let i=0;i<n;i++){const c=new T.Mesh(new T.CylinderGeometry(.2,1.1,14,10,1,true),new T.MeshBasicMaterial({color:cor,transparent:true,opacity:op,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));c.position.set(x0+i*dx,6,z0-sr()*4);c.rotation.z=.3;gp.add(c);L.push(c)}return L}
/* avião de hélice genérico (sem nome, sem logo) */
function aviaoH(){const a=new T.Group();const br=std({color:'#e8e8ec',roughness:.4,metalness:.3}),az=std({color:'#3a6ab0',roughness:.4}),es=std({color:'#2a2a30',roughness:.4});
 const fus=new T.Group();const f=cyl(.55,.45,7,br,0,0,0,fus,18);f.rotation.x=PI/2;const nar=new T.Mesh(new T.SphereGeometry(.55,16,10,0,PI*2,0,PI/2),br);nar.rotation.x=PI/2;nar.position.z=3.5;fus.add(nar);const cau=new T.Mesh(new T.ConeGeometry(.45,1.6,16),br);cau.rotation.x=-PI/2;cau.position.z=-4.3;fus.add(cau);
 box(1.1,.08,7,az,0,-.05,0,fus).position.y=.05;for(let i=0;i<9;i++)[-1,1].forEach(k=>box(.02,.16,.22,std({color:'#1c2430',roughness:.1,metalness:.5}),k*.55,.15,2.4-i*.6,fus));
 box(.08,1.3,1.0,az,0,.8,-4.3,fus);box(2.6,.06,.7,br,0,.1,-4.3,fus);a.add(fus);
 a.userData.asaE=new T.Group();a.userData.asaD=new T.Group();[[a.userData.asaE,-1],[a.userData.asaD,1]].forEach(([g2,k])=>{box(4.4,.1,1.1,br,k*2.6,0,0,g2);[1.4,3.0].forEach(d=>{const m=cyl(.2,.22,1.1,es,k*d,-.05,.5,g2,12);m.rotation.x=PI/2;const h=new T.Group();box(.06,1.3,.08,es,0,0,0,h);box(1.3,.06,.08,es,0,0,0,h);h.position.set(k*d,-.05,1.08);g2.add(h);(a.userData.helices=a.userData.helices||[]).push(h)});a.add(g2)});
 return sombraJ(a)}
function nuvens(gp,n,R,y0,cor,op){const L=[];for(let i=0;i<n;i++){const sp=new T.Sprite(new T.SpriteMaterial({map:TXC.nuvemE,color:cor,transparent:true,opacity:op,depthWrite:false}));const a=sr()*PI*2,r=12+sr()*R;sp.position.set(Math.cos(a)*r,y0+(sr()-.5)*10-(y0===0?6:0),Math.sin(a)*r);sp.scale.setScalar(6+sr()*10);gp.add(sp);L.push(sp)}return L}
/* poltrona de avião (3D) */
function poltrona(){const p=new T.Group();const te=std({color:'#3a5a8a',roughness:.8}),es=std({color:'#2a2a30',metalness:.4,roughness:.4});box(.7,.14,.6,te,0,.45,0,p);box(.7,.9,.14,te,0,.92,-.28,p);box(.5,.22,.12,std({color:'#e8e8e0'}),0,1.32,-.26,p);[-.36,.36].forEach(x=>{box(.06,.08,.5,es,x,.62,0,p);box(.05,.45,.05,es,x,.22,0,p)});return sombraJ(p)}

/* ---------- CEN-120T: céu de tempestade, avião de hélice ---------- */
mkEnv('ceuT',gp=>{CT.nuvT=nuvens(gp,60,40,0,'#6a7080',.7);CT.nuvC=nuvens(gp,40,30,-30,'#f4f4f8',.9);
 const sel=plane(600,600,std({color:'#2E6A3A',roughness:.95}),gp);sel.rotation.x=-PI/2;sel.position.y=-60;const geo=new T.IcosahedronGeometry(1,0);FOLA.forEach(m=>{const im=new T.InstancedMesh(geo,m,250);const d=new T.Object3D();for(let i=0;i<250;i++){d.position.set((sr()-.5)*200,-60+sr()*2,-sr()*200+40);d.scale.setScalar(2+sr()*3);d.updateMatrix();im.setMatrixAt(i,d.matrix)}gp.add(im)});
 CT.av=aviaoH();gp.add(CT.av);CT.pecaA=new T.Group();gp.add(CT.pecaA);CT.polT=poltrona();gp.add(CT.polT);
 CT.raioT=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([v3(0,30,0),v3(1.5,22,0),v3(-1,15,0),v3(1.2,8,0),v3(0,2,0)]),40,.12,6),new T.MeshBasicMaterial({color:'#eef4ff'}));gp.add(CT.raioT);
 CT.lampT=new T.PointLight('#dfe8ff',0,80);gp.add(CT.lampT);CT.chuvaT=[];for(let i=0;i<3;i++){const c=plane(30,30,new T.MeshBasicMaterial({map:rep(TXC.chuva||TXC.nuvemE,6,3),transparent:true,opacity:.5,depthWrite:false}),gp);CT.chuvaT.push(c)}
 CT.detritos=[];for(let i=0;i<22;i++){const d=box(.1+sr()*.3,.05,.1+sr()*.4,std({color:['#e8e8ec','#3a6ab0','#2a2a30'][i%3]}),0,0,0,gp);d.userData={v:v3((sr()-.5)*4,(sr()-.2)*3,(sr()-.5)*4),r:v3(sr()*6,sr()*6,sr()*6)};CT.detritos.push(d)}
 const hemi=new T.HemisphereLight('#a8b0c8','#2a3040',.9);gp.add(hemi);const lu=dirL(gp,'#c8d0e8',1.2,v3(10,30,10),v3(0,0,0),20,2048);CT.hemiT=hemi;CT.solT=lu;
 return{nome:'Céu de tempestade',ceu:'alvorada',bg:'#4a5060',fog:['#7a8090',40,240],hemi,sol:lu,expo:.6,realce:{dofB:.2,refl:0,bloom:.5,lim:.85},
  upd(t){CT.av.userData.helices.forEach(h=>h.rotation.z=t*40);CT.chuvaT.forEach((c,i)=>{if(c.material.map)c.material.map.offset.y=(t*(2.4+i*.4))%1;c.lookAt(cam.position)})}}});

/* ---------- CEN-131: floresta amazônica ---------- */
mkEnv('selva',gp=>{const ch=plane(80,80,bump(std({map:rep(TXC.chaoMata,12,12),roughness:.9}),.05),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 [[-3.2,-3.5,13,.9],[3.6,-5,15,1.1],[-6,-9,16,1.2],[5.5,-12,14,1.0],[0,-16,17,1.3],[-9,-3,12,.9],[8.5,-2,13,1.0],[-4,-22,15,1.2],[7,-20,16,1.1],[-2,5,12,.9],[4,7,14,1.0]].forEach(([x,z,h,r])=>arvG(gp,x,z,h,r));
 for(let i=0;i<70;i++){const a=sr()*PI*2,r=2.2+sr()*14;const x=Math.cos(a)*r,z=-4+Math.sin(a)*r;if(Math.abs(x)<1.6&&z>-6&&z<3)continue;folhaG(gp,x,0,z,1+sr()*1.4,sr()*PI*2,-.4-sr()*.6)}
 for(let i=0;i<18;i++){const a=sr()*PI*2,r=4+sr()*12;moita(gp,Math.cos(a)*r,-4+Math.sin(a)*r,4,2.5+sr()*2)}
 const geo=new T.IcosahedronGeometry(1,0);FOLA.forEach(m=>{const im=new T.InstancedMesh(geo,m,60);const d=new T.Object3D();for(let i=0;i<60;i++){d.position.set((sr()-.5)*40,12+sr()*5,-sr()*40+10);d.scale.set(3+sr()*3,1.5,3+sr()*3);d.updateMatrix();im.setMatrixAt(i,d.matrix)}im.castShadow=true;gp.add(im)});
 CT.riacho=plane(1.4,30,std({map:rep(TXC.rio,1,12),color:'#9ac8d0',roughness:.05,metalness:.4}),gp);CT.riacho.rotation.x=-PI/2;CT.riacho.position.set(2.6,.03,-12);CT.riacho.rotation.z=.25;
 CT.raiosS=raiosLuz(gp,6,-4,1.6,-3,'#f4ffd0',.09);CT.borbS=borboletas(gp,8);
 CT.polS=poltrona();CT.polS.position.set(1.2,0,-1.6);CT.polS.rotation.set(0,-.8,PI*.45);gp.add(CT.polS);
 const hemi=new T.HemisphereLight('#d8f0c0','#3a4a2a',.75);gp.add(hemi);const lu=dirL(gp,'#fff0c8',1.5,v3(4,18,4),v3(0,0,-4),16,2048);CT.hemiS=hemi;CT.solS=lu;
 return{nome:'Floresta amazônica',ceu:'dia',bg:'#6a9a5a',fog:['#7aa868',8,70],hemi,sol:lu,expo:.6,realce:{dofB:.35,refl:.2,bloom:.45,lim:.82},
  upd(t){voaB(CT.borbS,t);CT.riacho.material.map.offset.y=(t*.08)%1}}});

function barco(){const b=new T.Group();const mad=std({map:rep(TXC.madeira,2,1),color:'#a06a3a',roughness:.7});const shp=new T.Shape();shp.moveTo(-.7,0);shp.quadraticCurveTo(-.8,.4,-.75,.5);shp.lineTo(.75,.5);shp.quadraticCurveTo(.8,.4,.7,0);shp.closePath();
 const h=new T.Mesh(new T.ExtrudeGeometry(shp,{depth:4,bevelEnabled:false}),mad);h.position.z=-2;b.add(h);const pr=new T.Mesh(new T.ConeGeometry(.76,1.2,3),mad);pr.rotation.set(PI/2,0,0);pr.scale.set(1,1,.45);pr.position.set(0,.28,2.5);b.add(pr);
 box(1.4,.06,.3,mad,0,.4,.6,b);box(1.4,.06,.3,mad,0,.4,-.9,b);const tol=box(1.6,.04,1.8,std({color:'#E0A030',roughness:.8,side:T.DoubleSide}),0,1.6,-1.2,b);[-1,1].forEach(k=>[-.4,-2].forEach(z=>cyl(.03,.03,1.2,mad,k*.7,1.0,z,b,6)));
 return sombraJ(b)}

/* ---------- CEN-132: rio na selva ---------- */
function cabana(){const c=new T.Group();const mad=std({map:rep(TXC.madeira||TXC.casca,1,1),color:'#8a5a32',roughness:.8});for(let i=0;i<4;i++)cyl(.07,.07,1.4,mad,(i%2?1:-1)*1.0,.7,(i<2?1:-1)*.8,c,6);box(2.3,.1,1.9,mad,0,1.4,0,c);box(2.1,1.2,1.7,std({color:'#b08050',roughness:.85}),0,2.05,0,c);
 const tel=new T.Mesh(new T.ConeGeometry(1.8,1.1,4),std({color:'#c8a050',roughness:.95}));tel.rotation.y=PI/4;tel.position.y=3.2;c.add(tel);box(.5,.8,.04,std({color:'#3a2a1a'}),0,1.9,.87,c);return sombraJ(c)}
mkEnv('rioS',gp=>{CT.rioS=plane(30,200,std({map:rep(TXC.rioM,4,30),color:'#b08858',roughness:.45,metalness:0}),gp);CT.rioS.rotation.x=-PI/2;CT.rioS.position.set(0,.0,-40);
 [-1,1].forEach(k=>{const mg=plane(40,200,bump(std({map:rep(TXC.chaoMata,8,40),roughness:.9}),.05),gp);mg.rotation.x=-PI/2;mg.position.set(k*25,.15,-40);
  const ba=plane(2,200,std({map:rep(TXC.areia,1,40),color:'#a88a60',roughness:.9}),gp);ba.rotation.x=-PI/2;ba.rotation.y=k*.25;ba.position.set(k*5.2,.07,-40);
  for(let i=0;i<26;i++)arvore(gp,k*(6.5+sr()*6),6-i*5,6+sr()*5);const livre=z=>k<0&&z<-17&&z>-31;for(let i=0;i<22;i++){const z=6-i*4.5;if(!livre(z))moita(gp,k*(5.6+sr()*1.5),z,5,3+sr()*2)}for(let i=0;i<20;i++){const z=6-i*5;if(!livre(z))folhaG(gp,k*(5.4+sr()*1.2),0,z,1.2+sr(),k>0?-PI/2:PI/2)}});
 const geo=new T.IcosahedronGeometry(1,0);FOLA.forEach(m=>{const im=new T.InstancedMesh(geo,m,120);const d=new T.Object3D();for(let i=0;i<120;i++){const k=i%2?1:-1;d.position.set(k*(10+sr()*16),3+sr()*6,8-sr()*140);d.scale.setScalar(2.5+sr()*2.5);d.updateMatrix();im.setMatrixAt(i,d.matrix)}im.castShadow=true;gp.add(im)});
 [[-3.4,-3,.3],[3.8,-9,-.4],[-2.6,-16,.6]].forEach(([x,z,ry])=>{const t=cyl(.22,.25,3,std({map:rep(TXC.casca||TXC.raiz,1,2),color:'#6a4a2e'}),x,.12,z,gp,10);t.rotation.set(0,ry,PI/2)});
 CT.barS=barco();CT.barS.scale.setScalar(.8);CT.barS.position.set(-4.4,.0,-26);CT.barS.rotation.y=.4;gp.add(CT.barS);CT.cab=cabana();CT.cab.position.set(-8,0,-29);CT.cab.rotation.y=.5;gp.add(CT.cab);
 CT.borbR=borboletas(gp,6);CT.ondasJ=[];for(let i=0;i<5;i++){const r=new T.Mesh(new T.RingGeometry(.3,.36,24),new T.MeshBasicMaterial({color:'#f4e8d0',transparent:true,opacity:0,depthWrite:false}));r.rotation.x=-PI/2;r.position.y=.04;gp.add(r);CT.ondasJ.push(r)}
 const hemi=new T.HemisphereLight('#e8f4ff','#5a5a3a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.8,v3(8,16,4),v3(0,0,-6),20,2048);CT.hemiR=hemi;CT.solR=lu;
 return{nome:'Rio na selva',ceu:'dia',bg:'#a8d0e0',fog:['#c8e0d8',20,150],hemi,sol:lu,expo:.58,realce:{dofB:.25,refl:.35,bloom:.35,lim:.86},
  upd(t){CT.rioS.material.map.offset.y=(t*.03)%1;voaB(CT.borbR,t);CT.barS.position.y=Math.sin(t*1.4)*.03}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const hideT=()=>{CT.nuvC.concat(CT.nuvT).forEach(n=>{if(n.userData.y0!=null)n.position.y=n.userData.y0});CT.av.visible=true;CT.pecaA.visible=false;CT.polT.visible=false;CT.raioT.visible=false;CT.lampT.intensity=0;CT.chuvaT.forEach(c=>c.visible=false);CT.detritos.forEach(d=>d.visible=false);CT.av.position.set(0,0,0);CT.av.rotation.set(0,0,0);
 CT.av.userData.asaE.position.set(0,0,0);CT.av.userData.asaE.rotation.set(0,0,0);CT.hemiT.intensity=.9;CT.solT.intensity=1.2;CT.solT.color.set('#c8d0e8')};
const relS=()=>{CT.hemiS.color.set('#d8f0c0');CT.hemiS.intensity=.75;CT.solS.color.set('#fff0c8');CT.solS.intensity=1.5;CT.polS.visible=false};
Object.assign(FX,{
 limpa:{s(){hideT();relS()}},
 entardecer:{s(){hideT();CT.hemiT.intensity=1.1;CT.hemiT.color.set('#ffd8b0');CT.solT.color.set('#ffb070');CT.solT.intensity=1.8},u(t){CT.av.position.set(0,Math.sin(t*1.1)*.05,t*2)}},
 voo:{s(){hideT()},u(t){CT.av.position.set(0,Math.sin(t*1.1)*.05,t*2)}},
 sacode:{s(){hideT();CT.chuvaT.forEach(c=>c.visible=true);CT.hemiT.intensity=.6;CT.solT.intensity=.6},u(t){CT.av.position.set(Math.sin(t*9)*.15,Math.sin(t*13)*.2,t*2);CT.av.rotation.set(Math.sin(t*7)*.06,0,Math.sin(t*5)*.18);CT.chuvaT.forEach((c,i)=>c.position.set(cam.position.x*.5,cam.position.y,cam.position.z-3-i*3));
  const f=(t%1.7)<.08;CT.lampT.position.set(5,8,4);CT.lampT.intensity=f?6:0}},
 raio:{s(){hideT();CT.chuvaT.forEach(c=>c.visible=true);CT.hemiT.intensity=.6;CT.solT.intensity=.6},u(t){const h=tR('hit');CT.av.position.set(0,0,t*2);CT.raioT.visible=t>h&&t<h+.25;CT.raioT.position.set(-4,-1,CT.av.position.z+.2);CT.lampT.position.set(-4,4,CT.av.position.z+2);CT.lampT.intensity=t>h&&t<h+.3?12:0;
  CT.chuvaT.forEach((c,i)=>c.position.set(cam.position.x*.5,cam.position.y,cam.position.z-3-i*3))}},
 parte:{s(){hideT();CT.chuvaT.forEach(c=>c.visible=true);CT.hemiT.intensity=.6;CT.solT.intensity=.6;CT.detritos.forEach(d=>{d.visible=true;d.position.set(-2.6,0,0)})},u(t){const k=CV.V05.f(cl01(t/1.6));const A=CT.av.userData.asaE;A.position.set(-k*3,-k*2.4,-k*1.5);A.rotation.set(k*1.2,k*.6,k*2.2);
  CT.av.rotation.set(-k*.3,0,k*.5);CT.av.position.y=-k*1.2;CT.detritos.forEach(d=>{const u=d.userData;d.position.set(-2.6+u.v.x*t,u.v.y*t-2*t*t,u.v.z*t);d.rotation.set(u.r.x*t,u.r.y*t,u.r.z*t)});CT.chuvaT.forEach((c,i)=>c.position.set(cam.position.x*.5,cam.position.y,cam.position.z-3-i*3))}},
 cai:{s(){hideT();CT.av.visible=false;CT.polT.visible=true},u(t){CT.polT.position.set(0,0,0);CT.polT.rotation.set(Math.sin(t*2)*.15,t*1.6,Math.sin(t*1.5)*.2);CT.nuvC.concat(CT.nuvT).forEach(n=>{n.userData.y0=n.userData.y0??n.position.y;n.position.y=n.userData.y0+30+((t*14+n.userData.y0*3)%40)-40})}},
 janela:{s(){hideT();CT.av.visible=false;CT.polT.visible=true;CT.polT.position.set(0,0,0);CT.polT.rotation.set(0,0,0);CT.hemiT.intensity=1.1;CT.hemiT.color.set('#ffd8b0');CT.solT.color.set('#ffb070');CT.solT.intensity=1.8}},
 acorda:{s(){hideT();relS();CT.polS.visible=true}},
 sepia:{s(){hideT();relS();CT.hemiS.color.set('#f0d8a8');CT.hemiS.intensity=.9;CT.solS.color.set('#ffc880');CT.solS.intensity=1.4}},
 riacho:{s(){hideT();relS();CT.solS.intensity=1.9}},
 noiteR:{s(){hideT();CT.hemiR.intensity=.45;CT.solR.intensity=.55;CT.solR.color.set('#ffb080')}},
 nada:{s(){hideT()},u(t){CT.ondasJ.forEach((r,i)=>{const k=((t*.8+i/5)%1);r.material.opacity=.6*(1-k);r.scale.setScalar(.5+k*3);r.position.x=SH.ox||0;r.position.z=SH.oz||0})}},
 seca:{s(){hideT();CT.ondasJ.forEach(r=>r.material.opacity=0)}},
 rioDia:{s(){hideT();CT.hemiR.intensity=.8;CT.solR.intensity=1.8;CT.solR.color.set('#fff0d0');CT.ondasJ.forEach(r=>r.material.opacity=0)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
