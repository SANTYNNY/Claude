/* ================= REALCE DE IMAGEM NA GPU (referências 06–10, 07-paleta F) =================
   O quadro é renderizado num alvo com profundidade e passa por:
   - brilho (bloom) em 2 tamanhos;
   - raios e reflexo de lente do sol;
   - desfoque de profundidade (o que está perto da câmera, como folhas ou garrafas, borra; o fundo borra pouco);
   - gradação de cor só no FUNDO (saturação, vibração, contraste, sombra fria / luz quente) e vinheta;
   - FXAA.
   Os personagens continuam chapados: o material deles escreve alfa 0, que funciona como máscara.
   Assim eles não brilham, não borram e recebem só uma fração da gradação.
   Também: reflexos do próprio cenário (mapa de ambiente por cenário), sol visível no céu na direção da luz e céus mais coloridos. */
const RLC_LUZ={
 dia:        {sat:1.24,vib:.35,cont:1.08,bloom:.30,lim:.84,sol:.85,frio:[-.01,.012,.05],quente:[.045,.022,-.03],vinh:.30,dofF:1.0,dofB:.25,refl:0.12},
 alvorada:   {sat:1.30,vib:.40,cont:1.08,bloom:.45,lim:.74,sol:.65,frio:[.02,-.01,.08],quente:[.08,.03,-.04],vinh:.36,dofF:1.0,dofB:.25,refl:0.1},
 noite:      {sat:1.32,vib:.45,cont:1.09,bloom:.95,lim:.52,sol:0,frio:[.0,.01,.09],quente:[.05,.0,.03],vinh:.42,dofF:1.0,dofB:.25,refl:0.15},
 interior:   {sat:1.22,vib:.35,cont:1.07,bloom:.85,lim:.60,sol:0,frio:[.0,.0,.05],quente:[.07,.035,-.02],vinh:.38,dofF:1.0,dofB:.25,refl:0.08},
 interiorDia:{sat:1.20,vib:.32,cont:1.05,bloom:.55,lim:.74,sol:.6,frio:[.0,.01,.045],quente:[.06,.03,-.02],vinh:.32,dofF:1.0,dofB:.25,refl:0.1}};
const RLC={on:true,p:RLC_LUZ.dia,foco:null,ab:1};
/* ---------- céus mais vivos (degradês das referências: azul forte, pôr do sol rosa/laranja, noite azul-roxa) ---------- */
{const ceuV=(paradas,nuvens,estrelas)=>{const t=cvs(1024,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);paradas.forEach(([o,c])=>gr.addColorStop(o,c));g.fillStyle=gr;g.fillRect(0,0,w,h);
  if(estrelas){for(let i=0;i<500;i++){const y=sr()*h*.5;g.globalAlpha=.25+sr()*.75*(1-y/h/.5);g.fillStyle='#fff';g.beginPath();g.arc(sr()*w,y,sr()*1.3+.3,0,7);g.fill()}g.globalAlpha=1}
  if(nuvens){for(let i=0;i<26;i++){const x=sr()*w,y=h*(.28+sr()*.2),r=18+sr()*40;const gg=g.createRadialGradient(x,y,0,x,y,r*2.2);gg.addColorStop(0,nuvens+'cc');gg.addColorStop(1,nuvens+'00');g.fillStyle=gg;g.beginPath();g.ellipse(x,y,r*2.6,r*.9,0,0,7);g.fill()}}});
  t.encoding=T.sRGBEncoding;return t};
 /* dia: fica o céu original com nuvens (TXM.diaCeu), que já é vivo; a gradação satura */
 LUZ.alvorada.fog='#c98290';LUZ.noite.fog='#1a1d4a';
 CEUS.alvorada=ceuV([[0,'#231f66'],[.18,'#4a2f8a'],[.3,'#a04a9c'],[.4,'#f0607a'],[.46,'#ff8a55'],[.5,'#ffb35e'],[.53,'#ffcf8a'],[1,'#b98a8a']],'#ff9fa0');
 CEUS.noite=ceuV([[0,'#070b2a'],[.3,'#121a4f'],[.44,'#2c2a72'],[.5,'#5a3f8c'],[1,'#141B3A']],null,true);}
