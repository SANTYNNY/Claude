/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: Por que o avião apaga as luzes no pouso (biblioteca: CEN-103 cabine dia/noite, CEN-120 avião no céu/noite, CEN-126 olho em corte) =================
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

/* ================= Cenários do roteiro 28 "O furinho na janela do avião": CEN-103 cabine, CEN-104 janela em corte, CEN-120 avião no céu ================= */
const sombraA=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.ceuJan=cvs(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#1F5BB0');gr.addColorStop(.6,'#4F96E0');gr.addColorStop(1,'#9cc8f0');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<7;i++){const x=sr()*w,y=h*.6+sr()*h*.4,r=24+sr()*36;g.fillStyle='rgba(255,255,255,.95)';for(let k=0;k<5;k++){g.beginPath();g.arc(x+k*r*.6-r,y+(k%2)*r*.2,r*(.6+sr()*.4),0,7);g.fill()}}});
TXC.ceuNoiteJan=cvs(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#070b2a');gr.addColorStop(.55,'#1a2560');gr.addColorStop(1,'#3a2a5a');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<60;i++){g.fillStyle='rgba(255,255,255,.8)';g.fillRect(sr()*w,sr()*h*.5,2,2)}
 for(let i=0;i<500;i++){const y=h*.62+sr()*h*.38;g.fillStyle=['#FFD27A','#FFB050','#fff2c0'][i%3];g.globalAlpha=.6+sr()*.4;g.beginPath();g.arc(sr()*w,y,1+sr()*2.4*(y/h),0,7);g.fill()}g.globalAlpha=1;
 g.strokeStyle='#ffe08a';g.lineWidth=3;g.setLineDash([6,10]);[[.2,.9],[.35,.95]].forEach(([a,b])=>{g.beginPath();g.moveTo(w*a,h*.7);g.lineTo(w*b,h);g.stroke()});g.setLineDash([])});
TXC.cidade=cvs(1024,1024,(g,w,h)=>{g.fillStyle='#0a0c1a';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){g.fillStyle=['#FFD27A','#FFB050','#fff2c0','#9fd0ff'][i%4];g.globalAlpha=.5+sr()*.5;g.fillRect(sr()*w,sr()*h,2+sr()*2,2+sr()*2)}g.globalAlpha=1;
 g.strokeStyle='rgba(255,200,120,.5)';g.lineWidth=3;for(let i=0;i<14;i++){g.beginPath();g.moveTo(sr()*w,0);g.lineTo(sr()*w,h);g.stroke();g.beginPath();g.moveTo(0,sr()*h);g.lineTo(w,sr()*h);g.stroke()}});
TXC.tecido=cvs(256,256,(g,w,h)=>{g.fillStyle='#2F5E9E';g.fillRect(0,0,w,h);for(let i=0;i<3000;i++){g.fillStyle=`rgba(${sr()<.5?255:0},${sr()<.5?255:0},255,.06)`;g.fillRect(sr()*w,sr()*h,2,2)}g.fillStyle='rgba(255,255,255,.08)';for(let y=0;y<h;y+=16)g.fillRect(0,y,w,3)});
TXC.carpA=cvs(256,256,(g,w,h)=>{g.fillStyle='#4a4f6a';g.fillRect(0,0,w,h);for(let i=0;i<4000;i++){g.fillStyle=`rgba(${120+sr()*60},${120+sr()*60},${160+sr()*60},.25)`;g.fillRect(sr()*w,sr()*h,2,2)}g.strokeStyle='rgba(240,200,90,.35)';g.lineWidth=3;for(let y=16;y<h;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}});
TXC.fuse=cvs(1024,256,(g,w,h)=>{g.fillStyle='#f4f4f0';g.fillRect(0,0,w,h);g.fillStyle='#2F6FB0';g.fillRect(0,h*.62,w,h*.08);g.fillStyle='#E0A020';g.fillRect(0,h*.71,w,h*.025);
 g.fillStyle='#22324a';for(let x=60;x<w-40;x+=26){g.beginPath();g.ellipse(x,h*.42,6,9,0,0,7);g.fill()}g.fillStyle='rgba(0,0,0,.12)';for(let x=0;x<w;x+=110)g.fillRect(x,0,2,h);suja(g,w,h,.15)});
/* rachadura: linhas pretas irradiando do centro (canvas transparente) */
TXC.racha=cvs(512,512,(g,w,h)=>{g.strokeStyle='rgba(30,30,40,.95)';g.lineWidth=4;g.lineCap='round';for(let i=0;i<9;i++){let x=w*.55,y=h*.45,a=i/9*PI*2+sr()*.4;g.beginPath();g.moveTo(x,y);for(let k=0;k<5;k++){a+=(sr()-.5)*.6;x+=Math.cos(a)*45;y+=Math.sin(a)*45;g.lineTo(x,y)}g.stroke()}
 g.lineWidth=2;for(let r=40;r<120;r+=40){g.beginPath();for(let a=0;a<7;a+=.5)g.lineTo(w*.55+Math.cos(a)*r*(1+sr()*.2),h*.45+Math.sin(a)*r*(1+sr()*.2));g.stroke()}},true);
