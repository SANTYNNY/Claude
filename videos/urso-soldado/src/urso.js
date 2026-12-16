/* gradação de cor do vídeo (07-paleta: acabamento): mais saturação e contraste, como os originais */
const GRADE='saturate(1.2) contrast(1.06)';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O Urso que Virou Soldado (biblioteca: CEN-42 a CEN-46) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo. */
{
/* ---------- texturas novas (1024 px, com relevo) ---------- */
const TXF={
 /* pasto de verão: verde vivo com tufos e trevos */
 pasto:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#5f8f3a';g.fillRect(0,0,w,h);const nz=mkNoise(31,32,32);
  for(let i=0;i<260;i++){const x=sr()*w,y=sr()*h,r=20+sr()*70,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(120,170,70,.35)':'rgba(50,90,30,.3)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<26000;i++){const x=sr()*w,y=sr()*h,v=sr();g.strokeStyle=v<.45?'#77a84a':v<.8?'#4a7a2c':v<.97?'#93c160':'#e8e2a0';g.lineWidth=1+sr()*1.5;g.beginPath();g.moveTo(x,y);g.lineTo(x+sr()*4-2,y-3-sr()*6);g.stroke()}}),
 /* terra batida clara de estrada de verão, com marcas de roda */
 chaoClaro:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#a88c62';g.fillRect(0,0,w,h);
  for(let i=0;i<160;i++){const x=sr()*w,y=sr()*h,r=10+sr()*50,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(80,60,35,.25)':'rgba(220,200,160,.25)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<9000;i++){const v=sr();g.fillStyle=v<.5?'#8f7550':v<.85?'#c2a77a':'#6a573b';g.fillRect(sr()*w,sr()*h,1+sr()*3,1+sr()*3)}
  [.3,.7].forEach(k=>{g.fillStyle='rgba(70,52,30,.28)';g.fillRect(w*k-26,0,52,h);for(let y=0;y<h;y+=9){g.fillStyle='rgba(50,36,20,.25)';g.fillRect(w*k-22,y,44,3)}})}),
 /* lona de barraca e de caminhão: trama oliva com costuras */
 lona:cvs(512,512,(g,w,h)=>{g.fillStyle='#6f6a45';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=4)for(let x=0;x<w;x+=4){g.fillStyle=((x+y)/4)%2?'rgba(30,28,10,.18)':'rgba(255,250,200,.08)';g.fillRect(x,y,4,2)}
  g.strokeStyle='rgba(30,26,12,.5)';g.lineWidth=3;g.setLineDash([10,7]);[128,384].forEach(x=>{g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()});g.setLineDash([]);suja(g,w,h,.6)}),
 /* borracha do tanque inflável: oliva fosco, costuras e remendos */
 borracha:cvs(1024,512,(g,w,h)=>{g.fillStyle='#5a6640';g.fillRect(0,0,w,h);
  for(let i=0;i<90;i++){const x=sr()*w,y=sr()*h,r=20+sr()*60,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(255,255,220,.08)':'rgba(0,0,0,.12)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  g.strokeStyle='rgba(25,28,15,.6)';g.lineWidth=4;for(let x=64;x<w;x+=170){g.beginPath();g.moveTo(x,0);g.lineTo(x+sr()*10,h);g.stroke()}
  g.strokeStyle='rgba(220,220,190,.18)';g.lineWidth=2;g.setLineDash([6,6]);for(let x=70;x<w;x+=170){g.beginPath();g.moveTo(x,0);g.lineTo(x+sr()*10,h);g.stroke()}g.setLineDash([]);
  for(let i=0;i<5;i++){const x=sr()*w,y=sr()*h;g.fillStyle='#4f5a37';g.strokeStyle='rgba(20,20,10,.6)';g.lineWidth=3;g.beginPath();g.roundRect(x,y,50,34,8);g.fill();g.stroke()}}),
 /* concreto de casamata: formas de tábua e manchas de chuva */
 concreto:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#8d8f8a';g.fillRect(0,0,w,h);
  for(let y=0;y<h;y+=64){g.fillStyle=`rgba(${sr()<.5?'0,0,0':'255,255,255'},${.04+sr()*.05})`;g.fillRect(0,y,w,64);g.fillStyle='rgba(0,0,0,.18)';g.fillRect(0,y,w,2)}
  for(let i=0;i<4000;i++){g.fillStyle=sr()<.5?'rgba(60,60,58,.5)':'rgba(190,190,182,.4)';g.fillRect(sr()*w,sr()*h,2,2)}
  for(let i=0;i<40;i++){const x=sr()*w;const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(40,42,38,.25)');gr.addColorStop(1,'rgba(40,42,38,0)');g.fillStyle=gr;g.fillRect(x,0,6+sr()*20,h*(.2+sr()*.6))}suja(g,w,h,1)}),
 /* água do Reno à noite: ondinhas com brilho de lua */
 agua:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#0f1a33';g.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const x=sr()*w,y=sr()*h,l=10+sr()*40;g.strokeStyle=sr()<.8?'rgba(60,90,140,.35)':'rgba(200,215,255,.35)';g.lineWidth=1.5;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+l/2,y-3,x+l,y);g.stroke()}}),
 /* parede de arquivo: lambri verde-escuro */
 lambri:cvs(512,512,(g,w,h)=>{g.fillStyle='#34463a';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=64){g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x,0,3,h);g.fillStyle='rgba(255,255,255,.07)';g.fillRect(x+3,0,2,h)}g.fillStyle='#4a3626';g.fillRect(0,h*.62,w,18);suja(g,w,h,.8)})
};
const repF=(t,x,y)=>{const n=rep(t,x,y);return n};
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const pastoM=bump(std({map:repF(TXF.pasto,40,40),roughness:1}),.03),pastoPerto=bump(std({map:repF(TXF.pasto,12,12),roughness:1}),.03);
const chaoM=bump(std({map:repF(TXF.chaoClaro,2,24),roughness:.95}),.05);
const lonaM=bump(std({map:repF(TXF.lona,2,2),roughness:.9,side:T.DoubleSide}),.03);
const concM=bump(std({map:repF(TXF.concreto,2,1),roughness:.95}),.06);
const folhaM=std({color:'#3d6a2a',roughness:1}),folhaE=std({color:'#2d5220',roughness:1}),troncoM=std({color:'#6a5640',roughness:.9});
const sombraM=new T.MeshBasicMaterial({color:'#000',transparent:true,opacity:.3,depthWrite:false});

