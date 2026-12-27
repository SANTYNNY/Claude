/* ================= CLIMA, HORA DO DIA, FOGO E FUMAÇA (07-paleta seção I; 06-objetos FX51–FX53) =================
   Entra depois de acoes-corpo.js e antes do arquivo da cena. Na cena:
     clima({bairro:'sol', tribunal:'interior', rua2:'chuva'});   // clima padrão de cada cenário
   e um plano pode trocar com clima:'nublado' (campo do plano em roteiro.py).
   Tipos: sol, nublado, chuva, tempestade, neve, neblina, entardecer, noite, noiteChuva, interior.
   Cada tipo mexe, de uma vez: hora (luz do motor), força e cor do sol, céu, névoa, exposição, gradação
   (saturação, contraste, sombra fria/luz quente), raios de sol, tinta dos personagens (no mesmo tom do
   ambiente) e partículas (chuva com respingos, neve).
   Também calcula L2D.x (de que lado da tela vem a luz) para o traço grosso e o toon dos personagens.
   fogo(par,x,y,z,esc) e fumaca(par,x,y,z,esc,cor) criam fogo e fumaça que se animam sozinhos (use quando a
   história tiver incêndio, fogueira, lareira, vela, explosão, chaminé, motor, trem). */
const CLIMAS={
 sol:       {},
 nublado:   {ceu:'nublado',sol:.38,solC:'#e6e8ee',hemi:1.25,fog:'#c4cad2',fogK:.7,exp:1.02,sat:.86,cont:.97,raios:0,tint:'#EEF0F4',frio:[0,.008,.03],quente:[.01,.006,0],sombraR:6},
 chuva:     {ceu:'chuva',sol:.22,solC:'#c8d0dc',hemi:1.1,fog:'#7d8894',fogK:.45,exp:.9,sat:.8,cont:1.02,raios:0,tint:'#C9D1DC',frio:[0,.015,.06],quente:[0,0,0],sombraR:8,chuva:1,refl:.3},
 tempestade:{ceu:'chuva',sol:.12,solC:'#a8b4c8',hemi:.9,fog:'#4e5866',fogK:.35,exp:.78,sat:.72,cont:1.06,raios:0,tint:'#AEB8C8',frio:[0,.02,.08],quente:[0,0,0],sombraR:8,chuva:1.6,refl:.35,relampago:true},
 neve:      {ceu:'nublado',sol:.5,solC:'#eef2fa',hemi:1.3,fog:'#dfe5ee',fogK:.55,exp:1.05,sat:.85,cont:.98,raios:0,tint:'#F2F4FA',frio:[0,.01,.05],quente:[0,0,0],sombraR:5,neve:1},
 neblina:   {ceu:'nublado',sol:.3,solC:'#dde2ea',hemi:1.2,fog:'#cfd5dc',fogK:.22,exp:1.0,sat:.78,cont:.94,raios:0,tint:'#E8EBF0',frio:[0,.01,.04],quente:[0,0,0],sombraR:7},
 entardecer:{hora:'alvorada',ceu:'entardecer',sol:1.0,solC:'#ffc088',exp:1.0,sat:.9,cont:1.04,tint:'#FFE6D0',fog:'#d8b8a4',quente:[.05,.02,-.03],frio:[0,.005,.04]},
 noite:     {hora:'noite',ceu:'noite',tint:'#A9B2DC',sat:.8,exp:1.05,fog:'#141a30'},
 noiteChuva:{hora:'noite',ceu:'chuvaNoite',sol:.4,fogK:.5,tint:'#9CA6CC',chuva:1.2,refl:.4,sat:.9},
 interior:  {tint:'#FFEBD6'}};
