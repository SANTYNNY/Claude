/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O homem da montanha (biblioteca: CEN-121 vilarejo, CEN-122 paredão, CEN-123 caminho aberto) =================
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

/* ================= Cenários do roteiro 34 "O homem da montanha": CEN-121 vilarejo ao pé da montanha, CEN-122 paredão de rocha, CEN-123 o caminho aberto ================= */
const sombraH=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
TXC.rocha=cvs(512,512,(g,w,h)=>{g.fillStyle='#8a8478';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*60;g.fillStyle=`rgba(${100+v},${95+v},${85+v},.45)`;g.fillRect(sr()*w,sr()*h,3,3)}
 for(let i=0;i<40;i++){g.strokeStyle=`rgba(40,36,30,${.3+sr()*.4})`;g.lineWidth=2+sr()*3;g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(sr()-.5)*70;y+=sr()*50;g.lineTo(x,y)}g.stroke()}
 for(let i=0;i<30;i++){g.fillStyle=`rgba(200,190,170,${sr()*.25})`;g.beginPath();g.ellipse(sr()*w,sr()*h,10+sr()*30,4+sr()*10,sr()*3,0,7);g.fill()}});
TXC.terra=cvs(512,512,(g,w,h)=>{g.fillStyle='#C8A070';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*50;g.fillStyle=`rgba(${160+v},${120+v},${80+v*.6},.45)`;g.fillRect(sr()*w,sr()*h,3,3)}for(let i=0;i<120;i++){g.fillStyle='rgba(110,90,70,.5)';g.beginPath();g.ellipse(sr()*w,sr()*h,3+sr()*6,2+sr()*4,sr()*3,0,7);g.fill()}});
TXC.barro=cvs(256,256,(g,w,h)=>{g.fillStyle='#C88A5A';g.fillRect(0,0,w,h);for(let i=0;i<2500;i++){g.fillStyle=`rgba(${150+sr()*60},${90+sr()*40},50,.3)`;g.fillRect(sr()*w,sr()*h,4,3)}g.strokeStyle='rgba(90,50,30,.35)';g.lineWidth=2;for(let i=0;i<20;i++){g.beginPath();const x=sr()*w,y=sr()*h;g.moveTo(x,y);g.lineTo(x+(sr()-.5)*40,y+sr()*30);g.stroke()}});
TXC.palha=cvs(256,256,(g,w,h)=>{g.fillStyle='#C8A048';g.fillRect(0,0,w,h);for(let i=0;i<600;i++){g.strokeStyle=`rgba(${120+sr()*100},${90+sr()*70},30,.6)`;g.lineWidth=1+sr()*2;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+(sr()-.5)*6,y+20+sr()*20);g.stroke()}});
TXC.chuva=cvs(256,512,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<220;i++){g.strokeStyle=`rgba(220,235,255,${.25+sr()*.4})`;g.lineWidth=1.5;const x=sr()*w,y=sr()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+40);g.stroke()}});
const ROCHA=std({map:rep(TXC.rocha,6,4),roughness:.9}),ROCHAp=std({map:rep(TXC.rocha,1,1),roughness:.85});
/* metade da montanha: caixa segmentada; o topo vira picos e a face do corredor fica reta (paredão) */
function meiaMontanha(sx){const W=26,D=12,H=12,geo=new T.BoxGeometry(W,H,D,52,24,24);const p=geo.attributes.position;
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const u=(x+W/2)/W;const lado=sx>0?u:1-u;const yy=(y+H/2)/H;
  const pico=Math.pow(Math.max(0,1-lado),.8)*.95+.05;const n=Math.sin(x*.7+z*.5)*.6+Math.sin(x*1.9-z*1.3)*.3+Math.sin(z*2.3)*.25;
  let ny=(y+H/2)*pico*(1+Math.sin(z*.4+x*.2)*.15)+yy*n*1.2;const face=lado<.02;
  let nx=x+(face?0:Math.sin(y*1.3+z)*.25*yy);let nz=z+(Math.abs(z)>D/2-.1?Math.sin(x+y)*.4:0);p.setXYZ(i,nx,ny-H/2,nz)}
 geo.computeVertexNormals();const m=new T.Mesh(geo,ROCHA);m.position.set(sx*(1+W/2),H/2-.01,-8);m.castShadow=m.receiveShadow=true;return m}
