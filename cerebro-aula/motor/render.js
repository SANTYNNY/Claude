// Render quadro a quadro do motor "aula motion".
// uso: node render.js <roteiro.js> <saida.mp4> [fps=30] [ini=0] [fim=duracao] [workers=4] [escala=1]
// Cada worker abre uma página, chama window.seek(t) e manda o PNG direto para o ffmpeg; no fim as partes são concatenadas.
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');const fs=require('fs');const path=require('path');
(async()=>{
 const [,,rot,out,fpsA='30',iniA='0',fimA='',wkA='4',escA='1']=process.argv;
 if(!rot||!out){console.log('uso: node render.js <roteiro.js> <saida.mp4> [fps] [ini] [fim] [workers] [escala]');process.exit(1)}
 const fps=+fpsA,esc=+escA,W=Math.round(1920*esc),H=Math.round(1080*esc);
 const page=path.resolve(__dirname,'aula.html');const rel=path.relative(__dirname,path.resolve(rot));
 const url='file://'+page+'?r='+encodeURIComponent(rel)+'&t=0';
 const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const probe=await b.newPage({viewport:{width:W,height:H}});await probe.goto(url);await probe.waitForFunction(()=>window.__ok);
 const dur=await probe.evaluate(()=>window.DUR);await probe.close();
 const ini=+iniA,fim=fimA?+fimA:dur;const N=Math.round((fim-ini)*fps);const wk=Math.max(1,Math.min(+wkA,N));
 const tmp=out+'.partes';fs.mkdirSync(tmp,{recursive:true});const per=Math.ceil(N/wk);const t0=Date.now();let feitos=0;
 await Promise.all(Array.from({length:wk},async(_,w)=>{
  const a=w*per,z=Math.min(N,a+per);if(a>=z)return;
  const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:1});
  p.on('pageerror',e=>console.log('ERRO na página:',e.message));
  await p.goto(url);await p.waitForFunction(()=>window.__ok);await p.evaluate(()=>window.pronto());
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',`${tmp}/p${String(w).padStart(2,'0')}.mp4`]);
  for(let i=a;i<z;i++){const t=ini+i/fps;await p.evaluate(t=>window.seek(t),t);await p.evaluate(()=>window.pronto());
   const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
   feitos++;if(feitos%60===0){const el=(Date.now()-t0)/1000;console.log(`${feitos}/${N} quadros, ${(feitos/el).toFixed(1)} q/s, faltam ~${Math.round((N-feitos)/(feitos/el))} s`)}}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await p.close()}));
 await b.close();
 const lista=fs.readdirSync(tmp).filter(f=>f.endsWith('.mp4')).sort().map(f=>`file '${path.resolve(tmp,f)}'`).join('\n');fs.writeFileSync(tmp+'/lista.txt',lista);
 execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',tmp+'/lista.txt','-c','copy',out]);fs.rmSync(tmp,{recursive:true});
 console.log(`pronto: ${out} (${N} quadros em ${((Date.now()-t0)/1000).toFixed(0)} s)`);
})();
