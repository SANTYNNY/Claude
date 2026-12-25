/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Por que o avião não voa em linha reta (roteiro 48; biblioteca: CEN-154 sala de aula com mapa, CEN-143 Terra vista do espaço, CEN-120 avião no céu) =================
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
/* ================= Cenários do roteiro 48 "Por que o avião não voa em linha reta?": CEN-154 sala com globo e mapa, CEN-143 Terra vista do espaço, CEN-120 avião no céu ================= */
const sombraA=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.fuse=cvs(1024,256,(g,w,h)=>{g.fillStyle='#f4f4f0';g.fillRect(0,0,w,h);g.fillStyle='#2F6FB0';g.fillRect(0,h*.62,w,h*.08);g.fillStyle='#E0A020';g.fillRect(0,h*.71,w,h*.025);
 g.fillStyle='#22324a';for(let x=60;x<w-40;x+=26){g.beginPath();g.ellipse(x,h*.42,6,9,0,0,7);g.fill()}g.fillStyle='rgba(0,0,0,.12)';for(let x=0;x<w;x+=110)g.fillRect(x,0,2,h);suja(g,w,h,.15)});
/* rachadura: linhas pretas irradiando do centro (canvas transparente) */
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
function nuvens(gp,n,area,y0,y1){const L=[];const m=std({color:'#ffffff',roughness:1});for(let i=0;i<n;i++){const c=new T.Group();for(let k=0;k<5;k++){const b=new T.Mesh(new T.SphereGeometry(2+sr()*2.4,14,10),m);b.position.set(k*2.6-5,sr()*1.6,sr()*2);c.add(b)}c.position.set((sr()-.5)*area,y0+sr()*(y1-y0),-6-sr()*area*.6);gp.add(c);L.push(c)}return L}
/* ---------- CEN-120: avião no céu (dia e pôr do sol) ---------- */
const ceuAv=tarde=>gp=>{const av=jato();av.rotation.y=-.35;gp.add(av);CT[tarde?'avT':'avD']=av;
 const ns=nuvens(gp,22,90,-14,6);CT[tarde?'nuvT':'nuvD']=ns;
 const mar=new T.Mesh(new T.PlaneGeometry(600,600),std({color:tarde?'#6a5a8a':'#4a8fc8',roughness:.5,metalness:.2}));mar.rotation.x=-PI/2;mar.position.y=-40;gp.add(mar);
 const hemi=new T.HemisphereLight(tarde?'#ffd0b0':'#d8ecff',tarde?'#4a3a6a':'#4a7aa0',.9);gp.add(hemi);const lu=dirL(gp,tarde?'#ffb070':'#fff4e0',tarde?1.6:1.7,tarde?v3(-30,8,-20):v3(20,40,20),v3(0,0,0),20,2048);
 return{nome:tarde?'Avião no pôr do sol':'Avião no céu',ceu:tarde?'alvorada':'dia',fog:[tarde?'#e8a8a0':'#cfe3f5',40,220],hemi,sol:lu,expo:tarde?.72:.7,realce:{dofB:.3,refl:0},
  upd:t=>{ns.forEach((c,i)=>{c.position.x+=.025*(1+i%3);if(c.position.x>50)c.position.x=-50});av.position.y=Math.sin(t*.8)*.12}}};
mkEnv('ceuAv',ceuAv(false));
/* continentes genéricos (sem fronteiras nem nomes): manchas fixas */
const CONT=[[.18,.32,.10,.13],[.24,.62,.06,.14],[.47,.30,.06,.07],[.52,.52,.07,.13],[.68,.30,.16,.11],[.80,.66,.06,.05],[.62,.46,.05,.05]];
function mapa(g,w,h,cor,fundo,sem){g.fillStyle=fundo;g.fillRect(0,0,w,h);if(!sem){g.strokeStyle='rgba(120,200,255,.18)';g.lineWidth=2;for(let x=0;x<=w;x+=w/16){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}for(let y=0;y<=h;y+=h/8){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}}
 g.fillStyle=cor;CONT.forEach(([x,y,a,b],i)=>{g.beginPath();for(let k=0;k<24;k++){const t=k/24*PI*2,r=1+.18*Math.sin(t*3+i)+.1*Math.sin(t*7+i*2);g.lineTo((x+Math.cos(t)*a*r)*w,(y+Math.sin(t)*b*r)*h)}g.closePath();g.fill()})}
