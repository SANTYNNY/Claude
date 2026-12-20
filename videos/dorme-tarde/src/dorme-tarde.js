/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Dormir tarde cobra 6 preços (biblioteca: CEN-75, CEN-76, CEN-21 casa, CEN-74 chuva, CEN-72, CEN-95 tela, CEN-96 corredor) =================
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
TXC.azCreme=cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=sr()*12;g.fillStyle=`rgb(${242-v},${222-v},${176-v})`;g.fillRect(x*s,y*s,s,s);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(x*s+5,y*s+5,s*.4,5)}g.fillStyle='#d9c08e';for(let i=0;i<=8;i++){g.fillRect(i*s-2,0,4,h);g.fillRect(0,i*s-2,w,4)}});
TXC.janelas=cvs(256,512,(g,w,h)=>{g.fillStyle='#0c0f20';g.fillRect(0,0,w,h);for(let y=10;y<h;y+=34)for(let x=12;x<w;x+=40){g.fillStyle=sr()<.45?(sr()<.5?'#FFD27A':'#FFE9B0'):'#1a2038';g.fillRect(x,y,24,20)}});
TXC.janelasD=cvs(256,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);for(let y=10;y<h;y+=34)for(let x=12;x<w;x+=40){g.fillStyle=sr()<.45?'#ffffff':'#000';g.fillRect(x,y,24,20)}});
TXC.edredom=cvs(512,512,(g,w,h)=>{g.fillStyle='#2F4FB0';g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=6;for(let y=40;y<h;y+=90){g.beginPath();g.moveTo(0,y);for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x/40)*10);g.stroke()}});
TXC.livros=cvs(512,256,(g,w,h)=>{g.fillStyle='#5a3a22';g.fillRect(0,0,w,h);let x=6;const cs=['#E0303A','#2F8FD0','#F2C230','#3EAA6E','#E86AA8','#8A5AC8','#FF8A3A','#1E6E78','#F2F0EA'];while(x<w-10){const bw=14+sr()*18,bh=h*.6+sr()*h*.32;g.fillStyle=cs[Math.floor(sr()*cs.length)];g.fillRect(x,h-8-bh,bw,bh);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x+3,h-bh+10,bw-6,4);x+=bw+2}});
const sala3=(gp,W,D,H,pM,o={})=>{const fl=plane(W,D,o.piso||bump(std({map:rep(TXC.madeira,3,3),roughness:.35}),.02),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#e8e0d4',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});return fl};
/* parede do fundo com vão de janela (x0..x1, y0..y1) */
const paredeJanela=(gp,W,H,z,pM,x0,x1,y0,y1)=>{const P=(w,h,x,y)=>{const m=plane(w,h,pM,gp);m.position.set(x,y,z)};
 P(x0+W/2,H,(-W/2+x0)/2,H/2);P(W/2-x1,H,(x1+W/2)/2,H/2);P(x1-x0,y0,(x0+x1)/2,y0/2);P(x1-x0,H-y1,(x0+x1)/2,(y1+H)/2);
 const fM=std({color:'#f4f1ea',roughness:.5});box(x1-x0+.16,.1,.18,fM,(x0+x1)/2,y0,z,gp);box(x1-x0+.16,.1,.14,fM,(x0+x1)/2,y1,z,gp);[x0,(x0+x1)/2,x1].forEach(x=>box(.08,y1-y0,.12,fM,x,(y0+y1)/2,z,gp));box(x1-x0,.06,.1,fM,(x0+x1)/2,(y0+y1)/2,z,gp)};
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
 CT.zzz=[0,1,2].map(i=>{const z=reg(textPlane('Z',.34,.34,{bg:'#00000000',fg:'#ffffff',tr:true,W:256,fs:220}));z.material.transparent=true;z.material.map.userData.g.clearRect(0,0,256,256);const g=z.material.map.userData.g;g.font='900 220px "Archivo Black",sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineWidth=18;g.strokeStyle='#231819';g.strokeText('Z',128,128);g.fillStyle='#ffffff';g.fillText('Z',128,128);z.material.map.needsUpdate=true;z.visible=false;gp.add(z);return z});
 const hemi=new T.HemisphereLight(noite?'#5a6ac8':'#eaf2ff',noite?'#2a1a3a':'#a08a7a',noite?.55:.9);gp.add(hemi);
 const lu=noite?dirL(gp,'#9ab0ff',.9,v3(3,8,-12),v3(0,0,-1),8,2048):dirL(gp,'#ffe6b8',2.0,v3(-4,9,-14),v3(0,0,-1),8,2048);
 if(!noite)feixe(gp,v3(0,2.6,-3),v3(.6,0,-.6),1.0,1.6,'#FFE2B0',.12);
 return{nome:noite?'Quarto à noite':'Quarto de manhã',bg:noite?'#0a0d22':'#9fd4ff',janela:true,hemi,sol:lu,expo:noite?.95:.78,realce:{dofB:.3,refl:.05}}};
mkEnv('quarto',quarto(true));mkEnv('quartoDia',quarto(false));

/* ---------- CEN-95: dentro da tela do celular (mergulho C08): celular 3D no escuro com bokeh ---------- */
mkEnv('tela',gp=>{const tc=cvs(512,1024,(g,w,h)=>{});CT.telaC=tc;
 const cel=new T.Group();const corpo=new T.Mesh(new T.BoxGeometry(1.2,2.4,.1),std({color:'#1c1c20',roughness:.3,metalness:.5}));corpo.castShadow=true;cel.add(corpo);
 const sc=new T.Mesh(new T.PlaneGeometry(1.1,2.25),new T.MeshBasicMaterial({map:tc,toneMapped:false}));sc.position.z=.052;cel.add(sc);cel.position.set(0,1.5,0);cel.rotation.set(-.08,.12,0);gp.add(cel);CT.cel=cel;
 const cs=['#7a5cff','#2F8FD0','#E86AA8','#FFB060','#3EAA6E'];for(let i=0;i<46;i++){const b=glowSpr(cs[i%5],.4+sr()*1.2,.35+sr()*.4);b.position.set((sr()-.5)*14,sr()*7-1,-3-sr()*12);gp.add(b)}
 const chao=plane(30,30,std({color:'#0a0a14',roughness:.15,metalness:.4}),gp);chao.rotation.x=-PI/2;chao.position.y=-.2;
 const hemi=new T.HemisphereLight('#6a6aff','#100818',.5);gp.add(hemi);const lu=dirL(gp,'#c8d0ff',.6,v3(2,5,6),v3(0,1,0),6,1024);
 return{nome:'Tela do celular',bg:'#08081a',hemi,sol:lu,expo:1.0,realce:{dofB:1.2,refl:.08,bloom:.45}}});
const telaDraw=k=>{const g=CT.telaC.userData.g,w=512,h=1024;g.fillStyle='#14161c';g.fillRect(0,0,w,h);
 g.fillStyle='#1e2128';g.fillRect(0,0,w,150);g.fillStyle='#9aa3ad';g.font='600 26px Archivo,sans-serif';g.textAlign='left';
 g.fillStyle='#F29A2E';g.beginPath();g.arc(70,100,30,0,7);g.fill();g.fillStyle='#fff';g.font='900 30px "Archivo Black",sans-serif';g.textAlign='center';
 g.textAlign='left';g.font='900 32px Montserrat,"Archivo Black",sans-serif';g.fillStyle='#e8ecf2';g.beginPath();g.roundRect(118,76,150,22,11);g.fill();g.fillStyle='#3EDC7A';g.beginPath();g.roundRect(118,110,80,14,7);g.fill();
 const bal=(x,y,bw,txt,cor,fc)=>{g.fillStyle=cor;g.beginPath();g.roundRect(x,y,bw,70,20);g.fill();g.fillStyle=fc;g.beginPath();g.roundRect(x+22,y+28,bw-90,14,7);g.fill()};
 bal(28,200,330,'ainda acordado?','#2a2e38','#e8ecf2');
 if(k>=1){g.fillStyle='#1E8A4E';g.beginPath();g.roundRect(170,310,314,370,24);g.fill();g.fillStyle='#0f1f40';g.beginPath();g.roundRect(186,326,282,250,16);g.fill();
  g.fillStyle='#FFD21F';g.font='900 150px "Archivo Black",sans-serif';g.textAlign='center';g.fillStyle='#FFD21F';g.beginPath();g.arc(280,450,70,0,7);g.fill();g.fillStyle='#0f1f40';g.beginPath();g.arc(310,425,62,0,7);g.fill();g.fillStyle='#ffffff';g.beginPath();g.arc(400,450,36,0,7);g.fill();g.fillStyle='#0f1f40';g.beginPath();g.moveTo(388,430);g.lineTo(416,450);g.lineTo(388,470);g.closePath();g.fill();
  g.fillStyle='#ffffff';g.textAlign='left';g.font='800 26px Archivo,sans-serif';g.beginPath();g.roundRect(190,600,260,18,9);g.fill();g.beginPath();g.roundRect(190,632,170,18,9);g.fill()}
 if(k>=2){g.fillStyle='#2a2e38';g.beginPath();g.roundRect(28,720,120,60,20);g.fill();g.fillStyle='#e8ecf2';[0,1,2].forEach(i=>{g.beginPath();g.arc(62+i*26,750,7,0,7);g.fill()})}
 g.fillStyle='#22252d';g.beginPath();g.roundRect(24,930,380,64,32);g.fill();g.fillStyle='#7a828c';g.font='600 24px Archivo,sans-serif';g.fillStyle='#3EDC7A';g.beginPath();g.arc(452,962,32,0,7);g.fill();
 CT.telaC.needsUpdate=true};

/* ---------- CEN-76: cozinha de manhã ---------- */
mkEnv('cozinha',gp=>{const W=8,H=3.3,pM=bump(std({map:rep(TXC.azCreme,4,2),roughness:.4}),.01);
 sala3(gp,W,7,H,std({color:'#F2DDB0',roughness:.9}),{piso:std({map:rep(TXC.piso,3,3),color:'#d8d0c4',roughness:.2,metalness:.05})});paredeJanela(gp,W,H,-3,pM,.6,2.6,1.45,2.85);
 /* morros verdes e céu lá fora */
 [[-6,-18,9],[4,-20,11],[14,-22,10],[-16,-24,12]].forEach(([x,z,r])=>{const m=new T.Mesh(new T.SphereGeometry(r,32,16),std({color:'#6CC04A',roughness:1}));m.scale.y=.35;m.position.set(x,-1,z);gp.add(m)});
 const sol=glowSpr('#FFF1A0',5,1);sol.position.set(4,6,-26);sol.material.fog=false;gp.add(sol);const sn=new T.Mesh(new T.SphereGeometry(.9,20,12),emis('#FFE36A',2));sn.position.copy(sol.position);gp.add(sn);
 /* armários verde-água embaixo e em cima, bancada branca */
 const tM=std({color:'#2FB8A8',roughness:.45}),bM=std({color:'#f4f1ea',roughness:.25});box(W,.9,.7,tM,0,.45,-2.62,gp);box(W,.06,.76,bM,0,.93,-2.6,gp);
 for(let x=-3.6;x<3.8;x+=.9){box(.04,.6,.01,std({color:'#1E8A7E'}),x,.5,-2.26,gp);box(.24,.04,.04,std({color:'#f4f1ea',metalness:.6}),x+.3,.75,-2.24,gp)}
 box(3.2,.8,.4,tM,-2.2,2.4,-2.78,gp);box(3.2,.04,.42,bM,-2.2,2.0,-2.76,gp);
 /* torradeira vermelha, cafeteira, canecas, fruteira, panelas penduradas, geladeira, plantas */
 const tor=new T.Group();box(.7,.42,.38,std({color:'#E0303A',roughness:.25,metalness:.2}),0,.21,0,tor);[-.13,.13].forEach(x=>box(.1,.02,.26,std({color:'#1a1a1a'}),x,.43,0,tor));box(.06,.12,.06,std({color:'#1a1a1a'}),.38,.2,0,tor);
 CT.torrada=[-.13,.13].map(x=>{const t=box(.08,.26,.22,std({color:'#3a2414',roughness:.9}),x,.3,0,tor);return t});tor.position.set(.2,.96,-2.45);gp.add(sombra(tor));CT.tor=tor;
 const caf=new T.Group();box(.4,.6,.35,std({color:'#2b2b2e',metalness:.4,roughness:.3}),0,.3,0,caf);cyl(.12,.12,.2,std({color:'#cfe6ff',transparent:true,opacity:.5}),0,.15,.12,caf,14);caf.position.set(-1.2,.96,-2.5);gp.add(sombra(caf));
 ['#F2F0EA','#2F8FD0','#F2C230'].forEach((c,i)=>cyl(.07,.06,.14,std({color:c}),-.7+i*.18,1.03,-2.35,gp,12));
 const fr=cyl(.28,.18,.12,std({color:'#E86A5A'}),-2.4,1.02,-2.45,gp,18);['#F2C230','#E0303A','#6CC04A','#FF8A3A'].forEach((c,i)=>{const f=new T.Mesh(new T.SphereGeometry(.1,12,8),std({color:c,roughness:.6}));f.position.set(-2.5+i*.08,1.14,-2.45+(i%2)*.08);gp.add(f)});
 const gel=box(1.0,2.2,.8,std({color:'#e8eef2',roughness:.3,metalness:.2}),-3.45,1.1,-2.3,gp);box(.04,.6,.04,std({color:'#9aa3ad',metalness:.7}),-3.0,1.4,-1.88,gp);
 [[3.3,1.6],[2.9,2.0]].forEach(([x,h])=>{cyl(.18,.14,.3,std({color:'#E86A5A'}),x,1.11,-2.5,gp,12);for(let i=0;i<5;i++){const f=new T.Mesh(new T.SphereGeometry(.16,10,8),std({color:'#3E8A3E'}));f.scale.set(.6,1.4,.6);f.position.set(x+(sr()-.5)*.2,1.45+sr()*.2,-2.5);gp.add(f)}});
 cyl(.02,.02,.9,std({color:'#222'}),-.8,2.85,-1.2,gp,6);cyl(.3,.12,.25,std({color:'#2FB8A8',emissive:'#FFD58A',emissiveIntensity:.3}),-.8,2.3,-1.2,gp,16);
 /* fumaça da torradeira (FX fumaca) e respingos de café (FX cafe) */
 CT.fumaca=[];for(let i=0;i<14;i++){const m=new T.Mesh(new T.SphereGeometry(.16,12,8),std({color:'#6a6a70',roughness:1,transparent:true,opacity:.85}));m.visible=false;gp.add(m);CT.fumaca.push({m,d:i*.12,x:(sr()-.5)*.2})}
 CT.cafe=[];for(let i=0;i<9;i++){const m=new T.Mesh(new T.SphereGeometry(.035+sr()*.025,8,6),std({color:'#5a2e14',roughness:.2}));m.visible=false;gp.add(m);CT.cafe.push({m,vx:(sr()-.5)*.9,vy:.6+sr()*.8,d:sr()*.12})}
 const hemi=new T.HemisphereLight('#fff6e8','#a08a6a',.95);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.9,v3(6,10,-14),v3(0,0,-1),8,2048);feixe(gp,v3(1.6,2.4,-3),v3(.4,0,-.4),1.0,1.5,'#FFE9B8',.12);
 return{nome:'Cozinha de manhã',bg:'#9fd4ff',janela:true,hemi,sol:lu,expo:.76,realce:{dofB:.3,refl:.06}}});

/* ---------- CEN-96: corredor com porta e aparador (memória: as chaves esquecidas) ---------- */
mkEnv('corredor',gp=>{const W=6,H=3.3,pM=std({color:'#2FA89A',roughness:.9});sala3(gp,W,6,H,pM);const fundo=plane(W,H,pM,gp);fundo.position.set(0,H/2,-3);
 const rod=box(W,.16,.04,std({color:'#f4f1ea'}),0,.08,-2.97,gp);
 const mad=std({map:rep(TXC.madeira,1,2),color:'#b07a4a',roughness:.5});box(1.1,2.3,.08,mad,.9,1.15,-2.95,gp);box(1.3,.1,.12,std({color:'#f4f1ea'}),.9,2.36,-2.93,gp);cyl(.05,.05,.06,std({color:'#caa65a',metalness:.8,roughness:.2}),.5,1.1,-2.88,gp,12).rotation.x=PI/2;
 /* aparador com as chaves, vaso, tigela e quadro */
 box(1.5,.06,.45,mad,-1.4,.92,-2.7,gp);[[-2.05,-2.55],[-.75,-2.55],[-2.05,-2.85],[-.75,-2.85]].forEach(([x,z])=>cyl(.025,.025,.9,std({color:'#3a2a1a'}),x,.45,z,gp,6));
 const ch=new T.Group();const am=std({color:'#E5B714',metalness:.8,roughness:.25});const an=new T.Mesh(new T.TorusGeometry(.07,.015,8,20),std({color:'#c9ccd2',metalness:.9,roughness:.2}));an.rotation.x=PI/2;ch.add(an);
 [[0,.06,.3],[.08,-.05,-.4]].forEach(([x,z,r])=>{const k=new T.Group();box(.05,.012,.2,am,0,0,.12,k);box(.08,.012,.07,am,0,0,.02,k);k.position.set(x,0,z);k.rotation.y=r;ch.add(k)});box(.12,.03,.06,std({color:'#E0303A'}),.14,.0,.1,ch);
 ch.position.set(-1.2,.97,-2.55);gp.add(sombra(ch));CT.chaves=ch;
 CT.brilhos=[0,1,2,3].map(i=>{const b=glowSpr('#FFF4B0',.1,1);b.position.set(-1.2+(i-1.5)*.16,1.05+(i%2)*.08,-2.45);b.visible=false;gp.add(b);return b});
 cyl(.18,.12,.3,std({color:'#E86A5A'}),-1.85,1.1,-2.75,gp,12);for(let i=0;i<7;i++){const f=new T.Mesh(new T.SphereGeometry(.18,10,8),std({color:'#3E8A3E'}));f.scale.set(.5,1.6,.5);f.position.set(-1.85+(sr()-.5)*.3,1.55+sr()*.3,-2.75);f.rotation.z=(sr()-.5)*.8;f.castShadow=true;gp.add(f)}
 cyl(.16,.1,.08,std({color:'#2F8FD0'}),-.85,.99,-2.7,gp,14);const q=plane(.8,.6,std({color:'#F2C230'}),gp);q.position.set(-1.4,2.0,-2.98);
 CT.duv=reg(placa('?',.5,.6,{bg:'#FFD21F',fg:'#231819',border:'#231819',fs:420}));gp.add(CT.duv);
 const hemi=new T.HemisphereLight('#fff6e8','#7a6a5a',.9);gp.add(hemi);const lu=dirL(gp,'#fff0d8',1.4,v3(4,8,6),v3(0,0,-2),6,2048);const pl=new T.PointLight('#FFC870',.6,4,2);pl.position.set(-1.4,2.6,-2);gp.add(pl);
 return{nome:'Corredor',bg:'#1c2024',hemi,sol:lu,expo:.78,realce:{dofB:.4,refl:.05}}});

/* ---------- CEN-21 (versão em casa): escritório roxo com notebook e notificações ---------- */
mkEnv('escritorio',gp=>{const W=7,H=3.3,pM=std({color:'#6A4FC8',roughness:.9});sala3(gp,W,6,H,pM);const fundo=plane(W,H,pM,gp);fundo.position.set(0,H/2,-3);
 const mad=std({map:rep(TXC.madeira,2,1),color:'#a8704a',roughness:.45});
 const est=plane(3.2,.8,std({map:rep(TXC.livros,2,1),roughness:.8}),gp);est.position.set(-.8,2.75,-2.96);box(3.3,.05,.3,mad,-.8,2.33,-2.85,gp);
 box(2.6,.07,1.0,mad,0,.78,-1.0,gp);[[-1.2,-.6],[1.2,-.6],[-1.2,-1.4],[1.2,-1.4]].forEach(([x,z])=>cyl(.03,.03,.78,std({color:'#2b2b2e'}),x,.39,z,gp,6));
 /* notebook: costas para a câmera, tampa cinza com bolinha vermelha (como no modelo); tela acesa para o personagem */
 const nb=new T.Group();box(.9,.03,.6,std({color:'#b8bec6',metalness:.6,roughness:.3}),0,0,0,nb);const tp=new T.Group();box(.7,.46,.025,std({color:'#c9ced6',metalness:.6,roughness:.3}),0,.23,0,tp);
 const lg=new T.Mesh(new T.CircleGeometry(.05,20),emis('#E0303A',1.2));lg.position.set(0,.25,.014);tp.add(lg);const scr=new T.Mesh(new T.PlaneGeometry(.64,.4),emis('#cfe6ff',.9));scr.position.set(0,.23,-.014);scr.rotation.y=PI;tp.add(scr);
 tp.position.z=.22;tp.rotation.x=.15;nb.add(tp);nb.position.set(0,.83,-.75);gp.add(sombra(nb));
 const nl=new T.PointLight('#bfe0ff',.7,2.5,2);nl.position.set(0,1.3,-1.4);gp.add(nl);
 cyl(.05,.05,.12,std({color:'#F2F0EA'}),.85,.88,-.9,gp,12);box(.18,.18,.005,std({color:'#F2C230'}),-1.0,.82,-.8,gp).rotation.x=-PI/2;
 cyl(.03,.03,.5,std({color:'#2b2b2e'}),-1.05,1.05,-1.3,gp,6);cyl(.16,.1,.18,std({color:'#F2C230',emissive:'#FFD58A',emissiveIntensity:.6}),-1.05,1.35,-1.3,gp,14);
 cyl(.25,.2,.45,std({color:'#E86A5A'}),2.4,.22,-2.4,gp,14);for(let i=0;i<8;i++){const f=new T.Mesh(new T.SphereGeometry(.25,10,8),std({color:'#3E8A3E'}));f.scale.set(.5,1.6,.5);f.position.set(2.4+(sr()-.5)*.4,.85+sr()*.45,-2.4);f.rotation.z=(sr()-.5)*.9;f.castShadow=true;gp.add(f)}
 /* notificações 3D (FX notif) */
 const nc=['#E0303A','#2F8FD0','#3EAA6E','#F2A23A','#E86AA8','#8A5AC8'];CT.notif=nc.map((c,i)=>{const t=cvs(512,140,(g,w,h)=>{g.fillStyle='#ffffff';g.beginPath();g.roundRect(6,6,w-12,h-12,40);g.fill();g.strokeStyle='#231819';g.lineWidth=10;g.stroke();
   g.fillStyle=c;g.beginPath();g.arc(70,70,34,0,7);g.fill();g.fillStyle='#4a4f5a';g.beginPath();g.roundRect(124,42,300,20,10);g.fill();g.fillStyle='#b8bec6';g.beginPath();g.roundRect(124,78,220,16,8);g.fill();
   g.fillStyle='#E0303A';g.beginPath();g.arc(470,30,24,0,7);g.fill();});
  const m=new T.Mesh(new T.PlaneGeometry(.75,.205),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false}));m.visible=false;gp.add(m);return m});
 const hemi=new T.HemisphereLight('#d8d0ff','#4a3a6a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0e0',1.2,v3(4,8,6),v3(0,0,-1),6,2048);
 return{nome:'Escritório em casa',bg:'#1c1830',hemi,sol:lu,expo:.82,realce:{dofB:.5,refl:.05}}});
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

