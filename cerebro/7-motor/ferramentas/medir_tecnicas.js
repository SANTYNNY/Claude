// Mede as otimizações do cenario-tecnicas.js (19–24): chamadas de desenho, triângulos, memória de malha e tempo por quadro.
// node medir_tecnicas.js videos/<proj>/index.html "8,22" [TEC_OFF=19,20]   -> JSON por plano
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,page_,lst]=process.argv;const off=(process.env.TEC_OFF||'').split(',').filter(Boolean).map(Number);const px=process.env.HTTPS_PROXY;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--expose-gc'],proxy:px?{server:px}:undefined});
 const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.addInitScript(o=>{window.TEC_OFF=o},off);
 await p.goto('file://'+path.resolve(page_),{waitUntil:'load',timeout:300000});await p.waitForTimeout(1500);
 const out={};for(const k of lst.split(',').map(Number)){await p.evaluate(k=>window.__rt(k,''),k);await p.waitForTimeout(1200);
  out[k]=await p.evaluate(()=>{const m=window.__tec();
   /* objetos novos por quadro: conta Vector2/Vector3/Matrix4 criados pelo código da cena durante 30 quadros */
   const T=THREE,orig={V2:T.Vector2,V3:T.Vector3};let n=0;T.Vector2=class extends orig.V2{constructor(...a){super(...a);n++}};T.Vector3=class extends orig.V3{constructor(...a){super(...a);n++}};
   window.__tecRender(2);const t0=performance.now();window.__tecRender(30);const ms=(performance.now()-t0)/30;T.Vector2=orig.V2;T.Vector3=orig.V3;
   return Object.assign(m,{msQuadro:+ms.toFixed(1),objPorQuadro:+(n/32).toFixed(1)})})}
 console.log(JSON.stringify({off,out}));await b.close()})();
