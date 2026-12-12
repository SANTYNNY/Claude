/* gradação de cor do vídeo (07-paleta: acabamento): mais saturação e contraste, como os originais */
const GRADE='saturate(1.2) contrast(1.06)';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O Exército Fantasma (biblioteca: CEN-37 a CEN-41 + arquivo) =================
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

/* ---------- tanque Sherman inflável (o "ator" principal) ---------- */
const borM=std({map:TXF.borracha,roughness:.55,metalness:0,color:'#ffffff'});bump(borM,.04);
const borE=std({color:'#3b4429',roughness:.6});
const estrelaTex=cvs(256,256,(g)=>{g.fillStyle='rgba(0,0,0,0)';g.clearRect(0,0,256,256);g.strokeStyle='#efeee6';g.lineWidth=14;g.beginPath();g.arc(128,128,108,0,7);g.stroke();g.fillStyle='#efeee6';g.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,r=i%2?38:96;g.lineTo(128+Math.cos(a)*r,128+Math.sin(a)*r)}g.closePath();g.fill()});
function makeTanque(){const t=new T.Group(),c=new T.Group();t.add(c);
 const puff=(sx,sy,sz,x,y,z,m=borM)=>{const s=new T.Mesh(new T.SphereGeometry(1,28,18),m);s.scale.set(sx,sy,sz);s.position.set(x,y,z);s.castShadow=s.receiveShadow=true;c.add(s);return s};
 /* esteiras: rolos fofos dos dois lados */
 [-1,1].forEach(k=>{puff(2.95,.55,.42,0,.55,k*1.12,borE);for(let i=0;i<6;i++){const r=new T.Mesh(new T.CylinderGeometry(.33,.33,.12,18),std({color:'#2b3120',roughness:.6}));r.rotation.x=PI/2;r.position.set(-2.2+i*.88,.45,k*1.56);c.add(r)}});
 puff(2.85,.62,1.18,0,1.15,0);                /* casco */
 puff(1.9,.42,1.0,-.2,1.6,0);                  /* convés */
 puff(1.0,.58,.95,.15,2.15,0);                 /* torre */
 const cano=new T.Mesh(new T.CylinderGeometry(.13,.15,2.4,16),borM);cano.rotation.z=PI/2;cano.position.set(1.95,2.2,0);cano.castShadow=true;c.add(cano);
 puff(.18,.18,.18,3.15,2.2,0);
 [-1,1].forEach(k=>{const e=new T.Mesh(new T.PlaneGeometry(.95,.95),std({map:estrelaTex,transparent:true,roughness:.6}));e.position.set(-.2,1.2,k*1.19);e.rotation.y=k>0?0:PI;c.add(e)});
 const val=new T.Mesh(new T.CylinderGeometry(.05,.07,.16,10),std({color:'#B08D3C',metalness:.8,roughness:.3}));val.position.set(-1.6,1.72,.55);c.add(val);
 t.userData.corpo=c;return t}

const FANT={};   /* referências usadas pelos efeitos */

/* ---------- CEN-37: estrada da Normandia com cercas vivas (dia de verão) ---------- */
mkEnv('normandia',gp=>{const ch=plane(400,400,pastoM,gp);ch.rotation.x=-PI/2;ch.position.set(0,-.02,-60);
 const rd=plane(4.6,240,chaoM,gp);rd.rotation.x=-PI/2;rd.position.set(0,.005,-60);
 /* poças que refletem o céu */
 [[.8,-6],[-1,-14],[.4,-30]].forEach(([x,z])=>{const p=new T.Mesh(new T.CircleGeometry(.7,24),std({color:'#9fc2e8',roughness:.05,metalness:.6}));p.rotation.x=-PI/2;p.scale.set(1,.6,1);p.position.set(x,.012,z);gp.add(p)});
 /* cercas vivas dos dois lados, com uma abertura onde está o tanque */
 cercaViva(gp,-3.6,14,-3.6,-90);cercaViva(gp,3.6,14,3.6,-1.5);cercaViva(gp,3.6,-9.5,3.6,-90);
 cercaViva(gp,3.6,-1.5,16,-1.5,2.2);cercaViva(gp,3.6,-9.5,16,-9.5,2.2);
 for(let i=0;i<26;i++){const x=(sr()<.5?-1:1)*(8+sr()*40),z=-sr()*90+10;arvore(gp,x,z,.9+sr()*.4,sr()<.5)}
 /* casa de pedra com telhado de ardósia */
 const pedraM=bump(std({map:repF(TXM.cascalho,2,2),color:'#d8ccb4',roughness:.9}),.05),ard=std({color:'#3c4350',roughness:.6});
 box(7,4,5,pedraM,-12,2,-26,gp);const tel=new T.Mesh(new T.CylinderGeometry(.01,4.2,2.4,4,1),ard);tel.rotation.y=PI/4;tel.scale.set(1.25,1,.9);tel.position.set(-12,5.2,-26);tel.castShadow=true;gp.add(tel);
 box(1,1.3,.1,std({color:'#26314d'}),-10.5,2.3,-23.45,gp);box(1,1.3,.1,std({color:'#26314d'}),-13.5,2.3,-23.45,gp);box(1.1,2.1,.1,std({color:'#5a3a22'}),-12,1.05,-23.45,gp);
 const tq=makeTanque();tq.position.set(7.6,0,-5.5);tq.rotation.y=-.35;gp.add(tq);FANT.tqN=tq;
 /* marcas de esteira falsas feitas com trator (detalhe real do Exército Fantasma) */
 [-1,1].forEach(k=>{const m=plane(.6,14,std({color:'#4c3a22',roughness:1,transparent:true,opacity:.55}),gp);m.rotation.x=-PI/2;m.rotation.z=PI/2-.35;m.position.set(11,.02,-5.5+k*.9)});
 /* duas bicicletas 3D (os ciclistas são cartões 2D por cima) */
 FANT.bikes=[0,1].map(i=>{const b=new T.Group(),fM=std({color:i?'#1F2F55':'#7A2436',roughness:.4,metalness:.4}),rM=std({color:'#1b1b1e',roughness:.8});
  [-.55,.55].forEach(x=>{const r=new T.Mesh(new T.TorusGeometry(.33,.035,8,30),rM);r.position.set(x,.36,0);r.castShadow=true;b.add(r);for(let k=0;k<8;k++){const s=new T.Mesh(new T.CylinderGeometry(.006,.006,.64,4),fM);s.position.set(x,.36,0);s.rotation.z=k*PI/8;b.add(s)}});
  beam(v3(-.55,.36,0),v3(0,.62,0),.025,fM,b);beam(v3(0,.62,0),v3(.42,.82,0),.025,fM,b);beam(v3(.55,.36,0),v3(.42,.82,0),.025,fM,b);beam(v3(-.55,.36,0),v3(-.12,.86,0),.025,fM,b);beam(v3(-.12,.86,0),v3(.42,.82,0),.025,fM,b);
  box(.28,.06,.12,std({color:'#3a2418'}),-.14,.9,0,b);beam(v3(.42,.82,0),v3(.42,1.0,0),.02,fM,b);beam(v3(.42,1.0,-.24),v3(.42,1.0,.24),.02,fM,b);
  b.rotation.y=PI/2;gp.add(b);return b});
 const hemi=new T.HemisphereLight('#cfe6ff','#5a6a3a',.9);gp.add(hemi);const lu=dirL(gp,'#fff3e0',2,v3(-30,40,18),v3(0,0,-6),30);
 return{nome:'Estrada da Normandia',ceu:'dia',fog:['#cfe3f5',50,240],hemi,sol:lu}});

