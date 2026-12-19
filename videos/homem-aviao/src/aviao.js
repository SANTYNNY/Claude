/* gradação de cor do vídeo (07-paleta: acabamento): mais saturação e contraste, como os originais */
const GRADE='saturate(1.2) contrast(1.06)';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O Homem que Comeu um Avião (biblioteca: CEN-54 a CEN-57) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo. */
{
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const AV={};
/* ---------- texturas (1024 px, com relevo) ---------- */
const TXA={
 /* chapa ondulada do hangar: faixas verticais com rebites e manchas */
 chapa:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#8f969c';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=32){const gr=g.createLinearGradient(x,0,x+32,0);gr.addColorStop(0,'rgba(255,255,255,.18)');gr.addColorStop(.5,'rgba(0,0,0,.16)');gr.addColorStop(1,'rgba(255,255,255,.18)');g.fillStyle=gr;g.fillRect(x,0,32,h)}
  for(let y=0;y<h;y+=256){g.fillStyle='rgba(0,0,0,.25)';g.fillRect(0,y,w,4);for(let x=8;x<w;x+=32){g.fillStyle='rgba(230,230,230,.5)';g.fillRect(x,y+10,4,4)}}
  for(let i=0;i<50;i++){const x=sr()*w,y=sr()*h;const gr=g.createLinearGradient(0,y,0,y+160);gr.addColorStop(0,'rgba(120,80,40,.3)');gr.addColorStop(1,'rgba(120,80,40,0)');g.fillStyle=gr;g.fillRect(x,y,4+sr()*10,160)}suja(g,w,h,.8)}),
 /* piso de concreto polido com manchas de óleo e faixa amarela */
 piso:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#9b9a94';g.fillRect(0,0,w,h);for(let i=0;i<220;i++){const x=sr()*w,y=sr()*h,r=20+sr()*80,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.7?'rgba(60,58,52,.18)':'rgba(230,228,220,.2)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<6;i++){const x=sr()*w,y=sr()*h,r=30+sr()*50;g.fillStyle='rgba(30,28,30,.25)';g.beginPath();g.ellipse(x,y,r,r*.6,sr()*3,0,7);g.fill()}
  g.fillStyle='rgba(0,0,0,.2)';for(let x=0;x<w;x+=256)g.fillRect(x,0,3,h);for(let y=0;y<h;y+=256)g.fillRect(0,y,w,3);for(let i=0;i<6000;i++){g.fillStyle=sr()<.5?'rgba(70,70,66,.4)':'rgba(210,210,204,.4)';g.fillRect(sr()*w,sr()*h,2,2)}}),
 /* cortina de veludo vermelho com dobras */
 cortina:cvs(1024,1024,(g,w,h)=>{for(let x=0;x<w;x++){const k=.5+.5*Math.sin(x/w*PI*16);const r=Math.round(120+90*k),gg=Math.round(18+20*k),b=Math.round(26+20*k);g.fillStyle=`rgb(${r},${gg},${b})`;g.fillRect(x,0,1,h)}
  for(let i=0;i<9000;i++){g.fillStyle=sr()<.5?'rgba(0,0,0,.12)':'rgba(255,200,200,.08)';g.fillRect(sr()*w,sr()*h,1,3)}g.fillStyle='#D9A931';g.fillRect(0,h-40,w,40);for(let x=0;x<w;x+=24){g.fillStyle='#a88220';g.fillRect(x,h-40,8,40)}}),
 /* azulejo do consultório */
 azulejo:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#bfe0dc';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=128)for(let x=0;x<w;x+=128){g.fillStyle=`rgba(${sr()<.5?'255,255,255':'60,120,115'},${.05+sr()*.08})`;g.fillRect(x+4,y+4,120,120)}
  g.fillStyle='#e9f2f0';for(let x=0;x<w;x+=128)g.fillRect(x,0,5,h);for(let y=0;y<h;y+=128)g.fillRect(0,y,w,5);suja(g,w,h,.4)}),
 /* piso xadrez de linóleo */
 xadrez:cvs(1024,1024,(g,w,h)=>{for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x+y)%2?'#e8e2d2':'#3e5a6e';g.fillRect(x*128,y*128,128,128)}for(let i=0;i<8000;i++){g.fillStyle=sr()<.5?'rgba(0,0,0,.08)':'rgba(255,255,255,.08)';g.fillRect(sr()*w,sr()*h,2,2)}suja(g,w,h,.6)}),
 /* toalha xadrez vermelha e branca */
 toalha:cvs(512,512,(g,w,h)=>{g.fillStyle='#f4f0e6';g.fillRect(0,0,w,h);g.fillStyle='rgba(200,48,44,.55)';for(let x=0;x<w;x+=64)g.fillRect(x,0,32,h);for(let y=0;y<h;y+=64)g.fillRect(0,y,w,32);for(let i=0;i<3000;i++){g.fillStyle='rgba(0,0,0,.06)';g.fillRect(sr()*w,sr()*h,2,1)}}),
 /* parede do estômago: rosa-coral com dobras (rugas gástricas), estilizada e limpa */
 estomago:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#e8887a';g.fillRect(0,0,w,h);
  for(let i=0;i<34;i++){const y=sr()*h;g.strokeStyle='rgba(170,60,60,.45)';g.lineWidth=10+sr()*14;g.beginPath();g.moveTo(0,y);for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x*.012+i)*40);g.stroke();
   g.strokeStyle='rgba(255,190,170,.4)';g.lineWidth=5;g.beginPath();g.moveTo(0,y-12);for(let x=0;x<=w;x+=32)g.lineTo(x,y-12+Math.sin(x*.012+i)*40);g.stroke()}
  for(let i=0;i<200;i++){const x=sr()*w,y=sr()*h,r=8+sr()*30,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,220,200,.35)');gr.addColorStop(1,'rgba(255,220,200,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}}),
 /* madeira escura do caixão */
 madeira:cvs(512,512,(g,w,h)=>{g.fillStyle='#4a2c1c';g.fillRect(0,0,w,h);for(let i=0;i<120;i++){g.strokeStyle=`rgba(${sr()<.5?'20,10,5':'120,80,50'},.35)`;g.lineWidth=1+sr()*3;const y=sr()*h;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(w/3,y+sr()*20-10,w*2/3,y+sr()*20-10,w,y);g.stroke()}})
};
const chapaM=bump(std({map:rep(TXA.chapa,6,1.5),roughness:.55,metalness:.45}),.05);
const pisoM=bump(std({map:rep(TXA.piso,6,6),roughness:.6}),.02);
const tabuaM=bump(std({map:rep(TXM.tabua,4,4),roughness:.75}),.035);
const metalM=std({color:'#b9c0c7',roughness:.35,metalness:.75}),pretoM=std({color:'#1b1b1e',roughness:.8}),vidroM=std({color:'#26314d',roughness:.1,metalness:.5});
const toalhaM=std({map:rep(TXA.toalha,2,2),roughness:.9});
/* mesa com toalha xadrez (o restaurante do Senhor Come-Tudo) */
function mesa(par,x,z,w=2.2,d=1.1,h=.95){const g2=new T.Group();box(w+.1,.04,d+.1,toalhaM,0,h,0,g2);box(w+.1,.3,.02,toalhaM,0,h-.16,d/2+.05,g2);box(w+.1,.3,.02,toalhaM,0,h-.16,-d/2-.05,g2);
 [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>cyl(.04,.04,h,std({color:'#5a3a22'}),a*(w/2-.1),h/2,b*(d/2-.1),g2,8));g2.position.set(x,0,z);par.add(g2);return g2}
