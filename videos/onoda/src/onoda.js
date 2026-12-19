/* gradação de cor do vídeo (07-paleta: acabamento): mais saturação e contraste, como os originais */
const GRADE='saturate(1.2) contrast(1.06)';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O Soldado que Não Sabia (biblioteca: CEN-58 a CEN-61) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo. */
{
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const AV={},ON={};
const metalM=std({color:'#b9c0c7',roughness:.35,metalness:.75}),pretoM=std({color:'#1b1b1e',roughness:.8}),vidroM=std({color:'#26314d',roughness:.1,metalness:.5});
/* avião pequeno de asa alta (genérico, branco com faixa vermelha), em peças que somem enquanto ele come */
const avTex=cvs(1024,256,(g,w,h)=>{g.fillStyle='#f4f2ec';g.fillRect(0,0,w,h);g.fillStyle='#C8302C';g.fillRect(0,h*.55,w,h*.14);g.fillStyle='#2F5E9E';g.fillRect(0,h*.7,w,h*.05);g.fillStyle='rgba(0,0,0,.18)';for(let x=0;x<w;x+=128)g.fillRect(x,0,2,h);for(let x=6;x<w;x+=16){g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x,8,3,3);g.fillRect(x,h-12,3,3)}suja(g,w,h,.3)});
const avM=std({map:avTex,roughness:.35,metalness:.2}),brancoM=std({color:'#f4f2ec',roughness:.35,metalness:.2}),vermM=std({color:'#C8302C',roughness:.4});
function aviao(par,x,z,ry){const A=new T.Group(),P=[];const add=(m,k)=>{P.push([k,m]);return m};
 /* cabine e nariz */
 add(box(1.15,1.25,2.2,avM,0,1.35,0,A),5);add(box(1.0,.5,1.4,vidroM,0,1.75,-.1,A),5);
 const nz=cyl(.5,.6,1.1,avM,0,1.25,-1.6,A,16);nz.rotation.x=PI/2;add(nz,6);const sp=cyl(.05,.3,.4,vermM,0,1.25,-2.3,A,16);sp.rotation.x=-PI/2;add(sp,6);
 const hel=box(.12,1.9,.06,pretoM,0,1.25,-2.45,A);add(hel,6);AV.helice=hel;
 /* cone de cauda */
 const cd=cyl(.5,.16,3.4,avM,0,1.5,2.7,A,14);cd.rotation.x=-PI/2;add(cd,1);
 /* empenagem */
 add(box(2.6,.06,.7,brancoM,0,1.55,4.15,A),0);const fin=box(.06,1.2,.9,brancoM,0,2.1,4.1,A);fin.rotation.x=-.25;add(fin,0);add(box(.07,.25,.6,vermM,0,2.55,4.25,A),0);
 /* asa alta em duas metades, com montantes */
 [-1,1].forEach(s=>{add(box(4.3,.12,1.25,brancoM,s*2.3,2.05,-.1,A),s<0?2:3);add(box(.5,.13,1.26,vermM,s*4.2,2.05,-.1,A),s<0?2:3);
  const b=beam(v3(s*.55,.95,-.1),v3(s*2.3,2.0,-.1),.035,metalM,A);add(b,s<0?2:3)});
 /* trem de pouso */
 [[-.9,.2],[.9,.2],[0,-1.5]].forEach(([a,b],i)=>{const r=cyl(.22,.22,.14,pretoM,a,.22,b,A,18);r.rotation.z=PI/2;add(r,7);add(beam(v3(a*.6,.9,b),v3(a,.25,b),.03,metalM,A),4)});
 A.position.set(x,0,z);A.rotation.y=ry;A.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true}});par.add(A);
 /* restam: lista de grupos visíveis por etapa da refeição */
 A.userData.resta=n=>P.forEach(([k,m])=>m.visible=k>=n);return A}

