/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: A caixa-preta é laranja (roteiro 44; biblioteca: CEN-147 laboratório, CEN-146 avião em raio-x, CEN-141 fundo do mar, CEN-155 campo de destroços) =================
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
/* ================= Cenários do roteiro 44 "A caixa-preta é laranja": CEN-147 laboratório de testes, CEN-146 avião em raio-x, CEN-141 fundo do mar, CEN-155 campo de destroços ================= */
const sombraA=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.fuse=cvs(1024,256,(g,w,h)=>{g.fillStyle='#f4f4f0';g.fillRect(0,0,w,h);g.fillStyle='#2F6FB0';g.fillRect(0,h*.62,w,h*.08);g.fillStyle='#E0A020';g.fillRect(0,h*.71,w,h*.025);
 g.fillStyle='#22324a';for(let x=60;x<w-40;x+=26){g.beginPath();g.ellipse(x,h*.42,6,9,0,0,7);g.fill()}g.fillStyle='rgba(0,0,0,.12)';for(let x=0;x<w;x+=110)g.fillRect(x,0,2,h);suja(g,w,h,.15)});
const oval=(rz,ry,esp,m)=>{const c=new T.Mesh(new T.CylinderGeometry(1,1,esp,40),m);c.rotation.z=PI/2;c.scale.set(rz,1,ry);return c};
/* ---------- avião de passageiros genérico (branco, faixa azul, sem logo) ---------- */
function jato(){const a=new T.Group(),bm=std({color:'#f4f4f0',roughness:.35,metalness:.25}),fm=std({map:TXC.fuse,roughness:.35,metalness:.25});
 const f=new T.Mesh(new T.CylinderGeometry(1,1,14,32,1,true),fm);f.rotation.z=PI/2;a.add(f);
 const n=new T.Mesh(new T.SphereGeometry(1,32,16,0,PI*2,0,PI/2),bm);n.rotation.z=-PI/2;n.scale.set(1,2.2,1);n.position.x=7;a.add(n);
 const cab=new T.Mesh(new T.SphereGeometry(.4,16,8),std({color:'#22324a',roughness:.2,metalness:.4}));cab.scale.set(1,.5,1.4);cab.position.set(8.4,.45,0);a.add(cab);
 const r=new T.Mesh(new T.ConeGeometry(1,4,32,1,true),bm);r.rotation.z=PI/2;r.position.x=-9;a.add(r);
 const asa=new T.Shape();asa.moveTo(0,0);asa.lineTo(-3,9);asa.lineTo(-4.4,9);asa.lineTo(-3.2,0);asa.closePath();
 [-1,1].forEach(k=>{const w=new T.Mesh(new T.ExtrudeGeometry(asa,{depth:.18,bevelEnabled:false}),bm);w.rotation.x=k*PI/2;w.position.set(1.8,-.4,0);a.add(w);
  const e=new T.Group();cyl(.45,.42,1.8,std({color:'#d8dce2',metalness:.5,roughness:.3}),0,0,0,e,20).rotation.z=PI/2;cyl(.36,.36,.05,std({color:'#222'}),.9,0,0,e,20).rotation.z=PI/2;e.position.set(1.0,-.9,k*3.2);a.add(e);
  const t=new T.Mesh(new T.ExtrudeGeometry((()=>{const s=new T.Shape();s.moveTo(0,0);s.lineTo(-1.4,3.2);s.lineTo(-2.2,3.2);s.lineTo(-1.8,0);s.closePath();return s})(),{depth:.12,bevelEnabled:false}),bm);t.rotation.x=k*PI/2;t.position.set(-8.6,.1,0);a.add(t)});
 const fin=new T.Shape();fin.moveTo(0,0);fin.lineTo(-2.4,3.6);fin.lineTo(-3.4,3.6);fin.lineTo(-3,0);fin.closePath();const fn=new T.Mesh(new T.ExtrudeGeometry(fin,{depth:.14,bevelEnabled:false}),std({color:'#2F6FB0',roughness:.4}));fn.position.set(-7.6,.7,-.07);a.add(fn);
 return sombraA(a)}
