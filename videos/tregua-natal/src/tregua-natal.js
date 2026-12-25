/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: A trégua de Natal de 1914 (roteiro 45; biblioteca: CEN-148 trincheira no inverno, CEN-149 terra de ninguém com neve) =================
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
/* ================= Cenários do roteiro 45 "A trégua de Natal de 1914": CEN-148 trincheira no inverno (noite), CEN-149 terra de ninguém com neve (dia) ================= */
const sombraC=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.lama=cvs(512,512,(g,w,h)=>{g.fillStyle='#5a4632';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){const v=sr()*40;g.fillStyle=`rgba(${70+v},${54+v},${36+v},.5)`;g.fillRect(sr()*w,sr()*h,3,3)}for(let i=0;i<40;i++){g.fillStyle='rgba(40,30,20,.4)';g.beginPath();g.ellipse(sr()*w,sr()*h,10+sr()*40,5+sr()*14,sr()*3,0,7);g.fill()}});
TXC.neve=cvs(512,512,(g,w,h)=>{g.fillStyle='#EEF2F8';g.fillRect(0,0,w,h);for(let i=0;i<4000;i++){const v=sr()*20;g.fillStyle=`rgba(${200+v},${210+v},${230+v},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}for(let i=0;i<30;i++){g.fillStyle='rgba(180,195,220,.3)';g.beginPath();g.ellipse(sr()*w,sr()*h,20+sr()*50,6+sr()*14,sr()*3,0,7);g.fill()}});
TXC.tabuas=cvs(512,512,(g,w,h)=>{for(let x=0;x<8;x++){const v=sr()*25;g.fillStyle=`rgb(${110+v},${78+v},${48+v})`;g.fillRect(x*64,0,60,h);g.fillStyle='rgba(40,25,10,.5)';g.fillRect(x*64+60,0,4,h)}for(let i=0;i<300;i++){g.strokeStyle='rgba(60,40,20,.25)';g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);g.lineTo(x+2,y+30);g.stroke()}});
const notaTex=cvs(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#ffffff';g.strokeStyle='#231819';g.lineWidth=8;g.beginPath();g.ellipse(44,96,24,17,-.4,0,7);g.fill();g.stroke();g.beginPath();g.rect(62,20,10,78);g.fill();g.stroke();g.beginPath();g.moveTo(66,20);g.quadraticCurveTo(110,30,100,66);g.quadraticCurveTo(96,44,70,44);g.closePath();g.fill();g.stroke()});
const bolaTex=cvs(256,128,(g,w,h)=>{g.fillStyle='#8A5A2E';g.fillRect(0,0,w,h);g.strokeStyle='#4a2e14';g.lineWidth=5;for(let x=0;x<w;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}g.beginPath();g.moveTo(0,h/2);g.lineTo(w,h/2);g.stroke();g.strokeStyle='#d8c8a0';g.lineWidth=3;for(let y=h/2-12;y<h/2+14;y+=6){g.beginPath();g.moveTo(w*.48,y);g.lineTo(w*.52,y);g.stroke()}});
/* uma trincheira de cada lado e a terra de ninguém no meio (nada de bandeiras ou insígnias) */
const frente=(dia)=>gp=>{const chaoM=dia?bump(std({map:rep(TXC.neve,10,10),roughness:.6}),.03):bump(std({map:rep(TXC.neve,10,10),roughness:.35,color:'#b8c0dc'}),.03);
 const meio=plane(60,17,chaoM,gp);meio.rotation.x=-PI/2;meio.position.set(0,1.5,-9.5);
 const atras=plane(60,20,chaoM,gp);atras.rotation.x=-PI/2;atras.position.set(0,1.5,14);const longe=plane(60,30,chaoM,gp);longe.rotation.x=-PI/2;longe.position.set(0,1.5,-37);
 const lamaM=bump(std({map:rep(TXC.lama,6,1),roughness:.7,color:dia?'#a89a8a':'#8a8090'}),.05),tabM=std({map:rep(TXC.tabuas,8,1),roughness:.7});
 const sacoM=std({map:TXM.saco,roughness:.9,color:dia?'#e8e2d0':'#a8a090'}),sacoN=std({color:'#ffffff',roughness:.8});
 [[1,-1.0,3.4],[-1,-18.0,-22]].forEach(([k,zp,zb])=>{
  const fl=plane(60,Math.abs(zb-zp),tabM,gp);fl.rotation.x=-PI/2;fl.position.set(0,.01,(zp+zb)/2);
  const par=box(60,1.5,.3,lamaM,0,.75,zp-k*.15,gp);const fundo=box(60,1.5,.3,lamaM,0,.75,zb+k*.15,gp);
  /* sacos de areia em duas fileiras no alto do parapeito */
  for(let r=0;r<2;r++)for(let x=-14;x<14;x+=.62){const sb=new T.Mesh(new T.SphereGeometry(.32,10,6),sacoM);sb.scale.set(1,.42,.62);sb.position.set(x+(r%2)*.31,1.62+r*.24,zp-k*.15);sb.castShadow=sb.receiveShadow=true;gp.add(sb);
   if(dia||r===1){const n=new T.Mesh(new T.SphereGeometry(.3,10,4,0,PI*2,0,PI*.4),sacoN);n.scale.set(1,.3,.6);n.position.set(sb.position.x,sb.position.y+.08,sb.position.z);gp.add(n)}}
  /* degrau de tiro, escoras de madeira, lanternas */
  box(60,.4,.5,tabM,0,.2,zp+k*.35,gp);for(let x=-12;x<13;x+=2.4){box(.14,1.6,.14,tabM,x,.8,zp+k*.02,gp)}
  if(!dia)for(let x=-9;x<10;x+=4.5){const lg=glowSpr('#FFC86A',.9,.9);lg.position.set(x,1.3,zp+k*.25);gp.add(lg);const pl=new T.PointLight('#FFB060',.5,4,2);pl.position.copy(lg.position);gp.add(pl)}});
 /* arame farpado ao longe e árvores peladas */
 const fer=std({color:'#3a3632',roughness:.8});for(const z of [-6,-13])for(let x=-14;x<14;x+=1.4){cyl(.03,.03,.9,fer,x,1.9,z,gp,5);const a=cyl(.01,.01,1.4,fer,x+.7,2.1+Math.sin(x)*.1,z,gp,4);a.rotation.z=PI/2+.15*Math.sin(x*3)}
 const galM=std({color:'#3a2e26',roughness:.9});[[-6,-9],[5,-11],[9,-7],[-10,-15],[2,-30],[-4,10]].forEach(([x,z])=>{cyl(.08,.14,2.6,galM,x,2.8,z,gp,7);for(let k=0;k<5;k++){const b=cyl(.02,.04,1.0,galM,x+Math.cos(k*2.3)*.35,3.4+k*.25,z+Math.sin(k*2.3)*.35,gp,4);b.rotation.set(Math.sin(k*2.3)*.8,0,-Math.cos(k*2.3)*.8)}});
 /* velinhas e arvorezinhas no parapeito do outro lado (aparecem uma a uma) */
 CT[dia?'velasD':'velas']=[];for(let i=0;i<18;i++){const x=-8+i*.95+(sr()-.5)*.3,v=new T.Group();
  if(i%4===1){const ar=new T.Mesh(new T.ConeGeometry(.22,.6,8),std({color:'#2E6A3A',roughness:.8}));ar.position.y=.3;v.add(ar);for(let k=0;k<4;k++){const l=glowSpr(['#FFD27A','#FF6A5A','#9fd0ff'][k%3],.14,.9);l.position.set(Math.cos(k*1.6)*.13,.15+k*.1,Math.sin(k*1.6)*.13);v.add(l)}}
  else{cyl(.03,.03,.14,std({color:'#f4f0e6'}),0,.07,0,v,8);const ch=glowSpr('#FFC060',.35,.95);ch.position.y=.2;v.add(ch)}
  v.position.set(x,1.9,-17.95);gp.add(v);CT[dia?'velasD':'velas'].push(v)}
 const nv=new T.BufferGeometry();const P=[];for(let i=0;i<1400;i++)P.push((sr()-.5)*30,sr()*10,(sr()-.5)*30-6);nv.setAttribute('position',new T.Float32BufferAttribute(P,3));const nvM=new T.PointsMaterial({color:'#ffffff',size:.06,transparent:true,opacity:.85});const neve=new T.Points(nv,nvM);gp.add(neve);
 if(dia){CT.bola=new T.Mesh(new T.SphereGeometry(.13,20,14),std({map:bolaTex,roughness:.6}));CT.bola.castShadow=true;gp.add(CT.bola)}
 if(!dia){const po=new T.Mesh(new T.CircleGeometry(.5,24),std({color:'#2a2a30',roughness:.15,metalness:.3}));po.rotation.x=-PI/2;po.position.set(.4,.02,.4);gp.add(po)}
 CT[dia?'notasD':'notas']=[];for(let i=0;i<12;i++){const m=new T.Sprite(new T.SpriteMaterial({map:notaTex,transparent:true,depthWrite:false}));m.scale.setScalar(.2);m.visible=false;gp.add(m);CT[dia?'notasD':'notas'].push({m,d:sr()})}
 const hemi=new T.HemisphereLight(dia?'#dfe8f8':'#6a7ac0',dia?'#9aa0b0':'#2a2438',dia?.9:.8);gp.add(hemi);
 const lu=dia?dirL(gp,'#ffe8cc',1.5,v3(-18,10,-14),v3(0,1,-8),18,2048):dirL(gp,'#9ab0ff',.7,v3(10,20,-10),v3(0,1,-8),18,2048);
 return{nome:dia?'Terra de ninguém com neve':'Trincheira no inverno à noite',ceu:dia?'dia':'noite',fog:dia?['#dde4ee',14,70]:['#141a34',12,60],hemi,sol:lu,expo:dia?.7:.95,realce:{dofB:.28,refl:dia?.05:.1,bloom:dia?.3:.6,lim:dia?.85:.7},
  upd(t){const a=nv.attributes.position;for(let i=0;i<a.count;i++){let y=a.getY(i)-.012;if(y<0)y+=10;a.setY(i,y);a.setX(i,a.getX(i)+Math.sin(t+i)*.002)}a.needsUpdate=true}}};
mkEnv('trinchN',frente(false));mkEnv('terraD',frente(true));

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
const reset=()=>{CT.velas.forEach(v=>v.visible=false);CT.velasD.forEach(v=>v.visible=false);CT.notas.concat(CT.notasD).forEach(n=>n.m.visible=false);CT.bola.visible=false};
const notasDe=(L,id,t)=>{const c=CB(id);if(!c||!c.vis)return;L.forEach(o=>{o.m.visible=true;const k=(t*.4+o.d)%1;o.m.position.set(c.x+(o.d-.5)*1.0+Math.sin(t*2+o.d*9)*.12,(c.y||0)+1.9+k*1.3,c.z+.2);o.m.material.opacity=Math.sin(k*PI);o.m.material.rotation=Math.sin(t*3+o.d*6)*.3})};
Object.assign(FX,{
 limpa:{s(){reset()}},
 velas:{s(){reset()},u(t){CT.velas.forEach((v,i)=>{const t0=tR('v0')+i*(SH.vd||.12),k=CV.V11.f(cl01((t-t0)/.35));v.visible=t>=t0;v.scale.setScalar(Math.max(.001,k))})}},
 velasT:{s(){reset();CT.velas.forEach(v=>{v.visible=true;v.scale.setScalar(1)})},u(t){CT.velas.forEach((v,i)=>v.children.forEach(c=>{if(c.isSprite)c.material.opacity=.75+.25*Math.sin(t*9+i)}))}},
 cantam:{s(){reset();CT.velas.forEach(v=>{v.visible=true;v.scale.setScalar(1)})},u(t){notasDe(CT.notas,SH.canta||'karl',t)}},
 bolaQ:{s(){reset()},u(t){CT.bola.visible=true;const p=(t*1.3)%1;CT.bola.position.set(lp(SH.bx0!=null?SH.bx0:-1.2,SH.bx1!=null?SH.bx1:1.2,t/Math.max(1,SH.dur)),1.63+Math.abs(Math.sin(p*PI))*.7*Math.exp(-t*.4),-8);CT.bola.rotation.z=-t*5}},
 chute:{s(){reset()},u(t){CT.bola.visible=true;const k=cl01((t-tR('ch'))/.8);const a=SH.bA||[-.5,-8],b=SH.bB||[1.8,-9.5];CT.bola.position.set(lp(a[0],b[0],CV.V05.f(k)),1.63+Math.sin(k*PI)*1.4,lp(a[1],b[1],CV.V05.f(k)));CT.bola.rotation.z=-t*8}},
 jogo:{s(){reset()},u(t){CT.bola.visible=true;const k=(t*.7)%1,seg=Math.floor(t*.7)%2;const xa=seg?1.6:-1.6,xb=-xa;CT.bola.position.set(lp(xa,xb,CV.V05.f(k)),1.63+Math.sin(k*PI)*.9,-8.5+Math.sin(t)*.4);CT.bola.rotation.z=-t*8}},
 bolaParada:{s(){reset()},u(t){CT.bola.visible=true;CT.bola.position.set(.3,1.63,-8.4);CT.bola.rotation.set(0,0,0)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
