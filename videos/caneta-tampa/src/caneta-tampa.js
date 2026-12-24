/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O furinho na tampa da caneta (biblioteca: CEN-137 sala de aula, CEN-138 garganta em corte, CEN-144 vitrine de tampas) =================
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

/* ================= Cenários do roteiro 41 "O furinho na tampa da caneta": CEN-137 sala de aula, CEN-138 garganta em corte, CEN-144 vitrine de tampas ================= */
const sombraC=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.taco=cvs(512,512,(g,w,h)=>{for(let y=0;y<8;y++)for(let x=0;x<4;x++){const v=sr()*30;g.fillStyle=`rgb(${170+v},${118+v*.7},${70+v*.4})`;g.fillRect(x*128+(y%2)*64,y*64,128,64);g.strokeStyle='rgba(60,30,10,.5)';g.lineWidth=3;g.strokeRect(x*128+(y%2)*64,y*64,128,64)}
 for(let i=0;i<600;i++){g.strokeStyle='rgba(90,50,20,.18)';g.lineWidth=1;g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);g.lineTo(x+30,y+sr()*3);g.stroke()}});
TXC.paredeSala=cvs(512,512,(g,w,h)=>{g.fillStyle='#F2DFA6';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){g.fillStyle=`rgba(${200+sr()*55},${170+sr()*40},90,.08)`;g.fillRect(sr()*w,sr()*h,3,3)}g.fillStyle='#7FB8A8';g.fillRect(0,h*.62,w,h*.38);g.fillStyle='#5E9888';g.fillRect(0,h*.62,w,10)});
TXC.lousa=cvs(512,256,(g,w,h)=>{g.fillStyle='#2E5A44';g.fillRect(0,0,w,h);for(let i=0;i<40;i++){g.strokeStyle=`rgba(255,255,255,${.04+sr()*.06})`;g.lineWidth=10+sr()*20;g.beginPath();g.moveTo(sr()*w,sr()*h);g.lineTo(sr()*w,sr()*h);g.stroke()}
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=4;g.beginPath();g.arc(140,120,50,0,7);g.stroke();g.beginPath();g.moveTo(260,170);g.lineTo(320,70);g.lineTo(380,170);g.closePath();g.stroke();g.strokeRect(410,80,70,70)});
TXC.livros=cvs(512,256,(g,w,h)=>{g.fillStyle='#6a4a2a';g.fillRect(0,0,w,h);for(let r=0;r<3;r++){let x=6;while(x<w-10){const bw=12+sr()*18,bh=50+sr()*24;g.fillStyle=['#E0303A','#2F6FB0','#F2C230','#3EAA6E','#E86A9A','#8a5ad0'][Math.floor(sr()*6)];g.fillRect(x,r*85+80-bh,bw,bh);g.fillStyle='rgba(255,255,255,.3)';g.fillRect(x+3,r*85+80-bh+8,bw-6,4);x+=bw+2}g.fillStyle='#4a3018';g.fillRect(0,r*85+80,w,6)}});
TXC.pinkTubo=cvs(256,512,(g,w,h)=>{g.fillStyle='#F2A8B4';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=40){g.fillStyle='#F7C8D0';g.fillRect(0,y,w,16);g.fillStyle='rgba(180,70,90,.35)';g.fillRect(0,y+16,w,3)}for(let i=0;i<400;i++){g.fillStyle=`rgba(200,90,110,${sr()*.15})`;g.beginPath();g.arc(sr()*w,sr()*h,2+sr()*4,0,7);g.fill()}});
/* ---------- caneta 3D genérica (sem marca): corpo transparente, carga azul, tampa com furinho na ponta e furinho do lado ---------- */
function caneta(cor){const c=new T.Group();const corpo=new T.Mesh(new T.CylinderGeometry(.06,.06,1.1,6),std({color:'#dceaf6',transparent:true,opacity:.45,roughness:.05,metalness:.1}));corpo.position.y=.55;c.add(corpo);
 const carga=cyl(.03,.03,1.0,std({color:cor,roughness:.4}),0,.6,0,c,10);c.userData.carga=carga;
 const tinta=cyl(.034,.034,.6,std({color:'#1a3aa0',emissive:'#1a3aa0',emissiveIntensity:.4}),0,.8,0,c,10);c.userData.tinta=tinta;
 const pont=new T.Mesh(new T.ConeGeometry(.06,.16,6),std({color:'#e8eef4',transparent:true,opacity:.6}));pont.rotation.x=PI;pont.position.y=-.08;c.add(pont);cyl(.008,.008,.06,std({color:'#c9a66a',metalness:.9}),0,-.18,0,c,8);
 const fim=cyl(.055,.055,.08,std({color:cor,roughness:.4}),0,1.12,0,c,12);
 const furoL=new T.Mesh(new T.CircleGeometry(.012,12),new T.MeshBasicMaterial({color:'#1a1a22'}));furoL.position.set(0,.98,.058);c.add(furoL);c.userData.furoL=furoL;
 const tp=new T.Group();cyl(.075,.075,.42,std({color:cor,roughness:.35}),0,0,0,tp,16);const top=new T.Mesh(new T.SphereGeometry(.075,16,8,0,PI*2,0,PI/2),std({color:cor,roughness:.35}));top.position.y=.21;tp.add(top);
 box(.03,.36,.04,std({color:cor,roughness:.35}),0,-.02,.09,tp);const furo=new T.Mesh(new T.CircleGeometry(.022,14),new T.MeshBasicMaterial({color:'#100c10'}));furo.rotation.x=-PI/2;furo.position.y=.287;tp.add(furo);tp.userData.furo=furo;
 const fg=glowSpr('#9fe0ff',.2,0);fg.position.y=.3;tp.add(fg);tp.userData.fg=fg;tp.rotation.x=PI;tp.position.y=-.05;c.add(tp);c.userData.tampa=tp;return sombraC(c)}
