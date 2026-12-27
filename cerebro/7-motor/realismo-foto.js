/* ================= REALISMO DE FOTO NO FUNDO (07-paleta seção H) =================
   Fundo com cara de vida real; personagens continuam 2D chapados (nunca recebem textura de foto).
   - texReal(nome, repX, repY, opções): material PBR com textura fotografada CC0 (cor + normal + rugosidade),
     embutida por ferramentas/embutir_texturas.py em src/texturas-reais.js (TXR_DADOS).
   - espelho(): reflexo planar de verdade (o chão molhado espelha céu, personagens, luzes), renderizado
     a cada quadro com uma câmera espelhada, antes do realce.js.
   - molhar(material, {y, k, lim, esc}): chão molhado: poças espelhadas (máscara de ruído no mundo),
     lama úmida com brilho fraco no resto, rugosidade baixa na água, normal lisa na poça.
   - trocar(grupo, regra): troca materiais de um cenário pronto (regra devolve o material novo ou nada).
   Ordem: depois de realce.js e fundo-realista.js; chame no fim do arquivo da cena. */
const ESP={rt:null,cam:new T.PerspectiveCamera(),mat:new T.Matrix4(),y:0,niveis:[],meshes:[],mats:[],esc:.5,on:false};
function texReal(nome,rx,ry,o){o=o||{};const D=TXR_DADOS[nome];if(!D)throw new Error('textura real não embutida: '+nome);
 const ld=(k,srgb)=>{const t=new T.TextureLoader().load(D[k]);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx||1,ry||rx||1);t.anisotropy=8;if(srgb)t.encoding=T.sRGBEncoding;return t};
 const m=new T.MeshStandardMaterial({map:ld('diff',true),normalMap:ld('nor'),roughnessMap:ld('rough'),roughness:o.rug??1,metalness:0,color:o.cor||'#ffffff',
  normalScale:new T.Vector2(o.relevo??1,o.relevo??1),envMapIntensity:o.reflexo??.5});
 return m}
/* máscara de poças (branco = água), repete no mundo */
const POCA=(()=>{const t=cvs(512,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);let s=11;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
 for(let i=0;i<70;i++){const x=r()*w,y=r()*h,R=14+r()*70;for(const dx of [-w,0,w])for(const dy of [-h,0,h]){const gr=g.createRadialGradient(x+dx,y+dy,0,x+dx,y+dy,R);gr.addColorStop(0,'rgba(255,255,255,.9)');gr.addColorStop(.6,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.ellipse(x+dx,y+dy,R*1.6,R*.8,r()*3,0,7);g.fill()}}});
 t.wrapS=t.wrapT=T.RepeatWrapping;return t})();
function espelho(o){o=o||{};ESP.esc=o.esc||.5;ESP.niveis=o.niveis||[{y:0}];ESP.rt=new T.WebGLRenderTarget(4,4,{minFilter:T.LinearFilter,magFilter:T.LinearFilter});ESP.on=true;
 const _rr=realceRender;realceRender=function(){espelhoRender();_rr()}}
function molhar(m,o){o=Object.assign({y:0,k:.75,lim:.42,esc:.09,umido:.2,escurece:.55},o||{});ESP.mats.push({m,o});
 m.onBeforeCompile=sh=>{o.sh=sh;Object.assign(sh.uniforms,{tEsp:{value:ESP.rt.texture},mEsp:{value:ESP.mat},kEsp:{value:o.k},tPoca:{value:POCA},ePoca:{value:o.esc},lim:{value:o.lim},umido:{value:o.umido},escu:{value:o.escurece}});
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform mat4 mEsp;varying vec4 vEsp;varying vec3 vWp;')
   .replace('#include <begin_vertex>','#include <begin_vertex>\n{vec4 wq=modelMatrix*vec4(transformed,1.);vEsp=mEsp*wq;vWp=wq.xyz;}');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D tEsp,tPoca;uniform float kEsp,ePoca,lim,umido,escu;varying vec4 vEsp;varying vec3 vWp;float wetE;')
   .replace('#include <map_fragment>','#include <map_fragment>\n wetE=smoothstep(lim,lim+.1,texture2D(tPoca,vWp.xz*ePoca).r);diffuseColor.rgb*=mix(1.,escu,max(wetE,umido*.6));')
   .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\n roughnessFactor=mix(roughnessFactor*(1.-umido*.5),.04,wetE);')
   .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n normal=normalize(mix(normal,geometryNormal,wetE*.9));')
   .replace('#include <dithering_fragment>',`#include <dithering_fragment>
 {vec2 uv=vEsp.xy/vEsp.w+normal.xy*.025*(1.-wetE*.8);vec2 b=vec2(.0035,.0045)*(1.-wetE*.7);
  vec3 rc=texture2D(tEsp,uv).rgb*.36+(texture2D(tEsp,uv+vec2(b.x,0.)).rgb+texture2D(tEsp,uv-vec2(b.x,0.)).rgb+texture2D(tEsp,uv+vec2(0.,b.y)).rgb+texture2D(tEsp,uv-vec2(0.,b.y)).rgb)*.16;
  float ndv=clamp(dot(normalize(vViewPosition),normal),0.,1.),fr=.12+.88*pow(1.-ndv,3.);
  gl_FragColor.rgb=mix(gl_FragColor.rgb,rc,clamp(kEsp*fr*mix(umido,1.,wetE),0.,1.));}`)};
 m.needsUpdate=true;return m}