/* árvore baixa e redonda (macieira) e arbusto da cerca viva */
function arvore(par,x,z,s=1,fruta){cyl(.14*s,.2*s,1.6*s,troncoM,x,.8*s,z,par,7);[[0,2.1,0,1.25],[.7,1.8,.3,.9],[-.6,1.9,-.2,.95],[.1,2.6,.1,.8]].forEach(([a,b,c,r])=>{const m=new T.Mesh(new T.IcosahedronGeometry(r*s,1),sr()<.5?folhaM:folhaE);m.position.set(x+a*s,b*s,z+c*s);m.castShadow=m.receiveShadow=true;par.add(m)});
 if(fruta)for(let i=0;i<10;i++){const m=new T.Mesh(new T.SphereGeometry(.07*s,8,6),std({color:'#C8302C',roughness:.5}));const a=sr()*PI*2,e=sr()*1.2;m.position.set(x+Math.cos(a)*1.1*s,(1.8+e*.8)*s,z+Math.sin(a)*1.1*s);par.add(m)}}
function cercaViva(par,x0,z0,x1,z1,h=2.4){const n=Math.ceil(Math.hypot(x1-x0,z1-z0)/1.1);for(let i=0;i<=n;i++){const k=i/n,x=lp(x0,x1,k),z=lp(z0,z1,k);
 const m=new T.Mesh(new T.IcosahedronGeometry(1+sr()*.35,1),sr()<.5?folhaM:folhaE);m.position.set(x+sr()*.3,h*.5+sr()*.4,z+sr()*.3);m.scale.set(1,h/2,1);m.castShadow=m.receiveShadow=true;par.add(m)}
 const b=new T.Mesh(new T.BoxGeometry(Math.abs(x1-x0)+1.4,.9,Math.abs(z1-z0)+1.4),std({color:'#4f3e2a',roughness:1}));b.position.set((x0+x1)/2,.3,(z0+z1)/2);b.receiveShadow=true;par.add(b)}