function pedregulhos(gp,n,cx,cz,R,s){for(let i=0;i<n;i++){const r=new T.Mesh(new T.DodecahedronGeometry(s*(.3+sr()*.7),0),ROCHAp);r.position.set(cx+(sr()-.5)*R,s*.2,cz+(sr()-.5)*R);r.rotation.set(sr()*3,sr()*3,sr()*3);r.scale.y=.7;gp.add(sombraH(r))}}
function casa(gp,x,z,r){const c=new T.Group();const pa=new T.Mesh(new T.CylinderGeometry(r,r*1.05,1.4,14),std({map:rep(TXC.barro,3,1),roughness:.95}));pa.position.y=.7;c.add(pa);
 const te=new T.Mesh(new T.ConeGeometry(r*1.35,1.3,14),std({map:rep(TXC.palha,4,2),roughness:.95}));te.position.y=2.0;c.add(te);box(.5,.9,.05,std({color:'#5a3a22'}),0,.45,r*.98,c);c.position.set(x,0,z);gp.add(sombraH(c));return c}
function arvoreG(gp,x,z){const g2=new T.Group();const tr=cyl(.25,.4,3,std({map:rep(TXC.madeira||TXC.terra,1,2),color:'#6a4a2e',roughness:.9}),0,1.5,0,g2,10);
 for(let k=0;k<7;k++){const f=new T.Mesh(new T.IcosahedronGeometry(1.2+sr()*.6,0),std({color:['#4E8A2E','#5E9A34','#3E7A2A'][k%3],roughness:.9,flatShading:true}));f.position.set((sr()-.5)*2.6,3.4+sr()*1.2,(sr()-.5)*2.6);g2.add(f)}g2.position.set(x,0,z);gp.add(sombraH(g2));return g2}
function cidade(gp){for(let i=0;i<26;i++){const h=1.5+sr()*5;const b=box(1.6+sr()*1.4,h,1.6+sr(),std({color:['#e8e0d0','#d8c8b0','#c8d8e0','#f0e8d8'][i%4],roughness:.8}),-14+i*1.15+(sr()-.5),h/2,-30-sr()*8,gp);
 for(let k=0;k<Math.floor(h/.8);k++){const j=box(.25,.3,.02,std({color:'#6a8aa8'}),b.position.x,.6+k*.8,b.position.z+1.02,gp)}}
 const tor=cyl(.3,.4,9,std({color:'#d8d0c0'}),5,4.5,-36,gp,10);const cp=new T.Mesh(new T.SphereGeometry(.9,12,8),std({color:'#e8e0d0'}));cp.position.set(5,9.5,-36);gp.add(cp)}

