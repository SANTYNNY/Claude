/* cenario-tecnicas.js — as 25 técnicas de cenário (cerebro/1-estilo/07-paleta, seção L).
   Só mexe no CENÁRIO (tudo dentro de ENVS[k].gp e os passes de pós no fundo). Os personagens (cartões em S) ficam intocados.
   Entra no montar.py depois do arquivo da cena (precisa dos ambientes prontos). Liga tudo sozinho.
   Para comparar, desligue técnicas por número antes de carregar: window.TEC_OFF=[3,7].
   Os efeitos novos não usam textura com transparência de canvas (no render ela some): usam mistura aditiva ou multiplicativa. */
const TEC_OFF=new Set((window.TEC_OFF||[]).map(Number)),tec=n=>!TEC_OFF.has(n);
const TECN={1:'Ruído procedural',2:'Normal maps',3:'Bump mapping',4:'Variação de rugosidade',5:'Céu HDRI',6:'Luzes práticas',7:'Sombras suaves',8:'Oclusão de ambiente',
 9:'Reflexo planar',10:'Refração da água',11:'Subsurface scattering',12:'Partículas',13:'Luz volumétrica',14:'Espalhamento por instâncias',15:'Profundidade de campo',
 16:'Motion blur',17:'Bloom',18:'Gradação de cor',19:'Frustum culling',20:'Agrupamento de draw calls',21:'Nível de detalhe (LOD)',22:'Luz pré-calculada',23:'Reaproveitamento de objetos',
 24:'Quantização de malha',25:'Tree shaking'};
const TEC={info:{},U:[],T:{value:0}};window.TEC=TEC;
{
const _tE=Object.entries(ENVS);
/* ---------- utilidades ---------- */
/* cada técnica tem a sua sequência aleatória: ligar ou desligar uma não muda o que as outras espalham */
const rndS=seed=>{let s=seed;return()=>(s=(s*16807)%2147483647)/2147483647};let rnd=rndS(20261);
const isLiq=m=>CT.M&&[CT.M.melaco,CT.M.melacoR,CT.M.melacoF,CT.M.melacoC,CT.M.espuma].includes(m);
const mats=new Map();/* material -> [meshes] (só cenário) */
const cenM=[];_tE.forEach(([k,E])=>E.gp.traverse(o=>{if(!o.isMesh||!o.material||Array.isArray(o.material))return;o.userData._env=k;cenM.push(o);if(!mats.has(o.material))mats.set(o.material,[]);mats.get(o.material).push(o)}));
const padrao=m=>(m.isMeshStandardMaterial)&&!m.transparent&&!isLiq(m)&&!m.userData._tecNo;
/* textura de dados (sem canvas): f(u,v)->[r,g,b,a] */
function texD(n,f,rep){const d=new Uint8Array(n*n*4);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const c=f(x/n,y/n),i=(y*n+x)*4;d[i]=c[0];d[i+1]=c[1];d[i+2]=c[2];d[i+3]=c[3]??255}
 const t=new T.DataTexture(d,n,n,T.RGBAFormat);if(rep){t.wrapS=t.wrapT=T.RepeatWrapping}t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t}
/* ruído de valor periódico (para texturas que repetem sem emenda) */
function vnoise(n){const g=[];for(let i=0;i<n*n;i++)g.push(rnd());const s=t=>t*t*(3-2*t);
 return(x,y)=>{x=((x%n)+n)%n;y=((y%n)+n)%n;const xi=Math.floor(x),yi=Math.floor(y),xf=s(x-xi),yf=s(y-yi),a=g[yi*n+xi],b=g[yi*n+(xi+1)%n],c=g[((yi+1)%n)*n+xi],d=g[((yi+1)%n)*n+(xi+1)%n];return a+(b-a)*xf+(c-a)*yf+(a-b-c+d)*xf*yf}}
const N8=vnoise(8),N32=vnoise(32),N64=vnoise(64);
const fbm2=(u,v)=>N8(u*8,v*8)*.5+N32(u*32,v*32)*.3+N64(u*64,v*64)*.2;
/* encadeia onBeforeCompile sem perder o que outros módulos (molhar, liquidoVivo) já injetaram */
function injeta(m,tag,f){const prev=m.onBeforeCompile,pk=m.customProgramCacheKey?m.customProgramCacheKey.call(m):'';m.userData._tec=(m.userData._tec||'')+tag;
 m.onBeforeCompile=function(sh,r){if(prev&&prev!==T.Material.prototype.onBeforeCompile)prev.call(this,sh,r);f(sh)};const key=pk+'|'+tag+m.uuid;m.customProgramCacheKey=()=>key;m.needsUpdate=true}