/* ---------- texturas (1024 px, com relevo) ---------- */
const TXO={
 /* chão da selva: terra escura com folhas caídas */
 folhas:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#4a3a24';g.fillRect(0,0,w,h);for(let i=0;i<200;i++){const x=sr()*w,y=sr()*h,r=20+sr()*60,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(30,22,12,.35)':'rgba(110,100,50,.3)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<1400;i++){const x=sr()*w,y=sr()*h,l=10+sr()*22,a=sr()*6;g.save();g.translate(x,y);g.rotate(a);g.fillStyle=['#6b5a2a','#8a6a30','#5a6a2a','#3e5020','#9a7a3a'][i%5];g.beginPath();g.ellipse(0,0,l,l*.38,0,0,7);g.fill();g.strokeStyle='rgba(0,0,0,.3)';g.lineWidth=1;g.beginPath();g.moveTo(-l,0);g.lineTo(l,0);g.stroke();g.restore()}}),
 /* folha de bananeira: verde com nervuras */
 folhaB:cvs(512,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#3f7a2a';g.beginPath();g.moveTo(0,h/2);g.quadraticCurveTo(w*.5,-h*.1,w,h/2);g.quadraticCurveTo(w*.5,h*1.1,0,h/2);g.fill();g.strokeStyle='#8ab84a';g.lineWidth=5;g.beginPath();g.moveTo(0,h/2);g.lineTo(w,h/2);g.stroke();g.strokeStyle='rgba(30,60,20,.6)';g.lineWidth=2;for(let x=20;x<w;x+=18){g.beginPath();g.moveTo(x,h/2);g.lineTo(x+20,h*.1);g.moveTo(x,h/2);g.lineTo(x+20,h*.9);g.stroke()}}),
 /* palha / sapê das cabanas */
 sape:cvs(512,512,(g,w,h)=>{g.fillStyle='#9a7a40';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){const x=sr()*w,y=sr()*h;g.strokeStyle=sr()<.5?'#7a5a2a':'#c9a860';g.lineWidth=1.5;g.beginPath();g.moveTo(x,y);g.lineTo(x+sr()*4-2,y+14+sr()*10);g.stroke()}}),
 /* livros nas estantes */
 livros:cvs(1024,512,(g,w,h)=>{g.fillStyle='#3a2418';g.fillRect(0,0,w,h);const cs=['#C8302C','#2F5E9E','#E5B714','#3E7A6E','#8A4A6A','#D9A931','#5B6170','#a0522d','#e8e2d0'];for(let r=0;r<4;r++){let x=6;while(x<w-10){const bw=10+sr()*18,bh=90+sr()*24;g.fillStyle=cs[Math.floor(sr()*cs.length)];g.fillRect(x,r*128+120-bh,bw,bh);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x+2,r*128+130-bh,bw-4,4);g.fillStyle='rgba(0,0,0,.3)';g.fillRect(x+bw-2,r*128+120-bh,2,bh);x+=bw+1}g.fillStyle='#5a3a22';g.fillRect(0,r*128+120,w,8)}}),
 /* vaca: branca com manchas pretas */
 vaca:cvs(512,512,(g,w,h)=>{g.fillStyle='#f4f0e6';g.fillRect(0,0,w,h);for(let i=0;i<9;i++){g.fillStyle='#2a2422';g.beginPath();const x=sr()*w,y=sr()*h;g.ellipse(x,y,30+sr()*50,20+sr()*40,sr()*3,0,7);g.fill()}}),
 /* água do mar vista do alto */
 mar:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#1f6f96';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){const x=sr()*w,y=sr()*h,l=10+sr()*40;g.strokeStyle=sr()<.75?'rgba(15,60,90,.4)':'rgba(220,240,255,.45)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+l/2,y-4,x+l,y);g.stroke()}})
};
const folhasM=bump(std({map:rep(TXO.folhas,16,16),roughness:1}),.05);
const fbM=std({map:TXO.folhaB,transparent:true,alphaTest:.4,side:T.DoubleSide,roughness:.7});
const troncoM=std({color:'#6a5640',roughness:.9}),bananeiraM=std({color:'#6f7a3a',roughness:.8});
const verdes=['#1f4a18','#2d5a20','#1a3c14','#36662a'].map(c=>bump(std({map:rep(TXO.folhas,1,1),color:c,roughness:1}),.06));
/* bananeira: tronco e folhas grandes arqueadas */
function bananeira(par,x,z,s=1){cyl(.12*s,.18*s,2.6*s,bananeiraM,x,1.3*s,z,par,8);for(let i=0;i<7;i++){const a=i/7*PI*2+sr(),f=new T.Mesh(new T.PlaneGeometry(2.2*s,.8*s,6,1),fbM);const p=f.geometry.attributes.position;for(let k=0;k<p.count;k++){const u=(p.getX(k)/(2.2*s))+.5;p.setZ(k,-u*u*.9*s)}f.geometry.computeVertexNormals();
 f.position.set(x+Math.cos(a)*1.0*s,2.6*s,z+Math.sin(a)*1.0*s);f.rotation.set(-.3,-a,0,'YXZ');f.castShadow=true;par.add(f)}}