/* ---------- CEN-38: acampamento do Exército Fantasma ---------- */
let telaPint,placa1100;
mkEnv('acampamento',gp=>{const ch=plane(200,200,pastoM,gp);ch.rotation.x=-PI/2;ch.position.set(0,-.02,-20);
 const cl=new T.Mesh(new T.CircleGeometry(14,48),chaoM);cl.rotation.x=-PI/2;cl.position.set(0,.004,-6);cl.receiveShadow=true;gp.add(cl);
 /* bosque em volta */
 for(let i=0;i<40;i++){const a=sr()*PI*2,r=17+sr()*20;arvore(gp,Math.cos(a)*r,-6+Math.sin(a)*r,1.3+sr()*.6)}
 /* barracas de lona (prisma) */
 const barraca=(x,z,r)=>{const g=new T.Group();const geo=new T.CylinderGeometry(1.7,1.7,3.6,3,1,true);const m=new T.Mesh(geo,lonaM);m.rotation.set(PI/2,0,0);m.rotation.z=PI/2;m.position.y=.85;m.scale.set(1,1,1);m.castShadow=m.receiveShadow=true;g.add(m);
  const fr=new T.Mesh(new T.CircleGeometry(1.7,3),std({color:'#1d1a12'}));fr.rotation.set(0,PI/2,PI/2);fr.position.set(1.79,.85,0);g.add(fr);g.position.set(x,0,z);g.rotation.y=r;gp.add(g)};
 barraca(-7,-12,.3);barraca(-10,-6,1.1);barraca(8,-14,-.4);
 /* fileira de tanques: dois cheios, um enchendo (FX) e um murcho */
 FANT.tqA=[[-2.5,-9,.2],[4.5,-11,-.25],[0,-3.5,.05],[9.5,-6,-.9]].map(([x,z,r],i)=>{const t=makeTanque();t.position.set(x,0,z);t.rotation.y=r;gp.add(t);if(i===3){t.userData.corpo.scale.set(1,.28,1)}return t});
 /* rede de camuflagem sobre o tanque do fundo */
 const redeT=cvs(512,512,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#3c4a26';g.lineWidth=3;for(let i=0;i<w;i+=16){g.beginPath();g.moveTo(i,0);g.lineTo(i,h);g.stroke();g.beginPath();g.moveTo(0,i);g.lineTo(w,i);g.stroke()}
  for(let i=0;i<500;i++){g.fillStyle=['#4d5b2c','#6b6a3a','#3a4a24','#7a6a44'][i%4];g.beginPath();g.ellipse(sr()*w,sr()*h,8+sr()*12,4+sr()*6,sr()*3,0,7);g.fill()}});
 const rede=new T.Mesh(new T.PlaneGeometry(9,7,12,10),std({map:redeT,transparent:true,alphaTest:.3,side:T.DoubleSide,roughness:1}));const rp=rede.geometry.attributes.position;for(let i=0;i<rp.count;i++){const x=rp.getX(i),y=rp.getY(i);rp.setZ(i,2.9*Math.exp(-(x*x/14+y*y/9))+.2*Math.sin(x*2))}rp.needsUpdate=true;rede.geometry.computeVertexNormals();
 rede.rotation.x=-PI/2;rede.position.set(4.5,.2,-11);rede.castShadow=true;gp.add(rede);
 /* compressor e mangueira até o tanque que enche */
 const comp=new T.Group();box(1.1,.8,.7,std({color:'#7a2a1e',roughness:.5,metalness:.3}),0,.5,0,comp);cyl(.22,.22,.9,std({color:'#2b2b2e',metalness:.5}),0,.5,.45,comp);[-.4,.4].forEach(x=>{const r=new T.Mesh(new T.TorusGeometry(.18,.06,8,16),std({color:'#1b1b1e'}));r.position.set(x,.18,-.38);comp.add(r)});comp.position.set(-2.4,0,-1.2);gp.add(comp);
 const hose=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([v3(-2.1,.5,-1.2),v3(-1.6,.05,-1.8),v3(-1.2,.05,-2.6),v3(-1.6,1.6,-3.0)]),30,.05,6),std({color:'#1b1b1e',roughness:.7}));hose.castShadow=true;gp.add(hose);
 /* cavaletes com telas (os soldados eram artistas) e latas de tinta */
 telaPint=cvs(512,640,(g,w,h)=>{g.fillStyle='#f4efe2';g.fillRect(0,0,w,h);const gr=g.createLinearGradient(0,0,0,h*.6);gr.addColorStop(0,'#8fc6f5');gr.addColorStop(1,'#e8eef0');g.fillStyle=gr;g.fillRect(30,30,w-60,h*.55);
  g.fillStyle='#5f8f3a';g.fillRect(30,h*.55,w-60,h*.4);g.fillStyle='#5a6640';g.beginPath();g.ellipse(w/2,h*.62,150,46,0,0,7);g.fill();g.fillRect(w/2-60,h*.5,120,60);g.fillRect(w/2+40,h*.53,150,14);
  g.strokeStyle='#231819';g.lineWidth=5;g.strokeRect(30,30,w-60,h-60);g.fillStyle='#C8302C';g.font='900 40px "Archivo Black",sans-serif';g.fillText('M4',60,90)});
 [[1.8,-1.4,-.5],[3.2,-2.3,-.9]].forEach(([x,z,r],i)=>{const e=new T.Group(),mad=std({color:'#8a6a44',roughness:.8});beam(v3(-.45,0,.2),v3(0,1.9,0),.03,mad,e);beam(v3(.45,0,.2),v3(0,1.9,0),.03,mad,e);beam(v3(0,0,-.5),v3(0,1.8,0),.03,mad,e);
  const tl=new T.Mesh(new T.PlaneGeometry(.95,1.2),std({map:i?telaPint:TXM.papel,roughness:.8}));tl.position.set(0,1.3,.14);tl.rotation.x=-.12;tl.castShadow=true;e.add(tl);box(1,.04,.12,mad,0,.68,.16,e);e.position.set(x,0,z);e.rotation.y=r;gp.add(e)});
 ['#C8302C','#2F6FD0','#E5B714','#efeee6','#5a6640'].forEach((c,i)=>{const l=cyl(.14,.14,.26,std({color:'#9a9a9a',metalness:.7,roughness:.35}),.9+i*.34,.13,-.6+(i%2)*.3,gp,14);const tn=new T.Mesh(new T.CircleGeometry(.13,14),std({color:c,roughness:.3}));tn.rotation.x=-PI/2;tn.position.set(.9+i*.34,.265,-.6+(i%2)*.3);gp.add(tn)});
 /* placa da unidade */
 placa1100=textPlane('1.100\nHOMENS',3,1.8,{bg:'#3B4626',fg:'#f3ead6',border:'#E5B714',cast:true,fs:105});placa1100.position.set(-4.6,2.6,-3.6);placa1100.rotation.y=.5;gp.add(placa1100);
 beam(v3(-5.6,0,-3.0),v3(-5.6,2,-3.0),.06,std({color:'#6a5640'}),gp);beam(v3(-3.6,0,-4.2),v3(-3.6,2,-4.2),.06,std({color:'#6a5640'}),gp);
 const hemi=new T.HemisphereLight('#d8ecff','#5a6a3a',.85);gp.add(hemi);const lu=dirL(gp,'#fff1d8',2.1,v3(20,34,16),v3(0,0,-6),24);
 return{nome:'Acampamento do Exército Fantasma',ceu:'dia',fog:['#cfe3f5',40,160],hemi,sol:lu}});

