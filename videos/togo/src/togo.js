/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O cachorro que salvou uma cidade (roteiro 46; biblioteca: CEN-130 praça da estação, CEN-150 cidadezinha gelada, CEN-151 mar congelado e trilha de neve) =================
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
/* ================= Cenários do roteiro 46 "O cachorro que salvou uma cidade": CEN-130 praça da estação (estátua), CEN-150 cidadezinha gelada, CEN-151 mar congelado e trilha de neve ================= */
const sombraK=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.pedras=cvs(512,512,(g,w,h)=>{g.fillStyle='#8a8478';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<16;x++){const v=sr()*40;g.fillStyle=`rgb(${130+v},${124+v},${112+v})`;g.beginPath();g.roundRect(x*32+(y%2)*16+2,y*32+2,28,28,6);g.fill()}});
TXC.tijoloK=cvs(512,512,(g,w,h)=>{g.fillStyle='#d8c8b0';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=0;x<8;x++){const v=sr()*30;g.fillStyle=`rgb(${170+v},${90+v*.5},${60+v*.4})`;g.fillRect(x*64+(y%2)*32+3,y*32+3,58,26)}});
TXC.neve=cvs(512,512,(g,w,h)=>{g.fillStyle='#EEF2F8';g.fillRect(0,0,w,h);for(let i=0;i<4000;i++){const v=sr()*20;g.fillStyle=`rgba(${200+v},${210+v},${230+v},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let i=0;i<30;i++){g.fillStyle='rgba(180,195,220,.3)';g.beginPath();g.ellipse(sr()*w,sr()*h,20+sr()*50,6+sr()*14,sr()*3,0,7);g.fill()}});
TXC.gelo=cvs(512,512,(g,w,h)=>{g.fillStyle='#BFD6EA';g.fillRect(0,0,w,h);for(let i=0;i<60;i++){g.fillStyle=`rgba(${230+sr()*25},${240},${255},.35)`;g.beginPath();g.ellipse(sr()*w,sr()*h,30+sr()*80,8+sr()*20,sr()*3,0,7);g.fill()}g.strokeStyle='rgba(90,130,170,.35)';g.lineWidth=2;for(let i=0;i<30;i++){g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=(sr()-.5)*80;y+=(sr()-.5)*80;g.lineTo(x,y)}g.stroke()}});
TXC.tabua=cvs(256,256,(g,w,h)=>{for(let y=0;y<8;y++){const v=sr()*25;g.fillStyle=`rgb(${120+v},${80+v},${46+v})`;g.fillRect(0,y*32,w,30);g.fillStyle='rgba(40,25,10,.5)';g.fillRect(0,y*32+30,w,2)}});
const pinheiro=(gp,x,z,h,neve)=>{const g=new T.Group();cyl(.08,.12,h*.3,std({color:'#4a3220'}),0,h*.15,0,g,6);for(let k=0;k<3;k++){const c=new T.Mesh(new T.ConeGeometry(h*(.34-k*.08),h*.42,8),std({color:'#1E4A34',roughness:.9}));c.position.y=h*(.32+k*.22);g.add(c);if(neve){const n=new T.Mesh(new T.ConeGeometry(h*(.2-k*.05),h*.18,8),std({color:'#F2F6FC',roughness:.7}));n.position.y=h*(.46+k*.22);g.add(n)}}g.position.set(x,0,z);gp.add(sombraK(g));return g};
/* trenó de madeira com a caixa do remédio */
const treno=()=>{const g=new T.Group(),m=std({map:TXC.tabua,roughness:.8}),f=std({color:'#3a2e26',metalness:.4,roughness:.5});
 [-.22,.22].forEach(z=>{box(1.3,.04,.05,f,0,.03,z,g);const p=cyl(.05,.05,.05,f,.66,.08,z,g,8);});box(1.0,.05,.5,m,-.05,.25,0,g);[-.45,.35].forEach(x=>[-.22,.22].forEach(z=>box(.05,.22,.05,m,x,.13,z,g)));
 box(.05,.5,.5,m,-.55,.5,0,g);const cx=new T.Mesh(new T.BoxGeometry(.4,.26,.34),std({color:'#C8302C',roughness:.6}));cx.position.set(-.05,.41,0);g.add(cx);box(.42,.04,.36,std({color:'#F2EEE6'}),-.05,.5,0,g);g.userData.cx=cx;return sombraK(g)};
const linha=(cor)=>{const m=new T.Mesh(new T.BoxGeometry(1,.025,.025),std({color:cor||'#C8302C'}));return m};
const neveCai=(gp,n,dx,cor)=>{const nv=new T.BufferGeometry();const P=[];for(let i=0;i<n;i++)P.push((sr()-.5)*30,sr()*10,(sr()-.5)*30-4);nv.setAttribute('position',new T.Float32BufferAttribute(P,3));const pts=new T.Points(nv,new T.PointsMaterial({color:cor||'#ffffff',size:.07,transparent:true,opacity:.9}));gp.add(pts);
 return t=>{const a=nv.attributes.position;for(let i=0;i<a.count;i++){let y=a.getY(i)-.03,x=a.getX(i)+dx;if(y<0)y+=10;if(x>15)x-=30;a.setY(i,y);a.setX(i,x)}a.needsUpdate=true}};

/* ---------- CEN-130: praça da estação (com a estátua do cachorro) ---------- */
mkEnv('praca',gp=>{const ch=plane(80,80,std({map:rep(TXC.pedras,16,16),roughness:.9}),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 /* fachada da estação ao fundo */
 const fa=box(16,6,3,std({map:rep(TXC.tijoloK,4,2),roughness:.8}),0,3,-14,gp);const tt=new T.Mesh(new T.ConeGeometry(9.5,2.4,4),std({color:'#5a3a2a',roughness:.7}));tt.rotation.y=PI/4;tt.scale.z=.3;tt.position.set(0,7.2,-14);gp.add(tt);
 for(let i=0;i<5;i++){box(1.6,2.6,.1,std({color:'#3a2a1a'}),-6+i*3,1.3,-12.45,gp);const a=new T.Mesh(new T.CircleGeometry(.8,20,0,PI),std({color:'#6a8aa8',roughness:.1}));a.position.set(-6+i*3,2.6,-12.44);gp.add(a)}
 const rel=new T.Group();cyl(.8,.8,.1,std({color:'#f4f0e6'}),0,0,0,rel,32).rotation.x=PI/2;rel.add(new T.Mesh(new T.TorusGeometry(.8,.08,8,32),std({color:'#2a2a2a'})));box(.05,.5,.02,std({color:'#231819'}),0,.22,.07,rel);box(.4,.05,.02,std({color:'#231819'}),.17,0,.07,rel);rel.position.set(0,5.2,-12.4);gp.add(rel);
 /* prédios, árvores, canteiros de flores, postes */
 [-1,1].forEach(k=>{for(let i=0;i<4;i++){const h=4+sr()*4;box(5,h,5,std({map:rep(TXC.tijoloK,1,h/4),color:['#f0e8d8','#e0d0b8','#d8e0e8'][i%3],roughness:.85}),k*13,h/2,-6+i*6,gp)}
  for(let i=0;i<3;i++){const g2=new T.Group();cyl(.12,.16,1.8,std({color:'#6a4a2e'}),0,.9,0,g2,8);for(let j=0;j<4;j++){const f=new T.Mesh(new T.IcosahedronGeometry(.8,0),std({color:['#4E8A3A','#3E7A30','#5E9A48'][j%3],roughness:.9,flatShading:true}));f.position.set((sr()-.5)*1.2,2.2+sr()*.6,(sr()-.5)*1.2);g2.add(f)}g2.position.set(k*7.5,0,-2-i*4);gp.add(sombraK(g2))}
  const ct=box(2.4,.3,1.0,std({color:'#8a7a68'}),k*4,.15,1.5,gp);for(let j=0;j<10;j++){const fl=new T.Mesh(new T.SphereGeometry(.09,8,6),std({color:['#E0303A','#F2C230','#F28CB0'][j%3]}));fl.position.set(k*4-1+j*.22,.38,1.5+(sr()-.5)*.6);gp.add(fl)}
  cyl(.05,.05,3,std({color:'#2a2a2a'}),k*5.5,1.5,-6,gp,8);const gl=glowSpr('#ffe0a0',.6,.6);gl.position.set(k*5.5,3.1,-6);gp.add(gl)});
 /* pedestal da estátua */
 CT.ped=new T.Group();box(1.6,1.0,1.0,std({color:'#b8b0a0',roughness:.6}),0,.5,0,CT.ped);box(1.8,.12,1.2,std({color:'#a8a090'}),0,1.04,0,CT.ped);CT.ped.position.set(0,0,-3);gp.add(sombraK(CT.ped));
 CT.passantes=[];
 const hemi=new T.HemisphereLight('#fff2dc','#6a5a4a',.8);gp.add(hemi);const lu=dirL(gp,'#ffe0b0',1.8,v3(10,12,8),v3(0,0,-4),24,2048);
 return{nome:'Praça da estação',ceu:'dia',bg:'#f0d8b0',fog:['#f0dcc0',30,140],hemi,sol:lu,expo:.6,realce:{dofB:.25,refl:.15,bloom:.4,lim:.82}}});

/* ---------- CEN-150: cidadezinha gelada (noite com nevasca / amanhecer) ---------- */
const cidade=(am)=>gp=>{const ch=plane(80,80,bump(std({map:rep(TXC.neve,12,12),roughness:.5,color:am?'#ffffff':'#c8d0e8'}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 const mad=std({map:rep(TXC.tabua,2,2),roughness:.85}),nv=std({color:'#F4F8FF',roughness:.6}),jan=std({color:'#FFD27A',emissive:'#FFB040',emissiveIntensity:am?.6:1.4});CT.fum=[];
 [[-4.5,-5,0],[-1,-7,.2],[3,-5.5,-.1],[6.5,-8,.1],[-7.5,-9,0],[1.5,-11,.3],[-3.5,-12,-.2],[8,-12.5,0]].forEach(([x,z,r],i)=>{const g=new T.Group();const w=2.2+sr()*.8,h=1.8+sr()*.5;box(w,h,2,mad,0,h/2,0,g);
  const tl=new T.Mesh(new T.CylinderGeometry(.01,1.5,1,4,1),nv);tl.rotation.y=PI/4;tl.scale.set(w*.72,1.1,1.5);tl.position.y=h+.5;g.add(tl);
  [-w*.25,w*.25].forEach(dx=>{const j=box(.45,.5,.04,jan,dx,h*.55,1.01,g);const lz=glowSpr('#FFC060',.9,am?.3:.6);lz.position.set(dx,h*.55,1.2);g.add(lz)});box(.5,.9,.04,std({color:'#4a2e1a'}),0,.45,1.01,g);
  const cm=box(.3,.8,.3,std({color:'#6a5a50'}),w*.3,h+.8,-.3,g);g.position.set(x,0,z);g.rotation.y=r;gp.add(sombraK(g));
  for(let k=0;k<5;k++){const f=glowSpr(am?'#d8d0c8':'#8a90a8',.6,.5);f.material.blending=T.NormalBlending;gp.add(f);CT.fum.push({f,x:x+Math.cos(r)*w*.3,z:z-.3,y:h+1.3,d:k/5})}
  if(!am&&i<4){const pl=new T.PointLight('#FFB060',.8,6,2);pl.position.set(x,1.2,z+1.6);gp.add(pl)}});
 for(let i=0;i<26;i++){const a=sr()*PI*2,r=12+sr()*14;pinheiro(gp,Math.cos(a)*r,Math.sin(a)*r-8,2.5+sr()*2.5,true)}
 /* avião antigo de duas asas coberto de gelo */
 const av=new T.Group(),gm=std({color:'#5E7A5A',roughness:.5}),gm2=std({color:'#3a4a3a',roughness:.5});const fu=cyl(.35,.18,3.2,gm,0,0,0,av,12);fu.rotation.z=PI/2;
 box(1.0,.06,5,gm,.5,.55,0,av);box(1.0,.06,5,gm,.5,-.3,0,av);[-1.8,1.8].forEach(z=>box(.06,.85,.06,gm2,.5,.12,z,av));box(.6,.5,.05,gm,-1.5,.35,0,av);box(.6,.05,1.6,gm,-1.5,.05,0,av);
 const he=box(.08,1.2,.14,std({color:'#5a4a3a'}),1.68,0,0,av);[-1.2,1.2].forEach(z=>{const r=cyl(.22,.22,.12,std({color:'#2a2a2a'}),.5,-.75,z*.4,av,12);r.rotation.x=PI/2});
 for(let i=0;i<14;i++){const ic=new T.Mesh(new T.ConeGeometry(.04,.25,5),std({color:'#e8f4ff',roughness:.1,transparent:true,opacity:.8}));ic.rotation.x=PI;ic.position.set(-.3+sr()*1.6,-.47,-2.4+sr()*4.8);av.add(ic)}
 av.position.set(7.5,.95,-3);av.rotation.y=-.6;gp.add(sombraK(av));CT.aviaoG=av;
 const upd=neveCai(gp,am?300:1800,am?.002:.05);
 const hemi=new T.HemisphereLight(am?'#ffd8c0':'#6a7ab8',am?'#b0a0b8':'#2a2840',am?.9:.75);gp.add(hemi);const lu=am?dirL(gp,'#ffc890',1.8,v3(-14,4,6),v3(0,0,-6),22,2048):dirL(gp,'#9ab0ff',.6,v3(8,16,6),v3(0,0,-6),22,2048);
 return{nome:am?'Cidadezinha gelada ao amanhecer':'Cidadezinha gelada na nevasca',ceu:am?'alvorada':'noite',fog:am?['#f0c8b8',14,70]:['#2a3050',8,40],hemi,sol:lu,expo:am?.62:.9,realce:{dofB:.28,refl:.08,bloom:am?.35:.55,lim:.78},
  upd(t){upd(t);CT.fum.forEach(o=>{const k=(t*.25+o.d)%1;o.f.position.set(o.x+k*.6,o.y+k*1.6,o.z);o.f.scale.setScalar(.4+k*1.0);o.f.material.opacity=.5*Math.sin(k*PI)})}}};
mkEnv('cidadeN',cidade(false));mkEnv('cidadeA',cidade(true));

/* ---------- CEN-151: mar congelado (gelo, rachaduras, céu escuro) e a trilha de neve (dia / noite com aurora) ---------- */
const trilha=(tipo)=>gp=>{const gelo=tipo==='gelo',noite=tipo==='noite';
 const ch=plane(140,140,bump(std({map:rep(gelo?TXC.gelo:TXC.neve,20,20),roughness:gelo?.15:.55,color:noite?'#b0bce0':(gelo?'#9ab8d8':'#ffffff')}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-20;
 if(!gelo){for(let i=0;i<70;i++){const x=(sr()-.5)*90,z=-3-sr()*40;pinheiro(gp,x,z,2+sr()*3,true)}for(let i=0;i<20;i++)pinheiro(gp,(sr()-.5)*90,4+sr()*8,2+sr()*2,true);
  const tr=plane(140,1.4,std({color:noite?'#9aa4c8':'#dfe6f0',roughness:.7}),gp);tr.rotation.x=-PI/2;tr.position.set(0,.005,0)}
 else{for(let i=0;i<40;i++){const b=new T.Mesh(new T.DodecahedronGeometry(.3+sr()*.8,0),std({color:'#dceaf6',roughness:.3,flatShading:true}));b.position.set((sr()-.5)*60,.1,-4-sr()*40);b.scale.y=.5;gp.add(sombraK(b))}}
 if(gelo){CT.rachas=[];for(let i=0;i<7;i++){const g=new T.Group();let x=-6+i*2.2+sr(),z=.8;const pts=[];for(let k=0;k<6;k++){pts.push([x,z]);x+=(sr()-.5)*1.4;z-=.5+sr()*.6}
   for(let k=0;k<5;k++){const [x1,z1]=pts[k],[x2,z2]=pts[k+1],L=Math.hypot(x2-x1,z2-z1);const m=new T.Mesh(new T.PlaneGeometry(L+.1,.22),std({color:'#0e2a44',roughness:.05,metalness:.2}));m.rotation.x=-PI/2;m.rotation.z=-Math.atan2(z2-z1,x2-x1);m.position.set((x1+x2)/2,.012,(z1+z2)/2);g.add(m)}
   g.userData.t0=i*.18;gp.add(g);CT.rachas.push(g)}
  CT.agua=new T.Mesh(new T.CircleGeometry(1,24),std({color:'#0a2236',roughness:.05,metalness:.3}));CT.agua.rotation.x=-PI/2;CT.agua.position.set(1.5,.011,-.3);gp.add(CT.agua)}
 if(noite){CT.aurora=[];for(let i=0;i<3;i++){const tx=cvs(512,128,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(120,255,170,0)');gr.addColorStop(.6,i===1?'rgba(170,120,255,.8)':'rgba(90,255,160,.85)');gr.addColorStop(1,'rgba(60,200,140,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
   const geo=new T.PlaneGeometry(70,8,40,1);const m=new T.Mesh(geo,new T.MeshBasicMaterial({map:tx,transparent:true,side:T.DoubleSide,blending:T.AdditiveBlending,depthWrite:false,fog:false}));m.position.set(0,14+i*2.5,-45-i*6);gp.add(m);CT.aurora.push(m)}}
 const upd=neveCai(gp,gelo?1600:(noite?600:500),gelo?.12:.02);
 const hemi=new T.HemisphereLight(noite?'#5a6ab0':(gelo?'#8a9ab8':'#e0eaf8'),noite?'#20203a':'#8a96a8',noite?.7:.9);gp.add(hemi);
 const lu=noite?dirL(gp,'#9ab8ff',.6,v3(-10,18,8),v3(0,0,-4),20,2048):dirL(gp,gelo?'#c8d8f0':'#fff0d8',gelo?1.0:1.6,v3(-16,10,10),v3(0,0,-4),20,2048);
 return{nome:gelo?'Mar congelado':(noite?'Trilha de neve à noite com aurora':'Trilha de neve de dia'),ceu:noite?'noite':(gelo?undefined:'dia'),bg:gelo?'#4a5468':undefined,fog:gelo?['#56607a',6,40]:(noite?['#1a2040',20,90]:['#e4ecf6',20,110]),hemi,sol:lu,expo:gelo?.55:(noite?.95:.62),realce:{dofB:.28,refl:gelo?.35:.06,bloom:noite?.55:.3,lim:.8},
  upd(t){upd(t);if(CT.aurora&&noite)CT.aurora.forEach((m,i)=>{const p=m.geometry.attributes.position;for(let k=0;k<p.count;k++){const x=p.getX(k);p.setZ(k,Math.sin(x*.12+t*.6+i)*3)}p.needsUpdate=true})}}};
mkEnv('trilhaD',trilha('dia'));mkEnv('trilhaN',trilha('noite'));mkEnv('gelo',trilha('gelo'));

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
/* cada env de trilha tem os seus trenós: guardo por env */
const TR={};['trilhaD','trilhaN','gelo'].forEach(k=>{TR[k]={t:[],l:[]}});
const poeTreno=(i,mid,lead,env)=>{const g=TR[env];const c=CB(mid),d=CB(lead);if(!c||!c.vis||!d||!d.vis)return;const tr=g.t[i],ln=g.l[i];tr.visible=ln.visible=true;tr.position.set(c.x+.25,0,c.z-.02);const x1=tr.position.x+.66,x2=d.x-.05;ln.scale.x=Math.max(.01,x2-x1);ln.position.set((x1+x2)/2,.32,c.z+.01)};
Object.assign(FX,{
 limpa:{s(){Object.values(TR).forEach(g=>{g.t.forEach(t=>t.visible=false);g.l.forEach(l=>l.visible=false)})}},
 treno:{s(){FX.limpa.s()},u(t){const e=SH.env;poeTreno(0,SH.mus||'sep',SH.lead||'togo',e);if(SH.t2)poeTreno(1,'mush2',SH.lead2||'balto',e)}},
 passa:{s(){FX.limpa.s()},u(t){const e=SH.env;poeTreno(0,'sep','c1',e);poeTreno(1,'mush2','c3',e);const a=TR[e].t[0],b=TR[e].t[1],cx=a.userData.cx,k=CV.V05.f(cl01((t-tR('pa'))/.7));
  const pa=v3(-.05,.41,0),pb=b.position.clone().sub(a.position).add(v3(-.05,.41,0));cx.position.lerpVectors(pa,pb,k);cx.position.y+=Math.sin(k*PI)*.6;b.userData.cx.visible=k>=1;cx.visible=k<1}},
 racha:{s(){FX.limpa.s();CT.rachas.forEach(g=>g.scale.set(1,1,.001));CT.agua.scale.setScalar(.001)},u(t){FX.treno.u(t);CT.rachas.forEach(g=>{const k=CV.V04.f(cl01((t-tR('r0')-g.userData.t0)/.35));g.visible=k>0;g.scale.set(1,1,Math.max(.001,k))});const k=CV.V05.f(cl01((t-tR('r0')-1.0)/.8));CT.agua.scale.setScalar(Math.max(.001,k*1.3))}},
 semRacha:{s(){FX.limpa.s();CT.rachas.forEach(g=>g.visible=false);CT.agua.scale.setScalar(.001)},u(t){FX.treno.u(t)}}
});
/* trenós por env (cada env monta os seus) */
['trilhaD','trilhaN','gelo'].forEach(k=>{const gp=ENVS[k].gp;for(let i=0;i<2;i++){const t=treno(),l=linha();t.visible=l.visible=false;gp.add(t);gp.add(l);TR[k].t.push(t);TR[k].l.push(l)}});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