/* ---------- texturas do urso (1024 px, com relevo) ---------- */
const TXU={
 /* areia do deserto do Irã: dourada, com ondulações de vento */
 areia:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#d9b77a';g.fillRect(0,0,w,h);
  for(let i=0;i<200;i++){const x=sr()*w,y=sr()*h,r=20+sr()*80,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(255,230,180,.25)':'rgba(160,110,60,.2)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  g.strokeStyle='rgba(150,105,55,.22)';g.lineWidth=3;for(let y=0;y<h;y+=22){g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,y+Math.sin(x*.03+y)*6);g.stroke()}
  for(let i=0;i<9000;i++){const v=sr();g.fillStyle=v<.5?'#c9a46a':v<.85?'#ead0a0':'#9a7444';g.fillRect(sr()*w,sr()*h,1+sr()*2,1+sr()*2)}}),
 /* rocha calcária de Monte Cassino: cinza quente, com fendas */
 rocha:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#a39a88';g.fillRect(0,0,w,h);
  for(let i=0;i<260;i++){const x=sr()*w,y=sr()*h,r=20+sr()*90,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(230,222,200,.3)':'rgba(70,62,50,.25)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  g.strokeStyle='rgba(50,44,36,.45)';g.lineWidth=2;for(let i=0;i<70;i++){let x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);for(let k=0;k<6;k++){x+=sr()*40-20;y+=sr()*30;g.lineTo(x,y)}g.stroke()}
  for(let i=0;i<7000;i++){g.fillStyle=sr()<.5?'rgba(80,72,60,.5)':'rgba(220,214,196,.45)';g.fillRect(sr()*w,sr()*h,2,2)}}),
 /* terra revolvida pela batalha */
 terraB:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#7a6248';g.fillRect(0,0,w,h);
  for(let i=0;i<300;i++){const x=sr()*w,y=sr()*h,r=10+sr()*60,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(40,30,20,.35)':'rgba(170,150,110,.3)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<12000;i++){const v=sr();g.fillStyle=v<.5?'#5e4a34':v<.85?'#9a8262':'#3a2e22';g.fillRect(sr()*w,sr()*h,1+sr()*3,1+sr()*3)}}),
 /* água do porto de dia */
 mar:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#2f6f9a';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){const x=sr()*w,y=sr()*h,l=10+sr()*40;g.strokeStyle=sr()<.75?'rgba(20,60,95,.4)':'rgba(220,240,255,.45)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+l/2,y-4,x+l,y);g.stroke()}}),
 /* casco de navio pintado de cinza, com ferrugem e rebites */
 casco:cvs(1024,512,(g,w,h)=>{g.fillStyle='#6b7480';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=128){g.fillStyle='rgba(0,0,0,.18)';g.fillRect(x,0,3,h)}for(let y=0;y<h;y+=64){g.fillStyle='rgba(0,0,0,.15)';g.fillRect(0,y,w,3);for(let x=8;x<w;x+=24){g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x,y+8,3,3)}}
  for(let i=0;i<40;i++){const x=sr()*w,y=sr()*h*.6;const gr=g.createLinearGradient(0,y,0,y+120);gr.addColorStop(0,'rgba(140,70,30,.45)');gr.addColorStop(1,'rgba(140,70,30,0)');g.fillStyle=gr;g.fillRect(x,y,4+sr()*8,120)}
  g.fillStyle='#7a2a22';g.fillRect(0,h*.82,w,h*.18)})
};
const areiaM=bump(std({map:rep(TXU.areia,30,30),roughness:1}),.04),rochaM=bump(std({map:rep(TXU.rocha,3,3),roughness:.95}),.08);
const terraBM=bump(std({map:rep(TXU.terraB,20,20),roughness:1}),.06),tabuaM=bump(std({map:rep(TXM.tabua,2,6),roughness:.85}),.035);
const sacoM=bump(std({map:rep(TXM.saco,3,1),roughness:.95}),.05);
const URSO={};
/* fumaça: sprites cinza macios que sobem e crescem */
const fumTex=cvs(128,128,(g)=>{for(let i=0;i<14;i++){const x=40+sr()*48,y=40+sr()*48,r=18+sr()*26,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)}});
function fumaca(par,x,y,z,s,cor,n=6){const L=[];for(let i=0;i<n;i++){const sp=new T.Sprite(new T.SpriteMaterial({map:fumTex,color:cor,transparent:true,depthWrite:false,opacity:.75}));sp.userData={x:x+(sr()-.5)*s*.6,y,z:z+(sr()-.5)*s*.6,s,ph:i/n};par.add(sp);L.push(sp)}return L}
function fumUpd(L,t,v=.08){L.forEach(sp=>{const u=sp.userData,k=(t*v+u.ph)%1;sp.position.set(u.x+k*u.s*.4,u.y+k*u.s*2.2,u.z);sp.scale.setScalar(u.s*(.5+k*1.3));sp.material.opacity=.7*Math.sin(PI*k)})}
/* caixa de munição 3D */
const caixaTex=cvs(256,160,(g,w,h)=>{g.fillStyle='#6f5f36';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=40){g.fillStyle='rgba(0,0,0,.2)';g.fillRect(0,y,w,3)}g.fillStyle='#E5B714';g.font='900 34px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('25 PDR',w/2,h/2+12);suja(g,w,h,.5)});
const caixaM=bump(std({map:caixaTex,roughness:.85}),.02);
const caixa=(par,x,y,z,r=0)=>{const b=box(.8,.45,.5,caixaM,x,y+.225,z,par);b.rotation.y=r;return b};

/* ---------- CEN-42: encosta de Monte Cassino (1944, dia enfumaçado) ---------- */
mkEnv('cassino',gp=>{
 const geo=new T.PlaneGeometry(300,300,90,90),ps=geo.attributes.position;
 for(let i=0;i<ps.count;i++){const x=ps.getX(i),y=ps.getY(i);const d=y;ps.setZ(i,Math.max(0,(d-6))*.28+Math.sin(x*.12)*1.2*Math.min(1,Math.max(0,d-4)/20)+(fbm?0:0))}geo.computeVertexNormals();
 const ch=new T.Mesh(geo,terraBM);ch.rotation.x=-PI/2;ch.receiveShadow=true;gp.add(ch);
 /* crateras */
 [[-3,-4],[4,-9],[-6,-14],[2.5,2],[7,-3]].forEach(([x,z])=>{const c=new T.Mesh(new T.CircleGeometry(1.4,24),std({color:'#3a2e22',roughness:1}));c.rotation.x=-PI/2;c.position.set(x,.02,z);gp.add(c);const r=new T.Mesh(new T.TorusGeometry(1.45,.22,8,24),terraBM);r.rotation.x=-PI/2;r.position.set(x,.05,z);r.castShadow=r.receiveShadow=true;gp.add(r)});
 /* rochas */
 for(let i=0;i<70;i++){const x=(sr()-.5)*60,z=-6-sr()*60;const s=.4+sr()*1.6;const m=new T.Mesh(new T.IcosahedronGeometry(s,0),rochaM);m.position.set(x,Math.max(0,(-z-6))*.28+s*.3,z);m.rotation.set(sr()*3,sr()*3,0);m.castShadow=m.receiveShadow=true;gp.add(m)}
 /* mosteiro em ruínas no topo */
 const pedM=bump(std({map:rep(TXU.rocha,2,1),color:'#e8e0cc',roughness:.9}),.05),top=v3(0,19,-75);
 [[0,0,30,7,8],[-12,4,6,11,8],[12,3,6,9,8],[0,6,10,6,6]].forEach(([x,y,w,h,d])=>{const b=box(w,h,d,pedM,top.x+x,top.y+y+h/2-4,top.z,gp)});
 for(let i=0;i<9;i++){box(1.1,2,.3,std({color:'#2b2622'}),top.x-11+i*2.7,top.y+1.5,top.z+4.05,gp)}
 for(let i=0;i<14;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.8+sr()*1.4,0),pedM);m.position.set(top.x+(sr()-.5)*34,top.y-3+sr()*2,top.z+5+sr()*4);m.castShadow=true;gp.add(m)}
 /* muro de sacos de areia e pilha de caixas de munição */
 for(let i=0;i<14;i++)for(let k=0;k<3;k++){const s=new T.Mesh(new T.BoxGeometry(.7,.28,.42),sacoM);s.position.set(-4.5+i*.68+(k%2)*.34,.14+k*.27,1.2);s.castShadow=s.receiveShadow=true;gp.add(s)}
 URSO.pilha=[];[[3.2,0,-1.2],[4.05,0,-1.2],[3.6,.45,-1.2],[3.2,0,-1.75],[4.05,0,-1.75]].forEach(([x,y,z])=>URSO.pilha.push(caixa(gp,x,y,z,(sr()-.5)*.2)));
 URSO.caixaVoa=caixa(gp,0,0,0);URSO.caixaVoa.visible=false;
 /* trilha de caixas subindo a encosta */
 for(let i=0;i<8;i++)caixa(gp,-2+(i%2)*.6,Math.max(0,(i*3+4-6))*.28,-4-i*3,sr());
 /* fumaça e clarões */
 URSO.fum=[...fumaca(gp,-10,3,-30,6,'#5e5c58',9),...fumaca(gp,12,5,-38,7,'#6e6a64',9),...fumaca(gp,0,18,-72,10,'#4c4a48',10),...fumaca(gp,-6,.5,-12,3.5,'#55534f',6),...fumaca(gp,8,1,-16,4,'#605d58',6)];
 URSO.boom=glowSpr('#FFB45A',4,0);URSO.boom.position.set(-3,1.2,-7);gp.add(URSO.boom);URSO.boomL=new T.PointLight('#FFB45A',0,30,2);URSO.boomL.position.set(-3,2,-7);gp.add(URSO.boomL);
 URSO.boomF=fumaca(gp,-3,.5,-7,3.2,'#4a4844',7);
 const hemi=new T.HemisphereLight('#e8dcc4','#5a4a36',.8);gp.add(hemi);const lu=dirL(gp,'#ffe2b8',2.0,v3(-25,32,20),v3(0,0,-6),30);
 return{nome:'Encosta de Monte Cassino',ceu:'dia',fog:['#b9bdbd',45,240],hemi,sol:lu,upd:(t)=>fumUpd(URSO.fum,t)}});