TXC.gelo=cvs(512,512,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,w*.22,w/2,h/2,w*.52);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(1,'rgba(235,245,255,.95)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=2;for(let i=0;i<60;i++){const a=sr()*PI*2,r=w*(.34+sr()*.14);const x=w/2+Math.cos(a)*r,y=h/2+Math.sin(a)*r;g.beginPath();for(let k=0;k<6;k++){g.moveTo(x,y);g.lineTo(x+Math.cos(k*1.05)*10,y+Math.sin(k*1.05)*10)}g.stroke()}},true);
TXC.nevoa=cvs(256,256,(g,w,h)=>{g.fillStyle='rgba(235,240,248,.85)';g.fillRect(0,0,w,h);for(let i=0;i<300;i++){g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.arc(sr()*w,sr()*h,1+sr()*3,0,7);g.fill()}},true);
TXC.iso=cvs(256,256,(g,w,h)=>{g.fillStyle='#E8C04A';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){const x=sr()*w,y=sr()*h,a=sr()*PI;g.strokeStyle=`rgba(${150+sr()*90},${100+sr()*60},20,.55)`;g.lineWidth=1+sr()*1.5;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*10,y+12,x+Math.cos(a)*22,y+Math.sin(a)*22);g.stroke()}});
TXC.alu=cvs(256,256,(g,w,h)=>{g.fillStyle='#c4c8d0';g.fillRect(0,0,w,h);g.fillStyle='rgba(0,0,0,.12)';for(let y=0;y<h;y+=64)g.fillRect(0,y,w,3);for(let y=16;y<h;y+=32)for(let x=8;x<w;x+=20){g.fillStyle='#8a909a';g.beginPath();g.arc(x,y,3,0,7);g.fill();g.fillStyle='#eef0f4';g.beginPath();g.arc(x-1,y-1,1.2,0,7);g.fill()}});
TXC.forro=cvs(256,256,(g,w,h)=>{g.fillStyle='#ECE6DA';g.fillRect(0,0,w,h);for(let i=0;i<2500;i++){g.fillStyle=`rgba(120,100,80,${sr()*.12})`;g.fillRect(sr()*w,sr()*h,2,2)}g.strokeStyle='rgba(90,80,70,.35)';g.lineWidth=3;g.strokeRect(10,10,w-20,h-20)});
/* janela oval (disco achatado) */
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
mkEnv('ceuNoite',gp=>{const av=jato();av.rotation.y=-.35;gp.add(av);CT.avN=av;
 const cid=new T.Mesh(new T.PlaneGeometry(500,500),new T.MeshBasicMaterial({map:rep(TXC.cidade,4,4)}));cid.rotation.x=-PI/2;cid.position.y=-40;gp.add(cid);
 /* pista com luzes */
 const pista=new T.Group();box(8,.1,120,std({color:'#22242c',roughness:.8}),0,0,0,pista);for(let z=-58;z<60;z+=4){[-4.2,4.2].forEach(x=>{const s2=glowSpr('#fff2c0',1.2,1);s2.position.set(x,.3,z);pista.add(s2)});const c=glowSpr('#ffe08a',.8,1);c.position.set(0,.3,z);pista.add(c)}
 pista.position.set(30,-39.8,-60);pista.rotation.y=-.35;gp.add(pista);
 CT.piscaN=[];[[3.1,'#ff3030'],[-3.1,'#30ff60']].forEach(([z,c])=>{const s2=glowSpr(c,.9,1);s2.position.set(-.5,-.4,z*1.25);av.add(s2);CT.piscaN.push(s2)});const cauda=glowSpr('#ffffff',.8,1);cauda.position.set(-10.5,4,0);av.add(cauda);CT.piscaN.push(cauda);
 for(let x=-10;x<7;x+=.42){const j=glowSpr('#ffe2a0',.12,1);j.position.set(x,.42,1.01);av.add(j)}
 const ns=nuvens(gp,10,90,-14,6);ns.forEach(c=>c.traverse(m=>{if(m.material)m.material=std({color:'#4a5280',roughness:1})}));
 const hemi=new T.HemisphereLight('#3a4a8a','#1a1418',.6);gp.add(hemi);const lu=dirL(gp,'#8fa6ff',.8,v3(-20,30,10),v3(0,0,0),20,2048);
 return{nome:'Avião à noite',ceu:'noite',fog:['#141a3a',60,260],hemi,sol:lu,expo:.75,realce:{dofB:.3,refl:0,bloom:.7,lim:.6},
  upd:t=>{ns.forEach((c,i)=>{c.position.x+=.025*(1+i%3);if(c.position.x>50)c.position.x=-50});av.position.y=Math.sin(t*.8)*.12;CT.piscaN.forEach((p,i)=>p.material.opacity=(Math.sin(t*6+i*2)>.3)?1:.1)}}});

