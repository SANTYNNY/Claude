// uso: node build/render.js saida.mp4 [quadros-teste separados por vírgula em segundos]
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
(async()=>{const out=process.argv[2];const test=process.argv[3];
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));await p.waitForFunction(()=>window.READY===true);
 const grab=async t=>Buffer.from((await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',0.93)},t)).split(',')[1],'base64');
 if(test){fs.mkdirSync(out,{recursive:true});for(const s of test.split(',')){fs.writeFileSync(`${out}/t${(+s).toFixed(2)}.jpg`,await grab(+s))}await b.close();return}
 const dur=await p.evaluate(()=>window.DUR);const n=Math.round(dur*30);
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium',out],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<n;i++){const buf=await grab(i/30);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%60==0)console.log('quadro',i,'/',n)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