const GLN=`
float tHash(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float tNoise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(tHash(i),tHash(i+vec3(1,0,0)),f.x),mix(tHash(i+vec3(0,1,0)),tHash(i+vec3(1,1,0)),f.x),f.y),mix(mix(tHash(i+vec3(0,0,1)),tHash(i+vec3(1,0,1)),f.x),mix(tHash(i+vec3(0,1,1)),tHash(i+vec3(1,1,1)),f.x),f.y),f.z);}
float tFbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*tNoise(p);p=p*2.03+17.1;a*=.5;}return s;}`;
/* injeção comum: posição e normal no mundo para as técnicas 1, 4, 11 e 22 */
const UL={uLM:{value:null},uLMo:{value:new T.Vector2()},uLMs:{value:1},uLMk:{value:0}};
function base(sh){if(sh._tecBase)return;sh._tecBase=1;Object.assign(sh.uniforms,UL,{uTc:TEC.T});
 sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <project_vertex>','#include <project_vertex>\n vWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=normalize(mat3(modelMatrix)*objectNormal);');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;uniform float uTc,uLMs,uLMk;uniform vec2 uLMo;uniform sampler2D uLM;'+GLN)}
const ENV_ALVO=[...mats.keys()].filter(padrao);

/* ===== 1. Ruído procedural: manchas, sujeira e desgaste no mundo (sem emenda, sem repetir textura) ===== */
if(tec(1))ENV_ALVO.forEach(m=>injeta(m,'1',sh=>{base(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 {float n1=tFbm(vWP*.55),n2=tFbm(vWP*3.1+5.);float parede=1.-smoothstep(.55,.85,abs(vWN.y));
  diffuseColor.rgb*=.8+.34*n1;diffuseColor.rgb*=1.-.16*smoothstep(.5,.9,n2);
  diffuseColor.rgb*=1.-parede*.32*smoothstep(1.3,0.,vWP.y)*(.6+.4*n2);}`)}));
/* ===== 2. Normal maps gerados da textura de cor (relevo dos tijolos, madeira, pedra) ===== */
TEC.info[2]=0;
if(tec(2)){const cache=new Map();
 const gera=tx=>{if(cache.has(tx.uuid))return cache.get(tx.uuid);const im=tx.image;if(!im||!im.width)return null;const w=Math.min(512,im.width),h=Math.min(512,im.height);
  const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(im,0,0,w,h);let px;try{px=g.getImageData(0,0,w,h).data}catch(e){return null}
  const L=new Float32Array(w*h);for(let i=0;i<w*h;i++)L[i]=(px[i*4]*.3+px[i*4+1]*.59+px[i*4+2]*.11)/255;const at=(x,y)=>L[((y+h)%h)*w+((x+w)%w)];
  const d=new Uint8Array(w*h*4);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const dx=(at(x+1,y-1)+2*at(x+1,y)+at(x+1,y+1))-(at(x-1,y-1)+2*at(x-1,y)+at(x-1,y+1)),dy=(at(x-1,y+1)+2*at(x,y+1)+at(x+1,y+1))-(at(x-1,y-1)+2*at(x,y-1)+at(x+1,y-1));
   const k=4,nx=-dx*k,ny=-dy*k,l=Math.hypot(nx,ny,1),i=(y*w+x)*4;d[i]=(nx/l*.5+.5)*255;d[i+1]=(ny/l*.5+.5)*255;d[i+2]=(1/l*.5+.5)*255;d[i+3]=255}
  const t=new T.DataTexture(d,w,h,T.RGBAFormat);t.wrapS=tx.wrapS;t.wrapT=tx.wrapT;t.repeat.copy(tx.repeat);t.offset.copy(tx.offset);t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;cache.set(tx.uuid,t);return t};
 const tenta=()=>{let falta=0;ENV_ALVO.forEach(m=>{if(!m.map||m.normalMap||m.bumpMap||m.userData._nm)return;const t=gera(m.map);if(!t){falta++;return}m.normalMap=t;m.normalScale=new T.Vector2(.9,.9);m.userData._nm=1;m.needsUpdate=true;TEC.info[2]++});return falta};
 if(tenta())TEC.U.push(()=>{if(!TEC._nm2){if(!tenta())TEC._nm2=1}})}
/* ===== 3. Bump mapping nas superfícies sem textura (metal, pintura, gesso, madeira lisa) ===== */
TEC.info[3]=0;
if(tec(3)){const B=texD(128,(u,v)=>{const n=fbm2(u,v)*.75+N64(u*64+9,v*64+3)*.25;const c=n*255;return[c,c,c]},true);B.repeat.set(3,3);
 ENV_ALVO.forEach(m=>{if(m.map||m.normalMap||m.bumpMap||m.metalness>.5)return;const raio=Math.max(...mats.get(m).map(o=>{const g=o.geometry;if(!g.boundingSphere)g.computeBoundingSphere();return g.boundingSphere.radius*Math.max(o.scale.x,o.scale.y,o.scale.z)}));if(raio<.6)return;m.bumpMap=B;m.bumpScale=.018;m.needsUpdate=true;TEC.info[3]++})}
/* ===== 4. Variação de rugosidade: partes gastas e brilhantes, partes foscas, umidade perto do chão ===== */
if(tec(4))ENV_ALVO.forEach(m=>injeta(m,'4',sh=>{base(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
 {float r=tFbm(vWP*1.7+3.);roughnessFactor=clamp(roughnessFactor*(.62+.62*r)-.18*smoothstep(.35,0.,vWP.y)*step(.4,abs(vWN.y)),.04,1.);}`)}));
/* ===== 5. Céu HDRI: o ambiente de reflexo é capturado do próprio cenário (cubo em HDR), não um céu genérico ===== */
const HDRI={};
if(tec(5)){const _se=setEnv;setEnv=function(k,lz){_se(k,lz);const E=ENVS[k];if(!E)return;
  if(!HDRI[k]){const rt=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});const cc=new T.CubeCamera(.1,700,rt);
   const ah=[...CAST.map(c=>c.mesh),...(typeof EXTRAS!=='undefined'?EXTRAS:[]),...(typeof CLG!=='undefined'?[CLG]:[])].filter(o=>o&&o.visible);ah.forEach(o=>o.visible=false);
   const c=E.cam||{};cc.position.set(c.hx??0,c.hy??2.2,c.hz??0);S.add(cc);const env=S.environment;S.environment=null;cc.update(R,S);S.environment=env;S.remove(cc);ah.forEach(o=>o.visible=true);
   HDRI[k]=PMR.fromCubemap(rt.texture).texture}
  S.environment=HDRI[k]}}
