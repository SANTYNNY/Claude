/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O homem que desconfiou do computador (biblioteca: CEN-142 sala de alerta, CEN-143 Terra vista do espaço) =================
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

/* ================= Cenários do roteiro 43 "O homem que desconfiou do computador": CEN-142 sala de alerta, CEN-143 céu com satélite ================= */
const sombraP=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
/* continentes genéricos (sem fronteiras nem nomes): manchas fixas */
const CONT=[[.18,.32,.10,.13],[.24,.62,.06,.14],[.47,.30,.06,.07],[.52,.52,.07,.13],[.68,.30,.16,.11],[.80,.66,.06,.05],[.62,.46,.05,.05]];
function mapa(g,w,h,cor,fundo,sem){g.fillStyle=fundo;g.fillRect(0,0,w,h);if(!sem){g.strokeStyle='rgba(120,200,255,.18)';g.lineWidth=2;for(let x=0;x<=w;x+=w/16){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}for(let y=0;y<=h;y+=h/8){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}}
 g.fillStyle=cor;CONT.forEach(([x,y,a,b],i)=>{g.beginPath();for(let k=0;k<24;k++){const t=k/24*PI*2,r=1+.18*Math.sin(t*3+i)+.1*Math.sin(t*7+i*2);g.lineTo((x+Math.cos(t)*a*r)*w,(y+Math.sin(t)*b*r)*h)}g.closePath();g.fill()})}
const telaC=document.createElement('canvas');telaC.width=1024;telaC.height=512;const telaG=telaC.getContext('2d');const telaT=new T.CanvasTexture(telaC);
let telaK='';
function desenhaTela(n,alerta,t){const k=n+'|'+alerta+'|'+Math.floor(t*6);if(k===telaK)return;telaK=k;const g=telaG,w=1024,h=512;
 mapa(g,w,h,alerta?'#5a2a2a':'#1e5a6a',alerta?'#2a0a0e':'#061a2a');
 /* base de lançamento (ponto) e alvo (ponto), setas */
 const ox=.27*w,oy=.36*h,tx=.70*w,ty=.30*h;for(let i=0;i<n;i++){const dy=(i-(n-1)/2)*Math.min(26,320/n);g.strokeStyle='#ff4a3a';g.lineWidth=5;g.setLineDash([16,10]);g.beginPath();g.moveTo(ox,oy+dy);g.quadraticCurveTo((ox+tx)/2,oy-120+dy,tx-30,ty+dy*.4);g.stroke();g.setLineDash([]);
  g.fillStyle='#ff4a3a';g.beginPath();g.moveTo(tx-30,ty+dy*.4);g.lineTo(tx-56,ty+dy*.4-14);g.lineTo(tx-52,ty+dy*.4+16);g.fill();const pi=.5+.5*Math.sin(t*10+i);g.beginPath();g.arc(ox,oy+dy,10+pi*6,0,7);g.fill()}
 if(alerta&&Math.floor(t*3)%2===0){g.strokeStyle='#ff3030';g.lineWidth=18;g.strokeRect(9,9,w-18,h-18)}
 if(!alerta){g.fillStyle='#5ad8ff';const a=t*.4;g.beginPath();g.arc(w/2+Math.cos(a)*300,h/2+Math.sin(a)*120,6,0,7);g.fill()}
 telaT.needsUpdate=true}
function console1(gp,x,z,ry){const c=new T.Group();const cin=std({color:'#5a6a64',roughness:.6,metalness:.2});box(1.6,.8,.7,cin,0,.4,0,c);const tp=box(1.6,.06,.8,std({color:'#3a4440',roughness:.5}),0,.82,0,c);
 const pn=box(1.5,.5,.06,std({color:'#2a3430',roughness:.5}),0,1.1,-.32,c);pn.rotation.x=-.3;const L=[];for(let i=0;i<10;i++){const b=new T.Mesh(new T.CylinderGeometry(.03,.03,.03,10),std({color:['#ff4a3a','#5adf6a','#f2c230','#5ad8ff'][i%4],emissive:['#ff4a3a','#5adf6a','#f2c230','#5ad8ff'][i%4],emissiveIntensity:.8}));b.rotation.x=PI/2-.3;b.position.set(-.6+(i%5)*.3,1.12+Math.floor(i/5)*.14,-.27);c.add(b);L.push(b)}
 const mon=box(.5,.36,.05,std({color:'#0a2a3a',emissive:'#1e6a8a',emissiveIntensity:.8}),.4,1.12,-.25,c);if(!window.radarT){const rc=document.createElement('canvas');rc.width=rc.height=256;window.radarC=rc;window.radarT=new T.CanvasTexture(rc)}mon.material=new T.MeshBasicMaterial({map:radarT,toneMapped:false});c.userData.L=L;c.userData.mon=mon;c.position.set(x,0,z);c.rotation.y=ry||0;gp.add(sombraP(c));return c}