/* ---------- uma paisagem só: vilarejo na frente (z+), montanha no meio com o corte em x=0, cidade atrás (z−) ---------- */
mkEnv('montanha',gp=>{const ch=plane(160,160,bump(std({map:rep(TXC.terra,30,30),roughness:.95}),.04),gp);ch.rotation.x=-PI/2;ch.position.z=-10;
 gp.add(meiaMontanha(-1),meiaMontanha(1));
 /* o tampão de pedra que ocupa o corredor: a frente recua conforme ele quebra */
 CT.tampao=new T.Group();const tg=new T.BoxGeometry(2.04,1,1,6,8,1);const tp=tg.attributes.position;for(let i=0;i<tp.count;i++){if(tp.getZ(i)>0)tp.setZ(i,tp.getZ(i)+Math.sin(tp.getX(i)*5+tp.getY(i)*7)*.08)}tg.computeVertexNormals();
 CT.tampaoM=new T.Mesh(tg,std({map:rep(TXC.rocha,2,3),roughness:.9}));CT.tampaoM.castShadow=CT.tampaoM.receiveShadow=true;CT.tampao.add(CT.tampaoM);gp.add(CT.tampao);
 CT.chaoCorr=plane(2,12,std({map:rep(TXC.terra,1,6),color:'#b89060',roughness:.95}),gp);CT.chaoCorr.rotation.x=-PI/2;CT.chaoCorr.position.set(0,.02,-8);
 pedregulhos(gp,16,-13,0,8,1.2);pedregulhos(gp,16,13,0,8,1.2);pedregulhos(gp,30,0,-22,40,1.4);
 /* trilha pela encosta (onde ela caiu) */
 CT.trilha=new T.Group();for(let i=0;i<14;i++){const r=new T.Mesh(new T.DodecahedronGeometry(.25+sr()*.3,0),ROCHAp);r.position.set(-6+i*.2+(sr()-.5)*.6,.15,-1.2-i*.05);CT.trilha.add(r)}gp.add(sombraH(CT.trilha));
 /* vilarejo */
 [[-3.9,7.4,.9],[-5.6,10.8,1.0],[4.5,8,.9],[6,5.5,1.0],[-8.5,8.6,1.0],[8.5,10.5,1.1],[-7.2,4.6,.9],[5.2,12.5,1.0]].forEach(([x,z,r])=>casa(gp,x,z,r));arvoreG(gp,-4.5,4.6);arvoreG(gp,7.5,3.5);
 [[-6.0,6.0],[3.2,5.4]].forEach(([x,z])=>{box(.8,.5,.5,std({color:'#8a5a32'}),x,.25,z,gp);cyl(.25,.25,.05,std({color:'#6a4a2a'}),x-.4,.25,z,gp,10).rotation.z=PI/2});
 CT.poeira=[];for(let i=0;i<50;i++){const p=glowSpr('#ffd890',.12+sr()*.1,.5);p.position.set((sr()-.5)*14,.5+sr()*3,4+sr()*8);gp.add(p);CT.poeira.push({p,y:p.position.y,ph:sr()*7})}
 cidade(gp);
 /* martelo e talhadeira 3D (para os closes) */
 CT.ferr=new T.Group();const mart=new T.Group();cyl(.025,.03,.5,std({color:'#8a5a32',roughness:.7}),0,-.25,0,mart,8);box(.2,.08,.08,std({color:'#5a5e66',metalness:.8,roughness:.35}),0,0,0,mart);CT.mart=mart;CT.ferr.add(mart);
 const tal=cyl(.018,.012,.35,std({color:'#8a8e96',metalness:.85,roughness:.3}),0,0,0,CT.ferr,8);tal.rotation.x=PI/2;CT.tal=tal;gp.add(sombraH(CT.ferr));
 CT.lascas=[];for(let i=0;i<14;i++){const l=new T.Mesh(new T.TetrahedronGeometry(.03+sr()*.04,0),ROCHAp);gp.add(l);CT.lascas.push({l,v:v3((sr()-.5)*2,1+sr()*2,.5+sr()*1.5)})}
 CT.faisca=[];for(let i=0;i<10;i++){const f=glowSpr('#ffd27a',.06,0);gp.add(f);CT.faisca.push({f,v:v3((sr()-.5)*2,sr()*1.5,.5+sr())})}
 CT.chuvaP=[];for(let i=0;i<4;i++){const c=plane(16,14,new T.MeshBasicMaterial({map:rep(TXC.chuva,4,2),transparent:true,depthWrite:false}),gp);c.position.set(0,5,-1+i*2);c.visible=false;CT.chuvaP.push(c)}
 CT.poeiraQ=[];for(let i=0;i<18;i++){const p=glowSpr('#d8c8a8',.8,0);p.material.blending=T.NormalBlending;gp.add(p);CT.poeiraQ.push({p,a:sr()*PI*2,r:sr()})}
 CT.luzC=new T.SpotLight('#fff0c0',0,20,.35,.6,1);gp.add(CT.luzC,CT.luzC.target);
 const hemi=new T.HemisphereLight('#fff2dc','#8a6a4a',.8);gp.add(hemi);const lu=dirL(gp,'#ffe6b8',2.0,v3(10,18,8),v3(0,0,-4),30,2048);CT.hemiM=hemi;CT.solM=lu;
 return{nome:'Vilarejo, montanha e o caminho',ceu:'dia',bg:'#f0d0a0',fog:['#f0d8b0',60,260],hemi,sol:lu,expo:.6,realce:{dofB:.25,refl:.05,bloom:.35,lim:.85},
  upd(t){if(!SH.ult)abre(SH.abre!=null?SH.abre:0);CT.poeira.forEach(o=>{o.p.position.y=o.y+Math.sin(t*.8+o.ph)*.2});CT.chuvaP.forEach((c,i)=>c.material.map.offset.y=(t*(2+i*.3))%1)}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const tR=k=>SH[k]!=null?SH[k]:.4;
/* quanto do corredor já foi aberto (0 = fechado, 1 = aberto) */
const abre=k=>{const z0=-2-12*k,len=Math.max(.01,12*(1-k));CT.tampao.visible=k<.999;CT.tampaoM.scale.set(1,12,len);CT.tampao.position.set(0,6,z0-len/2)};
const reset=()=>{CT.ferr.visible=false;CT.lascas.forEach(o=>o.l.visible=false);CT.faisca.forEach(o=>o.f.material.opacity=0);CT.chuvaP.forEach(c=>c.visible=false);CT.poeiraQ.forEach(o=>o.p.material.opacity=0);
 CT.luzC.intensity=0;CT.hemiM.intensity=.8;CT.solM.intensity=2.0;CT.solM.color.set('#ffe6b8');CT.trilha.visible=true};
const frente=()=>-2-12*(SH.abre||0);
const golpe=(t,t0)=>{/* martelo bate na talhadeira contra a frente do paredão (V08), lascas (V09) e faíscas */const z=frente()+.2;CT.ferr.visible=!SH.sf;CT.ferr.position.set(.2,1.2,z);CT.tal.position.set(0,0,.12);
 const per=SH.per||.9,ph=((t-t0)%per+per)%per,k=ph<.25?CV.V03.f(ph/.25):ph<.33?1-CV.V08.f((ph-.25)/.08):0;CT.mart.position.set(0,.05+.0,.3+.25*k);CT.mart.rotation.x=-.9*k;
 const hit=ph-.33;CT.lascas.forEach(o=>{o.l.visible=hit>0&&hit<.6;if(o.l.visible){o.l.position.set(.2+o.v.x*hit*.6,1.2+o.v.y*hit-2.5*hit*hit,z+.1+o.v.z*hit*.6)}});
 CT.faisca.forEach(o=>{o.f.material.opacity=hit>0&&hit<.15?1-hit/.15:0;o.f.position.set(.2+o.v.x*hit,1.2+o.v.y*hit,z+.15+o.v.z*hit)})};
Object.assign(FX,{
 limpa:{s(){reset()}},
 martelo:{s(){reset()},u(t){golpe(t,.1)}},
 ferramentas:{s(){reset();CT.ferr.visible=true},u(t){const k=CV.V11.f(cl01((t-.2)/.5));CT.ferr.position.set(.3,.05+.25*k,frente()+1.2);CT.ferr.rotation.set(0,t*.4,0);CT.ferr.scale.setScalar(Math.max(.01,k))}},
 sol:{s(){reset();CT.solM.intensity=2.6},u(t){golpe(t,.05)}},
 chuva:{s(){reset();CT.chuvaP.forEach(c=>c.visible=true);CT.hemiM.intensity=.5;CT.solM.intensity=.5;CT.solM.color.set('#a8b8d0')},u(t){golpe(t,.05);CT.chuvaP.forEach((c,i)=>{c.position.set(0,3,frente()+.8+i*.7);c.scale.set(.25,.4,1)})}},
 noite:{s(){reset();CT.hemiM.intensity=.25;CT.solM.intensity=.35;CT.solM.color.set('#7a8ab8')},u(t){golpe(t,.05)}},
 ultima:{s(){reset()},u(t){const t0=tR('caiT');if(t<t0){abre(.96);golpe(t,.05);return}CT.ferr.visible=false;abre(1);const kk=t-t0;CT.luzC.intensity=3*cl01(kk/.4);CT.luzC.position.set(0,2,-18);CT.luzC.target.position.set(0,1,0);
  CT.poeiraQ.forEach(o=>{o.p.material.opacity=Math.max(0,.7-kk*.35);const r=.4+kk*(1+o.r);o.p.position.set(Math.cos(o.a)*r*.8,.5+o.r*1.6+kk*.3,frente()-.2+Math.sin(o.a)*r*.5)})}},
 aberto:{s(){reset();abre(1)}},
 trilha:{s(){reset()}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
