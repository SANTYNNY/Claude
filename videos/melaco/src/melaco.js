/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: A onda de melaço (roteiro 50; biblioteca: CEN-159 bairro do porto em 1919,
   CEN-160 rua coberta de melaço, CEN-161 tribunal antigo; FX48 onda de melaço, FX49 rebites estourando, FX50 gota escorrendo)
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura de foto (07-paleta H) e relevo,
   no padrão das referências 06–13: cenário cheio, chão molhado que espelha, sol baixo de inverno, contraluz.
   Nada escrito na tela e nenhum letreiro: o tanque não tem nome nem logo. */
const CT={};
/* luz própria do roteiro: manhã de inverno (sol baixo e quente, sombra azulada), tribunal com janelas altas */
LUZ.inverno={bg:'#9fb4cc',ceu:'dia',hemi:.8,sol:2.3,solC:'#ffd2a0',fog:'#d6d0c8',tint:'#FFF4EA',exp:1.0};
LUZ.tribunal={bg:'#0d0a08',ceu:'dia',hemi:.5,sol:2.6,solC:'#ffdcaa',fog:null,tint:'#FFEBD2',exp:1.05};
RLC_LUZ.inverno=Object.assign({},RLC_LUZ.dia,{sat:1.18,frio:[-.01,0,.015],quente:[.06,.03,-.025],refl:.06});
RLC_LUZ.verao=Object.assign({},RLC_LUZ.dia,{quente:[.06,.03,-.03],frio:[-.01,.01,.02]});
RLC_LUZ.tribunal=Object.assign({},RLC_LUZ.interiorDia,{quente:[.08,.04,-.02]});
LUZ.verao={bg:'#8FC6F5',ceu:'dia',hemi:.95,sol:2.0,solC:'#fff0d8',fog:'#d4e4f2',tint:'#FFFFFF',exp:1.0};
{
const sombraK=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
const rnd=(()=>{let s=19;return()=>{s=(s*16807)%2147483647;return s/2147483647}})();
/* ---------- materiais (fotos CC0 só no cenário 3D) ---------- */
const M={
 tijolo:(rx,ry,cor)=>texReal('tijolo',rx,ry,{cor:cor||'#ffffff',relevo:1.3}),
 aco:(()=>{const t=cvs(1024,1024,(g,w,h)=>{g.fillStyle='#9aa1a6';g.fillRect(0,0,w,h);
  for(let y=0;y<4;y++)for(let x=0;x<4;x++){const v=(rnd()-.5)*18;g.fillStyle=`rgb(${150+v},${158+v},${164+v})`;g.fillRect(x*256+((y%2)*128)%256+3,y*256+3,250,250)}
  for(let i=0;i<60;i++){const x=rnd()*w,gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(60,50,40,0)');gr.addColorStop(1,'rgba(60,50,40,.22)');g.fillStyle=gr;g.fillRect(x,rnd()*h*.5,4+rnd()*14,h)}
  g.fillStyle='#5a6064';for(let y=0;y<4;y++){g.fillRect(0,y*256,w,4);for(let x=6;x<w;x+=18){g.beginPath();g.arc(x,y*256+12,3.5,0,7);g.fill();g.beginPath();g.arc(x,y*256+244,3.5,0,7);g.fill()}
   for(let x=0;x<4;x++){const xx=x*256+((y%2)*128)%256;g.fillRect(xx,y*256,4,256);for(let yy=y*256+10;yy<y*256+256;yy+=18){g.beginPath();g.arc(xx+12,yy,3.5,0,7);g.fill()}}}
  g.fillStyle='rgba(255,255,255,.35)';for(let y=0;y<4;y++)for(let x=7;x<w;x+=18){g.beginPath();g.arc(x-1,y*256+11,1.3,0,7);g.fill()}});
  const m=std({map:rep(t,6.25,2),roughness:.5,metalness:.12,color:'#ffffff'});m.bumpMap=m.map;m.bumpScale=.015;return m})(),
 pedra:texReal('pedra',2,1,{relevo:1.2}),
 tabua:texReal('tabuas',1,1),
 ferro:std({color:'#34302c',roughness:.75,metalness:.1}),
 ferroE:std({color:'#221e1b',roughness:.75,metalness:.1}),
 vidro:std({color:'#2a3446',roughness:.08,metalness:.6}),
 moldura:std({color:'#efe8dc',roughness:.6}),
 porta:std({color:'#3a2a1e',roughness:.7}),
 /* melaço: calda marrom-âmbar, quase espelho (rugosidade baixa), um pouco de luz própria quente */
 melaco:new T.MeshStandardMaterial({color:'#241005',roughness:.06,metalness:.2,emissive:'#080300',side:T.DoubleSide}),
 melacoC:new T.MeshStandardMaterial({color:'#6a300c',roughness:.1,metalness:.1,emissive:'#2a0f02'}),
 espuma:new T.MeshStandardMaterial({color:'#8a5424',roughness:.25,metalness:.05,emissive:'#140800'}),
 neve:std({color:'#dfe4ea',roughness:.85})};
CT.M=M;[M.aco,M.ferro,M.ferroE].forEach(m=>m.envMapIntensity=.25);M.melaco.envMapIntensity=.45;M.melacoR=M.melaco.clone();M.melacoR.roughness=.12;M.melacoR.metalness=0;M.melacoR.color.set('#1a0a03');M.melacoR.envMapIntensity=.3;M.melacoF=M.melaco.clone();M.melacoF.roughness=.4;M.melacoF.color.set('#2a1408');M.melacoF.envMapIntensity=.2;   /* melaço engrossado, fosco (plano 17) */
const listra=cvs(256,64,(g,w,h)=>{for(let x=0;x<w;x+=32){g.fillStyle=(x/32)%2?'#F2EEE2':'#2E6A5A';g.fillRect(x,0,32,h)}g.fillStyle='rgba(0,0,0,.25)';g.fillRect(0,h-6,w,6)});
const toldo=['#2E6A5A','#9E2E2A','#2F4E8E'].map(c=>std({map:cvs(256,64,(g,w,h)=>{for(let x=0;x<w;x+=32){g.fillStyle=(x/32)%2?'#F2EEE2':c;g.fillRect(x,0,32,h)}}),roughness:.8,side:T.DoubleSide}));
/* ---------- peças ---------- */
/* prédio de tijolo de 3 andares, frente virada para +z (ou -z com k=-1) */
function predio(gp,x,zf,w,h,k,i){const g=new T.Group(),d=6;
 const cores=['#ffffff','#e8d2c0','#d8c0b0','#f0e0d0'];
 box(w,h,d,M.tijolo(w/3,h/3,cores[i%4]),0,h/2,-d/2,g);
 box(w-.2,.1,d-.2,std({color:'#2a2624',roughness:.9}),0,h+.05,-d/2,g);box(w+.3,.45,.4,std({color:'#cfc6b6',roughness:.7}),0,h-.1,.1,g);box(w+.3,.9,.25,M.tijolo(w/3,.3,cores[i%4]),0,h+.3,-.05,g);cyl(.25,.3,1.4,M.tijolo(.4,.6,'#c8a090'),w*.3,h+.7,-d*.6,g,8);
 const nj=Math.max(2,Math.round(w/2.4));
 for(let a=0;a<3;a++)for(let j=0;j<nj;j++){const xx=-w/2+(j+.5)*w/nj,yy=3.6+a*2.9;if(a===0&&yy<3)continue;
  box(1.0,1.6,.05,M.vidro,xx,yy,.03,g);box(1.25,.14,.22,M.moldura,xx,yy-.85,.1,g);box(1.25,.18,.12,M.moldura,xx,yy+.88,.06,g);box(.06,1.6,.08,M.moldura,xx,yy,.07,g)}
 /* térreo: porta + vitrine com toldo */
 box(1.2,2.4,.08,M.porta,-w/2+1.4,1.2,.05,g);box(1.4,.15,.2,M.moldura,-w/2+1.4,2.46,.1,g);
 box(w*.45,1.6,.05,M.vidro,w*.15,1.5,.03,g);
 const t=new T.Mesh(new T.PlaneGeometry(w*.55,1.3),toldo[i%3]);t.rotation.x=-1.0;t.position.set(w*.15,2.75,.5);g.add(t);
 g.position.set(x,0,zf);if(k<0)g.rotation.y=PI;gp.add(sombraK(g));return g}
/* poste a gás */
function poste(gp,x,z){const g=new T.Group();cyl(.06,.09,3.6,M.ferroE,0,1.8,0,g,8);box(.32,.42,.32,std({color:'#1e2422',roughness:.5,metalness:.5}),0,3.75,0,g);
 const l=new T.Mesh(new T.BoxGeometry(.24,.32,.24),new T.MeshBasicMaterial({color:'#ffd9a0'}));l.position.y=3.74;g.add(l);const s=glowSpr('#FFC870',1.2,.55);s.position.y=3.75;g.add(s);
 g.position.set(x,0,z);gp.add(sombraK(g));return g}
/* barril e caixote */
const barril=(gp,x,z,r)=>{const b=cyl(.32,.32,.85,std({map:rep(TXC_.aduela,1,1),roughness:.7}),x,.43,z,gp,14);b.rotation.y=r||0;[.12,.73].forEach(y=>cyl(.335,.335,.06,M.ferroE,x,y,z,gp,14));return b};
const caixote=(gp,x,z,s)=>box(.7*s,.55*s,.6*s,M.tabua,x,.28*s,z,gp);
const TXC_={aduela:cvs(256,256,(g,w,h)=>{for(let x=0;x<8;x++){const v=rnd()*30;g.fillStyle=`rgb(${120+v},${78+v},${44+v})`;g.fillRect(x*32,0,30,h);g.fillStyle='rgba(30,18,8,.5)';g.fillRect(x*32+30,0,2,h)}})};
/* carroça de duas rodas grandes */
function carroca(){const g=new T.Group(),m=M.tabua,f=M.ferroE;
 box(2.2,.12,1.3,m,0,.95,0,g);box(2.2,.5,.08,m,0,1.25,.62,g);box(2.2,.5,.08,m,0,1.25,-.62,g);box(.08,.5,1.3,m,-1.06,1.25,0,g);
 [-.72,.72].forEach(z=>{const r=new T.Mesh(new T.TorusGeometry(.62,.06,8,24),std({color:'#5a3a22',roughness:.7}));r.position.set(0,.66,z);g.add(r);for(let k=0;k<8;k++){const s=box(.04,1.2,.04,m,0,.66,z,g);s.rotation.z=k*PI/8}cyl(.1,.1,.18,f,0,.66,z,g,10).rotation.x=PI/2});
 [-.45,.45].forEach(z=>{const v=box(2.2,.07,.07,m,2.0,.9,z,g);v.rotation.z=-.08});
 for(let i=0;i<4;i++)barrilC(g,-.6+i*.42,1.35,(i%2-.5)*.4);
 return sombraK(g)}
function barrilC(g,x,y,z){cyl(.18,.18,.42,std({map:rep(TXC_.aduela,1,1),roughness:.7}),x,y,z,g,12)}
/* o tanque gigante: cilindro de aço rebitado (≈15 m de altura, ≈27 m de largura) com teto cônico, escada e escorridos */
const TQ={x:-18,z:-17,r:8,h:16};
function tanque(gp,quebrado){const g=new T.Group();
 const corpo=new T.Mesh(new T.CylinderGeometry(TQ.r,TQ.r,TQ.h,64,1,!!quebrado,quebrado?2.2:0,quebrado?PI*2-1.5:PI*2),M.aco);corpo.position.y=TQ.h/2;g.add(corpo);
 if(!quebrado){const teto=new T.Mesh(new T.ConeGeometry(TQ.r+.15,1.8,64),M.aco);teto.position.y=TQ.h+.9;g.add(teto)}
 /* anéis de chapas e linhas de rebites */
 for(let y=2;y<TQ.h;y+=2.6){const a=new T.Mesh(new T.TorusGeometry(TQ.r+.02,.05,6,96),M.ferroE);a.rotation.x=PI/2;a.position.y=y;g.add(a)}
 /* escada de serviço */
 if(!quebrado){const ang=.55,ex=Math.sin(ang)*(TQ.r+.25),ez=Math.cos(ang)*(TQ.r+.25);[-.25,.25].forEach(d=>cyl(.03,.03,TQ.h,M.ferroE,ex+d*Math.cos(ang),TQ.h/2,ez-d*Math.sin(ang),g,5));for(let y=.4;y<TQ.h;y+=.45)box(.5,.03,.03,M.ferroE,ex,y,ez,g).rotation.y=ang}
 g.position.set(TQ.x,0,TQ.z);gp.add(sombraK(g));g.userData.corpo=corpo;return g}
/* escorrido de melaço na chapa (FX50): fio grosso e brilhante descendo pelo aço, na face virada para a rua */
function escorridos(gp,n){const L=[];for(let i=0;i<n;i++){const a=-.7+i*(1.4/(n-1))+(rnd()-.5)*.05,y0=4+rnd()*9,len=1.5+rnd()*3.5;
  const g=new T.Group();const fio=new T.Mesh(new T.CylinderGeometry(.05,.09,1,8),M.melacoC);fio.geometry.translate(0,-.5,0);g.add(fio);const gota=new T.Mesh(new T.SphereGeometry(.13,12,10),M.melacoC);gota.scale.y=1.4;g.add(gota);
  g.position.set(TQ.x+Math.sin(a)*(TQ.r+.06),y0,TQ.z+Math.cos(a)*(TQ.r+.06));g.userData={fio,gota,len,y0,d:rnd()};gp.add(g);L.push(g)}return L}
/* trilho de trem elevado de ferro, ao longo da rua (x), com um trecho que entorta (plano 16) */
const TR={z:-3.6,y:6};
function trilhoElevado(gp,torto){const g=new T.Group();
 for(let x=-48;x<=48;x+=6){if(torto&&x>=4&&x<=10)continue;[-.8,.8].forEach(d=>{const c=box(.3,TR.y,.3,M.ferro,x,TR.y/2,TR.z+d,g);box(.5,.2,.5,M.ferroE,x,.1,TR.z+d,g)});box(.25,.25,1.9,M.ferro,x,TR.y-.3,TR.z,g);beam(v3(x,1.2,TR.z-.8),v3(x,TR.y-.6,TR.z+.8),.05,M.ferro,g);beam(v3(x,1.2,TR.z+.8),v3(x,TR.y-.6,TR.z-.8),.05,M.ferro,g)}
 const vao=(x0,x1,par)=>{const w=x1-x0,cx=(x0+x1)/2;[-.8,.8].forEach(d=>{box(w,.7,.18,M.ferro,cx,TR.y+.1,TR.z+d,par);for(let x=x0+.5;x<x1;x+=1)beam(v3(x,TR.y-.2,TR.z+d),v3(x+.5,TR.y+.4,TR.z+d),.03,M.ferroE,par)});
  for(let x=x0;x<x1;x+=.5)box(.18,.1,2.0,M.tabua,x,TR.y+.5,TR.z,par);[-.45,.45].forEach(d=>box(w,.08,.07,std({color:'#6a6a66',metalness:.8,roughness:.3}),cx,TR.y+.6,TR.z+d,par))};
 if(!torto){vao(-48,48,g)}else{vao(-48,4,g);vao(10,48,g)}
 /* trecho que entorta: pivô na ponta esquerda (x=4) */
 const pv=new T.Group();pv.position.set(4,TR.y,0);const sec=new T.Group();sec.position.set(-4,-TR.y,0);vao(4,10,sec);pv.add(sec);g.add(pv);
 [7].forEach(x=>[-.8,.8].forEach(d=>{const c=box(.3,TR.y,.3,M.ferro,x,TR.y/2,TR.z+d,torto?g:sec)}));
 gp.add(sombraK(g));return{g,pv}}
/* porto ao fundo: água, cais e um veleiro de carga genérico */
function porto(gp){const ag=plane(400,140,std({color:'#33485a',roughness:.15,metalness:.4}),gp);ag.rotation.x=-PI/2;ag.position.set(0,-.4,-100);
 box(120,.6,4,M.pedra,0,-.1,-31,gp);const casco=box(18,3,4,std({color:'#2a2a2e',roughness:.6}),-30,1.0,-38,gp);box(18,.3,4.2,std({color:'#8a2a24'}),-30,-.2,-38,gp);
 [-36,-30,-24].forEach(x=>{cyl(.15,.2,16,std({color:'#5a4232'}),x,10,-38,gp,8);box(5,.12,.12,std({color:'#5a4232'}),x,12,-38,gp)});
 for(let i=0;i<6;i++){const h=5+rnd()*6;box(8,h,6,M.tijolo(2,h/3,'#c8b0a0'),24+i*9,h/2,-34-rnd()*6,gp)}}
/* montinhos de neve suja na beira da calçada (janeiro em Boston) */
function neveSuja(gp,n,z){for(let i=0;i<n;i++){const s=new T.Mesh(new T.SphereGeometry(.6+rnd()*.5,10,6),M.neve);s.scale.set(1.6,.35,.8);s.position.set(-40+rnd()*80,0,z+(rnd()-.5)*.6);s.receiveShadow=true;gp.add(s)}}
/* ---------- CEN-159 / CEN-160 / bairro décadas depois ---------- */
const MOD=CT.MOD={};
function bairro(modo){return gp=>{const coberto=modo==='coberto',anos=modo==='anos';
 /* chão: paralelepípedo de foto; calçadas de laje */
 const chM=texReal('paralelepipedo',40,8,{relevo:1.4});MOD[modo]={chM};
 const ch=plane(160,32,chM,gp);ch.rotation.x=-PI/2;ch.position.set(0,0,-4);
 const cal=texReal('pedra',30,1.5,{relevo:.8,cor:'#b8b2a8'});box(160,.16,1.6,cal,0,.08,-5.2,gp);box(160,.16,1.6,cal,0,.08,6.2,gp);
 /* fileira de prédios de trás (com vão para o pátio do tanque) e da frente */
 let x=-4,i=0;while(x<48){const w=5.5+rnd()*2.5,h=8.5+rnd()*3;predio(gp,x+w/2,-6,w,h,1,i++);x+=w+.05}
 x=-48;i=0;while(x<48){const w=5.5+rnd()*2.5,h=8+rnd()*3;predio(gp,x+w/2,7,w,h,-1,i++);x+=w+.05}
 /* pátio do tanque: cerca de ferro e barris; o tanque (ou o que sobrou dele) */
 if(!anos){for(let xx=-30;xx<-5;xx+=.4)if(xx<-21||xx>-12)cyl(.025,.025,1.4,M.ferroE,xx,.7,-6.2,gp,4);[[-25.5,9],[-8.5,7]].forEach(([c,w])=>{box(w,.05,.05,M.ferroE,c,1.35,-6.2,gp);box(w,.05,.05,M.ferroE,c,.4,-6.2,gp)});
  CT['tq_'+modo]=tanque(gp,coberto);for(let k=0;k<8;k++)barril(gp,-27+k*1.1,-7.4+(k%2)*.5,k)}
 else{/* décadas depois: no lugar do tanque, um parquinho com árvores e banco */
  const gr=plane(26,12,std({color:'#5f8a46',roughness:.95}),gp);gr.rotation.x=-PI/2;gr.position.set(-17.5,.02,-13);
  for(let k=0;k<6;k++){const g2=new T.Group();cyl(.14,.2,2.2,std({color:'#5a4030'}),0,1.1,0,g2,8);for(let j=0;j<5;j++){const f=new T.Mesh(new T.IcosahedronGeometry(1.1,0),std({color:['#4E8A3A','#3E7A30','#5E9A48'][j%3],roughness:.9,flatShading:true}));f.position.set((rnd()-.5)*1.6,2.8+rnd()*.8,(rnd()-.5)*1.6);g2.add(f)}g2.position.set(-28+k*4.2,0,-10-(k%2)*3);gp.add(sombraK(g2))}
  box(2.2,.1,.5,M.tabua,-16,.55,-7.6,gp);box(2.2,.5,.1,M.tabua,-16,.85,-7.85,gp)}
 /* trilho elevado */
 const tr=trilhoElevado(gp,coberto);if(!anos){CT['tr_'+modo]=tr}else{tr.g.visible=false}
 /* postes, barris, caixotes, carroça */
 for(let xx=-30;xx<44;xx+=9){poste(gp,xx,5.2);poste(gp,xx+4.5,-4.6)}
 [[3,-4.9],[3.7,-4.7],[14,-4.8],[22,-4.9],[-2,5.4],[11,5.6],[26,5.5]].forEach(([a,b],k)=>barril(gp,a,b,k));
 [[4.6,-4.8,1],[15,-4.9,.8],[12,5.5,1.1],[27,5.6,.9]].forEach(([a,b,s])=>caixote(gp,a,b,s));
 if(!anos){neveSuja(gp,16,-4.2);neveSuja(gp,16,5.1)}
 const car=carroca();car.position.set(6,0,2.4);gp.add(car);CT['car_'+modo]=car;
 if(coberto){car.rotation.set(0,.5,1.35);car.position.set(9,.4,1.6);
  /* rua coberta: calda espessa até a canela, montes e ondulações; tábuas e ferro torto saindo */
  const mel=new T.Mesh(new T.PlaneGeometry(160,30,160,30),M.melacoR);mel.rotation.x=-PI/2;mel.position.set(0,.45,-4);
  const P=mel.geometry.attributes.position;for(let k=0;k<P.count;k++){const a=P.getX(k),b=P.getY(k);P.setZ(k,Math.sin(a*.35+b*.2)*.06+Math.sin(a*1.1-b*.7)*.025+Math.max(0,Math.sin(a*.12+1))*.08)}mel.geometry.computeVertexNormals();mel.receiveShadow=true;gp.add(mel);CT.melPlano=mel;
  for(let k=0;k<22;k++){const m=new T.Mesh(new T.SphereGeometry(.5+rnd()*1.1,16,10),M.melacoR);m.scale.set(1.5,.32,1.1);m.position.set(-30+rnd()*60,.45,-5+rnd()*11);gp.add(m)}
  for(let k=0;k<14;k++){const t=box(1.2+rnd()*1.5,.08,.25,M.tabua,-20+rnd()*40,.5,-4+rnd()*9,gp);t.rotation.set(rnd()*.5,rnd()*3,rnd()*.6)}
  for(let k=0;k<6;k++){const b=box(.12,3+rnd()*2,.12,M.ferro,-12+rnd()*30,.8,-3+rnd()*4,gp);b.rotation.set(rnd()-.5,0,(rnd()-.5)*1.6)}
  /* chapas do tanque espalhadas */
  for(let k=0;k<5;k++){const c=box(3,.08,2,M.aco,-16+rnd()*8,.55,-8+rnd()*3,gp);c.rotation.set(rnd()*.6,rnd()*3,rnd()*.5)}
  /* trecho do trilho caído (já torto) */
  tr.pv.rotation.z=-.62;
  /* vapor do frio saindo da calda */
  const vap=[];const vt=cvs(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
  for(let k=0;k<40;k++){const s=new T.Sprite(new T.SpriteMaterial({map:vt,transparent:true,depthWrite:false,opacity:.0,color:'#e8e2da'}));s.position.set(-20+rnd()*40,.6,-5+rnd()*10);s.scale.setScalar(1.5+rnd()*2);s.userData={p:rnd(),x:s.position.x,z:s.position.z};gp.add(s);vap.push(s)}
  CT.vapor=vap}
 if(!coberto&&!anos){CT.esc=escorridos(gp,9);
  /* goteira baixa onde a vizinha enche o balde (plano 7) */
  const a=.08,gx=TQ.x+Math.sin(a)*(TQ.r+.05),gz=TQ.z+Math.cos(a)*(TQ.r+.05);
  const bica=cyl(.06,.06,.4,M.ferroE,gx,1.45,gz+.15,gp,8);bica.rotation.x=PI/2;
  const fio=new T.Mesh(new T.CylinderGeometry(.03,.045,1,8),M.melacoC);fio.geometry.translate(0,-.5,0);fio.position.set(gx,1.42,gz+.36);gp.add(fio);CT.fioBalde=fio;
  /* tinta marrom passando por cima do escorrido (plano 9): fatias da chapa que aparecem uma a uma */
  CT.tinta=[];for(let k=0;k<12;k++){const th0=.28+k*.045;const m=new T.Mesh(new T.CylinderGeometry(TQ.r+.05,TQ.r+.05,2.0,4,1,true,th0,.05),std({color:'#3a1e0c',roughness:.3}));m.position.set(TQ.x,1.7,TQ.z);m.visible=false;gp.add(m);CT.tinta.push(m)}
  /* rebites que estouram em fila subindo a chapa (FX49) */
  CT.reb=[];const rt=cvs(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,250,220,1)');gr.addColorStop(.3,'rgba(255,200,110,.9)');gr.addColorStop(1,'rgba(255,140,40,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
  for(let k=0;k<14;k++){const a2=.05+(k%2)*.02,y=1.2+k*1.05;const s=new T.Sprite(new T.SpriteMaterial({map:rt,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));s.position.set(TQ.x+Math.sin(a2)*(TQ.r+.3),y,TQ.z+Math.cos(a2)*(TQ.r+.3));s.visible=false;gp.add(s);
   const pc=[];for(let j=0;j<4;j++){const b=new T.Mesh(new T.SphereGeometry(.06,6,4),M.ferroE);b.visible=false;gp.add(b);pc.push(b)}CT.reb.push({s,pc,y,a:a2})}
  /* jarra e colher na tampa de um barril (plano 3: close em câmera lenta) */
  const bx=10.4,bz=5.0;barril(gp,bx,bz,0);const jar=cyl(.12,.1,.26,new T.MeshStandardMaterial({color:'#c8d8e0',roughness:.05,metalness:.1,transparent:true,opacity:.45}),bx,1.0,bz,gp,20);
  cyl(.11,.09,.18,M.melacoC,bx,.96,bz,gp,20);const col=new T.Group();const cab=box(.03,.02,.38,std({color:'#c8ccd0',metalness:.9,roughness:.2}),0,0,.2,col);const con=new T.Mesh(new T.SphereGeometry(.07,16,8,0,PI*2,PI/2,PI/2),std({color:'#c8ccd0',metalness:.9,roughness:.2,side:T.DoubleSide}));con.scale.set(1,.45,1.3);col.add(con);
  const conM=new T.Mesh(new T.SphereGeometry(.064,16,8,0,PI*2,PI/2,PI/2),M.melacoC);conM.scale.set(1,.42,1.25);conM.position.y=.003;col.add(conM);col.position.set(bx,1.45,bz);col.rotation.x=.25;gp.add(col);
  const fioC=new T.Mesh(new T.CylinderGeometry(.006,.014,1,10),M.melacoC);fioC.geometry.translate(0,-.5,0);fioC.position.set(bx,1.43,bz);gp.add(fioC);const gotaC=new T.Mesh(new T.SphereGeometry(.018,12,10),M.melacoC);gotaC.scale.y=1.5;gp.add(gotaC);CT.colher={fioC,gotaC,bx,bz};
  /* a onda (FX48): face que sobe, crista que enrola, espuma dourada, calda lisa atrás */
  CT.onda=onda();gp.add(CT.onda);CT.onda.visible=false}
 porto(gp);
 /* luz: sol baixo de inverno por trás/lado (contraluz nas cenas da rua), céu frio */
 const hemi=new T.HemisphereLight(anos?'#e8ecf2':'#e2dcd2',anos?'#8a8070':'#6a5a4c',.8);gp.add(hemi);
 const lu=dirL(gp,anos?'#fff0d8':'#ffd9b0',2,anos?v3(18,26,16):v3(-26,11,-22),v3(0,1,-4),26,4096);
 const upd=t=>{if(CT.vapor&&coberto)CT.vapor.forEach(s=>{const k=(t*.12+s.userData.p)%1;s.position.y=.5+k*2.2;s.position.x=s.userData.x+Math.sin(t*.4+s.userData.p*9)*.4;s.material.opacity=Math.sin(k*PI)*.45})};
 return{nome:coberto?'Rua coberta de melaço':anos?'O bairro décadas depois':'Bairro do porto em 1919',ceu:'dia',fog:anos?['#dfe6ee',30,150]:['#d6d0c8',22,120],hemi,sol:lu,expo:1.3,realce:{refl:.1,bloom:coberto?.5:.35,lim:.78},upd}}}
/* ---------- FX48 a onda ---------- */
function onda(){const g=new T.Group();
 const prof=[[1.2,0],[.2,2.2],[-.1,4.4],[.6,6.0],[1.9,6.7],[2.9,6.5],[2.6,7.3],[1.0,8.0],[-2.0,7.6],[-6,5.2],[-10,2.6],[-15,1.4],[-24,1.0]];
 const cv=new T.CatmullRomCurve3(prof.map(p=>v3(p[0],p[1],0)));const S2=cv.getPoints(46);
 const NZ=50,Z0=-12,Z1=6.9,pos=[],idx=[];
 for(let j=0;j<=NZ;j++){const z=lp(Z0,Z1,j/NZ),va=Math.sin(z*.45)*.6+Math.sin(z*1.3+1)*.25,hk=1+Math.sin(z*.3+2)*.08;
  S2.forEach(p=>pos.push(p.x+va*(p.y/8),p.y*hk,z))}
 const n=S2.length;for(let j=0;j<NZ;j++)for(let i=0;i<n-1;i++){const a=j*n+i,b=a+1,c=a+n,d=c+1;idx.push(a,c,b,b,c,d)}
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setIndex(idx);geo.computeVertexNormals();
 const face=new T.Mesh(geo,M.melaco);face.castShadow=true;face.receiveShadow=true;g.add(face);
 /* calda lisa atrás da onda, até o tanque */
 const tras=plane(120,19,M.melaco,g);tras.rotation.x=-PI/2;tras.position.set(-84,.95,-2.55);
 /* espuma dourada ao longo da crista e gotas voando à frente */
 const esp=[];for(let k=0;k<70;k++){const m=new T.Mesh(new T.SphereGeometry(.12+rnd()*.18,10,8),M.espuma);m.position.set(1.5+rnd()*1.6,6.4+rnd()*1.6,lp(Z0,Z1,rnd()));m.scale.set(1,.6,1);g.add(m);esp.push(m)}
 const gotas=[];for(let k=0;k<50;k++){const m=new T.Mesh(new T.SphereGeometry(.06+rnd()*.08,8,6),M.melaco);g.add(m);gotas.push({m,p:rnd(),z:lp(Z0,Z1,rnd()),v:.6+rnd()*.8})}
 g.userData={esp,gotas};return g}
mkEnv('bairro',bairro('calmo'));mkEnv('coberto',bairro('coberto'));mkEnv('anos',bairro('anos'));
/* ---------- CEN-161 tribunal antigo ---------- */
mkEnv('tribunal',gp=>{const W=14,D=13,H=7.5;
 const mad=texReal('tabuas',4,2,{cor:'#7a5238'}),madE=std({color:'#3a2416',roughness:.45}),madC=std({color:'#5a3a24',roughness:.5});
 const fl=plane(W,D,texReal('tabuas',5,5,{cor:'#a07850'}),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+3;
 const fundo=plane(W,H,mad,gp);fundo.position.set(0,H/2,-D+3);
 const teto=plane(W,D,std({color:'#2a1e16',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+3);
 /* parede da direita lisa com lambri; parede da esquerda com janelas altas e luz entrando */
 const pd=plane(D,H,mad,gp);pd.rotation.y=-PI/2;pd.position.set(W/2,H/2,-D/2+3);
 const zj=[-7.5,-3.5,.5];const pe=(w,h,z,y)=>{const m=plane(w,h,mad,gp);m.rotation.y=PI/2;m.position.set(-W/2,y,z)};
 pe(D,1.6,-D/2+3,.8);pe(D,1.6,-D/2+3,H-.8);[[-10,-8.6],[-6.4,-4.6],[-2.4,-.6],[1.4,3]].forEach(([a,b])=>pe(b-a,H-3.2,(a+b)/2,H/2));
 zj.forEach(z=>{const v=plane(2,H-3.2,std({color:'#fff2d8',emissive:'#ffe0b0',emissiveIntensity:1.2,roughness:1}),gp);v.rotation.y=PI/2;v.position.set(-W/2-.05,H/2,z);
  [[0,0],[0,.6],[0,-.6]].forEach(()=>{});box(.1,H-3.2,.08,madE,-W/2+.02,H/2,z,gp);box(.1,.08,2,madE,-W/2+.02,H/2,z,gp)});
 /* feixes de luz volumétricos (aditivos) e poeira */
 const fx=cvs(64,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(255,230,180,.0)');gr.addColorStop(.15,'rgba(255,230,180,.55)');gr.addColorStop(1,'rgba(255,230,180,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
 zj.forEach(z=>{const f=new T.Mesh(new T.PlaneGeometry(2.2,10),new T.MeshBasicMaterial({map:fx,transparent:true,opacity:.35,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));f.position.set(-3,3.2,z+1.4);f.rotation.set(0,PI/2-.5,-.85);gp.add(f)});
 /* mesa alta do juiz com tribuna, grade de madeira, bancos do público */
 box(5,1.5,1.4,madC,0,.75,-6.2,gp);box(5.3,.12,1.7,madE,0,1.56,-6.2,gp);box(6,.6,2.6,madE,0,.3,-7.4,gp);
 for(let i=0;i<5;i++)box(.6,1.1,.06,madE,-2+i,.75,-5.47,gp);
 box(1.2,.9,.8,madC,3.6,.45,-5.2,gp);box(1.2,.9,.8,madC,-3.6,.45,-5.2,gp);
 for(let x=-5;x<=5;x+=.5)cyl(.04,.04,.9,madE,x,.45,-1.2,gp,6);box(10.4,.08,.12,madE,0,.92,-1.2,gp);
 for(let r=0;r<3;r++)[-1,1].forEach(k=>{box(4.2,.1,.6,madC,k*3.4,.5,.6+r*1.5,gp);box(4.2,.6,.08,madC,k*3.4,.85,.9+r*1.5,gp)});
 CT.bloco=box(.3,.08,.3,madE,.6,1.66,-6.0,gp);
 /* lustres apagados, relógio redondo, bandeirolas lisas (sem símbolo) */
 [-3,3].forEach(x=>{cyl(.02,.02,1.4,M.ferroE,x,H-.7,-3,gp,4);const l=glowSpr('#ffd08a',1.0,.7);l.position.set(x,H-1.5,-3);gp.add(l);const pl=new T.PointLight('#ffb870',.6,8,2);pl.position.set(x,H-1.6,-3);gp.add(pl)});
 const rel=new T.Group();cyl(.5,.5,.08,std({color:'#f4efe4'}),0,0,0,rel,32).rotation.x=PI/2;rel.add(new T.Mesh(new T.TorusGeometry(.5,.05,8,32),madE));box(.03,.3,.02,std({color:'#231819'}),0,.12,.05,rel);box(.22,.03,.02,std({color:'#231819'}),.09,0,.05,rel);rel.position.set(0,5.4,-D+3.06);gp.add(rel);
 const po=new T.BufferGeometry(),PP=[];for(let i=0;i<500;i++)PP.push(-6+rnd()*8,rnd()*6,-9+rnd()*11);po.setAttribute('position',new T.Float32BufferAttribute(PP,3));
 const poe=new T.Points(po,new T.PointsMaterial({color:'#ffe8c0',size:.025,transparent:true,opacity:.7,depthWrite:false}));gp.add(poe);
 const hemi=new T.HemisphereLight('#c8a880','#2a1a10',.5);gp.add(hemi);
 const lu=dirL(gp,'#ffdcaa',2.6,v3(-16,12,-1),v3(0,1,-4),12,4096);
 return{nome:'Tribunal antigo',janela:true,ceu:'dia',fog:null,hemi,sol:lu,expo:1.85,realce:{refl:.12,bloom:.55,lim:.72},
  upd(t){const a=po.attributes.position;for(let i=0;i<a.count;i++){a.setY(i,(a.getY(i)+.002)%6);a.setX(i,a.getX(i)+Math.sin(t*.5+i)*.0015)}a.needsUpdate=true}}});

/* ---------- efeitos por plano ---------- */
let SH={};
const tR=(k,d)=>SH[k]!=null?SH[k]:(d??.4);
/* mesma curva da câmera do plano (para a onda andar junto do travelling) */
const camE=t=>{const C=SH.cam||{},u=cl01(t/Math.max(.01,SH.dur||1));return CV[C.c||'V05'].f(C.u0!=null||C.u1!=null?(C.u0||0)+((C.u1??1)-(C.u0||0))*u:u)};
const reset=()=>{if(CT.onda)CT.onda.visible=false;(CT.tinta||[]).forEach(m=>m.visible=false);(CT.reb||[]).forEach(r=>{r.s.visible=false;r.pc.forEach(b=>b.visible=false)});
 const tr=CT.tr_calmo;if(tr)tr.pv.rotation.z=0;const car=CT.car_calmo;if(car){car.position.set(6,0,2.4);car.rotation.set(0,0,0)}
 if(CT.tq_calmo)CT.tq_calmo.userData.corpo.material.color.set(SH.marrom?'#a86a40':'#ffffff');
 if(CT.melPlano)CT.melPlano.material=M.melacoR};
const ondaEm=(x,t,esc)=>{const O=CT.onda;O.visible=true;O.position.set(x,0,0);O.scale.set(1,esc||1,1);
 O.userData.esp.forEach((m,i)=>{m.position.y+=Math.sin(t*6+i)*.004});
 O.userData.gotas.forEach(d=>{const k=(t*d.v+d.p)%1;d.m.position.set(3+k*5,7.2+Math.sin(k*PI)*2-k*k*6,d.z)})};
Object.assign(FX,{
 limpa:{s(){reset()}},
 /* FX50: escorridos descendo pela chapa (V06, devagar) */
 escorre:{s(){reset()},u(t){(CT.esc||[]).forEach(g=>{const u=g.userData,k=CV.V06.f(cl01((t*.35+u.d)%1));g.userData.fio.scale.y=Math.max(.01,u.len*k);g.userData.gota.position.y=-u.len*k-.08})}},
 balde:{s(){reset()},u(t){FX.escorre.u(t);const f=CT.fioBalde;f.scale.y=.62+Math.sin(t*7)*.03}},
 /* plano 9: a tinta cobre o escorrido, fatia a fatia, no ritmo da pincelada */
 pinta:{s(){reset()},u(t){FX.escorre.u(t);CT.tinta.forEach((m,i)=>{m.visible=t>tR('p0',.2)+i*(SH.pd||.14)})}},
 pintado:{s(){reset();CT.tinta.forEach(m=>m.visible=true)},u(t){FX.escorre.u(t)}},
 /* plano 3: fio dourado da colher em câmera lenta (V06), a gota cai devagar */
 colher:{s(){reset()},u(t){const C=CT.colher,k=CV.V06.f(cl01(t/Math.max(.5,SH.dur||2)));C.fioC.scale.y=.12+k*.3;C.gotaC.position.set(C.bx,1.43-(.12+k*.3)-.02,C.bz)}},
 /* FX49: rebites estouram em fila subindo o tanque, com lascas de ferro e tremor */
 rebites:{s(){reset()},u(t){const t0=tR('r0',.2),dd=SH.rd||.07;CT.reb.forEach((r,i)=>{const k=(t-t0-i*dd)/.25;r.s.visible=k>0&&k<1;if(r.s.visible){r.s.scale.setScalar(.4+CV.V08.f(cl01(k*3))*1.6);r.s.material.opacity=1-k}
   r.pc.forEach((b,j)=>{const kk=t-t0-i*dd;b.visible=kk>0&&kk<1.2;if(b.visible){const a=r.a+(j-1.5)*.4;b.position.set(TQ.x+Math.sin(a)*(TQ.r+.3+kk*3),r.y+kk*2-kk*kk*4,TQ.z+Math.cos(a)*(TQ.r+.3+kk*3))}})})}},
 /* FX48: a onda parada no fundo e crescendo (plano 2), vindo de frente (13), andando junto do travelling (14), derrubando (15, 16) */
 ondaFundo:{s(){reset()},u(t){const e=CV.V05.f(cl01(t/Math.max(.5,SH.dur||1)));ondaEm(lp(tR('ox0',-30),tR('ox1',-18),e),t,lp(.75,1,e))}},
 ondaVem:{s(){reset()},u(t){const e=CV.V08.f(cl01(t/Math.max(.5,(SH.dur||1)*1.1)));ondaEm(lp(tR('ox0',-14),tR('ox1',2),e),t,1)}},
 ondaCorre:{s(){reset()},u(t){const e=camE(t);ondaEm(lp(tR('ox0',-14),tR('ox1',6),e),t,1)}},
 carVira:{s(){reset()},u(t){const e=CV.V05.f(cl01(t/Math.max(.5,SH.dur||1)));ondaEm(lp(tR('ox0',-6),tR('ox1',8),e),t,1);
   const car=CT.car_calmo,k=CV.V08.f(cl01((t-tR('cv',.5))/.45));car.rotation.z=k*1.35;car.rotation.y=k*.5;car.position.set(6+k*2.4,k*.5,2.4-k*.6)}},
 trilhoCai:{s(){reset()},u(t){const e=CV.V05.f(cl01(t/Math.max(.5,SH.dur||1)));ondaEm(lp(tR('ox0',-2),tR('ox1',10),e),t,1);
   const k=cl01((t-tR('tc',.35))/.5),a=k<.5?CV.V08.f(k/.5)*.7:.7-CV.V09.f((k-.5)/.5)*.08;CT.tr_calmo.pv.rotation.z=-a}},
 /* plano 17: a calda esfria e fica fosca (V02) */
 engrossa:{s(){reset()},u(t){const k=CV.V02.f(cl01(t/Math.max(.5,SH.dur||1)));CT.melPlano.material=k>.5?M.melacoF:M.melacoR}},
 /* tribunal: o martelo bate no bloco no tempo da palavra (o contato vem da pose M19 do juiz) */
 tribunal:{s(){reset()}}
});
window.onShot=s=>{SH=s;(s.fx||[]).forEach(k=>FX[k]&&FX[k].s&&FX[k].s())};
}
/* ---------- acabamento do fundo (07-paleta G e H): céu pintado, sol baixo, chão molhado espelhado, luz de cinema ---------- */
fundoRealista({ceu:{seed:7,cob:.55},sol:true,grade:true,montanhas:{bairro:-90,coberto:-90,anos:-90}});
espelho({esc:.5,niveis:[{y:.01},{y:.45,z:[-6,6]}]});
['calmo','anos'].forEach(k=>molhar(CT.MOD[k].chM,{y:.01,k:k==='anos'?.35:.8,lim:.5,esc:.12,umido:.25,escurece:.55}));
molhar(CT.MOD.coberto.chM,{y:.01,k:.3,lim:.6,esc:.12});
luzCinema({preench:'#a8a49c',envs:['bairro','coberto','anos','tribunal'],ao:.6,aoR:.6,piso:.3,desfoque:.55,contraste:1.18,sombra:{tam:26,res:4096,raio:3},nevoa:{y:0,z:-24,op:.25,cor:'#d0d6e0'},poeira:true});
clima({bairro:'sol',coberto:'nublado',anos:'sol',tribunal:'quente'});
/* vida.js: o melaço corre (FX58), a calda fria quase para; o tribunal no ambiente quente aprovado (FX60) */
liquidoVivo({material:CT.M.melaco},{vel:[.6,.15],esc:2.5,forca:.6,onda:.05,rug:.06,metal:.2});
liquidoVivo({material:CT.M.melacoR},{vel:[.35,.1],esc:4,forca:.45,onda:.02,rug:.12,metal:0});
liquidoVivo({material:CT.M.melacoF},{vel:[.04,.01],esc:4,forca:.3,onda:.004,rug:.4,metal:0});
luzCone(ENVS.tribunal.gp,.4,4.2,-3.4,{alvo:[.4,0,-3.6],forca:2.6});
luzCone(ENVS.tribunal.gp,0,5.4,-6.2,{alvo:[0,.95,-6.7],forca:1.6});
estiloCinema({recuo:1.32});   /* acabamento aprovado no style frame; a história é de dia */
/* luzes práticas nos lampiões (só acendem no clima 'cinema', 07-paleta J) */
['bairro','coberto','anos'].forEach(k=>[[-16.5,-4.6],[1.5,-4.6],[-12,5.2],[6,5.2]].forEach(([x,z])=>luzPratica(ENVS[k].gp,x,3.75,z,{forca:1.4,alcance:11,halo:2.0})));
/* lampiões perto da ação, para a fonte de luz aparecer no quadro (estilo cinema) */
[[-14.6,-9.6],[-20.6,-9.1]].forEach(([x,z])=>lampiaoCine(ENVS.bairro.gp,x,z));[[2.4,.6]].forEach(([x,z])=>lampiaoCine(ENVS.anos.gp,x,z));
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
