/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O homem que plantou uma floresta (biblioteca: CEN-109 banco de areia, CEN-110 floresta densa, CEN-111 rio de barco) =================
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

/* ---------- CEN-110: floresta densa (clareira dentro da ilha) ---------- */
mkEnv('floresta',gp=>{rio(gp);ilha(gp,0,-20,26,900,[0,-5,17]);
 const ch=plane(30,30,bump(std({map:rep(TXC.chaoMata,6,6),roughness:.9}),.04),gp);ch.rotation.x=-PI/2;ch.position.set(0,.04,-4);
 let nm=0;while(nm<30){const a=sr()*PI*2,r=3.6+sr()*8;const x=Math.cos(a)*r,z=-4.5+Math.sin(a)*r;if(z>-2.2&&Math.abs(x)<4.5)continue;moita(gp,x,z,5+Math.floor(sr()*4),4+sr()*3);nm++}
 let na=0;while(na<24){const a=sr()*PI*2,r=5+sr()*10;const x=Math.cos(a)*r,z=-5+Math.sin(a)*r;if(z>-2.5&&Math.abs(x)<6)continue;arvore(gp,x,z,5+sr()*4);na++}
 [[-2.6,.6],[2.8,.4],[-3.2,-1.4],[3.4,-1.6]].forEach(([x,z])=>moita(gp,x,z,4,3.5))
 for(let i=0;i<6;i++){const c=new T.Mesh(new T.CylinderGeometry(.2,1.0,12,10,1,true),new T.MeshBasicMaterial({color:'#fff2c0',transparent:true,opacity:.08,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));c.position.set(-4+i*1.7,5,-4-sr()*4);c.rotation.z=.35;gp.add(c)}
 CT.mudaF=new T.Group();const mf=new T.Mesh(new T.CylinderGeometry(.03,.04,.5,6),BAM);mf.position.y=.25;CT.mudaF.add(mf);for(let k=0;k<3;k++){const f=new T.Mesh(new T.ConeGeometry(.08,.3,4),FOL[k]);f.position.set((k-1)*.08,.45,0);f.rotation.z=(k-1)*.6;CT.mudaF.add(f)}CT.mudaF.position.set(.5,0,-1.2);gp.add(CT.mudaF);
 CT.bichos={};[['elefante',2.3,[-1.2,0,-4.2]],['rino',1.4,[1.0,0,-3.2]],['tigre',1.2,[-.6,0,-2.6]],['veado',1.2,[1.8,0,-4.8]]].forEach(([k,e,p])=>{const m=mkBicho(k,e);m.position.set(...p);gp.add(m);CT.bichos[k]=m});
 CT.passaros=[];for(let i=0;i<8;i++){const p=new T.Mesh(new T.ConeGeometry(.06,.25,3),std({color:['#E0303A','#F2C230','#2F6FB0'][i%3]}));p.rotation.z=PI/2;p.position.set((sr()-.5)*8,3+sr()*2,-4-sr()*4);gp.add(p);CT.passaros.push({p,v:.6+sr(),ph:sr()*7,y:p.position.y})}
 const hemi=new T.HemisphereLight('#f0f8e0','#3a4a2a',.8);gp.add(hemi);const lu=dirL(gp,'#fff2d0',1.8,v3(6,14,4),v3(0,0,-4),18,2048);
 return{nome:'Floresta densa',ceu:'dia',bg:'#a8d8f0',fog:['#cfe6d8',40,300],hemi,sol:lu,expo:.52,realce:{dofB:.3,refl:.1,bloom:.25,lim:.9},
  upd(t){CT.passaros.forEach(o=>{o.p.position.x=((o.p.position.x+5+o.v/30)%10)-5;o.p.position.y=o.y+Math.sin(t*3+o.ph)*.15});Object.values(CT.bichos).forEach(m=>{if(m.visible){const dx=cam.position.x-m.position.x,dz=cam.position.z-m.position.z;m.rotation.y=Math.atan2(dx,dz)}})}}});

/* ---------- CEN-109: banco de areia no rio (sem nenhuma árvore) ---------- */
mkEnv('areia',gp=>{CT.rioA=rio(gp);const ch=new T.Mesh(new T.CircleGeometry(1,48),bump(std({map:rep(TXC.areia,10,10),roughness:.85}),.04));ch.rotation.x=-PI/2;ch.scale.set(24,16,1);ch.position.set(0,.02,-6);gp.add(ch);
 /* margem ao longe com mato baixo */
 for(let i=0;i<30;i++){const f=new T.Mesh(new T.IcosahedronGeometry(1+sr(),0),FOL[i%4]);f.position.set(-40+i*2.8,.4,-38-sr()*4);f.scale.y=.5;gp.add(f)}
 /* cobras sem vida (tubos curvos marrons, cartunescas) */
 CT.cobras=new T.Group();for(let i=0;i<7;i++){const pts=[];const x0=-.9+(sr()-.5)*1.6,z0=-1.0-sr()*1.2;for(let k=0;k<8;k++)pts.push(new T.Vector3(x0+k*.2,.06,z0+Math.sin(k*1.3+i)*.16));const c=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),30,.06,8),std({color:['#4a3418','#3a4a18','#5a3a10'][i%3],roughness:.5}));CT.cobras.add(c)}gp.add(sombraJ(CT.cobras));
 /* mudas (aparecem uma a uma) e árvores (crescem no lapso de tempo) */
 CT.mudas=[];for(let i=0;i<14;i++){const m=new T.Group();const c=new T.Mesh(new T.CylinderGeometry(.03,.04,.5,6),BAM);c.position.y=.25;m.add(c);for(let k=0;k<3;k++){const f=new T.Mesh(new T.ConeGeometry(.08,.3,4),FOL[k]);f.position.set((k-1)*.08,.45,0);f.rotation.z=(k-1)*.6;m.add(f)}
  const a=i===0?0:(i*2.4),r=i===0?0:.6+i*.22;m.position.set(.4+Math.cos(a)*r,0,-1.0+Math.sin(a)*r*.6);gp.add(sombraJ(m));CT.mudas.push(m)}
 CT.arv=[];for(let i=0;i<70;i++){const a=sr()*PI*2,r=1.5+sr()*14;const t2=(i%3===0)?arvore(gp,Math.cos(a)*r,-6+Math.sin(a)*r*.7,3+sr()*4):moita(gp,Math.cos(a)*r,-6+Math.sin(a)*r*.7,4,3+sr()*2);sombraJ(t2);t2.userData.d=r/16;CT.arv.push(t2)}
 CT.calor=[];for(let i=0;i<5;i++){const p=plane(8,1.2,new T.MeshBasicMaterial({color:'#fff0c0',transparent:true,opacity:.06,depthWrite:false,blending:T.AdditiveBlending}),gp);p.position.set(0,.6+i*.35,-3-i);CT.calor.push(p)}
 CT.solA=glowSpr('#fff2b0',6,1);CT.solA.position.set(6,16,-30);gp.add(CT.solA);
 const hemi=new T.HemisphereLight('#fff4e0','#8a7050',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d0',2.1,v3(8,16,-6),v3(0,0,-3),20,2048);CT.solAL=lu;
 return{nome:'Banco de areia no rio',ceu:'dia',bg:'#f0d8b0',fog:['#f2dcb8',20,120],hemi,sol:lu,expo:.6,realce:{dofB:.25,refl:.25,bloom:.4,lim:.82},
  upd(t){CT.calor.forEach((p,i)=>{p.position.y=.6+i*.35+Math.sin(t*3+i)*.05;p.material.opacity=CT.calorOn?.08+.04*Math.sin(t*5+i):0})}}});