/* ---------- CEN-39: caminhão de som por dentro (noite) ---------- */
mkEnv('caminhao',gp=>{const tab=bump(std({map:repF(TXM.tabua,1,2),roughness:.85}),.035);
 const pis=plane(2.4,5,tab,gp);pis.rotation.x=-PI/2;pis.position.set(0,1.0,0);
 [-1,1].forEach(k=>{const p=plane(5,.7,tab,gp);p.rotation.y=k*PI/2;p.position.set(-k*1.2,1.35,0)});
 /* arcos e lona */
 const lonG=new T.CylinderGeometry(1.25,1.25,5,24,1,true,0,PI);lonG.rotateX(PI/2);lonG.rotateZ(PI/2);const lon=new T.Mesh(lonG,lonaM);lon.position.set(0,1.7,0);lon.receiveShadow=true;gp.add(lon);
 for(let z=-2.2;z<=2.2;z+=1.1){const a=new T.Mesh(new T.TorusGeometry(1.24,.03,6,24,PI),std({color:'#3a3a32',metalness:.5}));a.position.set(0,1.7,z);gp.add(a)}
 /* alto-falante gigante apontando para fora (traseira = +z) */
 const corneta=new T.Mesh(new T.CylinderGeometry(.85,.22,1.4,32,1,true),std({color:'#4B5532',roughness:.5,metalness:.3,side:T.DoubleSide}));corneta.rotation.x=PI/2;corneta.position.set(0,1.95,1.9);corneta.castShadow=true;gp.add(corneta);
 cyl(.3,.3,.5,std({color:'#2b2b2e',metalness:.5}),0,1.95,1.0,gp,20).rotation.x=PI/2;box(.9,.12,.9,std({color:'#3a3a32'}),0,1.35,1.2,gp);beam(v3(0,1.4,1.2),v3(0,1.8,1.2),.05,std({color:'#3a3a32'}),gp);
 /* bancada: toca-discos, amplificador de válvulas, rádio */
 box(2.2,.08,.8,tab,0,1.75,-1.7,gp);box(2.2,.7,.8,std({color:'#5a4330',roughness:.8}),0,1.36,-1.7,gp);
 const disco=new T.Group();cyl(.34,.34,.03,std({color:'#111',roughness:.3}),0,0,0,disco,32);cyl(.1,.1,.035,emis('#C8302C',.3),0,0,0,disco,16);disco.position.set(-.6,1.82,-1.6);gp.add(disco);FANT.disco=disco;
 box(.86,.12,.78,std({color:'#6a5640'}),-.6,1.79,-1.6,gp);beam(v3(-.25,1.9,-1.85),v3(-.5,1.86,-1.55),.012,std({color:'#cfcfcf',metalness:.8}),gp);
 const amp=new T.Group();box(.7,.32,.4,std({color:'#2b2b2e',metalness:.4,roughness:.5}),0,0,0,amp);[-.22,-.07,.08,.23].forEach(x=>{const v=new T.Mesh(new T.CylinderGeometry(.04,.04,.16,10),emis('#FFB45A',2.4));v.position.set(x,.24,0);amp.add(v);const s=glowSpr('#FFB45A',.35,.8);s.position.set(x,.26,0);amp.add(s)});amp.position.set(.25,1.95,-1.75);gp.add(amp);
 const radio=new T.Group();box(.55,.42,.35,std({color:'#4B5532',roughness:.6}),0,0,0,radio);const tela=new T.Mesh(new T.PlaneGeometry(.3,.12),emis('#FFC86A',1.6));tela.position.set(-.05,.08,.18);radio.add(tela);[-.12,.12].forEach(x=>{const d=cyl(.05,.05,.04,std({color:'#1b1b1e'}),x,-.1,.18,radio,14);d.rotation.x=PI/2});
 beam(v3(.18,.2,0),v3(.4,1.0,-.1),.008,std({color:'#cfcfcf',metalness:.8}),radio);radio.position.set(.82,1.99,-1.6);gp.add(radio);
 const mic=new T.Group();cyl(.03,.03,.3,std({color:'#cfcfcf',metalness:.8}),0,.15,0,mic,8);const cab=new T.Mesh(new T.SphereGeometry(.07,14,10),std({color:'#2b2b2e',metalness:.6}));cab.position.y=.33;mic.add(cab);mic.position.set(.55,1.79,-1.3);gp.add(mic);
 /* ondas sonoras saindo da corneta (FX) */
 FANT.ondas=[0,1,2,3,4].map(i=>{const r=new T.Mesh(new T.TorusGeometry(1,.035,8,48),new T.MeshBasicMaterial({color:'#FFE2A0',transparent:true,opacity:.0,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));r.position.set(0,1.95,2.6);gp.add(r);return r});
 /* chassi, rodas e cabine (o caminhão também aparece por fora) */
 const olv=std({color:'#4B5532',roughness:.55,metalness:.2});box(2.3,.3,5.2,std({color:'#2b2b26',roughness:.7}),0,.82,0,gp);
 [[-1.12,1.6],[1.12,1.6],[-1.12,-1.4],[1.12,-1.4],[-1.12,-3.6],[1.12,-3.6]].forEach(([x,z])=>{const r=cyl(.48,.48,.36,std({color:'#1b1b1e',roughness:.85}),x,.48,z,gp,20);r.rotation.z=PI/2;const c=cyl(.22,.22,.38,std({color:'#59615a',metalness:.5}),x,.48,z,gp,12);c.rotation.z=PI/2});
 box(2.3,1.7,1.8,olv,0,1.65,-3.45,gp);box(2.4,.08,2.0,olv,0,2.52,-3.45,gp);box(1.9,.6,.05,std({color:'#26314d',roughness:.1,metalness:.5}),0,1.95,-4.36,gp);
 [[-1.18,1.2],[1.18,1.2]].forEach(([x])=>box(.05,.7,2.6,olv,x,1.35,.6,gp));box(2.3,.7,.05,olv,0,1.35,2.5,gp).position.y=1.35;
 const est=textPlane('★',.6,.6,{bg:'#4B5532',fg:'#efeee6',border:'#4B5532',fs:200});est.position.set(-1.23,1.35,-1.0);est.rotation.y=-PI/2;gp.add(est);
 /* lá fora: campo escuro e estrada */
 const fora=plane(200,200,std({map:repF(TXM.grama,40,40),color:'#3d5236',roughness:1}),gp);fora.rotation.x=-PI/2;fora.position.set(0,-.02,60);
 for(let i=0;i<20;i++)arvore(gp,(sr()-.5)*80,12+sr()*60,1.2+sr()*.6);
 const lamp=new T.PointLight('#FFB45A',2.4,6,1.8);lamp.position.set(0,2.7,-1.2);lamp.castShadow=true;gp.add(lamp);box(.16,.2,.16,emis('#FFC86A',2),0,2.85,-1.2,gp);
 feixe(gp,v3(0,2.8,-1.2),v3(0,1.0,-1.2),.08,.9,'#FFC86A',.12);
 const hemi=new T.HemisphereLight('#7f90d8','#1a1610',.6);gp.add(hemi);const lu=dirL(gp,'#b4c2ff',.9,v3(-10,30,40),v3(0,0,0),20);
 return{nome:'Caminhão de som',ceu:'noite',fog:['#141B3A',20,120],hemi,sol:lu,lua:v3(30,40,180)}});

/* ---------- CEN-40: posto de observação alemão (casamata na colina) ---------- */
mkEnv('posto',gp=>{/* sala de concreto com fenda horizontal virada para +z */
 const chao=plane(8,6,concM,gp);chao.rotation.x=-PI/2;chao.position.set(0,0,0);
 const pa=(w,h,x,y,z,ry)=>{const p=new T.Mesh(new T.BoxGeometry(w,h,.5),concM);p.position.set(x,y,z);p.rotation.y=ry||0;p.castShadow=p.receiveShadow=true;gp.add(p)};
 pa(8,1.35,0,.675,3);pa(8,.9,0,2.65,3);pa(8,3.1,0,1.55,-3);pa(6,3.1,-4,1.55,0,PI/2);pa(6,3.1,4,1.55,0,PI/2);
 const teto=new T.Mesh(new T.BoxGeometry(8.5,.5,6.5),concM);teto.position.set(0,3.3,0);teto.castShadow=teto.receiveShadow=true;gp.add(teto);
 /* binóculo de tripé (tesoura) diante da fenda */
 const bin=new T.Group(),mt=std({color:'#3e4436',roughness:.5,metalness:.4});[-.32,.32].forEach(x=>{beam(v3(0,1.65,0),v3(x*1.2,0,x>0?.3:-.3),.025,mt,bin)});beam(v3(0,1.65,0),v3(0,0,-.5),.025,mt,bin);
 [-1,1].forEach(k=>{const tb=new T.Mesh(new T.CylinderGeometry(.07,.08,.5,14),mt);tb.rotation.z=k*.5;tb.position.set(k*.16,1.85,0);bin.add(tb);const ln=new T.Mesh(new T.CircleGeometry(.07,16),std({color:'#7aa0d0',roughness:.05,metalness:.6}));ln.position.set(k*.28,2.06,.0);ln.rotation.x=-PI/2;bin.add(ln)});
 bin.position.set(.6,0,1.9);gp.add(bin);
 /* mesa com mapa e telefone de campanha */
 const mapaG=cvs(512,384,(g,w,h)=>{g.fillStyle='#e9dcb8';g.fillRect(0,0,w,h);g.strokeStyle='#4a78b0';g.lineWidth=14;g.beginPath();g.moveTo(w*.62,0);g.bezierCurveTo(w*.5,h*.4,w*.75,h*.6,w*.6,h);g.stroke();g.fillStyle='#2a3a6a';g.font='700 22px Archivo,sans-serif';g.fillText('RHEIN',w*.65,h*.45);
  g.fillStyle='#C8302C';for(let i=0;i<9;i++){g.beginPath();g.arc(w*.25+sr()*w*.3,h*.2+sr()*h*.6,7,0,7);g.fill()}g.strokeStyle='rgba(60,50,40,.3)';g.lineWidth=1;for(let i=0;i<w;i+=32){g.beginPath();g.moveTo(i,0);g.lineTo(i,h);g.stroke()}});
 box(2.2,.08,1.2,std({color:'#5e4632',roughness:.8}),-2,1.0,-1.6,gp);[[-3,-2.1],[-1,-2.1],[-3,-1.1],[-1,-1.1]].forEach(([x,z])=>box(.08,1,.08,std({color:'#4a3626'}),x,.5,z,gp));
 const mp=new T.Mesh(new T.PlaneGeometry(2,1.05),std({map:mapaG,roughness:.8}));mp.rotation.x=-PI/2;mp.position.set(-2,1.05,-1.6);mp.receiveShadow=true;gp.add(mp);
 box(.4,.24,.3,std({color:'#3e3a2e'}),-1.2,1.16,-1.3,gp);
 /* lá fora: vale verde com o "exército" de borracha ao longe */
 const vale=plane(400,400,pastoM,gp);vale.rotation.x=-PI/2;vale.position.set(0,-6,140);
 for(let i=0;i<10;i++){const t=makeTanque();t.position.set(-30+i*7+sr()*2,-6,70+sr()*10);t.rotation.y=-PI/2+sr()*.3;t.scale.setScalar(1.1);gp.add(t)}
 for(let i=0;i<34;i++){const g2=new T.Group();arvore(g2,0,0,2+sr());g2.position.set((sr()-.5)*200,-6,40+sr()*120);gp.add(g2)}
 const sun=dirL(gp,'#fff0d0',2.2,v3(-8,14,40),v3(0,0,0),14,4096);
 feixe(gp,v3(0,2.2,3.4),v3(.3,0,-.8),.2,1.4,'#FFE2B0',.16);
 const hemi=new T.HemisphereLight('#cfe0f5','#3a3a30',.6);gp.add(hemi);
 return{nome:'Posto de observação alemão',ceu:'dia',janela:true,fog:['#cfe3f5',60,320],hemi,sol:sun,bin}});

/* ---------- CEN-41: rio Reno à noite ---------- */
let placa30k;
mkEnv('reno',gp=>{const ag=new T.Mesh(new T.PlaneGeometry(400,60,40,6),std({map:repF(TXF.agua,20,4),color:'#9fb2d6',roughness:.12,metalness:.55}));ag.rotation.x=-PI/2;ag.position.set(0,-.25,-34);ag.receiveShadow=true;gp.add(ag);FANT.agua=ag;
 const lamaN=bump(std({map:repF(TXM.lama,10,3),color:'#5c5e52',roughness:.85}),.05);const mg=plane(400,40,lamaN,gp);mg.rotation.x=-PI/2;mg.position.set(0,0,0);
 const mg2=plane(400,60,std({map:repF(TXM.grama,60,10),color:'#33452c',roughness:1}),gp);mg2.rotation.x=-PI/2;mg2.position.set(0,-.1,-94);
 /* juncos */
 for(let i=0;i<260;i++){const x=(sr()-.5)*70,z=-3-sr()*12.5;const j=new T.Mesh(new T.ConeGeometry(.03,.9+sr()*.8,4),std({color:sr()<.5?'#3e4a28':'#55553a',roughness:1}));j.position.set(x,.4,z);j.rotation.z=(sr()-.5)*.4;gp.add(j)}
 /* fileira de tanques infláveis na margem de cá */
 FANT.tqR=[];for(let i=0;i<9;i++){const t=makeTanque();t.position.set(-24+i*6.2,0,-6-(i%2)*2.4);t.rotation.y=PI/2+(sr()-.5)*.2;gp.add(t);FANT.tqR.push(t)}
 /* holofotes alemães varrendo o céu, na outra margem */
 FANT.holo=[-14,6,22].map(x=>{const f=feixe(gp,v3(x,.5,-70),v3(x+10,60,-40),.3,5,'#cfdcff',.07);return f});
 /* travessia real ao longe: pontes de pontão com lanterninhas e barcos */
 for(let k=0;k<2;k++){const z0=-8,x=70+k*14;for(let i=0;i<12;i++){box(1.8,.25,2.3,std({color:'#2b2f26',roughness:.7}),x,-.15,z0-i*4.6,gp);if(i%3===0){const s=glowSpr('#FFC86A',.9,.9);s.position.set(x,.6,z0-i*4.6);gp.add(s)}}}
 FANT.barcos=[0,1,2,3].map(i=>{const b=new T.Group();box(1.4,.35,3.2,std({color:'#3a4030'}),0,0,0,b);const s=glowSpr('#FFC86A',.6,.9);s.position.set(0,.5,1.2);b.add(s);b.position.set(58+i*4,-.1,-12-i*9);gp.add(b);return b});
 /* placa de contagem 1.100 → 30.000 (FX conta30k) */
 placa30k=cvs(512,256,()=>{});const pm=new T.Mesh(new T.PlaneGeometry(3.6,1.8),std({map:placa30k,roughness:.8,emissive:'#fff',emissiveMap:placa30k,emissiveIntensity:.15}));pm.position.set(0,2.6,2);pm.castShadow=true;pm.visible=false;gp.add(pm);FANT.placa=pm;
 beam(v3(-1.5,0,2),v3(-1.5,1.8,2),.06,std({color:'#6a5640'}),gp);beam(v3(1.5,0,2),v3(1.5,1.8,2),.06,std({color:'#6a5640'}),gp);
 const hemi=new T.HemisphereLight('#7f90d8','#1a1610',.85);gp.add(hemi);const lu=dirL(gp,'#b4c2ff',1.3,v3(-30,40,20),v3(0,0,-6),34);
 return{nome:'Rio Reno à noite',ceu:'noite',fog:['#141B3A',30,170],hemi,sol:lu,lua:v3(-60,45,-200),
  upd:(t)=>{FANT.holo.forEach((f,i)=>{f.rotation.z=Math.sin(t*.4+i*2)*.35});FANT.agua.material.map.offset.x=t*.01;FANT.barcos.forEach((b,i)=>{b.position.z=-12-i*9-(t*.6)%6})}}});

/* ---------- arquivo secreto (sala do dossiê, para "segredo até 1996") ---------- */
let dossie,carimboF,marcaF,placaVidas;
mkEnv('arquivo',gp=>{const lam=bump(std({map:repF(TXF.lambri,3,1),roughness:.8}),.03);
 const pc=new T.Mesh(new T.BoxGeometry(8,4,.3),lam);pc.position.set(0,2,-2.5);pc.receiveShadow=true;gp.add(pc);
 const ch=plane(10,8,bump(std({map:repF(TXM.tabua,3,3),roughness:.85}),.035),gp);ch.rotation.x=-PI/2;
 /* mesa */
 const md=std({color:'#5e4632',roughness:.55});box(3,.1,1.6,md,0,1.0,0,gp);[[-1.4,-.7],[1.4,-.7],[-1.4,.7],[1.4,.7]].forEach(([x,z])=>box(.1,1,.1,md,x,.5,z,gp));
 /* arquivos de aço ao fundo */
 for(let i=0;i<3;i++){const a=box(.9,1.9,.7,std({color:'#59615a',roughness:.4,metalness:.5}),-2.8+i*1,.95,-2,gp);for(let k=0;k<4;k++)box(.6,.03,.02,std({color:'#cfcfcf',metalness:.8}),-2.8+i*1,.4+k*.44,-1.64,gp)}
 /* dossiê */
 dossie=cvs(512,640,(g,w,h)=>{g.fillStyle='#d9c28a';g.fillRect(0,0,w,h);g.fillStyle='#c9b078';g.fillRect(0,0,w,40);g.fillStyle='#231819';g.font='900 46px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('GHOST ARMY',w/2,140);g.font='700 26px Archivo,sans-serif';g.fillText('23rd HQ SPECIAL TROOPS',w/2,186);
  g.fillStyle='#f4efe2';g.fillRect(90,230,w-180,230);g.drawImage(telaPint.image,96,236,w-192,218);g.strokeStyle='#231819';g.lineWidth=4;g.strokeRect(90,230,w-180,230);
  g.font='900 40px "Archivo Black",sans-serif';g.fillStyle='#C8302C';g.save();g.translate(w/2,560);g.rotate(-.08);g.strokeStyle='#C8302C';g.lineWidth=6;g.strokeRect(-200,-42,400,70);g.fillText('TOP SECRET',0,10);g.restore()});
 const dm=new T.Mesh(new T.PlaneGeometry(.9,1.12),std({map:dossie,roughness:.8}));dm.rotation.x=-PI/2;dm.rotation.z=.08;dm.position.set(0,1.056,.05);dm.receiveShadow=true;gp.add(dm);
 /* carimbo e marca "1996" (V08 desce, V09 sobe) */
 carimboF=new T.Group();cyl(.16,.16,.08,std({color:'#2b2b2e'}),0,0,0,carimboF,20);cyl(.05,.07,.26,std({color:'#7a4e2e'}),0,.17,0,carimboF,12);const bola=new T.Mesh(new T.SphereGeometry(.09,14,10),std({color:'#7a4e2e'}));bola.position.y=.34;carimboF.add(bola);carimboF.position.set(.15,1.7,.1);carimboF.visible=false;gp.add(carimboF);
 const mT=cvs(512,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#1e6a3a';g.lineWidth=12;g.strokeRect(14,14,w-28,h-28);g.fillStyle='#1e6a3a';g.font='900 64px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('LIBERADO',w/2,110);g.font='900 80px "Archivo Black",sans-serif';g.fillText('1996',w/2,200)});
 marcaF=new T.Mesh(new T.PlaneGeometry(.62,.31),std({map:mT,transparent:true,roughness:.8}));marcaF.rotation.x=-PI/2;marcaF.rotation.z=-.15;marcaF.position.set(.15,1.062,.25);marcaF.visible=false;gp.add(marcaF);
 placaVidas=textPlane('30.000\nVIDAS',2.6,1.5,{bg:'#f3ead6',fg:'#1e6a3a',border:'#231819',cast:true,fs:120});placaVidas.position.set(1.6,2.5,-2.2);placaVidas.visible=false;gp.add(placaVidas);
 /* luminária com feixe */
 box(.5,.18,.5,std({color:'#1e3a2a',metalness:.4}),0,3.0,.1,gp);box(.14,.06,.14,emis('#FFC86A',2.4),0,2.9,.1,gp);const pl=new T.SpotLight('#FFD9A0',3,8,PI/4,.5,1);pl.position.set(0,2.9,.1);pl.target.position.set(0,1,.1);pl.castShadow=true;pl.shadow.mapSize.set(2048,2048);gp.add(pl,pl.target);
 feixe(gp,v3(0,2.88,.1),v3(0,1.0,.1),.1,1.2,'#FFD9A0',.14);
 const hemi=new T.HemisphereLight('#c8c0b0','#1a140e',.4);gp.add(hemi);
 return{nome:'Arquivo secreto',bg:'#0d0a08',hemi}});

/* ---------- binóculo: máscara de duas lentes por cima do quadro ---------- */
const bino=document.createElement('div');bino.style.cssText='position:absolute;inset:0;pointer-events:none;display:none;background:radial-gradient(circle at 30% 50%, transparent 0 26vh, #000 26.5vh) , #0000;';
bino.innerHTML='<svg width="100%" height="100%" viewBox="0 0 900 1600" preserveAspectRatio="none" style="position:absolute;inset:0"><defs><mask id="bm"><rect width="900" height="1600" fill="#fff"/><circle cx="270" cy="800" r="300" fill="#000"/><circle cx="630" cy="800" r="300" fill="#000"/></mask></defs><rect width="900" height="1600" fill="#05060a" mask="url(#bm)"/><line x1="450" y1="640" x2="450" y2="960" stroke="#000" stroke-width="3"/></svg>';
bino.style.background='none';mon.insertBefore(bino,document.getElementById('cap'));

/* ---------- efeitos do Exército Fantasma ---------- */
function drawContador(n){const g=placa30k.image.getContext('2d'),w=512,h=256;g.fillStyle='#3B4626';g.fillRect(0,0,w,h);g.strokeStyle='#E5B714';g.lineWidth=12;g.strokeRect(10,10,w-20,h-20);
 g.fillStyle='#f3ead6';g.textAlign='center';g.textBaseline='middle';g.font='900 112px "Archivo Black",sans-serif';g.fillText(Math.round(n).toLocaleString('pt-BR'),w/2,h/2-12);g.font='700 30px Archivo,sans-serif';g.fillText(n<1200?'HOMENS DE VERDADE':'SOLDADOS "DE MENTIRA"',w/2,h-46);placa30k.needsUpdate=true}
Object.assign(FX,{
 /* gancho: os quatro soldados erguem o tanque e o viram no lugar */
 ergue:{s(){},u(t){const q=FANT.tqN,k=CV.V04.f(cl01((t-.1)/1.2));q.position.y=2.05*k;q.rotation.y=-.35+.5*CV.V05.f(cl01((t-.6)/2.4));q.userData.corpo.rotation.z=Math.sin(t*2.2)*.02*k},e(){FANT.tqN.position.y=0;FANT.tqN.rotation.y=-.35}},
 erguido:{s(){FANT.tqN.position.y=2.05},u(t){FANT.tqN.rotation.y=.15+.15*CV.V05.f(cl01(t/2));FANT.tqN.userData.corpo.rotation.z=Math.sin(t*2.2)*.02},e(){FANT.tqN.position.y=0;FANT.tqN.rotation.y=-.35}},
 /* o dedo aperta e o tanque murcha (V08 afunda, V09 volta um pouco) */
 murcha:{s(){FANT.tqN.position.y=0},u(t){const c=FANT.tqN.userData.corpo,k=cl01((t-.35)/.25),b=t>.6?CV.V09.f(cl01((t-.6)/.4)):0;c.scale.set(1,1-.32*CV.V08.f(k)+.12*b,1+.05*CV.V08.f(k))},e(){FANT.tqN.userData.corpo.scale.set(1,1,1)}},
 /* bicicletas acompanham os ciclistas */
 pedala:{s(){},u(){const L=[CB('ciclista').mesh,...EXTRAS.filter(m=>m.userData.id==='ciclista'&&m.visible)];FANT.bikes.forEach((b,i)=>{const m=L[i];b.visible=!!(m&&m.visible);if(m){b.position.set(m.position.x,0,m.position.z+.05)}})}},
 semBike:{s(){FANT.bikes.forEach(b=>b.visible=false)}},
 /* o tanque do acampamento enche (V11, com leve passa-e-volta) */
 enche:{s(){},u(t){const c=FANT.tqA[2].userData.corpo,k=CV.V11.f(cl01((t-.2)/1.3));c.scale.set(1,Math.max(.25,.25+.75*k),1)},e(){FANT.tqA[2].userData.corpo.scale.set(1,1,1)}},
 murcho:{s(){FANT.tqA[2].userData.corpo.scale.set(1,.25,1)},e(){FANT.tqA[2].userData.corpo.scale.set(1,1,1)}},
 /* toca-discos e ondas de som (rotação contínua = V12 permitido; ondas com V05) */
 som:{s(){},u(t){FANT.disco.rotation.y=-t*3.5;FANT.ondas.forEach((r,i)=>{const k=((t*.7+i/5)%1),e=CV.V05.f(k);r.scale.setScalar(.6+e*4);r.position.z=2.6+e*5;r.material.opacity=.55*(1-k)})},e(){FANT.ondas.forEach(r=>r.material.opacity=0)}},
 /* visão pelo binóculo */
 bino:{s(){bino.style.display='block'},e(){bino.style.display='none'}},
 conta30k:{s(){FANT.placa.visible=true;drawContador(1100)},u(t){const s=CV.V11.f(cl01(t/.4));FANT.placa.scale.setScalar(Math.max(.001,s));drawContador(lp(1100,30000,CV.V05.f(cl01((t-.5)/1.2))))},e(){FANT.placa.visible=false}},
 travessia:{s(){},u(t){FANT.barcos.forEach((b,i)=>{b.position.x=58+i*4-3*CV.V05.f(cl01(t/3))})}},
 vidas:{s(){placaVidas.visible=true},u(t){placaVidas.scale.setScalar(Math.max(.001,CV.V11.f(cl01((t-.15)/.45))))},e(){placaVidas.visible=false}},
 secreto:{s(){carimboF.visible=true;marcaF.visible=false;carimboF.position.set(.15,1.7,.25)},u(t){const k=cl01((t-1.25)/.14);carimboF.position.y=lp(1.7,1.07,CV.V08.f(k))+(t>1.55?.6*CV.V09.f(cl01((t-1.55)/.35)):0);if(k>=1&&!marcaF.visible){marcaF.visible=true;tremor=[t,.3]}},e(){carimboF.visible=false}},
 liberado:{s(){marcaF.visible=true;carimboF.visible=false}}
});
window.__FANT=FANT;
}
