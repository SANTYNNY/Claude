/* Edição grid2 (cerebro-aula/grid2/LEIA-PRIMEIRO.md): aula escura, acento amarelo-laranja único (paleta do curso; era lima na referência), ícones em quadrados escuros,
   serifada itálica + rótulos mono, chicote horizontal com borrão (TR2-01), entrada pela direita com giro 3D (EL2-01).
   Só age quando o roteiro tem edicao:'grid2'. Peças G01–G20 viram tipos de cena "g_*". */
(window.AULA_EXT=window.AULA_EXT||[]).push(function(A){
const {R,W,H,T,ANX,TRX,TRD,CFG,EZ,P,cl,lerp,mk,place,anim,fmt,typed,ic,ICON,src,palco,bez}=A;
const LIMA='#ffb21e',TX='#f2f2f2',TX2='#8a8f91';
/* ---------- ícones extras (valem nas duas edições) ---------- */
const S=(d)=>`<svg viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
Object.assign(ICON,{
 dolar:S('<path d="M32 6v52M44 18c-2-5-7-7-12-7-7 0-12 4-12 9 0 12 25 7 25 20 0 6-6 10-13 10-6 0-11-3-13-8"/>'),
 real:'<svg viewBox="0 0 64 64"><text x="32" y="44" text-anchor="middle" font-family="Inter Display,Inter" font-weight="800" font-size="30" fill="#fff">R$</text></svg>',
 loja:S('<path d="M8 24l5-14h38l5 14M8 24h48v6a8 8 0 0 1-16 0 8 8 0 0 1-16 0 8 8 0 0 1-16 0zM12 34v22h40V34M26 56V42h12v14"/>'),
 camisa:S('<path d="M22 8l-14 8 6 12 6-3v31h24V25l6 3 6-12-14-8c-2 5-6 7-10 7s-8-2-10-7z"/>'),
 coroa:S('<path d="M8 22l12 10 12-18 12 18 12-10-5 28H13z" fill="rgba(255,178,30,.18)"/><path d="M13 56h38"/>'),
 maos:S('<path d="M4 30l10-10 10 4 8-4 8 4 10-4 10 10M14 20l-6 22 14 12 6-4M50 20l6 22-14 12M24 34l8 8M30 30l8 8M36 28l6 6"/>'),
 email:S('<rect x="6" y="14" width="52" height="36" rx="5"/><path d="M8 17l24 18 24-18"/>'),
 conversa:S('<path d="M32 8a24 24 0 0 0-21 36L8 56l12-3a24 24 0 1 0 12-45z"/><path d="M24 26c0 8 6 14 14 14l3-4-5-3-3 2c-3-1-5-3-6-6l2-3-3-5z"/>'),
 olho:S('<path d="M4 32s10-18 28-18 28 18 28 18-10 18-28 18S4 32 4 32z"/><circle cx="32" cy="32" r="8"/>'),
 controle:S('<path d="M18 20h28a12 12 0 0 1 12 12l2 12a6 6 0 0 1-11 4l-5-6H20l-5 6a6 6 0 0 1-11-4l2-12a12 12 0 0 1 12-12z"/><path d="M20 28v10M15 33h10"/><circle cx="42" cy="30" r="2.5"/><circle cx="48" cy="36" r="2.5"/>'),
 titulo:S('<path d="M10 14h44M32 14v38M22 52h20"/>'),
 copia:S('<rect x="20" y="20" width="32" height="36" rx="4"/><path d="M14 44V12a4 4 0 0 1 4-4h26"/>'),
 banco:S('<path d="M6 24L32 8l26 16zM10 28v20M22 28v20M42 28v20M54 28v20M6 54h52"/>'),
 troca:S('<path d="M10 22h40M40 12l10 10-10 10M54 42H14M24 32L14 42l10 10"/>'),
 shorts:S('<rect x="16" y="6" width="32" height="52" rx="8"/><path d="M28 24l12 8-12 8z" fill="#fff"/>'),
 inscritos:S('<circle cx="26" cy="22" r="10"/><path d="M6 56c2-11 10-17 20-17s18 6 20 17M48 20v14M41 27h14"/>'),
 presente:S('<rect x="8" y="26" width="48" height="30" rx="3"/><path d="M4 18h56v8H4zM32 18v38M32 18c-4-10-16-12-16-4 0 4 8 4 16 4zM32 18c4-10 16-12 16-4 0 4-8 4-16 4z"/>'),
 tempo:S('<circle cx="32" cy="34" r="22"/><path d="M32 22v12l8 6M26 6h12M32 6v6"/>'),
 tendencia:S('<path d="M6 50l16-16 10 8 24-26"/><path d="M42 16h14v14"/>'),
 'x-vermelho':'<svg viewBox="0 0 64 64"><path d="M16 16l32 32M48 16L16 48" stroke="#e5484d" stroke-width="8" stroke-linecap="round"/></svg>',
 cheque:`<svg viewBox="0 0 64 64"><path d="M14 33l12 12 24-26" fill="none" stroke="${LIMA}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>`
});
if(R.edicao!=='grid2')return;

