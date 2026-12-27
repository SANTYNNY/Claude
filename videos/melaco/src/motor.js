/* ================= CARTÕES 2D NO MUNDO 3D (nunca 3D: recortes que projetam sombra) ================= */
const depthM=(tex)=>new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:tex,alphaTest:.5});
const cardGeo=new T.PlaneGeometry(2.1*CW/CH,2.1);cardGeo.translate(0,1.05-(CH-GY)/CH*2.1,0);
CAST.forEach((c,i)=>{const cn=document.createElement('canvas');cn.width=CW*2;cn.height=CH*2;c.g=cn.getContext('2d');c.g.scale(2,2);c.tex=new T.CanvasTexture(cn);c.tex.encoding=T.sRGBEncoding;c.tex.anisotropy=8;c.ph=i*1.3;
 const m=new T.Mesh(cardGeo,new T.MeshBasicMaterial({map:c.tex,transparent:true,alphaTest:.5,side:T.DoubleSide,toneMapped:false}));m.castShadow=true;m.customDepthMaterial=depthM(c.tex);
 c.mesh=m;c.vis=false;c.float=false;c.walk=false;c.look=0;c.lookV=0;c.x=0;c.y=0;c.z=0;c.s=1;m.visible=false;S.add(m)});
const CB=id=>CAST.find(c=>c.id===id);
[['morador',5]].forEach(([id,n])=>{const c=CB(id);for(let i=0;i<n;i++){const m=new T.Mesh(cardGeo,new T.MeshBasicMaterial({map:c.tex,transparent:true,alphaTest:.5,side:T.DoubleSide,toneMapped:false}));
 m.castShadow=true;m.customDepthMaterial=depthM(c.tex);m.visible=false;m.userData={id,i};S.add(m);EXTRAS.push(m)}});
let grupos={},gmove={};

/* ================= CÂMERA: cada plano tem posição inicial/final e uma curva (04-movimentos C01–C15) ================= */
const camLook=v3();let CAMS={p:[0,2,8,0,2,7],l:[0,1.5,0],c:'pico',rel:null};let tremor=null,leadS=0;
const relPos=r=>{if(!r)return v3();if(r==='lead'){const p=PATH(leadS);return v3(p.x,0,p.z)}const c=CB(r);return c?c.mesh.position.clone().setY(0):v3()};
function camUpdate(t,u){const C=CAMS,e=CV[C.c||'pico'].f(C.u0!=null||C.u1!=null?(C.u0||0)+((C.u1??1)-(C.u0||0))*cl01(u):cl01(u))   /* u0/u1: janela da curva = corte no movimento (09-curvas) */,o=relPos(C.rel);
 const p=C.p.length>3?v3(lp(C.p[0],C.p[3],e),lp(C.p[1],C.p[4],e),lp(C.p[2],C.p[5],e)):v3(...C.p);
 const l=C.l.length>3?v3(lp(C.l[0],C.l[3],e),lp(C.l[1],C.l[4],e),lp(C.l[2],C.l[5],e)):v3(...C.l);
 p.add(o);l.add(o);
 /* câmera na mão: duas frequências somadas, amplitude pequena */
 p.x+=Math.sin(t*1.3)*.015+Math.sin(t*2.9)*.006;p.y+=Math.sin(t*1.7)*.012+Math.sin(t*3.3)*.005;
 if(tremor){const k=1-cl01((rtT-tremor[0])/tremor[1]);if(rtT>=tremor[0]&&k>0){p.x+=Math.sin(t*61)*.05*k;p.y+=Math.cos(t*53)*.05*k}}
 cam.position.copy(p);camLook.copy(l);cam.lookAt(camLook);
 const fv=C.fov||40;if(cam.fov!==fv){cam.fov=fv;cam.updateProjectionMatrix()}}