/* ---------- CEN-142: sala de alerta ---------- */
mkEnv('alerta',gp=>{const pi=plane(16,16,std({color:'#3a403e',roughness:.4,metalness:.2}),gp);pi.rotation.x=-PI/2;pi.position.z=-3;
 box(16,4.4,.2,std({color:'#2a3238',roughness:.8}),0,2.2,-6,gp);[-1,1].forEach(k=>box(.2,4.4,12,std({color:'#2e363c',roughness:.8}),k*5,2.2,-1,gp));box(16,.1,12,std({color:'#1e2428'}),0,4.4,-1,gp);
 CT.tela=plane(6.4,3.2,new T.MeshBasicMaterial({map:telaT,toneMapped:false}),gp);CT.tela.position.set(0,2.4,-5.88);box(6.7,3.5,.1,std({color:'#111'}),0,2.4,-5.95,gp);
 CT.cons=[];[[-2.4,-3.4,0],[0,-3.6,0],[2.4,-3.4,0],[-2.6,-.8,.3],[2.6,-.8,-.3]].forEach(([x,z,r])=>CT.cons.push(console1(gp,x,z,r)));
 CT.mesa=new T.Group();box(1.8,.06,.9,std({color:'#6a5a48',roughness:.6}),0,.78,0,CT.mesa);[-1,1].forEach(x=>[-1,1].forEach(z=>box(.06,.78,.06,std({color:'#3a3a3a'}),x*.8,.39,z*.4,CT.mesa)));
 CT.fone=new T.Group();box(.34,.12,.24,std({color:'#c8201e',roughness:.4}),0,.06,0,CT.fone);const mf=cyl(.04,.04,.36,std({color:'#c8201e',roughness:.4}),0,.18,0,CT.fone,10);mf.rotation.z=PI/2;[-1,1].forEach(k=>cyl(.06,.06,.05,std({color:'#c8201e'}),k*.18,.18,0,CT.fone,10));CT.fone.position.set(.4,.82,.1);CT.mesa.add(CT.fone);
 box(.4,.3,.05,std({color:'#0a2a3a',emissive:'#1e6a8a',emissiveIntensity:.8}),-.5,1.0,-.3,CT.mesa);CT.cafe=cyl(.05,.04,.1,std({color:'#f4f2ec'}),-.1,.86,.2,CT.mesa,12);CT.mesa.position.set(0,0,-.6);gp.add(sombraP(CT.mesa));
 CT.relP=new T.Group();cyl(.4,.4,.06,std({color:'#f4f0e6'}),0,0,0,CT.relP,32).rotation.x=PI/2;CT.relP.add(new T.Mesh(new T.TorusGeometry(.4,.04,8,32),std({color:'#2a2a2a'})));CT.pM=box(.03,.3,.02,std({color:'#231819'}),0,.13,.05,CT.relP);CT.pH=box(.03,.2,.02,std({color:'#231819'}),0,.09,.05,CT.relP);CT.relP.position.set(4.88,3.2,-3);CT.relP.rotation.y=-PI/2;gp.add(CT.relP);
 CT.luzA=[];for(let i=0;i<3;i++){const l=new T.PointLight('#ff2a2a',0,10);l.position.set(-3+i*3,4,-2);gp.add(l);CT.luzA.push(l)}CT.sirene=[];[-4.6,4.6].forEach(x=>{const s=new T.Mesh(new T.SphereGeometry(.15,12,8),std({color:'#ff2a2a',emissive:'#ff2a2a',emissiveIntensity:0}));s.position.set(x,3.8,-5.7);gp.add(s);CT.sirene.push(s)});
 const hemi=new T.HemisphereLight('#8ab8e8','#2a3038',.7);gp.add(hemi);const lu=dirL(gp,'#a8c8f0',1.0,v3(2,8,4),v3(0,0,-2),10,2048);CT.hemiA=hemi;CT.solA=lu;
 return{nome:'Sala de alerta',ceu:'noite',bg:'#0a1420',fog:['#0a1420',14,60],hemi,sol:lu,expo:.62,realce:{dofB:.3,refl:.3,bloom:.6,lim:.8},
  upd(t){desenhaTela(SH.n||0,!!SH.al,t);{const g=radarC.getContext('2d');g.fillStyle='#041a0c';g.fillRect(0,0,256,256);g.strokeStyle='rgba(90,255,120,.5)';g.lineWidth=2;[40,80,120].forEach(r=>{g.beginPath();g.arc(128,128,r,0,7);g.stroke()});g.beginPath();g.moveTo(8,128);g.lineTo(248,128);g.moveTo(128,8);g.lineTo(128,248);g.stroke();const a=t*2.2;const gr=g.createConicGradient?g.createConicGradient(a,128,128):null;g.strokeStyle='#7aff8a';g.lineWidth=4;g.beginPath();g.moveTo(128,128);g.lineTo(128+Math.cos(a)*120,128+Math.sin(a)*120);g.stroke();radarT.needsUpdate=true}CT.cons.forEach((c,j)=>c.userData.L.forEach((b,i)=>b.material.emissiveIntensity=(Math.sin(t*3+i*1.7+j)>0?.9:.2)))}}});