/* ---------- visual (tokens --g2-*) ---------- */
document.body.classList.add('g2');
const css=`
@font-face{font-family:"Instrument Serif";font-style:italic;src:url(fontes/InstrumentSerif-Italic.ttf)}
@font-face{font-family:"Instrument Serif";font-style:normal;src:url(fontes/InstrumentSerif-Regular.ttf)}
.g2 #fundo{background:radial-gradient(ellipse 58% 52% at 50% 60%,#1f2b2c 0%,#172021 38%,#111516 62%,#07080a 100%)}
.g2 #fundo .grade,.g2 #fundo .cruzes,.g2 #fundo .feixe-fundo{display:none}
.g2 #fundo .luz{left:20%;top:20%;width:60%;height:70%;background:radial-gradient(ellipse at center,rgba(70,110,105,.16),transparent 65%);filter:blur(40px)}
.g2 #fundo>div:not(.luz):not(.grade):not(.cruzes):not(.feixe-fundo){display:none}
.g2 #palco::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:70;opacity:.06;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.g2 .g2-q{position:absolute;border-radius:24%;background:linear-gradient(180deg,#2b2c2f 0%,#19191b 55%,#141416 100%);
 box-shadow:0 34px 70px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.16),0 0 0 1.5px rgba(255,255,255,.07);display:flex;align-items:center;justify-content:center}
.g2 .g2-q svg,.g2 .g2-q img{width:52%;height:52%}
.g2 .g2-rot{position:absolute;font-family:"JetBrains Mono",monospace;font-weight:700;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:${LIMA};white-space:nowrap}
.g2 .g2-serif{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400;letter-spacing:-.01em}
.g2 .g2-ui{font-family:"Inter Display","Inter",sans-serif}
.g2 .g2-pill{display:inline-flex;align-items:center;border:2px solid rgba(255,255,255,.6);border-radius:14px;padding:4px 14px;font-size:26px;font-weight:600;color:${TX};margin-right:8px}
.g2 .g2-card{position:absolute;border-radius:28px;background:linear-gradient(180deg,#232427 0%,#17181a 100%);box-shadow:0 34px 80px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.12),0 0 0 1.5px rgba(255,255,255,.07)}
.g2 .g2-trac{position:absolute;border:2.5px dashed rgba(255,255,255,.28);border-radius:26px}
.g2 .g2-lima{color:${LIMA}}
`;
document.head.appendChild(mk('style',null,null,css));
// filtros de borrão horizontal (TR2-01): mb1…mb12
const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.setAttribute('width',0);svg.setAttribute('height',0);svg.style.position='absolute';
svg.innerHTML=Array.from({length:12},(_,i)=>`<filter id="mb${i+1}" x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation="${(i+1)*2.6} 0"/></filter>`).join('');
document.body.appendChild(svg);

/* ---------- câmera do grid2: menos batidas, reenquadres menores, quase sem flutuar ---------- */
CFG.batGap=2.1;CFG.quadroEsc=1.6;CFG.batDur=.5;CFG.deriva=.28;CFG.flut=12;CFG.escala=1.22;CFG.respira=1.6;



/* ---------- entradas (EL2-xx) ---------- */
const chic=bez(.6,0,.2,1);   // V02→V04: arranca forte e freia (chicote medido: 0,2 s acelera, 0,15 s freia)
ANX.g2=(k)=>{const q=EZ.sai(k);return {tf:`perspective(1400px) translateX(${(1-q)*520}px) rotateY(${-(1-q)*26}deg)`,op:cl(k*2.4),bl:(1-q)*14}};   // EL2-01
ANX.g2mola=(k)=>{const q=EZ.mola(k);return {tf:`perspective(1400px) translateX(${(1-q)*520}px) rotateY(${-(1-q)*22}deg)`,op:cl(k*2.4),bl:cl(1-k*1.6)*14}}; // EL2-01 com rebote
ANX.pouso=(k)=>{const q=EZ.sai(k);return {tf:`scale(${lerp(.92,1,q)})`,op:cl(k*2.2),bl:(1-q)*9}};   // EL2-02
ANX.desce=(k)=>{const q=EZ.sai(k);return {tf:`translateY(${-(1-q)*40}px)`,op:cl(k*2.2),bl:(1-q)*8}};

/* ---------- transição TR2-01 chicote ---------- */
TRD.chicote=.45;
TRX.chicote=(k,papel)=>{const q=chic(k),v=Math.abs(chic(Math.min(1,k+.02))-chic(Math.max(0,k-.02)))/.04;const mb=v*34;
 return papel==='entra'?{tf:`translateX(${(1-q)*W*1.08}px)`,mb}:{tf:`translateX(${-q*W*1.08}px)`,mb}};

/* ---------- utilidades ---------- */
const flat=e=>{e._flut=false;return e};
function rot(el,txt,y,x){if(!txt)return null;const r=mk('div','g2-rot',null,txt);el.appendChild(r);if(x==null){r.style.left='0';r.style.width=W+'px';r.style.textAlign='center'}else r.style.left=x+'px';r.style.top=y+'px';return r}
function quad(par,x,y,s,icone){const q=place(mk('div','g2-q',null,ic(icone)),x,y,s,s);par.appendChild(q);return q}
const emDe=(c,i,pad)=>(c.em&&c.em[i]!=null)?c.em[i]:pad;