const CLI={padrao:{},tipo:'sol',L2D:-1,parts:[],relT:-9};
function clima(o){Object.assign(CLI.padrao,o||{});if(!CLI.on){CLI.on=true;climaInstala()}}   /* chame no FIM da cena, depois de fundoRealista e luzCinema */
/* céus de clima fechado (nuvens grandes e baixas, sem azul) */
{const ceuF=(cA,cB,cC,nuv,esc)=>cvs(2048,1024,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,cA);gr.addColorStop(.42,cB);gr.addColorStop(.52,cC);gr.addColorStop(1,cB);g.fillStyle=gr;g.fillRect(0,0,w,h);
  const r0=gs.v;gs.v=77;for(let i=0;i<220;i++){const x=gr0()*w,y=h*(.08+gr0()*.42),r=60+gr0()*170,cl=gr0()<.5?nuv:esc;const q=g.createRadialGradient(x,y-r*.2,0,x,y,r);q.addColorStop(0,cl+'d0');q.addColorStop(.6,cl+'60');q.addColorStop(1,cl+'00');g.fillStyle=q;g.beginPath();g.ellipse(x,y,r*1.9,r*.62,0,0,7);g.fill()}gs.v=r0});
 const gr0=()=>gr();
 CEUS.nublado=ceuF('#8d96a3','#b9c0ca','#d3d7dc','#e4e7eb','#9aa2ad');CEUS.chuva=ceuF('#4a525d','#6f7883','#8a929c','#8f97a1','#3f4650');
 /* entardecer dourado (sem o magenta) e noite azul-marinho com estrelas, mais perto das referências 06–10 */
 const ceuG=(par,nuv,est)=>cvs(2048,1024,(g,w,h)=>{const gr2=g.createLinearGradient(0,0,0,h);par.forEach(([o,c])=>gr2.addColorStop(o,c));g.fillStyle=gr2;g.fillRect(0,0,w,h);const r0=gs.v;gs.v=91;
  if(est)for(let i=0;i<900;i++){const y=gr0()*h*.48;g.globalAlpha=(.25+gr0()*.75)*(1-y/h/.5);g.fillStyle='#fff';g.beginPath();g.arc(gr0()*w,y,gr0()*1.6+.4,0,7);g.fill()}g.globalAlpha=1;
  if(nuv)for(let i=0;i<70;i++){const x=gr0()*w,y=h*(.2+gr0()*.27),r=40+gr0()*110;const q=g.createRadialGradient(x,y-r*.3,0,x,y,r);q.addColorStop(0,nuv[0]);q.addColorStop(.55,nuv[1]);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.beginPath();g.ellipse(x,y,r*2.2,r*.45,0,0,7);g.fill()}gs.v=r0});
 CEUS.entardecer=ceuG([[0,'#3d5c96'],[.25,'#7e8fb4'],[.38,'#e0a888'],[.46,'#f6c27e'],[.5,'#ffd796'],[.53,'#c99a7c'],[1,'#5a4a4a']],['rgba(255,196,150,.85)','rgba(214,140,120,.35)']);
 CEUS.noite=ceuG([[0,'#03050f'],[.3,'#08102a'],[.45,'#14224a'],[.5,'#23325e'],[.53,'#101a36'],[1,'#05070f']],['rgba(70,84,130,.5)','rgba(30,40,70,.25)'],true);
 CEUS.chuvaNoite=ceuF('#0a0e18','#1a2232','#2a3446','#2c3546','#0e131c');
 [CEUS.nublado,CEUS.chuva,CEUS.entardecer,CEUS.noite,CEUS.chuvaNoite].forEach(t=>{t.encoding=T.sRGBEncoding;t.wrapS=T.RepeatWrapping})}