/* tampa solta (para a garganta e a vitrine) */
function tampa(cor,s=1){const tp=new T.Group();cyl(.075,.075,.42,std({color:cor,roughness:.35}),0,0,0,tp,16);const top=new T.Mesh(new T.SphereGeometry(.075,16,8,0,PI*2,0,PI/2),std({color:cor,roughness:.35}));top.position.y=.21;tp.add(top);
 box(.03,.36,.04,std({color:cor,roughness:.35}),0,-.02,.09,tp);const furo=new T.Mesh(new T.CircleGeometry(.024,14),new T.MeshBasicMaterial({color:'#100c10'}));furo.rotation.x=-PI/2;furo.position.y=.287;tp.add(furo);tp.userData.furo=furo;
 const fg=glowSpr('#9fe0ff',.25,0);fg.position.y=.31;tp.add(fg);tp.userData.fg=fg;tp.scale.setScalar(s);return sombraC(tp)}

/* ---------- CEN-137: sala de aula ---------- */
mkEnv('sala',gp=>{const W=8,D=8,H=3.2;
 const ch=plane(W,D,bump(std({map:rep(TXC.taco,3,3),roughness:.45}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-D/2+2;
 const pm=std({map:rep(TXC.paredeSala,2,1),roughness:.8});const fu=plane(W,H,pm,gp);fu.position.set(0,H/2,-D+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pm,gp);w.rotation.y=r;w.position.set(x,H/2,-D/2+2)});const te=plane(W,D,std({color:'#f4f0e6'}),gp);te.rotation.x=PI/2;te.position.set(0,H,-D/2+2);
 /* lousa e moldura */
 box(3.4,1.4,.06,std({color:'#8a5a32',roughness:.6}),0,1.75,-D+2.05,gp);const lz=plane(3.2,1.25,std({map:TXC.lousa,roughness:.9}),gp);lz.position.set(0,1.75,-D+2.1);box(3.4,.06,.14,std({color:'#8a5a32'}),0,1.02,-D+2.12,gp);
 /* relógio sem números */
 const rel=new T.Group();cyl(.25,.25,.05,std({color:'#ffffff'}),0,0,0,rel,32).rotation.x=PI/2;const ar=new T.Mesh(new T.TorusGeometry(.25,.03,8,32),std({color:'#E0303A'}));rel.add(ar);box(.02,.16,.01,std({color:'#231819'}),0,.06,.03,rel);box(.12,.02,.01,std({color:'#231819'}),.05,0,.03,rel);rel.position.set(2.4,2.6,-D+2.06);gp.add(rel);
 /* janelas com sol na parede esquerda (luz recortada no chão) */
 [-3.2,-1.2,.8].forEach(z=>{const j=plane(1.2,1.3,new T.MeshBasicMaterial({color:'#bfe4ff'}),gp);j.rotation.y=PI/2;j.position.set(-W/2+.02,1.8,z);[[0,.68],[0,-.68]].forEach(([a,b])=>box(.08,.08,1.36,std({color:'#ffffff'}),-W/2+.05,1.8+b,z,gp));box(.08,1.4,.08,std({color:'#ffffff'}),-W/2+.05,1.8,z,gp);box(.2,.06,1.4,std({color:'#ffffff'}),-W/2+.1,1.12,z,gp)});
 /* estante de livros, plantas, mochilas */
 const est=box(.4,1.6,1.6,std({map:TXC.livros,roughness:.7}),W/2-.22,.8,-3.6,gp);
 [[W/2-.4,-1.6],[-W/2+.4,-5.2]].forEach(([x,z])=>{cyl(.18,.14,.3,std({color:'#C8602C'}),x,.15,z,gp,12);for(let i=0;i<6;i++){const f=new T.Mesh(new T.SphereGeometry(.16,8,6),std({color:'#3E8A3A'}));f.position.set(x+(sr()-.5)*.2,.4+sr()*.3,z+(sr()-.5)*.2);gp.add(f)}});
 /* carteiras em fileiras */
 const mad=std({map:rep(TXC.madeira,1,1),color:'#c8905a',roughness:.5}),fer=std({color:'#3a3f4a',metalness:.6,roughness:.4});CT.mesas=[];
 for(let r=0;r<3;r++)for(let c=0;c<3;c++){const m=new T.Group();box(.9,.05,.55,mad,0,.74,0,m);[[-.4,-.24],[.4,-.24],[-.4,.24],[.4,.24]].forEach(([x,z])=>cyl(.02,.02,.72,fer,x,.36,z,m,6));
  const cad=new T.Group();box(.45,.04,.42,mad,0,.45,0,cad);box(.45,.4,.04,mad,0,.7,-.22,cad);[[-.2,-.2],[.2,-.2],[-.2,.2],[.2,.2]].forEach(([x,z])=>cyl(.015,.015,.45,fer,x,.22,z,cad,6));cad.position.z=-.55;m.add(cad);
  m.position.set(-1.8+c*1.8,0,-1.4-r*1.6);gp.add(sombraC(m));CT.mesas.push(m)}
 [[-2.4,-1.0,'#E0303A'],[1.2,-2.6,'#2F6FB0'],[-.6,-4.2,'#F2C230']].forEach(([x,z,c])=>{box(.32,.36,.18,std({color:c,roughness:.6}),x,.18,z,gp)});
 /* caneta 3D na carteira do Téo (frente, centro) */
 CT.can=caneta('#2F5E9E');CT.can.rotation.z=PI/2;CT.can.rotation.y=.4;CT.can.scale.setScalar(.3);CT.can.position.set(.15,.79,-1.35);gp.add(CT.can);
 const caderno=box(.34,.02,.26,std({color:'#f4f0e6'}),-.2,.775,-1.45,gp);caderno.rotation.y=.2;
 const sun=new T.SpotLight('#fff0c8',2.2,14,.55,.5,1.2);sun.position.set(-6,3.6,-1.5);sun.target.position.set(.5,0,-2.5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);gp.add(sun,sun.target);
 const hemi=new T.HemisphereLight('#fff6ea','#8a6a4a',.75);gp.add(hemi);const lu=dirL(gp,'#fff4e0',.9,v3(3,6,6),v3(0,0,-2),8,2048);
 return{nome:'Sala de aula',bg:'#cfe6ff',hemi,sol:lu,expo:.62,realce:{dofB:.2,refl:.08,bloom:.35,lim:.85}}});

/* ---------- CEN-138: garganta em corte (cartunesca, sem nada assustador) ---------- */
mkEnv('garganta',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(25,32,16),std({color:'#2a2f5a',side:T.BackSide}));gp.add(fundo);
 for(let i=0;i<60;i++){const s2=glowSpr(['#ff9fb4','#9fd0ff','#ffffff'][i%3],.15+sr()*.25,.5);s2.position.set((sr()-.5)*14,(sr()-.5)*12,-6-sr()*8);gp.add(s2)}
 /* tubo cortado ao meio (meia-cana) com anéis */
 const tubo=new T.Mesh(new T.CylinderGeometry(.55,.55,5,40,1,true,PI*.5,PI),bump(std({map:rep(TXC.pinkTubo,2,2),roughness:.5,side:T.DoubleSide}),.04));tubo.position.set(0,1.2,-1.5);gp.add(tubo);
 for(let y=-1.1;y<3.6;y+=.34){const an=new T.Mesh(new T.TorusGeometry(.56,.04,8,32,PI),std({color:'#F7C8D0',roughness:.5}));an.rotation.set(PI/2,0,PI);an.position.set(0,y,-1.5);gp.add(an)}
 const borda=std({color:'#E08898',roughness:.5});[-1,1].forEach(k=>box(.12,5,.12,borda,k*.55,1.2,-1.5,gp));
 /* a tampa (com e sem furo) */
 CT.tp=tampa('#2F5E9E',1.9);CT.tp.position.set(0,1.0,-1.6);gp.add(CT.tp);
 CT.bol=[];for(let i=0;i<40;i++){const m=new T.Mesh(new T.SphereGeometry(.035,8,6),std({color:'#ffffff',emissive:'#bfe8ff',emissiveIntensity:.7}));gp.add(m);CT.bol.push({m,d:sr(),x:(sr()-.5)*.7,z:-1.5+(sr()-.5)*.4})}
 const pl=new T.PointLight('#ffd0d8',1.4,6,2);pl.position.set(0,2,0);gp.add(pl);
 const hemi=new T.HemisphereLight('#fff0f4','#3a2a4a',.8);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.0,v3(2,5,6),v3(0,1,-1.5),6,2048);
 return{nome:'Garganta em corte',bg:'#2a2f5a',hemi,sol:lu,expo:.7,realce:{dofB:.2,refl:0,bloom:.45,lim:.8}}});

