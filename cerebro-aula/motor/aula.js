/* Motor "aula motion": cada quadro é uma função pura do tempo (window.seek(t)).
   Gramática, medidas e códigos: cerebro-aula/2-gramatica-visual.md e 3-movimento-transicoes.md */
(function(){
const R=window.ROTEIRO||{duracao:8,cenas:[{t:0,tipo:'titulo',rotulo:'Passo 01',titulo:'Exemplo'}]};
const W=1920,H=1080;
const palco=document.getElementById('palco'),cenasEl=document.getElementById('cenas'),fxEl=document.getElementById('fx');
const cursorEl=document.getElementById('cursor'),apresEl=document.getElementById('apresentador');
const BASE=R.base||'';

/* ---------- curvas (CV-xx) ---------- */
function bez(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 const X=t=>((ax*t+bx)*t+cx)*t,Y=t=>((ay*t+by)*t+cy)*t,dX=t=>(3*ax*t+2*bx)*t+cx;
 return x=>{if(x<=0)return 0;if(x>=1)return 1;let t=x;for(let i=0;i<8;i++){const e=X(t)-x,d=dX(t);if(Math.abs(e)<1e-5||!d)break;t-=e/d}return Y(Math.max(0,Math.min(1,t)))}}
const EZ={
 aula:bez(.6,0,.15,1),     // CV-01 transição principal: arranque 0,25 s, cauda longa (medido em 0:48)
 sai:bez(.16,1,.3,1),      // CV-02 entrada de elemento (desacelera forte)
 entra:bez(.7,0,.84,0),    // CV-03 saída de elemento (acelera)
 suave:bez(.45,0,.55,1),   // CV-04 deriva lenta / câmera
 mola:x=>{if(x<=0)return 0;if(x>=1)return 1;return 1-Math.exp(-7*x)*Math.cos(10.5*x)}, // CV-05 pop com pequeno rebote
 lin:x=>Math.max(0,Math.min(1,x))
};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>cl((t-a)/d);

/* ---------- ícones ---------- */
const S=(d,o='')=>`<svg viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" ${o}>${d}</svg>`;
const ICON={
 claude:`<svg viewBox="0 0 64 64">${Array.from({length:12},(_,i)=>{const a=i*30*Math.PI/180,r1=7,r2=i%2?22:28;return `<line x1="${32+r1*Math.cos(a)}" y1="${32+r1*Math.sin(a)}" x2="${32+r2*Math.cos(a)}" y2="${32+r2*Math.sin(a)}" stroke="#d97757" stroke-width="6.5" stroke-linecap="round"/>`}).join('')}</svg>`,
 pasta:S('<path d="M6 18a4 4 0 0 1 4-4h14l6 6h24a4 4 0 0 1 4 4v24a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z" fill="rgba(120,180,255,.35)"/>'),
 arquivo:S('<path d="M16 6h22l12 12v38a2 2 0 0 1-2 2H16a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/><path d="M38 6v12h12M22 32h20M22 40h20M22 48h12"/>'),
 terminal:S('<rect x="6" y="10" width="52" height="44" rx="6"/><path d="M16 26l8 6-8 6M30 40h14"/>'),
 codigo:S('<path d="M24 18L10 32l14 14M40 18l14 14-14 14"/>'),
 git:S('<circle cx="18" cy="14" r="5"/><circle cx="18" cy="50" r="5"/><circle cx="46" cy="24" r="5"/><path d="M18 19v26M46 29c0 12-14 10-26 18"/>'),
 camera:S('<rect x="8" y="8" width="48" height="48" rx="14"/><circle cx="32" cy="32" r="11"/><circle cx="46" cy="18" r="2.5" fill="#fff"/>'),
 play:S('<path d="M22 14l28 18-28 18z" fill="#fff"/>'),
 mic:S('<rect x="24" y="6" width="16" height="30" rx="8"/><path d="M14 30a18 18 0 0 0 36 0M32 48v10M22 58h20"/>'),
 onda:S('<path d="M6 32h4M14 24v16M22 14v36M30 22v20M38 8v48M46 20v24M54 28v8"/>'),
 ok:S('<path d="M14 33l12 12 24-26" stroke-width="7"/>'),
 x:S('<path d="M18 18l28 28M46 18L18 46" stroke-width="7"/>'),
 raio:S('<path d="M36 4L12 36h18l-4 24 26-34H34z" fill="rgba(255,220,90,.9)" stroke="#ffd84a"/>'),
 cerebro:S('<path d="M24 10a10 10 0 0 0-10 10 9 9 0 0 0-4 16 10 10 0 0 0 10 16 8 8 0 0 0 12 2V12a8 8 0 0 0-8-2zM40 10a10 10 0 0 1 10 10 9 9 0 0 1 4 16 10 10 0 0 1-10 16 8 8 0 0 1-12 2"/>'),
 engrenagem:S('<circle cx="32" cy="32" r="9"/><path d="M32 6v8M32 50v8M6 32h8M50 32h8M13.6 13.6l5.7 5.7M44.7 44.7l5.7 5.7M13.6 50.4l5.7-5.7M44.7 19.3l5.7-5.7"/>'),
 livro:S('<path d="M8 12h18a6 6 0 0 1 6 6v36a5 5 0 0 0-5-5H8zM56 12H38a6 6 0 0 0-6 6v36a5 5 0 0 1 5-5h19z"/>'),
 imagem:S('<rect x="6" y="10" width="52" height="44" rx="6"/><circle cx="22" cy="26" r="5"/><path d="M6 46l16-14 12 10 8-6 16 12"/>'),
 filme:S('<rect x="8" y="8" width="48" height="48" rx="5"/><path d="M18 8v48M46 8v48M8 20h10M8 32h10M8 44h10M46 20h10M46 32h10M46 44h10"/>'),
 usuario:S('<circle cx="32" cy="22" r="11"/><path d="M10 58c2-12 11-18 22-18s20 6 22 18"/>'),
 seta:S('<path d="M8 32h46M40 18l14 14-14 14"/>'),
 nuvem:S('<path d="M18 48h30a12 12 0 0 0 0-24 16 16 0 0 0-30-2 13 13 0 0 0 0 26z"/>'),
 chave:S('<circle cx="20" cy="40" r="11"/><path d="M28 32L52 8M44 16l8 8M38 22l6 6"/>'),
 grafico:S('<path d="M8 54h50M14 44l12-14 10 8 18-22"/><path d="M44 16h10v10"/>'),
 estrela:S('<path d="M32 6l8 17 18 2-13 12 4 18-17-9-17 9 4-18L6 25l18-2z" fill="rgba(255,220,90,.9)" stroke="#ffd84a"/>'),
 foguete:S('<path d="M32 6c10 6 14 18 12 30l-6 8H26l-6-8C18 24 22 12 32 6z"/><circle cx="32" cy="24" r="5"/><path d="M26 44l-6 12 10-6M38 44l6 12-10-6"/>'),
 chat:S('<path d="M8 14a6 6 0 0 1 6-6h36a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6H26l-12 10v-10h0a6 6 0 0 1-6-6z"/>'),
 lupa:S('<circle cx="27" cy="27" r="17"/><path d="M40 40l16 16"/>'),
 relogio:S('<circle cx="32" cy="32" r="25"/><path d="M32 16v16l11 7"/>'),
 dinheiro:S('<rect x="6" y="16" width="52" height="32" rx="5"/><circle cx="32" cy="32" r="8"/>'),
 cadeado:S('<rect x="12" y="28" width="40" height="28" rx="5"/><path d="M20 28v-8a12 12 0 0 1 24 0v8"/>'),
 tesoura:S('<circle cx="16" cy="46" r="8"/><circle cx="16" cy="18" r="8"/><path d="M22 22l34 26M22 42l34-26"/>'),
 musica:S('<path d="M24 48V12l30-6v36"/><circle cx="17" cy="48" r="7"/><circle cx="47" cy="42" r="7"/>'),
 bola:S('<circle cx="32" cy="32" r="25"/><path d="M32 20l10 7-4 12H26l-4-12z" fill="#fff"/><path d="M32 7v13M42 27l12-4M38 39l8 11M26 39l-8 11M22 27l-12-4"/>'),
 celular:S('<rect x="18" y="4" width="28" height="56" rx="6"/><path d="M28 52h8"/>'),
 computador:S('<rect x="6" y="10" width="52" height="34" rx="4"/><path d="M22 56h20M32 44v12"/>'),
 link:S('<path d="M28 36a10 10 0 0 0 14 0l9-9a10 10 0 0 0-14-14l-4 4M36 28a10 10 0 0 0-14 0l-9 9a10 10 0 0 0 14 14l4-4"/>'),
 download:S('<path d="M32 8v32M18 28l14 14 14-14M10 50v4a2 2 0 0 0 2 2h40a2 2 0 0 0 2-2v-4"/>'),
 equipe:S('<circle cx="22" cy="22" r="8"/><circle cx="44" cy="22" r="8"/><path d="M6 52c1-9 7-14 16-14s15 5 16 14M30 46c2-5 7-8 14-8 9 0 15 5 16 14"/>'),
 calendario:S('<rect x="8" y="12" width="48" height="44" rx="5"/><path d="M8 24h48M20 6v10M44 6v10"/><circle cx="22" cy="38" r="3" fill="#fff"/>'),
 youtube:'<svg viewBox="0 0 64 64"><rect x="4" y="14" width="56" height="38" rx="11" fill="#ff2a2a"/><path d="M27 24l15 9-15 9z" fill="#fff"/></svg>',
 editor:S('<rect x="6" y="12" width="52" height="40" rx="4"/><path d="M6 40h52M16 40v12M28 40v12M44 40v12"/><path d="M26 20l12 8-12 8z" fill="#fff"/>'),
 roteiro:S('<path d="M16 6h22l12 12v38a2 2 0 0 1-2 2H16a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/><path d="M22 28h20M22 36h20M22 44h14"/><path d="M38 6v12h12"/>'),
 marca:S('<rect x="8" y="12" width="48" height="40" rx="5"/><circle cx="44" cy="22" r="5" fill="#fff"/><path d="M8 44l14-12 10 8 8-6 16 12"/>'),
 nicho:S('<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="13"/><path d="M32 4v12M32 48v12M4 32h12M48 32h12"/>'),
 alvo:S('<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="14"/><circle cx="32" cy="32" r="4" fill="#fff"/>')
};
const ic=n=>(n&&n.startsWith&&n.startsWith('logo:'))?`<img src="${src(n.slice(5))}" style="width:100%;height:100%;object-fit:cover;border-radius:24%">`:(n&&n.startsWith&&n.startsWith('img:'))?`<img src="${src(n.slice(4))}" style="width:66%;height:66%;object-fit:contain">`:(n&&n.startsWith&&n.startsWith('txt:'))?`<svg viewBox="0 0 64 64"><text x="32" y="43" text-anchor="middle" font-family="Inter Display,Inter" font-weight="800" font-size="${n.length>7?20:30}" fill="#fff">${n.slice(4)}</text></svg>`:ICON[n]||(n&&/\.(png|jpe?g|webp|svg)$/i.test(n)?`<img src="${BASE+n}" style="width:100%;height:100%;object-fit:contain">`:ICON.estrela);
const src=s=>s?(/^(data:|https?:|\/)/.test(s)?s:BASE+s):'';

/* ---------- helpers de DOM e entrada de elementos (EL-xx) ---------- */
function mk(tag,cls,st,html){const e=document.createElement(tag);if(cls)e.className=cls;if(st)Object.assign(e.style,st);if(html!=null)e.innerHTML=html;return e}
function place(e,x,y,w,h){e.style.left=x+'px';e.style.top=y+'px';if(w!=null)e.style.width=w+'px';if(h!=null)e.style.height=h+'px';return e}
// aplica animação de entrada/saída em cima da transformação-base do elemento
function anim(e,lt,ini,tipo='sobe',dur=.55,saida=null){
 dur*=CFG.animK;const k=P(lt,ini,dur),base=e._base||'';let tf='',op=1,bl=0;
 switch(tipo){
  case 'sobe':{const q=EZ.sai(k);tf=`translateY(${(1-q)*70}px)`;op=cl(k*2.2);bl=(1-q)*14;break}
  case 'blur':{const q=EZ.sai(k);tf=`scale(${lerp(1.12,1,q)})`;op=cl(k*1.8);bl=(1-q)*26;break}
  case 'pop':{const q=EZ.mola(k);tf=`scale(${lerp(.55,1,q)})`;op=cl(k*3);break}
  case 'baixo':{const q=EZ.aula(k);tf=`translateY(${(1-q)*900}px)`;break}
  case 'direita':{const q=EZ.aula(k);tf=`translateX(${(1-q)*1100}px)`;op=cl(k*3);break}
  case 'esquerda':{const q=EZ.aula(k);tf=`translateX(${-(1-q)*1100}px)`;op=cl(k*3);break}
  case 'zoom':{const q=EZ.sai(k);tf=`scale(${lerp(.7,1,q)})`;op=cl(k*2);bl=(1-q)*10;break}
  case 'seta':{const q=EZ.aula(k);tf=`translateX(${-(1-q)*70}px)`;op=cl(k*2.5);break}
  case 'nada':break;
  default:if(ANX[tipo]){const r=ANX[tipo](k,e);tf=r.tf||'';op=r.op??1;bl=r.bl||0}
 }
 if(saida){const s=P(lt,saida[0],saida[1]||.4),q=EZ.entra(s);if(s>0){op*=1-s;bl+=q*18;tf+=` scale(${1+q*.08})`}}
 if(e._flut!==false&&k>=1){const ph=(e._ph??=((parseFloat(e.style.left)||0)*.013+(parseFloat(e.style.top)||0)*.029)%6.28);const tt=lt-ini-dur;tf+=` translateY(${Math.sin(tt*2.2+ph)*CFG.flut*Math.min(1,tt*2)}px) rotate(${Math.sin(tt*1.1+ph)*.5*Math.min(1,tt*2)}deg)`}
 e.style.transform=base+' '+tf;e.style.opacity=op;e.style.filter=bl>.3?`blur(${bl.toFixed(1)}px)`:'none';
}
// texto letra a letra (desfoque + subida), como o "PROBLEMA" de 0:09,9
function letras(e,txt){e.innerHTML='';const sp=[];for(const ch of txt){const s=mk('span',null,{display:'inline-block',whiteSpace:'pre'},ch===' '?'&nbsp;':ch);e.appendChild(s);sp.push(s)}return sp}
function animLetras(sp,lt,ini,stag=.028,dur=.45){sp.forEach((s,i)=>{const k=P(lt,ini+i*stag,dur),q=EZ.sai(k);s.style.opacity=cl(k*2);s.style.transform=`translateY(${(1-q)*40}px)`;s.style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'})}
// número que conta (CV-02) — formato pt-BR
function fmt(v,dec){const [i,d]=v.toFixed(dec).split('.');return i.replace(/\B(?=(\d{3})+(?!\d))/g,'.')+(d?','+d:'')}
function typed(txt,lt,ini,cps){const n=Math.floor(cl((lt-ini)*cps,0,txt.length));return [txt.slice(0,n),n>=txt.length]}

/* ---------- tipos de cena (L-xx) ---------- */
const T={};
const ANX={},TRX={};   // entradas e transições extras (edições, ex.: grid2)
const CFG={batGap:1.7,quadroEsc:1,deriva:.18,flut:20,batDur:.9,escala:1,respira:0,animK:1,trK:1}; // respira: balanço de mão contínuo depois do limite de quadro // ajustes de câmera por edição

// L01 Passo + título (com cartão opcional à esquerda)
T.titulo=c=>{const el=mk('div','cena');const img=c.img?place(mk('div','cartao',null,`<img src="${src(c.img)}">`),330,90,520,900):null;
 if(img)el.appendChild(img);
 const x=img?1020:0,al=img?'left':'center',w=img?820:W;
 const rot=place(mk('div','rotulo abs',{textAlign:al}),x,img?250:360,w);rot.textContent=c.rotulo||'';
 const tit=place(mk('div','titulo abs',{textAlign:al}),x,img?320:430,w);const sp=letras(tit,c.titulo||'');
 const sub=c.sub?place(mk('div','legenda-s abs',{textAlign:al,fontSize:'36px'}),x,img?500:620,w):null;if(sub){sub.textContent=c.sub;el.appendChild(sub)}
 el.append(rot,tit);
 return {el,upd(lt){if(img)anim(img,lt,0,'baixo',.75);anim(rot,lt,.08,'sobe');animLetras(sp,lt,.16);if(sub)anim(sub,lt,.5,'sobe')}}};

// L02 Palavra gigante (impacto)
T.palavra=c=>{const el=mk('div','cena');const p=place(mk('div','abs',{fontWeight:800,fontSize:(c.tam||230)+'px',letterSpacing:'-4px',textAlign:'center',lineHeight:1,color:c.cor||'#fff',textShadow:'0 14px 50px rgba(0,10,60,.45)'}),0,c.y??400,W);
 const sp=letras(p,c.texto||'');el.appendChild(p);const sub=c.sub?place(mk('div','rotulo abs',{textAlign:'center'}),0,(c.y??400)+(c.tam||230)+30,W):null;if(sub){sub.textContent=c.sub;el.appendChild(sub)}
 return {el,upd(lt){animLetras(sp,lt,.05,.035,.5);if(sub)anim(sub,lt,.45,'sobe')}}};

// L03 Chat (caixa de prompt sendo digitada)
T.chat=c=>{const el=mk('div','cena');const w=c.w||1180,x=(W-w)/2,y=c.y||400;
 const cab=place(mk('div','chat-cab',null,`<span style="width:62px;height:62px;display:inline-block">${ic(c.icone||'claude')}</span><span>${c.nome||'Claude'}</span>`),0,y-120,W);cab.style.justifyContent='center';
 const box=place(mk('div','chat-caixa'),x,y,w);
 const an=c.anexos?mk('div','chat-anexos',null,c.anexos.map(a=>`<div><img src="${src(a)}"></div>`).join('')):null;if(an)box.appendChild(an);
 const tx=mk('div','chat-texto');box.appendChild(tx);
 const env=mk('div','chat-enviar',null,`<svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" stroke="#111" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>`);
 const rod=mk('div','chat-rodape',null,`<span class="mais">+</span><span>${c.modelo||'Opus 5.5'} ⌄</span><span style="opacity:.7">🎙</span>`);rod.appendChild(env);box.appendChild(rod);
 el.append(cab,box);const ini=c.inicio??.45,cps=c.cps||42,txt=c.texto||'';const fimDig=ini+txt.length/cps;const tEnv=c.enviar===true?fimDig+.35:(typeof c.enviar==='number'?c.enviar:null);
 return {el,upd(lt){anim(cab,lt,0,'sobe');anim(box,lt,.06,'zoom',.6);
  const [s,done]=typed(txt,lt,ini,cps);const blink=(done&&Math.floor(lt*2.2)%2)?0:1;tx.innerHTML=s.replace(/</g,'&lt;')+`<span class="caret" style="opacity:${blink}"></span>`;
  if(tEnv!=null){const k=P(lt,tEnv,.55),q=EZ.entra(k);env.style.transform=`translateY(${-q*420}px) scale(${1+q*.2})`;env.style.boxShadow=k>0?`0 0 ${40*q}px ${16*q}px rgba(150,200,255,.7)`:'none';
   const k2=P(lt,tEnv+.25,.45);if(k2>0){box.style.opacity=1-k2;box.style.filter=`blur(${k2*20}px)`;cab.style.opacity=1-k2}}}}};

// L04 Números lado a lado (Frame / Tempo / Escala) com régua
T.numeros=c=>{const el=mk('div','cena');const it=c.itens||[];const n=it.length,cw=W/(n+.6),x0=(W-cw*n)/2;const nums=[],labs=[];
 it.forEach((o,i)=>{const l=place(mk('div','rotulo abs',{textAlign:'center'}),x0+i*cw,c.y??400,cw);l.textContent=o.rotulo||'';const v=place(mk('div','numero abs',{textAlign:'center',fontSize:(o.tam||150)+'px'}),x0+i*cw,(c.y??400)+70,cw);el.append(l,v);nums.push(v);labs.push(l)});
 let reg=null,cheio,bola;if(c.regua!==false){reg=place(mk('div','regua'),220,(c.y??400)+330,1480);for(let i=0;i<=60;i++){reg.appendChild(place(mk('div','t',{height:(i%5?14:30)+'px'}),i*1480/60,null))}
  reg.appendChild(mk('div','trilho'));cheio=mk('div','cheio');bola=mk('div','bola');reg.append(cheio,bola);el.appendChild(reg)}
 const d=c.dur||2.2,ini=c.inicio??.3;
 return {el,upd(lt){const k=EZ.suave(P(lt,ini,d));labs.forEach((l,i)=>anim(l,lt,i*.07,'sobe'));nums.forEach((v,i)=>{const o=it[i];anim(v,lt,.06+i*.07,'blur');const val=o.ate!=null?lerp(o.de||0,o.ate,k):0;v.textContent=(o.valor!=null?o.valor:fmt(val,o.dec||0))+(o.suf||'')});
  if(reg){anim(reg,lt,.2,'sobe');cheio.style.width=(k*100)+'%';bola.style.left=(k*100)+'%'}}}};

// L05 Número grande (10x → 15x) com ícone/imagem à esquerda
T.numero=c=>{const el=mk('div','cena');const hasL=c.icone||c.img;const L=hasL?(c.img?place(mk('div','cartao',null,`<img src="${src(c.img)}">`),260,200,520,680):place(mk('div','bloco',null,ic(c.icone)),240,280,440,440)):null;if(L)el.appendChild(L);
 const cx=hasL?860:0,cw=hasL?900:W;
 const mask=place(mk('div','abs',{overflow:'hidden',height:'260px'}),cx,380,cw);const v1=place(mk('div','numero abs',{textAlign:'center',width:'100%'}),0,20);mask.appendChild(v1);
 const v2=place(mk('div','numero abs',{textAlign:'center',width:'100%'}),0,20);mask.appendChild(v2);if(c.cor){v1.style.color=c.cor;v2.style.color=c.cor;v1.style.webkitTextFillColor=c.cor;v2.style.webkitTextFillColor=c.cor}
 const ac=place(mk('div','rotulo abs',{textAlign:'center',color:'var(--rotulo)',fontSize:'40px'}),cx,330,cw);ac.textContent=c.acima||'';
 const ab=place(mk('div','legenda abs',{fontSize:'52px'}),cx,650,cw);ab.textContent=c.abaixo||'';
 const lb=hasL?place(mk('div','legenda-s abs',{textAlign:'center',fontSize:'40px'}),hasL?230:0,900,560):null;if(lb){lb.textContent=c.rotulo||'';el.appendChild(lb)}
 el.append(mask,ac,ab);const tr=c.troca||[];
 return {el,upd(lt){if(L)anim(L,lt,0,c.img?'baixo':'pop',.7);if(lb)anim(lb,lt,.3,'sobe');
  // contagem opcional
  let cur=c.valor||'',prev=null,kk=1;if(c.ate!=null){const k=EZ.sai(P(lt,.25,c.dur||.9));cur=(c.pre||'')+fmt(lerp(c.de||0,c.ate,k),c.dec||0)+(c.suf||'')}
  for(const o of tr){if(lt>=o.em){prev=cur;cur=o.valor;kk=EZ.aula(P(lt,o.em,.5))}}
  v1.textContent=prev??'';v2.textContent=cur;const e=P(lt,.15,.5),q=EZ.aula(e);
  if(prev!=null){v1.style.transform=`translateY(${-kk*260}px)`;v2.style.transform=`translateY(${(1-kk)*260}px)`;v1.style.opacity=1}else{v1.style.opacity=0;v2.style.transform=`translateX(${(1-q)*700}px)`}
  anim(ac,lt,tr.length?tr[0].em+.15:.4,'sobe');anim(ab,lt,tr.length?tr[0].em+.3:.55,'sobe')}}};

// L06 Cartões (leque 3D, linha ou carrossel) — vídeos/imagens dos projetos
T.cartoes=c=>{const el=mk('div','cena',{perspective:'1600px'});const imgs=c.imgs||[],n=imgs.length,cw=c.cw||(n>4?320:400),ch=c.ch||Math.round(cw*16/9*.92);const gap=c.gap||40,modo=c.modo||'leque';
 const tot=n*cw+(n-1)*gap,x0=(W-tot)/2,y=c.y??(H-ch)/2-30;const cards=[],legs=[];
 imgs.forEach((s,i)=>{const e=place(mk('div','cartao',null,`<img src="${src(s)}">${c.textos&&c.textos[i]?`<div class="leg">${c.textos[i]}</div>`:''}`),x0+i*(cw+gap),y,cw,ch);el.appendChild(e);cards.push(e);
  if(c.legendas){const l=place(mk('div','legenda abs'),x0+i*(cw+gap)-40,y+ch+26,cw+80);l.textContent=c.legendas[i]||'';el.appendChild(l);legs.push(l)}});
 const sel=c.selos||[];const selos=sel.map((s,i)=>{if(!s)return null;const b=place(mk('div',s==='ok'?'selo-ok':'selo-x',null,ic(s==='ok'?'ok':'x')),x0+i*(cw+gap)+cw-50,y-14);el.appendChild(b);return b});
 return {el,upd(lt){cards.forEach((e,i)=>{const mid=(n-1)/2,off=i-mid;let base='';
   if(modo==='leque'){base=`rotateY(${-off*9}deg) translateZ(${-Math.abs(off)*60}px)`}
   if(modo==='carrossel'){const v=EZ.suave(P(lt,0,c.dur||4));base=`translateX(${-v*(c.desloca||420)}px) rotateY(${-off*6}deg)`}
   e._base=base;anim(e,lt,i*.08,'baixo',.7);
   if(c.destaque!=null&&lt>(c.emDestaque||1.2)){const k=EZ.sai(P(lt,c.emDestaque||1.2,.5));const isD=i===c.destaque;e.style.transform+=` scale(${isD?1+.1*k:1-.06*k})`;e.style.opacity=isD?1:1-.55*k}});
  legs.forEach((l,i)=>anim(l,lt,.35+i*.08,'sobe'));selos.forEach((b,i)=>b&&anim(b,lt,(c.emSelos||.9)+i*.12,'pop',.45))}}};

// L07 Ícones em blocos de vidro com rótulos (e setas opcionais)
T.icones=c=>{const el=mk('div','cena');const it=c.itens||[],n=it.length,sz=c.tam||240,gap=c.gap||(c.setas?150:90);const tot=n*sz+(n-1)*gap,x0=(W-tot)/2,y=c.y??380;const bl=[],lb=[],ar=[];
 it.forEach((o,i)=>{const b=place(mk('div','bloco',null,ic(o.icone)),x0+i*(sz+gap),y,sz,sz);el.appendChild(b);bl.push(b);
  const l=place(mk('div','legenda abs'),x0+i*(sz+gap)-60,y+sz+30,sz+120);l.textContent=o.rotulo||'';el.appendChild(l);lb.push(l);
  if(o.selo){const sb=place(mk('div',o.selo==='ok'?'selo-ok':'selo-x',null,ic(o.selo==='ok'?'ok':'x')),x0+i*(sz+gap)+sz-46,y-18);sb._t=o.emSelo??null;el.appendChild(sb);(b._selos=[]).push(sb)}
  if(o.sub){const sl=place(mk('div','legenda-s abs',{textAlign:'center'}),x0+i*(sz+gap)-60,y+sz+78,sz+120);sl.textContent=o.sub;el.appendChild(sl);(l._subs=[]).push(sl)}
  if(c.setas&&i<n-1){const a=place(mk('div','abs',{opacity:.85},ic('seta')),x0+i*(sz+gap)+sz+gap/2-40,y+sz/2-40,80,80);el.appendChild(a);ar.push(a)}});
 const tit=c.titulo?place(mk('div','titulo-m abs',{textAlign:'center'}),0,y-170,W):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');const st=c.stagger||.14;bl.forEach((b,i)=>{const t0=(c.em&&c.em[i]!=null?c.em[i]:.1+i*st);anim(b,lt,t0,'pop',.5);(b._selos||[]).forEach(sb=>anim(sb,lt,sb._t??t0+.6,'pop',.45))});lb.forEach((l,i)=>{const t0=(c.em&&c.em[i]!=null?c.em[i]:.1+i*st)+.12;anim(l,lt,t0,'sobe');(l._subs||[]).forEach(x=>anim(x,lt,t0+.1,'sobe'))});ar.forEach((a,i)=>anim(a,lt,(c.em&&c.em[i+1]!=null?c.em[i+1]-.1:.2+(i+1)*st),'sobe'))}}};

// L08 Janela de app/terminal com código digitado
T.janela=c=>{const el=mk('div','cena');const w=c.w||1240,h=c.h||640,x=c.x??(W-w)/2,y=c.y??(H-h)/2;
 const jan=place(mk('div','janela',null,`<div class="barra"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span style="margin-left:18px">${c.titulo||''}</span></div>`),x,y,w,h);
 const corpo=mk('div','corpo');if(c.fonte)corpo.style.fontSize=c.fonte+'px';jan.appendChild(corpo);el.appendChild(jan);
 const L=c.linhas||[],cps=c.cps||70,ini=c.inicio??.5;const plain=L.map(l=>l.replace(/<[^>]+>/g,''));const tot=plain.reduce((a,b)=>a+b.length,0);
 return {el,upd(lt){anim(jan,lt,0,c.entrada||'zoom',.6);let n=Math.floor(cl((lt-ini)*cps,0,tot));let out='';
  for(let i=0;i<L.length;i++){const p=plain[i];const num=c.numeros!==false?`<span class="n">${i+1}</span>`:'';if(n<=0)break;
   if(n>=p.length){out+=num+L[i]+'\n';n-=p.length}else{out+=num+p.slice(0,n).replace(/</g,'&lt;')+'<span class="caret" style="height:32px"></span>\n';n=0;break}}
  corpo.innerHTML=out}}};

// L09 Lista numerada (ex.: 10 ideias)
T.lista=c=>{const el=mk('div','cena');const it=c.itens||[],cols=c.colunas||(it.length>5?2:1),rows=Math.ceil(it.length/cols),iw=cols>1?700:1000,ih=84,gx=40;
 const x0=(W-(cols*iw+(cols-1)*gx))/2,y0=c.y??(H-rows*(ih+18))/2+40;
 const tit=c.titulo?place(mk('div','vidro abs',{padding:'22px 34px',fontSize:'36px',fontWeight:600,lineHeight:1.3}),x0,y0-160,cols*iw+(cols-1)*gx):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 const items=it.map((s,i)=>{const col=Math.floor(i/rows),r=i%rows;const e=place(mk('div','item',null,`<b>${String(i+1).padStart(2,'0')}</b><span>${s}</span>`),x0+col*(iw+gx),y0+r*(ih+18),iw);el.appendChild(e);return e});
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');items.forEach((e,i)=>anim(e,lt,(c.em&&c.em[i]!=null?c.em[i]:.25+i*(c.stagger||.09)),'sobe',.5))}}};

// L10 Comparação A × B
T.compara=c=>{const el=mk('div','cena');const cw=c.cw||(c.a&&c.a.img?470:520),ch=c.ch||(c.a&&c.a.img?760:560),gap=c.gap||300,x0=(W-(2*cw+gap))/2,y=c.y??(c.a&&c.a.img?170:280);
 const mkc=(o,i)=>{const e=o.img?place(mk('div','cartao',null,`<img src="${src(o.img)}">`),x0+i*(cw+gap),y,cw,ch):place(mk('div','bloco',{flexDirection:'column'},`<div style="width:62%;height:42%">${ic(o.icone)}</div>${o.texto?`<div style="font-size:40px;font-weight:700;margin-top:30px;text-align:center;padding:0 24px;line-height:1.2">${o.texto}</div>`:''}`),x0+i*(cw+gap),y,cw,ch);const l=place(mk('div','legenda abs'),x0+i*(cw+gap),y-64,cw);l.textContent=o.rotulo||'';
  const t=o.tag?place(mk('div','abs',{background:'rgba(10,14,30,.85)',borderRadius:'40px',padding:'10px 26px',fontWeight:700,fontSize:'30px',border:'1.5px solid rgba(255,255,255,.2)'},o.tag),x0+i*(cw+gap)+cw/2-90,y+ch-90):null;el.append(e,l);if(t)el.appendChild(t);return [e,l,t]};
 const A=mkc(c.a||{},0),B=mkc(c.b||{},1);const mid=place(mk('div','abs',{textAlign:'center'}),x0+cw,y+ch/2-90,gap);mid.innerHTML=`<div class="numero" style="font-size:96px">${c.meio||'×'}</div><div class="legenda-s">${c.meioSub||''}</div>`;el.appendChild(mid);
 return {el,upd(lt){anim(A[0],lt,0,'baixo',.7);anim(B[0],lt,.1,'baixo',.7);anim(A[1],lt,.3,'sobe');anim(B[1],lt,.38,'sobe');if(A[2])anim(A[2],lt,.5,'pop');if(B[2])anim(B[2],lt,.58,'pop');anim(mid,lt,.55,'blur')}}};

// L11 Imagem/vídeo grande + frase ao lado (+ lupa opcional)
T.imagem=c=>{const el=mk('div','cena');const cw=c.cw||520,ch=c.ch||900,lado=c.lado||(c.texto?'esquerda':'centro');const x=lado==='centro'?(W-cw)/2:300,y=(H-ch)/2;
 const card=place(mk('div','cartao',null,`<img src="${src(c.img)}">${c.leg?`<div class="leg">${c.leg}</div>`:''}`),x,y,cw,ch);el.appendChild(card);
 let tx=null,sp=null;if(c.texto){tx=place(mk('div','titulo-m abs',{fontSize:(c.tamTexto||80)+'px'}),x+cw+130,y+ch/2-130,W-(x+cw+130)-120);sp=letras(tx,c.texto);el.appendChild(tx)}
 const leg=c.legenda?place(mk('div','legenda abs'),x-40,y+ch+20,cw+80):null;if(leg){leg.textContent=c.legenda;el.appendChild(leg)}
 let lupa=null;if(c.lupa){const L=c.lupa,r=L.r||130;lupa=place(mk('div','lupa'),x+L.x*cw-r,y+L.y*ch-r,2*r,2*r);lupa.style.backgroundImage=`url("${src(c.img)}")`;const z=L.zoom||2.2;lupa.style.backgroundSize=`${cw*z}px ${ch*z}px`;lupa.style.backgroundPosition=`${-(L.x*cw*z-r)}px ${-(L.y*ch*z-r)}px`;el.appendChild(lupa)}
 return {el,upd(lt){anim(card,lt,0,c.entrada||'baixo',.7);if(sp)animLetras(sp,lt,.35,.018,.45);if(leg)anim(leg,lt,.4,'sobe');if(lupa)anim(lupa,lt,c.lupa.em??1,'pop',.5);
  const k=EZ.suave(P(lt,.6,Math.max(1,(c._dur||4)-.6)));card.style.transform+=` scale(${1+k*.025})`}}};

// L12 Pasta recebendo arquivos
T.pasta=c=>{const el=mk('div','cena');const sz=c.tam||420,x=(W-sz)/2,y=c.y??300;
 const p=place(mk('div','abs',null,`<svg viewBox="0 0 100 80"><defs><linearGradient id="gp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc0ff"/><stop offset="1" stop-color="#2f7be8"/></linearGradient></defs><path d="M4 12a4 4 0 0 1 4-4h26l8 8h50a4 4 0 0 1 4 4v52a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z" fill="#2a6fd6"/><path d="M4 26a4 4 0 0 1 4-4h84a4 4 0 0 1 4 4v46a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z" fill="url(#gp)"/></svg>`),x,y,sz,sz*.8);
 const lab=place(mk('div','legenda abs',{fontSize:'40px'}),0,y+sz*.8+30,W);lab.textContent=c.rotulo||'';
 const files=(c.arquivos||[]).map((f,i)=>{const e=place(mk('div','vidro abs',{padding:'14px 20px',fontSize:'26px',fontWeight:600,display:'flex',gap:'12px',alignItems:'center',borderRadius:'18px'},`<span style="width:34px;height:34px;display:inline-block">${ic(f.icone||'arquivo')}</span>${f.nome||f}`),W/2-150+(i-((c.arquivos.length-1)/2))*60,y-40);el.appendChild(e);return e});
 el.append(p,lab);
 return {el,upd(lt){anim(p,lt,0,'pop',.55);anim(lab,lt,.2,'sobe');files.forEach((f,i)=>{const t0=.5+i*.32,k=P(lt,t0,.6),q=EZ.aula(k);f.style.opacity=k<=0?0:(k<.85?1:1-(k-.85)/.15);f.style.transform=`translateY(${-260+q*360}px) scale(${1-q*.45}) rotate(${(1-q)*(i%2?6:-6)}deg)`;
   if(k>.8){const b=P(lt,t0+.5,.25);p.style.transform=`scale(${1+.05*Math.sin(b*Math.PI)})`}})}}};

// L13 Linha do tempo (película) com contador
T.tempo=c=>{const el=mk('div','cena');const imgs=c.imgs||[],w=c.w||1320,h=c.h||150,x=(W-w)/2,y=c.y??520;
 const strip=place(mk('div','abs',{display:'flex',borderRadius:'14px',overflow:'hidden',boxShadow:'0 20px 60px rgba(0,8,40,.5)'}),x,y,w,h);
 imgs.forEach(s=>strip.appendChild(mk('div',null,{flex:'1',height:'100%',background:`url("${src(s)}") center/cover`,borderRight:'2px solid rgba(0,0,0,.4)'})));
 const sombra=place(mk('div','abs',{background:'rgba(5,10,30,.72)'}),x,y,w,h);const luz=place(mk('div','abs',{width:'6px',background:'#fff',boxShadow:'0 0 30px 10px rgba(255,200,120,.8)'}),x,y-10,null,h+20);
 const top=place(mk('div','legenda-s abs',{textAlign:'center'}),0,y-210,W);top.textContent=c.topo||'';const big=place(mk('div','numero abs',{textAlign:'center',fontSize:'120px'}),0,y-170,W);
 const cnt=place(mk('div','legenda-s abs',{textAlign:'left'}),x,y+h+26,400);el.append(strip,sombra,luz,top,big,cnt);const d=c.dur||2.5,ini=c.inicio??.4,frac=c.ate??1;
 return {el,upd(lt){anim(strip,lt,0,'sobe');anim(top,lt,.05,'sobe');anim(big,lt,.1,'blur');const k=EZ.suave(P(lt,ini,d))*frac;sombra.style.left=(x+k*w)+'px';sombra.style.width=((1-k)*w)+'px';luz.style.left=(x+k*w-3)+'px';luz.style.opacity=lt>ini?1:0;
  big.textContent=c.valor||'';if(c.total)cnt.textContent=`${Math.round(k*c.total)} / ${c.total}`}}};

// L14 Logo/marca no centro com anéis de brilho
T.logo=c=>{const el=mk('div','cena');const sz=c.tam||300;const g=place(mk('div','abs',{borderRadius:'50%',border:'2px solid rgba(255,190,90,.3)'}),(W-sz*2.2)/2,(H-sz*2.2)/2-60,sz*2.2,sz*2.2);
 const g2=place(mk('div','abs',{borderRadius:'50%',border:'2px solid rgba(255,190,90,.16)'}),(W-sz*3.2)/2,(H-sz*3.2)/2-60,sz*3.2,sz*3.2);
 const b=place(mk('div',c.vidro===false?'abs':'bloco',null,ic(c.icone||'claude')),(W-sz)/2,(H-sz)/2-90,sz,sz);
 const n=place(mk('div','titulo-m abs',{textAlign:'center'}),0,(H+sz)/2-40,W);n.textContent=c.nome||'';const s=c.sub?place(mk('div','legenda-s abs',{textAlign:'center',fontSize:'34px'}),0,(H+sz)/2+50,W):null;if(s){s.textContent=c.sub;el.appendChild(s)}
 el.append(g2,g,b,n);
 return {el,upd(lt){anim(b,lt,0,'pop',.6);anim(n,lt,.18,'sobe');if(s)anim(s,lt,.3,'sobe');[g,g2].forEach((e,i)=>{const k=P(lt,.1+i*.12,1.2);e.style.opacity=(1-k)*.9;e.style.transform=`scale(${.6+EZ.sai(k)*.6})`})}}};

// L15 Fluxo: passos conectados (A → B → C) em pílulas de vidro
T.fluxo=c=>{const el=mk('div','cena');const it=c.itens||[];const n=it.length,iw=c.iw||400,gap=120,tot=n*iw+(n-1)*gap,x0=(W-tot)/2,y=c.y??470;const ps=[],as=[];
 it.forEach((o,i)=>{const e=place(mk('div','vidro abs',{padding:'26px 30px',display:'flex',alignItems:'center',gap:'18px',fontSize:'34px',fontWeight:600}),x0+i*(iw+gap),y,iw);e.innerHTML=`<span style="width:56px;height:56px;flex:none">${ic(o.icone||'estrela')}</span><span>${o.rotulo||o}</span>`;el.appendChild(e);ps.push(e);
  if(i<n-1){const a=place(mk('div','abs',null,ic('seta')),x0+i*(iw+gap)+iw+20,y+22,80,80);el.appendChild(a);as.push(a)}});
 const tit=c.titulo?place(mk('div','titulo-m abs',{textAlign:'center'}),0,y-200,W):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');ps.forEach((p,i)=>anim(p,lt,(c.em&&c.em[i]!=null?c.em[i]:.15+i*.35),'sobe'));as.forEach((a,i)=>anim(a,lt,(c.em&&c.em[i+1]!=null?c.em[i+1]-.12:.35+i*.35),'seta',.4))}}};

// L16 Checklist (itens marcando ✓)
T.checklist=c=>{const el=mk('div','cena');const it=c.itens||[],x=c.x??560,y0=c.y??(H-it.length*110)/2;
 const tit=c.titulo?place(mk('div','titulo-m abs'),x,y0-140,1000):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 const rows=it.map((s,i)=>{const r=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'26px',fontSize:'46px',fontWeight:600}),x,y0+i*110,1100);r.innerHTML=`<span class="ck" style="width:58px;height:58px;border-radius:50%;border:3px solid rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center;flex:none"></span><span>${s}</span>`;el.appendChild(r);return r});
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');rows.forEach((r,i)=>{const t0=(c.em&&c.em[i]!=null)?c.em[i]:.25+i*.4;anim(r,lt,t0,'sobe');const ck=r.firstChild,k=P(lt,t0+.35,.3);ck.style.background=k>0?`rgba(46,160,67,${k})`:'transparent';ck.style.borderColor=k>0?'#2ea043':'rgba(255,255,255,.55)';ck.innerHTML=k>0?`<span style="width:36px;height:36px;transform:scale(${EZ.mola(k)})">${ic('ok')}</span>`:''})}}};

// L17 Resultados de busca (vídeos com views), ordenados e com destaque
T.resultados=c=>{const el=mk('div','cena');const it=c.itens||[],w=c.w||1300,x=(W-w)/2,rh=150,y0=c.y??(H-it.length*(rh+22))/2+50;
 const bus=place(mk('div','vidro abs',{padding:'20px 30px',fontSize:'34px',fontWeight:600,display:'flex',gap:'18px',alignItems:'center',borderRadius:'60px'}),x+150,y0-120,w-300);bus.innerHTML=`<span style="width:44px;height:44px;flex:none">${ic('lupa')}</span><span class="q"></span>`;el.appendChild(bus);const q=bus.querySelector('.q');
 const rows=it.map((o,i)=>{const r=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'30px',background:'rgba(22,15,8,.84)',border:'1.5px solid rgba(255,190,100,.2)',borderRadius:'24px',padding:'14px'}),x,y0+i*(rh+22),w,rh);
  r.innerHTML=`<div style="width:216px;height:122px;border-radius:14px;flex:none;background:linear-gradient(135deg,${o.cor||'#1f8f4e'},#0b2a18);display:flex;align-items:center;justify-content:center;position:relative"><span style="width:64px;height:64px">${ic(o.icone||'bola')}</span><span style="position:absolute;right:8px;bottom:6px;font-size:20px;background:rgba(0,0,0,.75);padding:2px 8px;border-radius:6px;font-weight:600">${o.dur||'12:04'}</span></div><div style="flex:1"><div style="font-size:36px;font-weight:700">${o.titulo}</div><div style="font-size:28px;color:var(--rotulo);margin-top:8px">${o.canal||''}</div></div><div class="v" style="font-size:54px;font-weight:800;min-width:300px;text-align:right;padding-right:20px;font-variant-numeric:tabular-nums"></div>`;el.appendChild(r);return r});
 return {el,upd(lt){anim(bus,lt,0,'sobe');const [s]=typed(c.busca||'',lt,.25,40);q.textContent=s;
  rows.forEach((r,i)=>{const o=it[i],t0=(c.em&&c.em[i]!=null)?c.em[i]:.6+i*.25;anim(r,lt,t0,'sobe');const k=EZ.sai(P(lt,t0+.2,.8));const v=r.querySelector('.v');v.textContent=o.views!=null?fmt(o.views*k,o.dec??1)+' '+(o.un||'mi'):'';
   if(c.destaque===i&&lt>(c.emDestaque??2)){const d=EZ.sai(P(lt,c.emDestaque??2,.4));r.style.borderColor=`rgba(46,200,90,${d})`;r.style.boxShadow=`0 0 ${40*d}px rgba(46,200,90,${.5*d})`}})}}};

/* ---------- L18–L23 telas de app: a aula "entra" no YouTube, no Google, no editor, no Claude ----------
   Tudo acontece dentro de uma janela de navegador: digitação, cursor clicando, resultados entrando,
   e a câmera aproximando no que importa (foco), como gravação de tela editada. Tempos em s da cena. */
const WX=150,WY=66,WW=1620,WH=948;
const BOLA='<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#fff" stroke="#111" stroke-width="3"/><path d="M32 19l11 8-4 13H25l-4-13z" fill="#111"/><path d="M32 19V5M43 27l13-5M39 40l8 12M25 40l-8 12M21 27L8 22" stroke="#111" stroke-width="3"/></svg>';
const SETA_V='<svg viewBox="0 0 64 64"><path d="M10 54L48 16M48 16H22M48 16v26" stroke="#ff2a2a" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 54L48 16M48 16H22M48 16v26" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".0"/></svg>';
const YTLOGO='<svg viewBox="0 0 64 64" style="width:44px;height:44px"><rect x="4" y="14" width="56" height="38" rx="11" fill="#ff1f1f"/><path d="M27 24l15 9-15 9z" fill="#fff"/></svg>';
const LUPA='<svg viewBox="0 0 24 24" style="width:26px;height:26px"><circle cx="10.5" cy="10.5" r="6.5" stroke="#ddd" stroke-width="2" fill="none"/><path d="M15.5 15.5L21 21" stroke="#ddd" stroke-width="2" stroke-linecap="round"/></svg>';
// capa de vídeo desenhada (sem imagem de terceiros): campo, estádio à noite, cores; ou foto dos projetos
// trechos de vídeo do usuário (cerebro-aula/videos-usuario/*.mp4): quadros em _quadros/ (clipe_quadros.py), 15 q/s
const VQ_FPS=15,VQ_N=90;const vq=(v,i)=>'videos-usuario/_quadros/'+v.replace(/^videos-usuario\//,'').replace(/\.mp4$/,'')+'/'+String(i+1).padStart(3,'0')+'.jpg';
function capa(o,fs){o=o||{};const e=o.estilo||(o.img||o.video?'img':'campo');let bg;
 if(o.video)bg=`<img data-v="${o.video}" data-t0="${o.t0||0}" src="${src(vq(o.video,0))}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`;
 else if(o.img)bg=`<img src="${src(o.img)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`;
 else if(e==='campo')bg=`<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#1d8a38 0 11%,#25a145 11% 22%)"></div><div style="position:absolute;left:50%;top:50%;width:34%;height:60%;border:.1em solid rgba(255,255,255,.75);border-radius:50%;transform:translate(-50%,-50%)"></div><div style="position:absolute;left:50%;top:0;bottom:0;border-left:.1em solid rgba(255,255,255,.75)"></div><div style="position:absolute;inset:0;background:radial-gradient(circle at 70% 15%,rgba(255,255,255,.28),transparent 50%),linear-gradient(0deg,rgba(0,0,0,.6),transparent 60%)"></div>`;
 else if(e==='noite')bg=`<div style="position:absolute;inset:0;background:radial-gradient(circle at 18% 8%,#fffbe0 0 2.5%,rgba(255,250,210,.5) 6%,transparent 20%),radial-gradient(circle at 82% 8%,#fffbe0 0 2.5%,rgba(255,250,210,.5) 6%,transparent 20%),linear-gradient(180deg,#081230 0%,#1b3a7a 52%,#1f8a3c 53%,#0f4f24 100%)"></div><div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.65),transparent 60%)"></div>`;
 else{const k={vermelho:['#ff2d3a','#4a040c'],roxo:['#8b5cf6','#1e0a4a'],azul:['#2f80ff','#06173f'],laranja:['#ffb020','#6a2304'],preto:['#3a3a3a','#050505'],verde:['#22c55e','#052e14']}[e]||['#2f80ff','#06173f'];
  bg=`<div style="position:absolute;inset:0;background:radial-gradient(circle at 72% 30%,${k[0]},${k[1]} 78%)"></div>`}
 const bola=(!o.img&&!o.video&&!o.num&&o.bola!==false)?`<div style="position:absolute;right:6%;top:10%;width:30%;aspect-ratio:1;transform:rotate(${o.rot??-14}deg);filter:drop-shadow(0 .1em .2em rgba(0,0,0,.5))">${BOLA}</div>`:'';
 const seta=o.seta?`<div style="position:absolute;left:40%;top:10%;width:22%;aspect-ratio:1;filter:drop-shadow(0 .05em .1em rgba(0,0,0,.6))">${SETA_V}</div>`:'';
 const num=o.num?`<div style="position:absolute;right:6%;top:9%;font-weight:900;font-size:1.6em;letter-spacing:-.03em;color:#ffe14a;-webkit-text-stroke:.06em #000;paint-order:stroke fill">${o.num}</div>`:'';
 const tx=o.txt?`<div style="position:absolute;left:6%;right:6%;bottom:17%;font-weight:900;font-size:${o.ts||1}em;line-height:.98;letter-spacing:-.02em;color:${o.cor||'#fff'};text-transform:uppercase;-webkit-text-stroke:.08em #000;paint-order:stroke fill">${o.txt}</div>`:'';
 return `<div style="position:absolute;inset:0;overflow:hidden;font-size:${fs}px;background:#111">${bg}${bola}${seta}${num}${tx}<span style="position:absolute;right:3%;bottom:4%;font-size:.4em;font-weight:600;background:rgba(0,0,0,.82);color:#fff;padding:.06em .32em;border-radius:.18em">${o.dur||'12:04'}</span></div>`}
const viewsTxt=v=>v>=1?fmt(v,1)+' mi':Math.round(v*1000)+' mil';
// janela de navegador com barra de endereço; filhos usam coordenadas da janela
function janelaApp(par,url,fundo){const w=place(mk('div','abs',{background:fundo||'#0f0f0f',borderRadius:'22px',overflow:'hidden',boxShadow:'0 40px 110px rgba(0,6,40,.65),0 0 0 1.5px rgba(255,255,255,.14)'}),WX,WY,WW,WH);
 const b=place(mk('div','abs',{background:'#202124',display:'flex',alignItems:'center',gap:'11px',padding:'0 22px'}),0,0,WW,52);
 b.innerHTML=`<i style="width:15px;height:15px;border-radius:50%;background:#ff5f57"></i><i style="width:15px;height:15px;border-radius:50%;background:#febc2e"></i><i style="width:15px;height:15px;border-radius:50%;background:#28c840"></i><div style="margin-left:28px;width:860px;height:34px;border-radius:17px;background:#35363a;color:#d5d5d5;font-size:20px;display:flex;align-items:center;padding:0 20px;font-weight:500;letter-spacing:-.2px">${url}</div>`;
 w.appendChild(b);par.appendChild(w);return w}
// câmera de tela (foco): [{t,x,y,s,d}] em coordenadas do palco
function focoCam(keys){const K=[{t:0,x:W/2,y:H/2,s:1},...(keys||[])].sort((a,b)=>a.t-b.t);
 return lt=>{let x=K[0].x,y=K[0].y,s=K[0].s;for(let i=1;i<K.length;i++){const b=K[i];if(lt<b.t)break;const k=EZ.aula(P(lt,b.t,b.d||.9));x=lerp(x,b.x,k);y=lerp(y,b.y,k);s=lerp(s,b.s,k)}
  return `translate(${W/2-s*x}px,${H/2-s*y}px) scale(${s})`}}
function cursorApp(par){const c=mk('div','abs',{width:'46px',height:'46px',zIndex:60});
 c.innerHTML=`<svg viewBox="0 0 24 24" style="width:100%;height:100%;filter:drop-shadow(0 3px 6px rgba(0,0,0,.55))"><path d="M4 2l16 11-7 1 4 8-3 1.5-4-8-5 5z" fill="#fff" stroke="#111" stroke-width="1.3" stroke-linejoin="round"/></svg><i style="position:absolute;left:-26px;top:-26px;width:52px;height:52px;border-radius:50%;border:3px solid rgba(255,255,255,.95);opacity:0"></i>`;par.appendChild(c);return c}
function moveCursor(cu,K,lt){if(!K.length||lt<K[0].t){cu.style.display='none';return}cu.style.display='block';let x=K[0].x,y=K[0].y;
 for(let i=1;i<K.length;i++){const d=K[i].d||.65,k=EZ.aula(P(lt,K[i].t-d,d));x=lerp(x,K[i].x,k);y=lerp(y,K[i].y,k)}
 cu.style.left=x+'px';cu.style.top=y+'px';cu.style.opacity=cl((lt-K[0].t)/.25);const ck=K.filter(k=>k.clique&&lt>=k.t&&lt<k.t+.5).pop();const r=cu.querySelector('i'),sv=cu.querySelector('svg');
 if(ck){const k=P(lt,ck.t,.5);r.style.opacity=1-k;r.style.transform=`scale(${.3+k*1.3})`;sv.style.transform=`scale(${1-.2*Math.sin(Math.min(1,k*3)*Math.PI)})`}else{r.style.opacity=0;sv.style.transform=''}}
// moldura comum: palco > câmera > janela (+ cursor e selo "Claude está navegando")
function tela(c,url,fundo){const el=mk('div','cena');const cam=mk('div','abs',{left:0,top:0,width:W+'px',height:H+'px',transformOrigin:'0 0'});el.appendChild(cam);
 const win=janelaApp(cam,url,fundo);win._flut=false;const cu=cursorApp(cam);let selo=null;
 if(c.agente){selo=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'14px',background:'rgba(20,20,22,.92)',border:'1.5px solid rgba(217,119,87,.7)',borderRadius:'40px',padding:'12px 26px 12px 16px',fontSize:'28px',fontWeight:600,zIndex:70,boxShadow:'0 14px 40px rgba(0,0,0,.45)'}),W/2-250,WY+WH-40);
  selo.innerHTML=`<span style="width:42px;height:42px">${ic('claude')}</span><span>${c.agente===true?'Claude está navegando…':c.agente}</span>`;el.appendChild(selo)}
 const cf=focoCam(c.foco);
 return {el,cam,win,cu,base(lt,K){cam.style.transform=cf(lt);anim(win,lt,0,'zoom',.6);win.style.transform+=' ';moveCursor(cu,K||[],lt);if(selo)anim(selo,lt,.5,'sobe')}}}
const X=x=>WX+x,Y=y=>WY+y; // janela → palco

// L18 YouTube: pagina 'inicio' (grade), 'busca' (digita e lista), 'assistir' (player)
const VIDS_PADRAO=[{titulo:'O drible que parou o estádio',canal:'Futebol Raiz',views:1.2,quando:'há 1 mês',capa:{estilo:'campo',txt:'O drible<br>impossível'}},
 {titulo:'A virada mais louca do ano',canal:'Resenha FC',views:2.1,quando:'há 3 semanas',capa:{estilo:'noite',txt:'Virada<br>histórica',seta:true}},
 {titulo:'5 jogadores que sumiram do mapa',canal:'Bola na Rede',views:.84,quando:'há 2 semanas',capa:{estilo:'vermelho',num:'5',txt:'Sumiram<br>do mapa'}},
 {titulo:'O goleiro que fez gol de bicicleta',canal:'Futebol Raiz',views:1.4,quando:'há 3 semanas',capa:{estilo:'azul',txt:'Goleiro<br>artilheiro'}},
 {titulo:'Bastidores do clássico',canal:'Resenha FC',views:.31,quando:'há 1 mês',capa:{estilo:'roxo',txt:'Bastidores'}},
 {titulo:'Os gols mais bonitos da década',canal:'Bola na Rede',views:3.2,quando:'há 2 meses',capa:{estilo:'laranja',num:'TOP 10',txt:'Golaços'}}];
function ytTopo(win,busca){const h=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'14px',padding:'0 30px'}),0,52,WW,80);
 h.innerHTML=`<svg viewBox="0 0 24 24" style="width:30px;height:30px;margin-right:14px"><path d="M3 6h18M3 12h18M3 18h18" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>${YTLOGO}<span style="font-weight:800;font-size:31px;letter-spacing:-1.6px;color:#fff;margin-left:-6px">YouTube</span><span style="margin-left:auto;width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#f59e0b,#ef4444)"></span>`;
 win.appendChild(h);const box=place(mk('div','abs',{border:'1.5px solid #3a3a3a',borderRadius:'28px',background:'#121212',display:'flex',alignItems:'center',overflow:'hidden'}),470,66,680,54);
 box.innerHTML=`<span class="q" style="flex:1;padding:0 26px;font-size:26px;color:#f1f1f1;white-space:nowrap;overflow:hidden"></span><span style="width:84px;height:100%;background:#222;display:flex;align-items:center;justify-content:center;border-left:1.5px solid #3a3a3a">${LUPA}</span>`;win.appendChild(box);
 return {box,q:box.querySelector('.q')}}
