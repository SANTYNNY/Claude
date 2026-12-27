/* ===== prévia: edição da referência 11 com o nosso elenco ===== */
['terraD','trinchN'].forEach(k=>ENVS[k].gp.traverse(o=>{if(o.isPoints)o.visible=false}));
fundoRealista({ceu:true,sol:true,grade:true,relevo:{terraD:{amp:.08},trinchN:{amp:.08}},
 chao:{terraD:{tipo:'lama',y:1.5,x:[-7,8],z:[-2.2,-17],manchas:false,pedras:28},trinchN:{tipo:'lama',y:1.5,x:[-7,8],z:[-2.2,-17],manchas:false,pedras:28}},
 pocas:{terraD:[[-1.5,-5.5,1.0,1.53],[3.2,-6.8,1.3,1.53],[-.2,-12.5,1.6,1.53],[4.5,-11.5,.9,1.53],[-3.4,-9.5,1.2,1.53]],trinchN:[[-1.5,-5.5,1.0,1.53],[3.2,-6.8,1.3,1.53],[-.2,-12.5,1.6,1.53],[.6,1.6,.7,.03],[-1.6,2.6,.8,.03]]}});
const ED={},ESC=[];
{const casca=cvs(512,1024,(g,w,h)=>{g.fillStyle='#6e5038';g.fillRect(0,0,w,h);for(let i=0;i<260;i++){const x=Math.random()*w;g.strokeStyle=Math.random()<.5?'#3e2a1c':'#9a7656';g.globalAlpha=.35+Math.random()*.5;g.lineWidth=2+Math.random()*7;g.beginPath();g.moveTo(x,0);for(let y=0;y<=h;y+=40)g.lineTo(x+Math.sin(y*.01+i)*8,y);g.stroke()}
  g.globalAlpha=1;for(let i=0;i<10;i++){const x=Math.random()*w,y=Math.random()*h;g.fillStyle='#3a2618';g.beginPath();g.ellipse(x,y,10,22,0,0,7);g.fill()}});casca.wrapS=casca.wrapT=T.RepeatWrapping;casca.repeat.set(2,1);
 const cm=new T.MeshStandardMaterial({map:casca,bumpMap:casca,bumpScale:.08,roughness:.9});
 const tronco=()=>{const g=new T.Group();const c=new T.Mesh(new T.CylinderGeometry(.34,.5,4.2,18,6),cm);c.position.y=2.1;g.add(c);
  for(let k=0;k<5;k++){const p=new T.Mesh(new T.ConeGeometry(.12,.5+Math.random()*.6,5),cm);p.position.set(Math.cos(k*1.3)*.22,4.35,Math.sin(k*1.3)*.22);p.rotation.set(Math.sin(k)*.4,0,Math.cos(k)*.4);g.add(p)}
  const r=new T.Mesh(new T.CylinderGeometry(.62,.75,.18,16),cm);r.position.y=.09;g.add(r);g.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});S.add(g);return g};
 ED.tronco=tronco();ED.tronco.position.set(1.2,1.5,-9);
 ED.balao=new T.Group();const bm=new T.MeshStandardMaterial({color:'#b48c5c',roughness:.6});const b=new T.Mesh(new T.SphereGeometry(1,24,16),bm);b.scale.set(2.6,.9,.9);ED.balao.add(b);
 for(const [y,z] of [[.7,0],[0,.7],[0,-.7]]){const f=new T.Mesh(new T.BoxGeometry(.9,.05,.6),bm);f.position.set(2.4,y*.8,z*.8);f.rotation.x=z?Math.PI/2:0;ED.balao.add(f)}
 const cabo=new T.Mesh(new T.CylinderGeometry(.012,.012,3.2,4),new T.MeshStandardMaterial({color:'#2a2420'}));cabo.position.y=-2.5;ED.balao.add(cabo);S.add(ED.balao);
 ED.canhao=new T.Group();const fm=new T.MeshStandardMaterial({color:'#2c3034',roughness:.35,metalness:.6}),wm=new T.MeshStandardMaterial({color:'#4a3626',roughness:.8});
 const cano=new T.Mesh(new T.CylinderGeometry(.11,.16,2.0,14),fm);cano.rotation.x=Math.PI/2-.35;cano.position.set(0,.85,-.5);ED.canhao.add(cano);
 for(const x of [-.42,.42]){const w=new T.Mesh(new T.CylinderGeometry(.48,.48,.08,20),wm);w.rotation.z=Math.PI/2;w.position.set(x,.48,0);ED.canhao.add(w)}
 const cx=new T.Mesh(new T.BoxGeometry(.6,.25,1.6),wm);cx.position.set(0,.45,.5);cx.rotation.x=.2;ED.canhao.add(cx);
 ED.flash=glowSpr('#FFB050',2.4,0);ED.flash.position.set(0,1.3,-1.5);ED.canhao.add(ED.flash);ED.fl=new T.PointLight('#FFA040',0,8,2);ED.fl.position.copy(ED.flash.position);ED.canhao.add(ED.fl);
 ED.canhao.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});ED.canhao.position.set(-.9,.01,1.4);ED.canhao.rotation.y=.4;S.add(ED.canhao);
 ED.lamp=new T.Group();const pm=new T.MeshStandardMaterial({color:'#3a2e24',roughness:.8});const po=new T.Mesh(new T.CylinderGeometry(.03,.04,2.2,6),pm);po.position.y=1.1;ED.lamp.add(po);
 const lg=glowSpr('#FFC870',.9,.95);lg.position.y=2.05;ED.lamp.add(lg);const pl=new T.PointLight('#FFB060',1.4,6,2);pl.position.y=2.0;ED.lamp.add(pl);
 const cx2=new T.Mesh(new T.BoxGeometry(.6,.32,.45),new T.MeshStandardMaterial({color:'#6a4c32',roughness:.8}));cx2.position.set(-.7,.16,0);ED.lamp.add(cx2);
 {const tl=new T.PointLight('#FFB070',0,7,2);tl.position.set(-.6,1.6,2.2);ED.canhao.add(tl);ED.tl=tl}
 ED.lamp.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});ED.lamp.position.set(.7,.01,.7);S.add(ED.lamp);
 for(let i=0;i<14;i++){const m=new T.Mesh(new T.BoxGeometry(.07,.03,.12),cm);m.visible=false;S.add(m);ESC.push({m,v:[ -1-Math.random()*1.5,1+Math.random()*1.6,(Math.random()-.5)*1.2],d:Math.random()*.6})}}
