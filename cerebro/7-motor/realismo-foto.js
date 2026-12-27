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