/* ---------- CEN-111: rio de barco ---------- */
function barco(){const b=new T.Group();const mad=std({map:rep(TXC.madeira,2,1),color:'#a06a3a',roughness:.7});const shp=new T.Shape();shp.moveTo(-.7,0);shp.quadraticCurveTo(-.8,.4,-.75,.5);shp.lineTo(.75,.5);shp.quadraticCurveTo(.8,.4,.7,0);shp.closePath();
 const h=new T.Mesh(new T.ExtrudeGeometry(shp,{depth:4,bevelEnabled:false}),mad);h.position.z=-2;b.add(h);const pr=new T.Mesh(new T.ConeGeometry(.76,1.2,3),mad);pr.rotation.set(PI/2,0,0);pr.scale.set(1,1,.45);pr.position.set(0,.28,2.5);b.add(pr);
 box(1.4,.06,.3,mad,0,.4,.6,b);box(1.4,.06,.3,mad,0,.4,-.9,b);const tol=box(1.6,.04,1.8,std({color:'#E0A030',roughness:.8,side:T.DoubleSide}),0,1.6,-1.2,b);[-1,1].forEach(k=>[-.4,-2].forEach(z=>cyl(.03,.03,1.2,mad,k*.7,1.0,z,b,6)));
 return sombraJ(b)}