/* ---------- CEN-103: cabine do avião ---------- */
const cabB=noite=>gp=>{const LZ=[];const L=16,R=1.9;
 const casco=new T.Mesh(new T.CylinderGeometry(R,R,L,40,1,true,PI*.15,PI*1.7),std({color:'#d6d2ca',roughness:.7,side:T.BackSide}));casco.rotation.x=PI/2;casco.position.set(0,1.2,-L/2+3);gp.add(casco);
 const ch=plane(3.4,L,std({map:rep(TXC.carpA,2,8),roughness:.9}),gp);ch.rotation.x=-PI/2;ch.position.set(0,0,-L/2+3);
 /* janelas dos dois lados: moldura, céu com nuvens lá fora, furinho na do meio */
 CT.janelas=[];for(let z=1.2;z>-L+3;z-=1.1)[-1,1].forEach(k=>{if(k<0&&Math.abs(z+.8)<.3)return;const j=new T.Group();
  const mold=new T.Mesh(new T.TorusGeometry(1,.08,8,32),std({color:'#d8d4cc',roughness:.5}));mold.rotation.y=PI/2;mold.scale.set(.32,.44,.3);j.add(mold);
  const v=new T.Mesh(new T.PlaneGeometry(.6,.84),new T.MeshBasicMaterial({map:noite?TXC.ceuNoiteJan:TXC.ceuJan}));v.rotation.y=-k*PI/2;v.position.x=k*.03;j.add(v);
  j.position.set(k*1.82,1.35,z);j.rotation.z=k*-.12;gp.add(j);CT.janelas.push(j)});
 /* a janela da Lia (lado esquerdo, z=-1.3), maior detalhe: vidro interno, painel do meio com furinho, gelo e névoa */
 const J=new T.Group();J.position.set(-1.8,1.35,-.8);J.rotation.z=.12;gp.add(J);
 const mold=new T.Mesh(new T.TorusGeometry(1,.1,10,40),std({color:'#e2ded6',roughness:.45}));mold.rotation.y=PI/2;mold.scale.set(.35,.48,.33);J.add(mold);
 const ceuV=new T.Mesh(new T.PlaneGeometry(.66,.92),new T.MeshBasicMaterial({map:noite?TXC.ceuNoiteJan:TXC.ceuJan}));
 CT[noite?'shadeN':'shadeD']=box(.03,.94,.7,std({color:'#e8e4dc',roughness:.6}),.03,0,0,J);ceuV.rotation.y=PI/2;ceuV.position.x=-.08;J.add(ceuV);
 CT.gelo=new T.Mesh(new T.PlaneGeometry(.66,.92),new T.MeshBasicMaterial({map:TXC.gelo,transparent:true,opacity:0}));CT.gelo.rotation.y=PI/2;CT.gelo.position.x=-.07;J.add(CT.gelo);
 const meio=new T.Mesh(new T.PlaneGeometry(.62,.88),std({color:'#cfe4f2',transparent:true,opacity:.18,roughness:.05,metalness:.3}));meio.rotation.y=PI/2;meio.position.x=-.04;J.add(meio);
 CT.furo=new T.Mesh(new T.CircleGeometry(.012,16),new T.MeshBasicMaterial({color:'#1a1a22'}));CT.furo.rotation.y=PI/2;CT.furo.position.set(-.035,-.3,0);J.add(CT.furo);
 CT.furoG=glowSpr('#9fe0ff',.12,0);CT.furoG.position.set(-.02,-.3,0);J.add(CT.furoG);
 CT.nevoa=new T.Mesh(new T.PlaneGeometry(.62,.88),new T.MeshBasicMaterial({map:TXC.nevoa,transparent:true,opacity:0}));CT.nevoa.rotation.y=PI/2;CT.nevoa.position.x=-.03;J.add(CT.nevoa);
 CT.gotas=[];for(let i=0;i<22;i++){const s=glowSpr('#ffffff',.05,0);s.material.blending=T.NormalBlending;J.add(s);CT.gotas.push({s,y:(sr()-.5)*.7,z:(sr()-.5)*.5,d:sr()*.8})}
 const persiana=box(.04,.12,.7,std({color:'#d8d4cc'}),.02,.42,0,J);
 /* poltronas azuis em fileiras */
 const tec=std({map:rep(TXC.tecido,1,1),roughness:.8}),cinza=std({color:'#3a3f4a',roughness:.6});
 for(let z=1.4;z>-L+3;z-=1.1)[-1.3,-.72,.72,1.3].forEach(x=>{if(x<0&&Math.abs(z+1.9)<.2)return;const p=new T.Group();box(.52,.14,.5,tec,0,.48,0,p);box(.52,.86,.14,tec,0,.92,.24,p);box(.44,.18,.1,std({color:'#ffffff',roughness:.7}),0,1.3,.24,p);box(.06,.06,.44,cinza,-.27,.68,0,p);cyl(.04,.04,.42,cinza,0,.2,0,p,6);p.position.set(x,0,z);gp.add(sombraA(p))});
 /* bagageiros, luzes de leitura e luz do corredor */
 [-1,1].forEach(k=>{const b=box(.8,.5,L,std({color:'#f2f0ea',roughness:.4}),k*1.25,2.35,-L/2+3,gp);b.rotation.z=k*.25;LZ.push(box(.04,.04,L,emis('#ffd8a0',1.6),k*.88,2.08,-L/2+3,gp))});
 for(let z=1.4;z>-L+3;z-=2.2){const l=glowSpr('#ffe2b0',.25,.9);l.position.set(-1.0,2.05,z);gp.add(l);const pl=new T.PointLight('#ffcf90',.6,3,2);pl.position.set(-1.0,1.9,z);gp.add(pl);LZ.push(l,pl)}
 /* faixa de luz no chão do corredor (leva às saídas) */
 CT[noite?'chaoN':'chaoD']=[];for(let z=2;z>-L+3;z-=.35)[-.55,.55].forEach(x=>{const d=box(.05,.02,.12,emis('#ffd84a',noite?2.2:0),x,.012,z,gp);CT[noite?'chaoN':'chaoD'].push(d)});
 box(3.4,.02,L,std({color:'#ffffff',roughness:.6}),0,2.75,-L/2+3,gp);
 /* paredes do fim da cabine (divisórias) com porta e luz verde de saída (sem letras) */
 [-L+3.2,2.9].forEach(z=>{const pm=std({map:rep(TXC.forro,3,2),roughness:.6});box(1.3,2.8,.08,pm,-1.15,1.4,z,gp);box(1.3,2.8,.08,pm,1.15,1.4,z,gp);box(1.0,.6,.08,pm,0,2.5,z,gp);
  box(.95,2.1,.05,std({color:'#b8b4ac',roughness:.5}),0,1.05,z+(z>0?.02:-.02),gp);const ex=box(.4,.16,.04,emis('#3aff7a',2),0,2.35,z+(z>0?-.06:.06),gp);const g2=glowSpr('#3aff7a',.4,.8);g2.position.set(0,2.35,z+(z>0?-.1:.1));gp.add(g2)});
 const dl=new T.PointLight('#cfe6ff',.4,4,2);dl.position.set(-1.6,1.4,-.8);gp.add(dl);LZ.push(dl);
 const hemi=new T.HemisphereLight(noite?'#5a6aa8':'#fff6ec',noite?'#1a1d3a':'#4a4f6a',noite?.55:.75);gp.add(hemi);const lu=dirL(gp,noite?'#7a8ad8':'#fff8f0',noite?.5:1.0,v3(-6,4,2),v3(0,1,-2),8,2048);
 LZ.forEach(o=>{o.userData.i0=o.isLight?o.intensity:(o.material.emissiveIntensity!=null&&o.material.emissive?o.material.emissiveIntensity:o.material.opacity)});LZ.push(hemi,lu);hemi.userData.i0=hemi.intensity;lu.userData.i0=lu.intensity;
 if(noite)LZ.forEach(o=>luzK(o,.25));CT[noite?'lzN':'lzD']=LZ;
 return{nome:noite?'Cabine do avião à noite':'Cabine do avião',bg:noite?'#0a0e22':'#d8e8f8',hemi,sol:lu,expo:noite?.75:.6,realce:{dofB:.15,refl:.08,bloom:noite?.5:.25,lim:noite?.7:.9}}};