/* ---------- personagens: alfa 0 = máscara (sem brilho, sem desfoque) ---------- */
const rlcMask=m=>{m.transparent=false;m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n gl_FragColor.a=0.0;')};m.needsUpdate=true};
CAST.forEach(c=>rlcMask(c.mesh.material));EXTRAS.forEach(x=>rlcMask(x.material));
/* ---------- passes ---------- */
const RQ={cam:new T.OrthographicCamera(-1,1,1,-1,0,1),sc:new T.Scene()};RQ.q=new T.Mesh(new T.PlaneGeometry(2,2));RQ.sc.add(RQ.q);
const VS='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sh=(fs,u)=>new T.ShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:'precision highp float;varying vec2 vU;\n'+fs,depthTest:false,depthWrite:false});
const U=v=>({value:v});
/* reduz 4x com peso: pixels de personagem pesam pouco (o desfoque do fundo não "vaza" a cabeça branca) */
const mDown=sh(`uniform sampler2D t;uniform vec2 px;uniform float lim,modo;
 void main(){vec3 s=vec3(0.);float W=0.;for(int i=0;i<4;i++)for(int j=0;j<4;j++){vec4 c=texture2D(t,vU+(vec2(float(i),float(j))-1.5)*px);
  float w=modo>.5?mix(.06,1.,step(.5,c.a)):step(.5,c.a);vec3 v=c.rgb;if(modo<.5){float m=max(v.r,max(v.g,v.b)),sa=(m-min(v.r,min(v.g,v.b)))/max(m,1e-3);v*=smoothstep(lim,1.,m)*mix(.25,1.,clamp(sa*3.,0.,1.));}s+=v*w;W+=modo>.5?w:1.;}
  gl_FragColor=vec4(s/max(W,1e-3),1.);}`,{t:U(null),px:U(new T.Vector2()),lim:U(.7),modo:U(0)});
const mBlur=sh(`uniform sampler2D t;uniform vec2 d;
 void main(){vec3 s=texture2D(t,vU).rgb*.2270;s+=(texture2D(t,vU+d*1.3846).rgb+texture2D(t,vU-d*1.3846).rgb)*.3162;s+=(texture2D(t,vU+d*3.2308).rgb+texture2D(t,vU-d*3.2308).rgb)*.0703;gl_FragColor=vec4(s,1.);}`,{t:U(null),d:U(new T.Vector2())});
const mRays=sh(`uniform sampler2D t;uniform vec2 sol;
 void main(){vec2 dd=(vU-sol)/32.;vec2 p=vU;vec3 s=vec3(0.);float w=1.;for(int i=0;i<32;i++){s+=texture2D(t,p).rgb*w;w*=.94;p-=dd;}gl_FragColor=vec4(s/18.,1.);}`,{t:U(null),sol:U(new T.Vector2(.5,.8))});
const mFim=sh(`uniform sampler2D tS,tD,tB1,tB2,tBl,tR;uniform vec2 res,sol;uniform float nr,fr,foco,ab,dofF,dofB,bloom,solK,sat,vib,cont,vinh,aoK,aoR,piso,fov,clar,gama,nitP,tomP;uniform vec3 frio,quente;
 vec3 tx(vec2 p){return texture2D(tS,p).rgb;}
 void main(){vec2 px=1./res;vec4 c0=texture2D(tS,vU);
  /* FXAA */
  vec3 L=vec3(.299,.587,.114);float lNW=dot(tx(vU+vec2(-1.,-1.)*px),L),lNE=dot(tx(vU+vec2(1.,-1.)*px),L),lSW=dot(tx(vU+vec2(-1.,1.)*px),L),lSE=dot(tx(vU+vec2(1.,1.)*px),L),lM=dot(c0.rgb,L);
  float lMin=min(lM,min(min(lNW,lNE),min(lSW,lSE))),lMax=max(lM,max(max(lNW,lNE),max(lSW,lSE)));
  vec2 dir=vec2(-((lNW+lNE)-(lSW+lSE)),((lNW+lSW)-(lNE+lSE)));float red=max((lNW+lNE+lSW+lSE)*.03125,1./128.);
  dir=clamp(dir/(min(abs(dir.x),abs(dir.y))+red),-8.,8.)*px;
  vec3 A=.5*(tx(vU+dir*(-1./6.))+tx(vU+dir*(1./6.)));vec3 B=A*.5+.25*(tx(vU-dir*.5)+tx(vU+dir*.5));float lB=dot(B,L);
  vec3 col=(lB<lMin||lB>lMax)?A:B;
  float fundo=step(.5,c0.a);
  /* personagens com definição: sem FXAA por dentro e com nitidez (unsharp de 4 vizinhos) */
  if(fundo<.5){vec3 nb=(tx(vU+vec2(px.x,0.))+tx(vU-vec2(px.x,0.))+tx(vU+vec2(0.,px.y))+tx(vU-vec2(0.,px.y)))*.25;col=clamp(c0.rgb+(c0.rgb-nb)*nitP,0.,1.);}
  /* desfoque de profundidade */
  float d=texture2D(tD,vU).x;float z=(nr*fr)/((fr-nr)*d-fr);z=-z;
  float coc=z<foco?clamp((foco-z)/max(z,.05)*ab*dofF*.9,0.,1.):clamp((z-foco)/z*ab*dofB*1.2,0.,dofB);
  vec3 blr=texture2D(tBl,vU).rgb;
  /* clareza: realça o relevo das texturas do cenário (contraste local), menos onde já está desfocado */
  col+=(dot(col,L)-dot(blr,L))*clar*fundo*(1.-smoothstep(0.,.6,coc));
  col=mix(col,blr,smoothstep(0.,1.,coc)*fundo);
  /* oclusão de ambiente pela profundidade (cantos, pés dos personagens, base das paredes ficam mais escuros) */
  if(aoK>0.&&fundo>.5&&z<60.){float ao=0.;float rr=clamp(aoR/(max(z,.3)*fov),.002,.06);
   for(int i=0;i<12;i++){float a=float(i)*2.3998,k=(.35+.65*fract(float(i)*.618))*rr;vec2 o=vec2(cos(a),sin(a))*k*vec2(res.y/res.x,1.);
    float dd=texture2D(tD,vU+o).x;float zz=-(nr*fr)/((fr-nr)*dd-fr);float df=z-zz;ao+=smoothstep(.03+z*.004,.25+z*.01,df)*(1.-smoothstep(aoR*1.5,aoR*4.,df));}
   col*=1.-aoK*ao/12.*(1.-smoothstep(25.,60.,z));}
  /* chão da frente mais escuro (as referências escurecem a base do quadro) */
  col*=1.-piso*fundo*smoothstep(.42,0.,vU.y);
  /* brilho e sol (tela) */
  vec3 b=(texture2D(tB1,vU).rgb*.7+texture2D(tB2,vU).rgb*1.1)*bloom+texture2D(tR,vU).rgb*solK;
  vec2 q=vU-sol;q.x*=res.x/res.y;float halo=exp(-dot(q,q)*60.)*.45*solK;b+=vec3(1.,.85,.6)*halo;
  for(int i=1;i<4;i++){vec2 g=sol+(vec2(.5)-sol)*(float(i)*.55);vec2 gq=vU-g;gq.x*=res.x/res.y;float r=.02+.025*float(i);b+=vec3(.55,.75,1.)*.05*solK*smoothstep(r,r*.6,length(gq));}
  col=1.-(1.-col)*(1.-clamp(b,0.,1.));
  /* gradação: forte no fundo, leve nos personagens */
  float l=dot(col,L);vec3 g=mix(vec3(l),col,sat);float sN=max(g.r,max(g.g,g.b))-min(g.r,min(g.g,g.b));g=mix(vec3(l),g,1.+vib*(1.-sN));
  g=(g-.5)*cont+.5;g+=frio*(1.-l)*(1.-l)+quente*l*l;g=pow(max(g,0.),vec3(1./gama));col=mix(col,g,mix(tomP,1.,fundo));
  /* vinheta */
  vec2 v=vU-.5;col*=1.-vinh*smoothstep(.32,.95,length(v*vec2(1.25,1.))*1.4);
  gl_FragColor=vec4(clamp(col,0.,1.),1.);}`,
 {tS:U(null),tD:U(null),tB1:U(null),tB2:U(null),tBl:U(null),tR:U(null),res:U(new T.Vector2()),sol:U(new T.Vector2(.5,1.4)),nr:U(.05),fr:U(700),foco:U(5),ab:U(1),dofF:U(1),dofB:U(.5),bloom:U(.5),solK:U(0),sat:U(1.2),vib:U(.3),cont:U(1.05),vinh:U(.3),aoK:U(0),aoR:U(.5),piso:U(0),fov:U(1),clar:U(.3),gama:U(1.),nitP:U(.45),tomP:U(.4),frio:U(new T.Vector3()),quente:U(new T.Vector3())});
const mPreto=sh('void main(){gl_FragColor=vec4(0.,0.,0.,1.);}',{});
let RT=null;
function rlcRT(W,H){const o={minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat,stencilBuffer:false};
 const s=new T.WebGLRenderTarget(W,H,o);s.texture.encoding=T.sRGBEncoding;s.depthTexture=new T.DepthTexture(W,H);s.depthTexture.type=T.UnsignedIntType;
 const q=(f)=>new T.WebGLRenderTarget(Math.max(2,Math.round(W/f)),Math.max(2,Math.round(H/f)),Object.assign({depthBuffer:false},o));
 return{W,H,s,bl:q(4),bl2:q(4),b1:q(4),b2:q(4),c1:q(8),c2:q(8),r:q(4)}}
function pass(m,u,dst){if(RLC.pool){for(const k in u){const x=m.uniforms[k];if(x)x.value=u[k];else m.uniforms[k]={value:u[k]}}}else Object.assign(m.uniforms,Object.fromEntries(Object.entries(u).map(([k,v])=>[k,{value:v}])));RQ.q.material=m;R.setRenderTarget(dst);R.render(RQ.sc,RQ.cam)}
const _bv=[new T.Vector2(),new T.Vector2()];function blur2(a,b){const w=a.width,h=a.height;pass(mBlur,{t:a.texture,d:RLC.pool?_bv[0].set(1/w,0):new T.Vector2(1/w,0)},b);pass(mBlur,{t:b.texture,d:RLC.pool?_bv[1].set(0,1/h):new T.Vector2(0,1/h)},a)}
const _sv=v3();
function rlcSol(){const E=ENVS[envKey],P=RLC.p;if(!P.sol)return[null,0];const s=E&&(E.sun||E._solAuto);if(!s||!s.visible)return[null,0];
 s.getWorldPosition(_sv);_sv.project(cam);if(_sv.z>1)return[null,0];const x=_sv.x*.5+.5,y=_sv.y*.5+.5;const fora=Math.max(0,Math.max(Math.abs(x-.5),Math.abs(y-.5))-.5);
 return[RLC.pool?(RLC._sv||(RLC._sv=new T.Vector2())).set(x,y):new T.Vector2(x,y),P.sol*Math.max(0,1-fora*2.2)]}
function realceRender(){if(!RLC.on){R.setRenderTarget(null);R.render(S,cam);posFx();return}
 const W=R.domElement.width,H=R.domElement.height;if(!W)return;if(!RT||RT.W!==W||RT.H!==H)RT=rlcRT(W,H);const P=RLC.p;
 R.setRenderTarget(RT.s);R.render(S,cam);
 /* preFx: passe opcional sobre a cena (motion blur do cenário, cenario-tecnicas.js 16); pool: vetores reaproveitados (23) */
 const tS0=(RLC.preFx&&RLC.preFx(RT))||RT.s.texture,V2=(i,x,y)=>RLC.pool?(RLC._v[i]||(RLC._v[i]=new T.Vector2())).set(x,y):new T.Vector2(x,y);RLC._v=RLC._v||[];
 pass(mDown,{t:tS0,px:V2(0,1/W,1/H),modo:1},RT.bl);blur2(RT.bl,RT.bl2);blur2(RT.bl,RT.bl2);
 pass(mDown,{t:tS0,px:V2(1,1/W,1/H),modo:0,lim:P.lim},RT.b1);blur2(RT.b1,RT.b2);
 pass(mDown,{t:RT.b1.texture,px:V2(2,1/RT.b1.width,1/RT.b1.height),modo:1},RT.c1);blur2(RT.c1,RT.c2);blur2(RT.c1,RT.c2);
 const [sp,sk]=rlcSol();if(sk>0)pass(mRays,{t:RT.b1.texture,sol:sp},RT.r);else pass(mPreto,{},RT.r);
 const foco=RLC.foco||cam.position.distanceTo(camLook);
 pass(mFim,{tS:tS0,tD:RT.s.depthTexture,tB1:RT.b1.texture,tB2:RT.c1.texture,tBl:RT.bl.texture,tR:RT.r.texture,res:V2(3,W,H),sol:sp||V2(4,.5,2),
  nr:cam.near,fr:cam.far,foco,ab:RLC.ab,dofF:P.dofF,dofB:P.dofB,bloom:P.bloom,solK:sk,sat:P.sat,vib:P.vib,cont:P.cont,vinh:P.vinh,aoK:P.aoK||0,aoR:P.aoR||.5,piso:P.piso||0,fov:2*Math.tan(cam.fov*Math.PI/360),clar:P.clar??.3,gama:P.gama??1.06,nitP:P.nitP??.45,tomP:P.tomP??.4,frio:new T.Vector3(...P.frio),quente:new T.Vector3(...P.quente)},null);
 rlcGrao()}
/* granulado (o mesmo de acabamento.js, sem o brilho antigo feito na CPU) */
bloomA.style.display=bloomB.style.display='none';
function rlcGrao(){posN++;if(grao.width!==240){grao.width=240;grao.height=426}const gi=gctx.createImageData(240,426),q=gi.data;gs.v=(posN*7919)%2147483646+1;
 for(let i=0;i<q.length;i+=4){const v=gr()*255;q[i]=q[i+1]=q[i+2]=v;q[i+3]=255}gctx.putImageData(gi,0,0)}
/* ---------- sol visível no céu, na direção da luz (cenários abertos sem sol próprio) ---------- */
Object.values(ENVS).forEach(E=>{if(E.sun||!E.sol||!E.ceu)return;const s=glowSpr('#fff1c8',36,1);const d=E.sol.position.clone().sub(E.sol.target.position).normalize();
 s.position.copy(d.multiplyScalar(330));s.material.fog=false;E.gp.add(s);E._solAuto=s});
/* ---------- reflexos do próprio cenário (mapa de ambiente por cenário e clima, feito uma vez) ---------- */
const PMR=new T.PMREMGenerator(R);const ENVMAP={};
function rlcAmbiente(k,lz){const L=RLC_LUZ[lz]?lz:'dia',ck=(LUZ[L]||{}).ceu||'dia',id=ck;if(!ENVMAP[id]){const t=CEUS[ck];t.mapping=T.EquirectangularReflectionMapping;ENVMAP[id]=PMR.fromEquirectangular(t).texture;t.mapping=T.UVMapping}
 S.environment=ENVMAP[id]}
const rlcMats=new Set();Object.values(ENVS).forEach(E=>E.gp.traverse(o=>{if(o.isMesh&&o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{if(m.isMeshStandardMaterial)rlcMats.add(m)})}));
const _setEnv=setEnv;
setEnv=function(k,lz){_setEnv(k,lz);const E=ENVS[k]||{};if(E.expo)R.toneMappingExposure*=E.expo;RLC.p=Object.assign({},RLC_LUZ[luzK]||RLC_LUZ.dia,E.realce||{});
 if(E._solAuto)E._solAuto.visible=/dia|alvorada/.test(luzK)&&luzK!=='interiorDia';
 if(RLC.on&&RLC.p.refl){rlcAmbiente(k,luzK);rlcMats.forEach(m=>m.envMapIntensity=RLC.p.refl)}else S.environment=null};
/* ---------- C17 primeiro plano: folhas presas à câmera, bem perto, que o desfoque borra (FX ppFolhas) ---------- */
const PP=new T.Group();PP.visible=false;S.add(PP);
{const tex=cvs(256,512,(g,w,h)=>{g.clearRect(0,0,w,h);const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'#24661f');gr.addColorStop(.5,'#3f9a2e');gr.addColorStop(1,'#2a7424');g.fillStyle=gr;
  g.beginPath();g.moveTo(w/2,h);g.quadraticCurveTo(-w*.15,h*.45,w/2,0);g.quadraticCurveTo(w*1.15,h*.45,w/2,h);g.fill();g.strokeStyle='#1b4a17';g.lineWidth=7;g.beginPath();g.moveTo(w/2,h);g.lineTo(w/2,10);
  for(let i=1;i<9;i++){const y=h*i/10;g.moveTo(w/2,y+34);g.lineTo(w*.14,y);g.moveTo(w/2,y+34);g.lineTo(w*.86,y)}g.stroke()});
 const m=new T.MeshStandardMaterial({map:tex,alphaTest:.5,side:T.DoubleSide,roughness:.55});
 [[-.42,-.34,-.75,.5],[.46,-.28,-.8,-.6],[-.5,.36,-.9,2.4],[.38,-.5,-.62,-.2],[.55,.3,-.95,3.6]].forEach(([x,y,z,r])=>{const f=new T.Mesh(new T.PlaneGeometry(.42,.9),m);f.position.set(x,y,z);f.rotation.set(-.3,.4*Math.sign(x),r);PP.add(f)})}