/* ---------- CEN-43: acampamento no deserto do Irã ---------- */
let placaEmb;
mkEnv('deserto',gp=>{const ch=plane(400,400,areiaM,gp);ch.rotation.x=-PI/2;ch.position.set(0,0,-60);
 /* dunas e montanhas ao longe */
 for(let i=0;i<9;i++){const m=new T.Mesh(new T.ConeGeometry(18+sr()*16,10+sr()*14,7),std({color:sr()<.5?'#c49a68':'#b0855a',roughness:1}));m.position.set(-110+i*28,4,-130-sr()*40);m.castShadow=m.receiveShadow=true;gp.add(m)}
 for(let i=0;i<14;i++){const m=new T.Mesh(new T.SphereGeometry(6+sr()*6,20,10,0,PI*2,0,PI/2),areiaM);m.scale.y=.25;m.position.set((sr()-.5)*120,0,-30-sr()*60);m.receiveShadow=true;gp.add(m)}
 /* barracas de lona */
 const barraca=(x,z,r,s=1)=>{const g2=new T.Group();const m=new T.Mesh(new T.CylinderGeometry(1.7,1.7,3.6,3,1,true),lonaM);m.rotation.set(PI/2,0,PI/2);m.position.y=.85;m.castShadow=m.receiveShadow=true;g2.add(m);
  const fr=new T.Mesh(new T.CircleGeometry(1.7,3),std({color:'#2a2216'}));fr.rotation.set(0,PI/2,PI/2);fr.position.set(1.79,.85,0);g2.add(fr);g2.position.set(x,0,z);g2.rotation.y=r;g2.scale.setScalar(s);gp.add(g2)};
 barraca(-6,-8,.4);barraca(-9,-2,1.2);barraca(6,-11,-.5);barraca(10,-4,-1.1);barraca(-2,-16,.1,1.2);
 /* caminhão de suprimentos com o emblema na porta */
 const cam=new T.Group(),olv=std({color:'#8A7248',roughness:.6});box(2.4,1.6,4,lonaM,0,2.0,-.6,cam);box(2.4,1.8,1.8,olv,0,1.5,2.4,cam);box(2.5,.35,6.4,std({color:'#2b2b26'}),0,.7,.6,cam);
 [[-1.15,2.3],[1.15,2.3],[-1.15,-1.6],[1.15,-1.6]].forEach(([x,z])=>{const r=cyl(.5,.5,.38,std({color:'#1b1b1e',roughness:.85}),x,.5,z,cam,18);r.rotation.z=PI/2});
 box(1.9,.6,.05,std({color:'#26314d',roughness:.1,metalness:.5}),0,1.95,3.31,cam);
 const embT=cvs(512,512,(g,w,h)=>{g.fillStyle='#8A7248';g.fillRect(0,0,w,h);g.fillStyle='#f3ead6';g.beginPath();g.arc(w/2,h/2,232,0,7);g.fill();g.strokeStyle='#231819';g.lineWidth=14;g.stroke();
  /* urso em pé de perfil carregando um projétil (símbolo real da 22ª Companhia) */
  g.save();g.translate(w/2+20,h/2+44);g.scale(.72,.72);g.lineWidth=12;g.strokeStyle='#231819';g.lineJoin='round';
  const F=(f,c)=>{g.fillStyle=c;g.beginPath();f();g.fill();g.stroke()};
  F(()=>{g.moveTo(-30,170);g.lineTo(-22,90);g.lineTo(10,90);g.lineTo(6,170);g.closePath()},'#57361F');F(()=>{g.moveTo(30,170);g.lineTo(34,90);g.lineTo(64,90);g.lineTo(66,170);g.closePath()},'#57361F');
  F(()=>{g.moveTo(40,0);g.lineTo(52,-160);g.lineTo(78,-158);g.lineTo(70,0);g.closePath()},'#57361F');
  F(()=>{g.ellipse(20,50,84,104,.1,0,7)},'#7A4E2E');
  F(()=>{g.arc(-78,-96,20,0,7)},'#7E5530');F(()=>{g.arc(-22,-100,20,0,7)},'#7E5530');
  F(()=>{g.arc(-52,-50,58,0,7)},'#A8773F');F(()=>{g.ellipse(-104,-36,34,24,-.1,0,7)},'#E8D2AE');
  g.fillStyle='#231819';g.beginPath();g.ellipse(-134,-42,10,8,0,0,7);g.fill();g.beginPath();g.arc(-66,-62,7,0,7);g.fill();
  g.save();g.translate(10,-182);g.rotate(-.12);F(()=>{g.moveTo(-120,-24);g.lineTo(70,-24);g.quadraticCurveTo(140,0,70,24);g.lineTo(-120,24);g.closePath()},'#D9A931');g.fillStyle='#8a6a1e';g.fillRect(-120,-24,24,48);g.strokeRect(-120,-24,24,48);g.restore();
  F(()=>{g.moveTo(16,10);g.lineTo(8,-158);g.lineTo(34,-160);g.lineTo(46,8);g.closePath()},'#7A4E2E');
  g.restore()});
 const emb=new T.Mesh(new T.PlaneGeometry(1.2,1.2),std({map:embT,roughness:.7}));emb.position.set(1.23,1.55,2.4);emb.rotation.y=PI/2;cam.add(emb);
 cam.position.set(4,0,-3);cam.rotation.y=-.5;gp.add(cam);URSO.cam=cam;
 /* placa grande do emblema (FX emblema) */
 placaEmb=new T.Mesh(new T.PlaneGeometry(2.6,2.6),std({map:embT,roughness:.7,emissive:'#fff',emissiveMap:embT,emissiveIntensity:.05}));placaEmb.position.set(0,2.3,-1);placaEmb.castShadow=true;placaEmb.visible=false;gp.add(placaEmb);
 /* mastro com bandeira polonesa */
 beam(v3(-3,0,-5),v3(-3,6,-5),.06,std({color:'#cfcfcf',metalness:.7}),gp);
 const bT=cvs(256,160,(g,w,h)=>{g.fillStyle='#f4f2ec';g.fillRect(0,0,w,h/2);g.fillStyle='#D4213D';g.fillRect(0,h/2,w,h/2)});
 const bd=new T.Mesh(new T.PlaneGeometry(1.8,1.1,12,4),std({map:bT,side:T.DoubleSide,roughness:.8}));bd.position.set(-2.1,5.35,-5);bd.castShadow=true;gp.add(bd);URSO.bandeira=bd;
 /* caixotes, tambores e fogueira apagada */
 caixa(gp,-1.6,0,-3.2,.3);caixa(gp,-1.0,0,-3.6,-.2);caixa(gp,-1.3,.45,-3.4,.1);
 [[2,-6],[2.6,-6.3],[2.3,-5.6]].forEach(([x,z])=>cyl(.32,.32,.9,std({color:'#5a6640',metalness:.4,roughness:.5}),x,.45,z,gp,16));
 /* arbustos secos */
 for(let i=0;i<30;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.3+sr()*.4,0),std({color:sr()<.5?'#8a8a4a':'#6f6a3a',roughness:1}));m.position.set((sr()-.5)*50,.2,-sr()*40+6);m.scale.y=.6;m.castShadow=true;gp.add(m)}
 const hemi=new T.HemisphereLight('#d8ecff','#b08a5a',.85);gp.add(hemi);const lu=dirL(gp,'#fff0d0',2.3,v3(22,36,14),v3(0,0,-4),26);
 return{nome:'Acampamento no deserto do Irã',ceu:'dia',fog:['#f0dcc0',50,220],hemi,sol:lu,lua:v3(60,20,-200),
  upd:(t)=>{const p=URSO.bandeira.geometry.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i);p.setZ(i,Math.sin(x*3-t*5)*.12*(x+.9))}p.needsUpdate=true}}});