function ytChips(win,chips,y){const r=place(mk('div','abs',{display:'flex',gap:'14px'}),40,y,WW-80,46);(chips||['Tudo','Futebol','Ao vivo','Mixes','Notícias','Enviados recentemente']).forEach((t,i)=>{const s=mk('span',null,{padding:'8px 20px',borderRadius:'12px',fontSize:'22px',fontWeight:600,background:i===0?'#f1f1f1':'#272727',color:i===0?'#0f0f0f':'#f1f1f1'});s.textContent=t;r.appendChild(s)});win.appendChild(r);return r}
T.youtube=c=>{const pg=c.pagina||'inicio';const url=pg==='busca'?'youtube.com/results?search_query='+encodeURIComponent(c.busca||'futebol').replace(/%20/g,'+'):pg==='assistir'?'youtube.com/watch?v=…':'youtube.com';
 const S=tela(c,url);const {el,win}=S;const topo=ytTopo(win,c.busca);const it=(c.itens||VIDS_PADRAO);const K=[];const fx=[];
 if(pg==='inicio'){ytChips(win,c.chips,146);const cw=486,th=273,gx=36,x0=(WW-3*cw-2*gx)/2,y0=220;const cards=it.slice(0,6).map((o,i)=>{const cx=x0+(i%3)*(cw+gx),cy=y0+Math.floor(i/3)*(th+132);
   const d=place(mk('div','abs'),cx,cy,cw,th+120);d.innerHTML=`<div class="th" style="position:absolute;left:0;top:0;width:${cw}px;height:${th}px;border-radius:16px;overflow:hidden">${capa(o.capa||{img:o.img},46)}</div><div style="position:absolute;left:0;top:${th+16}px;width:42px;height:42px;border-radius:50%;background:${['#e11d48','#2563eb','#16a34a','#f59e0b','#7c3aed','#0891b2'][i%6]}"></div><div style="position:absolute;left:58px;top:${th+12}px;right:0"><div style="font-size:25px;font-weight:700;line-height:1.25;color:#f1f1f1">${o.titulo}</div><div style="font-size:20px;color:#aaa;margin-top:6px">${o.canal||''}</div><div class="vw" style="font-size:20px;color:#aaa;margin-top:2px"></div></div>`;win.appendChild(d);return {d,o,cx,cy}});
  const esc=c.escolha??null,te=c.emEscolha??2.2;
  if(esc!=null){const cd=cards[esc];const px=X(cd.cx+cw/2),py=Y(cd.cy+th/2);K.push({t:te-1.2,x:X(1000),y:Y(700)},{t:te,x:px,y:py,clique:true})}
  return {el,upd(lt){S.base(lt,K);cards.forEach(({d,o},i)=>{anim(d,lt,.25+i*.09,'sobe');const v=d.querySelector('.vw');let vv=o.views;let txt=viewsTxt(vv)+' de visualizações • '+(o.quando||'há 1 semana');
    if(esc===i&&lt>te){const k=EZ.sai(P(lt,te+.3,1.6));txt=viewsTxt(Math.max(.01,o.views*k))+' de visualizações • '+(o.quando||'');v.style.color='#4ade80';v.style.fontWeight=700;const th_=d.querySelector('.th');const g=EZ.sai(P(lt,te,.4));th_.style.boxShadow=`0 0 0 ${5*g}px #4ade80,0 0 ${50*g}px rgba(74,222,128,.6)`}
    else{v.style.color='#aaa';v.style.fontWeight=400}
    if(esc===i&&lt>te-.4&&lt<te+.3){d.querySelector('.th').style.transform='scale(1.03)'}else d.querySelector('.th').style.transform='';v.textContent=txt})}}}
 if(pg==='busca'){const iniB=c.emBusca??.5,cps=c.cps||13,q=c.busca||'futebol',fimB=iniB+q.length/cps,tEnter=fimB+.35;
  const chipF=c.filtro?place(mk('div','abs',{padding:'8px 20px',borderRadius:'12px',fontSize:'22px',fontWeight:600,background:'#f1f1f1',color:'#0f0f0f',display:'flex',gap:'10px',alignItems:'center'}),40,146):null;
  const btF=place(mk('div','abs',{padding:'8px 20px',borderRadius:'22px',fontSize:'22px',fontWeight:600,background:'#272727',color:'#f1f1f1',display:'flex',gap:'10px',alignItems:'center'}),WW-190,146);btF.innerHTML='<svg viewBox="0 0 24 24" style="width:22px;height:22px"><path d="M4 7h16M7 12h10M10 17h4" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>Filtros';win.appendChild(btF);
  if(chipF){chipF.innerHTML=c.filtro+' <span style="opacity:.6">✕</span>';win.appendChild(chipF)}
  const tF=c.emFiltro??(tEnter+1.6);const painel=c.filtro?place(mk('div','abs',{background:'#212121',borderRadius:'16px',padding:'18px 0',boxShadow:'0 20px 60px rgba(0,0,0,.6)',fontSize:'24px',zIndex:5}),WW-430,200,400):null;
  const opcoes=c.opcoes||['Hoje','Esta semana',c.filtro,'Este mês','Mais vistos'];
  if(painel){painel.innerHTML='<div style="padding:4px 26px 12px;color:#aaa;font-size:19px;font-weight:700;letter-spacing:.5px">DATA DE ENVIO</div>'+opcoes.map(o=>`<div class="op" style="padding:12px 26px;color:#f1f1f1">${o}</div>`).join('');win.appendChild(painel)}
  const rows=it.slice(0,4).map((o,i)=>{const y=210+i*262;const d=place(mk('div','abs',{borderRadius:'18px'}),30,y,WW-60,240);
   d.innerHTML=`<div class="th" style="position:absolute;left:10px;top:8px;width:400px;height:225px;border-radius:14px;overflow:hidden">${capa(o.capa||{img:o.img},40)}</div><div style="position:absolute;left:440px;top:10px;right:300px"><div style="font-size:31px;font-weight:600;color:#f1f1f1;line-height:1.2">${o.titulo}</div><div class="vw" style="font-size:21px;color:#aaa;margin-top:8px"></div><div style="display:flex;align-items:center;gap:12px;margin-top:16px;font-size:21px;color:#aaa"><span style="width:30px;height:30px;border-radius:50%;background:${['#e11d48','#2563eb','#16a34a','#f59e0b'][i%4]}"></span>${o.canal||''}</div><div style="font-size:20px;color:#888;margin-top:14px">${o.desc||'Veja até o final…'}</div></div><div class="big" style="position:absolute;right:30px;top:70px;font-size:60px;font-weight:800;color:#4ade80;opacity:0;font-variant-numeric:tabular-nums"></div><div class="vir" style="position:absolute;right:34px;top:30px;font-size:20px;font-weight:800;color:#0f0f0f;background:#4ade80;padding:3px 14px;border-radius:8px;opacity:0">VIRAL</div>`;
   win.appendChild(d);return {d,o}});
  const des=c.destaques||[];
  // cursor: vai à caixa de busca, depois a filtros e à opção
  K.push({t:Math.max(.1,iniB-.7),x:X(1300),y:Y(500)},{t:iniB-.05,x:X(760),y:Y(98),clique:true});
  if(painel){K.push({t:tF,x:X(WW-110),y:Y(169),clique:true},{t:tF+.9,x:X(WW-300),y:Y(200+18+46+2*50+20),clique:true})}
  if(c.clica!=null){const tc=c.emClique??(tEnter+2.2);K.push({t:tc,x:X(30+210),y:Y(210+c.clica*262+120),clique:true})}
  const filtrado=painel?tF+1.0:-1;
  // foco: na busca enquanto digita; volta; depois em cada destaque
  const cf=focoCam(c.foco||[{t:iniB-.3,x:X(810),y:Y(93)+190,s:1.55},{t:tEnter+.15,x:W/2,y:H/2+40,s:1.08},...(painel?[{t:tF-.2,x:X(WW-240),y:Y(330),s:1.5},{t:filtrado+.1,x:W/2,y:H/2+40,s:1.08}]:[]),...des.map(d=>({t:d.t-.1,x:X(WW/2+150),y:Y(210+d.i*262+120),s:1.32}))]);
  return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);const [s,done]=typed(q,lt,iniB,cps);topo.q.innerHTML=s+(lt>=iniB-.05&&lt<tEnter?`<span style="display:inline-block;width:2px;height:28px;background:#fff;vertical-align:-5px;opacity:${Math.floor(lt*2.4)%2?0:1}"></span>`:'');
   topo.box.style.borderColor=lt>=iniB-.05&&lt<tEnter+.2?'#3ea6ff':'#3a3a3a';
   if(painel){const k=P(lt,tF+.05,.3);painel.style.display=(lt>tF&&lt<filtrado)?'block':'none';painel.style.opacity=k;painel.querySelectorAll('.op').forEach((o,j)=>{o.style.background=(opcoes[j]===c.filtro&&lt>tF+.7)?'#3a3a3a':'transparent'});
    chipF.style.display=lt>filtrado?'flex':'none';if(lt>filtrado)anim(chipF,lt,filtrado,'pop',.4)}
   rows.forEach(({d,o},i)=>{const ini=tEnter+.15+i*.12,ini2=filtrado>0?filtrado+.1+i*.1:ini;anim(d,lt,lt>filtrado&&filtrado>0?ini2:ini,'sobe',.5);if(lt<tEnter){d.style.opacity=0}
    d.querySelector('.vw').textContent=viewsTxt(o.views)+' de visualizações • '+(o.quando||'há 2 semanas');
    const h=des.find(x=>x.i===i);const big=d.querySelector('.big'),vir=d.querySelector('.vir');
    if(h&&lt>h.t){const k=EZ.sai(P(lt,h.t,.4)),n=EZ.sai(P(lt,h.t,1.4));d.style.background=`rgba(74,222,128,${.1*k})`;d.style.boxShadow=`0 0 0 ${3*k}px rgba(74,222,128,${k})`;big.style.opacity=k;big.textContent=viewsTxt(Math.max(.01,o.views*n));vir.style.opacity=k}
    else{d.style.background='transparent';d.style.boxShadow='none';big.style.opacity=0;vir.style.opacity=0}
    if(c.clica===i){const tc=c.emClique??(tEnter+2.2);if(lt>tc-.3&&lt<tc+.4)d.style.background='rgba(255,255,255,.08)'}})}}}
 // assistir
 const pv=place(mk('div','abs',{borderRadius:'18px',overflow:'hidden',background:'#000'}),40,150,1060,596);const imgs=c.imgs||[];
 const quadros=(imgs.length?imgs:[null]).map(im=>{const q=mk('div','abs',{inset:0});q.innerHTML=capa(im?{img:im,dur:' '}:(c.capa||it[0].capa),60);pv.appendChild(q);return q});
 const ctrl=mk('div','abs',{left:0,right:0,bottom:0,height:'70px',background:'linear-gradient(0deg,rgba(0,0,0,.75),transparent)'});ctrl.innerHTML=`<div style="position:absolute;left:24px;right:24px;bottom:50px;height:6px;background:rgba(255,255,255,.3);border-radius:3px"><div class="pr" style="height:100%;background:#ff1f1f;border-radius:3px;width:0"></div></div><div style="position:absolute;left:24px;bottom:12px;font-size:22px;color:#fff;font-weight:600" class="tm"></div>`;pv.appendChild(ctrl);
 const play=mk('div','abs',{left:'50%',top:'50%',width:'130px',height:'130px',margin:'-65px 0 0 -65px',borderRadius:'50%',background:'rgba(0,0,0,.55)',display:'flex',alignItems:'center',justifyContent:'center'});play.innerHTML='<svg viewBox="0 0 24 24" style="width:64px;height:64px"><path d="M8 5l11 7-11 7z" fill="#fff"/></svg>';pv.appendChild(play);win.appendChild(pv);
 const o0=c.video||it[0];const info=place(mk('div','abs'),40,766,1060,170);info.innerHTML=`<div style="font-size:34px;font-weight:700;color:#f1f1f1">${o0.titulo}</div><div style="display:flex;align-items:center;gap:16px;margin-top:18px;font-size:22px;color:#f1f1f1"><span style="width:52px;height:52px;border-radius:50%;background:#e11d48"></span><div><div style="font-weight:700">${o0.canal||'Canal'}</div><div style="color:#aaa;font-size:19px">${c.inscritos||'1,3 mi de inscritos'}</div></div><span style="margin-left:18px;background:#f1f1f1;color:#0f0f0f;padding:10px 22px;border-radius:24px;font-weight:700">Inscrever-se</span><span style="margin-left:auto;background:#272727;padding:10px 22px;border-radius:24px;font-weight:600">👍 ${c.likes||'48 mil'}</span><span class="cmp" style="background:#272727;padding:10px 22px;border-radius:24px;font-weight:600">↗ Compartilhar</span><span class="bx" style="background:#272727;padding:10px 22px;border-radius:24px;font-weight:600">⤓ Baixar</span></div><div style="margin-top:14px;font-size:21px;color:#aaa">${viewsTxt(o0.views||1.2)} de visualizações • ${o0.quando||'há 1 mês'}</div>`;win.appendChild(info);
 const side=it.slice(1,6).map((o,i)=>{const d=place(mk('div','abs'),1130,150+i*156,460,140);d.innerHTML=`<div style="position:absolute;left:0;top:0;width:240px;height:135px;border-radius:12px;overflow:hidden">${capa(o.capa||{img:o.img},26)}</div><div style="position:absolute;left:256px;top:0;right:0;font-size:21px;font-weight:600;color:#f1f1f1;line-height:1.25">${o.titulo}</div><div style="position:absolute;left:256px;top:84px;font-size:18px;color:#aaa">${o.canal||''} • ${viewsTxt(o.views||.5)}</div>`;win.appendChild(d);return d});
 const tA=c.emAcao??2.5,acao=c.acao;let toast=null,menu=null;
 if(acao==='link'){menu=place(mk('div','abs',{background:'#212121',borderRadius:'18px',padding:'24px',boxShadow:'0 20px 60px rgba(0,0,0,.6)',zIndex:5}),420,560,620,170);menu.innerHTML=`<div style="font-size:24px;font-weight:700;margin-bottom:16px">Compartilhar</div><div style="display:flex;gap:12px;align-items:center"><div style="flex:1;background:#0f0f0f;border:1.5px solid #3a3a3a;border-radius:10px;padding:12px 16px;font-size:21px;color:#ddd">https://youtu.be/…</div><span class="cp" style="background:#3ea6ff;color:#0f0f0f;padding:12px 22px;border-radius:22px;font-weight:700;font-size:21px">Copiar</span></div>`;win.appendChild(menu);
  K.push({t:tA-.9,x:X(700),y:Y(500)},{t:tA,x:X(820),y:Y(838),clique:true},{t:tA+1.0,x:X(960),y:Y(658),clique:true})}
 if(acao==='baixar'){K.push({t:tA-.9,x:X(700),y:Y(500)},{t:tA,x:X(1010),y:Y(838),clique:true})}
 if(acao){toast=place(mk('div','abs',{background:'#f1f1f1',color:'#0f0f0f',borderRadius:'10px',padding:'16px 28px',fontSize:'24px',fontWeight:700,zIndex:6}),40,860);toast.textContent=acao==='link'?'Link copiado':'Baixando vídeo…';win.appendChild(toast)}
 const tT=acao==='link'?tA+1.05:tA+.1;const dur=c.duracaoVideo||754;
 const cfA=focoCam(c.foco||(acao?[{t:tA-.5,x:X(800),y:Y(760),s:1.35},{t:tT+1.3,x:W/2,y:H/2,s:1}]:[{t:.9,x:X(570),y:Y(450),s:1.22}]));
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cfA(lt);const prog=(c.inicioVideo||.18)+lt*(c.velocidade||.012);ctrl.querySelector('.pr').style.width=(cl(prog)*100)+'%';const sec=Math.floor(cl(prog)*dur);ctrl.querySelector('.tm').textContent=`${Math.floor(sec/60)}:${String(sec%60).padStart(2,'0')} / ${Math.floor(dur/60)}:${String(dur%60).padStart(2,'0')}`;
  play.style.opacity=1-cl((lt-.4)/.4);play.style.transform=`scale(${1+cl((lt-.4)/.4)*.4})`;
  const per=c.troca||1.3;const qi=Math.floor(Math.max(0,lt-.2)/per)%quadros.length;quadros.forEach((q,i)=>{q.style.opacity=i===qi?1:0;q.style.transform=`scale(${1.02+.04*((lt%per)/per)})`});
  side.forEach((d,i)=>anim(d,lt,.3+i*.08,'sobe'));anim(info,lt,.2,'sobe');
  if(menu){menu.style.display=lt>tA+.1&&lt<tT+.2?'block':'none';if(lt>tA+.1)anim(menu,lt,tA+.1,'pop',.35);const cp=menu.querySelector('.cp');cp.style.background=lt>tA+1.0?'#4ade80':'#3ea6ff';cp.textContent=lt>tA+1.0?'Copiado ✓':'Copiar'}
  if(toast){toast.style.display=lt>tT?'block':'none';if(lt>tT)anim(toast,lt,tT,'sobe',.35)}
  info.querySelectorAll('.cmp,.bx').forEach(b=>b.style.background='#272727');if(acao==='link'&&lt>tA-.2&&lt<tA+.4)info.querySelector('.cmp').style.background='#3f3f3f';if(acao==='baixar'&&lt>tA-.2)info.querySelector('.bx').style.background='#3ea6ff'}}};