FX.ppFolhas={s(){PP.visible=true},e(){PP.visible=false}};
const _rr=realceRender;realceRender=function(){if(PP.visible){PP.position.copy(cam.position);PP.quaternion.copy(cam.quaternion)}_rr()};
/* ---------- câmera com os campos novos (04-movimentos C16–C25): substitui camUpdate do motor ---------- */
camUpdate=function(t,u){const C=CAMS,e=CV[C.c||'pico'].f(C.u0!=null||C.u1!=null?(C.u0||0)+((C.u1??1)-(C.u0||0))*cl01(u):cl01(u)),o=relPos(C.rel);   /* u0/u1: corte no movimento (09-curvas) */
 const p=C.p.length>3?v3(lp(C.p[0],C.p[3],e),lp(C.p[1],C.p[4],e),lp(C.p[2],C.p[5],e)):v3(...C.p);
 const l=C.l.length>3?v3(lp(C.l[0],C.l[3],e),lp(C.l[1],C.l[4],e),lp(C.l[2],C.l[5],e)):v3(...C.l);
 /* recuo (04-movimentos, "Enquadramento medido nos originais"): afasta a câmera do ponto olhado; window.CAM_RECUO global ou recuo no plano */
 /* C29–C33 caminho contínuo pelo cenário (referência 14): a câmera passa por vários pontos numa tomada só
    (céu → rua → janela do carro → rosto). caminho:[[x,y,z],...] e olhar:[[x,y,z],...] (mesmo número de pontos ou 1),
    percorridos por arco (velocidade dada só pela curva c do plano, ex. V03); fovs:[...] muda a lente no caminho */
 if(C.caminho){const cp=C._cp||(C._cp=new T.CatmullRomCurve3(C.caminho.map(a=>v3(...a)),false,'centripetal'));p.copy(cp.getPointAt(e));
  if(C.olhar){if(C.olhar.length>1){const cl=C._cl||(C._cl=new T.CatmullRomCurve3(C.olhar.map(a=>v3(...a)),false,'centripetal'));l.copy(cl.getPointAt(e))}else l.set(...C.olhar[0])}}
 const RK=C.caminho?1:C.recuo??(window.CAM_RECUO||1);if(RK!==1){p.sub(l).multiplyScalar(RK).add(l)}
 /* C19 grua em arco: passa por um ponto do meio (curva de Bézier) */
 if(C.m&&C.p.length>3){const a=v3(C.p[0],C.p[1],C.p[2]),b=v3(C.p[3],C.p[4],C.p[5]),m=v3(...C.m),k=1-e;p.set(k*k*a.x+2*k*e*m.x+e*e*b.x,k*k*a.y+2*k*e*m.y+e*e*b.y,k*k*a.z+2*k*e*m.z+e*e*b.z)}
 /* C03/C16 órbita: gira a posição em volta do ponto olhado (graus) */
 if(C.arc){const d=p.clone().sub(l);d.applyAxisAngle(v3(0,1,0),lp(C.arc[0],C.arc[1],e)*PI/180);p.copy(l).add(d)}
 p.add(o);l.add(o);
 /* câmera na mão: duas frequências somadas, amplitude pequena */
 p.x+=Math.sin(t*1.3)*.015+Math.sin(t*2.9)*.006;p.y+=Math.sin(t*1.7)*.012+Math.sin(t*3.3)*.005;
 if(tremor){const k=1-cl01((rtT-tremor[0])/tremor[1]);if(rtT>=tremor[0]&&k>0){p.x+=Math.sin(t*61)*.05*k;p.y+=Math.cos(t*53)*.05*k}}
 cam.position.copy(p);camLook.copy(l);cam.lookAt(camLook);
 /* C21 inclinação holandesa (graus) */
 if(C.roll)cam.rotateZ((Array.isArray(C.roll)?lp(C.roll[0],C.roll[1],e):C.roll)*PI/180);
 /* C22 zoom de vertigem: fov muda junto com a posição; lente aberta (C16/C25): fov 65–85 */
 let fv=Array.isArray(C.fov)?lp(C.fov[0],C.fov[1],e):(C.fov||40);if(C.fovs){const n=C.fovs.length-1,q=e*n,i=Math.min(n-1,Math.floor(q));fv=lp(C.fovs[i],C.fovs[i+1],q-i)}if(Math.abs(cam.fov-fv)>1e-4){cam.fov=fv;cam.updateProjectionMatrix()}
 /* C17/C18 foco: distância fixa ou troca de foco [perto, longe]; ab = abertura (mais alto, menos profundidade) */
 if(typeof RLC!=='undefined'){RLC.foco=C.foco==null?null:Array.isArray(C.foco)?lp(C.foco[0],C.foco[1],CV.V07.f(cl01(u*1.6-.3))):C.foco;RLC.ab=C.ab||1}}
;