/* partículas presas à câmera: chuva (riscos inclinados), respingos no chão e neve */
const CLG=new T.Group();CLG.renderOrder=5;S.add(CLG);
const CH_N=2600,CH_B=[24,16,24];
const chGeo=new T.BufferGeometry();chGeo.setAttribute('position',new T.BufferAttribute(new Float32Array(CH_N*6),3));
const chuvaL=new T.LineSegments(chGeo,new T.LineBasicMaterial({color:'#eef3f8',transparent:true,opacity:.6,depthWrite:false,fog:false}));chuvaL.frustumCulled=false;CLG.add(chuvaL);
const CH_S=[];for(let i=0;i<CH_N;i++)CH_S.push([sr(),sr(),sr(),.8+sr()*.5]);
const rpGeo=new T.BufferGeometry();rpGeo.setAttribute('position',new T.BufferAttribute(new Float32Array(700*3),3));
const rpTex=cvs(64,64,(g)=>{g.clearRect(0,0,64,64);g.strokeStyle='rgba(235,242,250,.9)';g.lineWidth=5;g.beginPath();g.ellipse(32,40,22,9,0,0,7);g.stroke();g.fillStyle='rgba(240,246,252,.9)';[[22,22],[42,18],[32,12]].forEach(([x,y])=>{g.beginPath();g.arc(x,y,3,0,7);g.fill()})});
const respingo=new T.Points(rpGeo,new T.PointsMaterial({map:rpTex,size:.16,transparent:true,opacity:.7,depthWrite:false,fog:false}));respingo.frustumCulled=false;S.add(respingo);
const nvGeo=new T.BufferGeometry();nvGeo.setAttribute('position',new T.BufferAttribute(new Float32Array(1800*3),3));
const nvTex=cvs(64,64,(g)=>{g.clearRect(0,0,64,64);const q=g.createRadialGradient(32,32,0,32,32,30);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.5,'rgba(255,255,255,.7)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64)});
const neveP=new T.Points(nvGeo,new T.PointsMaterial({map:nvTex,size:.09,transparent:true,opacity:.95,depthWrite:false,fog:false}));neveP.frustumCulled=false;CLG.add(neveP);
const NV_S=[];for(let i=0;i<1800;i++)NV_S.push([sr(),sr(),sr(),sr()]);
chuvaL.visible=respingo.visible=neveP.visible=false;
function climaParticulas(t){const C=CLIMAS[CLI.tipo]||{};const cp=cam.position;CLG.position.set(0,0,0);
 if(C.chuva){chuvaL.visible=respingo.visible=true;chuvaL.material.opacity=.5+.15*C.chuva;const a=chGeo.attributes.position.array,[bx,by,bz]=CH_B,vel=15*C.chuva,inc=.12;
  const n=Math.min(CH_N,Math.round(CH_N*Math.min(1,C.chuva)));for(let i=0;i<CH_N;i++){const s=CH_S[i],o=i*6;if(i>=n){a.fill(0,o,o+6);continue}
   const y=by-((s[1]*by+t*vel*s[3])%by),x=cp.x+(s[0]-.5)*bx+y*inc,z=cp.z+(s[2]-.5)*bz,L=.6*s[3];a[o]=x;a[o+1]=y+cp.y-by*.35;a[o+2]=z;a[o+3]=x-L*inc;a[o+4]=y+cp.y-by*.35+L;a[o+5]=z}
  chGeo.attributes.position.needsUpdate=true;
  const r=rpGeo.attributes.position.array;for(let i=0;i<700;i++){const k=Math.floor(t*9+i*.37),h=Math.sin(k*12.9898+i*78.233)*43758.5453,f=h-Math.floor(h),g2=Math.sin(k*4.1+i*9.7)*9871.1,f2=g2-Math.floor(g2);
   r[i*3]=cp.x+(f-.5)*16;r[i*3+1]=(CLI.chaoY||0)+.03;r[i*3+2]=cp.z-1-f2*14}rpGeo.attributes.position.needsUpdate=true}
 else chuvaL.visible=respingo.visible=false;
 if(C.neve){neveP.visible=true;const a=nvGeo.attributes.position.array;for(let i=0;i<1800;i++){const s=NV_S[i],y=12-((s[1]*12+t*(.6+s[3]*.5))%12);
   a[i*3]=cp.x+(s[0]-.5)*18+Math.sin(t*.8+s[3]*9)*.35;a[i*3+1]=y+cp.y-4;a[i*3+2]=cp.z+(s[2]-.5)*18}nvGeo.attributes.position.needsUpdate=true}
 else neveP.visible=false;
 /* relâmpago na tempestade: clarão curto a cada ~4 s */
 if(C.relampago){const k=(t%4.3);const f=k<.08?1:k>.16&&k<.22?.6:0;R.toneMappingExposure=CLI.exp0*(1+f*1.4)}}
/* aplica o clima depois que o motor troca de cenário */
function climaInstala(){const _setEnvCl=setEnv;
setEnv=function(k,lz){const sh=(typeof ROTEIRO!=='undefined'&&rtI>=0&&ROTEIRO[rtI])||{};const tipo=sh.clima||CLI.padrao[k]||(/interior/.test(lz||luzK)?'interior':'sol');const C=CLIMAS[tipo]||{};
 _setEnvCl(k,C.hora||lz);CLI.tipo=tipo;const E=ENVS[k]||{};
 if(C.sol!=null&&E.sol){E.sol.intensity*=C.sol;E.sol.color.set(C.solC||'#ffffff')}if(C.solC&&C.sol==null&&E.sol)E.sol.color.set(C.solC);
 if(C.hemi&&E.hemi)E.hemi.intensity*=C.hemi;
 if(E.hemi){const u=E.hemi.userData;if(!u.c0){u.c0=E.hemi.color.clone();u.g0=E.hemi.groundColor.clone()}E.hemi.color.copy(C.hemiC?new T.Color(C.hemiC):u.c0);E.hemi.groundColor.copy(C.hemiG?new T.Color(C.hemiG):u.g0)}
 if(E.sol&&E.sol.shadow&&C.sombraR)E.sol.shadow.radius=C.sombraR;
 if(C.ceu&&ceu.visible){ceu.material.map=CEUS[C.ceu];ceu.material.needsUpdate=true;if(E._solAuto)E._solAuto.visible=false;if(E.sun)E.sun.visible=false}
 if(S.fog&&(C.fog||C.fogK)){if(C.fog)S.fog.color.set(C.fog);if(C.fogK){S.fog.near*=C.fogK;S.fog.far*=C.fogK}}
 if(C.exp)R.toneMappingExposure*=C.exp;CLI.exp0=R.toneMappingExposure;
 const P=RLC.p;if(C.sat)P.sat=1+(P.sat-1)*C.sat-(1-C.sat)*.1;if(C.cont)P.cont*=C.cont;if(C.raios===0)P.sol=0;if(C.frio)P.frio=C.frio;if(C.quente)P.quente=C.quente;if(C.refl&&RLC.on)rlcMats.forEach(m=>m.envMapIntensity=Math.max(m.envMapIntensity,C.refl));
 /* personagens no mesmo tom do ambiente: tinta da luz da cena x tinta do clima */
 const tc=new T.Color((LUZ[luzK]||{}).tint||'#ffffff').multiply(new T.Color(C.tint||'#FFF8F0'));if(E.tintP)tc.multiply(new T.Color(E.tintP));
 CAST.forEach(c=>c.mesh.material.color.copy(tc));EXTRAS.forEach(x=>x.material.color.copy(tc));
 CLI.chaoY=E.chaoY||0;cineAplica()}}
/* lado da luz na tela (com folga, para não trocar de lado à toa no meio do plano) */
const _clv=v3(),_clr=v3();
function climaLado(){const E=ENVS[envKey];if(!E||!E.sol)return;_clv.copy(E.sol.position).sub(E.sol.target.position).normalize();_clr.set(1,0,0).applyQuaternion(cam.quaternion);
 const d=_clv.dot(_clr);if(d>.12)L2D.x=1;else if(d<-.12)L2D.x=-1}
/* ---------- fogo e fumaça (FX51 fogo, FX52 fumaça, FX53 brasas) ---------- */
const ATM=[];
const chamaTex=cvs(128,256,(g,w,h)=>{g.clearRect(0,0,w,h);const camada=(sx,cor0,cor1)=>{const q=g.createRadialGradient(w/2,h*.74,4,w/2,h*.66,w*.5*sx);q.addColorStop(0,cor0);q.addColorStop(1,cor1);g.fillStyle=q;
  g.beginPath();g.moveTo(w/2,h*(1-.98*sx));g.bezierCurveTo(w/2+w*.42*sx,h*.5,w/2+w*.5*sx,h*.86,w/2,h*.96);g.bezierCurveTo(w/2-w*.5*sx,h*.86,w/2-w*.42*sx,h*.5,w/2,h*(1-.98*sx));g.fill()};
 camada(1,'rgba(255,120,30,.95)','rgba(200,40,10,0)');camada(.72,'rgba(255,190,60,1)','rgba(255,110,20,.2)');camada(.42,'rgba(255,248,200,1)','rgba(255,200,80,.3)')});
const fumTexC=cvs(128,128,(g)=>{g.clearRect(0,0,128,128);const r0=gs.v;gs.v=31;for(let i=0;i<16;i++){const x=34+gr()*60,y=34+gr()*60,r=16+gr()*28,q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba(255,255,255,.6)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)}gs.v=r0});
function fogo(par,x,y,z,esc=1,o={}){const G=new T.Group();G.position.set(x,y,z);par.add(G);const ch=[];
 for(let i=0;i<(o.n||9);i++){const m=new T.SpriteMaterial({map:chamaTex,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false});const s=new T.Sprite(m);G.add(s);ch.push({s,dx:(sr()-.5)*.6*esc,ph:sr(),v:.8+sr()*.6})}
 const L=new T.PointLight(o.cor||'#ff8a3a',0,8*esc,1.6);L.position.set(0,.5*esc,0);G.add(L);
 const bg=new T.BufferGeometry();bg.setAttribute('position',new T.BufferAttribute(new Float32Array(60*3),3));const br=new T.Points(bg,new T.PointsMaterial({color:'#ffb050',size:.05*esc,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}));br.frustumCulled=false;G.add(br);
 const fum=o.fumaca===false?null:fumaca(G,0,.9*esc,0,esc*.9,o.fumC||'#3a3634',7);
 const A={G,k:1,u(t){const k=A.k;ch.forEach(c=>{const q=(t*c.v*1.3+c.ph)%1;c.s.position.set(c.dx*(1-q*.6)+Math.sin(t*7+c.ph*9)*.04*esc,(q*.9)*esc,0);const sc=(1.05-q*.7)*esc*k;c.s.scale.set(sc*.62,sc*1.15,1);c.s.material.opacity=Math.sin(Math.min(1,q*1.6)*PI)*.95*k});
   L.intensity=k*esc*(2.4+.7*Math.sin(t*17)+.4*Math.sin(t*29));
   const a=bg.attributes.position.array;for(let i=0;i<60;i++){const q=(t*.5+i*.137)%1;a[i*3]=Math.sin(i*3.1+t*1.3)*.5*esc*q;a[i*3+1]=q*2.4*esc;a[i*3+2]=Math.cos(i*2.3)*.3*esc*q}bg.attributes.position.needsUpdate=true;br.material.opacity=.9*k}};
 ATM.push(A);return A}
function fumaca(par,x,y,z,esc=1,cor='#55524f',n=8){const G=new T.Group();G.position.set(x,y,z);par.add(G);const P=[];
 for(let i=0;i<n;i++){const s=new T.Sprite(new T.SpriteMaterial({map:fumTexC,color:cor,transparent:true,depthWrite:false,opacity:0}));G.add(s);P.push({s,ph:i/n,dx:(sr()-.5)*.4})}
 const A={G,k:1,u(t){P.forEach(p=>{const q=(t*.18+p.ph)%1;p.s.position.set(p.dx*esc+q*.8*esc,q*3.2*esc,0);p.s.scale.setScalar((.6+q*2.4)*esc);p.s.material.opacity=A.k*.7*Math.sin(Math.min(1,q*1.3)*PI)*(1-q*.4);p.s.material.rotation=p.ph*6+q*.8})}};
 ATM.push(A);return A}
/* um passo por quadro: partículas do clima, lado da luz, fogo e fumaça */
const _rrCl=realceRender;realceRender=function(){const t=clock.elapsedTime;climaParticulas(t);climaLado();ATM.forEach(a=>{let v=a.G.visible,o=a.G.parent;while(v&&o){v=o.visible;o=o.parent}if(v)a.u(t)});_rrCl()};
/* ================= ESTILO "CINEMA NOTURNO" (07-paleta seção J; direção de arte do usuário) =================
   Ambiente frio (índigo e roxo), foco quente (amarelo-dourado). Na cena:
     clima({bairro:'cinema'});  luzPratica(ENVS.bairro.gp, x,y,z, {forca, alcance});   // fonte de luz visível no centro da ação
   - luz prática: núcleo quase branco, halo dourado, falloff radial suave, mancha de luz no piso, leve oscilação;
   - luz secundária magenta/roxa entrando pela lateral (CINE.magenta);
   - personagens: sombra suave em degradê (sem corte duro), lado da luz quente, lado oposto frio; brancos em
     lavanda longe da luz e creme-dourado perto dela; rim light e traço dourados do lado da luz;
   - sem granulação; vinheta forte; bloom só na fonte de luz. */
const CINE={rimTraco:false,palF:{q:'255,214,150',qc:'255,226,170',f:'36,22,104',fc:'92,82,180',v:'30,20,90',k:1},palQ:{q:'255,222,170',qc:'255,232,190',f:'120,64,96',fc:'214,158,196',v:'110,60,80',k:.62},look:false,on:false,suave:false,rim:0,LP:[],amb:'#9d9ad8',quente:'#ffe3b8'};
CLIMAS.cinema={hora:'noite',ceu:'noite',sol:.3,solC:'#7f8cff',hemi:.32,fog:'#100b24',fogK:.45,exp:.9,sat:1.1,cont:1.1,raios:0,tint:'#FFFFFF',frio:[.015,-.02,.12],quente:[.09,.045,-.05],cinema:true,hemiC:'#6a60e0',hemiG:'#3a1c52'};
const lpTex=cvs(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);const q=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);q.addColorStop(0,'rgba(255,255,250,1)');q.addColorStop(.08,'rgba(255,246,214,1)');q.addColorStop(.22,'rgba(255,204,110,.75)');q.addColorStop(.5,'rgba(255,170,70,.22)');q.addColorStop(1,'rgba(255,150,60,0)');g.fillStyle=q;g.fillRect(0,0,w,h)});
const lpChao=cvs(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);const q=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);q.addColorStop(0,'rgba(255,214,140,.3)');q.addColorStop(.45,'rgba(255,180,90,.1)');q.addColorStop(1,'rgba(255,160,70,0)');g.fillStyle=q;g.fillRect(0,0,w,h)});
function luzPratica(par,x,y,z,o={}){const G=new T.Group();G.position.set(x,y,z);par.add(G);
 const L=new T.PointLight('#ffc472',o.forca||3.2,o.alcance||13,1.6);G.add(L);
 const nuc=new T.Sprite(new T.SpriteMaterial({map:lpTex,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false}));nuc.scale.setScalar(o.halo||2.4);G.add(nuc);
 const ch=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:lpChao,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false}));ch.rotation.x=-PI/2;ch.position.y=-y+.025;const r=(o.alcance||13)*.55;ch.scale.set(r,r,1);G.add(ch);
 const A={G,L,nuc,f0:o.forca||3.2,ph:sr()*9,u(t){const k=1+.05*Math.sin(t*2.1+A.ph)+.025*Math.sin(t*7.3+A.ph);L.intensity=A.f0*k*(CINE.on?1:0);nuc.visible=ch.visible=CINE.on;nuc.material.opacity=.9*k}};
 ATM.push(A);CINE.LP.push(A);return A}