const luzK=(o,k)=>{const i0=o.userData.i0;if(i0==null)return;if(o.isLight)o.intensity=i0*k;else if(o.material.emissive&&o.material.emissiveIntensity!=null&&o.material.type!=='MeshBasicMaterial')o.material.emissiveIntensity=i0*k;else o.material.opacity=i0*k};
mkEnv('cabine',cabB(false));mkEnv('cabineN',cabB(true));

/* ---------- CEN-104: janela em corte (explicação visual) ---------- */
mkEnv('corteJan',gp=>{
 const fundo=plane(40,24,new T.MeshBasicMaterial({map:TXC.ceuJan,color:'#9ab0c8'}),gp);fundo.rotation.y=PI/2;fundo.position.set(-10,1,0);
 CT.ncorte=nuvens(gp,8,30,-6,3);CT.ncorte.forEach(c=>{c.position.x=-6-sr()*8;c.position.z=(sr()-.5)*20;c.scale.setScalar(.5)});
 /* parede da fuselagem em corte: alumínio por fora (esquerda), forro creme por dentro (direita), isolamento amarelo no meio */
 const al=std({map:rep(TXC.alu,2,2),metalness:.6,roughness:.35}),fo=std({map:rep(TXC.forro,2,2),roughness:.6}),iso=bump(std({map:rep(TXC.iso,2,2),roughness:.95}),.06);
 [[1,1.35],[-1,1.35]].forEach(([k])=>{const y=k*1.55;box(.08,1.4,1.7,al,-.55,y,-.85,gp);box(.9,1.4,1.7,iso,-.05,y,-.85,gp);box(.1,1.4,1.7,fo,.45,y,-.85,gp)});
 [-1].forEach(k=>{const z=k*1.25;box(.08,1.7,.9,al,-.55,0,z,gp);box(.9,1.7,.9,iso,-.05,0,z,gp);box(.1,1.7,.9,fo,.45,0,z,gp)});
 /* as três camadas de acrílico */
 const vid=c=>std({color:c,transparent:true,opacity:.42,roughness:.05,metalness:.2,emissive:'#000000'});
 CT.camadas=[['ext',-.4,'#9fd0f0'],['meio',-.15,'#a8e0f8'],['int',.25,'#d8eef8']].map(([n,x,c])=>{const m=oval(.62,.84,.05,vid(c));m.position.x=x;gp.add(m);m.userData.x0=x;const ar=new T.Mesh(new T.TorusGeometry(1,.035,8,48),std({color:n==='ext'?'#5a8fc0':n==='meio'?'#3ab0d8':'#c8d8e8',roughness:.4}));ar.rotation.y=PI/2;ar.scale.set(.84,.62,1);ar.rotation.z=0;m.add(ar);ar.rotation.set(0,0,0);ar.scale.set(1,1,1);ar.rotation.x=PI/2;return m});
 const furoM=new T.Mesh(new T.CircleGeometry(.035,16),new T.MeshBasicMaterial({color:'#1a1a22'}));furoM.rotation.y=PI/2;furoM.position.set(-.12,-.55,0);gp.add(furoM);CT.furoM=furoM;
 CT.furoMG=glowSpr('#9fe0ff',.5,0);CT.furoMG.position.set(-.1,-.55,0);gp.add(CT.furoMG);
 CT.rachaM=new T.Mesh(new T.PlaneGeometry(1.24,1.68),new T.MeshBasicMaterial({map:TXC.racha,transparent:true,opacity:0,side:T.DoubleSide,depthWrite:false}));CT.rachaM.rotation.y=PI/2;CT.rachaM.position.x=-.43;gp.add(CT.rachaM);
 /* setas de pressão (vermelhas) */
 const seta=c=>{const s=new T.Group(),m=std({color:c,roughness:.4,emissive:c,emissiveIntensity:.35});cyl(.04,.04,.5,m,0,0,0,s,10).rotation.z=PI/2;const p=new T.Mesh(new T.ConeGeometry(.1,.2,12),m);p.rotation.z=PI/2;p.position.x=-.35;s.add(p);return s};
 CT.setas=[];[[.4,.3],[0,.3],[-.4,.3],[.2,-.2],[-.2,-.2],[.4,-.55],[-.4,-.55]].forEach(([z,y])=>{const s=seta('#E0303A');s.position.set(1.1,y,z);gp.add(s);CT.setas.push(s)});
 /* bolinhas de ar */
 CT.ar=[];for(let i=0;i<40;i++){const m=new T.Mesh(new T.SphereGeometry(.03,8,6),std({color:'#ffffff',emissive:'#bfe8ff',emissiveIntensity:.6}));m.visible=false;gp.add(m);CT.ar.push({m,d:sr(),y:(sr()-.5)*1.2,z:(sr()-.5)*.9,r:sr()*6})}
 CT.vapor=[];for(let i=0;i<14;i++){const s=glowSpr('#ffffff',.18,0);s.material.blending=T.NormalBlending;gp.add(s);CT.vapor.push({s,d:sr()})}
 /* cabine ao fundo (lado de dentro): parede creme com janelinhas, poltronas azuis e luz quente — dá contraste quando a câmera olha de fora pra dentro */
 const pf=plane(24,10,std({map:rep(TXC.forro,8,3),roughness:.7}),gp);pf.rotation.y=-PI/2;pf.position.set(7,1,0);
 for(let z=-6;z<=6;z+=1.6){const j=oval(.25,.34,.04,new T.MeshBasicMaterial({map:TXC.ceuJan}));j.position.set(6.95,1.4,z);gp.add(j)}
 for(let x=2.4;x<6.5;x+=1.1)for(let z=-5;z<=5;z+=.62){if(Math.abs(z)<.4)continue;const p=new T.Group();box(.5,.14,.52,std({map:rep(TXC.tecido,1,1)}),0,-.9,0,p);box(.14,.86,.52,std({map:rep(TXC.tecido,1,1)}),.24,-.45,0,p);box(.1,.18,.44,std({color:'#fff'}),.24,-.02,0,p);p.position.set(x,0,z);gp.add(p)}
 const chao=plane(10,24,std({map:rep(TXC.carpA,3,8),roughness:.9}),gp);chao.rotation.x=-PI/2;chao.position.set(4.5,-1.4,0);
 [3.5,5.5].forEach(x=>{const l=new T.PointLight('#ffc880',1.4,6,2);l.position.set(x,1.8,0);gp.add(l);const sp=glowSpr('#ffd8a0',.5,.9);sp.position.set(x,2.1,0);gp.add(sp)});
 /* encosto de poltrona perto da janela */
 box(.5,1.2,.6,std({map:rep(TXC.tecido,1,1),roughness:.8}),1.6,-.6,-.9,gp);const pl=new T.PointLight('#ffcf90',1.0,5,2);pl.position.set(1.8,1.2,.5);gp.add(pl);
 const hemi=new T.HemisphereLight('#fff6ec','#5a6a8a',.8);gp.add(hemi);const lu=dirL(gp,'#fff4e0',1.3,v3(3,5,6),v3(0,0,0),5,2048);
 return{nome:'Janela em corte',bg:'#6a9ad0',hemi,sol:lu,expo:.6,realce:{dofB:.1,refl:0,bloom:.25,lim:.9}}});


