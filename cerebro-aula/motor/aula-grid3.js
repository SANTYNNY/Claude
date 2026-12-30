/* Edição grid3 (cerebro-aula/grid3/LEIA-PRIMEIRO.md): aula séria e didática.
   Preto e branco com detalhes de cor (amarelo-laranja do curso no foco, verde no que está certo/completo),
   moldura fixa (cantos, parte da aula no topo, "Passo N de M"), legenda da fala com as palavras-chave
   e chamadas numeradas ①②③ ligadas por linha ao ponto exato da tela (onde clicar, o que aparece).
   Usa todos os tipos de cena do grid1. Só age quando o roteiro tem edicao:'grid3'.

   No roteiro:
   - R.partes=[{t,nome}]                parte atual no topo (e as barrinhas de progresso)
   - R.legendas=[{t,f,txt}]              legenda da fala (txt pode ter <em>palavra</em> em destaque)
   - cena.passo='1 de 3'                 aparece no canto de cima
   - cena.chamadas=[{t,x,y,titulo,texto,n?,w?,h?}]  (w: largura do alvo; com w, uma caixa amarela marca o alvo a partir de x,y = início do texto)
       em telas (YouTube, Studio, Claude…): x,y são coordenadas da JANELA (0..1620, 0..948); a janela
       encolhe para a esquerda e as chamadas ficam numa coluna à direita;
       nas outras cenas: x,y são do palco (1920×1080) e a chamada fica em cx,cy (ou à direita).
   - cena.cliques=[{t,x,y}]              anel de clique extra (mesmas coordenadas das chamadas) */