/* palmeira */
function palmeira(par,x,z,s=1){const h=6*s;for(let i=0;i<8;i++)cyl(.2*s-i*.01,.22*s-i*.01,h/8,troncoM,x+Math.sin(i*.3)*.3,h/16+i*h/8,z,par,8);for(let i=0;i<8;i++){const a=i/8*PI*2,f=new T.Mesh(new T.PlaneGeometry(3*s,.6*s,6,1),fbM);const p=f.geometry.attributes.position;for(let k=0;k<p.count;k++){const u=(p.getX(k)/(3*s))+.5;p.setZ(k,-u*u*1.6*s)}f.geometry.computeVertexNormals();f.position.set(x+.3+Math.cos(a)*1.4*s,h,z+Math.sin(a)*1.4*s);f.rotation.set(0,-a,-.2,'YXZ');f.castShadow=true;par.add(f)}}
/* moita de folhagem */
function moita(par,x,z,s=1){for(let i=0;i<4;i++){const m=new T.Mesh(new T.IcosahedronGeometry((.5+sr()*.4)*s,1),verdes[i%4]);m.position.set(x+(sr()-.5)*s,(.35+sr()*.3)*s,z+(sr()-.5)*s);m.scale.y=.8;m.castShadow=m.receiveShadow=true;par.add(m)}}
/* cipós pendurados */
function cipo(par,x,y,z,l){const pts=[];for(let i=0;i<=8;i++)pts.push(v3(x+Math.sin(i*.8)*.15,y-i*l/8,z+Math.cos(i*.6)*.1));const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),16,.03,5),std({color:'#3a4a1a',roughness:1}));m.castShadow=true;par.add(m)}
/* placa simples que surge (V11) */
const placa=(par,txt,x,y,z,w=2.6,h=.9,cor='#f3ead6',fg='#231819',bd='#C8302C',fs)=>{const p=textPlane(txt,w,h,{bg:cor,fg,border:bd,cast:true,W:1024,fs:fs||Math.min(170,1200/Math.max(...txt.split('\n').map(l=>l.length)))});p.position.set(x,y,z);p.visible=false;par.add(p);return p};

