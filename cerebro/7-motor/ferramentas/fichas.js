// node fichas.js <index.html do projeto> <pasta de saída> <prefixo>
// Gera uma ficha por personagem do elenco (todas as expressões e poses) e uma foto do elenco.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [page_,out,pre='']=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
 const px=process.env.HTTPS_PROXY;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:px?{server:px}:undefined});const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});
 await p.goto('file://'+path.resolve(page_),{waitUntil:'load'});await p.waitForTimeout(1500);
 const res=await p.evaluate(async()=>{await document.fonts.ready;const {CAST,EXPS,POSES,drawChar,CW,CH}=window.__kit();
  const cel=(c,lab)=>{const k=document.createElement('canvas');k.width=CW;k.height=CH;drawChar(k.getContext('2d'),Object.assign({},c,{pp:undefined,pe:undefined,last:null,from:null}),0,0);
   const o=document.createElement('canvas');o.width=CW/2;o.height=CH/2+44;const g=o.getContext('2d');g.fillStyle='#EDEAF2';g.fillRect(0,0,o.width,o.height);g.drawImage(k,0,0,CW/2,CH/2);
   g.fillStyle='#231819';g.font='bold 19px Montserrat,Arial';g.textAlign='center';g.fillText(lab,o.width/2,CH/2+30);return o};
  const grade=(cels,cols,titulo)=>{const w=CW/2,h=CH/2+44,rows=Math.ceil(cels.length/cols);const o=document.createElement('canvas');o.width=cols*w;o.height=rows*h+70;const g=o.getContext('2d');
   g.fillStyle='#fff';g.fillRect(0,0,o.width,o.height);g.fillStyle='#231819';g.font='900 40px Montserrat,Arial';g.fillText(titulo,20,50);
   cels.forEach((c,i)=>g.drawImage(c,(i%cols)*w,70+Math.floor(i/cols)*h));return o.toDataURL('image/png')};
  const r={};
  CAST.forEach(c=>{const ex=EXPS.map(([k,l])=>cel(Object.assign({},c,{exp:k,pose:'parado'}),l));
   const po=POSES.map(([k,l])=>cel(Object.assign({},c,{exp:c.exp,pose:k}),l));
   r[c.id]=grade(ex.concat(po),7,`${c.nome} · ${c.papel||''} · expressões E01–E18 e poses`)});
  r._elenco=grade(CAST.map(c=>cel(Object.assign({},c,{pose:'parado'}),c.nome)),CAST.length,'Elenco');
  r._lista=JSON.stringify(CAST.map(c=>{const o={};for(const k of ['id','nome','papel','cor','esc','exp','pose','hair','peito','bigode','oculos','calca','badge','prop'])if(c[k]!==undefined)o[k]=c[k];return o}));return r});
 for(const k in res){if(k==='_lista'){fs.writeFileSync(path.join(out,pre+'elenco.json'),JSON.stringify(JSON.parse(res[k]),null,1));continue}
  fs.writeFileSync(path.join(out,pre+(k==='_elenco'?'elenco':k)+'.png'),Buffer.from(res[k].split(',')[1],'base64'))}
 await b.close();console.log('ok',Object.keys(res).length)})();
