/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Por que a gente se arrepia? (roteiro 47; biblioteca: CEN-75 quarto, CEN-153 rua de inverno, CEN-152 pele em corte) =================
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
/* ================= Cenários do roteiro 47 "Por que a gente se arrepia?": CEN-75 quarto de manhã, CEN-153 rua de inverno, CEN-152 pele em corte ================= */
TXC.azCreme=cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=sr()*12;g.fillStyle=`rgb(${242-v},${222-v},${176-v})`;g.fillRect(x*s,y*s,s,s);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x*s+5,y*s+5,s*.4,5)}g.fillStyle='#d9c08e';for(let i=0;i<=8;i++){g.fillRect(i*s-2,0,4,h);g.fillRect(0,i*s-2,w,4)}});
TXC.janelas=cvs(256,512,(g,w,h)=>{g.fillStyle='#0c0f20';g.fillRect(0,0,w,h);for(let y=10;y<h;y+=34)for(let x=12;x<w;x+=40){g.fillStyle=sr()<.45?(sr()<.5?'#FFD27A':'#FFE9B0'):'#1a2038';g.fillRect(x,y,24,20)}});
TXC.janelasD=cvs(256,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);for(let y=10;y<h;y+=34)for(let x=12;x<w;x+=40){g.fillStyle=sr()<.45?'#ffffff':'#000';g.fillRect(x,y,24,20)}});
TXC.edredom=cvs(512,512,(g,w,h)=>{g.fillStyle='#2F4FB0';g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=6;for(let y=40;y<h;y+=90){g.beginPath();g.moveTo(0,y);for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x/40)*10);g.stroke()}});
TXC.livros=cvs(512,256,(g,w,h)=>{g.fillStyle='#5a3a22';g.fillRect(0,0,w,h);let x=6;const cs=['#E0303A','#2F8FD0','#F2C230','#3EAA6E','#E86AA8','#8A5AC8','#FF8A3A','#1E6E78','#F2F0EA'];while(x<w-10){const bw=14+sr()*18,bh=h*.6+sr()*h*.32;g.fillStyle=cs[Math.floor(sr()*cs.length)];g.fillRect(x,h-8-bh,bw,bh);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x+3,h-bh+10,bw-6,4);x+=bw+2}});
/* prédios 3D lá fora: janelas acesas (noite) ou fachada clara (dia) */
const predios=(gp,z0,noite)=>{for(let i=0;i<14;i++){const w=1.6+sr()*1.6,h=4+sr()*9,d=2+sr()*2,x=-14+i*2.2+sr()*.6,z=z0-sr()*8;
  const m=noite?std({color:'#151a33',map:rep(TXC.janelas,Math.round(w),Math.round(h/3)),emissive:'#ffffff',emissiveMap:rep(TXC.janelasD,Math.round(w),Math.round(h/3)),emissiveIntensity:.9,roughness:.8})
   :std({color:['#E8C9A0','#F2DCC0','#C9D8E8','#E8A88A'][i%4],map:rep(TXC.janelas,Math.round(w),Math.round(h/3)),roughness:.85});
  box(w,h,d,m,x,h/2-1,z,gp)}};