/* ---------- CEN-44: cais com o navio para a Itália ---------- */
mkEnv('cais',gp=>{const mar=new T.Mesh(new T.PlaneGeometry(400,400),std({map:rep(TXU.mar,30,30),roughness:.15,metalness:.4}));mar.rotation.x=-PI/2;mar.position.set(0,-.6,-60);mar.receiveShadow=true;gp.add(mar);URSO.mar=mar;
 const pier=box(12,.4,60,tabuaM,0,-.2,-10,gp);
 for(let i=0;i<10;i++)[-5.8,5.8].forEach(x=>cyl(.22,.22,2,std({color:'#4a3626',roughness:.9}),x,-1,-38+i*6,gp,10));
 [[-5.2,-2],[-5.2,-9],[5.2,-5]].forEach(([x,z])=>{cyl(.25,.3,.5,std({color:'#2b2b2e',metalness:.6}),x,.25,z,gp,14);cyl(.35,.35,.08,std({color:'#2b2b2e',metalness:.6}),x,.52,z,gp,14)});
 /* navio de transporte: casco, superestrutura e chaminé */
 const cM=bump(std({map:rep(TXU.casco,4,1),roughness:.6,metalness:.3}),.02);
 const casco=box(9,7,40,cM,11.5,2.2,-20,gp);const proa=new T.Mesh(new T.CylinderGeometry(4.5,4.5,7,3,1),cM);proa.position.set(11.5,2.2,0);proa.rotation.y=PI/2;proa.castShadow=true;gp.add(proa);
 box(7,3.5,10,std({color:'#e8e4dc',roughness:.7}),11.5,7.4,-24,gp);for(let i=0;i<6;i++)box(.8,.6,.06,std({color:'#26314d',roughness:.1,metalness:.5}),8.3,7.8,-28+i*1.6,gp).rotation.y=PI/2;
 cyl(1.1,1.2,4,std({color:'#2b2b2e',roughness:.6}),11.5,11,-26,gp,18);box(2.3,.5,2.3,std({color:'#C8302C'}),11.5,12.6,-26,gp);
 /* prancha de embarque */
 const pr=box(1.6,.12,5,tabuaM,6.2,1.6,-6,gp);pr.rotation.z=.45;pr.rotation.y=PI/2;
 /* placa: proibido animais */
 URSO.placaProib=textPlane('PROIBIDO\nANIMAIS',2.2,1.4,{bg:'#f3ead6',fg:'#C8302C',border:'#C8302C',cast:true,fs:110});URSO.placaProib.position.set(4.1,1.75,-4.2);URSO.placaProib.rotation.y=-.35;gp.add(URSO.placaProib);
 beam(v3(4.1,0,-4.2),v3(4.1,1.05,-4.2),.06,std({color:'#4a3626'}),gp);
 /* carga no cais */
 caixa(gp,-3,0,-6,.2);caixa(gp,-2.3,0,-6.3,-.1);caixa(gp,-2.7,.45,-6.1,0);cyl(.32,.32,.9,std({color:'#7a2a1e',metalness:.4,roughness:.5}),-3.6,.45,-3.2,gp,16);
 /* gaivotas */
 URSO.gaivotas=[0,1,2].map(i=>{const s=new T.Group();[-1,1].forEach(k=>{const a=new T.Mesh(new T.PlaneGeometry(.5,.12),std({color:'#f4f2ec',side:T.DoubleSide}));a.position.x=k*.25;s.add(a)});s.position.set(-4+i*3,8+i,-20);gp.add(s);return s});
 const hemi=new T.HemisphereLight('#d8ecff','#5a6a7a',.85);gp.add(hemi);const lu=dirL(gp,'#fff0d8',2.1,v3(-20,34,18),v3(0,0,-6),26);
 return{nome:'Cais e navio de transporte',ceu:'dia',fog:['#d6e6f2',50,240],hemi,sol:lu,
  upd:(t)=>{URSO.mar.material.map.offset.set(t*.01,t*.006);URSO.gaivotas.forEach((s,i)=>{s.position.x=-4+i*3+Math.sin(t*.4+i)*3;s.children.forEach((a,k)=>a.rotation.x=0);s.children[0].rotation.z=Math.sin(t*6+i)*.5;s.children[1].rotation.z=-Math.sin(t*6+i)*.5})}}});