function prato(par,x,y,z,s=1){const g2=new T.Group();cyl(.26*s,.2*s,.03,std({color:'#f6f4ee',roughness:.4}),0,.015,0,g2,28);cyl(.18*s,.18*s,.032,std({color:'#e9e5da',roughness:.4}),0,.02,0,g2,28);g2.position.set(x,y,z);par.add(g2);return g2}
/* talheres gigantes 3D */
function garfo3(par,x,y,z,r=0){const g2=new T.Group();box(.06,.02,.7,metalM,0,0,.2,g2);box(.2,.02,.08,metalM,0,0,-.18,g2);[-.075,-.025,.025,.075].forEach(a=>box(.025,.02,.3,metalM,a,0,-.36,g2));g2.position.set(x,y,z);g2.rotation.y=r;par.add(g2);return g2}
function faca3(par,x,y,z,r=0){const g2=new T.Group();box(.07,.03,.36,std({color:'#5a3a22'}),0,0,.3,g2);box(.09,.01,.56,metalM,0,0,-.16,g2);g2.position.set(x,y,z);g2.rotation.y=r;par.add(g2);return g2}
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

/* ---------- CEN-54: hangar com o avião e a mesa posta ---------- */
mkEnv('hangar',gp=>{
 const ch=plane(60,60,pisoM,gp);ch.rotation.x=-PI/2;
 /* pista lá fora (pela porta aberta no fundo) */
 const fora=plane(400,300,bump(std({map:rep(TXM.grama,60,40),color:'#7fa05a',roughness:1}),.03),gp);fora.rotation.x=-PI/2;fora.position.set(0,-.01,-170);
 const pista=plane(14,300,std({color:'#4a4a4c',roughness:.9}),gp);pista.rotation.x=-PI/2;pista.position.set(0,.005,-170);
 for(let i=0;i<20;i++){const f=plane(.4,4,std({color:'#f4f2ec'}),gp);f.rotation.x=-PI/2;f.position.set(0,.01,-24-i*12)}
 for(let i=0;i<20;i++){const s=1.5+sr();const x=(sr()<.5?-1:1)*(16+sr()*60),z=-40-sr()*120;cyl(.15*s,.22*s,2*s,std({color:'#6a5640'}),x,s,z,gp,7);const c=new T.Mesh(new T.IcosahedronGeometry(1.4*s,1),std({color:sr()<.5?'#3d6a2a':'#2d5220',roughness:1}));c.position.set(x,2.6*s,z);c.castShadow=true;gp.add(c)}
 /* casca do hangar: arco de chapa ondulada (meio cilindro), parede do fundo aberta */
 const casca=new T.Mesh(new T.CylinderGeometry(11,11,26,40,1,true,PI/2,PI),chapaM);casca.material.side=T.DoubleSide;casca.rotation.x=PI/2;casca.position.set(0,0,-5);casca.receiveShadow=true;gp.add(casca);
 /* claraboias de acrílico no teto */
 [-1,1].forEach(s=>{for(let i=0;i<3;i++){const c=box(1.6,.05,3,emis('#EAF4FF',1.2),s*5.2,9.4,4-i*8,gp);c.rotation.z=-s*.5;c.castShadow=false}});
 /* arcos de estrutura */
 for(let i=0;i<7;i++){const a=new T.Mesh(new T.TorusGeometry(10.85,.12,6,40,PI),std({color:'#3a4048',metalness:.6,roughness:.5}));a.position.set(0,0,8-i*4.3);gp.add(a)}
 /* parede de trás (frente da câmera) fechada, com porta pequena */
 const fr=new T.Mesh(new T.CircleGeometry(11,40,0,PI),chapaM);fr.position.set(0,0,8.05);fr.rotation.y=PI;gp.add(fr);
 /* parede do fundo com o portão aberto (vão de 12 × 7 m) */
 {const sh=new T.Shape();sh.absarc(0,0,11,0,PI,false);sh.lineTo(-11,0);const ho=new T.Path();ho.moveTo(-6,0);ho.lineTo(6,0);ho.lineTo(6,7);ho.lineTo(-6,7);ho.closePath();sh.holes.push(ho);
  const pf=new T.Mesh(new T.ShapeGeometry(sh,32),chapaM);pf.position.set(0,0,-17.9);pf.receiveShadow=pf.castShadow=true;gp.add(pf);box(12.4,.5,.5,std({color:'#E5B714',roughness:.5}),0,7.2,-17.8,gp)}
 /* portão aberto no fundo: duas folhas recolhidas */
 [-1,1].forEach(s=>{const f=box(4,9,.2,chapaM,s*9,4.5,-17.6,gp)});
 /* luminárias de galpão com feixes */
 [[-4,-2],[4,-2],[-4,-9],[4,-9]].forEach(([x,z])=>{cyl(.5,.05,.4,std({color:'#2b2f2a',metalness:.6}),x,8.6,z,gp,16);box(.5,.06,.5,emis('#FFE6B0',2.4),x,8.38,z,gp);feixe(gp,v3(x,8.3,z),v3(x,0,z),.25,2.2,'#FFE6B0',.07)});
 const pl=new T.PointLight('#FFE6B0',1.6,22,2);pl.position.set(0,7,-4);gp.add(pl);
 /* bancada de ferramentas, caixas de ferramenta, tambores, escada */
 box(3,.08,.8,std({color:'#6e5236',roughness:.6}),-7,1.0,-6,gp);[[-8.4,-6.3],[-5.6,-6.3],[-8.4,-5.7],[-5.6,-5.7]].forEach(([x,z])=>box(.08,1,.08,std({color:'#3a3a3a'}),x,.5,z,gp));
 box(.7,.4,.4,vermM,-7.6,1.24,-6,gp);box(.5,.3,.35,std({color:'#2F5E9E'}),-6.5,1.19,-6,gp);
 const painel=box(3,1.6,.05,std({color:'#cfc6a8',roughness:.9}),-7,2.4,-6.42,gp);for(let i=0;i<8;i++)box(.06,.5,.04,metalM,-8.2+i*.34,2.4,-6.38,gp);
 [[7,-6],[7.7,-6.4],[7.3,-5.3]].forEach(([x,z])=>cyl(.32,.32,.9,std({color:'#C8302C',metalness:.3,roughness:.5}),x,.45,z,gp,16));
 /* o avião e a mesa posta na frente dele */
 AV.aviao=aviao(gp,0,-7,PI*.82);
 AV.mesaH=mesa(gp,0,-1.5);prato(gp,0,1.0,-1.4,1.3);garfo3(gp,-.62,1.0,-1.35,.1);faca3(gp,.62,1.0,-1.35,-.1);
 cyl(.06,.05,.22,std({color:'#cfe6f5',transparent:true,opacity:.6,roughness:.05}),.85,1.1,-1.7,gp,14);
 /* plaquinha 1978 → 1980 e peso de 9 toneladas (efeitos) */
 AV.anos=textPlane('1978 → 1980',2.6,.9,{bg:'#f3ead6',fg:'#231819',border:'#C8302C',cast:true,W:1024,fs:120});AV.anos.position.set(.4,3.0,-3);AV.anos.scale.setScalar(.7);AV.anos.visible=false;gp.add(AV.anos);
 const pT=cvs(512,512,(g,w,h)=>{g.fillStyle='#3a3f46';g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.08)';g.fillRect(0,0,w,40);g.fillStyle='#f4f2ec';g.textAlign='center';g.font='900 150px "Archivo Black",sans-serif';g.fillText('9',w/2,250);g.font='900 66px "Archivo Black",sans-serif';g.fillText('TONELADAS',w/2,360);suja(g,w,h,.6)});
 const pm=std({map:pT,roughness:.5,metalness:.5});AV.peso=new T.Group();
 const lado=std({color:'#3a3f46',roughness:.5,metalness:.5});const pb=new T.Mesh(new T.BoxGeometry(2.4,2.2,1.6),[lado,lado,lado,lado,pm,lado]);pb.position.y=1.1;pb.castShadow=pb.receiveShadow=true;AV.peso.add(pb);
 const al=new T.Mesh(new T.TorusGeometry(.45,.12,8,20,PI),std({color:'#2f343a',metalness:.6}));al.position.y=2.2;AV.peso.add(al);
 AV.peso.position.set(0,0,-4.5);AV.peso.visible=false;gp.add(AV.peso);
 /* prato final: banana e ovo cozido (fecho) */
 AV.pratoF=new T.Group();prato(AV.pratoF,0,0,0,1.3);
 const ban=new T.Mesh(new T.TorusGeometry(.16,.045,10,20,PI*.9),std({color:'#F0B800',roughness:.45}));ban.rotation.set(-PI/2,0,.3);ban.position.set(-.05,.07,.02);ban.castShadow=true;AV.pratoF.add(ban);
 const ovo=new T.Mesh(new T.SphereGeometry(.08,16,12),std({color:'#fbf8f0',roughness:.4}));ovo.scale.set(1,.8,1.25);ovo.position.set(.13,.07,.04);ovo.castShadow=true;AV.pratoF.add(ovo);
 AV.pratoF.position.set(0,1.035,-1.4);AV.pratoF.visible=false;gp.add(AV.pratoF);
 /* peças de metal espalhadas (sobras) */
 AV.sobras=[];for(let i=0;i<10;i++){const m=box(.2+sr()*.3,.03,.15+sr()*.2,sr()<.6?brancoM:vermM,(sr()-.5)*3,.02,-4-sr()*4,gp);m.rotation.y=sr()*3;m.visible=false;AV.sobras.push(m)}
 const hemi=new T.HemisphereLight('#e8eef4','#5a5a52',.8);gp.add(hemi);const lu=dirL(gp,'#fff1d6',2.1,v3(8,26,-40),v3(0,0,-4),22);
 return{nome:'Hangar com o avião',ceu:'dia',fog:['#d8e6f0',40,260],hemi,sol:lu,upd:(t)=>{AV.helice.rotation.z=Math.sin(t*.4)*.2}}});

/* ---------- CEN-55: palco do espetáculo ---------- */
mkEnv('palco',gp=>{
 const ch=plane(30,30,tabuaM,gp);ch.rotation.x=-PI/2;
 /* boca de cena: cortina de fundo, bambolinas e laterais de veludo */
 const cM=bump(std({map:rep(TXA.cortina,3,1),roughness:.85}),.04);
 const fundo=new T.Mesh(new T.PlaneGeometry(16,9,40,1),cM);const fp=fundo.geometry.attributes.position;for(let i=0;i<fp.count;i++)fp.setZ(i,Math.sin(fp.getX(i)*2.2)*.18);fundo.geometry.computeVertexNormals();fundo.position.set(0,4.5,-5);fundo.receiveShadow=true;gp.add(fundo);
 [-1,1].forEach(s=>{const l=new T.Mesh(new T.PlaneGeometry(3,9,16,1),cM);const q=l.geometry.attributes.position;for(let i=0;i<q.count;i++)q.setZ(i,Math.sin(q.getX(i)*3)*.2);l.geometry.computeVertexNormals();l.position.set(s*5.6,4.5,-1.6);l.rotation.y=-s*.35;l.receiveShadow=true;gp.add(l)});
 const bamb=new T.Mesh(new T.PlaneGeometry(16,1.6,40,1),cM);bamb.position.set(0,7.6,-1.2);gp.add(bamb);
 /* moldura dourada do palco */
 const ouro=std({color:'#D9A931',roughness:.35,metalness:.7});box(15,.35,.35,ouro,0,8.5,-1,gp);[-1,1].forEach(s=>box(.35,8.5,.35,ouro,s*7.3,4.25,-1,gp));
 /* borda do palco e ribalta */
 box(16,.5,.4,std({color:'#3a2418',roughness:.7}),0,-.25,2.6,gp);for(let i=0;i<14;i++){const b=box(.22,.1,.14,emis('#FFD9A0',1.8),-6.5+i,.06,2.45,gp)}
 /* letreiro MONSIEUR MANGETOUT com lâmpadas */
 AV.letreiro=new T.Group();const lt=textPlane('MONSIEUR\nMANGETOUT',5.4,2.0,{bg:'#231819',fg:'#FFD25A',border:'#D9A931',cast:false,W:1024,fs:150});AV.letreiro.add(lt);
 AV.bulbos=[];for(let i=0;i<26;i++){const a=i/26,per=2*(5.4+2.0);let d=a*per,x,y;if(d<5.4){x=-2.7+d;y=1.05}else if(d<7.4){x=2.75;y=1.05-(d-5.4)}else if(d<12.8){x=2.7-(d-7.4);y=-1.05}else{x=-2.75;y=-1.05+(d-12.8)}
  const b=new T.Mesh(new T.SphereGeometry(.07,10,8),emis('#FFE6A0',2.2));b.position.set(x,y,.05);AV.letreiro.add(b);AV.bulbos.push(b)}
 AV.letreiro.position.set(0,5.6,-4.7);gp.add(AV.letreiro);
 /* mesa no centro com os objetos que ele comeu */
 AV.mesaP=mesa(gp,0,-.4,2.6,1.2);prato(gp,-.5,1.0,-.3,1.1);garfo3(gp,-1.05,1.0,-.25,.1);faca3(gp,.05,1.0,-.25,-.1);
 AV.copos=[];[[.6,-.5],[.9,-.2],[1.1,-.55]].forEach(([x,z])=>AV.copos.push(cyl(.07,.055,.24,std({color:'#cfe6f5',transparent:true,opacity:.65,roughness:.05,metalness:.1}),x,1.12,z,gp,14)));
 /* bicicleta */
 const bici=new T.Group(),bq=std({color:'#C8302C',metalness:.4,roughness:.4});[-.55,.55].forEach(x=>{const r=new T.Mesh(new T.TorusGeometry(.38,.04,8,28),pretoM);r.position.set(x,.42,0);bici.add(r);const ra=new T.Mesh(new T.TorusGeometry(.36,.01,4,12),metalM);ra.position.copy(r.position);bici.add(ra)});
 [[v3(-.55,.42,0),v3(0,.42,0)],[v3(0,.42,0),v3(.4,.95,0)],[v3(-.55,.42,0),v3(-.15,.95,0)],[v3(-.15,.95,0),v3(.4,.95,0)],[v3(0,.42,0),v3(-.15,.95,0)],[v3(.4,.95,0),v3(.55,.42,0)],[v3(.4,.95,0),v3(.38,1.15,0)],[v3(-.15,.95,0),v3(-.18,1.1,0)]].forEach(([a,b])=>beam(a,b,.03,bq,bici));
 box(.4,.04,.04,pretoM,.38,1.16,0,bici);box(.22,.05,.1,pretoM,-.18,1.12,0,bici);
 bici.position.set(-3.2,0,.6);bici.rotation.y=.5;gp.add(bici);AV.bici=bici;
 /* televisão de tubo */
 const tvT=cvs(256,192,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,10,w/2,h/2,w*.6);gr.addColorStop(0,'#9fd0ff');gr.addColorStop(1,'#2a3a6a');g.fillStyle=gr;g.fillRect(0,0,w,h);for(let y=0;y<h;y+=4){g.fillStyle='rgba(0,0,0,.18)';g.fillRect(0,y,w,2)}});
 const tv=new T.Group();box(1.0,.8,.8,std({color:'#6b4a2e',roughness:.6}),0,.4,0,tv);const tela=new T.Mesh(new T.PlaneGeometry(.72,.54),std({map:tvT,emissive:'#fff',emissiveMap:tvT,emissiveIntensity:.6,roughness:.2}));tela.position.set(-.06,.42,.41);tv.add(tela);
 [-1,1].forEach(s=>beam(v3(s*.1,.8,0),v3(s*.35,1.25,0),.012,metalM,tv));[.36,.36].forEach((x,i)=>cyl(.04,.04,.03,pretoM,x,.6-i*.2,.41,tv,10).rotation.x=PI/2);
 tv.position.set(3.1,0,.5);tv.rotation.y=-.45;gp.add(tv);AV.tv=tv;
 /* carrinho de supermercado de arame */
 const car=new T.Group(),ar=std({color:'#cfd5db',metalness:.8,roughness:.3});
 const cesto=new T.Mesh(new T.BoxGeometry(.9,.55,.6,6,4,4),std({color:'#cfd5db',metalness:.8,roughness:.3,wireframe:true}));cesto.position.y=.85;car.add(cesto);
 [[-.4,-.25],[.4,-.25],[-.4,.25],[.4,.25]].forEach(([x,z])=>{beam(v3(x,.55,z),v3(x*.9,.1,z),.02,ar,car);cyl(.07,.07,.05,pretoM,x*.9,.07,z,car,12).rotation.x=PI/2});beam(v3(.45,1.12,-.3),v3(.45,1.12,.3),.025,std({color:'#C8302C'}),car);
 car.position.set(-1.6,0,1.4);car.rotation.y=-.6;gp.add(car);AV.carrinho=car;
 /* caixão de madeira escura */
 const sh=new T.Shape();sh.moveTo(-.3,-1);sh.lineTo(.3,-1);sh.lineTo(.42,.45);sh.lineTo(.28,1);sh.lineTo(-.28,1);sh.lineTo(-.42,.45);sh.closePath();
 const cx=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.45,bevelEnabled:true,bevelSize:.02,bevelThickness:.02}),std({map:rep(TXA.madeira,1,1),roughness:.6}));cx.rotation.x=-PI/2;cx.castShadow=cx.receiveShadow=true;
 const caixao=new T.Group();caixao.add(cx);const cruz=box(.06,.02,.4,ouro,0,.48,-.1,caixao);box(.24,.02,.06,ouro,0,.48,-.2,caixao);caixao.position.set(1.7,0,1.5);caixao.rotation.y=.4;gp.add(caixao);AV.caixao=caixao;
 /* placas de contagem */
 AV.contas={};[['c18','18 BICICLETAS'],['c7','7 TELEVISÕES'],['carr','CARRINHOS'],['cx','1 CAIXÃO']].forEach(([k,t])=>{const p=textPlane(t,3.4,.8,{bg:'#f3ead6',fg:'#231819',border:'#C8302C',cast:true,W:1024,fs:Math.min(150,1300/t.length)});p.position.set(...{c18:[-2.4,2.9,-1.6],c7:[2.4,2.8,-1.6],carr:[-.2,2.9,-1.6],cx:[1.4,2.9,-1.6]}[k]);p.rotation.y={c18:.2,c7:-.2,carr:0,cx:0}[k];p.scale.setScalar(.5);p.visible=false;gp.add(p);AV.contas[k]=p});
 /* holofotes com feixes cruzados */
 const sp1=new T.SpotLight('#FFE2B0',3.2,30,PI/9,.4,1);sp1.position.set(-5,9,6);sp1.target.position.set(0,0,-.3);sp1.castShadow=true;sp1.shadow.mapSize.set(2048,2048);sp1.shadow.bias=-.0015;gp.add(sp1,sp1.target);
 const sp2=new T.SpotLight('#FFD0A0',2.0,30,PI/8,.5,1);sp2.position.set(5,9,6);sp2.target.position.set(0,0,0);gp.add(sp2,sp2.target);
 AV.sp1=sp1;feixe(gp,v3(-5,9,6),v3(0,0,-.3),.2,2.2,'#FFE2B0',.09);feixe(gp,v3(5,9,6),v3(0,0,0),.2,2.0,'#FFD0A0',.06);
 /* plateia: fileiras de poltronas vermelhas (z > 3), cabeças vêm dos cartões do elenco */
 for(let r=0;r<4;r++)for(let i=0;i<12;i++){const x=-6.6+i*1.2,z=4.2+r*1.4,y=r*.25;box(.9,.5,.5,std({color:'#7a1a22',roughness:.8}),x,y+.25,z,gp);box(.9,.8,.12,std({color:'#7a1a22',roughness:.8}),x,y+.65,z+.28,gp)}
 const hemi=new T.HemisphereLight('#f0d8c8','#2a1410',.55);gp.add(hemi);
 return{nome:'Palco do espetáculo',bg:'#120a0c',hemi,upd:(t)=>{AV.bulbos.forEach((b,i)=>b.material.emissiveIntensity=((Math.floor(t*4)+i)%3===0)?.6:2.2)}}});