/* G01/G02/G19 — fileira de ícones em quadrados escuros (com pílulas numeradas, barra colorida, ligação, destaque) */
T.g_icones=c=>{const el=mk('div','cena');const it=c.itens||[],n=it.length,sz=c.tam||(n>4?170:210),gap=c.gap||(c.liga?150:(n>4?70:110));
 const tot=n*sz+(n-1)*gap,x0=(W-tot)/2,y=c.y??(H-sz)/2-(c.frase?80:30);const R_=rot(el,c.rotulo,y-110);const ps=[],ls=[],lk=[];
 it.forEach((o,i)=>{const x=x0+i*(sz+gap);const q=flat(quad(el,x,y,sz,o.icone));ps.push(q);
  let lab='';if(o.pilula)lab+=`<span class="g2-pill">${o.pilula}</span>`;if(o.nome)lab+=o.pilula?`<span class="g2-pill">${o.nome}</span>`:`<span style="font-weight:700;font-size:${sz>190?34:30}px">${o.nome}</span>`;
  const l=flat(place(mk('div','abs g2-ui',{textAlign:'center',color:TX,whiteSpace:'nowrap'},lab+(o.sub?`<div style="font-size:24px;color:${TX2};margin-top:8px;font-weight:500">${o.sub}</div>`:'')),x-60,y+sz+26,sz+120));el.appendChild(l);
  if(o.barra){l.innerHTML+=`<div class="br" style="margin:16px auto 0;height:7px;border-radius:4px;width:0;background:${o.barra}"></div>`}ls.push(l);
  if(c.liga&&i<n-1){const a=flat(place(mk('div','abs',{borderTop:'3px dashed rgba(255,255,255,.3)'}),x+sz+24,y+sz/2,gap-48,3));el.appendChild(a);lk.push(a)}});
 let ring=null,pil=null;if(c.destaque!=null){const x=x0+c.destaque*(sz+gap);ring=flat(place(mk('div','abs',{borderRadius:'50%',border:`6px solid ${LIMA}`,boxShadow:`0 0 30px ${LIMA}88, inset 0 0 20px ${LIMA}44`}),x-34,y-34,sz+68,sz+68));el.insertBefore(ring,el.firstChild);
  if(c.pilulaDestaque){pil=flat(place(mk('div','abs g2-ui',{background:LIMA,color:'#111',fontWeight:700,fontSize:'26px',borderRadius:'14px',padding:'6px 18px',whiteSpace:'nowrap',},c.pilulaDestaque),x+sz/2,y+sz+60));el.appendChild(pil)}}
 let fr=null;if(c.frase){fr=flat(place(mk('div','abs g2-serif',{textAlign:'center',fontSize:(c.frase.tam||76)+'px',color:c.frase.cor||LIMA}),0,y+sz+(it.some(o=>o.sub||o.barra)?150:110),W));fr.innerHTML=c.frase.txt;el.appendChild(fr)}
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);ps.forEach((q,i)=>{const t0=emDe(c,i,.1+i*.18);anim(q,lt,t0,c.entrada||'g2mola',.55);anim(ls[i],lt,t0+.15,'pouso',.4);const b=ls[i].querySelector('.br');if(b)b.style.width=(EZ.sai(P(lt,t0+.4,.6))*100)+'%';
   if(c.apaga&&c.destaque!=null&&i!==c.destaque){const k=P(lt,c.apaga,.4);q.style.opacity=Math.min(+q.style.opacity,1-.75*k);ls[i].style.opacity=Math.min(+ls[i].style.opacity,1-.75*k)}});
  lk.forEach((a,i)=>{const k=EZ.sai(P(lt,emDe(c,i+1,.1+(i+1)*.18)-.1,.4));a.style.opacity=k;a.style.transformOrigin='0 0';a.style.transform=`scaleX(${k})`});
  if(ring){const t0=c.emDestaque??1.2,k=P(lt,t0,.5);ring.style.opacity=cl(k*2);ring.style.transform=`scale(${lerp(1.25,1,EZ.sai(k))})`}
  if(pil){pil._base='translateX(-50%)';anim(pil,lt,(c.emDestaque??1.2)+.2,'pouso',.4)}
  if(fr)anim(fr,lt,c.frase.em??1.2,'pouso',.5)}}};

/* G18 — frase serifada itálica no centro (com barra fina que enche, rótulo e linha de apoio) */
T.g_frase=c=>{const el=mk('div','cena');const tam=c.tam||150,y=c.y??(H-tam)/2-(c.barra?40:0)-(c.sub?30:0);const R_=rot(el,c.rotulo,y-70);
 const f=flat(place(mk('div','abs g2-serif',{textAlign:'center',fontSize:tam+'px',lineHeight:1.05,color:c.cor||TX}),0,y,W));f.innerHTML=c.txt||'';el.appendChild(f);
 let b=null,bf=null;if(c.barra){b=flat(place(mk('div','abs',{height:'26px',borderRadius:'13px',background:'rgba(255,255,255,.07)',boxShadow:'inset 0 1px 0 rgba(255,255,255,.06)'}),(W-(c.barra.w||1000))/2,y+tam*1.25+20,c.barra.w||1000));bf=mk('div',null,{height:'100%',borderRadius:'13px',width:'0',background:LIMA,boxShadow:`0 0 24px ${LIMA}66`});b.appendChild(bf);el.appendChild(b)}
 let s=null;if(c.sub){s=flat(place(mk('div','abs g2-ui',{textAlign:'center',fontSize:'34px',fontWeight:500,color:TX2}),0,y+tam*1.25+(c.barra?80:10),W));s.innerHTML=c.sub;el.appendChild(s)}
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(f,lt,.05,'pouso',.55);if(b){anim(b,lt,.25,'pouso',.4);bf.style.width=(cl(c.barra.de??0)+(cl(c.barra.ate??1)-cl(c.barra.de??0))*EZ.suave(P(lt,c.barra.em??.6,c.barra.dur||1.6)))*100+'%'}if(s)anim(s,lt,c.emSub??.5,'pouso',.45)}}};