/* ===== 6. Luzes práticas: lampiões a gás acesos (vidro que brilha + luz quente de verdade) ===== */
const LAMP=[];
if(tec(6)){const vid=new T.MeshStandardMaterial({color:'#ffd48a',emissive:'#ffb35a',emissiveIntensity:2.2,roughness:.3});vid.userData._tecNo=1;
 _tE.forEach(([k,E])=>{if(k==='tribunal')return;E.gp.updateMatrixWorld(true);const pos=[];E.gp.traverse(o=>{if(o.isMesh&&o.geometry.parameters&&Math.abs((o.geometry.parameters.height||0)-.42)<.01&&Math.abs((o.geometry.parameters.width||0)-.32)<.01){const p=new T.Vector3();o.getWorldPosition(p);pos.push(p)}});
  pos.forEach(p=>{const g=new T.Mesh(new T.BoxGeometry(.24,.32,.24),vid);g.position.copy(p);E.gp.add(g);const luz=Math.abs(p.x)<22;
   const L=new T.PointLight('#ffb866',luz?(k==='coberto'?4.5:3.4):0,8,2);L.position.set(p.x,p.y-.3,p.z);L.visible=luz;E.gp.add(L);LAMP.push({L,p:p.clone(),k,on:luz})})});TEC.info[6]=LAMP.filter(l=>l.on).length}
/* ===== 7. Sombras suaves: penumbra larga e sem serrilhado (PCF com raio maior e viés que evita listras) ===== */
_tE.forEach(([k,E])=>E.gp.traverse(o=>{if(o.isLight&&o.shadow&&o.castShadow){o.shadow.radius=tec(7)?5.5:0;o.shadow.normalBias=.02;o.shadow.bias=-.0004}}));
/* ===== 8. Oclusão de ambiente: escurecimento de contato sob os objetos (pré-calculado) + o AO de tela que já existia ===== */
TEC.info[8]=0;
if(tec(8)){const AO=texD(64,(u,v)=>{const dx=Math.max(0,Math.abs(u-.5)*2-.45)/.55,dy=Math.max(0,Math.abs(v-.5)*2-.45)/.55,r=Math.min(1,Math.hypot(dx,dy));const c=255-150*Math.pow(1-r,1.8);return[c,c,c]});
 const aoM=new T.MeshBasicMaterial({map:AO,blending:T.MultiplyBlending,premultipliedAlpha:true,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4});aoM.userData._tecNo=1;
 const bb=new T.Box3(),sz=new T.Vector3(),ce=new T.Vector3();
 _tE.forEach(([k,E])=>{E.gp.updateMatrixWorld(true);const chao=k==='coberto'?.46:.012;[...cenM].filter(o=>o.userData._env===k).forEach(o=>{if(!o.visible||isLiq(o.material))return;bb.setFromObject(o);bb.getSize(sz);bb.getCenter(ce);
   const foot=sz.x*sz.z;if(bb.min.y>chao+.12||bb.min.y<chao-1.2||sz.y<.25||foot>40||foot<.01||sz.x>9||sz.z>9)return;
   const d=new T.Mesh(new T.PlaneGeometry(1,1),aoM);d.rotation.x=-Math.PI/2;d.scale.set(sz.x*1.5+.25,sz.z*1.5+.25,1);d.position.set(ce.x,chao+.004,ce.z);d.renderOrder=2;E.gp.add(d);TEC.info[8]++})})}