let EDk=0;const onS0=window.onShot;window.onShot=s=>{onS0&&onS0(s);EDk=s.ed||0;
 ED.tronco.visible=[1,2,3,4,5,9,10,11,12].includes(EDk);ED.balao.visible=EDk===2;ED.canhao.visible=EDk===7;if(ED.tl)ED.tl.intensity=EDk===7?2.2:0;ED.lamp.visible=EDk===8;ESC.forEach(e=>e.m.visible=EDk===1);ED.tronco.position.y=1.5};
const edUpd=()=>{const t=rtT;
 if(EDk===2){const e=CV.V04.f(cl01(t/1.4));ED.tronco.position.y=1.5+7.5*(1-e);ED.balao.position.set(1.2,ED.tronco.position.y+4.6+.6*e,-9)}
 if(EDk===10){const e=CV.V04.f(cl01(t/1.3));ED.tronco.position.y=1.5+2.6*(1-e)}
 if(EDk===1)ESC.forEach(o=>{const u=Math.max(0,((t+.6)%.9)-o.d*.3);o.m.position.set(1.55+o.v[0]*u*.6,1.9+o.v[1]*u-4.9*u*u*.5,-8.8+o.v[2]*u);o.m.rotation.set(u*9,u*7,0)});
 if(EDk===7){const f=[.5,1.1,1.7].reduce((a,x)=>Math.max(a,Math.max(0,1-Math.abs(t-x)/.12)),0);ED.flash.material.opacity=f;ED.fl.intensity=f*6}};
['terraD','trinchN'].forEach(k=>{const u0=ENVS[k].upd;ENVS[k].upd=(t,dt)=>{u0&&u0(t,dt);edUpd()}});
