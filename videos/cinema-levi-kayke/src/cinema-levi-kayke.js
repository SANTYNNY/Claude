/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CEN-100: SALA DE CINEMA LOTADA (vista da tela para a plateia) =================
   Plateia em degraus, poltronas de veludo vinho, lambri e painéis acústicos, arandelas âmbar, luz de degrau,
   janela do projetor no fundo com o feixe passando por cima, placa SAÍDA. Todos olham para +z (a tela). */
const FILA=[];for(let k=6;k>=1;k--)FILA.push({z:-1.35*k,y:.5*k,imp:k%2});FILA.push({z:0,y:0,imp:0,pr:true},{z:2.9,y:-1.05,imp:1},{z:4.1,y:-1.5,imp:0});
const lugares=f=>f.imp?[-4,-3,-2,-1,0,1,2,3,4]:[-4.5,-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5,4.5];
mkEnv('cinema',gp=>{
 const veludo=cvs(256,256,(g,w,h)=>{g.fillStyle='#74161F';g.fillRect(0,0,w,h);for(let i=0;i<5200;i++){g.fillStyle=sr()<.5?'rgba(255,150,150,.07)':'rgba(30,0,8,.12)';g.fillRect(sr()*w,sr()*h,2,4)}});
 const carpete=cvs(512,512,(g,w,h)=>{g.fillStyle='#322C4A';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x+y)%2?'#7A2436':'#C98A34';g.beginPath();g.arc(x*64+32,y*64+32,(x+y)%2?15:7,0,7);g.fill()}for(let i=0;i<9000;i++){g.fillStyle='rgba(0,0,0,.14)';g.fillRect(sr()*w,sr()*h,2,2)}});
 const painel=cvs(512,1024,(g,w,h)=>{g.fillStyle='#30121A';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=32){const q=g.createLinearGradient(x,0,x+32,0);q.addColorStop(0,'#2a0c15');q.addColorStop(.3,'#521b27');q.addColorStop(1,'#270c13');g.fillStyle=q;g.fillRect(x,0,32,h)}});
 const velM=std({map:veludo,bumpMap:veludo,bumpScale:.02,roughness:.75}),escM=std({color:'#0f0d11',roughness:.7}),braM=std({map:rep(TXM.tabua,.3,.3),roughness:.4});
 /* poltronas instanciadas */
 const rr=(w,h,r,d)=>{const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:.03,bevelSize:.03,bevelSegments:2,curveSegments:5})};
 const L=[];FILA.forEach(f=>lugares(f).forEach(x=>L.push([x,f.y,f.z])));
 const inst=(geo,m,dx,dy,dz)=>{const I=new T.InstancedMesh(geo,m,L.length),M=new T.Matrix4();L.forEach((p,i)=>I.setMatrixAt(i,M.makeTranslation(p[0]+dx,p[1]+dy,p[2]+dz)));I.castShadow=I.receiveShadow=true;I.frustumCulled=false;gp.add(I)};
 inst(rr(.8,.98,.16,.1),velM,0,.84,-.72);inst(rr(.56,.6,.1,.04),std({map:veludo,color:'#ffd0d0',roughness:.8}),0,.92,-.6);
 inst(new T.BoxGeometry(.76,.16,.55),velM,0,.4,-.33);inst(new T.BoxGeometry(.72,.3,.4),escM,0,.17,-.42);
 [-.47,.47].forEach(dx=>{inst(new T.BoxGeometry(.1,.07,.6),braM,dx,.66,-.3);inst(new T.BoxGeometry(.07,.62,.44),escM,dx,.32,-.36)});
 /* degraus com carpete e fita de luz */
 const carM=std({map:rep(carpete,5,1.2),roughness:.95}),fita=emis('#FFB04A',2.0);
 FILA.forEach(f=>{const d=f.pr?2.9:1.36,zc=f.pr?.75:f.z+.05;const b=box(11.4,3,d,carM,0,f.y-1.5,zc,gp);b.receiveShadow=true;box(11.2,.025,.03,fita,0,f.y-.03,zc+d/2+.01,gp)});
 /* paredes, lambri, painéis, arandelas */
 const pM=std({color:'#1F1016',roughness:.9}),paM=std({map:painel,bumpMap:painel,bumpScale:.05,roughness:.85}),mad=std({map:rep(TXM.tabua,2,1),roughness:.45}),our=std({color:'#caa65a',metalness:.8,roughness:.25});
 const fundo=plane(12,11,pM,gp);fundo.position.set(0,5,-9.35);
 [-4.6,-2.3,2.3,4.6].forEach(x=>{box(1.7,3.1,.12,paM,x,5.6,-9.25,gp);box(1.8,.06,.16,our,x,7.2,-9.22,gp);box(1.8,.06,.16,our,x,4.02,-9.22,gp)});
 [-1,1].forEach(s=>{const w=plane(20,13,pM,gp);w.rotation.y=-s*PI/2;w.position.set(s*5.6,4.5,-1);
  for(let i=0;i<6;i++){const z=-8+i*2.4,y=Math.max(0,-z/1.35*.5);box(.14,3.4,1.6,paM,s*5.5,y+3.1,z,gp);box(.18,.9,2.4,mad,s*5.5,y+.5,z,gp);
   const a=new T.Group();a.position.set(s*5.32,y+2.6,z+1.2);cyl(.07,.16,.34,emis('#FFC46A',2.4),0,0,0,a,14);cyl(.05,.05,.12,our,0,-.22,0,a,10);const h=glowSpr('#ffb050',1.7,.55);a.add(h);gp.add(a)}
  const p=new T.PointLight('#ffa050',1.1,8,1.6);p.position.set(s*4.6,3.6,-2.6);gp.add(p);const p2=new T.PointLight('#ffa050',.9,8,1.6);p2.position.set(s*4.4,5.6,-7);gp.add(p2)});
 /* teto com pontinhos de luz */
 const teto=plane(12,20,std({color:'#1a1220',roughness:.9}),gp);teto.rotation.x=PI/2;teto.position.set(0,8.6,-1);
 for(let i=0;i<8;i++)for(let j=0;j<5;j++){const e=cyl(.07,.07,.03,emis('#FFE2A8',2.6),-4.4+j*2.2,8.57,-8.6+i*1.9,gp,10);e.castShadow=false}
 /* cabine do projetor e feixe */
 box(1.5,.9,.2,our,0,6.6,-9.25,gp);box(1.3,.7,.24,std({color:'#0a0a10'}),0,6.6,-9.22,gp);const olho=new T.Mesh(new T.CircleGeometry(.17,24),emis('#EAF2FF',4));olho.position.set(0,6.6,-9.08);gp.add(olho);
 const hl=glowSpr('#bcd4ff',2.6,.9);hl.position.set(0,6.6,-8.9);gp.add(hl);const fx=feixe(gp,v3(0,6.6,-9),v3(0,5.2,9),.12,2.6,'#A9C4FF',.2);
 /* saída (lado direito de quem vê) */
 const sd=textPlane('SAÍDA',1.15,.42,{bg:'#0B7A3E',fg:'#ffffff',em:.55,fs:118,border:'#ffffff'});sd.position.set(1.35,3.62,-3.2);gp.add(sd);[-.4,.4].forEach(d=>beam(v3(1.35+d,3.8,-3.23),v3(1.35+d,8.6,-3.23),.015,our,gp));
 /* poeira no feixe */
 const pg=new T.BufferGeometry(),pp3=[];for(let i=0;i<160;i++)pp3.push((sr()-.5)*4,3.8+sr()*2.6,-8+sr()*12);pg.setAttribute('position',new T.Float32BufferAttribute(pp3,3));const po=new T.Points(pg,new T.PointsMaterial({color:'#cfe0ff',size:.025,transparent:true,opacity:.6,depthWrite:false}));gp.add(po);
 /* luz que vem da tela */
 const hemi=new T.HemisphereLight('#aab4ff','#5a2a20',.6);gp.add(hemi);
 const tela=new T.SpotLight('#c8d6ff',1.5,40,.75,.6,1);tela.position.set(.8,5.2,11);tela.target.position.set(0,.8,-2);tela.castShadow=true;tela.shadow.mapSize.set(2048,2048);tela.shadow.bias=-.0008;gp.add(tela,tela.target);
 const A=new T.Color('#c8d6ff'),B=new T.Color('#ffdcc0');
 return{hemi,bg:'#0d0810',expo:1.75,realce:{bloom:.5,sat:1.04,vib:.15,vinh:.24,lim:.86,dofB:.8,dofF:1.3},upd(t){const k=pp(t,1.7,CV.easy.f);tela.color.copy(A).lerp(B,k*.7);tela.intensity=1.45+.2*k;fx.material.opacity=.17+.05*pp(t,.23,CV.easy.f);po.position.y=Math.sin(t*.4)*.12;po.position.x=Math.sin(t*.25)*.15}}});
