// node sonda.js roteiro.js t "texto1|texto2|..."  → posição (coordenadas da janela) de cada texto na cena visível
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,rot,t,txts]=process.argv;const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log('ERRO:',e.message));
const url='file://'+path.resolve('cerebro-aula/motor/aula.html')+'?r='+encodeURIComponent(path.relative(path.resolve('cerebro-aula/motor'),path.resolve(rot)));
await p.goto(url);await p.waitForFunction(()=>window.__ok,null,{timeout:60000});await p.evaluate(t=>window.seek(+t),t);
const r=await p.evaluate(txts=>{const out={};const vis=[...document.querySelectorAll('#cenas>.cena')].filter(e=>e.style.display!=='none');const el=vis[vis.length-1];
 const win=[...el.querySelectorAll('div')].find(d=>d.style.width==='1620px');const wr=win?win.getBoundingClientRect():null;const s=wr?wr.width/1620:1;
 for(const tx of txts.split('|')){const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n,f=null;while(n=tw.nextNode()){if(n.textContent.includes(tx)){f=n;break}}
  if(!f){out[tx]=null;continue}const rg=document.createRange();rg.selectNodeContents(f);const q=rg.getBoundingClientRect();
  out[tx]=wr?{x:Math.round((q.left-wr.left)/s),y:Math.round((q.top+q.height/2-wr.top)/s),w:Math.round(q.width/s)}:{x:Math.round(q.left),y:Math.round(q.top+q.height/2),w:Math.round(q.width)}}
 return out},txts);console.log(JSON.stringify(r));await b.close()})();