(window.AULA_EXT=window.AULA_EXT||[]).push(function(A){
const {R,W,H,T,EZ,P,cl,lerp,mk,place,TELAS,WX,WY,WW,WH}=A;
if(R.edicao!=='grid3')return;
const ACC='#ffb21e',VERDE='#22c55e';
document.body.classList.add('g3');
const css=document.createElement('style');css.textContent=`
.g3 #fundo{background:radial-gradient(ellipse 60% 55% at 70% 18%,rgba(255,178,30,.06),transparent 70%),radial-gradient(ellipse 80% 70% at 50% 115%,rgba(255,255,255,.045),transparent 60%),#0a0a0b}
.g3 #fundo>*{display:none!important}
.g3 #fundo::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.075) 1px,transparent 1.3px);background-size:40px 40px;-webkit-mask-image:radial-gradient(ellipse 75% 70% at 50% 50%,#000 30%,transparent 100%)}
.g3 #cenas{transform:translateY(-6px) scale(.92);transform-origin:50% 46%}
.g3 .bloco{background:linear-gradient(180deg,#1b1b1f,#121215);border:1px solid #2c2c33;box-shadow:0 24px 60px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.06)}
.g3 .vidro{background:rgba(19,19,22,.95);border:1px solid #2c2c33;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.g3 .cartao{box-shadow:0 26px 70px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.14) inset}
.g3 .titulo{text-shadow:none;letter-spacing:-5px}
.g3 .rotulo{font-family:var(--mono);font-weight:400;font-size:26px;letter-spacing:5px;text-transform:uppercase;color:${ACC}}
.g3 .legenda-s{color:#a1a1aa}
.g3 .fx-feixe{opacity:.35!important;filter:grayscale(1)}
.g3 .fx-orbe{filter:grayscale(.85)}
.g3-mold{position:absolute;inset:0;z-index:80;pointer-events:none;font-family:var(--fonte)}
.g3-canto{position:absolute;width:28px;height:28px;border-color:rgba(255,255,255,.2);border-style:solid}
.g3-topo{position:absolute;left:72px;right:72px;top:44px;display:flex;justify-content:space-between;align-items:center;font-family:var(--mono);font-size:19px;letter-spacing:2px;color:#6b6b75;text-transform:uppercase}
.g3-topo b{color:${ACC};font-weight:400}
.g3-pg{display:flex;gap:8px}.g3-pg i{display:block;width:34px;height:4px;border-radius:2px;background:#2a2a30}.g3-pg i.on{background:${ACC}}
.g3-leg{position:absolute;left:50%;bottom:34px;display:flex;align-items:center;gap:16px;background:rgba(17,17,20,.94);border:1px solid #2c2c33;border-radius:14px;padding:13px 26px;font-size:29px;font-weight:500;color:#f5f5f4;white-space:nowrap;box-shadow:0 18px 44px rgba(0,0,0,.5);max-width:1640px;overflow:hidden}
.g3-leg em{font-style:normal;color:${ACC};font-weight:700}
.g3-leg .k{font-family:var(--mono);font-size:16px;letter-spacing:2px;color:${ACC};border:1px solid rgba(255,178,30,.4);border-radius:7px;padding:4px 9px}
.g3-call{position:absolute;display:flex;gap:16px;align-items:flex-start;background:rgba(19,19,22,.97);border:1px solid #35353d;border-radius:16px;padding:18px 22px;z-index:90;box-shadow:0 24px 60px rgba(0,0,0,.6);font-family:var(--fonte)}
.g3-call h4{font-size:26px;font-weight:700;margin:2px 0 4px;color:#fff;letter-spacing:-.3px}
.g3-call p{font-size:20px;line-height:1.35;color:#a1a1aa}
.g3-call p b{color:#fff}.g3-call p .v{color:${VERDE};font-weight:700}.g3-call p .a{color:${ACC};font-weight:700}
.g3-num{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;border:2px solid ${ACC};color:${ACC};font-weight:800;font-size:24px;background:#0a0a0b;flex:none;font-family:var(--fonte)}
.g3-call.on{border-color:rgba(255,178,30,.65);box-shadow:0 0 0 1px rgba(255,178,30,.18),0 24px 60px rgba(0,0,0,.6)}
.g3-call.on .g3-num{background:${ACC};color:#111}
.g3-call.ja{opacity:.62}
.g3-call.ja .g3-num{border-color:${VERDE};color:${VERDE}}
`;document.head.appendChild(css);

/* ---------- moldura fixa: cantos, topo (parte + passo), legenda da fala ---------- */
const palco=document.getElementById('palco');
const mold=mk('div','g3-mold');palco.appendChild(mold);
[['left:40px;top:28px','2px 0 0 2px'],['right:40px;top:28px','2px 2px 0 0'],['left:40px;bottom:22px','0 0 2px 2px'],['right:40px;bottom:22px','0 2px 2px 0']].forEach(([p,b])=>{const c=mk('div','g3-canto');c.style.cssText+=p+';border-width:'+b;mold.appendChild(c)});
const topo=mk('div','g3-topo');topo.innerHTML='<span class="pa"></span><span class="pd"></span>';mold.appendChild(topo);
const leg=mk('div','g3-leg');mold.appendChild(leg);
const PARTES=(R.partes||[]).slice().sort((a,b)=>a.t-b.t),LEGS=(R.legendas||[]).slice().sort((a,b)=>a.t-b.t);
const CS3=(R.cenas||[]).slice().sort((a,b)=>a.t-b.t);
let legAtual=-1;
function moldura(t){
 // topo
 let pi=-1;PARTES.forEach((p,i)=>{if(t>=p.t)pi=i});
 const pa=topo.querySelector('.pa'),pd=topo.querySelector('.pd');
 pa.innerHTML=pi>=0?(PARTES[pi].nome.includes('·')?PARTES[pi].nome.replace(/^([^·]+)·/,'<b>$1</b>·'):`<b>${PARTES[pi].nome}</b>`):'';
 let sc=null;for(const c of CS3){if(c.t<=t)sc=c;else break}
 if(sc&&sc.passo){const m=String(sc.passo).match(/^(\d+)\s*de\s*(\d+)$/);pd.innerHTML=m?`Passo <b>${m[1]}</b> de ${m[2]}`:sc.passo}
 else if(PARTES.length>1){pd.innerHTML='<span class="g3-pg">'+PARTES.map((_,i)=>`<i class="${i<=pi?'on':''}"></i>`).join('')+'</span>'}else pd.innerHTML='';
 topo.style.opacity=cl((t-.3)/.5);
 // legenda
 let li=-1;for(let i=0;i<LEGS.length;i++){if(t>=LEGS[i].t&&t<LEGS[i].f){li=i}}
 if(li<0){leg.style.opacity=0;legAtual=-1;return}
 const L=LEGS[li];if(li!==legAtual){legAtual=li;leg.innerHTML=`<span class="k">FALA</span><span>${L.txt}</span>`}
 const k=EZ.sai(P(t,L.t,.28)),o=P(t,L.f-.18,.18);leg.style.opacity=cl(k)*(1-o);leg.style.transform=`translate(-50%,${(1-k)*14}px)`}
// render.js e a prévia chamam window.seek(t): a moldura anda junto
let _seek=null;Object.defineProperty(window,'seek',{configurable:true,get(){return _seek&&(t=>{_seek(t);moldura(t)})},set(f){_seek=f}});

/* ---------- chamadas numeradas ---------- */
// telas com chamadas: a janela encolhe para a esquerda (escala .79), as chamadas ficam em coluna à direita
const SC=.79,TX=30-SC*WX,TY=128-SC*WY;
const win2palco=(x,y)=>[TX+SC*(WX+x),TY+SC*(WY+y)];
(R.cenas||[]).forEach(c=>{if(c.chamadas&&c.chamadas.length){c.batidas=false;c.deriva=c.deriva??.015;c.amp=.25;c.livre=true}});
Object.keys(T).forEach(k=>{const orig=T[k];T[k]=c=>{const s=orig(c);if(!c.chamadas&&!c.cliques)return s;
 const el=s.el,eTela=TELAS.has(c.tipo)||['ytstudio','ytcanal','ytvideo','gravacao','vozia','geminiapp','yttransc'].includes(c.tipo);
 const cam=eTela?el.firstElementChild:null;
 const ch=(c.chamadas||[]).map((o,i)=>({...o,n:o.n??i+1}));
 const NS='http://www.w3.org/2000/svg';const sv=document.createElementNS(NS,'svg');sv.setAttribute('width',W);sv.setAttribute('height',H);sv.style.cssText='position:absolute;left:0;top:0;z-index:89;overflow:visible;pointer-events:none';el.appendChild(sv);
 const n=ch.length,colX=1340,colW=530,gap=26;
 const cards=ch.map((o,i)=>{const d=mk('div','g3-call');d.innerHTML=`<span class="g3-num">${o.n}</span><div><h4>${o.titulo||''}</h4>${o.texto?`<p>${o.texto}</p>`:''}</div>`;el.appendChild(d);
  let cx,cy,w;if(eTela||o.cx==null){w=colW;cx=colX}else{w=o.w||460;cx=o.cx}
  d.style.width=w+'px';d.style.left=cx+'px';
  const path=document.createElementNS(NS,'path');path.setAttribute('fill','none');path.setAttribute('stroke',ACC);path.setAttribute('stroke-width','2.4');sv.appendChild(path);
  const dot=document.createElementNS(NS,'circle');dot.setAttribute('r','7');dot.setAttribute('fill',ACC);sv.appendChild(dot);
  const ring=document.createElementNS(NS,'circle');ring.setAttribute('fill','none');ring.setAttribute('stroke',ACC);ring.setAttribute('stroke-width','3');sv.appendChild(ring);
  let box=null;if(o.w){box=document.createElementNS(NS,'rect');box.setAttribute('fill','rgba(255,178,30,.10)');box.setAttribute('stroke',ACC);box.setAttribute('stroke-width','3');box.setAttribute('rx','10');sv.insertBefore(box,sv.firstChild)}
  return {o,d,path,dot,ring,box,cx,cy:o.cy,w}});
 // empilha os cartões na coluna (medidos uma vez)
 let medido=false;
 function mede(){if(medido)return;medido=true;const hs=cards.map(k=>{k.d.style.display='flex';return k.d.offsetHeight||110});
  if(eTela||cards.every(k=>k.cy==null)){const tot=hs.reduce((a,b)=>a+b,0)+gap*(n-1);let y=Math.max(150,540-tot/2-20);cards.forEach((k,i)=>{if(k.cy==null){k.cy=y}y+=hs[i]+gap})}
  cards.forEach((k,i)=>{k.h=hs[i];k.d.style.top=k.cy+'px'})}
 const cliques=(c.cliques||[]).map(o=>{const r=document.createElementNS(NS,'circle');r.setAttribute('fill','none');r.setAttribute('stroke',ACC);r.setAttribute('stroke-width','3');sv.appendChild(r);return {o,r}});
 const pt=(x,y)=>eTela?win2palco(x,y):[x,y];
 const o_=s.upd;s.upd=lt=>{o_(lt);mede();
  if(cam){const q=EZ.aula(P(lt,0,.7));cam.style.transform=`translate(${lerp(0,TX,q)}px,${lerp(0,TY,q)}px) scale(${lerp(1,SC,q)})`}
  let ult=-1;cards.forEach((k,i)=>{if(lt>=k.o.t)ult=i});
  cards.forEach((k,i)=>{const t0=k.o.t,on=lt>=t0;k.d.style.display=on?'flex':'none';k.path.style.display=k.dot.style.display=k.ring.style.display=on?'':'none';if(k.box&&!on)k.box.style.display='none';if(!on)return;
   const a=EZ.mola(P(lt,t0+.25,.5));k.d.style.opacity=cl((lt-t0-.2)/.3);k.d.style.transform=`translateX(${(1-a)*40}px)`;
   k.d.className='g3-call'+(i===ult?' on':(i<ult?' ja':''));
   let [ax,ay]=pt(k.o.x,k.o.y);
   if(k.box){const [x1,y1]=pt(k.o.x-14,k.o.y-(k.o.h||48)/2),[x2,y2]=pt(k.o.x+k.o.w+14,k.o.y+(k.o.h||48)/2);const bk=EZ.mola(P(lt,t0,.45));const cxm=(x1+x2)/2,cym=(y1+y2)/2,bw=(x2-x1)*lerp(.7,1,bk),bh=(y2-y1)*lerp(.7,1,bk);
    k.box.setAttribute('x',cxm-bw/2);k.box.setAttribute('y',cym-bh/2);k.box.setAttribute('width',bw);k.box.setAttribute('height',bh);k.box.style.opacity=cl((lt-t0)/.2)*(i===ult?1:.55);k.box.style.display='';ax=x2;ay=cym}const bx=k.cx-4,by=k.cy+Math.min(46,k.h/2);
   const mx=(ax+bx)/2;const dpath=bx>ax?`M${ax} ${ay} C ${mx} ${ay}, ${mx} ${by}, ${bx} ${by}`:`M${ax} ${ay} C ${ax} ${(ay+by)/2}, ${bx+k.w/2} ${(ay+by)/2}, ${bx+k.w/2} ${by}`;
   k.path.setAttribute('d',dpath);const L=k.path.getTotalLength?k.path.getTotalLength():1000;const dk=EZ.sai(P(lt,t0,.45));k.path.style.strokeDasharray=L;k.path.style.strokeDashoffset=L*(1-dk);
   k.dot.setAttribute('cx',ax);k.dot.setAttribute('cy',ay);k.dot.setAttribute('r',7*EZ.mola(P(lt,t0,.4)));
   const rk=P(lt,t0,.9);k.ring.setAttribute('cx',ax);k.ring.setAttribute('cy',ay);k.ring.setAttribute('r',8+rk*46);k.ring.style.opacity=(1-rk)*.9;
   k.path.style.opacity=i===ult?1:.45});
  cliques.forEach(({o,r})=>{const k=P(lt,o.t,.6);const [x,y]=pt(o.x,o.y);r.style.display=lt>=o.t&&lt<o.t+.6?'':'none';r.setAttribute('cx',x);r.setAttribute('cy',y);r.setAttribute('r',10+k*50);r.style.opacity=1-k})};
 return s}});
});