/* ---------- CEN-143: céu com satélite (Terra vista do espaço) ---------- */
const terraC=cvs(1024,512,(g,w,h)=>{mapa(g,w,h,'#4E8A3A','#1e5a9a',1);for(let i=0;i<120;i++){g.fillStyle=`rgba(255,255,255,${.25+sr()*.4})`;g.beginPath();g.ellipse(sr()*w,sr()*h,20+sr()*50,6+sr()*12,sr(),0,7);g.fill()}});
function satelite(){const s=new T.Group();const ou=std({color:'#d8b050',metalness:.5,roughness:.4,emissive:'#3a2a10',emissiveIntensity:.5});box(.5,.6,.5,ou,0,0,0,s);const pnl=std({color:'#1e3a7a',metalness:.5,roughness:.3,emissive:'#0a1a4a',emissiveIntensity:.4});[-1,1].forEach(k=>{box(1.4,.04,.5,pnl,k*1.0,0,0,s);cyl(.02,.02,.3,std({color:'#aaa'}),k*.3,0,0,s,6).rotation.z=PI/2});
 const an=new T.Mesh(new T.ConeGeometry(.18,.2,16,1,true),std({color:'#e8e8e8',side:T.DoubleSide}));an.rotation.x=PI;an.position.y=-.4;s.add(an);return s}