/* ---------- CEN-126: olho em corte (explicação visual) ---------- */
TXC.iris=cvs(512,512,(g,w,h)=>{const c=w/2;const gr=g.createRadialGradient(c,c,40,c,c,c);gr.addColorStop(0,'#3a2412');gr.addColorStop(.5,'#7a4a22');gr.addColorStop(.9,'#a8703a');gr.addColorStop(1,'#3a2412');g.fillStyle=gr;g.beginPath();g.arc(c,c,c,0,7);g.fill();
 g.strokeStyle='rgba(30,16,8,.55)';g.lineWidth=3;for(let a=0;a<PI*2;a+=.08){g.beginPath();g.moveTo(c+Math.cos(a)*60,c+Math.sin(a)*60);g.lineTo(c+Math.cos(a+.05)*(c-8),c+Math.sin(a+.05)*(c-8));g.stroke()}
 g.strokeStyle='#231819';g.lineWidth=14;g.beginPath();g.arc(c,c,c-7,0,7);g.stroke()},true);
TXC.veias=cvs(512,256,(g,w,h)=>{g.fillStyle='#F7F3EE';g.fillRect(0,0,w,h);g.strokeStyle='rgba(200,60,60,.35)';g.lineWidth=2;for(let i=0;i<30;i++){let x=sr()<.5?0:w*.5,y=sr()*h;g.beginPath();g.moveTo(x,y);for(let k=0;k<6;k++){x+=12+sr()*14;y+=(sr()-.5)*16;g.lineTo(x,y)}g.stroke()}});
mkEnv('olho',gp=>{const fundo=new T.Mesh(new T.SphereGeometry(30,32,16),std({color:'#151a3a',side:T.BackSide,roughness:1}));gp.add(fundo);
 for(let i=0;i<80;i++){const s2=glowSpr(['#5a7aff','#a07aff','#ffffff'][i%3],.15+sr()*.2,.6);s2.position.set((sr()-.5)*20,(sr()-.5)*20,-8-sr()*10);gp.add(s2)}
 const O=new T.Group();O.position.set(0,1.2,-1.5);gp.add(O);CT.olho=O;
 const bola=new T.Mesh(new T.SphereGeometry(1,48,32),std({map:TXC.veias,roughness:.25,metalness:0}));O.add(bola);
 const ir=new T.Mesh(new T.CircleGeometry(.5,48),new T.MeshStandardMaterial({map:TXC.iris,transparent:true,roughness:.3}));ir.position.z=1.01;O.add(ir);
 CT.pup=new T.Mesh(new T.CircleGeometry(.2,40),new T.MeshBasicMaterial({color:'#08060a'}));CT.pup.position.z=1.016;O.add(CT.pup);
 const br=new T.Mesh(new T.CircleGeometry(.07,16),new T.MeshBasicMaterial({color:'#ffffff'}));br.position.set(-.16,.16,1.022);O.add(br);
 const cornea=new T.Mesh(new T.SphereGeometry(.56,32,16,0,PI*2,0,PI/2.6),std({color:'#ffffff',transparent:true,opacity:.12,roughness:0,metalness:.4}));cornea.rotation.x=PI/2;cornea.position.z=.62;O.add(cornea);
 /* pálpebras: duas cascas que fecham (piscar) */
 const pel=std({color:'#F2C9A8',roughness:.6,side:T.DoubleSide});CT.palp=[0,1].map(k=>{const p=new T.Mesh(new T.SphereGeometry(1.04,40,20,0,PI*2,0,PI/2),pel);p.rotation.x=k?PI+.9:-.9;O.add(p);return p});
 [0,1].forEach(k=>{const c=new T.Mesh(new T.TorusGeometry(1.04,.035,8,48,PI),std({color:'#231819'}));c.rotation.z=k?PI:0;c.visible=false;O.add(c)});
 /* lâmpada que acende/apaga (claro → escuro) */
 CT.lamp=new T.Group();const bulbo=new T.Mesh(new T.SphereGeometry(.35,24,16),emis('#fff2b0',2.5));CT.lamp.add(bulbo);cyl(.16,.18,.3,std({color:'#8a8f98',metalness:.7}),0,-.4,0,CT.lamp,16);CT.lampG=glowSpr('#fff2b0',3,.9);CT.lamp.add(CT.lampG);CT.lamp.position.set(2.0,3.0,-1.8);gp.add(CT.lamp);CT.bulbo=bulbo;
 CT.lampL=new T.PointLight('#fff2c0',2.4,10,1.5);CT.lampL.position.set(1.8,2.6,0);gp.add(CT.lampL);
 const hemi=new T.HemisphereLight('#8a9aff','#1a1d3a',.7);gp.add(hemi);const lu=dirL(gp,'#ffffff',.8,v3(3,5,6),v3(0,1,-1.5),6,2048);CT.olhoHemi=hemi;
 return{nome:'Olho em corte',bg:'#151a3a',hemi,sol:lu,expo:.8,realce:{dofB:.2,refl:0,bloom:.5,lim:.75}}});