ENVS.cinema.gp.traverse(o=>{if(o.material&&o.material.isMeshStandardMaterial)rlcMats.add(o.material)});
/* plateia: um figurante por poltrona, menos as duas do Levi e do Kayke */
const LUG={};{let n=3;const ids=[1,4,7,2,5,8,3,6];FILA.forEach((f,fi)=>lugares(f).forEach((x,i)=>{if(f.pr&&Math.abs(x)<1)return;let id='p'+ids[(i*3+fi*2+(i>>2))%8];if(f.y===.5&&x===0)id='p4';(LUG[id]=LUG[id]||[]).push([x,f.z,f.y-.28,.97+((i*7+fi*3)%5)*.012])}))}
Object.entries(LUG).forEach(([k,v])=>{if(v.length>14)console.error('faltam figurantes',k,v.length)});
/* fileiras do fundo mais escuras (os dois amigos ficam em destaque) */
{const pg0=placeGroups;placeGroups=dt=>{pg0(dt);EXTRAS.forEach(m=>{if(!m.visible)return;const d=Math.abs(m.position.z),k=m.position.z>1?.6:Math.max(.72,.94-d*.03);m.material.color.setRGB(k,k*.96,k*1.02)})}}
/* plateia entra no desfoque de profundidade (alfa 1): os dois amigos ficam nítidos e o fundo suaviza */
EXTRAS.forEach(x=>{x.material.onBeforeCompile=()=>{};x.material.needsUpdate=true});
/* boca: volume da voz (build/voz.json, 60 valores/s) */
var VOZ={levi:[],kayke:[]};
window.__amp=id=>{const s=ROTEIRO[rtI];if(!s||!VOZ[id])return 0;return VOZ[id][Math.floor((s.t0+rtT)*60)]||0};
/* FX25 pipoca que voa do balde */
const grao3=[];{const gm=std({color:'#FFF1C4',roughness:.8,emissive:'#6b5a30',emissiveIntensity:.4});for(let i=0;i<34;i++){const m=new T.Group();[[0,0,0],[.03,.012,0],[-.018,.024,.012]].forEach(p=>{const e=new T.Mesh(new T.IcosahedronGeometry(.02,1),gm);e.position.set(...p);e.castShadow=true;m.add(e)});m.visible=false;S.add(m);grao3.push({m,vx:(i%2?1:-1)*(.75+sr()*1.1),vy:1.7+sr()*1.7,vz:.25+sr()*.7,d:sr()*.12,r:sr()*9})}}
FX.pipoca={s(){},u(t){const T0=ROTEIRO[rtI].pipT||0,c=CB('kayke');grao3.forEach(q=>{const a=t-T0-q.d;q.m.visible=a>0;if(a<=0)return;const y=.72+q.vy*a-4.9*a*a;q.m.position.set(c.x+Math.sign(q.vx)*.05+q.vx*a,Math.max(.03,y),c.z+.12+q.vz*a);if(y>.03)q.m.rotation.set(q.r*a,q.r*a*.7,0)})},e(){grao3.forEach(q=>q.m.visible=false)}};
window.onShot=s=>{grupos=LUG;placeGroups(0)};
function titSet(){}{const e=document.getElementById('tit');if(e)e.style.display='none'}