/* ===== 10. Refração da água: nas poças o chão aparece torto pelas ondinhas + vidro de verdade (transmissão) ===== */
if(tec(10)){(typeof ESP!=='undefined'?ESP.mats:[]).forEach(({m})=>injeta(m,'10',sh=>{base(sh);sh.fragmentShader=sh.fragmentShader.replace('diffuseColor.rgb*=mix(1.,escu,max(wetE,umido*.6));',`diffuseColor.rgb*=mix(1.,escu,max(wetE,umido*.6));
 #ifdef USE_MAP
 {vec2 rp=vec2(sin(vWP.x*7.+uTc*2.1)+sin(vWP.z*9.-uTc*1.7),cos(vWP.z*8.+uTc*1.9)+sin(vWP.x*6.3+uTc*2.4));vec3 tr=texture2D(map,vUv+rp*.006).rgb;
  diffuseColor.rgb=mix(diffuseColor.rgb,tr*escu*vec3(.9,.95,1.05)*(1.+.12*sin(vWP.x*11.+vWP.z*7.+uTc*3.)),wetE*.9);}
 #endif`)}));
 cenM.forEach(o=>{const m=o.material;if(m.transparent&&m.opacity<.6&&m.color&&m.color.getHex()===0xc8d8e0){const g=new T.MeshPhysicalMaterial({color:'#e8f4f8',roughness:.03,metalness:0,transmission:1,ior:1.5,transparent:true,opacity:1});g.userData._tecNo=1;o.material=g}})}