// L19 Google: digita, resultados entram, cursor abre site por site (ou aba Imagens)
T.google=c=>{const S=tela(c,'google.com/search?q='+encodeURIComponent(c.busca||'').replace(/%20/g,'+'),'#ffffff');const {el,win}=S;win.style.color='#202124';
 const logo=place(mk('div','abs',{fontSize:'44px',fontWeight:700,letterSpacing:'-1.5px'}),40,80);logo.innerHTML='<span style="color:#4285f4">G</span><span style="color:#ea4335">o</span><span style="color:#fbbc05">o</span><span style="color:#4285f4">g</span><span style="color:#34a853">l</span><span style="color:#ea4335">e</span>';win.appendChild(logo);
 const box=place(mk('div','abs',{border:'1.5px solid #dfe1e5',borderRadius:'30px',background:'#fff',boxShadow:'0 2px 8px rgba(60,64,67,.2)',display:'flex',alignItems:'center',padding:'0 28px',fontSize:'26px'}),230,76,900,58);box.innerHTML='<span class="q" style="flex:1"></span><svg viewBox="0 0 24 24" style="width:28px;height:28px"><circle cx="10.5" cy="10.5" r="6.5" stroke="#4285f4" stroke-width="2.2" fill="none"/><path d="M15.5 15.5L21 21" stroke="#4285f4" stroke-width="2.2" stroke-linecap="round"/></svg>';win.appendChild(box);
 const abas=place(mk('div','abs',{display:'flex',gap:'34px',fontSize:'22px',color:'#5f6368'}),236,152);abas.innerHTML=['Tudo','Imagens','Vídeos','Notícias','Mais'].map((a,i)=>`<span class="ab" style="padding-bottom:10px;border-bottom:3px solid ${i===0?'#1a73e8':'transparent'};color:${i===0?'#1a73e8':'#5f6368'}">${a}</span>`).join('');win.appendChild(abas);
 const linha=place(mk('div','abs',{background:'#ebebeb'}),0,198,WW,1.5);win.appendChild(linha);
 const sites=c.sites||[{nome:'Wikipédia',url:'pt.wikipedia.org',titulo:'Primeira Guerra Mundial – Wikipédia',txt:'A Primeira Guerra Mundial foi um conflito global centrado na Europa…'},{nome:'Brasil Escola',url:'brasilescola.uol.com.br',titulo:'Primeira Guerra: causas, resumo e consequências',txt:'Entenda o que foi, quando começou e como terminou…'},{nome:'Toda Matéria',url:'todamateria.com.br',titulo:'Primeira Guerra Mundial: resumo completo',txt:'Resumo com as principais batalhas, os países envolvidos…'},{nome:'Aventuras na História',url:'aventurasnahistoria.com.br',titulo:'Os táxis que salvaram Paris',txt:'Em 1914, centenas de táxis levaram soldados até o front…'}];
 const iniB=c.emBusca??.4,cps=c.cps||16,q=c.busca||'',tE=iniB+q.length/cps+.3;
 const res=sites.map((s,i)=>{const d=place(mk('div','abs'),236,230+i*172,1000,160);d.innerHTML=`<div style="display:flex;align-items:center;gap:14px"><span style="width:40px;height:40px;border-radius:50%;background:#f1f3f4;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;color:#5f6368">${s.nome[0]}</span><div><div style="font-size:21px;color:#202124">${s.nome}</div><div style="font-size:18px;color:#4d5156">${s.url}</div></div></div><div class="tt" style="font-size:30px;color:#1a0dab;margin-top:10px">${s.titulo}</div><div style="font-size:20px;color:#4d5156;margin-top:6px">${s.txt}</div>`;win.appendChild(d);return d});
 const cl_=c.cliques||[];const K=[{t:Math.max(.05,iniB-.7),x:X(1200),y:Y(600)},{t:iniB-.05,x:X(600),y:Y(105),clique:true}];cl_.forEach((t,i)=>K.push({t,x:X(236+160),y:Y(230+(i%res.length)*172+62),clique:true}));
 const tI=c.emImagens;let grade=null;if(tI!=null){K.push({t:tI,x:X(236+110),y:Y(166),clique:true});const im=c.imgs||[];grade=place(mk('div','abs',{display:'grid',gridTemplateColumns:'repeat(4,1fr)',gap:'14px'}),30,220,WW-60,700);grade.innerHTML=Array.from({length:8},(_,i)=>`<div style="height:300px;border-radius:12px;overflow:hidden;position:relative">${capa(im.length?{img:im[i%im.length],dur:' '}:{estilo:['azul','vermelho','roxo','laranja'][i%4],bola:false},30)}</div>`).join('');win.appendChild(grade);
  if(c.escolhaImg!=null){K.push({t:c.emEscolhaImg,x:X(30+(c.escolhaImg%4)*((WW-60)/4)+180),y:Y(220+Math.floor(c.escolhaImg/4)*314+150),clique:true})}}
 const cf=focoCam(c.foco||[{t:iniB-.3,x:X(680),y:Y(105),s:1.6},{t:tE+.1,x:W/2,y:H/2,s:1.05},...cl_.map((t,i)=>({t:t-.15,x:X(700),y:Y(230+(i%res.length)*172+80),s:1.3})),...(tI!=null?[{t:tI+.2,x:W/2,y:H/2,s:1}]:[])]);
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);const [s]=typed(q,lt,iniB,cps);box.querySelector('.q').innerHTML=s+(lt>iniB-.05&&lt<tE?'<span style="display:inline-block;width:2px;height:28px;background:#202124;vertical-align:-5px"></span>':'');
  const img=tI!=null&&lt>tI+.1;res.forEach((d,i)=>{anim(d,lt,tE+i*.12,'sobe',.5);if(lt<tE)d.style.opacity=0;if(img)d.style.display='none';else d.style.display='block';const vis=cl_.some((t,j)=>j%res.length===i&&lt>t);d.querySelector('.tt').style.color=vis?'#681da8':'#1a0dab';d.style.background=cl_.some((t,j)=>j%res.length===i&&lt>t-.25&&lt<t+.5)?'#f1f3f4':'transparent'});
  abas.querySelectorAll('.ab').forEach((a,i)=>{const on=img?i===1:i===0;a.style.color=on?'#1a73e8':'#5f6368';a.style.borderBottomColor=on?'#1a73e8':'transparent'});
  if(grade){grade.style.display=img?'grid':'none';if(img){[...grade.children].forEach((g,i)=>{anim(g,lt,tI+.15+i*.06,'pop',.45);g.style.boxShadow=(c.escolhaImg===i&&lt>c.emEscolhaImg)?'0 0 0 6px #1a73e8':'none'})}}}}};