/* ---------- CEN-56: consultório com raio-X ---------- */
mkEnv('consultorio',gp=>{
 const ch=plane(10,10,std({map:rep(TXA.xadrez,2,2),roughness:.5}),gp);ch.rotation.x=-PI/2;
 const azM=bump(std({map:rep(TXA.azulejo,3,1.5),roughness:.4}),.02);
 const fundo=plane(10,4.2,azM,gp);fundo.position.set(0,2.1,-3);[-1,1].forEach(s=>{const p=plane(8,4.2,azM,gp);p.position.set(s*4,2.1,1);p.rotation.y=-s*PI/2});
 box(10,.3,.1,std({color:'#e9f2f0'}),0,1.2,-2.94,gp);
 /* negatoscópio com o raio-X do estômago (paredes grossas em destaque) */
 AV.rxT=cvs(512,640,(g,w,h)=>{g.fillStyle='#0f1620';g.fillRect(0,0,w,h);g.strokeStyle='rgba(220,235,255,.85)';g.lineCap='round';
  g.lineWidth=10;for(let i=0;i<6;i++){g.beginPath();g.ellipse(w/2,120+i*34,170-i*6,16,0,PI,2*PI);g.stroke()}
  g.lineWidth=10;g.beginPath();g.moveTo(w/2,40);g.lineTo(w/2,600);g.stroke();
  g.fillStyle='rgba(200,225,255,.35)';g.strokeStyle='rgba(235,245,255,.95)';g.lineWidth=34;g.beginPath();g.moveTo(230,190);g.bezierCurveTo(150,240,150,420,260,450);g.bezierCurveTo(360,480,400,380,350,330);g.bezierCurveTo(320,300,300,260,300,200);g.stroke();g.fill();
  g.fillStyle='#9aa3ad';[[240,330],[280,380],[300,300],[250,410]].forEach(([x,y])=>{g.fillRect(x-14,y-8,28,16)});
  g.fillStyle='#FFD25A';g.font='900 34px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('PAREDE GROSSA',w/2,560)});
 const caixaL=box(1.7,2.0,.12,std({color:'#e9e9ea',roughness:.4}),-1.6,2.3,-2.92,gp);
 const rx=new T.Mesh(new T.PlaneGeometry(1.5,1.8),std({map:AV.rxT,emissive:'#fff',emissiveMap:AV.rxT,emissiveIntensity:.9,roughness:.3}));rx.position.set(-1.6,2.3,-2.85);gp.add(rx);
 const rl=new T.PointLight('#cfe4ff',.9,6,2);rl.position.set(-1.6,2.3,-2.2);gp.add(rl);
 /* mesa, cadeira, maca, armário com frascos */
 const md=std({color:'#d9d2c4',roughness:.5});box(1.8,.08,.9,md,1.6,.92,-1.9,gp);[[.8,-2.3],[2.4,-2.3],[.8,-1.5],[2.4,-1.5]].forEach(([x,z])=>box(.06,.92,.06,metalM,x,.46,z,gp));
 box(.5,.04,.36,std({color:'#F4EFE2'}),1.3,.97,-1.8,gp);cyl(.05,.05,.3,std({color:'#2F5E9E'}),2.0,1.1,-2.0,gp,10);
 box(2.2,.5,.8,std({color:'#7FB2C9',roughness:.6}),-3.6,.75,-1.6,gp);box(2.2,.06,.8,std({color:'#f4f2ec'}),-3.6,1.03,-1.6,gp);[[-4.6,-1.9],[-2.6,-1.9],[-4.6,-1.3],[-2.6,-1.3]].forEach(([x,z])=>box(.06,.5,.06,metalM,x,.25,z,gp));
 box(1.2,2.2,.5,std({color:'#e9e9ea',roughness:.4}),3.6,1.1,-2.7,gp);box(1.1,1.0,.02,std({color:'#9fd0e8',transparent:true,opacity:.4,roughness:.05}),3.6,1.7,-2.44,gp);
 for(let i=0;i<6;i++)cyl(.06,.06,.2,std({color:['#C8302C','#E5B714','#3E7A6E'][i%3]}),3.2+(i%3)*.4,1.6+Math.floor(i/3)*.4,-2.6,gp,10);
 /* placas de aviso (efeitos) */
 AV.perigo=textPlane('PERIGO!\nMETAL',2.0,1.3,{bg:'#C8302C',fg:'#FFFFFF',border:'#231819',cast:true,W:1024,fs:190});AV.perigo.position.set(.55,2.8,-2.6);AV.perigo.scale.setScalar(.82);AV.perigo.visible=false;gp.add(AV.perigo);
 AV.naoTente=textPlane('NÃO TENTE\nISSO!',2.2,1.3,{bg:'#E5B714',fg:'#231819',border:'#231819',cast:true,W:1024,fs:150});AV.naoTente.position.set(.55,2.9,-2.55);AV.naoTente.scale.setScalar(.8);AV.naoTente.visible=false;gp.add(AV.naoTente);
 /* luminária de teto com feixe */
 box(1.4,.06,.4,emis('#F4FBFF',2.0),0,4.15,-.8,gp);const pl=new T.SpotLight('#F4FBFF',2.2,10,PI/3,.5,1);pl.position.set(0,4.1,-.8);pl.target.position.set(0,0,-.8);pl.castShadow=true;pl.shadow.mapSize.set(2048,2048);gp.add(pl,pl.target);
 feixe(gp,v3(0,4.1,-.8),v3(0,0,-.8),.3,1.8,'#F4FBFF',.06);
 const hemi=new T.HemisphereLight('#f0faff','#5a6a70',.85);gp.add(hemi);
 return{nome:'Consultório com raio-X',bg:'#1a2226',hemi}});

/* ---------- CEN-57: dentro do estômago (explicação visual estilizada) ---------- */
mkEnv('estomago',gp=>{
 const eM=bump(std({map:rep(TXA.estomago,4,2),roughness:.55,side:T.BackSide}),.12);
 const tubo=new T.Mesh(new T.CylinderGeometry(5,5,40,48,8,true),eM);tubo.rotation.x=PI/2;tubo.position.set(0,4,-12);tubo.receiveShadow=true;gp.add(tubo);
 const pv=tubo.geometry.attributes.position;for(let i=0;i<pv.count;i++){const y=pv.getY(i),x=pv.getX(i),z=pv.getZ(i),k=1+.08*Math.sin(y*.5+Math.atan2(z,x)*5);pv.setX(i,x*k);pv.setZ(i,z*k)}tubo.geometry.computeVertexNormals();
 /* corte da parede em primeiro plano: anel que mostra a espessura (engrossa no efeito) */
 const anelM=std({color:'#F6B3A0',roughness:.6,side:T.DoubleSide});
 AV.anel=new T.Mesh(new T.RingGeometry(4.4,5.2,64,1),anelM);AV.anel.position.set(0,4,6);gp.add(AV.anel);
 AV.borda=new T.Mesh(new T.TorusGeometry(4.4,.08,8,64),std({color:'#FFD25A',emissive:'#FFD25A',emissiveIntensity:.6}));AV.borda.position.set(0,4,6.02);gp.add(AV.borda);
 AV.rotulo=textPlane('PAREDE GROSSA',3.2,.8,{bg:'#FFD25A',fg:'#231819',border:'#231819',cast:false,W:1024,fs:96});AV.rotulo.position.set(0,4,8);AV.rotulo.scale.setScalar(.85);AV.rotulo.visible=false;gp.add(AV.rotulo);
 AV.anelR=4.4;AV.setAnel=r=>{if(Math.abs(r-AV.anelR)<.005)return;AV.anelR=r;AV.anel.geometry.dispose();AV.anel.geometry=new T.RingGeometry(r,5.2,64,1);AV.borda.scale.setScalar(r/4.4)};
 /* dobras no chão (onde a médica fica) */
 const chao=new T.Mesh(new T.PlaneGeometry(9,40,30,60),bump(std({map:rep(TXA.estomago,3,8),roughness:.55}),.1));chao.rotation.x=-PI/2;chao.position.set(0,0,-12);const cp=chao.geometry.attributes.position;for(let i=0;i<cp.count;i++){const x=cp.getX(i);cp.setZ(i,Math.sin(cp.getY(i)*1.3)*.12+x*x*.06)}chao.geometry.computeVertexNormals();chao.receiveShadow=true;gp.add(chao);
 /* lago de suco no fundo (brilho amarelo-esverdeado, sem nojo) */
 const lago=new T.Mesh(new T.CircleGeometry(3.4,32),std({color:'#E8C860',roughness:.1,metalness:.2,emissive:'#7a6010',emissiveIntensity:.3}));lago.rotation.x=-PI/2;lago.position.set(0,.15,-14);gp.add(lago);
 /* pedacinhos de metal, gotas de água e de óleo que caem (efeito) */
 AV.cai=[];const mats=[brancoM,vermM,metalM];for(let i=0;i<18;i++){const m=box(.45+sr()*.35,.08,.35+sr()*.25,mats[i%3],0,0,0,gp);m.visible=false;AV.cai.push({m,x:(sr()-.5)*3,z:-3-sr()*4,y0:8+sr()*3,d:sr()*.8,r:sr()*6})}
 for(let i=0;i<22;i++){const m=new T.Mesh(new T.SphereGeometry(.09+sr()*.06,10,8),std({color:i%4?'#7FC4EC':'#E5B714',roughness:.05,metalness:.1,transparent:true,opacity:.85}));m.scale.y=1.4;m.visible=false;gp.add(m);AV.cai.push({m,x:(sr()-.5)*3,z:-3-sr()*4,y0:8+sr()*3,d:sr()*1,r:0,gota:true})}
 /* luz de cima (a "garganta") e brilho quente */
 const g1=glowSpr('#FFE6C8',6,.35);g1.position.set(0,9,-4);gp.add(g1);
 const sl=new T.SpotLight('#FFE2D0',1.8,30,PI/4,.6,1);sl.position.set(0,9,-1);sl.target.position.set(0,0,-4);sl.castShadow=true;sl.shadow.mapSize.set(2048,2048);gp.add(sl,sl.target);
 feixe(gp,v3(0,9,-3),v3(0,0,-4),.6,2.6,'#FFE6C8',.08);
 const pl=new T.PointLight('#FF9A80',1.2,20,2);pl.position.set(0,3,-10);gp.add(pl);
 const hemi=new T.HemisphereLight('#ffd0c0','#80302a',.75);gp.add(hemi);
 return{nome:'Dentro do estômago',bg:'#3a1414',hemi,upd:(t)=>{tubo.scale.set(1+Math.sin(t*1.4)*.012,1,1+Math.sin(t*1.4)*.012)}}});

/* ---------- efeitos ---------- */
const pop=(m,t,t0=.2,d=.45)=>{m.visible=true;m.scale.setScalar((m.userData.s0||(m.userData.s0=m.scale.x>.01?m.scale.x:1))*Math.max(.001,CV.V11.f(cl01((t-t0)/d))))};
const objsPalco=()=>[AV.bici,AV.tv,AV.carrinho,AV.caixao];
Object.assign(FX,{
 /* palco: o que já está na mesa em cada plano (pedido pela lista) */
 palco0:{s(){objsPalco().forEach(o=>o.visible=false);Object.values(AV.contas).forEach(p=>p.visible=false)}},
 letreiro:{s(){AV.letreiro.scale.setScalar(.001)},u(t){AV.letreiro.scale.setScalar(Math.max(.001,CV.V11.f(cl01((t-.15)/.5))))},e(){AV.letreiro.scale.setScalar(1)}},
 bici:{s(){objsPalco().forEach(o=>o.visible=false);AV.contas.c18.visible=false},u(t){pop(AV.bici,t,.35,.4);pop(AV.contas.c18,t,.85,.4)},e(){AV.contas.c18.visible=false}},
 tv:{s(){objsPalco().forEach(o=>o.visible=false);AV.bici.visible=true},u(t){pop(AV.tv,t,.15,.4);pop(AV.contas.c7,t,.3,.4)},e(){AV.contas.c7.visible=false}},
 carrinho:{s(){AV.bici.visible=AV.tv.visible=true;AV.caixao.visible=false},u(t){pop(AV.carrinho,t,.15,.4);pop(AV.contas.carr,t,.3,.4)},e(){AV.contas.carr.visible=false}},
 caixao:{s(){AV.bici.visible=AV.tv.visible=AV.carrinho.visible=true;AV.caixao.visible=false},u(t){const k=cl01((t-.55)/.18);AV.caixao.visible=t>.55;AV.caixao.position.y=3.5*(1-CV.V08.f(k))+(t>.73?.18*CV.V09.f(cl01((t-.73)/.3)):0);if(k>=1&&!tremor)tremor=[t,.35];pop(AV.contas.cx,t,.95,.4)},e(){AV.contas.cx.visible=false}},
 /* consultório */
 perigo:{s(){AV.naoTente.visible=false},u(t){pop(AV.perigo,t,.15,.45);if(t>.25&&!tremor)tremor=[.25,.25]},e(){AV.perigo.visible=false}},
 naoTente:{s(){AV.perigo.visible=false},u(t){pop(AV.naoTente,t,.5,.45)},e(){AV.naoTente.visible=false}},
 /* estômago */
 fino:{s(){AV.setAnel(4.4)}},
 engrossa:{s(){AV.setAnel(4.4);AV.rotulo.visible=false},u(t){AV.setAnel(lp(4.4,2.9,CV.V04.f(cl01((t-.35)/.9))));pop(AV.rotulo,t,1.1,.45)},e(){AV.rotulo.visible=false}},
 grosso:{s(){AV.setAnel(2.9)}},
 cai:{s(){AV.setAnel(2.9)},u(t){AV.cai.forEach(c=>{const k=cl01((t-c.d)/.7),y=lp(c.y0,c.gota?.2:.12,CV.V08.f(k));c.m.visible=t>c.d&&!(c.gota&&k>=1);c.m.position.set(c.x,y+(k>=1&&!c.gota?.15*CV.V09.f(cl01((t-c.d-.7)/.3)):0),c.z);c.m.rotation.set(c.r*k,c.r*.5*k,0)})},e(){AV.cai.forEach(c=>c.m.visible=false)}},
 /* hangar: o avião some peça por peça (restam: 0 = inteiro … 8 = nada) */
 av0:{s(){AV.pratoF.visible=false;AV.aviao.visible=true;AV.aviao.userData.resta(0);AV.sobras.forEach(m=>m.visible=false);AV.peso.visible=false;AV.anos.visible=false}},
 av3:{s(){AV.pratoF.visible=false;AV.peso.visible=false;AV.aviao.visible=true;AV.aviao.userData.resta(0);AV.sobras.forEach((m,i)=>m.visible=i<5)},u(t){AV.aviao.userData.resta(t<.5?0:t<1?1:2)}},
 av6:{s(){AV.pratoF.visible=false;AV.peso.visible=false;AV.aviao.visible=true;AV.aviao.userData.resta(3);AV.sobras.forEach(m=>m.visible=true)},u(t){AV.aviao.userData.resta(t<.4?3:t<.8?5:7);pop(AV.anos,t,.3,.45)},e(){AV.anos.visible=false}},
 av8:{s(){AV.pratoF.visible=false;AV.peso.visible=false;AV.aviao.visible=true;AV.aviao.userData.resta(7);AV.sobras.forEach(m=>m.visible=false)}},
 banana:{s(){AV.peso.visible=false;AV.anos.visible=false;AV.aviao.userData.resta(8);AV.pratoF.visible=true;AV.pratoF.position.set(0,1.035,-1.4)}},
 empurra:{s(){AV.aviao.userData.resta(8);AV.pratoF.visible=true},u(t){AV.pratoF.position.x=lp(0,.9,CV.V05.f(cl01((t-.35)/.5)))}},
 peso:{s(){AV.aviao.userData.resta(8);AV.peso.visible=true},u(t){const k=cl01((t-.45)/.22);AV.peso.position.y=6*(1-CV.V08.f(k))+(t>.67?.25*CV.V09.f(cl01((t-.67)/.35)):0);if(k>=1&&!tremor)tremor=[t,.45]},e(){AV.peso.visible=false}}
});
window.__AV=AV;
}