/* G04 — contador que rola (dígitos sobem como roleta) */
T.g_numero=c=>{const el=mk('div','cena');const tam=c.tam||230,y=c.y??(H-tam)/2-40;const R_=rot(el,c.rotulo,y-60);
 const n=flat(place(mk('div','abs g2-ui',{textAlign:'center',fontWeight:700,fontSize:tam+'px',letterSpacing:'-.03em',color:c.cor||TX,lineHeight:1,fontVariantNumeric:'tabular-nums'}),0,y,W));el.appendChild(n);
 let s=null;if(c.sub){s=flat(place(mk('div','abs',{textAlign:'center'}),0,y+tam+40,W));s.innerHTML=c.sub;s.className='abs g2-serif';s.style.fontSize='64px';s.style.color=c.corSub||LIMA;el.appendChild(s)}
 const dec=c.dec||0,mil=v=>{const p=fmt(v,dec).split(',');p[0]=p[0].replace(/\B(?=(\d{3})+(?!\d))/g,'.');return p.join(',')};
 const ext=(c.marcos||[]).map(m=>Object.assign({},m));
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(n,lt,.05,'pouso',.45);
  let de=c.de??0,ate=c.ate,t0=c.em??.3,d=c.dur||1.1;for(const m of ext){if(lt>=m.em){de=ate;ate=m.ate;t0=m.em;d=m.dur||.9}}
  const k=EZ.sai(P(lt,t0,d)),v=lerp(de,ate,k);const txt=(c.prefixo||'')+mil(v)+(c.sufixo||'');
  const fr=(k<1&&k>0)?((v*Math.pow(10,dec))%1):0;n.innerHTML=`<span style="display:inline-block;transform:translateY(${-fr*.12}em);filter:${k<1&&k>0?'blur(1.5px)':'none'}">${txt}</span>`;
  if(s)anim(s,lt,c.emSub??(t0+d*.6),'pouso',.45)}}};

/* G09 — anel de progresso lima com número no centro */
T.g_anel=c=>{const el=mk('div','cena');const r=c.raio||210,cx=W/2,cy=c.y??H/2+20;const R_=rot(el,c.rotulo,cy-r-90);
 const sv=flat(place(mk('div','abs',null,`<svg width="${2*r+40}" height="${2*r+40}" viewBox="0 0 ${2*r+40} ${2*r+40}"><circle cx="${r+20}" cy="${r+20}" r="${r}" stroke="rgba(255,255,255,.18)" stroke-width="22" fill="none"/><circle class="ar" cx="${r+20}" cy="${r+20}" r="${r}" stroke="${LIMA}" stroke-width="24" fill="none" stroke-linecap="round" transform="rotate(-90 ${r+20} ${r+20})" style="filter:drop-shadow(0 0 14px ${LIMA}aa)"/></svg>`),cx-r-20,cy-r-20));el.appendChild(sv);
 const n=flat(place(mk('div','abs g2-ui',{textAlign:'center',fontWeight:700,fontSize:(c.tamNum||120)+'px',color:TX,lineHeight:1}),cx-r,cy-(c.tamNum||120)*.62,2*r));el.appendChild(n);
 const sub=c.sub?flat(place(mk('div','g2-rot',{color:TX2,fontSize:'18px',textAlign:'center'},c.sub),cx-r,cy+(c.tamNum||120)*.5,2*r)):null;if(sub)el.appendChild(sub);
 const L=2*Math.PI*r,ar=sv.querySelector('.ar');ar.setAttribute('stroke-dasharray',L);
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(sv,lt,.05,'pouso',.5);anim(n,lt,.15,'pouso',.4);if(sub)anim(sub,lt,.3,'pouso',.4);
  const k=EZ.sai(P(lt,c.em??.4,c.dur||1.4)),v=(c.pct||0)*k;ar.setAttribute('stroke-dashoffset',L*(1-v/100));n.textContent=(c.prefixo||'')+fmt(v,c.dec||0)+(c.sufixo??'%')}}};