/* ================= EFEITOS POR PLANO ================= */
const notas=[];{const nm=['#c9d6a3','#a9c3e0','#e8d8a8'].map(c=>std({map:cvs(128,72,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.strokeStyle='#231819';g.lineWidth=5;g.strokeRect(3,3,w-6,h-6);g.fillStyle='#231819';g.font='900 30px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('100 F',w/2,48)}),side:T.DoubleSide,roughness:.8}));
 for(let i=0;i<46;i++){const m=new T.Mesh(new T.PlaneGeometry(.5,.28),nm[i%3]);m.castShadow=true;m.visible=false;S.add(m);notas.push({m,x:(sr()-.5)*4,z:(sr()-.5)*3,y0:4+sr()*5,v:1.2+sr()*.8,r:sr()*6})}}
let fxOn={},fxT=0;
const FX={
 taxOn:{s(){taxVal=.75;taxRun=true;drawTax()},u(t){taxBand.rotation.z=-PI/2*CV.estalo.f(cl01((t-.35)/.2))}},
 taxRun:{s(){taxRun=true;taxBand.rotation.z=-PI/2}},
 taxRapido:{s(){ENVS.taxi.rapido=true;taxRun=true;taxBand.rotation.z=-PI/2},e(){ENVS.taxi.rapido=false}},
 bandeiraSobe:{s(){taxRun=false;taxBand.rotation.z=-PI/2},u(t){taxBand.rotation.z=-PI/2*(1-CV.estalo.f(cl01((t-.5)/.2)))}},
 calendario:{s(){calFolha.visible=true;calFolha.rotation.set(0,0,0);calFolha.position.set(2.4,3.1,-3.95)},u(t){const k=cl01((t-.15)/.7);calFolha.rotation.x=-1.4*CV.arranque.f(k);calFolha.rotation.z=.5*k;calFolha.position.y=3.1-2.6*CV.arranque.f(k);calFolha.position.z=-3.95+.8*k;if(k>=1)calFolha.visible=false}},
 seta:{s(){mapaRecua=0},u(t){mapaArrow=CV.V05.f(cl01((t-.1)/1.2));drawMapa()}},
 recua:{s(){mapaArrow=1},u(t){mapaRecua=CV.suave.f(cl01(t/1));drawMapa()}},
 req:{s(){carimbo.visible=true;papelReq.userData.st.visible=false;carimbo.position.set(.6,1.7,.55)},u(t){const k=cl01((t-.15)/.12);carimbo.position.y=lp(1.7,1.12,CV.V08.f(k))+(t>.45?.5*CV.V09.f(cl01((t-.45)/.3)):0);if(k>=1&&!papelReq.userData.st.visible){papelReq.userData.st.visible=true;tremor=[t,.3]}}},
 recibos:{s(){pilha.visible=true},u(t){pilha.position.y=1.11+1.2*(1-CV.quique.f(cl01(t/.7)));if(t>.3&&!tremor)tremor=[.3,.25]}},
 pago:{s(){carimbo.visible=true;carimbo.position.set(-.5,1.9,.3);ENVS.gabinete.pago.visible=false;pilha.visible=true},u(t){const k=cl01((t-.46)/.14);carimbo.position.y=lp(1.9,1.11+.37,CV.V08.f(k))+(t>.76?.5*CV.V09.f(cl01((t-.76)/.3)):0);if(k>=1&&!ENVS.gabinete.pago.visible){ENVS.gabinete.pago.visible=true;ENVS.gabinete.pago.position.y=1.11+.37+.005;tremor=[t,.35]}}},
 conta:{s(){placaConta.visible=true;pilha.visible=true;ENVS.gabinete.pago.visible=true},u(t){const s=CV.mola.f(cl01(t/.5));placaConta.scale.setScalar(Math.max(.001,s))}},
 placa600:{s(){ENVS.invalides.placa.visible=true},u(t){ENVS.invalides.placa.scale.setScalar(Math.max(.001,CV.mola.f(cl01((t-.25)/.5))))},e(){ENVS.invalides.placa.visible=false}},
 dinheiro:{s(){notas.forEach(n=>n.m.visible=true)},u(t){const c=CB('kuba').mesh.position;notas.forEach((n,i)=>{const y=n.y0-n.v*t*1.4;n.m.position.set(c.x+n.x+Math.sin(t*2+i)*.3,Math.max(.02,y),c.z+n.z);n.m.rotation.set(t*n.r*.6+i,t*n.r*.4,y>.05?Math.sin(t*3+i):0);if(y<=.05)n.m.rotation.x=-PI/2})},e(){notas.forEach(n=>n.m.visible=false)}},
 minFoge:{s(){const m=ENVS.rua.carroMin;m.position.set(-1.8,0,3)},u(t){ENVS.rua.carroMin.position.z=3-10*CV.arranque.f(cl01((t-.3)/1.4));ENVS.rua.carroMin.userData.rodas.forEach(w=>w.rotation.x-=.2*cl01(t-.3))}},
 carroEstrada:{s(){ENVS.estrada.carroMin.visible=true},u(t){const s=22+12*t,p=PATH(s),g=PTAN(s);const m=ENVS.estrada.carroMin;m.position.copy(p);m.rotation.y=Math.atan2(-g.x,-g.z);m.userData.rodas.forEach(w=>w.rotation.x-=.3)},e(){ENVS.estrada.carroMin.visible=false}},
 freiam:{s(){},u(t){ruaTaxis.forEach((m,i)=>{const z0=m.userData.z0??(m.userData.z0=m.position.z);m.position.z=z0+(m.rotation.y?-1:1)*7*(1-CV.freio.f(cl01((t-i*.06)/.8)))})},e(){ruaTaxis.forEach(m=>{if(m.userData.z0!=null)m.position.z=m.userData.z0})}},
 trem:{s(){},u(t){trem.position.x=-.2+Math.sin(t*30)*.004;trem.rotation.z=Math.sin(t*25)*.01}}
};

/* ================= LEGENDA (08-edicao C): blocos de 1 a 3 palavras na hora da fala ================= */
function showCap(txt){capEl.textContent='';if(!txt)return;const s=document.createElement('span');s.textContent=txt;capEl.appendChild(s)}

/* ================= ROTEIRO ================= */
let rtOn=false,rtI=-1,rtT=0,pend=[],capQ=[];
const OBJV=()=>({placaConta:placaConta,pilha:pilha,pago:ENVS.gabinete.pago,trem:trem,papel:papelReq,carroMinRua:ENVS.rua.carroMin,folha:calFolha,carimbo:carimbo});
function applyA(a){const c=CB(a.p);if(!c)return;if(a.vis!==undefined&&a.vis!==c.vis){c.vis=a.vis;c.vt=0}['exp','pose','look','float','walk','x','y','z','s','prop','fareja','gravata','inclina','deita'].forEach(k=>{if(a[k]!==undefined)c[k]=a[k]});
 if(a.vx||a.vz||a.vy){const t0=a.t||0,d=Math.max(.1,ROTEIRO[rtI].dur-t0);c.mv={x0:c.x,z0:c.z,y0:c.y||0,dx:(a.vx||0)*d,dz:(a.vz||0)*d,dy:(a.vy||0)*d,t0,d,cv:a.cv||'V05'}}
 if(a.y2!=null){const t0=a.t||0,d=a.dy2||.6;c.mv={x0:c.x,z0:c.z,y0:c.y||0,dx:0,dz:0,dy:a.y2-(c.y||0),t0,d,cv:a.cv||'V04'}}
 if(a.t>0&&a.vis)c.pop=0}
function nextShot(){if(rtI>=0){const o=ROTEIRO[rtI];(o.fx||[]).forEach(k=>FX[k]&&FX[k].e&&FX[k].e())}
 rtI++;if(rtI>=ROTEIRO.length){rtOn=false;showCap('');return}
 const s=ROTEIRO[rtI],go=()=>{
  if(s.fundo)ENVS.taxi.fundo=s.fundo;if(s.mov!==undefined)ENVS.taxi.mov=s.mov;
  setEnv(s.env||envKey,s.luz);
  CAST.forEach(c=>{c.vis=false;c.walk=false;c.float=false;c.mv=null;c.pop=null;c.y=0;c.s=1;c.look=0;c.fareja=false;c.gravata=false;c.inclina=false;c.deita=false});pend=[];(s.acoes||[]).forEach(a=>{if(a.t>0)pend.push(a);else applyA(a)});
  grupos=s.g||{};gmove=s.gm||{};placeGroups(0);
  const V=OBJV(),sv=s.obj||{};Object.entries(V).forEach(([k,m])=>{if(!m)return;m.visible=sv[k]!==undefined?sv[k]:(k==='trem'||k==='papel')});
  if(s.mapa){mapaArrow=s.mapa[0];mapaRecua=s.mapa[1];drawMapa()}
  if(s.tax){taxVal=s.tax[0];taxRun=s.tax[1];taxBand.rotation.z=s.tax[2]?-PI/2:0;drawTax()}
  leadS=s.lead||0;CAMS=s.cam;tremor=s.tremor||null;fxOn={};(s.fx||[]).forEach(k=>{fxOn[k]=1;FX[k]&&FX[k].s&&FX[k].s()});
  capQ=(s.cap||[]).slice();titSet(s.tit);if(window.onShot)onShot(s)};
 rtT=0;startTrn(s.trans||'corte',go,rtI%2?1:-1)}
function placeGroups(dt){const used={};Object.keys(grupos).forEach(id=>used[id]=0);
 EXTRAS.forEach(m=>{const L=grupos[m.userData.id]||[];const k=used[m.userData.id]??0;const q=L[k];if(q){used[m.userData.id]=k+1;const mv=gmove[m.userData.id]||[0,0],S=ROTEIRO[rtI]||{dur:1},e=S.dur*CV[S.gc||'V05'].f(cl01((rtT-k*.08)/Math.max(.1,S.dur-k*.08)));m.position.set(q[0]+mv[0]*e,q[2]||0,q[1]+mv[1]*e);m.scale.setScalar(q[3]||1);m.visible=true;m.rotation.y=Math.atan2(cam.position.x-m.position.x,cam.position.z-m.position.z)}else m.visible=false})}
window.__rt=(k,cl)=>{rtOn=true;if(cl)ROTEIRO[k].clima=cl;rtI=k-1;nextShot()};window.__st=()=>[rtI,rtT];

/* ================= LOOP ================= */
const clock=new T.Clock();
function size(){const w=mon.clientWidth,h=mon.clientHeight;if(!w||!h)return;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
new ResizeObserver(size).observe(mon);size();
function loop(){const dt=Math.min(clock.getDelta(),.05),t=clock.elapsedTime;
 if(rtOn&&rtI>=0){rtT+=dt;if(pend.length)pend=pend.filter(a=>{if(rtT>=a.t){applyA(a);return false}return true});
  while(capQ.length&&rtT>=capQ[0][0])showCap(capQ.shift()[1]);
  Object.keys(fxOn).forEach(k=>FX[k]&&FX[k].u&&FX[k].u(rtT));
  if(rtT>=ROTEIRO[rtI].dur){const ex=rtT-ROTEIRO[rtI].dur;nextShot();rtT+=ex}}
 const s=rtI>=0&&ROTEIRO[rtI]?ROTEIRO[rtI]:null;
 if(envKey==='estrada'||hostK==='estrada'){const tx=envKey==='taxi',l0=s&&s.lead!=null?s.lead:(tx?40:0);leadS=l0+(tx&&!ENVS.taxi.mov?0:4)*rtT;comboio.forEach((c,i)=>{const q=leadS-i*8,p=PATH(q),g=PTAN(q);c.position.copy(p);c.rotation.y=Math.atan2(-g.x,-g.z);c.userData.rodas.forEach(w=>w.rotation.x-=.16)});
  const lp0=comboio[0].position;ENVS.estrada.fl.position.set(lp0.x+3,2,lp0.z)}
 ENVS[envKey]&&ENVS[envKey].upd&&envKey!=='estrada'&&ENVS[envKey].upd(t,dt);hostUpd();
 const ext=new Set(EXTRAS.filter(m=>m.visible).map(m=>m.userData.id));
 CAST.forEach(c=>{const m=c.mesh;const use=c.vis||ext.has(c.id);if(use){drawChar(c.g,c,t,dt);c.tex.needsUpdate=true}
  m.visible=c.vis;if(!c.vis)return;if(c.mv){const M=c.mv,e=CV[M.cv].f(cl01((rtT-M.t0)/M.d));c.x=M.x0+M.dx*e;c.z=M.z0+M.dz*e;if(M.dy)c.y=M.y0+M.dy*e}let x=c.x,z=c.z;const fy=c.float?(pp(t+c.ph,1.8,CV.easy.f)*2-1)*.1:0;m.position.set(x,(c.y||0)+fy,z);let ps=1;if(c.pop!=null){c.pop+=dt;ps=Math.max(.001,CV.V11.f(cl01(c.pop/.33)))}m.scale.setScalar((c.s||1)*ps);
  });
 if(s){const u=rtT/s.dur;camUpdate(t,u)}
 CAST.forEach(c=>{if(c.vis){const m=c.mesh;m.rotation.y=Math.atan2(cam.position.x-m.position.x,cam.position.z-m.position.z)}});
 placeGroups(dt);
 trnUpdate(dt);R.render(S,cam);posFx();requestAnimationFrame(loop)}