/* ===== 11. Subsurface scattering: a luz atravessa o melaço, a espuma e o vidro dos lampiões (contraluz âmbar) ===== */
if(tec(11)){const alvo=[CT.M&&CT.M.melacoC,CT.M&&CT.M.melaco,CT.M&&CT.M.espuma].filter(Boolean);
 alvo.forEach(m=>injeta(m,'11',sh=>{base(sh);sh.uniforms.uSSS={value:m===CT.M.melacoC?.22:m===CT.M.espuma?.12:.08};sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float uSSS;');sh.fragmentShader=sh.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 #if NUM_DIR_LIGHTS>0
 {vec3 V=normalize(vViewPosition),Ld=directionalLights[0].direction;float borda=1.-abs(dot(normal,V));
  float tr=pow(clamp(dot(V,-Ld+normal*.3),0.,1.),4.)*(.25+.75*borda*borda);
  reflectedLight.directDiffuse+=vec3(1.,.5,.15)*directionalLights[0].color*tr*uSSS;}
 #endif`)}))}
/* ===== 12. Partículas: poeira e fiapos dourados no sol, vapor frio sobre a calda ===== */
const PART=[];
if(tec(12)){rnd=rndS(12012);const sp=texD(32,(u,v)=>{const r=Math.min(1,Math.hypot(u-.5,v-.5)*2),c=255*Math.pow(1-r,2.2);return[c,c*.9,c*.75]});
 _tE.forEach(([k,E])=>{if(k==='tribunal')return;const n=1100,g=new T.BufferGeometry(),p=new Float32Array(n*3),sd=[];for(let i=0;i<n;i++){sd.push([rnd()*60-30,rnd()*7+.3,rnd()*22-14,rnd()*6.28,.2+rnd()*.5]);}
  g.setAttribute('position',new T.BufferAttribute(p,3));const m=new T.PointsMaterial({map:sp,size:k==='coberto'?.12:.09,blending:T.AdditiveBlending,transparent:true,depthWrite:false,color:k==='coberto'?'#c8ccd4':'#ffd9a0',opacity:.9});m.userData._tecNo=1;
  const P=new T.Points(g,m);P.frustumCulled=false;E.gp.add(P);PART.push({P,sd,k})})}
/* ===== 13. Luz volumétrica: feixes de sol entrando entre a estrutura do trilho elevado e as janelas ===== */
const FEIXE=[];
if(tec(13)){rnd=rndS(13013);const ft=texD(64,(u,v)=>{const a=Math.sin(u*Math.PI),b=Math.pow(1-v,1.3)*Math.min(1,v*6),c=255*a*a*b*(.75+.25*N32(u*32,v*4));return[c,c*.86,c*.66]});
 _tE.forEach(([k,E])=>{if(k==='coberto')return;const sol=[E.sol,E.sun].find(x=>x&&x.isDirectionalLight);const dir=new T.Vector3(-26,11,-22).normalize();if(sol){sol.updateMatrixWorld();sol.target.updateMatrixWorld();dir.setFromMatrixPosition(sol.matrixWorld).sub(new T.Vector3().setFromMatrixPosition(sol.target.matrixWorld)).normalize()}
  const m=new T.MeshBasicMaterial({map:ft,blending:T.AdditiveBlending,transparent:true,depthWrite:false,side:T.DoubleSide,opacity:k==='tribunal'?.26:.2,color:'#ffe2b0',fog:false});m.userData._tecNo=1;
  const L=k==='tribunal'?[[-5.6,4.6,-4],[-5.6,4.6,0],[-5.6,4.6,3.6]]:[[-16,0,-3],[-8,0,-3],[-1,0,-3],[6,0,-3],[13,0,-3],[-12,0,1],[3,0,1]];
  L.forEach(([x,y,z],i)=>{const h=k==='tribunal'?7:14,w=k==='tribunal'?1.3:1.1+rnd()*.8;const g=new T.PlaneGeometry(w,h);g.translate(0,-h/2,0);const f=new T.Mesh(g,m);
   const top=k==='tribunal'?new T.Vector3(x,y,z):new T.Vector3(x,0,z).addScaledVector(dir,h);f.position.copy(top);const q=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,-1,0),dir.clone().negate());f.quaternion.copy(q);
   if(k==='tribunal')f.quaternion.setFromUnitVectors(new T.Vector3(0,-1,0),new T.Vector3(.75,-.62,.1).normalize());E.gp.add(f);FEIXE.push({f,i})})})}
/* ===== 14. Espalhamento por instâncias: mato entre as pedras, pedrinhas, palha, papel e lascas (milhares, 1 chamada cada) ===== */
TEC.info[14]=0;
if(tec(14)){rnd=rndS(14014);const dummy=new T.Object3D();
 const tipos=[{nome:'mato',geo:(()=>{const g=new T.ConeGeometry(.035,.16,4,1);g.translate(0,.08,0);return g})(),mat:new T.MeshStandardMaterial({color:'#5f7a35',roughness:.9}),n:900,perto:true,esc:[.6,1.5]},
  {nome:'pedrinha',geo:new T.DodecahedronGeometry(.045,0),mat:new T.MeshStandardMaterial({color:'#8a8278',roughness:.85}),n:700,esc:[.5,1.4],ach:.55},
  {nome:'palha',geo:(()=>{const g=new T.BoxGeometry(.22,.008,.012);g.translate(0,.004,0);return g})(),mat:new T.MeshStandardMaterial({color:'#c9a85a',roughness:.8}),n:600,esc:[.6,1.3]},
  {nome:'papel',geo:(()=>{const g=new T.PlaneGeometry(.14,.1);g.rotateX(-Math.PI/2);g.translate(0,.006,0);return g})(),mat:new T.MeshStandardMaterial({color:'#e6ddc8',roughness:.9,side:T.DoubleSide}),n:60,esc:[.8,1.3]}];
 _tE.forEach(([k,E])=>{if(k==='tribunal')return;E.gp.updateMatrixWorld(true);
  /* sem raycast (lento): caixas de contorno. chão = peça grande e baixa; qualquer outra peça em cima do ponto ocupa o lugar */
  const CX=[];cenM.forEach(o=>{if(o.userData._env!==k||!o.visible)return;let p=o.parent,v=true;while(p&&p!==E.gp){if(!p.visible)v=false;p=p.parent}if(!v)return;const b=new T.Box3().setFromObject(o),sz=b.getSize(new T.Vector3());CX.push({b,chao:sz.y<.7&&sz.x*sz.z>30&&b.max.y<.7})});
  const chaoEm=(x,z)=>{let y=null;for(const c of CX){const b=c.b;if(x<b.min.x||x>b.max.x||z<b.min.z||z>b.max.z)continue;if(c.chao){y=Math.max(y??-9,b.max.y)}else if(b.max.y>.14&&b.min.y<1.6&&(b.max.x-b.min.x)*(b.max.z-b.min.z)>.02)return null}return y};
  const set=k==='coberto'?[{nome:'lasca',geo:(()=>{const g=new T.BoxGeometry(.35,.03,.08);g.translate(0,.015,0);return g})(),mat:new T.MeshStandardMaterial({color:'#7a5232',roughness:.8}),n:260,esc:[.6,1.8],y0:.44},{nome:'espuma',geo:new T.SphereGeometry(.05,6,4),mat:CT.M&&CT.M.espuma||new T.MeshStandardMaterial({color:'#c79a55'}),n:240,esc:[.5,1.6],ach:.4,y0:.44}]:tipos;
  set.forEach(tp=>{tp.mat.userData._tecNo=1;const im=new T.InstancedMesh(tp.geo,tp.mat,tp.n);im.castShadow=false;im.receiveShadow=true;let c=0,tent=0;
   while(c<tp.n&&tent<tp.n*14){tent++;let x=rnd()*64-32,z=rnd()*22-15;if(tp.perto){/* mato nas juntas, junto às paredes e postes */const b=rnd()<.5?-5.2+rnd()*.9:4.6+rnd()*1.2;z=rnd()<.7?b:z}
    let y=chaoEm(x,z);if(y==null)continue;if(tp.y0!=null)y=tp.y0;else if(y>.1)y=Math.min(y,.02);if(tp.y0!=null?Math.abs(y-tp.y0)>.08:y>.1)continue;const s=tp.esc[0]+rnd()*(tp.esc[1]-tp.esc[0]);dummy.position.set(x,y,z);dummy.rotation.set(0,rnd()*6.28,0);dummy.scale.set(s,s*(tp.ach||1),s);dummy.updateMatrix();im.setMatrixAt(c++,dummy.matrix)}
   im.count=c;im.instanceMatrix.needsUpdate=true;E.gp.add(im);TEC.info[14]+=c})})}

/* ---------- por quadro ---------- */
let camAnt=null;const VPprev=new T.Matrix4(),VPcur=new T.Matrix4(),VPinv=new T.Matrix4();
const fr=(t,dt)=>{TEC.T.value=t;TEC.U.forEach(f=>f(t,dt));
 PART.forEach(({P,sd,k})=>{const a=P.geometry.attributes.position.array;sd.forEach((s,i)=>{const y=k==='coberto'?(s[1]*.4+t*s[4]*.25)%3.2+.5:s[1]+Math.sin(t*s[4]+s[3])*.35;
   a[i*3]=s[0]+Math.sin(t*.13*s[4]+s[3])*1.2+(k==='coberto'?0:t*.08);a[i*3+1]=y;a[i*3+2]=s[2]+Math.cos(t*.11*s[4]+s[3]*2)*.9});P.geometry.attributes.position.needsUpdate=true});
 FEIXE.forEach(({f,i})=>{f.scale.x=1+Math.sin(t*.35+i*1.7)*.08})};
if(typeof VIDA!=='undefined')VIDA.U.push(fr);

/* ===== 16. Motion blur da câmera (reprojeção pela profundidade; personagens ficam nítidos) e os ajustes de pós 8, 9, 13, 15, 17, 18 ===== */
const mMB=new T.ShaderMaterial({uniforms:{t:{value:null},tD:{value:null},inv:{value:VPinv},prev:{value:VPprev},k:{value:0}},depthTest:false,depthWrite:false,
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`precision highp float;varying vec2 vU;uniform sampler2D t,tD;uniform mat4 inv,prev;uniform float k;
 void main(){vec4 c=texture2D(t,vU);if(c.a<.5||k<=0.){gl_FragColor=c;return;}
  float d=texture2D(tD,vU).x;vec4 w=inv*vec4(vU*2.-1.,d*2.-1.,1.);w/=w.w;vec4 p=prev*w;vec2 pv=p.xy/p.w*.5+.5;vec2 vel=(vU-pv)*k;float L=length(vel);if(L>.05)vel*=.05/L;
  vec3 a=c.rgb;float n=1.;for(int i=0;i<10;i++){vec2 q=vU+vel*(float(i)/9.-.5);vec4 s=texture2D(t,q);float ww=step(.5,s.a);a+=s.rgb*ww;n+=ww;}
  gl_FragColor=vec4(a/n,c.a);}`});
const QMB=new T.Mesh(new T.PlaneGeometry(2,2),mMB),SMB=new T.Scene(),CMB=new T.OrthographicCamera(-1,1,1,-1,0,1);SMB.add(QMB);QMB.frustumCulled=false;let RTMB=null;
RLC.preFx=RT=>{if(!tec(16))return null;cam.updateMatrixWorld();VPcur.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
 const novo=camAnt!==CAMS;if(novo){camAnt=CAMS;VPprev.copy(VPcur)}VPinv.copy(VPcur).invert();
 const W=RT.s.width,H=RT.s.height;if(!RTMB||RTMB.width!==W||RTMB.height!==H){RTMB&&RTMB.dispose();RTMB=new T.WebGLRenderTarget(W,H,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat})}
 mMB.uniforms.t.value=RT.s.texture;mMB.uniforms.tD.value=RT.s.depthTexture;mMB.uniforms.k.value=novo?0:.55;R.setRenderTarget(RTMB);R.render(SMB,CMB);VPprev.copy(VPcur);return RTMB.texture};
const _rrT=realceRender;realceRender=function(){const P=RLC.p,sv={};const set=(k,v)=>{sv[k]=P[k];P[k]=v};
 if(!tec(8))set('aoK',0);if(!tec(15)){set('dofF',0);set('dofB',0)}if(!tec(17))set('bloom',0);if(!tec(13))set('sol',false);
 if(!tec(18)){set('sat',1);set('vib',0);set('cont',1);set('frio',[0,0,0]);set('quente',[0,0,0]);set('gama',1);set('clar',0)}
 if(!tec(9)&&typeof ESP!=='undefined'){ESP.mats.forEach(({o})=>{if(o.sh)o.sh.uniforms.kEsp.value=0});const on=ESP.on;ESP.on=false;_rrT();ESP.on=on}else _rrT();
 Object.assign(P,sv)};

/* ========================= otimizações (19–25): mesma imagem, menos trabalho ========================= */
/* 19. Frustum culling: todo objeto do cenário com esfera de contorno certa (o que ondula ganha folga) é pulado quando está fora da câmera */
_tE.forEach(([k,E])=>E.gp.traverse(o=>{if(!o.isMesh&&!o.isPoints)return;if(o.isPoints&&PART.some(p=>p.P===o))return;o.frustumCulled=tec(19);
 if(tec(19)&&o.geometry&&!o.isInstancedMesh){if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();if(o.material&&o.material.userData&&/1[01]|11/.test(o.material.userData._tec||'')&&!o.geometry.userData._bs){o.geometry.boundingSphere.radius+=.3;o.geometry.userData._bs=1}}}));

/* 22. Luz pré-calculada: os lampiões viram um mapa de luz no chão e nas paredes (calculado uma vez); as luzes reais saem */
if(tec(22)&&LAMP.length){const n=256,ext=64,o0=new T.Vector2(-32,-26),acc=new Float32Array(n*n*3);
 const byK={};LAMP.filter(l=>l.on).forEach(l=>(byK[l.k]=byK[l.k]||[]).push(l));
 Object.entries(byK).forEach(([k,ls])=>{const d=new Uint8Array(n*n*4);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const wx=o0.x+x/n*ext,wz=o0.y+y/n*ext;let s=0;
   ls.forEach(l=>{const dx=wx-l.p.x,dz=wz-l.p.z,r2=dx*dx+dz*dz+l.p.y*l.p.y;s+=l.L.intensity*l.p.y/Math.pow(r2,1.5)*Math.max(0,1-Math.sqrt(r2)/9)*9});
   const i=(y*n+x)*4,v=Math.min(1,s*.5);d[i]=255*v;d[i+1]=255*v*.74;d[i+2]=255*v*.42;d[i+3]=255}
  const t=new T.DataTexture(d,n,n,T.RGBAFormat);t.magFilter=t.minFilter=T.LinearFilter;t.needsUpdate=true;byK[k].tex=t;ls.forEach(l=>{l.L.visible=false;l.L.intensity=0})});
 const _se2=setEnv;setEnv=function(k,lz){_se2(k,lz);const b=byK[k];UL.uLM.value=b?b.tex:null;UL.uLMk.value=b?(k==='coberto'?1.6:1.1):0};UL.uLMo.value.copy(o0);UL.uLMs.value=ext;
 ENV_ALVO.forEach(m=>injeta(m,'22',sh=>{base(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 if(uLMk>0.){vec3 lm=texture2D(uLM,(vWP.xz-uLMo)/uLMs).rgb;float hy=clamp(1.-vWP.y/4.6,0.,1.);totalEmissiveRadiance+=diffuseColor.rgb*lm*uLMk*(.35+.65*hy)*(.55+.45*max(vWN.y,0.));}`)}));TEC.info[22]=LAMP.length}
/* 20. Agrupamento de draw calls: peças paradas com o mesmo material viram uma malha só (por ambiente).
   Peças que o roteiro mexe (guardadas em CT) ficam fora; se alguma peça agrupada se mexer ou aparecer, o grupo se desfaz sozinho. */
const LOTE=[];
if(tec(20)){const ref=new Set();const vis=new Set(),scan=(v,d)=>{if(!v||typeof v!=='object'||vis.has(v)||d>5)return;vis.add(v);if(v.isObject3D){v.traverse(o=>ref.add(o));let p=v.parent;while(p){ref.add(p);p=p.parent}return}if(v.isMaterial||v.isTexture||ArrayBuffer.isView(v))return;Object.values(v).forEach(x=>scan(x,d+1))};
 scan(CT,0);
 _tE.forEach(([k,E])=>{E.gp.updateMatrixWorld(true);const inv=new T.Matrix4().copy(E.gp.matrixWorld).invert();const grp=new Map();
  E.gp.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||ref.has(o)||!o.visible||o.material.transparent||Array.isArray(o.material)||o.material.userData._tecNo)return;let p=o.parent,vv=true;while(p&&p!==E.gp){if(!p.visible||ref.has(p))vv=false;p=p.parent}if(!vv)return;
   const g=o.geometry;if(!g.attributes.position||g.morphAttributes.position)return;const sig=Object.keys(g.attributes).sort().join(',');const key=o.material.uuid+'|'+sig+'|'+o.castShadow+o.receiveShadow;if(!grp.has(key))grp.set(key,[]);grp.get(key).push(o)});
  grp.forEach(L=>{if(L.length<3)return;const names=Object.keys(L[0].geometry.attributes);const arr={};names.forEach(n=>arr[n]=[]);const nm=new T.Matrix3(),mw=new T.Matrix4(),v=new T.Vector3();
   L.forEach(o=>{const g=o.geometry.index?o.geometry.toNonIndexed():o.geometry;mw.multiplyMatrices(inv,o.matrixWorld);nm.getNormalMatrix(mw);
    names.forEach(n=>{const a=g.attributes[n],out=arr[n];for(let i=0;i<a.count;i++){if(n==='position'){v.fromBufferAttribute(a,i).applyMatrix4(mw);out.push(v.x,v.y,v.z)}else if(n==='normal'){v.fromBufferAttribute(a,i).applyMatrix3(nm).normalize();out.push(v.x,v.y,v.z)}else{for(let c=0;c<a.itemSize;c++)out.push(a.array[i*a.itemSize+c])}}})});
   const G=new T.BufferGeometry();names.forEach(n=>G.setAttribute(n,new T.Float32BufferAttribute(arr[n],L[0].geometry.attributes[n].itemSize)));G.computeBoundingSphere();
   const M=new T.Mesh(G,L[0].material);M.castShadow=L[0].castShadow;M.receiveShadow=L[0].receiveShadow;M.frustumCulled=tec(19);E.gp.add(M);
   const est=L.map(o=>({o,p:o.position.clone(),r:o.rotation.clone(),s:o.scale.clone()}));L.forEach(o=>o.visible=false);LOTE.push({M,est,on:true})})});
 TEC.U.push(()=>{LOTE.forEach(b=>{if(!b.on)return;if(b.est.some(e=>e.o.visible||!e.o.position.equals(e.p)||!e.o.rotation.equals(e.r)||!e.o.scale.equals(e.s))){b.on=false;b.M.visible=false;b.M.parent&&b.M.parent.remove(b.M);b.est.forEach(e=>e.o.visible=true)}})})}
TEC.info[20]=LOTE.reduce((s,b)=>s+b.est.length,0)+' peças em '+LOTE.length+' malhas';
/* 21. LOD: cilindros, esferas e cones que ficaram fora do agrupamento trocam para versões com menos lados quando estão longe da câmera */
const LODS=[];
if(tec(21)){const cache=new Map(),tmp=new T.Box3();
 const mk=(g,f)=>{const p=g.parameters,t=g.type;if(t==='CylinderGeometry')return new T.CylinderGeometry(p.radiusTop,p.radiusBottom,p.height,Math.max(5,Math.round(p.radialSegments*f)),1,p.openEnded,p.thetaStart,p.thetaLength);
  if(t==='SphereGeometry')return new T.SphereGeometry(p.radius,Math.max(6,Math.round(p.widthSegments*f)),Math.max(4,Math.round(p.heightSegments*f)),p.phiStart,p.phiLength,p.thetaStart,p.thetaLength);
  if(t==='ConeGeometry')return new T.ConeGeometry(p.radius,p.height,Math.max(5,Math.round(p.radialSegments*f)),1,p.openEnded,p.thetaStart,p.thetaLength);return null};
 cenM.forEach(o=>{const g=o.geometry;if(o.isInstancedMesh||!o.visible||!g.parameters||!/Cylinder|Sphere|Cone/.test(g.type))return;const seg=g.parameters.radialSegments||g.parameters.widthSegments||0;if(seg<12)return;
  if(!cache.has(g.uuid)){const a=mk(g,.5),b=mk(g,.25);g.computeBoundingBox();a.computeBoundingBox();const ok=a&&a.boundingBox.min.distanceTo(g.boundingBox.min)<.05&&a.boundingBox.max.distanceTo(g.boundingBox.max)<.05;cache.set(g.uuid,ok?[g,a,b]:null)}
  const L=cache.get(g.uuid);if(L){const r=(g.boundingSphere||(g.computeBoundingSphere(),g.boundingSphere)).radius;LODS.push({o,L,r,i:0})}});
 const wp=new T.Vector3();TEC.U.push(()=>{LODS.forEach(l=>{if(l.o.geometry!==l.L[l.i])return;/* alguém trocou a geometria: sai do LOD */l.o.getWorldPosition(wp);const sc=l.o.scale.x||1,px=l.r*sc/Math.max(.1,wp.distanceTo(cam.position));const i=px>.06?0:px>.02?1:2;if(i!==l.i){l.i=i;l.o.geometry=l.L[i]}})})}
TEC.info[21]=LODS.length;
/* 24. Quantização: normais em 8 bits e UVs em 16 bits nas malhas paradas do cenário (menos memória de vídeo, mesma imagem) */
TEC.info[24]=0;
if(tec(24)){const feito=new Set();let antes=0,depois=0;
 _tE.forEach(([k,E])=>E.gp.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;const g=o.geometry;if(feito.has(g.uuid))return;feito.add(g.uuid);
  const nA=g.attributes.normal;if(nA&&nA.array instanceof Float32Array&&!LODS.some(l=>l.L.includes(g))){antes+=nA.array.byteLength;const q=new Int8Array(nA.count*3);for(let i=0;i<nA.count*3;i++)q[i]=Math.round(Math.max(-1,Math.min(1,nA.array[i]))*127);
   g.setAttribute('normal',new T.BufferAttribute(q,3,true));depois+=q.byteLength}
  const uA=g.attributes.uv;if(uA&&uA.array instanceof Float32Array){let ok=true;for(let i=0;i<uA.array.length;i++){const u=uA.array[i];if(u<0||u>1){ok=false;break}}
   if(ok){antes+=uA.array.byteLength;const q=new Uint16Array(uA.array.length);for(let i=0;i<q.length;i++)q[i]=Math.round(uA.array[i]*65535);g.setAttribute('uv',new T.BufferAttribute(q,2,true));depois+=q.byteLength}}}));
 TEC.info[24]=Math.round((antes-depois)/1024)+' KB a menos'}
/* 23. Reaproveitamento de objetos: os passes de pós reusam vetores e alvos (nenhum objeto novo por quadro) */
RLC.pool=tec(23);
/* medição das otimizações (ferramentas/medir_tecnicas.js) */
window.__tec=()=>{const rt=new T.WebGLRenderTarget(540,960);R.info.autoReset=false;R.info.reset();R.setRenderTarget(rt);R.render(S,cam);R.setRenderTarget(null);const c=R.info.render.calls,tr=R.info.render.triangles;R.info.autoReset=true;
 let geo=0;const vis=new Set();S.traverse(o=>{if(o.geometry&&!vis.has(o.geometry)){vis.add(o.geometry);Object.values(o.geometry.attributes).forEach(a=>geo+=a.array.byteLength);if(o.geometry.index)geo+=o.geometry.index.array.byteLength}});
 const t0=performance.now();rt.dispose();return{calls:c,tri:tr,geoKB:Math.round(geo/1024),progs:R.info.programs.length,info:TEC.info}};
window.__tecRender=n=>{const a=Date.now?0:0;for(let i=0;i<n;i++)realceRender()};
/* 25. Tree shaking: feito no montar.py (texturas e partes do three.js que a cena não usa ficam fora do arquivo) */
}