/* ---------- CEN-74 (chuva): a mesma sala num dia cinza de chuva ---------- */
mkEnv('salaChuva',gp=>{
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
 box(.05,1.8,2.2,std({color:'#ffffff',emissive:'#7f8fa8',emissiveIntensity:.9}),4.47,2,0,gp);for(let i=0;i<12;i++)box(.08,.06,2.3,std({color:'#f2f0ea',roughness:.6}),4.42,1.15+i*.15,0,gp);
 const lst=cvs(512,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<10;i++){const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'rgba(255,226,170,0)');gr.addColorStop(.2,'rgba(255,226,170,.9)');gr.addColorStop(.8,'rgba(255,226,170,.9)');gr.addColorStop(1,'rgba(255,226,170,0)');g.fillStyle=gr;g.fillRect(0,i*51,w,26)}});
 const lz=new T.Mesh(new T.PlaneGeometry(2.6,2.6),new T.MeshBasicMaterial({map:lst,transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false}));lz.rotation.set(-PI/2,0,.35);lz.position.set(2.6,.02,.3);gp.add(lz);
 
 /* tigela de água (FX agua: a superfície ondula) */
 const tg=new T.Group();cyl(.32,.26,.16,std({color:'#2F8FD0',roughness:.3}),0,.08,0,tg,28);const ag=new T.Mesh(new T.CircleGeometry(.27,32),std({color:'#8fd0f0',roughness:.02,metalness:.3,transparent:true,opacity:.85}));ag.rotation.x=-PI/2;ag.position.y=.15;tg.add(ag);
 tg.position.set(.7,0,-.3);tg.visible=false;gp.add(tg);
 CT.chuva=[];for(let i=0;i<70;i++){const m=new T.Mesh(new T.PlaneGeometry(.012,.28),new T.MeshBasicMaterial({color:'#dfe8ff',transparent:true,opacity:.6}));m.rotation.y=-PI/2;gp.add(m);CT.chuva.push({m,z:(sr()-.5)*2.1,y0:sr()*1.8,v:3+sr()*2})}
 const hemi=new T.HemisphereLight('#a8b8d8','#3a3040',.6);gp.add(hemi);const lu=dirL(gp,'#b8c8e8',.6,v3(10,5,1),v3(0,0,0),8,2048);
 return{nome:'Sala com chuva',bg:'#1c2024',janela:true,hemi,sol:lu,expo:.85,realce:{dofB:.35,refl:.05}}});