/* ---------- CEN-45: barraca do alistamento ---------- */
let fichaT,carimboU,marcaU;
mkEnv('alistamento',gp=>{
 const ch=plane(10,10,tabuaM,gp);ch.rotation.x=-PI/2;
 const tet=new T.Mesh(new T.CylinderGeometry(4,4,10,4,1,true),lonaM);tet.rotation.y=PI/4;tet.position.set(0,1.8,0);tet.scale.set(1,1,1);gp.add(tet);
 const cone=new T.Mesh(new T.ConeGeometry(5.6,2.6,4,1,true),lonaM);cone.rotation.y=PI/4;cone.position.set(0,4.1,0);gp.add(cone);
 cyl(.06,.06,5.4,std({color:'#6a5640'}),0,2.7,-1.8,gp,8);
 /* mesa, ficha, carimbo */
 const md=std({color:'#6e5236',roughness:.6});box(2.6,.1,1.4,md,0,1.0,0,gp);[[-1.2,-.6],[1.2,-.6],[-1.2,.6],[1.2,.6]].forEach(([x,z])=>box(.1,1,.1,md,x,.5,z,gp));
 fichaT=cvs(512,640,(g,w,h)=>{g.fillStyle='#efe6cf';g.fillRect(0,0,w,h);g.fillStyle='#231819';g.textAlign='left';g.font='900 34px "Archivo Black",sans-serif';g.fillText('2º CORPO POLONÊS',40,70);g.font='700 26px Archivo,sans-serif';
  g.fillText('NOME:  WOJTEK',40,150);g.fillText('POSTO:  SOLDADO',40,200);g.fillText('Nº:  ????',40,250);g.fillText('ESPÉCIE: ',40,300);
  g.strokeStyle='#231819';g.lineWidth=3;g.strokeRect(330,110,140,170);g.fillStyle='#A8773F';g.beginPath();g.arc(400,190,48,0,7);g.fill();g.stroke();[-1,1].forEach(s=>{g.beginPath();g.arc(400+s*38,150,18,0,7);g.fill();g.stroke()});g.fillStyle='#E8D2AE';g.beginPath();g.ellipse(400,212,24,16,0,0,7);g.fill();g.fillStyle='#231819';g.beginPath();g.arc(385,180,5,0,7);g.arc(415,180,5,0,7);g.fill();
  g.font='italic 700 30px Archivo,sans-serif';g.fillStyle='#2F5E9E';g.fillText('urso',190,300);
  g.strokeStyle='rgba(35,24,25,.3)';g.lineWidth=2;for(let y=360;y<h-40;y+=40){g.beginPath();g.moveTo(40,y);g.lineTo(w-40,y);g.stroke()}});
 const fm=new T.Mesh(new T.PlaneGeometry(.8,1.0),std({map:fichaT,roughness:.8}));fm.rotation.x=-PI/2;fm.rotation.z=.06;fm.position.set(0,1.056,.1);fm.receiveShadow=true;gp.add(fm);
 carimboU=new T.Group();cyl(.16,.16,.08,std({color:'#2b2b2e'}),0,0,0,carimboU,20);cyl(.05,.07,.26,std({color:'#7a4e2e'}),0,.17,0,carimboU,12);const bola=new T.Mesh(new T.SphereGeometry(.09,14,10),std({color:'#7a4e2e'}));bola.position.y=.34;carimboU.add(bola);carimboU.visible=false;gp.add(carimboU);
 const mT=cvs(512,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#C8302C';g.lineWidth=12;g.strokeRect(14,14,w-28,h-28);g.fillStyle='#C8302C';g.font='900 70px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('ALISTADO',w/2,150)});
 marcaU=new T.Mesh(new T.PlaneGeometry(.56,.28),std({map:mT,transparent:true,roughness:.8}));marcaU.rotation.x=-PI/2;marcaU.rotation.z=-.18;marcaU.position.set(.05,1.062,.3);marcaU.visible=false;gp.add(marcaU);
 /* lampião e feixe */
 box(.18,.26,.18,emis('#FFC86A',2.2),0,3.0,.2,gp);const pl=new T.SpotLight('#FFD9A0',2.6,9,PI/3.5,.5,1);pl.position.set(0,2.95,.2);pl.target.position.set(0,1,.2);pl.castShadow=true;pl.shadow.mapSize.set(2048,2048);gp.add(pl,pl.target);
 feixe(gp,v3(0,2.9,.2),v3(0,1.0,.2),.1,1.3,'#FFD9A0',.13);
 /* caixotes e quadro com mapa */
 caixa(gp,-2.2,0,-1.6,.4);caixa(gp,-2.4,.45,-1.5,.1);
 const hemi=new T.HemisphereLight('#f0e2c8','#3a2e20',.65);gp.add(hemi);
 return{nome:'Barraca do alistamento',bg:'#2a2216',hemi}});

/* ---------- CEN-46: zoológico de Edimburgo ---------- */
mkEnv('zoo',gp=>{const ch=plane(300,300,bump(std({map:rep(TXM.grama,60,60),color:'#7fa05a',roughness:1}),.03),gp);ch.rotation.x=-PI/2;ch.position.set(0,0,-60);
 /* recinto: chão de terra, rochas e toca */
 const rec=new T.Mesh(new T.CircleGeometry(9,40),terraBM);rec.rotation.x=-PI/2;rec.position.set(0,.01,-7);rec.receiveShadow=true;gp.add(rec);
 const toca=new T.Mesh(new T.SphereGeometry(3.4,24,14,0,PI*2,0,PI/2),rochaM);toca.scale.set(1.3,.9,1);toca.position.set(-3,0,-12);toca.castShadow=toca.receiveShadow=true;gp.add(toca);
 const boca=new T.Mesh(new T.CircleGeometry(1.2,24,0,PI),std({color:'#1a1612'}));boca.position.set(-2.4,0,-9.05);gp.add(boca);
 for(let i=0;i<16;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.6+sr()*1.1,0),rochaM);const a=sr()*PI*2;m.position.set(Math.cos(a)*7.5,.3,-7+Math.sin(a)*7.5*.6-2);m.castShadow=m.receiveShadow=true;gp.add(m)}
 /* piscina */
 const pis=new T.Mesh(new T.CircleGeometry(1.6,24),std({color:'#5f8fae',roughness:.1,metalness:.5}));pis.rotation.x=-PI/2;pis.position.set(3.2,.03,-8);gp.add(pis);
 /* mureta de pedra e grade na frente (z = 1.4) */
 const muM=bump(std({map:rep(TXM.pedra,6,1),roughness:.9}),.06);box(18,1,.6,muM,0,.5,1.4,gp);
 for(let i=0;i<46;i++)cyl(.03,.03,1.4,std({color:'#2b2f2a',metalness:.6,roughness:.4}),-9+i*.4,1.7,1.4,gp,6);box(18,.06,.06,std({color:'#2b2f2a',metalness:.6}),0,2.4,1.4,gp);
 URSO.placaZoo=textPlane('WOJTEK\n1942 - 1963',2.2,1.1,{bg:'#2f4a36',fg:'#f3ead6',border:'#D9A931',cast:true,fs:90});URSO.placaZoo.position.set(4.5,1.6,1.75);gp.add(URSO.placaZoo);
 /* árvores escocesas escuras */
 for(let i=0;i<28;i++){const x=(sr()-.5)*70,z=-16-sr()*50;if(Math.abs(x)<10&&z>-20)continue;const s=1.4+sr()*.8;cyl(.15*s,.22*s,2.2*s,troncoM,x,1.1*s,z,gp,7);const c=new T.Mesh(new T.ConeGeometry(1.4*s,3.6*s,8),std({color:sr()<.5?'#2f4a2a':'#3a5a32',roughness:1}));c.position.set(x,3.6*s,z);c.castShadow=true;gp.add(c)}
 /* cigarros no chão (jogados pelos veteranos) */
 URSO.cigs=[];for(let i=0;i<8;i++){const c=cyl(.02,.02,.16,std({color:'#f2f0ea'}),(sr()-.5)*4,.03,-2-sr()*3,gp,6);c.rotation.z=PI/2;c.rotation.y=sr()*3;URSO.cigs.push(c)}
 URSO.cigVoa=cyl(.03,.03,.2,emis('#f2f0ea',.2),0,0,0,gp,6);URSO.cigVoa.visible=false;
 const hemi=new T.HemisphereLight('#d0dce8','#4a5a3a',.85);gp.add(hemi);const lu=dirL(gp,'#fff4e4',1.6,v3(-20,30,22),v3(0,0,-6),26);
 return{nome:'Zoológico de Edimburgo',ceu:'dia',fog:['#c8d2d8',18,110],hemi,sol:lu}});