// L20 Editor de vídeo: clipes arrastados para a linha do tempo, agulha andando, relógio de horas
T.editor=c=>{const S=tela(c,'Editor de vídeo — projeto.prproj','#1b1b1d');const {el,win}=S;
 const bin=place(mk('div','abs',{background:'#232326',borderRadius:'12px'}),20,70,400,470);bin.innerHTML='<div style="padding:14px 18px;font-size:20px;color:#aaa;font-weight:600">Mídia</div>';win.appendChild(bin);
 const clipes=c.clipes||[];const thumbs=clipes.map((o,i)=>{const d=place(mk('div','abs',{borderRadius:'8px',overflow:'hidden'}),20+18+(i%2)*186,70+54+Math.floor(i/2)*112,172,97);d.innerHTML=capa(o.img?{img:o.img,dur:' '}:o,20);win.appendChild(d);return d});
 const mon=place(mk('div','abs',{background:'#000',borderRadius:'12px',overflow:'hidden'}),440,70,1160,470);win.appendChild(mon);const telaM=place(mk('div','abs'),(1160-836)/2,0,836,470);mon.appendChild(telaM);
 const tl=place(mk('div','abs',{background:'#151517',borderRadius:'12px'}),20,560,WW-40,370);win.appendChild(tl);
 tl.innerHTML=`<div style="position:absolute;left:0;top:0;right:0;height:34px;border-bottom:1px solid #2a2a2e;font-size:16px;color:#777">${Array.from({length:15},(_,i)=>`<span style="position:absolute;left:${120+i*100}px;top:8px">00:${String(i*10).padStart(2,'0')}</span>`).join('')}</div>`+['V2','V1','A1'].map((n,i)=>`<div style="position:absolute;left:0;top:${50+i*104}px;width:100px;height:92px;background:#202024;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:22px;color:#bbb;font-weight:700">${n}</div>`).join('');
 const onda=place(mk('div','abs',{borderRadius:'8px',background:'rgba(46,160,67,.22)',border:'1.5px solid rgba(46,160,67,.6)',overflow:'hidden'}),110,50+208,WW-40-130,92);onda.innerHTML=`<svg viewBox="0 0 1450 92" preserveAspectRatio="none" style="width:100%;height:100%">${Array.from({length:240},(_,i)=>{const h=8+Math.abs(Math.sin(i*.7)*Math.sin(i*.13))*70;return `<rect x="${i*6}" y="${46-h/2}" width="3" height="${h}" fill="#4ade80" opacity=".8"/>`}).join('')}</svg><div style="position:absolute;left:12px;top:6px;font-size:17px;color:#d1fae5;font-weight:600">narracao.mp3</div>`;tl.appendChild(onda);
 const tEm=c.em||clipes.map((_,i)=>.8+i*1.1);const slots=clipes.map((o,i)=>{const w=o.w||190,x=110+clipes.slice(0,i).reduce((a,b)=>a+(b.w||190)+6,0),tr=o.trilha??(i%2);const d=place(mk('div','abs',{borderRadius:'8px',overflow:'hidden',border:'2px solid rgba(255,255,255,.35)'}),x,50+(tr?104:0),w,92);d.innerHTML=capa(o.img?{img:o.img,dur:' '}:o,16);tl.appendChild(d);return {d,x,y:50+(tr?104:0),w}});
 const K=[];slots.forEach((s,i)=>{const t=tEm[i];K.push({t:t-.05,x:X(20+18+(i%2)*186+86),y:Y(70+54+Math.floor(i/2)*112+48),clique:true,d:.45},{t:t+.55,x:X(20+s.x+s.w/2),y:Y(560+s.y+46),d:.5})});
 const rel=c.relogio?place(mk('div','abs',{background:'rgba(239,68,68,.92)',color:'#fff',borderRadius:'40px',padding:'10px 26px',fontSize:'34px',fontWeight:800,zIndex:8,fontVariantNumeric:'tabular-nums'}),WW-300,84):null;if(rel)win.appendChild(rel);
 const cf=focoCam(c.foco||[{t:.6,x:X(WW/2),y:Y(560),s:1.1}]);
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);thumbs.forEach((d,i)=>anim(d,lt,.25+i*.06,'pop',.4));
  let cur=-1;slots.forEach((s,i)=>{const t=tEm[i];const k=EZ.aula(P(lt,t,.55));s.d.style.display=lt>=t?'block':'none';
   if(lt>=t){const fx=X(20+18+(i%2)*186)-X(20+s.x),fy=Y(70+54+Math.floor(i/2)*112)-Y(560+s.y);s.d.style.transform=`translate(${(1-k)*fx}px,${(1-k)*fy}px)`;s.d.style.boxShadow=k<1?'0 20px 40px rgba(0,0,0,.6)':'none';cur=i}});
  const ph=110+((lt*(c.velAgulha||120))%(WW-200));let ag=tl.querySelector('.ag');if(!ag){ag=mk('div','abs ag',{top:'0',width:'3px',height:'370px',background:'#ef4444',zIndex:3});tl.appendChild(ag)}ag.style.left=ph+'px';
  const o=cur>=0?clipes[cur]:null;const key=o?(o.img||o.txt||cur):'';if(telaM._k!==key){telaM._k=key;telaM.innerHTML=o?capa(o.img?{img:o.img,dur:' '}:o,60):''}
  if(rel){const R_=c.relogio;const k=EZ.suave(P(lt,R_.ini||.5,R_.dur||(slots.length?tEm[tEm.length-1]+.5:4)));rel.textContent='⏱ '+fmt(lerp(R_.de||0,R_.ate||8,k),0)+(R_.suf||' h');anim(rel,lt,R_.ini||.5,'pop',.4)}}}};