/* luz magenta lateral (uma por cena, segue a câmera para entrar sempre pelo lado) */
const cineMag=new T.DirectionalLight('#c04cff',0);S.add(cineMag);S.add(cineMag.target);
/* sombra suave e rim dourado nos personagens */
function sombraSuave(g,c,f,cx,y0,w,h){if(!CINE.suave)return;g.save();f();g.clip();g.fillStyle=c.cor||'#fff';f();g.fill();
 const L=L2D.x,gr=g.createLinearGradient(cx+L*w*.55,y0,cx-L*w*.55,y0+h*.35);const Pl=CINE.pal||CINE.palF;gr.addColorStop(0,`rgba(${Pl.q},.32)`);gr.addColorStop(.42,`rgba(${Pl.q},0)`);gr.addColorStop(.58,`rgba(${Pl.f},0)`);gr.addColorStop(1,`rgba(${Pl.f},${.52*Pl.k})`);
 g.fillStyle=gr;g.fillRect(cx-w,y0-h*.2,w*2,h*1.4);const gv=g.createLinearGradient(0,y0,0,y0+h);gv.addColorStop(.55,`rgba(${Pl.v},0)`);gv.addColorStop(1,`rgba(${Pl.v},${.28*Pl.k})`);g.fillStyle=gv;g.fillRect(cx-w,y0,w*2,h*1.05);g.restore()}