const terraC=cvs(1024,512,(g,w,h)=>{mapa(g,w,h,'#4E8A3A','#1e5a9a',1);for(let i=0;i<120;i++){g.fillStyle=`rgba(255,255,255,${.25+sr()*.4})`;g.beginPath();g.ellipse(sr()*w,sr()*h,20+sr()*50,6+sr()*12,sr(),0,7);g.fill()}});
function satelite(){const s=new T.Group();const ou=std({color:'#d8b050',metalness:.5,roughness:.4,emissive:'#3a2a10',emissiveIntensity:.5});box(.5,.6,.5,ou,0,0,0,s);const pnl=std({color:'#1e3a7a',metalness:.5,roughness:.3,emissive:'#0a1a4a',emissiveIntensity:.4});[-1,1].forEach(k=>{box(1.4,.04,.5,pnl,k*1.0,0,0,s);cyl(.02,.02,.3,std({color:'#aaa'}),k*.3,0,0,s,6).rotation.z=PI/2});
 const an=new T.Mesh(new T.ConeGeometry(.18,.2,16,1,true),std({color:'#e8e8e8',side:T.DoubleSide}));an.rotation.x=PI;an.position.y=-.4;s.add(an);return s}
const sombraP=sombraA;const terraG=terraC;
const sombraC=sombraA;
/* mapa plano com o norte esticado (k = quanto estica): contornos sem nomes */
const mapaC=document.createElement('canvas');mapaC.width=1024;mapaC.height=512;const mapaG=mapaC.getContext('2d');const mapaT=new T.CanvasTexture(mapaC);
const yEst=(y,k)=>{const c=y-.5;return .5+(c<0?-Math.pow(-c*2,1-.45*k)/2:c)};
let mapaK='';
function desenhaMapa(k,rota,t){const key=k.toFixed(2)+'|'+rota.toFixed(2);if(key===mapaK)return;mapaK=key;const g=mapaG,w=1024,h=512;
 g.fillStyle='#3E8EC8';g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=2;for(let x=0;x<=w;x+=w/12){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}
 for(let j=0;j<=8;j++){const y=yEst(j/8,k)*h;g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}
 g.fillStyle='#7CB84E';g.strokeStyle='#3a5a22';g.lineWidth=4;
 CONT.forEach(([x,y,a,b],i)=>{g.beginPath();for(let q=0;q<24;q++){const tt=q/24*PI*2,r=1+.18*Math.sin(tt*3+i)+.1*Math.sin(tt*7+i*2);g.lineTo((x+Math.cos(tt)*a*r)*w,yEst(y+Math.sin(tt)*b*r,k)*h)}g.closePath();g.fill();g.stroke()});
 g.fillStyle='#ffffff';g.fillRect(0,0,w,yEst(.04,k)*h);
 /* moldura */
 g.strokeStyle='#5a3a22';g.lineWidth=14;g.strokeRect(0,0,w,h);
 if(rota>0){const A=[.18*w,yEst(.3,k)*h],B=[.70*w,yEst(.28,k)*h],C=[.44*w,yEst(.06,k)*h];g.strokeStyle='#E0303A';g.lineWidth=7;g.setLineDash([18,12]);g.beginPath();g.moveTo(...A);
  const n=40,m=Math.round(n*rota);let P=A;for(let i=1;i<=m;i++){const u=i/n;P=[(1-u)*(1-u)*A[0]+2*u*(1-u)*C[0]+u*u*B[0],(1-u)*(1-u)*A[1]+2*u*(1-u)*C[1]+u*u*B[1]];g.lineTo(...P)}g.stroke();g.setLineDash([]);
  [A,B].forEach(p=>{g.fillStyle='#E0303A';g.beginPath();g.arc(p[0],p[1],12,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=4;g.stroke()});
  /* aviãozinho (silhueta) na ponta da rota */
  const u=Math.max(.02,m/n),d=[2*(1-u)*(C[0]-A[0])+2*u*(B[0]-C[0]),2*(1-u)*(C[1]-A[1])+2*u*(B[1]-C[1])],an=Math.atan2(d[1],d[0]);g.save();g.translate(P[0],P[1]);g.rotate(an);g.fillStyle='#ffffff';g.strokeStyle='#231819';g.lineWidth=4;
  g.beginPath();g.moveTo(26,0);g.lineTo(-20,-5);g.lineTo(-20,5);g.closePath();g.moveTo(4,0);g.lineTo(-8,-22);g.lineTo(-14,-22);g.lineTo(-6,0);g.lineTo(-14,22);g.lineTo(-8,22);g.closePath();g.moveTo(-14,0);g.lineTo(-22,-10);g.lineTo(-26,-10);g.lineTo(-22,0);g.lineTo(-26,10);g.lineTo(-22,10);g.closePath();g.fill();g.stroke();g.restore()}
 mapaT.needsUpdate=true}
desenhaMapa(0,0,0);

/* globo com calota de gelo e barbante vermelho em arco (círculo máximo) */
const arcoTubo=(c,R,dA,dB,alt,raio,cor,emi)=>{const a=dA.clone().normalize(),b=dB.clone().normalize(),om=Math.acos(a.dot(b)),P=[];for(let i=0;i<=48;i++){const u=i/48,s1=Math.sin((1-u)*om)/Math.sin(om),s2=Math.sin(u*om)/Math.sin(om);P.push(a.clone().multiplyScalar(s1).add(b.clone().multiplyScalar(s2)).normalize().multiplyScalar(R+alt*Math.sin(u*PI)*.0+alt).add(c))}
 const cur=new T.CatmullRomCurve3(P);const geo=new T.TubeGeometry(cur,96,raio,8);const m=new T.Mesh(geo,std({color:cor,emissive:cor,emissiveIntensity:emi,roughness:.4}));m.userData.n=geo.index.count;m.userData.cur=cur;geo.setDrawRange(0,0);return m};
const reta=(c,R,dA,dB,raio)=>{const a=dA.clone().normalize().multiplyScalar(R).add(c),b=dB.clone().normalize().multiplyScalar(R).add(c);const m=new T.Mesh(new T.TubeGeometry(new T.LineCurve3(a,b),8,raio,6),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.0}));return m};