// L21 Claude (app): pedido digitado e enviado, passos com check, e a saída (vídeos, links, texto, arquivos)
T.claudeapp=c=>{const S=tela(c,'claude.ai/new','#262624');const {el,win}=S;win.style.color='#ececec';
 const side=place(mk('div','abs',{background:'#1f1e1d',borderRight:'1px solid #333'}),0,52,84,WH-52);side.innerHTML=`<div style="width:46px;height:46px;margin:22px auto">${ic('claude')}</div>`+['M5 12h14M12 5v14','M4 6h16M4 12h16M4 18h10','M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z'].map(p=>`<svg viewBox="0 0 24 24" style="display:block;width:30px;height:30px;margin:26px auto"><path d="${p}" stroke="#aaa" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`).join('');win.appendChild(side);
 const cx=260,cw=1100;const ped=c.pedido||'';const iniP=c.emPedido??.35,cps=c.cps||40,tEnv=c.emEnvio??(iniP+ped.length/cps+.3);
 const inp=place(mk('div','abs',{background:'#30302e',border:'1.5px solid #444',borderRadius:'24px',padding:'20px 28px 64px',fontSize:'27px',lineHeight:1.35,color:'#ececec'}),cx,WH-176,cw,150);inp.innerHTML='<div class="q"></div><div style="position:absolute;left:28px;bottom:16px;font-size:30px;color:#999">+</div><div style="position:absolute;right:80px;bottom:20px;font-size:20px;color:#aaa">Opus 5.5 ⌄</div><div class="env" style="position:absolute;right:18px;bottom:14px;width:44px;height:44px;border-radius:12px;background:#d97757;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:24px;height:24px"><path d="M12 19V5M5 12l7-7 7 7" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg></div>';win.appendChild(inp);
 const an=c.anexo?place(mk('div','abs',{width:'200px',height:'112px',borderRadius:'12px',overflow:'hidden',border:'1.5px solid #555'}),cx+cw-200,110):null;if(an){an.innerHTML=capa(c.anexo,22);win.appendChild(an)}
 const bol=place(mk('div','abs',{background:'#141413',borderRadius:'20px',padding:'20px 28px',fontSize:'27px',lineHeight:1.4,color:'#ececec',maxWidth:'780px'}),0,an?236:110);bol.style.left='auto';bol.textContent=ped;bol.style.right=(WW-(cx+cw))+'px';win.appendChild(bol);
 const yA=(an?236:110)+Math.ceil(ped.length/50)*38+58;const cab=place(mk('div','abs',{width:'44px',height:'44px'}),cx,yA);cab.innerHTML=ic('claude');win.appendChild(cab);
 const passos=c.passos||[];const tP=c.emPassos||passos.map((_,i)=>tEnv+.6+i*.75);
 const ps=passos.map((p,i)=>{const d=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'16px',fontSize:'27px',color:'#d8d8d8'}),cx+70,yA+6+i*52);d.innerHTML=`<span class="st" style="width:30px;height:30px;flex:none"></span><span>${p}</span>`;win.appendChild(d);return d});
 const sd=c.saida||{};const tS=c.emSaida??((tP.length?tP[tP.length-1]:tEnv)+.9);const yS=yA+6+passos.length*52+26;const out=[];
 if(sd.tipo==='videos'){const itn=sd.itens||VIDS_PADRAO.slice(0,3);const tI=sd.em||itn.map((_,i)=>tS+i*.5);itn.forEach((o,i)=>{const d=place(mk('div','abs',{background:'#30302e',borderRadius:'16px',overflow:'hidden',border:'1.5px solid #444'}),cx+70+i*350,yS,330,262);d.innerHTML=`<div style="position:relative;height:160px">${capa(o.capa||{img:o.img},30)}</div><div style="padding:12px 16px;font-size:21px;font-weight:600;line-height:1.25">${o.titulo}</div><div class="v" style="position:absolute;left:16px;bottom:12px;font-size:30px;font-weight:800;color:#4ade80;font-variant-numeric:tabular-nums"></div>`;win.appendChild(d);out.push({d,t:tI[i],o})})}
 if(sd.tipo==='links'){const itn=sd.itens||[];const tI=sd.em||itn.map((_,i)=>tS+i*.35);itn.forEach((s,i)=>{const d=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'16px',background:'#30302e',borderRadius:'12px',padding:'12px 20px',fontSize:'23px'}),cx+70,yS+i*66,980);d.innerHTML=`<span style="width:30px;height:30px;flex:none">${ic('link')}</span><span style="flex:1">${s}</span><span style="font-size:19px;color:#aaa;border:1.5px solid #555;border-radius:8px;padding:4px 12px">Copiar</span>`;win.appendChild(d);out.push({d,t:tI[i]})})}
 if(sd.tipo==='texto'){const ln=sd.linhas||[];const tI=sd.em||ln.map((_,i)=>tS+i*.45);ln.forEach((s,i)=>{const d=place(mk('div','abs',{fontSize:'25px',lineHeight:1.4,color:'#ececec'}),cx+70,yS+i*50,1000);d.innerHTML=s;win.appendChild(d);out.push({d,t:tI[i]})})}
 if(sd.tipo==='arquivos'){const itn=sd.itens||[];const tI=sd.em||itn.map((_,i)=>tS+i*.3);itn.forEach((s,i)=>{const d=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'12px',background:'#30302e',border:'1.5px solid #444',borderRadius:'12px',padding:'14px 20px',fontSize:'22px'}),cx+70+(i%3)*330,yS+Math.floor(i/3)*80,310);d.innerHTML=`<span style="width:30px;height:30px;flex:none">${ic('arquivo')}</span>${s}`;win.appendChild(d);out.push({d,t:tI[i]})})}
 const K=c.cursor?[{t:tEnv-.8,x:X(cx+cw-200),y:Y(WH-300)},{t:tEnv,x:X(cx+cw-40),y:Y(WH-48),clique:true}]:[];
 const cf=focoCam(c.foco||[{t:Math.max(0,iniP-.2),x:X(cx+cw/2),y:Y(WH-100)-110,s:1.5},{t:tEnv+.15,x:X(cx+cw/2),y:Y(Math.min(WH-330,yA+90)),s:1.32},...(out.length?[{t:tS-.1,x:X(cx+cw/2),y:Y(Math.min(WH-300,yS+110)),s:1.2}]:[])]);
 const SP='<svg viewBox="0 0 24 24" style="width:100%;height:100%"><circle cx="12" cy="12" r="9" stroke="#d97757" stroke-width="3" fill="none" stroke-dasharray="40 20" stroke-linecap="round"/></svg>',OK='<svg viewBox="0 0 24 24" style="width:100%;height:100%"><circle cx="12" cy="12" r="11" fill="#2ea043"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>';
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);const enviado=lt>=tEnv;const [s]=typed(ped,lt,iniP,cps);inp.querySelector('.q').innerHTML=enviado?'<span style="color:#888">Responder…</span>':s+`<span style="display:inline-block;width:2px;height:28px;background:#fff;vertical-align:-5px;opacity:${Math.floor(lt*2.4)%2?0:1}"></span>`;
  bol.style.display=enviado?'block':'none';if(enviado)anim(bol,lt,tEnv,'sobe',.45);
  if(an){an.style.display=enviado?'block':'none';if(enviado)anim(an,lt,tEnv,'pop',.45)}
  cab.style.display=lt>tEnv+.3?'block':'none';if(lt>tEnv+.3)cab.style.transform=`rotate(${(lt*90)%360}deg)`;
  ps.forEach((d,i)=>{const t=tP[i],nx=i<tP.length-1?tP[i+1]:tS;d.style.display=lt>=t?'flex':'none';if(lt>=t){anim(d,lt,t,'sobe',.4);d.querySelector('.st').innerHTML=lt>=nx-.1?OK:SP;if(lt<nx-.1)d.querySelector('.st').style.transform=`rotate(${lt*400}deg)`;else d.querySelector('.st').style.transform=''}});
  out.forEach(({d,t,o})=>{d.style.display=lt>=t?(sd.tipo==='links'||sd.tipo==='arquivos'?'flex':'block'):'none';if(lt>=t){anim(d,lt,t,'sobe',.45);if(o){const v=d.querySelector('.v');v.textContent=viewsTxt(Math.max(.01,(o.views||1)*EZ.sai(P(lt,t+.2,1.2))))+' de views'}}});
  if(lt>tS)cab.style.transform=''}}};