/* ---------- efeitos ---------- */
const esconde=()=>{CT.todas.forEach(p=>p.visible=false);[CT.iso,CT.camarao,CT.cobre,CT.celMesa].forEach(m=>{if(m)m.visible=false});(CT.patas||[]).forEach(p=>p.visible=false);
 CT.celLuz.intensity=0;CT.fumaca.forEach(f=>f.m.visible=false);CT.cafe.forEach(f=>f.m.visible=false);CT.brilhos.forEach(b=>b.visible=false);CT.notif.forEach(n=>n.visible=false);CT.zzz.forEach(z=>z.visible=false);CT.torrada.forEach(t=>t.position.y=.3)};
const cabeca=()=>{const c=CB('caio');return v3(c.x+.02,(c.y||0)+1.62*(c.s||1),c.z)};
Object.assign(FX,{
 limpa:{s(){esconde()}},
 brilhoCel:{s(){esconde()},u(t){CT.celLuz.intensity=1.6+.25*Math.sin(t*9)}},
 tela1:{s(){esconde();telaDraw(0)},u(t){CT.cel.rotation.y=.12-.06*CV.V02.f(cl01(t/1.5))}},
 tela2:{s(){esconde();telaDraw(0)},u(t){const k=t>.25?(t>1.0?2:1):0;if(k!==CT.telaK){CT.telaK=k;telaDraw(k)}CT.cel.rotation.y=.06}},
 cafe:{s(){esconde()},u(t){const h=cabeca();CT.cafe.forEach(f=>{const k=t-.45-f.d;f.m.visible=k>0&&k<.9;if(!f.m.visible)return;f.m.position.set(h.x+.32+f.vx*k,h.y-.55+f.vy*k-4.9*k*k,h.z+.15)})}},
 fumaca:{s(){esconde()},u(t){const p=CT.tor.position;CT.fumaca.forEach(f=>{const k=((t-f.d)%1.7+1.7)%1.7;f.m.visible=t>f.d;const e=CV.V06?CV.V06.f(k/1.7):k/1.7;f.m.position.set(p.x+f.x+Math.sin(k*3+f.d*9)*.12,p.y+.45+k*1.1,p.z);f.m.scale.setScalar(.6+k*1.3);f.m.material.opacity=.85*(1-k/1.7)});
  CT.torrada.forEach(tt=>tt.position.y=.3+.18*CV.V09.f(cl01((t-.2)/.35)))}},
 raiva:{s(){esconde()},u(t){const h=cabeca();CT.fumaca.forEach((f,i)=>{const k=((t-f.d*.6)%1.2+1.2)%1.2;f.m.visible=t>.3+f.d*.3;f.m.position.set(h.x+(i%2?.25:-.25)+Math.sin(k*4)*.06,h.y+.45+k*.9,h.z+.05);f.m.scale.setScalar(.5+k);f.m.material.opacity=.9*(1-k/1.2)})}},
 duvida:{s(){esconde()},u(t){const h=cabeca();CT.duv.position.set(h.x+.1,h.y+.75+Math.sin(t*3)*.04,h.z+.1);CT.duv.rotation.z=Math.sin(t*2.2)*.12;pop(CT.duv,t,.2,.35)}},
 chaves:{s(){esconde()},u(t){CT.brilhos.forEach((b,i)=>{const k=t-.3-i*.18;b.visible=k>0;b.scale.setScalar(Math.max(.001,CV.V11.f(cl01(k/.3)))*(.07+.025*Math.sin(t*8+i*2)))})}},
 notif:{s(){esconde()},u(t){const h=cabeca();const P=[[-.75,.35],[.72,.5],[-.7,-.2],[.78,-.05],[-.55,.75],[.5,.85]];CT.notif.forEach((n,i)=>{const k=t-.1-i*.22;n.visible=k>0;if(!n.visible)return;
  n.position.set(h.x+P[i][0],h.y+P[i][1]+Math.sin(t*2.4+i)*.04,h.z+.3);n.scale.setScalar(Math.max(.001,CV.V11.f(cl01(k/.3))))})}},
 chuva:{s(){esconde()},u(t){CT.chuva.forEach(r=>{r.m.position.set(4.5,1.15+((r.y0-t*r.v)%1.8+1.8)%1.8,r.z)})}},
 zzz:{s(){esconde();CT.cobre.visible=true},u(t){const h=cabeca();CT.zzz.forEach((z,i)=>{const k=((t-i*.55)%1.65+1.65)%1.65;z.visible=t>i*.55;z.position.set(h.x+.35+k*.25+Math.sin(k*3)*.05,h.y+.3+k*.55,h.z+.2);z.scale.setScalar(.5+k*.5);z.material.opacity=1-k/1.65})}},
 cobre:{s(){esconde();CT.cobre.visible=true}},
 longe:{s(){esconde();CT.celMesa.visible=true}}
});
}
/* ---------- relógio digital do criado-mudo ---------- */
const relSet=txt=>{const g=CT.relC.userData.g;g.fillStyle='#120806';g.fillRect(0,0,256,128);g.fillStyle='#FF3A2A';g.font='900 92px "Archivo Black",monospace';g.textAlign='center';g.textBaseline='middle';g.shadowColor='#FF2010';g.shadowBlur=18;g.fillText(txt,128,68);g.shadowBlur=0;CT.relC.needsUpdate=true};relSet('03:00');
/* ---------- lista 1–6 (como no vídeo-modelo), bateria e balão final: camada 2D por cima, como a legenda ---------- */
{const st=document.createElement('style');st.textContent=`.lista{position:absolute;left:4.5%;top:17%;font-family:Montserrat,"Archivo Black",sans-serif;font-weight:900;font-size:2.35vh;line-height:1.42;color:#fff;-webkit-text-stroke:.16em #000;paint-order:stroke fill;text-shadow:0 .08em .1em #0008;pointer-events:none;opacity:0}
.lista div{transform-origin:0 50%;white-space:nowrap}.lista b{color:#FFD21F}
.bat{position:absolute;right:5%;top:17.5%;width:9.5vh;height:4.2vh;border:.45vh solid #231819;border-radius:.9vh;background:#fff;box-shadow:0 .3vh 0 #231819;opacity:0;pointer-events:none}
.bat:after{content:'';position:absolute;right:-1.3vh;top:1.1vh;width:.8vh;height:1.4vh;background:#231819;border-radius:0 .3vh .3vh 0}
.bat i{position:absolute;left:.35vh;top:.35vh;bottom:.35vh;border-radius:.5vh}.bat span{position:absolute;inset:0;display:grid;place-items:center;font:900 2.1vh Montserrat,sans-serif;color:#141414}
.balao{position:absolute;left:50%;top:80%;transform:translate(-50%,-50%) scale(var(--s,0));background:#fff;border:.4vh solid #231819;border-radius:2.2vh;padding:1.3vh 2.6vh;text-align:center;font-family:Montserrat,sans-serif;font-weight:900;box-shadow:0 .5vh 0 #231819;pointer-events:none;white-space:nowrap}
.balao p{margin:0;font-size:2.6vh;color:#141414}.balao small{display:block;font-size:2.1vh;color:#F2902E}`;document.head.appendChild(st)}
const ITENS=['Pavio curto','Explosão','Memória falhando','Cabeça dispersa','Desânimo','Exaustão'];
const monEl=document.getElementById('mon');
const listaEl=document.createElement('div');listaEl.className='lista';listaEl.innerHTML=ITENS.map((t,i)=>`<div>${i+1}. <b></b></div>`).join('');monEl.appendChild(listaEl);
const batEl=document.createElement('div');batEl.className='bat';batEl.innerHTML='<i></i><span></span>';monEl.appendChild(batEl);
const balEl=document.createElement('div');balEl.className='balao';balEl.innerHTML='<p>QUAL DESSES É VOCÊ?</p><small>ESCREVE O NÚMERO</small>';monEl.appendChild(balEl);
let SH={};
function onShot(s){SH=s;listaEl.style.opacity=s.lista!=null?1:0;const n=s.lista||0;[...listaEl.children].forEach((d,i)=>{d.querySelector('b').textContent=i<n?ITENS[i]:'';d.style.transform='scale(1)'});
 batEl.style.opacity=s.bat?1:0;balEl.style.setProperty('--s',0);if(s.hora)relSet(s.hora);if(s.env==='tela')CT.telaK=-1}
{const _r=realceRender;realceRender=function(){const t=rtT;
 if(SH.lista&&SH.nova){const d=listaEl.children[SH.lista-1];if(d)d.style.transform=`scale(${Math.max(.001,CV.V11.f(cl01((t-(SH.novaT||.15))/.35))).toFixed(3)})`}
 if(SH.todos){[...listaEl.children].forEach((d,i)=>{d.style.transform=`scale(${(1+.08*Math.max(0,Math.sin((t*6-i*.7)))).toFixed(3)})`})}
 if(SH.bat){const [a,b]=SH.bat,v=Math.round(lp(a,b,CV.V05.f(cl01(t/Math.max(.3,SH.dur-.1)))));const i=batEl.querySelector('i');i.style.width=`calc(${Math.max(4,v)}% - .7vh)`;i.style.background=v<20?'#E0303A':v<60?'#F2C230':'#3EC46A';batEl.querySelector('span').textContent=v+'%'}
 if(SH.balao)balEl.style.setProperty('--s',Math.max(.001,CV.V11.f(cl01((t-.1)/.35))).toFixed(3));
 if(SH.hora&&SH.pisca)CT.rel.visible=Math.floor(t*2.2)%2===0;else if(CT.rel)CT.rel.visible=true;
 _r()}}
/* ---------- título amarelo no topo (como no vídeo-modelo): troca por bloco, entra com V11 ---------- */
const titEl=document.getElementById('tit');let titT0=-9;
function titSet(txt){if(txt===undefined)return;titEl.textContent=txt;titEl.style.opacity=txt?1:0;titT0=rtT}
{const _r=realceRender;realceRender=function(){titEl.style.setProperty('--s',Math.max(.001,CV.V11.f(cl01((rtT-titT0)/.35))).toFixed(3));_r()}}

/* sem escritas na tela: só a legenda fica (pedido do usuário) */
[listaEl,titEl].forEach(e=>e&&(e.style.display='none'));document.querySelectorAll('.lista,.bat,.balao').forEach(e=>e.style.display='none');