mkEnv('espaco',gp=>{CT.terra=new T.Mesh(new T.SphereGeometry(12,64,40),std({map:terraC,roughness:.8}));CT.terra.position.set(0,-13,-4);CT.terra.rotation.x=PI/2;gp.add(CT.terra);
 const atm=new T.Mesh(new T.SphereGeometry(12.4,48,32),new T.MeshBasicMaterial({color:'#7ac0ff',transparent:true,opacity:.18,side:T.BackSide,blending:T.AdditiveBlending,depthWrite:false}));atm.position.copy(CT.terra.position);gp.add(atm);
 const est=new T.BufferGeometry();const P=[];for(let i=0;i<800;i++){const a=sr()*PI*2,b=(sr()-.5)*PI,r=150;P.push(Math.cos(a)*Math.cos(b)*r,Math.sin(b)*r,Math.sin(a)*Math.cos(b)*r)}est.setAttribute('position',new T.Float32BufferAttribute(P,3));gp.add(new T.Points(est,new T.PointsMaterial({color:'#ffffff',size:.6})));
 CT.sat=satelite();CT.sat.position.set(1.2,1.4,-1);gp.add(sombraP(CT.sat));CT.solE=glowSpr('#fff0c0',14,1);CT.solE.position.set(-30,8,-60);gp.add(CT.solE);
 CT.nuvB=[];for(let i=0;i<7;i++){const n=glowSpr('#ffffff',1.6,.0);n.position.set(-1.6+i*.5,-1.02+Math.sin(i)*.05,-2.2+(i%2)*.4);gp.add(n);CT.nuvB.push(n)}
 const mkL=(a,b,c)=>{const m=new T.Mesh(new T.TubeGeometry(new T.LineCurve3(a,b),4,.03,6),new T.MeshBasicMaterial({color:c,transparent:true,opacity:0,toneMapped:false}));gp.add(m);return m};
 CT.raioS=[0,1,2].map(i=>mkL(v3(-9,4+i*.4,-8),v3(-.6+i*.4,-1,-2.0),'#fff0a0'));CT.raioR=[0,1,2].map(i=>mkL(v3(-.6+i*.4,-1,-2.0),v3(1.2,1.2,-1),'#ff6a4a'));
 const hemi=new T.HemisphereLight('#a8c8ff','#2a2a4a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d0',2.2,v3(-30,8,-20),v3(0,0,-2),16,2048);
 return{nome:'Terra vista do espaço',ceu:'noite',bg:'#02040a',fog:['#02040a',80,400],hemi,sol:lu,expo:.62,realce:{dofB:.15,refl:0,bloom:.7,lim:.78},
  upd(t){CT.terra.rotation.z=t*.02;CT.sat.rotation.y=Math.sin(t*.3)*.2;CT.sat.position.x=1.2+t*.05}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const rstP=()=>{CT.luzA.forEach(l=>l.intensity=0);CT.sirene.forEach(s=>s.material.emissiveIntensity=0);CT.hemiA.color.set('#8ab8e8');CT.hemiA.intensity=.7;CT.solA.color.set('#a8c8f0');CT.solA.intensity=1.0;CT.fone.position.set(.4,.82,.1);CT.fone.rotation.set(0,0,0);
 CT.nuvB.forEach(n=>n.material.opacity=0);CT.raioS.concat(CT.raioR).forEach(m=>m.material.opacity=0);CT.pM.rotation.z=0;CT.pH.rotation.z=-1}
const pisca=t=>{const on=Math.floor(t*2.5)%2===0;CT.luzA.forEach(l=>l.intensity=on?3:.6);CT.sirene.forEach(s=>s.material.emissiveIntensity=on?2:.2);CT.hemiA.color.set('#ff8a8a');CT.hemiA.intensity=on?.8:.5;CT.solA.color.set('#ff9a8a')};
Object.assign(FX,{
 limpa:{s(){rstP()}},
 calmo:{s(){rstP()}},
 alarme:{s(){rstP()},u(t){if(t>=tR('alT'))pisca(t-tR('alT'))}},
 contagem:{s(){rstP()},u(t){pisca(t);const T0=SH.n0||0,T1=SH.n1||T0;const ts=SH.nt||[];let n=T0;ts.forEach((x,i)=>{if(t>=x)n=T0+i+1});SH.n=Math.min(T1,n)}},
 telefone:{s(){rstP()},u(t){pisca(t);if(SH.pega){const k=CV.V04.f(cl01((t-tR('pegaT'))/.5));CT.fone.position.set(.4-k*.2,.82+k*.3,.1-k*.15);CT.fone.rotation.x=-k*.4}}},
 espera:{s(){rstP()},u(t){pisca(t*.5);CT.pM.rotation.z=-t*2.4;CT.pH.rotation.z=-1-t*.2}},
 alivio:{s(){rstP()}},
 reflexo:{s(){rstP()},u(t){const k1=CV.V11.f(cl01(t/.6)),k2=CV.V11.f(cl01((t-.7)/.5)),k3=CV.V11.f(cl01((t-1.3)/.5));CT.raioS.forEach(m=>m.material.opacity=k1);CT.nuvB.forEach(n=>n.material.opacity=k2*(.8+.2*Math.sin(t*8)));CT.raioR.forEach(m=>m.material.opacity=k3)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