/* G05 — caixas tracejadas numeradas que viram cartões com ícone e legenda */
T.g_caixas=c=>{const el=mk('div','cena');const it=c.itens||[],n=it.length,sz=c.tam||(n>4?190:230),gap=c.gap||(n>4?44:80),tot=n*sz+(n-1)*gap,x0=(W-tot)/2,y=c.y??(H-sz)/2-40;
 const R_=rot(el,c.rotulo,y-110);const B=[];
 it.forEach((o,i)=>{const x=x0+i*(sz+gap);const tr=flat(place(mk('div','g2-trac g2-serif',{display:'flex',alignItems:'center',justifyContent:'center',fontSize:(sz*.5)+'px',color:LIMA}),x,y,sz,sz));tr.textContent=i+1;el.appendChild(tr);
  const q=flat(quad(el,x,y,sz,o.icone));const nm=mk('div','abs g2-serif',{left:'14px',top:'6px',fontSize:'40px',color:LIMA},String(i+1));q.appendChild(nm);
  const lb=flat(place(mk('div','abs g2-ui',{textAlign:'center',fontSize:(o.txt&&o.txt.length>16?26:30)+'px',fontWeight:600,color:TX,lineHeight:1.2}),x-70,y+sz+28,sz+140));lb.innerHTML=o.txt||'';el.appendChild(lb);
  let a=null;if(i<n-1){a=flat(place(mk('div','abs',{borderTop:'3px dashed rgba(255,255,255,.3)'}),x+sz+10,y+sz/2,gap-20,3));el.appendChild(a)}B.push({tr,q,lb,a})});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);B.forEach((b,i)=>{anim(b.tr,lt,.05+i*.08,'pouso',.4);const t0=emDe(c,i,.6+i*.7);const k=P(lt,t0,.5);
   b.q.style.display=lt>=t0?'flex':'none';if(lt>=t0){anim(b.q,lt,t0,'g2mola',.5);b.tr.style.opacity=1-cl(k*2)}anim(b.lb,lt,t0+.15,'pouso',.4);if(lt<t0)b.lb.style.opacity=0;
   if(b.a){const kk=EZ.sai(P(lt,emDe(c,i+1,.6+(i+1)*.7)-.25,.35));b.a.style.opacity=kk;b.a.style.transformOrigin='0 0';b.a.style.transform=`scaleX(${kk})`}})}}};

/* G06 — trilha de pílulas ligadas; a etapa atual acende em lima */
T.g_trilha=c=>{const el=mk('div','cena');const it=c.itens||[];const y=c.y??H/2-30;const R_=rot(el,c.rotulo,y-110);
 const row=flat(place(mk('div','abs g2-ui',{display:'flex',alignItems:'center',justifyContent:'center',gap:'18px'}),0,y,W));el.appendChild(row);
 const ps=it.map((t,i)=>{if(i){row.appendChild(mk('span',null,{width:'34px',borderTop:'3px solid rgba(255,255,255,.25)'}))}const p=mk('span',null,{fontSize:(c.fs||34)+'px',fontWeight:600,padding:'14px 30px',borderRadius:'40px',background:'rgba(255,255,255,.08)',color:TX2,whiteSpace:'nowrap'},t);row.appendChild(p);return p});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(row,lt,.05,'pouso',.45);let at=-1;ps.forEach((p,i)=>{const t0=emDe(c,i,.5+i*.8);if(lt>=t0)at=i});
  ps.forEach((p,i)=>{const t0=emDe(c,i,.5+i*.8),k=P(lt,t0,.3);const on=i<=at;p.style.background=on?`rgba(255,178,30,${.25+.75*k})`:'rgba(255,255,255,.08)';p.style.color=on&&k>.5?'#141414':TX2;p.style.boxShadow=i===at?`0 0 28px ${LIMA}77`:'none';p.style.transform=i===at?`scale(${1+.08*Math.sin(cl(k)*Math.PI)})`:''})}}};

/* G10 — cartão de valor/plano (rótulo mono + ícone + valor grande) */
T.g_cartao=c=>{const el=mk('div','cena');const it=c.itens||[c];const n=it.length,w=c.w||(n>1?560:640),h=c.h||300,gap=70,tot=n*w+(n-1)*gap,x0=(W-tot)/2,y=c.y??(H-h)/2;
 const R_=rot(el,c.rotulo,y-80);const cs=it.map((o,i)=>{const x=x0+i*(w+gap);const d=flat(place(mk('div','g2-card'),x,y,w,h));
  d.innerHTML=`<div style="position:absolute;left:40px;top:36px;display:flex;align-items:center;gap:16px"><div style="width:54px;height:54px">${ic(o.icone||'dinheiro')}</div><span class="g2-rot" style="position:static;color:${TX2};font-size:20px">${o.titulo||''}</span></div>
  <div class="g2-ui vv" style="position:absolute;left:40px;bottom:${o.sub?86:46}px;font-size:${o.tam||110}px;font-weight:700;letter-spacing:-.03em;color:${o.cor||TX}">${o.valor||''}</div>
  ${o.sub?`<div class="g2-ui" style="position:absolute;left:42px;bottom:36px;font-size:30px;color:${TX2};font-weight:500">${o.sub}</div>`:''}`;
  if(o.lima)d.style.boxShadow+=`,0 0 0 3px ${LIMA},0 0 40px ${LIMA}55`;el.appendChild(d);return d});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);cs.forEach((d,i)=>anim(d,lt,emDe(c,i,.1+i*.35),'g2',.55))}}};