/* ---------- CEN-154: sala de aula com mapa-múndi e globo ---------- */
TXC.taco=cvs(512,512,(g,w,h)=>{for(let y=0;y<8;y++)for(let x=0;x<4;x++){const v=sr()*30;g.fillStyle=`rgb(${170+v},${118+v*.7},${70+v*.4})`;g.fillRect(x*128+(y%2)*64,y*64,128,64);g.strokeStyle='rgba(60,30,10,.5)';g.lineWidth=3;g.strokeRect(x*128+(y%2)*64,y*64,128,64)}});
TXC.paredeSala=cvs(512,512,(g,w,h)=>{g.fillStyle='#F2DFA6';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){g.fillStyle=`rgba(${200+sr()*55},${170+sr()*40},90,.08)`;g.fillRect(sr()*w,sr()*h,3,3)}g.fillStyle='#7FB8A8';g.fillRect(0,h*.62,w,h*.38);g.fillStyle='#5E9888';g.fillRect(0,h*.62,w,10)});
TXC.livros=cvs(512,256,(g,w,h)=>{g.fillStyle='#6a4a2a';g.fillRect(0,0,w,h);for(let r=0;r<3;r++){let x=6;while(x<w-10){const bw=12+sr()*18,bh=50+sr()*24;g.fillStyle=['#E0303A','#2F6FB0','#F2C230','#3EAA6E','#E86A9A','#8a5ad0'][Math.floor(sr()*6)];g.fillRect(x,r*85+80-bh,bw,bh);x+=bw+2}g.fillStyle='#4a3018';g.fillRect(0,r*85+80,w,6)}});
mkEnv('aula',gp=>{const W=8,D=8,H=3.2;
 const ch=plane(W,D,bump(std({map:rep(TXC.taco,3,3),roughness:.4}),.03),gp);ch.rotation.x=-PI/2;ch.position.z=-D/2+2;
 const pm=std({map:rep(TXC.paredeSala,2,1),roughness:.8});const fu=plane(W,H,pm,gp);fu.position.set(0,H/2,-D+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pm,gp);w.rotation.y=r;w.position.set(x,H/2,-D/2+2)});const te=plane(W,D,std({color:'#f4f0e6'}),gp);te.rotation.x=PI/2;te.position.set(0,H,-D/2+2);
 /* mapa-múndi grande na parede (sem nomes) */
 box(4.3,2.25,.05,std({color:'#5a3a22'}),0,1.8,-D+2.03,gp);CT.mapa=plane(4.1,2.05,std({map:mapaT,roughness:.9,color:'#cfcfcf'}),gp);CT.mapa.position.set(0,1.8,-D+2.07);
 /* janelas com sol na parede esquerda */
 [-3.2,-1.2,.8].forEach(z=>{const j=plane(1.2,1.3,new T.MeshBasicMaterial({color:'#ffe8c0'}),gp);j.rotation.y=PI/2;j.position.set(-W/2+.02,1.8,z);box(.08,1.4,.08,std({color:'#ffffff'}),-W/2+.05,1.8,z,gp);box(.2,.06,1.4,std({color:'#ffffff'}),-W/2+.1,1.12,z,gp)});
 box(.4,1.6,1.6,std({map:TXC.livros,roughness:.7}),W/2-.22,.8,-3.6,gp);
 [[W/2-.4,-1.6],[-W/2+.4,-5.2]].forEach(([x,z])=>{cyl(.18,.14,.3,std({color:'#C8602C'}),x,.15,z,gp,12);for(let i=0;i<6;i++){const f=new T.Mesh(new T.SphereGeometry(.16,8,6),std({color:'#3E8A3A'}));f.position.set(x+(sr()-.5)*.2,.4+sr()*.3,z+(sr()-.5)*.2);gp.add(f)}});
 /* carteiras lá atrás */
 const mad=std({map:rep(TXC.madeira,1,1),color:'#c8905a',roughness:.5}),fer=std({color:'#3a3f4a',metalness:.6,roughness:.4});
 for(let r=0;r<2;r++)for(let c=0;c<3;c++){const m=new T.Group();box(.9,.05,.55,mad,0,.74,0,m);[[-.4,-.24],[.4,-.24],[-.4,.24],[.4,.24]].forEach(([x,z])=>cyl(.02,.02,.72,fer,x,.36,z,m,6));m.position.set(-2.4+c*2.4,0,-3.6-r*1.3);gp.add(sombraC(m))}
 /* mesa da frente com o globo */
 const mesa=new T.Group();box(1.4,.06,.8,mad,0,.76,0,mesa);[[-.62,-.34],[.62,-.34],[-.62,.34],[.62,.34]].forEach(([x,z])=>cyl(.03,.03,.74,fer,x,.37,z,mesa,6));mesa.position.set(1.3,0,-1.0);gp.add(sombraC(mesa));
 const gl=new T.Group();gl.position.set(1.3,1.22,-1.0);gp.add(gl);cyl(.14,.18,.05,std({color:'#caa65a',metalness:.7,roughness:.3}),0,-.43,0,gl,24);cyl(.02,.02,.12,std({color:'#caa65a',metalness:.7}),0,-.38,0,gl,8);
 const arco=new T.Mesh(new T.TorusGeometry(.4,.015,8,40,PI*1.2),std({color:'#caa65a',metalness:.7,roughness:.3}));arco.rotation.z=-PI*.1-.4;gl.add(arco);
 const esf=new T.Group();esf.rotation.z=-.41;gl.add(esf);const terra=new T.Mesh(new T.SphereGeometry(.36,48,32),std({map:terraG,roughness:.45}));esf.add(terra);CT.globo=esf;
 const cap=new T.Mesh(new T.SphereGeometry(.362,32,8,0,PI*2,0,.38),std({color:'#ffffff',roughness:.5}));esf.add(cap);
 const c0=v3(0,0,0),dA=v3(-.75,.55,.38),dB=v3(.55,.55,.62);CT.barb=arcoTubo(c0,.36,dA,dB,.012,.008,'#E0303A',.35);esf.add(CT.barb);
 CT.pinos=[dA,dB].map(d=>{const p=new T.Mesh(new T.SphereGeometry(.022,12,8),std({color:'#E0303A',emissive:'#E0303A',emissiveIntensity:.5}));p.position.copy(d.clone().normalize().multiplyScalar(.375));esf.add(p);return p});
 CT.retaG=reta(c0,.375,dA,dB,.006);esf.add(CT.retaG);
 const sun=new T.SpotLight('#fff0c8',2.2,14,.55,.5,1.2);sun.position.set(-6,3.6,-1.5);sun.target.position.set(.5,0,-2.5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);gp.add(sun,sun.target);
 const lamp=new T.PointLight('#ffd8a0',.8,5,2);lamp.position.set(1.0,2.4,-.6);gp.add(lamp);
 const hemi=new T.HemisphereLight('#fff6ea','#8a6a4a',.75);gp.add(hemi);const lu=dirL(gp,'#fff4e0',.9,v3(3,6,6),v3(0,0,-2),8,2048);
 return{nome:'Sala com globo e mapa',bg:'#cfe6ff',hemi,sol:lu,expo:.56,realce:{dofB:.2,refl:.08,bloom:.22,lim:.9}}});