/* ---------- CEN-58: selva de Lubang ---------- */
mkEnv('selva',gp=>{
 const ch=plane(120,120,folhasM,gp);ch.rotation.x=-PI/2;
 /* fundo denso: colinas de mata */
 for(let i=0;i<16;i++){const m=new T.Mesh(new T.SphereGeometry(10+sr()*8,16,10),verdes[i%4]);m.scale.y=.7;m.position.set(-60+i*8,0,-50-sr()*20);gp.add(m)}
 for(let i=0;i<22;i++){const x=(sr()-.5)*40,z=-6-sr()*30;if(Math.abs(x)<2.5&&z>-10)continue;sr()<.55?bananeira(gp,x,z,1+sr()*.5):palmeira(gp,x,z,.9+sr()*.4)}
 for(let i=0;i<30;i++){const x=(sr()-.5)*24,z=-1-sr()*18;if(Math.abs(x)<1.6&&z>-6)continue;moita(gp,x,z,1+sr())}
 /* primeiro plano: folhas grandes que emolduram */
 [[-3.6,.4],[3.8,0],[-2.4,-5],[2.6,-5.5]].forEach(([x,z])=>bananeira(gp,x,z,.9));
 for(let i=0;i<14;i++)cipo(gp,(sr()-.5)*16,7,-2-sr()*14,3+sr()*3);
 /* esconderijo: telhado de folhas apoiado em varas */
 const esc=new T.Group();[[-1,-.6],[1,-.6]].forEach(([x,z])=>cyl(.05,.05,1.8,troncoM,x,.9,z,esc,6));const tet=box(2.6,.08,1.8,std({map:rep(TXO.sape,2,2),roughness:1}),0,1.5,0,esc);tet.rotation.x=.35;
 for(let i=0;i<10;i++){const f=new T.Mesh(new T.PlaneGeometry(1.4,.5),fbM);f.position.set(-1.2+i*.27,1.62,(sr()-.5)*1.2);f.rotation.set(-PI/2+.35,0,sr());esc.add(f)}
 esc.position.set(-3.2,0,-5.5);esc.rotation.y=.5;esc.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(esc);
 /* aldeia ao longe: cabanas de palafita com janelas acesas (cena da noite) */
 ON.janelas=[];[[-7,-20],[-3,-23],[2,-21],[6.5,-24]].forEach(([x,z],i)=>{const c=new T.Group();box(2.4,1.6,2,std({color:'#7a5a3a',roughness:.9}),0,1.6,0,c);[[-1,-.8],[1,-.8],[-1,.8],[1,.8]].forEach(([a,b])=>cyl(.06,.06,.8,troncoM,a,.4,b,c,6));
  const tt=new T.Mesh(new T.ConeGeometry(2.1,1.4,4),std({map:rep(TXO.sape,2,1),roughness:1}));tt.rotation.y=PI/4;tt.position.y=3.1;c.add(tt);const j=box(.5,.45,.04,emis('#FFC86A',2.2),0,1.7,1.02,c);ON.janelas.push(j);c.position.set(x,0,z);c.rotation.y=sr()-.5;c.traverse(o=>{if(o.isMesh&&o!==j)o.castShadow=o.receiveShadow=true});gp.add(c)});
 /* panfletos caindo (efeito) */
 const pfT=cvs(128,160,(g,w,h)=>{g.fillStyle='#F4EFE2';g.fillRect(0,0,w,h);g.fillStyle='#C8302C';g.fillRect(10,10,w-20,22);g.fillStyle='#231819';for(let y=44;y<h-10;y+=14)g.fillRect(10,y,w-20-(y%28),6)});
 ON.panf=[];for(let i=0;i<60;i++){const m=new T.Mesh(new T.PlaneGeometry(.32,.4),std({map:pfT,side:T.DoubleSide,roughness:.8}));m.castShadow=true;m.visible=false;gp.add(m);ON.panf.push({m,x:(sr()-.5)*8,z:-1-sr()*7,y0:6+sr()*8,v:.9+sr()*.6,r:sr()*6})}
 /* placas */
 ON.p29=placa(gp,'29 ANOS',0,3.0,-3.2,2.6,.9);ON.p29.scale.setScalar(.62);ON.ordem=placa(gp,'NUNCA\nSE RENDA',0,2.95,-3.2,2.0,1.2,'#f3ead6','#231819','#231819');ON.ordem.scale.setScalar(.75);
 ON.p44=placa(gp,'1944',0,2.9,-3.4,1.6,.8);ON.p74=placa(gp,'1974',-.6,3.0,-3.6,1.6,.8);
 ON.anoT=cvs(512,256,()=>{});ON.ano=textPlane('1950',1.6,.8,{bg:'#f3ead6',fg:'#231819',border:'#C8302C',cast:true,W:512,fs:150});ON.ano.position.set(.5,2.9,-3.4);ON.ano.visible=false;gp.add(ON.ano);
 ON.anos=['1950','1960','1972'].map(t=>{const p=placa(gp,t,.5,2.9,-3.4,1.6,.8);return p});
 /* carimbo vermelho sobre a placa da ordem */
 const cT=cvs(512,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#C8302C';g.lineWidth=14;g.strokeRect(14,14,w-28,h-28);g.fillStyle='#C8302C';g.font='900 92px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('ORDEM',w/2,160)});
 ON.carimbo=new T.Mesh(new T.PlaneGeometry(1.1,.55),std({map:cT,transparent:true,roughness:.8}));ON.carimbo.position.set(.45,2.6,-3.15);ON.carimbo.rotation.z=-.2;ON.carimbo.visible=false;gp.add(ON.carimbo);
 /* feixes de sol entre as copas */
 [[-1.5,-4],[2,-7],[0,-10]].forEach(([x,z])=>feixe(gp,v3(x+2,12,z-2),v3(x,0,z),.4,1.6,'#FFF0C0',.07));
 const hemi=new T.HemisphereLight('#d8f0c8','#3a3a20',.75);gp.add(hemi);const lu=dirL(gp,'#fff1c8',1.9,v3(10,30,10),v3(0,0,-4),22);
 return{nome:'Selva de Lubang',ceu:'dia',fog:['#7a9a70',22,95],hemi,sol:lu,lua:v3(-30,40,-120),
  upd:(t)=>{}}});

/* ---------- CEN-59: céu sobre a ilha ---------- */
mkEnv('ceuIlha',gp=>{
 const mar=new T.Mesh(new T.PlaneGeometry(800,800),std({map:rep(TXO.mar,40,40),roughness:.2,metalness:.3}));mar.rotation.x=-PI/2;mar.position.y=-30;mar.receiveShadow=true;gp.add(mar);ON.mar=mar;
 /* ilha: morros verdes com praia */
 const ilha=new T.Group();const praia=new T.Mesh(new T.CylinderGeometry(46,50,3,40),std({color:'#e8d29a',roughness:1}));praia.position.y=-30;ilha.add(praia);
 [[0,0,30,22],[-18,10,18,14],[16,-8,20,16],[4,18,14,10]].forEach(([x,z,r,h])=>{const m=new T.Mesh(new T.SphereGeometry(r,24,12),bump(std({map:rep(TXO.folhas,6,3),color:'#3a7a2a',roughness:1}),.08));m.scale.y=h/r;m.position.set(x,-30,z);m.castShadow=m.receiveShadow=true;ilha.add(m)});
 for(let i=0;i<120;i++){const a=sr()*PI*2,d=sr()*34;const m=new T.Mesh(new T.IcosahedronGeometry(2+sr()*2,0),verdes[i%4]);m.position.set(Math.cos(a)*d,-30+Math.max(0,16-d*.45),Math.sin(a)*d);ilha.add(m)}
 ilha.position.set(0,0,-90);gp.add(ilha);
 /* nuvens fofas */
 ON.nuvens=[];for(let i=0;i<14;i++){const n=new T.Group();for(let k=0;k<5;k++){const b=new T.Mesh(new T.SphereGeometry(3+sr()*3,14,10),std({color:'#ffffff',roughness:1}));b.position.set(k*3.4-7,sr()*2,sr()*2);n.add(b)}n.position.set((sr()-.5)*120,5+sr()*14,-20-sr()*120);gp.add(n);ON.nuvens.push(n)}
 ON.av=aviao(gp,0,0,0);ON.av.scale.setScalar(1.4);ON.av.position.set(0,4,-14);
 /* placa do fim da guerra */
 ON.p45=placa(gp,'1945\nA GUERRA ACABOU',0,9.0,-12,4.6,2.0);
 /* panfletos saindo do avião */
 const pfT=cvs(128,160,(g,w,h)=>{g.fillStyle='#F4EFE2';g.fillRect(0,0,w,h);g.fillStyle='#C8302C';g.fillRect(10,10,w-20,22)});
 ON.panfC=[];for(let i=0;i<40;i++){const m=new T.Mesh(new T.PlaneGeometry(.8,1.0),std({map:pfT,side:T.DoubleSide,roughness:.8}));m.visible=false;gp.add(m);ON.panfC.push({m,d:sr()*1.2,dx:(sr()-.5)*6,dz:(sr()-.5)*4,r:sr()*6})}
 const hemi=new T.HemisphereLight('#d8ecff','#2a5a6a',.9);gp.add(hemi);const lu=dirL(gp,'#fff4e0',1.5,v3(30,60,20),v3(0,0,-14),40);
 return{nome:'Céu sobre a ilha',ceu:'dia',fog:['#cfe3f5',140,620],hemi,sol:lu,
  upd:(t)=>{ON.mar.material.map.offset.set(t*.004,t*.002);AV.helice.rotation.z=t*40;ON.nuvens.forEach((n,i)=>n.position.x+=.01*(1+i%3))}}});

/* ---------- CEN-60: livraria em Tóquio ---------- */
mkEnv('livraria',gp=>{
 const ch=plane(12,12,bump(std({map:rep(TXM.tabua,3,3),roughness:.7}),.03),gp);ch.rotation.x=-PI/2;
 const livM=bump(std({map:TXO.livros,roughness:.8}),.03);
 /* estantes cheias */
 [[0,-3,0],[-3.4,-1,PI/2],[3.4,-1,-PI/2]].forEach(([x,z,r])=>{const e=new T.Group();box(4.6,3.2,.5,std({color:'#4a2c1c',roughness:.7}),0,1.6,-.05,e);const f=new T.Mesh(new T.PlaneGeometry(4.4,3.0),livM);f.position.set(0,1.6,.21);e.add(f);e.position.set(x,0,z);e.rotation.y=r;e.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(e)});
 const pa=plane(12,4,std({color:'#c9b48a',roughness:.9}),gp);pa.position.set(0,2,-3.35);
 /* balcão, pilhas de livros e caixa registradora */
 const bc=std({color:'#6e4a2c',roughness:.6});box(2.8,1.0,.8,bc,0,.5,-.4,gp);box(3,.08,.95,std({color:'#8a5e38',roughness:.5}),0,1.04,-.4,gp);
 const cs=['#C8302C','#2F5E9E','#E5B714','#3E7A6E','#8A4A6A'];
 [[-1.1,-.4,6],[1.0,-.5,4],[-2.4,.6,9],[2.2,.8,7]].forEach(([x,z,n])=>{const y0=x>-2&&x<2?1.08:0;for(let i=0;i<n;i++){const b=box(.5+sr()*.1,.09,.36,std({color:cs[i%5],roughness:.7}),x+(sr()-.5)*.05,y0+.045+i*.09,z,gp);b.rotation.y=(sr()-.5)*.3}});
 box(.5,.3,.4,std({color:'#2b2b2e',metalness:.4}),.4,1.23,-.4,gp);
 /* luminária pendente quente com feixe */
 cyl(.4,.08,.3,std({color:'#2b2f2a',metalness:.5}),0,3.2,-.4,gp,16);box(.3,.05,.3,emis('#FFC86A',2.4),0,3.05,-.4,gp);
 const pl=new T.SpotLight('#FFD9A0',2.6,10,PI/3.2,.5,1);pl.position.set(0,3.05,-.4);pl.target.position.set(0,0,-.4);pl.castShadow=true;pl.shadow.mapSize.set(2048,2048);gp.add(pl,pl.target);
 feixe(gp,v3(0,3.0,-.4),v3(0,0,-.4),.15,1.6,'#FFD9A0',.1);
 ON.placaLiv=textPlane('LIVROS',2.0,.6,{bg:'#3a2418',fg:'#FFD25A',border:'#D9A931',cast:false,W:1024,fs:170});ON.placaLiv.position.set(0,3.6,-2.6);gp.add(ON.placaLiv);
 const hemi=new T.HemisphereLight('#f0e2c8','#3a2418',.6);gp.add(hemi);
 return{nome:'Livraria em Tóquio',bg:'#1a120c',hemi}});

/* ---------- CEN-61: fazenda no Brasil ---------- */
mkEnv('fazenda',gp=>{
 const ch=plane(400,400,bump(std({map:rep(TXM.grama,60,60),color:'#8ab05a',roughness:1}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-60;
 /* morros suaves ao fundo */
 for(let i=0;i<10;i++){const m=new T.Mesh(new T.SphereGeometry(30+sr()*20,20,10),std({color:i%2?'#6f9a48':'#5f8a3a',roughness:1}));m.scale.y=.22;m.position.set(-150+i*34,0,-140-sr()*40);gp.add(m)}
 /* cerca de madeira */
 const cM=std({color:'#7a5a3a',roughness:.9});for(let i=0;i<22;i++){cyl(.07,.08,1.3,cM,-11+i*1.1,.65,-1.6,gp,6)}[.5,1.0].forEach(y=>box(24,.08,.06,cM,0,y,-1.6,gp));
 /* ipê amarelo (árvore brasileira) e casa da fazenda */
 const ipe=(x,z,s)=>{cyl(.2*s,.3*s,3*s,troncoM,x,1.5*s,z,gp,8);for(let i=0;i<7;i++){const m=new T.Mesh(new T.IcosahedronGeometry((1.1+sr()*.6)*s,1),std({color:sr()<.5?'#F2C230':'#E5B714',roughness:.9}));m.position.set(x+(sr()-.5)*2.4*s,(3+sr()*1.4)*s,z+(sr()-.5)*2*s);m.castShadow=true;gp.add(m)}};
 ipe(-5,-9,1.3);ipe(7,-16,1.1);
 const casa=new T.Group();box(6,2.8,4,std({color:'#f2ead8',roughness:.9}),0,1.4,0,casa);const tel=new T.Mesh(new T.ConeGeometry(4.6,2,4),std({color:'#b0502e',roughness:.8}));tel.rotation.y=PI/4;tel.scale.z=.75;tel.position.y=3.8;casa.add(tel);box(.9,1.6,.05,std({color:'#3E7A6E'}),0,.8,2.02,casa);[-1.8,1.8].forEach(x=>box(.8,.7,.05,std({color:'#2F5E9E'}),x,1.7,2.02,casa));
 casa.position.set(4,0,-22);casa.rotation.y=-.3;casa.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(casa);
 /* vacas em 3D simples (brancas com manchas) */
 const vM=std({map:TXO.vaca,roughness:.8});const vaca=(x,z,r)=>{const v=new T.Group();box(1.6,.8,.7,vM,0,1.0,0,v);box(.45,.45,.4,vM,.95,1.3,0,v);box(.2,.2,.38,std({color:'#e8b0a0'}),1.2,1.2,0,v);[[-.6,-.25],[.6,-.25],[-.6,.25],[.6,.25]].forEach(([a,b])=>box(.14,.6,.14,vM,a,.3,b,v));[-1,1].forEach(s=>box(.06,.16,.06,std({color:'#e8e0c8'}),.95,1.6,s*.15,v));
  v.position.set(x,0,z);v.rotation.y=r;v.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(v);return v};
 ON.vacas=[vaca(1.6,-2.6,-.4),vaca(-3,-6,.6),vaca(4,-8,2.4),vaca(-7,-12,1),vaca(9,-11,-.8),vaca(-1,-14,2)];
 const hemi=new T.HemisphereLight('#ffe8c8','#5a6a3a',.85);gp.add(hemi);const lu=dirL(gp,'#ffd9a0',1.9,v3(-30,18,-20),v3(0,0,-4),26);
 return{nome:'Fazenda no Brasil',ceu:'dia',fog:['#f0d8b8',40,260],hemi,sol:lu,upd:(t)=>{ON.vacas.forEach((v,i)=>v.children[1].rotation.z=Math.sin(t*1.2+i)*.12)}}});

/* ---------- efeitos ---------- */
const pop=(m,t,t0=.2,d=.45)=>{if(m.userData.s0==null)m.userData.s0=m.scale.x>.01?m.scale.x:1;m.visible=true;m.scale.setScalar(m.userData.s0*Math.max(.001,CV.V11.f(cl01((t-t0)/d))))};
const esconde=()=>{[ON.p29,ON.ordem,ON.p44,ON.p74,...ON.anos].forEach(p=>p.visible=false);ON.carimbo.visible=false;ON.panf.forEach(p=>p.m.visible=false)};
Object.assign(FX,{
 limpa:{s(){esconde()}},
 p29:{s(){esconde()},u(t){const k=cl01((t-.2)/.2);ON.p29.visible=t>.2;ON.p29.position.y=3.0+2*(1-CV.V08.f(k))+(t>.4?.15*CV.V09.f(cl01((t-.4)/.3)):0);if(k>=1&&!tremor)tremor=[t,.3]},e(){ON.p29.visible=false}},
 p44:{s(){esconde()},u(t){pop(ON.p44,t,.15,.4)},e(){ON.p44.visible=false}},
 p74:{s(){esconde()},u(t){pop(ON.p74,t,.4,.4)},e(){ON.p74.visible=false}},
 ordem:{s(){esconde()},u(t){pop(ON.ordem,t,.1,.4);const k=cl01((t-.7)/.14);ON.carimbo.visible=t>.7;ON.carimbo.scale.setScalar(lp(2.2,1,CV.V08.f(k)));if(k>=1&&!tremor)tremor=[t,.3]},e(){ON.ordem.visible=false;ON.carimbo.visible=false}},
 anos:{s(){esconde()},u(t){const i=Math.min(2,Math.floor(t/.5));ON.anos.forEach((p,j)=>{if(j===i)pop(p,t,i*.5,.3);else p.visible=false})},e(){ON.anos.forEach(p=>p.visible=false)}},
 panfletos:{s(){esconde()},u(t){ON.panf.forEach((p,i)=>{const y=p.y0-p.v*t*2.2;p.m.visible=true;p.m.position.set(p.x+Math.sin(t*2+i)*.4,Math.max(.02,y),p.z);p.m.rotation.set(y>.05?t*p.r*.6+i:-PI/2,y>.05?t*p.r*.4:0,y>.05?Math.sin(t*3+i):0)})},e(){ON.panf.forEach(p=>p.m.visible=false)}},
 janelas:{s(){ON.janelas.forEach(j=>j.material=emis('#FFC86A',2.2))},u(t){ON.janelas.forEach((j,i)=>{if(t>.5+i*.4&&!j.userData.off){j.material=std({color:'#1a140e',roughness:1});j.userData.off=1}})},e(){ON.janelas.forEach(j=>{j.userData.off=0;j.material=emis('#FFC86A',2.2)})}},
 voo:{s(){ON.p45.visible=false},u(t){ON.av.position.set(lp(-14,14,t/4),4+Math.sin(t)*.2,-14);ON.av.rotation.set(0,-PI/2,Math.sin(t*1.3)*.05)}},
 voo2:{s(){ON.p45.visible=false},u(t){ON.av.position.set(lp(-4,4,t/1.3),4,-14);ON.av.rotation.set(0,-PI/2,Math.sin(t*1.3)*.05)}},
 voo45:{s(){},u(t){ON.av.position.set(lp(-10,10,t/3),4,-14);ON.av.rotation.set(0,-PI/2,0);pop(ON.p45,t,.4,.45)},e(){ON.p45.visible=false}},
 vooPanf:{s(){},u(t){const ax=lp(-8,8,t/3);ON.av.position.set(ax,4,-14);ON.av.rotation.set(0,-PI/2,0);ON.panfC.forEach(p=>{const k=Math.max(0,t-p.d);p.m.visible=k>0;p.m.position.set(lp(-8,8,p.d/3)+p.dx*k*.4,4-k*2.6,-14+p.dz*k*.4);p.m.rotation.set(k*p.r,k*p.r*.7,0)})},e(){ON.panfC.forEach(p=>p.m.visible=false)}}
});
window.__ON=ON;
}