mkEnv('barco',gp=>{CT.rioB=rio(gp);ilha(gp,-14,-30,22,700);for(let i=0;i<16;i++)moita(gp,-6-sr()*3,-2-i*2.5,6,5+sr()*3);for(let i=0;i<8;i++)arvore(gp,-8-sr()*3,-1-i*4,6+sr()*3);
 const mar=new T.Mesh(new T.CircleGeometry(1,40),std({map:rep(TXC.areia,4,4)}));mar.rotation.x=-PI/2;mar.scale.set(4,30,1);mar.position.set(-6.5,.01,-14);gp.add(mar);
 CT.bar=barco();CT.bar.position.set(.6,0,-1.2);CT.bar.rotation.y=.15;gp.add(CT.bar);
 const hemi=new T.HemisphereLight('#f0f6ff','#5a6a4a',.8);gp.add(hemi);const lu=dirL(gp,'#fff2d8',1.8,v3(8,14,6),v3(0,0,-4),18,2048);
 return{nome:'Rio de barco',ceu:'dia',bg:'#a8d8f0',fog:['#d8ecf0',16,150],hemi,sol:lu,expo:.55,realce:{dofB:.25,refl:.3,bloom:.25,lim:.9},
  upd(t){CT.rioB.material.map.offset.set(t*.01,t*.004);CT.bar.position.y=Math.sin(t*1.5)*.03;CT.bar.rotation.z=Math.sin(t*1.2)*.02}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{Object.values(CT.bichos).forEach(m=>m.visible=false);CT.mudaF.visible=false;CT.mudas.forEach(m=>{m.visible=false;m.scale.setScalar(1)});CT.arv.forEach(a=>{a.visible=false;a.scale.setScalar(1)});CT.cobras.visible=false;CT.calorOn=false;
 CT.solAL.position.set(8,16,-6);CT.rioA.position.y=-.05};
const nMudas=n=>CT.mudas.forEach((m,i)=>m.visible=i<n);
const bichoSurge=(k,t)=>{const m=CT.bichos[k];m.visible=true;const e=CV.V11.f(cl01((t-.1)/.4));m.scale.setScalar(Math.max(.01,e))};
Object.assign(FX,{
 limpa:{s(){reset()}},
 vazante:{s(){reset()},u(t){const k=CV.V05.f(cl01(t/Math.max(.8,SH.dur)));CT.rioA.position.y=lp(.25,-.05,k)}},
 cobras:{s(){reset();CT.cobras.visible=true;CT.calorOn=true}},
 calor:{s(){reset();CT.cobras.visible=true;CT.calorOn=true}},
 muda1:{s(){reset()},u(t){const m=CT.mudas[0];m.visible=true;m.scale.setScalar(Math.max(.01,CV.V11.f(cl01((t-.3)/.4))))}},
 mudas:{s(){reset();nMudas(SH.n0||3)},u(t){const n0=SH.n0||3,n1=SH.n1||n0;CT.mudas.forEach((m,i)=>{if(i>=n0&&i<n1){const tt=(i-n0)/(n1-n0)*(SH.dur*.7);m.visible=t>tt;m.scale.setScalar(Math.max(.01,CV.V11.f(cl01((t-tt)/.35))))}})}},
 cresce:{s(){reset();nMudas(14)},u(t){const D=Math.max(1,SH.dur);CT.arv.forEach(a=>{const k=CV.V05.f(cl01((t/D-a.userData.d*.5)*1.6));a.visible=k>.01;a.scale.setScalar(Math.max(.01,k))});CT.mudas.forEach(m=>m.scale.setScalar(1+3*CV.V05.f(cl01(t/D))));const an=t/D*PI*2.5;CT.solAL.position.set(Math.cos(an)*16,10+Math.sin(an)*8,-6)}},
 bicho:{s(){reset()},u(t){bichoSurge(SH.bicho,t)}},
 bichos:{s(){reset();['veado','elefante'].forEach(k=>{CT.bichos[k].visible=true;CT.bichos[k].scale.setScalar(1)})}},
 plantaF:{s(){reset()},u(t){CT.mudaF.visible=true;CT.mudaF.scale.setScalar(Math.max(.01,CV.V11.f(cl01((t-.6)/.4))))}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