/* ---------- CEN-75: quarto (noite e manhã) ---------- */
const quarto=noite=>gp=>{
 const W=7,H=3.3,pM=std({color:noite?'#8C7BC0':'#B9A8E0',roughness:.9});sala3(gp,W,7,H,pM);paredeJanela(gp,W,H,-3,pM,-1.2,1.2,1.3,2.9);
 /* cortinas roxas com pregas */
 [-1.65,1.65].forEach(x=>{for(let k=0;k<4;k++){const c=cyl(.11,.11,2.2,std({color:'#7A2E8A',roughness:.95}),x-.24+k*.16,1.95,-2.88,gp,10)}});cyl(.03,.03,3.6,std({color:'#caa65a',metalness:.7,roughness:.3}),0,3.08,-2.86,gp,8).rotation.z=PI/2;
 predios(gp,-12,noite);
 if(noite){const lua=glowSpr('#FFF1C8',4,.9);lua.position.set(2.5,6.2,-22);lua.material.fog=false;gp.add(lua);const ls=new T.Mesh(new T.SphereGeometry(.7,24,16),emis('#FFF4D6',1.6));ls.position.copy(lua.position);gp.add(ls);
  for(let i=0;i<40;i++){const e=glowSpr('#ffffff',.12+sr()*.1,.8);e.position.set(-14+sr()*28,6+sr()*8,-26);gp.add(e)}}
 else{const sol=glowSpr('#FFE9A0',6,1);sol.position.set(-3,7,-24);sol.material.fog=false;gp.add(sol)}
 /* cama: cabeceira de madeira, colchão, travesseiro, edredom azul que cobre as pernas */
 const mad=std({map:rep(TXC.madeira,1,1),color:'#a8704a',roughness:.5});box(2.5,1.25,.14,mad,0,.62,-2.86,gp);box(2.4,.34,2.7,mad,0,.17,-1.55,gp);box(2.3,.26,2.6,std({color:'#f4f1ea',roughness:.9}),0,.47,-1.55,gp);
 const tr=new T.Mesh(new T.SphereGeometry(.5,20,12),std({color:'#ffffff',roughness:.9}));tr.scale.set(1.6,.32,.6);tr.position.set(0,.72,-2.5);tr.castShadow=tr.receiveShadow=true;gp.add(tr);
 const edM=std({map:rep(TXC.edredom,2,2),roughness:.95});const ed=box(2.5,.42,1.75,edM,0,.6,-.95,gp);const ed2=box(2.5,.2,.3,edM,0,.86,-.15,gp);ed2.rotation.x=.4;
 CT.cobre=box(2.4,.5,.9,edM,0,.86,-2.0,gp);CT.cobre.visible=false;   /* edredom puxado até o queixo (dormindo) */
 /* criado-mudo com relógio digital vermelho e abajur */
 box(.7,.7,.55,mad,-1.75,.35,-2.4,gp);box(.6,.04,.02,std({color:'#5a3a22'}),-1.75,.5,-2.12,gp);
 const rc=cvs(256,128,(g,w,h)=>{});CT.relC=rc;const rel=new T.Group();box(.62,.3,.2,std({color:'#141416',roughness:.4}),0,0,0,rel);
 const tela=new T.Mesh(new T.PlaneGeometry(.54,.22),new T.MeshBasicMaterial({map:rc,toneMapped:false}));tela.position.z=.101;rel.add(tela);rel.position.set(-1.72,.86,-2.3);rel.rotation.y=.35;gp.add(rel);CT.rel=rel;
 const rg=glowSpr('#FF3A2A',.9,.5);rg.position.set(-1.68,.86,-2.15);gp.add(rg);
 cyl(.04,.04,.4,std({color:'#caa65a',metalness:.6}),-1.95,.9,-2.55,gp,8);cyl(.24,.16,.28,std({color:'#F2E6C8',emissive:'#FFC870',emissiveIntensity:noite?.9:.15}),-1.95,1.2,-2.55,gp,16);
 if(noite){const ab=new T.PointLight('#FFB060',.9,3.5,2);ab.position.set(-1.95,1.25,-2.4);gp.add(ab)}
 /* tapete, pôster, estante com livros, planta, tênis */
 const tap=plane(2.6,1.6,std({map:TXC.tapete,roughness:1,color:'#d8c0ff'}),gp);tap.rotation.x=-PI/2;tap.position.set(.3,.01,.6);
 const po=plane(1.0,1.4,std({color:'#2FB8A8',roughness:.8}),gp);po.position.set(-3.48,2.0,-1.2);po.rotation.y=PI/2;const po2=plane(.7,.7,std({color:'#F2C230'}),gp);po2.position.set(-3.47,2.1,-1.2);po2.rotation.y=PI/2;
 const est=plane(1.8,.9,std({map:TXC.livros,roughness:.8}),gp);est.position.set(3.47,1.7,-1.2);est.rotation.y=-PI/2;box(.3,.05,1.9,mad,3.35,1.25,-1.2,gp);box(.3,.05,1.9,mad,3.35,2.17,-1.2,gp);
 cyl(.22,.18,.4,std({color:'#E86A5A'}),2.6,.2,-2.6,gp,14);for(let i=0;i<7;i++){const f=new T.Mesh(new T.SphereGeometry(.22,10,8),std({color:'#3E8A3E',roughness:.9}));f.scale.set(.5,1.5,.5);f.position.set(2.6+(sr()-.5)*.35,.7+sr()*.35,-2.6+(sr()-.5)*.35);f.rotation.z=(sr()-.5)*.9;f.castShadow=true;gp.add(f)}
 /* celular carregando no criado-mudo (FX longe) */
 CT.celMesa=box(.16,.02,.3,std({color:'#2b2b2e',emissive:'#4af',emissiveIntensity:.2}),-1.55,.71,-2.5,gp);CT.celMesa.visible=false;
 /* brilho azul do celular no rosto (FX brilhoCel) */
 const cl=new T.PointLight('#8fd0ff',0,2.2,2);cl.position.set(0,1.55,-1.0);gp.add(cl);CT.celLuz=cl;
 /* Z do sono (FX zzz) */
 const hemi=new T.HemisphereLight(noite?'#5a6ac8':'#eaf2ff',noite?'#2a1a3a':'#a08a7a',noite?.55:.9);gp.add(hemi);
 const lu=noite?dirL(gp,'#9ab0ff',.9,v3(3,8,-12),v3(0,0,-1),8,2048):dirL(gp,'#ffe6b8',2.0,v3(-4,9,-14),v3(0,0,-1),8,2048);
 if(!noite)feixe(gp,v3(0,2.6,-3),v3(.6,0,-.6),1.0,1.6,'#FFE2B0',.12);
 return{nome:noite?'Quarto à noite':'Quarto de manhã',bg:noite?'#0a0d22':'#9fd4ff',janela:true,hemi,sol:lu,expo:noite?.95:.78,realce:{dofB:.3,refl:.05}}};