function sombraSuaveCab(g,c,hx,hy,hr){if(!CINE.suave)return;g.save();headPath(g,hx,hy,hr);g.clip();g.fillStyle=c.cab||TOK.cabeca;headPath(g,hx,hy,hr);g.fill();
 const L=L2D.x,gr=g.createLinearGradient(hx+L*hr,hy-hr*.6,hx-L*hr,hy+hr*.7);const Pl=CINE.pal||CINE.palF;gr.addColorStop(0,`rgba(${Pl.qc},.30)`);gr.addColorStop(.45,`rgba(${Pl.qc},0)`);gr.addColorStop(.6,`rgba(${Pl.fc},0)`);gr.addColorStop(1,`rgba(${Pl.fc},${.5*Pl.k})`);g.fillStyle=gr;g.fillRect(hx-hr*1.2,hy-hr*1.2,hr*2.4,hr*2.4);g.restore()}
function rimLuz(g,f,lw,box){lw*=1.5;if(!CINE.rim||!CINE.rimTraco)return;   /* pedido do usuário: do lado da luz fica só a iluminação, sem contorno dourado */g.save();g.beginPath();const [x0,y0,w,h]=box;g.rect(L2D.x>0?x0+w*.45:x0-w*.1,y0-h*.1,w*.65,h*1.2);g.clip();g.globalAlpha=CINE.rim;g.strokeStyle='#ffc766';g.lineWidth=lw;f();g.stroke();
 g.globalAlpha=CINE.rim*.55;g.strokeStyle='#fff0c8';g.lineWidth=lw*.4;f();g.stroke();g.restore()}