/* ---------- CEN-143: Terra vista do espaço, com a rota pelo norte ---------- */
mkEnv('espaco',gp=>{CT.terra=new T.Group();CT.terra.position.set(0,-13,-4);gp.add(CT.terra);const tm=new T.Mesh(new T.SphereGeometry(12,64,40),std({map:terraC,roughness:.8}));tm.rotation.x=PI/2;CT.terra.add(tm);
 const cap=new T.Mesh(new T.SphereGeometry(12.03,48,10,0,PI*2,0,.16),std({color:'#f4f8ff',roughness:.6}));CT.terra.add(cap);
 const atm=new T.Mesh(new T.SphereGeometry(12.4,48,32),new T.MeshBasicMaterial({color:'#7ac0ff',transparent:true,opacity:.18,side:T.BackSide,blending:T.AdditiveBlending,depthWrite:false}));atm.position.copy(CT.terra.position);gp.add(atm);
 const est=new T.BufferGeometry();const P=[];for(let i=0;i<800;i++){const a=sr()*PI*2,b=(sr()-.5)*PI,r=150;P.push(Math.cos(a)*Math.cos(b)*r,Math.sin(b)*r,Math.sin(a)*Math.cos(b)*r)}est.setAttribute('position',new T.Float32BufferAttribute(P,3));gp.add(new T.Points(est,new T.PointsMaterial({color:'#ffffff',size:.6,sizeAttenuation:true})));
 CT.solE=glowSpr('#fff0c0',14,1);CT.solE.position.set(-30,8,-60);gp.add(CT.solE);
 const dA=v3(-.62,.62,.32),dB=v3(.62,.6,.05);CT.rota=arcoTubo(v3(0,0,0),12,dA,dB,.3,.3,'#FF3A1A',.9);CT.terra.add(CT.rota);
 CT.cid=[dA,dB].map(d=>{const s=glowSpr('#FFD27A',3.6,1);s.position.copy(d.clone().normalize().multiplyScalar(12.4));CT.terra.add(s);return s});
 CT.avE=new T.Group();const av=jato();av.scale.setScalar(.09);CT.avE.add(av);CT.avE.add(glowSpr('#ffffff',1.4,.8));CT.terra.add(CT.avE);
 const hemi=new T.HemisphereLight('#a8c8ff','#2a2a4a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d0',2.2,v3(-30,8,-20),v3(0,0,-2),16,2048);
 return{nome:'Terra vista do espaço',ceu:'noite',bg:'#02040a',fog:['#02040a',80,400],hemi,sol:lu,expo:.62,realce:{dofB:.15,refl:0,bloom:.7,lim:.78},upd(t){tm.rotation.z=t*.01}}});