mkEnv('quartoDia',quarto(false));

/* notas musicais desenhadas (símbolo, não letra) */
const notaTex=cvs(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#ffffff';g.strokeStyle='#231819';g.lineWidth=8;g.beginPath();g.ellipse(44,96,24,17,-.4,0,7);g.fill();g.stroke();g.beginPath();g.rect(62,20,10,78);g.fill();g.stroke();g.beginPath();g.moveTo(66,20);g.quadraticCurveTo(110,30,100,66);g.quadraticCurveTo(96,44,70,44);g.closePath();g.fill();g.stroke()});
const notas=(gp,n)=>{const L=[];for(let i=0;i<n;i++){const m=new T.Sprite(new T.SpriteMaterial({map:notaTex,transparent:true,depthWrite:false}));m.scale.setScalar(.22);m.visible=false;gp.add(m);L.push({m,d:sr()})}return L};
CT.notasQ=notas(ENVS.quartoDia.gp,10);

/* ---------- CEN-153: rua de inverno (céu cinza, árvores peladas, folhas secas, vento) ---------- */
mkEnv('ruaInv',gp=>{
 const rua=plane(40,200,bump(std({map:rep(TXC.asfalto,8,40),roughness:.6,color:'#9aa0aa'}),.02),gp);rua.rotation.x=-PI/2;rua.position.set(-6,0,-60);
 const cal=plane(5,200,bump(std({map:rep(TXC.calcada,2,80),roughness:.7,color:'#c8c8cc'}),.02),gp);cal.rotation.x=-PI/2;cal.position.set(.5,.12,-60);box(.2,.14,200,std({color:'#a8a8ac',roughness:.8}),-2.05,.07,-60,gp);
 const cores=['#C8A878','#B86A5A','#7A9AB8','#9AA878','#C89A6A','#9A8AB8'];
 for(let i=0;i<12;i++){const c=new T.Group(),w=4+sr()*1.5,h=3.2+sr()*1.6,z=4-i*5.6;box(w,h,4,std({color:cores[i%6],roughness:.85}),0,h/2,0,c);
  const tel=new T.Mesh(new T.ConeGeometry(w*.75,1.4,4),std({color:'#7A4A3A',roughness:.8}));tel.rotation.y=PI/4;tel.scale.z=.7;tel.position.y=h+.7;c.add(tel);
  box(.9,1.8,.06,std({color:'#5a3a22',roughness:.6}),-w*.25,.9,-2.02,c);
  const jm=std({color:'#FFD27A',emissive:'#FFB050',emissiveIntensity:.9,roughness:.3});box(1.0,.8,.06,jm,w*.2,1.7,-2.02,c);if(h>3.8)box(1.0,.8,.06,jm,w*.2,h-.8,-2.02,c);
  const cm=box(.4,1.0,.4,std({color:'#6a4a3a'}),w*.3,h+1.0,.6,c);
  c.rotation.y=PI;c.position.set(5.6+w/2,0,z);gp.add(sombra(c));box(.2,1.0,5.4,std({color:'#d8d2c4',roughness:.9}),3.1,.5,z,gp)}
 /* árvores peladas: tronco e galhos finos */
 const galM=std({color:'#4a3a2e',roughness:.9});
 const arvP=(x,z,s)=>{cyl(.1*s,.18*s,3*s,galM,x,1.5*s,z,gp,8);for(let k=0;k<7;k++){const a=k*2.3,h=(1.8+k*.22)*s,l=(1.0+sr()*.6)*s;const b=cyl(.02*s,.05*s,l,galM,x+Math.cos(a)*l*.35,h+l*.3,z+Math.sin(a)*l*.35,gp,5);b.rotation.set(Math.sin(a)*.8,0,-Math.cos(a)*.8);
  for(let j=0;j<2;j++){const l2=l*.5;const b2=cyl(.01*s,.02*s,l2,galM,x+Math.cos(a)*l*.7,h+l*.62+j*.1,z+Math.sin(a)*l*.7,gp,4);b2.rotation.set(Math.sin(a+j)*1.1,0,-Math.cos(a-j)*1.1)}}};
 [[1.8,-3,1],[1.9,-13,1.1],[1.8,-24,1],[1.9,-36,1.2],[-14,-20,1.4],[-14,-6,1.2],[-9,-30,1.3]].forEach(a=>arvP(...a));
 /* folhas secas no chão e no ar */
 const folM=['#C8702C','#E0A030','#A0502A','#D88A3A'].map(c=>new T.MeshStandardMaterial({color:c,roughness:.8,side:T.DoubleSide}));
 for(let i=0;i<160;i++){const f=new T.Mesh(new T.CircleGeometry(.07+sr()*.05,5),folM[i%4]);f.rotation.set(-PI/2,0,sr()*6);f.position.set(-2+sr()*5,.13,3-sr()*30);f.receiveShadow=true;gp.add(f)}
 CT.folhasAr=[];for(let i=0;i<40;i++){const f=new T.Mesh(new T.CircleGeometry(.07,5),folM[i%4]);f.castShadow=true;gp.add(f);CT.folhasAr.push({m:f,d:sr(),y:.3+sr()*2.2,z:1.5-sr()*6})}
 cyl(.07,.09,5,std({color:'#3a3d44',metalness:.6,roughness:.4}),-1.6,2.5,-7,gp,8);box(.8,.12,.3,std({color:'#3a3d44',metalness:.6}),-1.3,5,-7,gp);const lg=glowSpr('#FFD27A',1.4,.8);lg.position.set(-1.1,4.9,-7);gp.add(lg);
 const car=new T.Group();box(3.8,.9,1.7,std({color:'#8A3A3A',roughness:.25,metalness:.4}),0,.65,0,car);box(2.2,.7,1.5,std({color:'#26314d',roughness:.05,metalness:.7}),-.2,1.4,0,car);[[-1.2,.85],[1.2,.85],[-1.2,-.85],[1.2,-.85]].forEach(([x,z])=>{const r=cyl(.34,.34,.24,std({color:'#1b1b1e'}),x,.34,z,car,16);r.rotation.x=PI/2});car.rotation.y=PI/2;car.position.set(-3.4,0,-11);gp.add(sombra(car));
 /* bafo de frio */
 CT.bafo=glowSpr('#ffffff',.35,0);gp.add(CT.bafo);
 const hemi=new T.HemisphereLight('#c8d0e0','#6a6a70',.85);gp.add(hemi);const lu=dirL(gp,'#e8ecf4',1.1,v3(-10,20,8),v3(0,0,-4),20);
 return{nome:'Rua de inverno',ceu:'dia',fog:['#b8c0cc',10,70],hemi,sol:lu,expo:.8,realce:{refl:.12,dofB:.25}}});

/* ---------- CEN-152: pele em corte (explicação visual, cartunesca) ---------- */
TXC.pele=cvs(512,512,(g,w,h)=>{g.fillStyle='#F2C8A8';g.fillRect(0,0,w,h);for(let i=0;i<2500;i++){g.fillStyle=`rgba(${200+sr()*40},${130+sr()*30},${110+sr()*20},.18)`;g.beginPath();g.arc(sr()*w,sr()*h,1+sr()*3,0,7);g.fill()}
 g.strokeStyle='rgba(190,120,100,.25)';g.lineWidth=2;for(let i=0;i<60;i++){g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);g.lineTo(x+20+sr()*30,y+(sr()-.5)*20);g.stroke()}});
