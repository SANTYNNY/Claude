const {svgBoneco,NEYMAR_ILHA:N}=require('/home/user/Claude/cerebro-ilha/ferramentas/boneco_ilha.js');
const C=require('/home/user/Claude/cerebro/7-motor/ferramentas/curvas.js');
const fs=require('fs');const bocas=JSON.parse(fs.readFileSync('bocas.json'));
const cv=(n,u)=>C[n].f(Math.max(0,Math.min(1,u)));
const T=bocas.length+24; fs.mkdirSync('qb',{recursive:true});
(async()=>{const {chromium}=require('playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1750}});
for(let f=0;f<T;f++){
  // braço da frente: sobe (V04), acena (ciclo V06 no cotovelo), desce (V07)
  let ombroF=-12,cotF=8,maoTipo='aberta';
  if(f<12){const u=cv('V04',f/12);ombroF=-12+(150+12)*u;cotF=8+(20-8)*u}
  else if(f<84){ombroF=150;const c=((f-12)%14)/14;cotF=20+30*Math.sin(Math.PI*cv('V06',c))}
  else if(f<96){const u=cv('V07',(f-84)/12);ombroF=150-(150+12)*u;cotF=20-12*u}
  const falando=f<bocas.length, c2=(f%26)/26;
  const cab=falando?2.2*Math.sin(2*Math.PI*cv('V06',c2)):0;
  let olho=(f>=46&&f<49)||(f>=140&&f<143)?'fechado':'normal';
  let sobr=f<40?'alta':'neutra', boca=falando?bocas[f]:'sorriso';
  if(!falando) sobr='ironia';
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1750">${svgBoneco(N,{cabeca:cab,ombroF,cotoveloF:cotF,ombroT:-28,cotoveloT:62,olho,sobr,boca})}</svg>`;
  await p.setContent('<body style="margin:0;background:transparent">'+svg);
  await p.screenshot({path:`qb/b${String(f).padStart(5,'0')}.png`,omitBackground:true});
}
await b.close();console.log(T)})();