// L22 Editor de imagem (capa): camadas entrando no quadro e no painel de camadas
T.capaeditor=c=>{const S=tela(c,'Editor de imagem — capa.psd','#2b2b2e');const {el,win}=S;
 const ferr=place(mk('div','abs',{background:'#232325'}),0,52,70,WH-52);ferr.innerHTML=['M5 5h14v14H5z','M12 4l8 16H4z','M4 20L20 4','M12 3v18M3 12h18','M6 18c4-8 8-8 12-12'].map(p=>`<svg viewBox="0 0 24 24" style="display:block;width:30px;height:30px;margin:22px auto"><path d="${p}" stroke="#bbb" stroke-width="1.8" fill="none"/></svg>`).join('');win.appendChild(ferr);
 const cv=place(mk('div','abs',{background:'repeating-conic-gradient(#3a3a3d 0 25%,#2f2f32 0 50%) 0 0/40px 40px',overflow:'hidden',boxShadow:'0 0 0 1px #555'}),120,150,1080,608);win.appendChild(cv);
 const pan=place(mk('div','abs',{background:'#232325',borderRadius:'10px',padding:'14px'}),1240,110,350,640);pan.innerHTML='<div style="font-size:21px;font-weight:700;color:#ddd;margin-bottom:12px">Camadas</div>';win.appendChild(pan);
 const cam=c.camadas||[];const tC=c.em||cam.map((_,i)=>.8+i*1.2);
 const ls=cam.map((k,i)=>{let d;if(k.tipo==='fundo'){d=mk('div','abs',{inset:0});d.innerHTML=capa({estilo:k.estilo||'noite',bola:false,dur:' '},60)}
  else if(k.tipo==='img'){d=place(mk('div','abs',{overflow:'hidden',borderRadius:'8px',boxShadow:'0 20px 50px rgba(0,0,0,.6)'}),k.x??60,k.y??60,k.w??460,k.h??490);d.innerHTML=`<img src="${src(k.img)}" style="width:100%;height:100%;object-fit:cover">`}
  else if(k.tipo==='texto'){d=place(mk('div','abs',{fontWeight:900,fontSize:(k.tam||110)+'px',lineHeight:.95,color:k.cor||'#ffe14a',textTransform:'uppercase',WebkitTextStroke:'9px #000',paintOrder:'stroke fill',letterSpacing:'-3px'}),k.x??560,k.y??220,k.w??500);d.innerHTML=k.txt}
  else if(k.tipo==='seta'){d=place(mk('div','abs'),k.x??470,k.y??60,k.w??200,k.w??200);d.innerHTML=SETA_V}
  else if(k.tipo==='brilho'){d=mk('div','abs',{inset:0,background:'radial-gradient(circle at 30% 50%,rgba(255,220,120,.45),transparent 45%)',mixBlendMode:'screen'})}
  else if(k.tipo==='textura'){d=mk('div','abs',{inset:0,background:'repeating-linear-gradient(45deg,rgba(255,255,255,.05) 0 2px,transparent 2px 6px),radial-gradient(circle at 50% 50%,transparent 40%,rgba(0,0,0,.55) 100%)'})}
  cv.appendChild(d);const row=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'12px',background:'#2f2f32',borderRadius:'8px',padding:'8px 12px',fontSize:'20px',color:'#ddd'}),14,56+(cam.length-1-i)*64,322);row.innerHTML=`<span style="width:56px;height:40px;border-radius:4px;background:#555;flex:none"></span>${k.nome||k.tipo}`;pan.appendChild(row);return {d,row}});
 const K=[];ls.forEach((_,i)=>{K.push({t:tC[i]-.05,x:X(1240+170),y:Y(110+56+(cam.length-1-i)*64+28),clique:true,d:.45})});
 const cf=focoCam(c.foco||[{t:.6,x:X(660),y:Y(455),s:1.18}]);
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);ls.forEach(({d,row},i)=>{const t=tC[i];d.style.display=lt>=t?'block':'none';row.style.display=lt>=t?'flex':'none';if(lt>=t){anim(d,lt,t,cam[i].tipo==='texto'?'pop':cam[i].tipo==='fundo'?'blur':'zoom',.55);anim(row,lt,t,'sobe',.35);row.style.background=(i===ls.filter((_,j)=>lt>=tC[j]).length-1)?'#2563eb':'#2f2f32'}})}}};