/* por personagem: quanto ele está perto da luz prática e de que lado ela está na tela */
const _cv=v3(),_lv=v3();
function cinePersonagens(){if(!CINE.on)return;const amb=new T.Color(CINE.amb),qt=new T.Color(CINE.quente);
 CAST.forEach(c=>{if(!c.vis)return;const p=c.mesh.position;let w=0,best=null,bd=1e9;CINE.LP.forEach(A=>{let v=A.G.visible,o=A.G.parent;while(v&&o){v=o.visible;o=o.parent}if(!v)return;A.G.getWorldPosition(_lv);const d=_lv.distanceTo(_cv.set(p.x,p.y+1.2,p.z));const k=Math.max(0,1-d/(A.L.distance*.8));if(k>w)w=k;if(d<bd){bd=d;best=_lv.clone()}});
  c.mesh.material.color.copy(amb).lerp(qt,Math.min(1,w*1.4));c.rimK=.25+.75*Math.min(1,w*1.6);
  if(best){const a=best.clone().project(cam),b=_cv.set(p.x,p.y+1.2,p.z).clone().project(cam);c.lx=a.x>b.x?1:-1}else c.lx=null})}
const _drawCharC=drawChar;drawChar=function(g,c,t,dt){if(CINE.on){if(c.lx!=null)L2D.x=c.lx;CINE.rim=Math.min(1,(c.rimK||.3)*1.25)}else if(CINE.look)CINE.rim=CLI.tipo==='sol'||CLI.tipo==='entardecer'?.7:.4;_drawCharC(g,c,t,dt)};
/* acabamento cinema em qualquer hora (padrão dos vídeos novos): estiloCinema() no fim da cena, depois de clima() */
function estiloCinema(o={}){CINE.look=true;if(o.recuo)window.CAM_RECUO=o.recuo}
const _setEnvCine=setEnv;
function cineAplica(){const C=CLIMAS[CLI.tipo]||{};CINE.on=!!C.cinema;CINE.suave=CINE.on||CINE.look;(CINE.lamp||[]).forEach(g=>g.visible=CINE.on);CINE.rim=CINE.on?.5:0;
 if(typeof grao!=='undefined')grao.style.display=CINE.suave?'none':'';
 if(CINE.look&&!CINE.on){const P=RLC.p;P.vinh=Math.max(P.vinh||0,.46);P.lim=Math.max(P.lim||0,.84)}
 if(CINE.on){const P=RLC.p;P.vinh=.68;P.bloom=.75;P.lim=.88;P.clar=.22;P.piso=.45;cineMag.intensity=.55}else cineMag.intensity=0}
