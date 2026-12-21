// uso: node diag.js page.html outdir [fração do plano] [planos...]: 1 quadro por plano para conferência
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,page_,out,fr='0.6',...only]=process.argv;fs.mkdirSync(out,{recursive:true});const px=process.env.HTTPS_PROXY;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:px?{server:px}:undefined});
 const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});
 await p.clock.install({time:0});await p.clock.pauseAt(1000);
 await p.goto('file://'+require('path').resolve(page_),{waitUntil:'load'});
 await p.evaluate(()=>{const st=document.createElement('style');st.textContent='.app{padding:0!important}.mon{height:100vh!important;width:100vw!important;aspect-ratio:auto!important}';document.head.appendChild(st)});
 await p.clock.runFor(1500);await p.evaluate(()=>window.dispatchEvent(new Event('resize')));await p.clock.runFor(200);
 const R=await p.evaluate(()=>window.__ROT.map(r=>r.dur));
 const L=only.length?only.map(Number):R.map((_,i)=>i);
 for(const k of L){await p.evaluate(k=>window.__rt(k),k);const T=Math.round(R[k]*(+fr)*1000);for(let t=0;t<T;t+=33)await p.clock.runFor(33);
  await p.screenshot({path:`${out}/p${String(k).padStart(2,'0')}.jpg`,quality:85});}
 await b.close()})();