/* ---------- transições entre cenas (TR-xx) ---------- */
const TRD={subir:.7,lado:.7,zoom:.55,feixe:.6,orbe:.6,dissolve:.45,corte:0};
function trans(tipo,k,papel){ // papel: 'entra' | 'sai'; devolve {tf,op,bl}
 const q=EZ.aula(k);
 switch(tipo){
  case 'subir':return papel==='entra'?{tf:`translateY(${(1-q)*H*1.05}px)`}:{tf:`translateY(${-q*H*1.05}px)`};
  case 'descer':return papel==='entra'?{tf:`translateY(${-(1-q)*H*1.05}px)`}:{tf:`translateY(${q*H*1.05}px)`};
  case 'lado':return papel==='entra'?{tf:`translateX(${(1-q)*W*1.05}px)`}:{tf:`translateX(${-q*W*1.05}px)`};
  case 'zoom':{const s=EZ.aula(k);return papel==='entra'?{tf:`scale(${lerp(.62,1,s)})`,op:cl(k*2.2),bl:(1-s)*16}:{tf:`scale(${1+EZ.entra(k)*.55})`,op:1-cl(k*1.8),bl:EZ.entra(k)*20}}
  case 'feixe':case 'orbe':case 'dissolve':return papel==='entra'?{op:cl((k-.25)/.5),bl:(1-cl((k-.2)/.6))*12}:{op:1-cl(k/.55),bl:cl(k/.55)*12};
  default:if(TRX[tipo])return TRX[tipo](k,papel);return papel==='entra'?{}:{op:0};
 }
}
// edições (grid2…): registram tipos de cena, entradas, transições e ajustes antes da montagem
const TELAS=new Set(['youtube','google','editor','claudeapp','capaeditor']);
(window.AULA_EXT||[]).forEach(f=>f({R,W,H,T,ANX,TRX,TRD,CFG,EZ,P,cl,lerp,mk,place,anim,letras,animLetras,fmt,typed,ic,ICON,src,capa,palco,bez,
 TELAS,tela,janelaApp,focoCam,cursorApp,moveCursor,ytTopo,ytChips,viewsTxt,YTLOGO,LUPA,WX,WY,WW,WH,X,Y,vq}));

/* ---------- montagem ---------- */
const CS=(R.cenas||[]).slice().sort((a,b)=>a.t-b.t);
if(R.cfg)Object.assign(CFG,R.cfg); // ajustes de câmera/tempo por aula (animK: entradas de elemento mais lentas, trK: transições)
CS.forEach((c,i)=>{c.fim=i<CS.length-1?CS[i+1].t:(R.duracao||c.t+4);c._dur=c.fim-c.t;c.ent=c.ent||'zoom';c.trd=c.trd??(TRD[c.ent]??.6)*CFG.trK;
 if(TELAS.has(c.tipo)){c.livre??=true;if(c.batidas==null)c.batidas=false;c.amp??=.3;c.deriva??=.06}});
/* batidas de câmera (CV-01): reenquadramento curto a cada elemento que entra e, sem elemento, a cada ~2 s,
   como na referência (algo novo na tela a cada ~1,9 s). c.batidas=[s...] força; c.batidas=false desliga; R.batidas=false desliga tudo */
const QUADROS=[{s:0,x:0,y:0},{s:.13,x:-110,y:-45},{s:.04,x:90,y:20},{s:.17,x:40,y:-70},{s:.07,x:-80,y:30}];
CS.forEach((c,i)=>{if(R.batidas===false||c.batidas===false){c._bat=[];return}
 if(Array.isArray(c.batidas)){c._bat=c.batidas.slice().sort((a,b)=>a-b);return}
 const fim=c._dur-.9,b=[];let ult=0;
 for(const e of [].concat(c.em??[]).slice().sort((a,b)=>a-b)){if(e>=.9&&e<=fim&&e-ult>=1.2){b.push(e);ult=e}}
 const todos=[0,...b,c._dur].sort((a,b)=>a-b),out=[];
 for(let j=0;j<todos.length-1;j++){const a=todos[j],z=Math.min(todos[j+1],fim+.9),g=z-a;if(j>0)out.push(a);
  if(g>CFG.batGap+.5){const n=Math.ceil(g/CFG.batGap)-1;for(let m=1;m<=n;m++){const x=a+g*m/(n+1);if(x<=fim)out.push(+x.toFixed(2))}}}
 c._bat=out.sort((a,b)=>a-b)});
