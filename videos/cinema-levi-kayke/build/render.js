// uso: node render.js page.html outdir nframes w h startShot [every]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,page_,out,nf,w='720',h='1280',st='0',every='1']=process.argv;fs.mkdirSync(out,{recursive:true});
 const px=process.env.HTTPS_PROXY;
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:px?{server:px}:undefined});
 const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.clock.install({time:0});
 await p.clock.pauseAt(1000);
 await p.addInitScript(()=>{const d0=Date.now();performance.now=()=>Date.now()-d0;window.__raf=[];window.requestAnimationFrame=cb=>window.__raf.push(cb);window.__flush=()=>{const q=window.__raf;window.__raf=[];q.forEach(f=>f(performance.now()))};});
 await p.goto('file://'+require('path').resolve(page_),{waitUntil:'load'});
 await p.evaluate(()=>{document.body.classList.add('rec');const st=document.createElement('style');st.textContent='.rec .app{padding:0!important;gap:0!important}.exitrec{display:none!important}.rec .mon{height:100vh!important;width:100vw!important;aspect-ratio:auto!important}';document.head.appendChild(st)});
 await p.clock.runFor(1000);
 await p.evaluate(()=>{window.dispatchEvent(new Event('resize'))});await p.clock.runFor(200);
 await p.evaluate(k=>window.__rt(k),+st);await p.clock.runFor(600);await p.evaluate(k=>window.__rt(k),+st);
 const mon=await p.$('#mon');const t0=Date.now();
 let tr=0,ts=0;for(let i=0;i<+nf;i++){let a=Date.now();await p.clock.runFor(Math.round((i+1)*1000/30)-Math.round(i*1000/30));await p.evaluate(()=>window.__flush());tr+=Date.now()-a;a=Date.now();if(i%(+every)==0)await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});
  ts+=Date.now()-a;if(i%20==0)console.log('frame',i,'run',(tr/(i+1)).toFixed(0),'shot',(ts/(i+1)).toFixed(0))}
 await b.close()})();