/* comparação de duas plataformas linha a linha (cabeçalho com ícone, linhas que entram, vencedora em lima) */
T.g_compara=c=>{const el=mk('div','cena');const L=c.linhas||[],w=c.w||1500,x=(W-w)/2,rh=c.rh||104,hh=150,y=c.y??(H-(hh+L.length*rh))/2+20;const R_=rot(el,c.rotulo,y-70);
 const col=[x+w*.36,x+w*.68],cw=w*.3;const cab=[c.a,c.b].map((o,j)=>{const d=flat(place(mk('div','abs g2-ui',{display:'flex',alignItems:'center',gap:'20px',fontSize:'44px',fontWeight:700,color:TX}),col[j],y,cw,hh-30));d.innerHTML=`<div class="g2-q" style="position:relative;width:96px;height:96px;flex:none">${ic(o.icone||'troca')}</div><span>${o.nome}</span>`;el.appendChild(d);return d});
 const rows=L.map((l,i)=>{const yy=y+hh+i*rh;const r=flat(place(mk('div','abs g2-ui'),x,yy,w,rh-14));r.style.borderTop='1.5px solid rgba(255,255,255,.08)';
  r.innerHTML=`<div style="position:absolute;left:20px;top:28px;font-size:30px;color:${TX2};font-weight:500">${l.rot}</div>`+[l.a,l.b].map((v,j)=>`<div class="v${j}" style="position:absolute;left:${col[j]-x}px;top:20px;font-size:40px;font-weight:700;color:${TX};padding:2px 18px;border-radius:12px">${v}</div>`).join('');el.appendChild(r);return r});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);cab.forEach((d,j)=>anim(d,lt,.1+j*.25,'g2',.5));rows.forEach((r,i)=>{const t0=emDe(c,i,.7+i*.55);anim(r,lt,t0,'pouso',.4);if(lt<t0)r.style.opacity=0;
   const m=L[i].melhor;[0,1].forEach(j=>{const v=r.querySelector('.v'+j),on=(m==='a'&&j===0)||(m==='b'&&j===1),k=P(lt,t0+.45,.3);v.style.background=on?`rgba(255,178,30,${.95*k})`:'transparent';v.style.color=on&&k>.5?'#141414':TX})})}}};

/* linha do tempo (G06 em linha): pontos que acendem com data e texto */
T.g_linha=c=>{const el=mk('div','cena');const pts=c.pontos||[],n=pts.length,w=c.w||1500,x=(W-w)/2,y=c.y??H/2;const R_=rot(el,c.rotulo,y-230);
 const tr=flat(place(mk('div','abs',{height:'6px',borderRadius:'3px',background:'rgba(255,255,255,.12)'}),x,y,w));el.appendChild(tr);const fill=mk('div',null,{height:'100%',width:'0',borderRadius:'3px',background:LIMA,boxShadow:`0 0 18px ${LIMA}88`});tr.appendChild(fill);
 const N=pts.map((p,i)=>{const px=x+(n>1?i*w/(n-1):w/2);const d=flat(place(mk('div','abs',{borderRadius:'50%',background:'#1b1c1e',border:'4px solid rgba(255,255,255,.3)'}),px-22,y-19,44,44));el.appendChild(d);
  const q=flat(quad(el,px-62,y-190,124,p.icone||'calendario'));const t=flat(place(mk('div','abs g2-ui',{textAlign:'center',color:TX}),px-190,y+48,380));t.innerHTML=`<div class="g2-rot" style="position:static;font-size:22px">${p.data||''}</div><div style="font-size:32px;font-weight:600;margin-top:10px;line-height:1.2">${p.txt||''}</div>`;el.appendChild(t);return {d,q,t}});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(tr,lt,0,'pouso',.4);let last=0;N.forEach((o,i)=>{const t0=emDe(c,i,.4+i*.9);const on=lt>=t0;if(on)last=i;anim(o.q,lt,t0,'g2mola',.5);anim(o.t,lt,t0+.12,'pouso',.4);if(!on){o.q.style.opacity=0;o.t.style.opacity=0}
   o.d.style.background=on?LIMA:'#1b1c1e';o.d.style.borderColor=on?LIMA:'rgba(255,255,255,.3)';o.d.style.boxShadow=on?`0 0 24px ${LIMA}`:'none'});
  const tl=N.map((_,i)=>emDe(c,i,.4+i*.9));let fx=0;for(let i=0;i<n-1;i++){const k=EZ.suave(P(lt,tl[i],Math.max(.3,tl[i+1]-tl[i])));fx=Math.max(fx,(i+k)/(n-1))}fill.style.width=(n>1?fx*100:0)+'%'}}};

/* lista com marca lima (requisitos, regras) */
T.g_lista=c=>{const el=mk('div','cena');const it=c.itens||[],ih=c.ih||104,w=c.w||1100,x=(W-w)/2,y0=c.y??(H-it.length*ih)/2+(c.titulo?40:10);const R_=rot(el,c.rotulo,y0-(c.titulo?150:80));
 let tt=null;if(c.titulo){tt=flat(place(mk('div','abs g2-serif',{textAlign:'center',fontSize:'84px',color:TX}),0,y0-130,W));tt.innerHTML=c.titulo;el.appendChild(tt)}
 const rows=it.map((t,i)=>{const r=flat(place(mk('div','abs g2-ui',{display:'flex',alignItems:'center',gap:'28px',fontSize:'42px',fontWeight:600,color:TX}),x,y0+i*ih,w,ih-16));
  const o=typeof t==='string'?{txt:t}:t;r.innerHTML=`<div class="ck" style="width:62px;height:62px;flex:none;border-radius:50%;border:3px solid rgba(255,255,255,.3);display:flex;align-items:center;justify-content:center"></div><span>${o.txt}</span>${o.extra?`<span style="margin-left:auto;font-size:34px;color:${o.cor||LIMA}">${o.extra}</span>`:''}`;el.appendChild(r);return r});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);if(tt)anim(tt,lt,0,'pouso',.45);rows.forEach((r,i)=>{const t0=emDe(c,i,.4+i*.5);anim(r,lt,t0,'g2',.5);if(lt<t0)r.style.opacity=0;const k=P(lt,t0+.35,.3),ck=r.querySelector('.ck');
   ck.style.borderColor=k>0?LIMA:'rgba(255,255,255,.3)';ck.style.background=k>0?`rgba(255,178,30,${.15*k})`:'transparent';ck.innerHTML=k>0?`<span style="width:40px;height:40px;transform:scale(${EZ.mola(k)})">${ic(c.marca==='x'?'x-vermelho':'cheque')}</span>`:''})}}};