/* ---------- efeitos do urso ---------- */
Object.assign(FX,{
 boom:{s(){},u(t){const k=cl01((t-.35)/.08),f=t>.35?Math.max(0,1-(t-.35)/.5):0;URSO.boom.material.opacity=f;URSO.boom.scale.setScalar(3+6*CV.V08.f(k));URSO.boomL.intensity=8*f;fumUpd(URSO.boomF,Math.max(0,t-.35)*3,.12);if(t>.35&&!tremor)tremor=[.35,.5]},e(){URSO.boom.material.opacity=0;URSO.boomL.intensity=0}},
 fumaca:{u(t){fumUpd(URSO.boomF,t+2,.1)}},
 proib:{s(){URSO.placaProib.scale.setScalar(.001)},u(t){URSO.placaProib.scale.setScalar(Math.max(.001,CV.V11.f(cl01((t-.25)/.45))))},e(){URSO.placaProib.scale.setScalar(1)}},
 alista:{s(){carimboU.visible=true;marcaU.visible=false;carimboU.position.set(.05,1.7,.3)},u(t){const k=cl01((t-.55)/.14);carimboU.position.y=lp(1.7,1.07,CV.V08.f(k))+(t>.85?.6*CV.V09.f(cl01((t-.85)/.35)):0);if(k>=1&&!marcaU.visible){marcaU.visible=true;tremor=[t,.3]}},e(){carimboU.visible=false}},
 alistado:{s(){marcaU.visible=true;carimboU.visible=false}},
 emblema:{s(){placaEmb.visible=true},u(t){placaEmb.scale.setScalar(Math.max(.001,CV.V11.f(cl01((t-.2)/.45))));placaEmb.rotation.y=Math.sin(t*1.2)*.08},e(){placaEmb.visible=false}},
 empilha:{s(){URSO.caixaVoa.visible=true},u(t){const k=cl01((t-.3)/.35);URSO.caixaVoa.position.set(3.62,1.125+1.4*(1-CV.V08.f(k))+(t>.65?.12*CV.V09.f(cl01((t-.65)/.3)):0),-1.7);URSO.caixaVoa.rotation.y=.1},e(){URSO.caixaVoa.visible=false}},
 cigJoga:{s(){URSO.cigVoa.visible=true},u(t){const k=cl01(t/.9),e=CV.V05.f(k);URSO.cigVoa.position.set(lp(3,.6,e),2.4+Math.sin(PI*k)*1.4-1.0*k,lp(2.2,-3.2,e));URSO.cigVoa.rotation.set(t*9,t*5,0);if(k>=1)URSO.cigVoa.visible=false},e(){URSO.cigVoa.visible=false}}
});
window.__URSO=URSO;
}