TXC.derme=cvs(256,256,(g,w,h)=>{g.fillStyle='#F09AA0';g.fillRect(0,0,w,h);for(let i=0;i<300;i++){g.fillStyle=`rgba(255,${150+sr()*60},${160+sr()*40},.35)`;g.beginPath();g.arc(sr()*w,sr()*h,3+sr()*6,0,7);g.fill()}});
TXC.gordura=cvs(256,256,(g,w,h)=>{g.fillStyle='#F6D87A';g.fillRect(0,0,w,h);g.strokeStyle='rgba(200,150,40,.5)';g.lineWidth=3;for(let y=0;y<h;y+=36)for(let x=(y/36%2)*18;x<w;x+=36){g.beginPath();g.arc(x,y,17,0,7);g.stroke()}});
mkEnv('pele',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(25,32,16),std({color:'#2a4a8a',side:T.BackSide}));gp.add(fundo);
 for(let i=0;i<70;i++){const s2=glowSpr(['#9fd0ff','#ffd0e0','#ffffff'][i%3],.15+sr()*.25,.5);s2.position.set((sr()-.5)*16,(sr()-.5)*12,-6-sr()*8);gp.add(s2)}
 /* bloco em camadas: epiderme (topo), derme rosa, gordura amarela */
 const W=6,D=3,z0=-1.6;
 const ep=box(W,.22,D,bump(std({map:rep(TXC.pele,3,2),roughness:.55}),.03),0,1.0,z0,gp);
 const de=box(W,.9,D,std({map:rep(TXC.derme,3,1),roughness:.6}),0,.45,z0,gp);
 const go=box(W,.5,D,std({map:rep(TXC.gordura,3,1),roughness:.7}),0,-.25,z0,gp);
 /* pelos: folículo (tubinho), pelo (palito), músculo rosado em diagonal */
 CT.pelos=[];const peloM=std({color:'#3A2416',roughness:.4}),folM=std({color:'#E07A88',roughness:.5}),musM=std({color:'#D8304A',roughness:.4,emissive:'#E8506A',emissiveIntensity:.0});
 for(let i=0;i<7;i++)for(let j=0;j<4;j++){const x=-2.4+i*.8+(j%2)*.3,z=j===0?z0+1.47:z0+1.1-j*.75;
  const fo=cyl(.07,.05,.7,folM,x,.75,z,gp,10);fo.rotation.z=.5;
  const piv=new T.Group();piv.position.set(x+.15,1.11,z);gp.add(piv);const pe=cyl(.012,.022,.8,peloM,0,.4,0,piv,6);
  const bump2=new T.Mesh(new T.SphereGeometry(.14,14,8,0,PI*2,0,PI/2),std({map:TXC.pele,roughness:.55}));bump2.position.set(x+.15,1.1,z);bump2.scale.y=.01;gp.add(bump2);
  let mu=null;if(j===0){mu=new T.Mesh(new T.CylinderGeometry(.07,.05,.36,10),musM);mu.position.set(x-.26,.93,z+.02);mu.rotation.z=-1.15;gp.add(mu)}
  CT.pelos.push({piv,bump:bump2,mu,i,j,d:sr()})}
 CT.musM=musM;
 CT.arQ=[];for(let i=0;i<30;i++){const s2=glowSpr('#FFA040',.32,0);gp.add(s2);CT.arQ.push({m:s2,x:-2.6+sr()*5.2,y:1.3+sr()*.8,z:z0+1.3-sr()*2.6,d:sr()})}
 CT.frio=[];for(let i=0;i<24;i++){const s2=glowSpr('#9fd8ff',.25,0);gp.add(s2);CT.frio.push({m:s2,x:-3+sr()*6,z:z0+1.4-sr()*2.8,d:sr()})}
 const hemi=new T.HemisphereLight('#fff0f4','#2a2a5a',.85);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.2,v3(3,6,5),v3(0,.8,-1.6),6,2048);
 return{nome:'Pele em corte',bg:'#2a4a8a',hemi,sol:lu,expo:.6,realce:{dofB:.22,refl:0,bloom:.45,lim:.8}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const pelosK=k=>CT.pelos.forEach(p=>{const kk=cl01(k*1.2-p.d*.2);p.piv.rotation.z=lp(-1.15,0,kk);p.bump.scale.y=lp(.01,.9,kk);if(p.mu){p.mu.scale.set(1,lp(1,.72,kk),1);CT.musM.emissiveIntensity=.5*kk}});
const reset=()=>{pelosK(0);CT.arQ.forEach(a=>a.m.material.opacity=0);CT.frio.forEach(a=>a.m.material.opacity=0);CT.notasQ.forEach(n=>n.m.visible=false);CT.folhasAr.forEach(f=>f.m.visible=false);CT.bafo.material.opacity=0};
const subir=(t,t0,d)=>CV.V04.f(cl01((t-t0)/d));
Object.assign(FX,{
 limpa:{s(){reset()}},
 deitado:{s(){reset()},u(t){pelosK(0)}},
 sobe:{s(){reset()},u(t){pelosK(subir(t,SH.t0s!=null?SH.t0s:.35,.7))}},
 empe:{s(){reset()},u(t){pelosK(1)}},
 puxa:{s(){reset()},u(t){pelosK(subir(t,.3,.9))}},
 frio:{u(t){CT.frio.forEach(a=>{const k=(t*.35+a.d)%1;a.m.position.set(a.x+Math.sin(t+a.d*9)*.2,lp(3.2,1.2,k),a.z);a.m.material.opacity=.7*Math.sin(k*PI)})}},
 arQ:{s(){reset();pelosK(1)},u(t){CT.arQ.forEach(a=>{const k=CV.V11.f(cl01((t-.2-a.d*.6)/.5));a.m.material.opacity=.85*k;a.m.position.set(a.x+Math.sin(t*2+a.d*9)*.05,a.y+Math.sin(t*3+a.d*7)*.04,a.z);a.m.scale.setScalar(.32*(.8+.2*Math.sin(t*4+a.d*5)))})}},
 pulso:{s(){reset()},u(t){const k=subir(t,.25,.8);pelosK(k);CT.musM.emissiveIntensity=k*(.4+.4*Math.sin(t*10))}},
 vento:{s(){reset()},u(t){const n=CB('nina');CT.folhasAr.forEach(f=>{f.m.visible=true;const k=(t*.45+f.d)%1;f.m.position.set(lp(-3,4,k),f.y+Math.sin(t*3+f.d*10)*.3,f.z);f.m.rotation.set(t*3+f.d*5,t*2,f.d*6)});
  if(n){const h=v3(n.x+.12,(n.y||0)+1.55*(n.s||1),n.z+.2),k=(t%1.6)/1.6;CT.bafo.position.copy(h).add(v3(k*.3,k*.1,k*.15));CT.bafo.material.opacity=.5*Math.sin(k*PI);CT.bafo.scale.setScalar(.2+k*.4)}}},
 notas:{s(){reset()},u(t){const n=CB(SH.notaDe||'ninaF');if(!n)return;CT.notasQ.forEach(o=>{o.m.visible=true;const k=(t*.4+o.d)%1;o.m.position.set(n.x+(o.d-.5)*1.4+Math.sin(t*2+o.d*9)*.15,(n.y||0)+1.7+k*1.4,n.z+.2);o.m.material.opacity=Math.sin(k*PI);o.m.material.rotation=Math.sin(t*3+o.d*6)*.3})}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