/* escolhe o nível do chão que a câmera está olhando (ou cam.esp no plano) */
function espNivel(){const C=typeof CAMS!=='undefined'&&CAMS;if(C&&C.esp!=null)return C.esp;const d=new T.Vector3(0,0,-1).applyQuaternion(cam.quaternion);let best=null,bd=1e9;
 ESP.niveis.forEach(n=>{if(cam.position.y<=n.y)return;if(d.y>=-1e-3)return;const t=(n.y-cam.position.y)/d.y,x=cam.position.x+d.x*t,z=cam.position.z+d.z*t;
  const ok=(n.x?x>=n.x[0]&&x<=n.x[1]:1)&&(n.z?z>=Math.min(...n.z)&&z<=Math.max(...n.z):1);if(ok&&t<bd){bd=t;best=n}});
 if(!best){ESP.niveis.forEach(n=>{const dy=cam.position.y-n.y;if(dy>0&&dy<bd){bd=dy;best=n}})}return best?best.y:(ESP.niveis[0]||{y:0}).y}
function espelhoRender(){if(!ESP.on)return;const sz=R.getDrawingBufferSize(new T.Vector2()),w=Math.max(4,Math.round(sz.x*ESP.esc)),h=Math.max(4,Math.round(sz.y*ESP.esc));
 if(ESP.rt.width!==w||ESP.rt.height!==h)ESP.rt.setSize(w,h);
 const y=espNivel();ESP.y=y;let algum=false;ESP.mats.forEach(({m,o})=>{const on=Math.abs(o.y-y)<.05;if(o.sh)o.sh.uniforms.kEsp.value=on?o.k:0;m.userData._esp=on;algum=algum||on});
 if(!algum)return;
 cam.updateMatrixWorld();const c=ESP.cam;c.fov=cam.fov;c.aspect=cam.aspect;c.near=cam.near;c.far=cam.far;
 const fw=new T.Vector3(0,0,-1).applyQuaternion(cam.quaternion),up=new T.Vector3(0,1,0).applyQuaternion(cam.quaternion);
 c.position.copy(cam.position);c.position.y=2*y-c.position.y;const lk=cam.position.clone().add(fw);lk.y=2*y-lk.y;up.y=-up.y;c.up.copy(up);c.lookAt(lk);c.updateMatrixWorld();c.projectionMatrix.copy(cam.projectionMatrix);c.projectionMatrixInverse&&c.projectionMatrixInverse.copy(cam.projectionMatrixInverse);
 ESP.mat.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
 /* o chão do nível não entra no próprio reflexo; personagens viram para a câmera espelhada */
 const esc=[];S.traverse(o=>{if(o.isMesh&&o.material&&o.material.userData&&o.material.userData._esp&&o.visible){esc.push(o);o.visible=false}});
 const rots=[];CAST.forEach(k=>{if(k.vis){const m=k.mesh;rots.push([m,m.rotation.y]);m.rotation.y=Math.atan2(c.position.x-m.position.x,c.position.z-m.position.z)}});
 const old=R.getRenderTarget(),cp=R.clippingPlanes;R.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),-y+.002)];R.setRenderTarget(ESP.rt);R.clear();R.render(S,c);R.setRenderTarget(old);R.clippingPlanes=cp||[];
 esc.forEach(o=>o.visible=true);rots.forEach(([m,r])=>m.rotation.y=r)}