/* rios de vento (correntes de jato) no céu do avião */
TXC.faixa=cvs(512,64,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<14;i++){const x=sr()*w,l=60+sr()*160,y=8+sr()*48;const gr=g.createLinearGradient(x,0,x+l,0);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.7,'rgba(255,255,255,.9)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(x,y,l,3+sr()*4)}});
TXC.faixa.wrapS=T.RepeatWrapping;
{const gp=ENVS.ceuAv.gp;CT.rios=[];for(let i=0;i<4;i++){const geo=new T.PlaneGeometry(120,5,60,1);const pa=geo.attributes.position;for(let k=0;k<pa.count;k++){const x=pa.getX(k);pa.setZ(k,Math.sin(x*.05+i)*6);pa.setY(k,pa.getY(k)+Math.sin(x*.03+i*2)*2)}geo.computeVertexNormals();
 const tx=TXC.faixa.clone();tx.needsUpdate=true;tx.wrapS=T.RepeatWrapping;tx.repeat.set(6,1);const m=new T.Mesh(geo,new T.MeshBasicMaterial({map:tx,color:['#9fe8ff','#c8f0ff','#8ad0ff','#e0f8ff'][i],transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));
 m.position.set(0,-1+i*2.2-(i===0?0:2),i===0?0:-8-i*5);m.rotation.y=-.35;m.rotation.x=.15;gp.add(m);CT.rios.push(m)}}

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const drawK=(m,k)=>m.geometry.setDrawRange(0,Math.floor(m.userData.n*cl01(k)/6)*6);
const reset=()=>{desenhaMapa(0,0,0);drawK(CT.barb,0);CT.retaG.material.opacity=0;drawK(CT.rota,0);CT.avE.visible=false;CT.rios.forEach(r=>r.material.opacity=0);CT.avD.position.x=0;CT.globo.rotation.y=0};
Object.assign(FX,{
 limpa:{s(){reset()}},
 rotaMapa:{s(){reset()},u(t){desenhaMapa(0,CV.V05.f(cl01((t-tR('r0'))/tR('rd'))),t)}},
 rotaFeita:{s(){reset()},u(t){desenhaMapa(SH.est||0,1,t)}},
 estica:{s(){reset()},u(t){desenhaMapa(CV.V05.f(cl01((t-.2)/Math.max(.6,SH.dur-.4))),0,t)}},
 esticado:{s(){reset()},u(t){desenhaMapa(1,0,t)}},
 gira:{s(){reset()},u(t){CT.globo.rotation.y=t*.35}},
 barbante:{s(){reset()},u(t){CT.globo.rotation.y=-.2;CT.retaG.material.opacity=.0;drawK(CT.barb,CV.V05.f(cl01((t-.25)/1.3)))}},
 barbanteF:{s(){reset()},u(t){CT.globo.rotation.y=-.2+t*.05;drawK(CT.barb,1);CT.barb.material.emissiveIntensity=.35+.25*Math.sin(t*5)}},
 rotaTerra:{s(){reset()},u(t){const k=CV.V05.f(cl01((t-.2)/Math.max(.8,(SH.rd||SH.dur)-.3)));drawK(CT.rota,SH.r0k!=null?lp(SH.r0k,1,k):k);const kk=SH.r0k!=null?lp(SH.r0k,1,k):k;CT.avE.visible=true;const c=CT.rota.userData.cur,p=c.getPoint(Math.min(.999,kk)),q=c.getPoint(Math.min(1,kk+.01));CT.avE.position.copy(p);CT.avE.lookAt(q.clone().applyMatrix4(CT.terra.matrixWorld));
  const tg=c.getTangent(Math.min(.999,kk));CT.avE.quaternion.setFromUnitVectors(v3(1,0,0),tg.normalize())}},
 vento:{s(){reset()},u(t){CT.rios.forEach((r,i)=>{r.material.opacity=CV.V11.f(cl01((t-.1-i*.12)/.5))*.9;r.material.map.offset.x-=.012*(1+i*.2)})}},
 carona:{s(){reset()},u(t){CT.rios.forEach((r,i)=>{r.material.opacity=.9;r.material.map.offset.x-=.02*(1+i*.2)});CT.avD.position.x=CV.V03.f(cl01(t/Math.max(.6,SH.dur)))*9}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