/* ---------- CEN-144: vitrine de tampas girando ---------- */
mkEnv('tampas',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(25,32,16),std({color:'#1c2a5a',side:T.BackSide}));gp.add(fundo);
 for(let i=0;i<90;i++){const s2=glowSpr(['#ffd27a','#9fd0ff','#ff9fd0','#ffffff'][i%4],.2+sr()*.3,.5);s2.position.set((sr()-.5)*16,(sr()-.5)*14,-5-sr()*8);gp.add(s2)}
 const ped=cyl(.9,1.0,.3,std({color:'#f4f0e6',roughness:.3,metalness:.2}),0,-.15,-1.5,gp,40);
 CT.tps=[];const cores=['#E0303A','#2F6FB0','#3EAA6E','#F2C230','#8a5ad0','#231819','#E86A9A'];
 cores.forEach((c,i)=>{const t=tampa(c,2.4);const a=i/cores.length*PI*2;t.position.set(Math.cos(a)*1.15,.9+Math.sin(i*1.7)*.35,-1.8+Math.sin(a)*.8);gp.add(t);CT.tps.push(t)});
 CT.tpHero=tampa('#2F6FB0',3.2);CT.tpHero.position.set(0,.45,-1.5);gp.add(CT.tpHero);
 const sp=new T.SpotLight('#ffffff',3,10,.5,.5,1);sp.position.set(0,5,1);sp.target.position.set(0,0,-1.5);gp.add(sp,sp.target);
 const hemi=new T.HemisphereLight('#c8d8ff','#1a1d3a',.7);gp.add(hemi);const lu=dirL(gp,'#ffffff',1.0,v3(3,5,6),v3(0,0,-1.5),6,2048);
 return{nome:'Vitrine de tampas',bg:'#1c2a5a',hemi,sol:lu,expo:.7,realce:{dofB:.25,refl:.1,bloom:.5,lim:.75}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{CT.can.userData.tampa.userData.fg.material.opacity=0;CT.tp.userData.furo.visible=true;CT.tp.userData.fg.material.opacity=0;CT.tp.position.y=1.0;CT.tp.rotation.set(0,0,0);CT.bol.forEach(b=>b.m.visible=false);
 CT.tpHero.userData.fg.material.opacity=0;CT.can.userData.tinta.position.y=.8;CT.can.userData.tinta.scale.y=1};
Object.assign(FX,{
 limpa:{s(){reset()}},
 furoCan:{s(){reset()},u(t){CT.can.userData.tampa.userData.fg.material.opacity=.5+.4*Math.sin(t*6)}},
 heroi:{s(){reset()},u(t){const k=CV.V11.f(cl01((t-.2)/.6));CT.tpHero.rotation.y=t*.8;CT.tpHero.rotation.z=.25;CT.tpHero.userData.fg.material.opacity=k*(.6+.3*Math.sin(t*6));CT.tps.forEach((p,i)=>{p.visible=false})}},
 todas:{s(){reset()},u(t){CT.tpHero.visible=false;CT.tps.forEach((p,i)=>{p.visible=true;p.rotation.y=t*(.8+i*.1);p.rotation.z=.3*Math.sin(t+i);p.position.y=.9+Math.sin(i*1.7)*.4+.08*Math.sin(t*2+i);p.userData.fg.material.opacity=.4+.3*Math.sin(t*5+i)})}},
 cai:{s(){reset()},u(t){const k=CV.V08.f(cl01((t-.15)/.6));CT.tp.position.y=lp(3.4,1.0,k);CT.tp.rotation.z=lp(1.2,0,k);CT.tp.rotation.x=lp(.6,0,k)}},
 trava:{s(){reset();CT.tp.userData.furo.visible=false},u(t){CT.bol.forEach(b=>{b.m.visible=true;const k=(t*.6+b.d)%1;const y=lp(-1.0,.45,CV.V05.f(Math.min(1,k*1.4)));b.m.position.set(b.x*(1-.3*Math.min(1,k*1.4)),y+Math.sin(t*9+b.d*20)*.02,b.z)})}},
 passa:{s(){reset()},u(t){CT.tp.userData.fg.material.opacity=.6;CT.bol.forEach((b,i)=>{b.m.visible=true;const k=(t*.5+b.d)%1;let x,y;if(k<.45){const q=CV.V05.f(k/.45);x=lp(b.x,0,q);y=lp(-1.0,.95,q)}else{const q=CV.V05.f((k-.45)/.55);x=lp(0,b.x*.8,q);y=lp(1.6,3.4,q)}if(k>=.45&&k<.5)y=lp(.95,1.6,(k-.45)/.05);b.m.position.set(x,y,b.z)})}},
 tinta:{s(){reset()},u(t){const k=CV.V05.f(cl01(t/Math.max(.6,SH.dur)));CT.can.userData.tinta.scale.y=lp(1,.8,k);CT.can.userData.tinta.position.y=lp(.8,.74,k)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