const _rrCine=realceRender;realceRender=function(){if(CINE.on){const r=v3(1,0,0).applyQuaternion(cam.quaternion);cineMag.position.copy(cam.position).add(r.multiplyScalar(-L2D.x*20)).add(v3(0,4,0));cineMag.target.position.copy(camLook);cinePersonagens()}_rrCine()};
/* lampião visível (fonte de luz prática dentro do quadro): poste fino, braço e lanterna de vidro; só aparece no clima 'cinema' */
CINE.lamp=[];
function lampiaoCine(par,x,z,h=2.7,o={}){const G=new T.Group();G.position.set(x,0,z);par.add(G);const fe=new T.MeshStandardMaterial({color:'#1b1820',roughness:.5,metalness:.4});
 const pe=new T.Mesh(new T.CylinderGeometry(.035,.05,h,8),fe);pe.position.y=h/2;pe.castShadow=true;G.add(pe);
 const ca=new T.Mesh(new T.ConeGeometry(.17,.14,4),fe);ca.position.y=h+.2;ca.rotation.y=PI/4;G.add(ca);
 const vi=new T.Mesh(new T.BoxGeometry(.2,.26,.2),new T.MeshBasicMaterial({color:'#fff2cf'}));vi.position.y=h+.02;G.add(vi);
 luzPratica(G,0,h+.02,0,Object.assign({forca:1.8,alcance:9,halo:1.5},o));G.visible=false;CINE.lamp.push(G);return G}