// cenas largas (texto de borda a borda) reenquadram menos, para nada sair da tela
const AMP={numero:.65,numeros:.6,fluxo:.55,palavra:.6,resultados:.55,lista:.6,compara:.6,titulo:.7,icones:.8,checklist:.8,janela:.75,chat:.75,tempo:.65,cartoes:.8,pasta:.85,logo:.95,imagem:.8};
// caixa do conteúdo da cena (medida uma vez, com tudo já entrado), para a câmera nunca empurrar nada para fora da tela
function caixa(f,c){if(f._cx)return f._cx;const el=f.el,old=el.style.transform,oldD=el.style.display;el.style.display='block';el.style.transform='none';
 const lt=Math.min(c._dur,Math.max(c.trd+.9,1.6,...[].concat(c.em??[]).map(x=>x+1),(c.emDestaque||0)+.6));f.upd(lt);
 const P=palco.getBoundingClientRect(),sc=P.width/W;let x1=1e9,x2=-1e9,y1=1e9,y2=-1e9;
 const add=r=>{if(r.width<2||r.height<2)return;x1=Math.min(x1,(r.left-P.left)/sc);x2=Math.max(x2,(r.right-P.left)/sc);y1=Math.min(y1,(r.top-P.top)/sc);y2=Math.max(y2,(r.bottom-P.top)/sc)};
 const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const rg=document.createRange();let n;while(n=tw.nextNode()){if(!n.textContent.trim())continue;rg.selectNodeContents(n);for(const r of rg.getClientRects())add(r)}
 el.querySelectorAll('*').forEach(e=>{const t=e.tagName;const cs=getComputedStyle(e);if(t==='IMG'||t==='svg'||(cs.backgroundColor&&cs.backgroundColor!=='rgba(0, 0, 0, 0)')||cs.backgroundImage!=='none')add(e.getBoundingClientRect())});
 el.style.transform=old;el.style.display=oldD;if(x1>x2){x1=0;x2=W;y1=0;y2=H}
 return f._cx={x1:Math.max(0,x1),x2:Math.min(W,x2),y1:Math.max(0,y1),y2:Math.min(H,y2)}}
function limita(bx,tx,ty,S){const mx=56,my=40;const lw=bx.x2-bx.x1,lh=bx.y2-bx.y1;
 S=Math.min(S,Math.max(1,(W-2*mx)/Math.max(1,lw)),Math.max(1,(H-2*my)/Math.max(1,lh)));
 const cl2=(v,lo,hi)=>lo>hi?(lo+hi)/2:Math.min(hi,Math.max(lo,v));
 tx=cl2(tx,mx-W/2-S*(bx.x1-W/2),W-mx-W/2-S*(bx.x2-W/2));ty=cl2(ty,my-H/2-S*(bx.y1-H/2),H-my-H/2-S*(bx.y2-H/2));return [tx,ty,S]}
function quadro(c,lt){const a=c.amp??AMP[c.tipo]??.7,q=quadro0(c,lt);return {s:q.s*a,x:q.x*a,y:q.y*a,a}}
function quadro0(c,lt){const B=c._bat;let j=-1;for(let n=0;n<B.length;n++){if(lt>=B[n])j=n;else break}
 if(j<0)return QUADROS[0];const de=QUADROS[j%QUADROS.length],para=QUADROS[(j+1)%QUADROS.length],k=EZ.aula(P(lt,B[j],CFG.batDur)),q=CFG.quadroEsc;
 return {s:lerp(de.s,para.s,k)*q,x:lerp(de.x,para.x,k)*q,y:lerp(de.y,para.y,k)*q}}
const built=new Map();
function get(i){if(!built.has(i)){const c=CS[i];const f=(T[c.tipo]||T.palavra)(c);f.el.style.display='none';cenasEl.appendChild(f.el);built.set(i,f)}return built.get(i)}
// cruzes do fundo (grade de "+" como na referência)
(function(){const cz=document.querySelector('#fundo .cruzes');const pos=[];for(let x=0;x<6;x++)for(let y=0;y<3;y++){pos.push(`${100+x*345}px ${150+y*375}px`)}cz.style.backgroundPosition=pos.map(p=>p).join(',');
 cz.style.backgroundImage=pos.map(()=>'linear-gradient(rgba(255,255,255,.16),rgba(255,255,255,.16)),linear-gradient(rgba(255,255,255,.16),rgba(255,255,255,.16))').join(',');
 cz.style.backgroundSize=pos.map(()=>'1px 13px,13px 1px').join(',');cz.style.backgroundPosition=pos.map(p=>{const [x,y]=p.split(' ');return `${x} calc(${y} - 6px),calc(${x} - 6px) ${y}`}).join(',')})();
// piso em grade com perspectiva (como na referência, de y≈850 para baixo)
(function(){const g=document.querySelector('#fundo .grade');g.removeAttribute('style');g.style.cssText='position:absolute;left:0;top:0;width:2040px;height:1200px;background:none;transform:none;-webkit-mask-image:none';
 const cv=document.createElement('canvas');cv.width=2040;cv.height=1200;g.appendChild(cv);const x=cv.getContext('2d');const hz=760,vx=1020,y0=880;
 x.lineWidth=1.2;for(let i=0;i<14;i++){const y=y0+Math.pow(i/13,1.7)*330;const a=.05+.22*(i/13);x.strokeStyle=`rgba(255,185,100,${a})`;x.beginPath();x.moveTo(0,y);x.lineTo(2040,y);x.stroke()}
 for(let i=-24;i<=24;i++){const xb=vx+i*170;const a=.18;x.strokeStyle=`rgba(255,185,100,${a})`;x.beginPath();const k=(y0-hz)/(1200-hz);x.moveTo(vx+(xb-vx)*k,y0);x.lineTo(xb,1200);x.stroke()}
 const gr=x.createLinearGradient(0,y0,0,1200);gr.addColorStop(0,'rgba(0,0,0,1)');gr.addColorStop(.35,'rgba(0,0,0,0)');x.globalCompositeOperation='destination-out';x.fillStyle=gr;x.fillRect(0,y0,2040,330)})();
// partículas de luz no fundo (determinísticas)
const PART=[];(function(){const f=document.getElementById('fundo');let sd=11;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 for(let i=0;i<46;i++){const d=mk('div',null,{position:'absolute',borderRadius:'50%',background:'rgba(255,225,160,.8)',boxShadow:'0 0 8px 2px rgba(255,180,80,.5)'});const r=1.5+rnd()*3;d.style.width=d.style.height=r+'px';f.appendChild(d);PART.push({d,x:rnd()*2040,y:rnd()*1200,v:8+rnd()*22,a:.15+rnd()*.5,f:rnd()*6})}})();
// apresentador opcional (foto recortada em PNG)
if(R.apresentador){apresEl.style.backgroundImage=`url("${src(R.apresentador)}")`}
const fxNodes={};
function fxNode(i,tipo){const k=i+tipo;if(!fxNodes[k]){const e=mk('div',tipo==='feixe'?'fx-feixe':tipo==='orbe'?'fx-orbe':'fx-flash');fxEl.appendChild(e);fxNodes[k]=e}return fxNodes[k]}

// nome da aula (R.aula={nome,numero,ate}): selo no canto no começo do vídeo, na paleta do curso (todas as aulas novas)
const AULA_TAG=R.aula&&R.aula.nome?(()=>{const e=mk('div',null,{position:'absolute',left:'60px',top:'48px',display:'flex',alignItems:'center',gap:'0',zIndex:90,borderRadius:'40px',overflow:'hidden',boxShadow:'0 16px 40px rgba(0,0,0,.45)',fontFamily:'var(--fonte)'});
 e.innerHTML=`<span style="background:#ffb21e;color:#141008;font-weight:800;font-size:26px;letter-spacing:2px;padding:14px 24px">AULA${R.aula.numero?' '+R.aula.numero:''}</span><span style="background:rgba(14,10,6,.9);color:#fff;font-weight:700;font-size:28px;padding:14px 28px 14px 22px;white-space:nowrap">${R.aula.nome}</span>`;palco.appendChild(e);return e})():null;
let camFundo={s:0,x:0,y:0};
function seek(t){
 if(AULA_TAG){const ini=R.aula.ini??.6,ate=R.aula.ate??6.5,on=t>=ini&&t<ate;AULA_TAG.style.display=on?'flex':'none';if(on){const k=EZ.mola(P(t,ini,.6)),o=P(t,ate-.4,.4);AULA_TAG.style.transform=`translateX(${(1-k)*-520+o*-520}px)`;AULA_TAG.style.opacity=cl((t-ini)*4)*(1-o)}}
 const fundo=document.getElementById('fundo');const dr=(Math.sin(t*.35)+1)/2,dr2=(Math.cos(t*.23)+1)/2;camFundo={s:0,x:0,y:0};fundo.querySelector('.luz').style.transform=`translateX(${dr2*120}px)`;
 for(const p of PART){const y=((p.y-p.v*t)%1200+1200)%1200;p.d.style.left=(p.x+Math.sin(t*.5+p.f)*20)+'px';p.d.style.top=y+'px';p.d.style.opacity=p.a*(.6+.4*Math.sin(t*1.3+p.f))}
 for(const [i,f] of built)f.el.style.display='none';
 Object.values(fxNodes).forEach(e=>e.style.display='none');
 for(let i=0;i<CS.length;i++){const c=CS[i],nx=CS[i+1];
  const visIni=c.t,visFim=nx?nx.t+nx.trd:c.fim;if(t<visIni||t>visFim)continue;
  const f=get(i);f.el.style.display='block';const lt=t-c.t;f.upd(lt);
  let tf='',op=1,bl=0,mb=0;
  // deriva da "câmera" dentro da cena (CV-04)
  const kd=EZ.suave(P(lt,0,Math.max(1,c._dur)));const dv=c.deriva??CFG.deriva,lado=(i%2?1:-1);const qd=quadro(c,lt);const dl=Math.min(c._dur*34,260)*Math.max(qd.a,.7)*dv/.18;const [ctx,cty,cS]=(c.livre?(a,b,d)=>[a,b,d]:(x,y,z)=>limita(caixa(f,c),x,y,z))(lado*kd*dl+qd.x,-dv*kd*160*qd.a+qd.y,(1+dv*kd*qd.a)*(1+qd.s)*(c.escala??(TELAS.has(c.tipo)?1:CFG.escala)));f.upd(lt);const rs=c.respira??CFG.respira,rx=rs?Math.sin(lt*.83+i*1.7)*rs*30:0,ry=rs?Math.cos(lt*.61+i*2.3)*rs*18:0,rz=rs?1+rs*.025*(.5-.5*Math.cos(lt*.47)):1;tf+=` translate(${ctx+rx}px,${cty+ry}px) scale(${cS*rz})`;if(t>=c.t)camFundo=quadro0(c,lt);
  if(lt<c.trd&&i>0){const r=trans(c.ent,lt/c.trd,'entra');tf=(r.tf||'')+tf;op*=r.op??1;bl+=r.bl||0;mb+=r.mb||0}
  if(nx&&t>nx.t){const r=trans(nx.ent,cl((t-nx.t)/nx.trd),'sai');tf=(r.tf||'')+tf;op*=r.op??1;bl+=r.bl||0;mb+=r.mb||0}
  if(!f._vq)f._vq=[...f.el.querySelectorAll('img[data-v]')];for(const im of f._vq){const n=+(im.dataset.n||VQ_N),k=Math.max(0,Math.floor((lt-(+im.dataset.t0||0))*VQ_FPS))%n;const sr=src(vq(im.dataset.v,k));if(im._s!==sr){im._s=sr;im.src=sr}}
  f.el.style.transform=tf;f.el.style.opacity=op;f.el.style.filter=mb>1?`url(#mb${Math.min(12,Math.round(mb/8))})`+(bl>.3?` blur(${bl.toFixed(1)}px)`:''):(bl>.3?`blur(${bl.toFixed(1)}px)`:'none');f.el.style.zIndex=i;
  // efeitos de tela na entrada
  if(i>0&&(c.ent==='feixe'||c.ent==='orbe'||c.flash)&&lt<c.trd+.2){const k=cl(lt/(c.trd+.2));
   if(c.ent==='feixe'){const e=fxNode(i,'feixe');e.style.display='block';e.style.left=(lerp(-600,W+200,EZ.aula(k)))+'px';e.style.opacity=Math.sin(k*Math.PI)}
   if(c.ent==='orbe'){const e=fxNode(i,'orbe');e.style.display='block';const s=lerp(80,2600,EZ.sai(k));e.style.width=e.style.height=s+'px';e.style.left=(W/2-s/2)+'px';e.style.top=(H*.3-s/2)+'px';e.style.opacity=Math.sin(Math.min(1,k*1.3)*Math.PI)*.95}
   if(c.flash){const e=fxNode(i,'flash');e.style.display='block';e.style.opacity=(1-k)*.6}}
 }
 fundo.style.transform=`translate(${dr*-40+camFundo.x*.7}px,${dr2*-22+camFundo.y*.7}px) scale(${1.05*(1+camFundo.s*.9)})`;
 // cursor: R.cursor = [{t,x,y,clique}]
 const cu=R.cursor||[];if(cu.length){let a=null,b=null;for(const k of cu){if(k.t<=t)a=k;else{b=k;break}}
  if(a&&!a.esconde){cursorEl.style.display='block';let x=a.x,y=a.y;if(b&&!b.esconde){const k=EZ.aula(P(t,b.t-(b.dur||.6),b.dur||.6));x=lerp(a.x,b.x,k);y=lerp(a.y,b.y,k)}
   cursorEl.style.left=x+'px';cursorEl.style.top=y+'px';const ck=cu.filter(k=>k.clique&&t>=k.t&&t<k.t+.45).pop();const ring=cursorEl.querySelector('i');
   if(ck){const k=P(t,ck.t,.45);ring.style.opacity=1-k;ring.style.transform=`scale(${.3+k})`;cursorEl.querySelector('svg').style.transform=`scale(${1-.15*Math.sin(Math.min(1,k*3)*Math.PI)})`}else ring.style.opacity=0}
  else cursorEl.style.display='none'}
 // apresentador: R.apresTrechos=[[ini,fim],...]
 if(R.apresentador){const tr=(R.apresTrechos||[]).find(([a,b])=>t>=a-.6&&t<=b+.6);if(tr){apresEl.style.display='block';const kin=EZ.aula(P(t,tr[0]-.6,.6)),kout=EZ.entra(P(t,tr[1],.6));apresEl.style.transform=`translate(${(1-kin)*500+kout*500}px,${(1-kin)*200}px)`}else apresEl.style.display='none'}
}
function fit(){const s=Math.min(innerWidth/W,innerHeight/H);palco.style.transform=`scale(${s})`;palco.style.left=((innerWidth-W*s)/2)+'px';palco.style.top=((innerHeight-H*s)/2)+'px'}
addEventListener('resize',fit);fit();
window.seek=seek;window.DUR=R.duracao||(CS.length?CS[CS.length-1].fim:8);
window.pronto=()=>Promise.all([document.fonts.ready,...[...document.images].filter(i=>!i.complete).map(i=>new Promise(r=>{i.onload=i.onerror=r}))]);
// pré-carrega todas as cenas (as imagens começam a baixar já)
CS.forEach((c,i)=>get(i));
// prévia ao vivo no navegador: ?play
if(new URLSearchParams(location.search).has('play')){const t0=performance.now();const au=R.audio?new Audio(src(R.audio)):null;if(au)au.play().catch(()=>{});(function loop(){seek(au?au.currentTime:(performance.now()-t0)/1000);requestAnimationFrame(loop)})()}else seek(+(new URLSearchParams(location.search).get('t')||0));
window.__ok=true;
})();