/* ---------- nuvens fofas ---------- */
TXC.areia=cvs(512,512,(g,w,h)=>{g.fillStyle='#C8B48A';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*50;g.fillStyle=`rgba(${150+v},${130+v},${90+v*.6},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let y=0;y<h;y+=22){g.strokeStyle='rgba(120,100,60,.35)';g.lineWidth=4;g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,y+Math.sin(x/40+y)*6);g.stroke()}});
TXC.caust=cvs(512,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.strokeStyle='rgba(180,240,255,.55)';g.lineWidth=5;for(let i=0;i<60;i++){g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++)g.quadraticCurveTo(x+(sr()-.5)*120,y+(sr()-.5)*120,x+(sr()-.5)*160,y+(sr()-.5)*160);g.stroke()}});
const sombraC=sombraA,sombraF=sombraA;
/* ---------- gravador de voo genérico: base laranja, cilindro de memória, faixas refletivas, sinalizador (sem letras) ---------- */
function gravador(){const g=new T.Group(),lar=std({color:'#E84A00',roughness:.55,metalness:.05,emissive:'#C83000',emissiveIntensity:.08}),ref=std({color:'#d8d8d4',roughness:.3});
 box(1.0,.36,.6,lar,0,.18,0,g);[-.32,.32].forEach(x=>box(.07,.37,.61,ref,x,.18,0,g));
 const c=cyl(.24,.24,.62,lar,0,.6,0,g,28);c.rotation.x=PI/2;[-.22,0,.22].forEach(z=>{const r=new T.Mesh(new T.TorusGeometry(.245,.018,8,28),std({color:'#E05A08',roughness:.4}));r.position.set(0,.6,z);g.add(r)});
 [-1,1].forEach(k=>{const r=new T.Mesh(new T.TorusGeometry(.25,.035,8,28),ref);r.position.set(0,.6,k*.3);g.add(r)});
 box(.5,.22,.46,lar,0,.36,0,g);const pg=cyl(.07,.07,.3,std({color:'#c8ccd2',metalness:.7,roughness:.3}),.42,.5,0,g,14);pg.rotation.z=PI/2;
 g.userData.lar=lar;return sombraA(g)}

/* ---------- CEN-147: laboratório de testes ---------- */
TXC.concreto=cvs(512,512,(g,w,h)=>{g.fillStyle='#8a8e94';g.fillRect(0,0,w,h);for(let i=0;i<6000;i++){const v=110+sr()*50;g.fillStyle=`rgba(${v},${v},${v+6},.35)`;g.fillRect(sr()*w,sr()*h,2,2)}g.strokeStyle='rgba(60,60,66,.5)';g.lineWidth=3;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*128,0);g.lineTo(i*128,h);g.stroke();g.beginPath();g.moveTo(0,i*128);g.lineTo(w,i*128);g.stroke()}});
TXC.painel=cvs(512,512,(g,w,h)=>{g.fillStyle='#5a6a7e';g.fillRect(0,0,w,h);for(let y=0;y<4;y++)for(let x=0;x<2;x++){g.fillStyle=`rgb(${96+sr()*14},${110+sr()*14},${128+sr()*14})`;g.fillRect(x*256+8,y*128+8,240,112);g.fillStyle='rgba(255,255,255,.12)';g.fillRect(x*256+8,y*128+8,240,6)}
 g.fillStyle='#F2C230';for(let x=0;x<w;x+=64){g.beginPath();g.moveTo(x,h-40);g.lineTo(x+32,h-40);g.lineTo(x+8,h);g.lineTo(x-24,h);g.fill()}});
mkEnv('lab',gp=>{const W=9,D=9,H=3.6;
 const ch=plane(W,D,bump(std({map:rep(TXC.concreto,3,3),roughness:.35,metalness:.1}),.02),gp);ch.rotation.x=-PI/2;ch.position.z=-D/2+2;
 const pm=std({map:rep(TXC.painel,3,1),roughness:.7});const fu=plane(W,H,pm,gp);fu.position.set(0,H/2,-D+2);[[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pm,gp);w.rotation.y=r;w.position.set(x,H/2,-D/2+2)});
 const te=plane(W,D,std({color:'#3a404a'}),gp);te.rotation.x=PI/2;te.position.set(0,H,-D/2+2);
 for(let z=-6;z<2;z+=2.2)[-1.8,1.8].forEach(x=>{box(.3,.05,1.6,emis('#f4f8ff',2.2),x,H-.05,z,gp)});
 const pl1=new T.PointLight('#e8f0ff',.8,10,2);pl1.position.set(0,3.2,-1);gp.add(pl1);
 /* pedestal com os dois gravadores e foco de luz */
 cyl(.55,.62,.9,std({color:'#e8eaee',roughness:.3,metalness:.3}),0,.45,-.6,gp,32);
 CT.g1=gravador();CT.g1.position.set(0,.9,-.6);CT.g1.scale.setScalar(.7);gp.add(CT.g1);
 CT.g2=gravador();CT.g2.position.set(.55,.9,-.5);CT.g2.scale.setScalar(.7);CT.g2.rotation.y=-.5;gp.add(CT.g2);
 const sp=new T.SpotLight('#ffffff',1.1,8,.35,.5,1);sp.position.set(0,3.4,.6);sp.target.position.set(0,.9,-.6);gp.add(sp,sp.target);CT.spLab=sp;
 /* canhão de impacto e placa de aço */
 const can=new T.Group();const tubo=cyl(.28,.34,1.8,std({color:'#3a4048',metalness:.7,roughness:.35}),0,0,0,can,24);tubo.rotation.z=PI/2;cyl(.36,.36,.2,std({color:'#22262c',metalness:.7}),-.9,0,0,can,24).rotation.z=PI/2;
 box(1.2,.7,.5,std({color:'#F2C230',roughness:.5}),-.2,-.55,0,can);can.position.set(-2.4,1.0,-2.2);gp.add(sombraC(can));
 CT.placa=box(.25,2.2,1.8,std({color:'#7a8088',metalness:.8,roughness:.3}),3.0,1.1,-2.2,gp);
 CT.bala=gravador();CT.bala.scale.setScalar(.55);gp.add(CT.bala);CT.bala.visible=false;
 CT.flashI=glowSpr('#fff2c0',2.6,0);CT.flashI.position.set(2.8,1.0,-2.2);gp.add(CT.flashI);
 CT.poI=[];for(let i=0;i<14;i++){const s=glowSpr('#c8c0b0',.5,0);s.material.blending=T.NormalBlending;gp.add(s);CT.poI.push({s,a:sr()*6,v:.5+sr()})}
 /* forno */
 const fo=new T.Group(),aco=std({color:'#2a2e34',metalness:.6,roughness:.4}),inM=std({color:'#3a1a10',roughness:.9,emissive:'#FF5010',emissiveIntensity:.0});CT.foIn=inM;box(1.6,.35,1.3,aco,0,.175,0,fo);box(1.6,.35,1.3,aco,0,1.425,0,fo);box(.25,1.6,1.3,aco,-.675,.8,0,fo);box(.25,1.6,1.3,aco,.675,.8,0,fo);box(1.6,1.6,.15,aco,0,.8,-.575,fo);box(1.1,.04,1.0,inM,0,.37,0,fo);box(1.1,.9,.04,inM,0,.8,-.48,fo);
 box(1.7,.12,1.4,std({color:'#F2C230'}),0,1.66,0,fo);fo.position.set(.9,0,-4.1);gp.add(sombraC(fo));
 CT.gF=gravador();CT.gF.scale.setScalar(.5);CT.gF.position.set(.9,.4,-4.05);gp.add(CT.gF);
 CT.chamas=[];for(let i=0;i<22;i++){const s=glowSpr(['#FF8A20','#FFC040','#FF5010'][i%3],.5,0);gp.add(s);CT.chamas.push({s,x:.9+(sr()-.5)*.9,d:sr()})}
 CT.foLuz=new T.PointLight('#FF7A20',0,5,2);CT.foLuz.position.set(.9,.9,-3.7);gp.add(CT.foLuz);
 /* tanque de água e bancada */
 const tq=box(1.2,1.2,1.0,std({color:'#4ab0e0',transparent:true,opacity:.45,roughness:.05,metalness:.2}),-2.6,.6,-4.2,gp);box(1.25,.06,1.05,std({color:'#3a4048',metalness:.6}),-2.6,1.22,-4.2,gp);
 box(1.6,.9,.6,std({color:'#c8ccd2',metalness:.4,roughness:.4}),3.6,.45,-.4,gp);[[3.3,'#3EAA6E'],[3.7,'#E0303A'],[4.0,'#F2C230']].forEach(([x,c])=>{const b=glowSpr(c,.25,.9);b.position.set(x,.95,-.1);gp.add(b)});
 const hemi=new T.HemisphereLight('#e8f0ff','#5a5e66',.8);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.0,v3(3,8,6),v3(0,0,-2),9,2048);
 return{nome:'Laboratório de testes',bg:'#5a6a7e',hemi,sol:lu,expo:.56,realce:{dofB:.22,refl:.22,bloom:.28,lim:.9}}});

/* ---------- CEN-146: avião em raio-x com os gravadores na cauda ---------- */
mkEnv('raioX',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(40,32,16),std({color:'#0E2A50',side:T.BackSide}));gp.add(fundo);
 const gr=new T.GridHelper(80,40,'#3a7ac8','#1e4a80');gr.position.y=-3;gp.add(gr);
 for(let i=0;i<60;i++){const s2=glowSpr(['#9fd0ff','#ffffff'][i%2],.2+sr()*.3,.5);s2.position.set((sr()-.5)*50,(sr()-.2)*20,-15-sr()*15);gp.add(s2)}
 CT.avX=jato();gp.add(CT.avX);CT.avXmats=[];CT.avX.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.material.transparent=true;CT.avXmats.push(m.material)}});
 CT.gX=[-.3,.3].map(z=>{const g=gravador();g.scale.setScalar(.42);g.position.set(-7.4,-.25,z);gp.add(g);return g});
 CT.gXg=glowSpr('#FF8A30',2.2,0);CT.gXg.position.set(-7.4,0,0);gp.add(CT.gXg);
 CT.aneis=[];for(let i=0;i<5;i++){const r=new T.Mesh(new T.TorusGeometry(1.08,.04,8,40),new T.MeshBasicMaterial({color:'#7fe8ff',transparent:true,opacity:0,toneMapped:false}));r.rotation.y=PI/2;gp.add(r);CT.aneis.push(r)}
 CT.puls=[];for(let i=0;i<16;i++){const s=glowSpr('#9fff9a',.5,0);gp.add(s);CT.puls.push({s,k:-1+(i%2)*2,d:i/16})}
 const hemi=new T.HemisphereLight('#c8e0ff','#0a1a3a',.9);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.3,v3(6,10,8),v3(0,0,0),14,2048);
 return{nome:'Avião em raio-x',bg:'#0E2A50',hemi,sol:lu,expo:.7,realce:{dofB:.2,refl:0,bloom:.6,lim:.75}}});

/* ---------- CEN-141: fundo do mar ---------- */
mkEnv('fundo',gp=>{const ch=plane(60,60,bump(std({map:rep(TXC.areia,8,8),color:'#7aa8b8',roughness:.9}),.05),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 const cau=plane(60,60,new T.MeshBasicMaterial({map:rep(TXC.caust,6,6),transparent:true,opacity:.35,blending:T.AdditiveBlending,depthWrite:false}),gp);cau.rotation.x=-PI/2;cau.position.set(0,.02,-10);CT.caust=cau;
 for(let i=0;i<40;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.2+sr()*.6,0),std({color:['#4a5a6a','#5a6a72','#3a4a58'][i%3],roughness:.9,flatShading:true}));r.position.set((sr()-.5)*30,.1,-2-sr()*24);r.scale.y=.6;gp.add(sombraF(r))}
 CT.algas=[];for(let i=0;i<34;i++){const a=new T.Group();const hh=.8+sr()*1.4;for(let k=0;k<5;k++){const s2=new T.Mesh(new T.CylinderGeometry(.04,.06,hh/5,6),std({color:['#2E8A5A','#3EAA6E','#5a8a3a'][i%3],roughness:.8}));s2.position.y=hh/10+k*hh/5;a.add(s2)}a.position.set((sr()-.5)*24,0,-1-sr()*20);gp.add(a);CT.algas.push(a)}
 CT.peixes=[];for(let i=0;i<14;i++){const f=new T.Group();const c=['#F2C230','#E8742A','#9fd0ff'][i%3];const bd=new T.Mesh(new T.SphereGeometry(.14,10,8),std({color:c,roughness:.5}));bd.scale.set(1.6,1,.6);f.add(bd);const tl=new T.Mesh(new T.ConeGeometry(.1,.18,4),std({color:c}));tl.rotation.z=PI/2;tl.position.x=-.28;f.add(tl);f.position.set((sr()-.5)*14,1+sr()*4,-3-sr()*12);gp.add(f);CT.peixes.push({f,v:.3+sr()*.5,y:f.position.y,ph:sr()*7})}
 /* raios de luz lá de cima */
 for(let i=0;i<8;i++){const c=new T.Mesh(new T.CylinderGeometry(.3,1.4,18,12,1,true),new T.MeshBasicMaterial({color:'#9fe0ff',transparent:true,opacity:.07,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));c.position.set(-8+i*2.4+(sr()-.5),8,-6-sr()*10);c.rotation.z=.2;gp.add(c)}
 for(let i=0;i<8;i++){const c=new T.Mesh(new T.CylinderGeometry(.3,1.4,18,12,1,true),new T.MeshBasicMaterial({color:'#9fe0ff',transparent:true,opacity:.07,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));c.position.set((sr()-.5)*14,7,-4-sr()*10);c.rotation.z=(sr()-.5)*.3;gp.add(c)}
 CT.gM=gravador();CT.gM.scale.setScalar(.6);gp.add(CT.gM);
 CT.ondaS=[];for(let i=0;i<4;i++){const r=new T.Mesh(new T.TorusGeometry(1,.03,8,48),new T.MeshBasicMaterial({color:'#9fffe8',transparent:true,opacity:0,toneMapped:false}));r.rotation.x=PI/2;gp.add(r);CT.ondaS.push(r)}
 CT.pisca=glowSpr('#9fffe8',.9,0);gp.add(CT.pisca);
 CT.bF=[];for(let i=0;i<30;i++){const m=new T.Mesh(new T.SphereGeometry(.04+sr()*.05,8,6),std({color:'#e8f8ff',transparent:true,opacity:.6,metalness:.6}));gp.add(m);CT.bF.push({m,x:(sr()-.5)*.8,z:(sr()-.5)*.8,d:sr()})}
 const hemi=new T.HemisphereLight('#5ac0e0','#0a2a3a',.9);gp.add(hemi);const lu=dirL(gp,'#9fe0ff',1.1,v3(3,14,4),v3(0,0,-6),16,2048);
 return{nome:'Fundo do mar',bg:'#11506a',fog:['#11506a',4,34],hemi,sol:lu,expo:.62,realce:{dofB:.3,refl:0,bloom:.3,lim:.85},
  upd(t){CT.caust.material.map.offset.set(t*.02,t*.015);CT.algas.forEach((a,i)=>{a.rotation.z=Math.sin(t*1.2+i)*.12;a.rotation.x=Math.cos(t+i)*.08});CT.peixes.forEach(o=>{o.f.position.x=((o.f.position.x+7+o.v/30)%14)-7;o.f.position.y=o.y+Math.sin(t*1.5+o.ph)*.1})}}});

/* ---------- CEN-155: campo de destroços ao anoitecer (sem vítimas) ---------- */
TXC.terraQ=cvs(512,512,(g,w,h)=>{g.fillStyle='#4a4640';g.fillRect(0,0,w,h);for(let i=0;i<7000;i++){const v=50+sr()*50;g.fillStyle=`rgba(${v},${v-4},${v-10},.45)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let i=0;i<30;i++){g.fillStyle='rgba(20,18,16,.35)';g.beginPath();g.ellipse(sr()*w,sr()*h,20+sr()*50,10+sr()*20,sr()*3,0,7);g.fill()}});
mkEnv('destrocos',gp=>{const ch=plane(80,80,bump(std({map:rep(TXC.terraQ,10,10),roughness:.95}),.05),gp);ch.rotation.x=-PI/2;ch.position.z=-20;
 const met=[std({color:'#8a8e94',metalness:.7,roughness:.4}),std({color:'#5a5e66',metalness:.6,roughness:.5}),std({color:'#c8ccd2',metalness:.5,roughness:.4})];
 for(let i=0;i<70;i++){const t=sr();let m;if(t<.4){m=new T.Mesh(new T.BoxGeometry(.3+sr()*1.4,.05+sr()*.2,.3+sr()*1.0),met[i%3])}else if(t<.75){m=new T.Mesh(new T.CylinderGeometry(.3+sr()*.5,.3+sr()*.5,.6+sr()*1.5,12,1,true,0,PI*(1+sr())),met[i%3]);m.material.side=T.DoubleSide}else{m=new T.Mesh(new T.DodecahedronGeometry(.2+sr()*.5,0),std({color:'#3a3632',roughness:.9,flatShading:true}))}
  const r=2+sr()*20,a=-PI*.9+sr()*PI*.8;m.position.set(Math.cos(a)*r*.9,.1+sr()*.15,Math.sin(a)*r-2);if(Math.hypot(m.position.x-1.6,m.position.z+3.2)<1.6||Math.hypot(m.position.x-2.4,m.position.z+2.4)<1.2)m.position.x+=4;m.rotation.set(sr()*.6,sr()*6,sr()*.6);m.castShadow=m.receiveShadow=true;gp.add(m)}
 CT.fumaca=[];for(let i=0;i<14;i++){const s=glowSpr('#6a6a70',2.5,0);s.material.blending=T.NormalBlending;gp.add(s);CT.fumaca.push({s,x:(sr()-.5)*24,z:-6-sr()*16,d:sr()})}
 CT.gD=gravador();CT.gD.scale.setScalar(.5);CT.gD.position.set(1.6,.05,-3.2);CT.gD.rotation.set(.2,.6,-.15);gp.add(CT.gD);
 CT.gDg=glowSpr('#FF7A20',1.4,0);CT.gDg.position.set(1.6,.3,-3.2);gp.add(CT.gDg);
 CT.lant=new T.SpotLight('#fff4d0',0,14,.22,.45,1);CT.lant.castShadow=true;gp.add(CT.lant,CT.lant.target);CT.lantG=glowSpr('#fff4d0',.6,0);gp.add(CT.lantG);
 const hor=glowSpr('#FF9A5A',30,.5);hor.position.set(0,2,-60);hor.material.fog=false;gp.add(hor);
 const hemi=new T.HemisphereLight('#5a6a9a','#2a2420',.5);gp.add(hemi);const lu=dirL(gp,'#8a9ac8',.6,v3(-10,10,-20),v3(0,0,-3),16,2048);
 return{nome:'Campo de destroços',ceu:'alvorada',fog:['#4a4a5a',6,45],hemi,sol:lu,expo:.82,realce:{dofB:.3,refl:.05,bloom:.6,lim:.7}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{CT.g1.rotation.set(0,0,0);CT.g2.visible=true;CT.g2.scale.setScalar(.7);CT.bala.visible=false;CT.flashI.material.opacity=0;CT.poI.forEach(p=>p.s.material.opacity=0);CT.chamas.forEach(c=>c.s.material.opacity=0);CT.foLuz.intensity=0;CT.foIn.emissiveIntensity=0;
 CT.avXmats.forEach(m=>m.opacity=1);CT.gXg.material.opacity=0;CT.aneis.forEach(r=>r.material.opacity=0);CT.puls.forEach(p=>p.s.material.opacity=0);
 CT.gM.position.set(0,.12,-2);CT.gM.rotation.set(0,.6,0);CT.ondaS.forEach(r=>r.material.opacity=0);CT.pisca.material.opacity=0;CT.bF.forEach(b=>b.m.visible=false);
 CT.lant.intensity=0;CT.lantG.material.opacity=0;CT.gDg.material.opacity=0;CT.gD.userData.lar.emissiveIntensity=.05};
const fum=t=>CT.fumaca.forEach(f=>{const k=(t*.08+f.d)%1;f.s.position.set(f.x+k*2,.5+k*6,f.z);f.s.material.opacity=.45*Math.sin(k*PI);f.s.scale.setScalar(2+k*4)});
const vX=(k)=>CT.avXmats.forEach(m=>m.opacity=k);
Object.assign(FX,{
 limpa:{s(){reset()}},
 gira:{s(){reset();CT.g2.visible=!!SH.duas},u(t){CT.g1.rotation.y=t*.6}},
 duas:{s(){reset()},u(t){CT.g1.rotation.y=.3;const k=CV.V11.f(cl01((t-.25)/.4));CT.g2.scale.setScalar(.7*Math.max(.001,k))}},
 ondas:{s(){reset()},u(t){vX(.4);CT.gXg.material.opacity=.5+.2*Math.sin(t*6);CT.aneis.forEach((r,i)=>{const k=(t*.45+i/5)%1;r.position.x=lp(7,-7,CV.V05.f(k));r.material.opacity=Math.sin(k*PI)*.9})}},
 dados:{s(){reset()},u(t){vX(.4);CT.gXg.material.opacity=.5+.2*Math.sin(t*6);CT.puls.forEach(p=>{const k=(t*.5+p.d)%1;const a=v3(-1.5,-.3,p.k*7),b=v3(-7.4,0,0);p.s.position.copy(a.lerp(b,CV.V05.f(k)));p.s.material.opacity=Math.sin(k*PI)})}},
 transp:{s(){reset()},u(t){vX(lp(1,.22,CV.V05.f(cl01((t-.2)/.9))));CT.gXg.material.opacity=CV.V11.f(cl01((t-.7)/.5))*(.7+.2*Math.sin(t*6))}},
 cauda:{s(){reset()},u(t){vX(.22);CT.gXg.material.opacity=.7+.25*Math.sin(t*6)}},
 canhao:{s(){reset();CT.g2.visible=false},u(t){const t0=tR('tiro'),k=cl01((t-t0)/.22);CT.bala.visible=t>=t0;const hit=t>=t0+.22;
  if(!hit){CT.bala.position.set(lp(-1.4,2.6,CV.V08.f(k)),1.0,-2.2);CT.bala.rotation.set(0,0,0)}else{const q=cl01((t-t0-.22)/.7);CT.bala.position.set(2.6-CV.V09.f(q)*.9,lp(1.0,.15,CV.V05.f(q)),-2.2);CT.bala.rotation.z=q*2.4}
  CT.flashI.material.opacity=hit?Math.max(0,1-(t-t0-.22)*3):0;CT.poI.forEach(p=>{const q=t-t0-.22;if(q<0)return;p.s.position.set(2.7-q*p.v*.8,1.0+Math.sin(p.a)*q*p.v*.6,-2.2+Math.cos(p.a)*q*p.v*.6);p.s.material.opacity=Math.max(0,.6-q*.5)})}},
 fogo:{s(){reset()},u(t){const k=CV.V11.f(cl01((t-.1)/.5));CT.foLuz.intensity=k*(2.2+.8*Math.sin(t*17));CT.chamas.forEach(c=>{const q=(t*.9+c.d)%1;c.s.position.set(c.x*.8+.18,.4+q*.85,-4.3+c.d*.7);c.s.material.opacity=k*Math.sin(q*PI)*.9;c.s.scale.setScalar(.6-.3*q)});CT.gF.userData.lar.emissiveIntensity=.08+k*.25;CT.foIn.emissiveIntensity=k*(.5+.2*Math.sin(t*13))}},
 cai:{s(){reset()},u(t){const k=CV.V08.f(cl01((t-.1)/1.4));CT.gM.position.y=lp(4,.12,k);CT.gM.rotation.z=lp(1.2,0,k);CT.bF.forEach(b=>{b.m.visible=true;const q=(t*.6+b.d)%1;b.m.position.set(b.x,CT.gM.position.y+.3+q*2.5,-2+b.z)})}},
 apito:{s(){reset()},u(t){CT.ondaS.forEach((r,i)=>{const k=(t*.6+i/4)%1;r.position.set(.4,.3,-2);r.scale.setScalar(.3+k*3.5);r.material.opacity=(1-k)*.9});CT.pisca.position.set(.4,.4,-2);CT.pisca.material.opacity=(Math.floor(t*2)%2===0)?1:.15}},
 lanterna:{s(){reset()},u(t){fum(t);const L=CB('lia'),o=v3(L?L.x+.25:-.8,1.25,L?L.z+.1:0);CT.lant.position.copy(o);CT.lantG.position.copy(o);CT.lantG.material.opacity=.9;CT.lant.intensity=6;
  const ach=tR('acha'),k=CV.V07.f(cl01((t-ach+.9)/.9)),sw=t<ach-.9?Math.sin(t*1.6)*2.5-1:lp(Math.sin((ach-.9)*1.6)*2.5-1,1.6,k);CT.lant.target.position.set(sw,0,lp(-5,-3.2,k));const f=cl01((t-ach)/.4);CT.gDg.material.opacity=f*(.8+.2*Math.sin(t*8));CT.gD.userData.lar.emissiveIntensity=.05+f*.6}},
 achou:{s(){reset()},u(t){fum(t);const L=CB('lia'),o=v3(L?L.x+.25:-.8,1.25,L?L.z+.1:0);CT.lant.position.copy(o);CT.lantG.position.copy(o);CT.lantG.material.opacity=L?.9:0;CT.lant.intensity=L?6:0;CT.lant.target.position.set(1.6,0,-3.2);CT.gDg.material.opacity=.85+.15*Math.sin(t*8);CT.gD.userData.lar.emissiveIntensity=.65}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
