/* Render quadro a quadro do teste de movimentos.
   uso: node esqueleto/render.js saida.mp4 [pasta-de-referencias] [largura] [personagem]
   30 qps; o tempo de cada quadro é exato (quadro/30), sem relógio do navegador. */
const {chromium}=require('playwright');const path=require('path');const {spawn}=require('child_process');
(async()=>{
 const [saida,refs,larg='1280',pele,corpo]=process.argv.slice(2);const W=+larg,H=Math.round(W*9/16);
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
 pg.on('pageerror',e=>console.error('ERRO',e.message));
 let url='file://'+path.resolve(__dirname,'index.html')+'?render=1'+(pele?'&pele='+pele:'')+(corpo?'&corpo='+corpo:'');if(refs)url+='&refs='+encodeURIComponent('file://'+path.resolve(refs));
 await pg.goto(url);await pg.waitForFunction(()=>window.pronto&&window.pronto());
 const dur=await pg.evaluate(()=>DURACAO),n=Math.ceil(dur*30);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-vf',`scale=${W}:${H}`,'-c:v','libx264','-pix_fmt','yuv420p','-crf','20',saida],{stdio:['pipe','inherit','inherit']});
 for(let f=0;f<n;f++){
  await pg.evaluate(t=>desenha(t),f/30);
  ff.stdin.write(await pg.screenshot({type:'jpeg',quality:92}));
  if(f%150===0)process.stdout.write(`${f}/${n}\n`);
 }
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('ok',saida,n,'quadros');
})();