/* G03 — tag riscada: "SÓ (01) VISUALIZAÇÕES" com risco que corre e texto novo que entra */
T.g_tag=c=>{const el=mk('div','cena');const y=c.y??H/2-60;const R_=rot(el,c.rotulo,y-90);
 const row=flat(place(mk('div','abs g2-ui',{display:'flex',alignItems:'center',justifyContent:'center',gap:'22px',fontSize:(c.fs||64)+'px',fontWeight:800,color:TX,letterSpacing:'.02em',textTransform:'uppercase'}),0,y,W));
 row.innerHTML=(c.pre?`<span>${c.pre}</span>`:'')+(c.itens||[]).map((t,i)=>`<span class="g2-pill" style="font-size:.55em;padding:4px 14px">${String(i+1).padStart(2,'0')}</span><span>${t}</span>`).join('');el.appendChild(row);
 const ln=flat(place(mk('div','abs',{height:'8px',borderRadius:'4px',background:'#e5484d',transformOrigin:'0 50%'}),0,y+(c.fs||64)*.55,10));el.appendChild(ln);
 let nv=null;if(c.novo){nv=flat(place(mk('div','abs g2-serif',{textAlign:'center',fontSize:(c.tamNovo||110)+'px',color:LIMA}),0,y+(c.fs||64)+50,W));nv.innerHTML=c.novo;el.appendChild(nv)}
 let bx=null;return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(row,lt,.05,'g2',.55);if(!bx){const ch=[...row.children];const sv=row.style.transform,f0=el.style.transform;row.style.transform='none';el.style.transform='none';const P0=palco.getBoundingClientRect(),s=P0.width/W,r1=ch[0].getBoundingClientRect(),r2=ch[ch.length-1].getBoundingClientRect();bx=[(r1.left-P0.left)/s,(r2.right-r1.left)/s];row.style.transform=sv;el.style.transform=f0}
  if(bx&&c.risca!=null){ln.style.left=(bx[0]-10)+'px';ln.style.width=(bx[1]+20)+'px';ln.style.transform=`scaleX(${EZ.sai(P(lt,c.risca,.4))})`;row.style.opacity=lt>c.risca+.3?.45:row.style.opacity}else ln.style.width='0';if(nv)anim(nv,lt,c.emNovo??(c.risca??1)+.4,'pouso',.5)}}};

/* G17/G07 — grade de capas (capas do usuário) com rótulo, views e destaque com contorno lima */
T.g_capas=c=>{const el=mk('div','cena');const cs=c.capas||[],n=cs.length,cols=c.colunas||Math.min(n,n>4?4:n),rows=Math.ceil(n/cols);const cw=c.cw||(cols>=4?380:cols===3?480:600),ch=cw*9/16,gx=40,gy=c.views===false?40:96;
 const tot=cols*cw+(cols-1)*gx,x0=(W-tot)/2,th=rows*ch+(rows-1)*gy,y0=c.y??(H-th)/2+(c.rotulo?30:0);const R_=rot(el,c.rotulo,y0-80);
 const it=cs.map((o,i)=>{const x=x0+(i%cols)*(cw+gx),y=y0+Math.floor(i/cols)*(ch+gy);const d=flat(place(mk('div','abs',{borderRadius:'18px',overflow:'hidden',background:'#111',boxShadow:'0 24px 60px rgba(0,0,0,.6),0 0 0 1.5px rgba(255,255,255,.1)'}),x,y,cw,ch));
  d.innerHTML=`<img src="${src(o.img)}" style="width:100%;height:100%;object-fit:cover;display:block">`;el.appendChild(d);
  let v=null;if(c.views!==false&&(o.views||o.titulo)){v=flat(place(mk('div','abs g2-ui',{color:TX}),x,y+ch+14,cw));v.innerHTML=(o.titulo?`<div style="font-size:24px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${o.titulo}</div>`:'')+(o.views?`<div class="g2-rot" style="position:static;font-size:17px;color:${TX2};margin-top:6px">${o.views}</div>`:'');el.appendChild(v)}
  return {d,v}});
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);it.forEach((o,i)=>{const t0=emDe(c,i,.1+i*.12);anim(o.d,lt,t0,'g2',.55);if(o.v)anim(o.v,lt,t0+.15,'pouso',.4);
  if(c.destaque!=null){const k=P(lt,c.emDestaque??1.4,.45),on=i===c.destaque;if(lt>=(c.emDestaque??1.4)){o.d.style.boxShadow=on?`0 0 0 4px ${LIMA},0 0 50px ${LIMA}77,0 30px 70px rgba(0,0,0,.6)`:'0 24px 60px rgba(0,0,0,.6)';o.d.style.transform+=` scale(${on?1+.06*EZ.sai(k):1})`;if(!on){o.d.style.opacity=1-.6*k;if(o.v)o.v.style.opacity=1-.6*k}}}})}}};