/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{if(CT.olho)CT.olho.rotation.set(0,0,0);if(CT.palp)CT.palp.forEach((p,k)=>p.rotation.x=k?PI+.9:-.9);CT.camadas.forEach(c=>{c.position.x=c.userData.x0;c.material.emissive.set('#000000');c.material.opacity=.42;c.scale.x=.62});CT.rachaM.material.opacity=0;CT.furoMG.material.opacity=0;
 CT.setas.forEach(s=>{s.visible=false});CT.ar.forEach(a=>a.m.visible=false);CT.vapor.forEach(v=>v.s.material.opacity=0);
 CT.furoG.material.opacity=0;CT.nevoa.material.opacity=0;CT.gelo.material.opacity=0;CT.gotas.forEach(g=>g.s.material.opacity=0)};
const gap=k=>{const [e,m,i]=CT.camadas;e.position.x=-.4-.25*k;m.position.x=-.15;i.position.x=.25+.25*k;CT.furoM.position.x=-.12;CT.furoMG.position.x=-.1;CT.rachaM.position.x=e.position.x-.03};
const setas=(t,alvo,k=1)=>CT.setas.forEach((s,i)=>{s.visible=true;const ph=(t*1.6+i*.13)%1;s.position.x=alvo+.75-CV.V05.f(ph)*.4;s.scale.setScalar(k)});
Object.assign(FX,{
 limpa:{s(){reset()}},
 furoBrilha:{s(){reset()},u(t){CT.furoG.material.opacity=.5+.4*Math.sin(t*6)}},
 empurra:{s(){reset();gap(0)},u(t){setas(t,.25);const k=CV.V04.f(cl01(t/.5));CT.camadas.forEach((c,i)=>c.position.x=c.userData.x0-.03*Math.sin(t*5)*k)}},
 leque:{s(){reset()},u(t){gap(CV.V11.f(cl01((t-.15)/.6)))}},
 furo:{s(){reset();gap(1)},u(t){CT.furoMG.material.opacity=.6+.35*Math.sin(t*7)}},
 fluxo:{s(){reset();gap(1)},u(t){CT.furoMG.material.opacity=.5;CT.ar.forEach(a=>{const k=((t*.5+a.d)%1);a.m.visible=true;
  /* entra pelo lado de dentro, converge no furo, espalha entre a camada de fora e a do meio */
  let x,y,z;if(k<.5){const q=CV.V05.f(k*2);x=lp(.15,-.12,q);y=lp(a.y,-.55,q);z=lp(a.z,0,q)}else{const q=CV.V05.f((k-.5)*2);x=lp(-.12,-.4,q);y=lp(-.55,a.y,q);z=lp(0,a.z,q)}a.m.position.set(x,y,z)})}},
 esforco:{s(){reset();gap(1)},u(t){setas(t,-.4,1.1);const [e,m]=CT.camadas;const k=CV.V04.f(cl01(t/.5));e.material.emissive.setRGB(.7*k,.12*k,.05*k);e.scale.x=.62+.15*Math.abs(Math.sin(t*9))*k;m.material.emissive.setRGB(0,.12*k,.25*k)}},
 descansa:{s(){reset();gap(1)},u(t){setas(t,-.4,.9);const [e,m]=CT.camadas;e.material.emissive.setRGB(.6,.1,.04);m.material.emissive.setRGB(0,.15+.08*Math.sin(t*2),.3)}},
 racha:{s(){reset();gap(1)},u(t){const t0=tR('rachaT');setas(t,-.4,1.1);const [e,m]=CT.camadas;e.material.emissive.setRGB(.7,.12,.05);CT.rachaM.material.opacity=t>t0?Math.min(1,(t-t0)*6):0}},
 assume:{s(){reset();gap(1)},u(t){const [e,m]=CT.camadas;CT.rachaM.material.opacity=1;e.material.opacity=.25;const k=CV.V09.f(cl01(t/.5));setas(t,lp(-.4,-.15,k),1.0);m.material.emissive.setRGB(.55*k,.25*k,.05*k)}},
 vaporCorte:{s(){reset();gap(1)},u(t){CT.vapor.forEach((v,i)=>{const k=(t*.4+v.d)%1;v.s.material.opacity=.5*Math.sin(k*PI);v.s.position.set(lp(.1,-.3,CV.V05.f(k)),-.55+Math.sin(i)*.2*k,Math.cos(i)*.3*k)})}},
 vapor:{s(){reset()},u(t){CT.furoG.material.opacity=.4;CT.nevoa.material.opacity=.75*(1-CV.V05.f(cl01(t/Math.max(1,SH.dur-.3))));
  CT.gotas.forEach(g=>{const k=cl01((t-g.d*.8)/1.4);g.s.material.opacity=k>0&&k<1?.8:0;g.s.position.set(-.025,lp(g.y,-.3,CV.V05.f(k)),lp(g.z,0,CV.V05.f(k)))})}},
 gelo:{s(){reset()},u(t){CT.gelo.material.opacity=.85;CT.furoG.material.opacity=.3+.2*Math.sin(t*4)}},
 apaga:{s(){reset();CT.lzD.forEach(o=>luzK(o,1))},u(t){const k=t<tR('apT')?1:lp(1,.22,CV.V04.f(cl01((t-tR('apT'))/.3)));CT.lzD.forEach(o=>luzK(o,k))}},
 escuro:{s(){reset();CT.lzD.forEach(o=>luzK(o,1))},u(t){const t0=tR('apT');const k=t<t0?1:(t-t0<.08||(t-t0>.2&&t-t0<.26))?.6:.05;CT.lzD.forEach(o=>luzK(o,k))}},
 breu:{s(){reset();CT.lzD.forEach(o=>luzK(o,.05))}},
 breuN:{s(){reset();CT.lzN.forEach(o=>luzK(o,.06));CT.chaoN.forEach(d=>d.material.emissiveIntensity=0)}},
 meiaN:{s(){reset();CT.lzN.forEach(o=>luzK(o,.25));CT.chaoN.forEach(d=>d.material.emissiveIntensity=0)}},
 dimN:{s(){reset();CT.lzN.forEach(o=>luzK(o,.25));CT.chaoN.forEach(d=>d.material.emissiveIntensity=0)},u(t){const k=CV.V05.f(cl01((t-.2)/1.0));CT.lzN.forEach(o=>luzK(o,lp(1,.25,k)));CT.chaoN.forEach((d,i)=>d.material.emissiveIntensity=t>.5+i*.004?2.2:0)}},
 chaoN:{s(){reset();CT.lzN.forEach(o=>luzK(o,.25));CT.chaoN.forEach(d=>d.material.emissiveIntensity=2.2)},u(t){CT.chaoN.forEach((d,i)=>d.material.emissiveIntensity=1.6+.8*Math.sin(t*4-i*.3))}},
 persiana:{s(){reset();CT.lzN.forEach(o=>luzK(o,.25));CT.chaoN.forEach(d=>d.material.emissiveIntensity=2.2);CT.shadeN.position.y=0},u(t){const k=CV.V04.f(cl01((t-tR('abT'))/.45));CT.shadeN.position.y=k*.9;CT.shadeN.scale.y=1-k*.9}},
 janN:{s(){reset();CT.lzN.forEach(o=>luzK(o,.25));CT.chaoN.forEach(d=>d.material.emissiveIntensity=2.2);CT.shadeN.position.y=.9;CT.shadeN.scale.y=.1}},
 claroEscuro:{s(){},u(t){const t0=tR('apT');const on=t<t0;CT.bulbo.material.emissiveIntensity=on?2.5:.05;CT.lampG.material.opacity=on?.9:0;CT.lampL.intensity=on?2.4:0;CT.olhoHemi.intensity=on?.7:.12;CT.pup.scale.setScalar(on?.6:.6)}},
 cego:{s(){},u(t){CT.bulbo.material.emissiveIntensity=.05;CT.lampG.material.opacity=0;CT.lampL.intensity=0;CT.olhoHemi.intensity=.15;CT.pup.scale.setScalar(.6);CT.olho.rotation.y=.35*Math.sin(t*2.2);CT.olho.rotation.x=.1*Math.sin(t*1.3)}},
 pupila:{s(){},u(t){CT.bulbo.material.emissiveIntensity=.05;CT.lampG.material.opacity=0;CT.lampL.intensity=0;CT.olhoHemi.intensity=lp(.15,.4,cl01(t/SH.dur));CT.olho.rotation.set(0,0,0);CT.pup.scale.setScalar(lp(.6,1.9,CV.V05.f(cl01((t-.2)/(SH.dur-.4)))))}},
 pronto:{s(){},u(t){CT.bulbo.material.emissiveIntensity=.05;CT.lampG.material.opacity=0;CT.lampL.intensity=0;CT.olhoHemi.intensity=.4;CT.olho.rotation.set(0,.15*Math.sin(t*1.5),0);CT.pup.scale.setScalar(1.9)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