function trocar(gp,regra){const L=[];gp.traverse(o=>{if(o.isMesh&&o.material)L.push(o)});L.forEach(o=>{const n=regra(o);if(n){o.material=n;o.receiveShadow=true}})}
/* ---------- luz de cinema (07-paleta H): contraste, sombras nítidas e suaves, luz de preenchimento fria,
   oclusão de ambiente, chão da frente escuro, foco raso, névoa baixa e poeira no ar ----------
   luzCinema({envs:['terraD'], ao:.6, aoR:.6, piso:.3, desfoque:.55, contraste:1.18, sombra:{tam:12, res:4096, raio:3},
              preench:'#6f86c8', nevoa:{y:1.6, cor:'#c8d0e0', op:.35}, poeira:true}) */
function luzCinema(o){o=Object.assign({ao:.6,aoR:.6,piso:.3,desfoque:.55,contraste:1.18,sombra:{},preench:'#6f86c8',poeira:true},o||{});
 R.shadowMap.type=T.PCFShadowMap;
 Object.keys(RLC_LUZ).forEach(k=>Object.assign(RLC_LUZ[k],{aoK:o.ao,aoR:o.aoR,piso:o.piso,dofB:o.desfoque,cont:Math.max(RLC_LUZ[k].cont,o.contraste),vinh:Math.max(RLC_LUZ[k].vinh,.42)}));
 const pt=cvs(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
 (o.envs||Object.keys(ENVS)).forEach(k=>{const E=ENVS[k];if(!E)return;if(E.realce){delete E.realce.dofB}
  const noite=E.ceu==='noite',L=E.sol,S2=o.sombra||{};
  if(L&&L.shadow){const tam=S2.tam||12;L.shadow.mapSize.set(S2.res||4096,S2.res||4096);const c=L.shadow.camera;c.left=c.bottom=-tam;c.right=c.top=tam;c.updateProjectionMatrix();
   L.shadow.radius=S2.raio||3;L.shadow.bias=-.0004;L.shadow.normalBias=.03;if(L.shadow.map){L.shadow.map.dispose();L.shadow.map=null}L.intensity*=noite?1.1:1.2}
  if(E.hemi)E.hemi.intensity*=noite?.8:.7;
  /* luz de preenchimento fria, do lado oposto ao sol: as sombras ficam azuladas, não pretas */
  if(L&&o.preench){const f=new T.DirectionalLight(o.preench,noite?.18:.28);const d=L.position.clone().sub(L.target.position);f.position.copy(L.target.position).add(v3(-d.x,Math.abs(d.y)*.6,-d.z));f.target=L.target;E.gp.add(f)}
  /* névoa baixa no horizonte: faixas macias que flutuam (ambiente) */
  if(o.nevoa){const N=o.nevoa,m=new T.MeshBasicMaterial({map:pt,color:noite?(N.corNoite||'#5a6488'):(N.cor||'#d6dce8'),transparent:true,opacity:N.op??.3,depthWrite:false,fog:true});
   E._nev=[];for(let i=0;i<14;i++){const p=new T.Mesh(new T.PlaneGeometry(18,2.2),m);p.position.set((i%7-3)*7+(i>6?3:0),(N.y||0)+.6+(i>6?.5:0),(N.z||-12)-(i>6?8:0)-Math.random()*4);E.gp.add(p);E._nev.push(p)}}
  /* poeira no ar: pontinhos que pegam a luz perto da câmera */
  if(o.poeira){const n=500,g=new T.BufferGeometry(),P=new Float32Array(n*3);for(let i=0;i<n;i++){P[i*3]=(Math.random()-.5)*14;P[i*3+1]=Math.random()*5;P[i*3+2]=(Math.random()-.5)*14}
   g.setAttribute('position',new T.BufferAttribute(P,3));const m=new T.PointsMaterial({map:pt,color:noite?'#ffd9a0':'#fff4dc',size:.035,transparent:true,opacity:noite?.55:.45,depthWrite:false,blending:T.AdditiveBlending});
   E._po=new T.Points(g,m);E.gp.add(E._po)}
  const u0=E.upd;E.upd=(t,dt)=>{u0&&u0(t,dt);if(E._nev)E._nev.forEach((p,i)=>{p.position.x+=Math.sin(t*.2+i)*.004;p.quaternion.copy(cam.quaternion)});
   if(E._po){E._po.position.set(Math.round(cam.position.x/14)*14*0+cam.position.x*.0,0,0);const a=E._po.geometry.attributes.position;for(let i=0;i<a.count;i++){a.setY(i,(a.getY(i)+.002+Math.sin(t+i)*.001+5)%5)}a.needsUpdate=true;E._po.position.set(cam.position.x,cam.position.y-2.5,cam.position.z)}}})}