/* G07+G12 — um cartão (imagem 16:9 ou 9:16) com contorno lima, legenda e elipse lima desenhada em volta */
T.g_cartaz=c=>{const el=mk('div','cena');const v=c.vertical,cw=c.cw||(v?470:1040),ch=v?cw*16/9:cw*9/16,x=c.x??(W-cw)/2,y=c.y??(H-ch)/2+(c.rotulo?24:0);const R_=rot(el,c.rotulo,y-70);
 const d=flat(place(mk('div','abs',{borderRadius:'24px',overflow:'hidden',background:'#111',boxShadow:`0 0 0 4px ${LIMA},0 0 50px ${LIMA}55,0 34px 80px rgba(0,0,0,.6)`}),x,y,cw,ch));d.innerHTML=c.img?`<img src="${src(c.img)}" style="width:100%;height:100%;object-fit:cover">`:`<div class="g2-q" style="position:absolute;inset:0;border-radius:0">${ic(c.icone||'play')}</div>`;el.appendChild(d);
 let lg=null;if(c.legenda){lg=flat(place(mk('div','abs g2-ui',{textAlign:'center',fontSize:'40px',fontWeight:700,color:TX}),x-200,y+ch+34,cw+400));lg.innerHTML=c.legenda;el.appendChild(lg)}
 let el2=null;if(c.elipse!=null){const ew=cw+160,eh=ch+120;el2=flat(place(mk('div','abs',null,`<svg width="${ew}" height="${eh}" viewBox="0 0 ${ew} ${eh}" style="overflow:visible"><ellipse class="el" cx="${ew/2}" cy="${eh/2}" rx="${ew/2-8}" ry="${eh/2-8}" fill="none" stroke="${LIMA}" stroke-width="7" stroke-linecap="round" transform="rotate(-4 ${ew/2} ${eh/2})" style="filter:drop-shadow(0 0 10px ${LIMA}aa)"/></svg>`),x-80,y-60));el.appendChild(el2)}
 const Le=el2?Math.PI*(cw+160+ch+120)/1.9:0;if(el2){const e=el2.querySelector('.el');e.setAttribute('stroke-dasharray',Le)}
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(d,lt,.05,'g2mola',.6);if(lg)anim(lg,lt,.35,'pouso',.45);if(el2){const k=EZ.sai(P(lt,c.elipse,.6));el2.querySelector('.el').setAttribute('stroke-dashoffset',Le*(1-k));el2.style.opacity=k>0?1:0}
  const kk=EZ.suave(P(lt,.6,Math.max(1,(c._dur||4)-.6)));d.style.transform+=` scale(${1+kk*.03})`}}};

/* G20 — tela final: caixa "próxima aula" + anel lima com faixa inclinada */
T.g_fim=c=>{const el=mk('div','cena');const bw=880,bh=500,bx=200,by=(H-bh)/2+30;const R_=rot(el,c.rotulo||'Assista à próxima aula',by-56,bx);
 const b=flat(place(mk('div','g2-card'),bx,by,bw,bh));b.innerHTML=`<div style="position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:rgba(255,255,255,.1);display:flex;align-items:center;justify-content:center"><div style="width:52px;height:52px">${ic('play')}</div></div>`;el.appendChild(b);
 const cx=bx+bw+330,cy=H/2-40,r=190;const ring=flat(place(mk('div','abs',{borderRadius:'50%',border:`8px solid ${LIMA}`,boxShadow:`0 0 40px ${LIMA}99`}),cx-r-14,cy-r-14,2*r+28,2*r+28));el.appendChild(ring);
 const q=flat(quad(el,cx-r+20,cy-r+20,2*r-40,c.icone||'youtube'));q.style.borderRadius='50%';
 const f1=flat(place(mk('div','abs g2-ui',{fontSize:'60px',fontWeight:900,fontStyle:'italic',color:'#111',background:LIMA,padding:'0 18px',whiteSpace:'nowrap'},c.faixa1||'ATÉ A PRÓXIMA'),cx-260,cy+r+40));el.appendChild(f1);
 const f2=flat(place(mk('div','abs g2-ui',{fontSize:'52px',fontWeight:900,fontStyle:'italic',color:TX,whiteSpace:'nowrap'},c.faixa2||'AULA'),cx-150,cy+r+120));el.appendChild(f2);
 return {el,upd(lt){if(R_)anim(R_,lt,0,'desce',.4);anim(b,lt,.1,'g2',.6);anim(q,lt,.3,'pouso',.5);const k=P(lt,.4,.8);ring.style.opacity=cl(k*2);ring.style.transform=`rotate(${lt*14}deg) scale(${lerp(1.2,1,EZ.sai(k))})`;ring.style.borderRightColor='transparent';
  f1._base=f2._base='rotate(-4deg)';anim(f1,lt,.7,'pouso',.4);anim(f2,lt,.85,'pouso',.4)}}};

/* telas (YouTube, Google…) no grid2: etiqueta lima "● NOME" embaixo da janela, como na referência */
['youtube','google','editor','claudeapp','capaeditor'].forEach(k=>{const base=T[k];if(!base)return;T[k]=c=>{const f=base(c);if(c.etiqueta!==false){const e=mk('div','g2-rot',{left:'150px',top:'26px',fontSize:'20px',zIndex:80},'● '+(c.etiqueta||k.toUpperCase()));f.el.appendChild(e)}return f}});
});
