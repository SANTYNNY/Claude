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
const MARCA={g3regras:'Comparação',ladoalado:'Comparação',compara:'Comparação',g3linha:'Linha do tempo',g3dados:'Exemplo',calendario:'Data',ytstudio:'Na tela',youtube:'Na tela',ytcanal:'Na tela',ytvideo:'Na tela',google:'Na tela',claudeapp:'Na tela',caderno:'Anotação',g3dado:'Em números',duracao:'Duração'};
function moldura(t){
 // topo
 let pi=-1;PARTES.forEach((p,i)=>{if(t>=p.t)pi=i});
 const pa=topo.querySelector('.pa'),pd=topo.querySelector('.pd');
 pa.innerHTML=pi>=0?(PARTES[pi].nome.includes('·')?PARTES[pi].nome.replace(/^([^·]+)·/,'<b>$1</b>·'):`<b>${PARTES[pi].nome}</b>`):'';
 let sc=null;for(const c of CS3){if(c.t<=t)sc=c;else break}
 if(sc&&sc.passo){const m=String(sc.passo).match(/^(\d+)\s*de\s*(\d+)$/);pd.innerHTML=m?`Passo <b>${m[1]}</b> de ${m[2]}`:sc.passo}
 else if(sc&&(sc.marca||MARCA[sc.tipo])){pd.innerHTML=sc.marca||MARCA[sc.tipo]}
 else if(PARTES.length>1){pd.innerHTML='<span class="g3-pg">'+PARTES.map((_,i)=>`<i class="${i<=pi?'on':''}"></i>`).join('')+'</span>'}else pd.innerHTML='';
 topo.style.opacity=cl((t-.3)/.5);
 // legenda
 let li=-1;for(let i=0;i<LEGS.length;i++){if(t>=LEGS[i].t&&t<LEGS[i].f){li=i}}
 if(li<0){leg.style.opacity=0;legAtual=-1;return}
 const L=LEGS[li];if(li!==legAtual){legAtual=li;leg.innerHTML=`<span class="k">FALA</span><span>“${L.txt}”</span>`}
 const k=EZ.sai(P(t,L.t,.28)),o=P(t,L.f-.18,.18);leg.style.opacity=cl(k)*(1-o);leg.style.transform=`translate(-50%,${(1-k)*14}px)`}
// render.js e a prévia chamam window.seek(t): a moldura anda junto
let _seek=null;Object.defineProperty(window,'seek',{configurable:true,get(){return _seek&&(t=>{_seek(t);moldura(t)})},set(f){_seek=f}});


/* ---------- cenas próprias do grid3 (desenho da prévia aprovada, grid3/proposta/) ---------- */
const {fmt,ic,src,capa}=A;
const css2=document.createElement('style');css2.textContent=`
.g3c{position:absolute;font-family:var(--fonte);color:#f5f5f4}
.g3-cab{position:absolute;left:72px;top:128px}
.g3-cab .r{font-family:var(--mono);font-size:20px;letter-spacing:3px;color:${ACC};text-transform:uppercase;margin-bottom:12px}
.g3-cab h2{font-size:60px;font-weight:700;letter-spacing:-1.5px;line-height:1.05}
.g3-cx{position:absolute;background:linear-gradient(180deg,#16161a,#111114);border:1px solid #2a2a30;border-radius:20px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.g3-cx.ver{border-color:rgba(34,197,94,.6);box-shadow:0 0 0 1px rgba(34,197,94,.15),0 30px 90px rgba(34,197,94,.10)}
.g3-cx.acc{border-color:rgba(255,178,30,.6);box-shadow:0 0 0 1px rgba(255,178,30,.15),0 30px 90px rgba(255,178,30,.08)}
.g3-mono{font-family:var(--mono);letter-spacing:3px;text-transform:uppercase}
.g3-tile{display:flex;align-items:center;justify-content:center;background:#16161a;border:1px solid #2a2a30;border-radius:30%;overflow:hidden}
.g3-tile svg{width:56%;height:56%}.g3-tile svg *{stroke-width:3.4}
.g3-tile.on{background:#1f1a10;border-color:rgba(255,178,30,.7);box-shadow:0 0 0 3px rgba(255,178,30,.18),0 0 50px rgba(255,178,30,.22)}
.g3-x2{font-size:24px;background:${VERDE};color:#0a0a0b;border-radius:8px;padding:4px 10px;vertical-align:middle;font-weight:800;margin-left:10px}
.g3-row{display:flex;justify-content:space-between;align-items:baseline;padding:24px 0;border-top:1px solid #2a2a30;gap:20px}
.g3-row .k{font-size:28px;color:#a1a1aa}.g3-row .v{font-size:58px;font-weight:800;letter-spacing:-1px;white-space:nowrap;position:relative}
.g3-risca{position:absolute;left:-6px;right:-6px;top:52%;height:5px;background:#f05252;border-radius:3px;transform-origin:0 50%}
.g3-selo{position:absolute;width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:3px solid #0a0a0b}
.g3-selo svg{width:60%;height:60%}
`;document.head.appendChild(css2);
const D=(css,html,cls)=>{const e=document.createElement('div');e.className='g3c'+(cls?' '+cls:'');if(css)e.style.cssText+=';'+css;if(html!=null)e.innerHTML=html;return e};
const surge=(e,lt,t0,dy=26,d=.5)=>{if(!e)return;const k=EZ.sai(P(lt,t0,d));e.style.opacity=cl((lt-t0)/(d*.55));e.style.transform=`translateY(${(1-k)*dy}px)`};
const pula=(e,lt,t0,d=.5)=>{const k=EZ.mola(P(lt,t0,d));e.style.opacity=cl((lt-t0)/.18);e.style.transform=`scale(${lerp(.6,1,k)})`};
const OK_SVG='<svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10" stroke="#0a0a0b" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const X_SVG='<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="#0a0a0b" stroke-width="3.6" fill="none" stroke-linecap="round"/></svg>';
const SETA=(w=90)=>`<svg width="${w}" height="${w*.66}" viewBox="0 0 90 60"><path d="M6 30h70M56 10l22 20-22 20" fill="none" stroke="${ACC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const tile=(n,sz,on)=>`<div class="g3-tile${on?' on':''}" style="width:${sz}px;height:${sz}px">${ic(n)}</div>`;
const br=s=>String(s??'').replace(/\n/g,'<br>');
function cab(el,c){if(!c.sobre&&!c.manchete)return null;const h=D('',`${c.sobre?`<div class="r">${c.sobre}</div>`:''}${c.manchete?`<h2>${br(c.manchete)}</h2>`:''}`,'g3-cab');el.appendChild(h);return h}
// valor que conta (de/ate) ou fixo
function valor(o,lt,t0){if(o.ate==null)return o.valor??'';const k=EZ.sai(P(lt,t0,o.dur||1.1));return (o.pre||'')+fmt(lerp(o.de||0,o.ate,k),o.dec||0)+(o.suf||'')}

// abertura: título grande à esquerda + "nesta aula" numerado à direita
T.g3abertura=c=>{const el=mk('div','cena');const it=c.itens||[];
 const L=D('left:150px;top:300px;width:900px',`<div class="g3-mono" style="font-size:22px;letter-spacing:4px;color:${ACC};margin-bottom:26px">${c.rotulo||''}</div><div class="tt" style="font-size:132px;font-weight:700;line-height:.98;letter-spacing:-4px">${br(c.titulo)}</div><div class="bar" style="width:180px;height:5px;background:${ACC};border-radius:3px;margin:40px 0 30px;transform-origin:0 50%"></div><div class="sb" style="font-size:34px;color:#a1a1aa;max-width:760px;line-height:1.35">${c.sub||''}</div>`);el.appendChild(L);
 const Rt=D(`right:150px;top:${540-(it.length*104+40)/2}px;width:600px;display:flex;flex-direction:column;gap:18px`,`<div class="g3-mono" style="font-size:18px;color:#6b6b75;margin-bottom:6px">${c.lista||'Nesta aula'}</div>`);el.appendChild(Rt);
 const cards=it.map((o,i)=>{const d=D('position:relative;display:flex;align-items:center;gap:24px;padding:22px 28px',`<span class="g3-num">${i+1}</span><div style="flex:1"><div style="font-size:30px;font-weight:700">${o.titulo}</div>${o.sub?`<div style="font-size:20px;color:#a1a1aa">${o.sub}</div>`:''}</div>${o.icone?`<div style="width:40px;height:40px;opacity:.85">${ic(o.icone)}</div>`:''}`,'g3-cx');Rt.appendChild(d);return d});
 const [lab,tt,bar,sb]=L.children;
 return {el,upd(lt){surge(lab,lt,.1);surge(tt,lt,.25,40,.6);bar.style.transform=`scaleX(${EZ.sai(P(lt,.6,.6))})`;surge(sb,lt,.75);surge(Rt.firstChild,lt,.5);
  const em=c.em||it.map((_,i)=>.9+i*.35);let at=-1;(c.emAtivo||[]).forEach((t,i)=>{if(lt>=t)at=i});if(!c.emAtivo)at=-1;
  cards.forEach((d,i)=>{surge(d,lt,em[i],0,.45);const k=EZ.sai(P(lt,em[i],.45));d.style.transform=`translateX(${(1-k)*50}px)`;const on=i===at;d.classList.toggle('acc',on);d.querySelector('.g3-num').classList.toggle('ch',on);d.style.opacity=cl((lt-em[i])/.25)*(at>=0&&!on&&i>at?.55:1)})}}};

// abertura de parte / título: rótulo, título grande à esquerda, barra; número gigante vazado à direita
T.g3secao=c=>{const el=mk('div','cena');const n=(String(c.rotulo||'').match(/\d+/)||[])[0];
 const L=D('left:150px;top:0;height:1080px;width:1100px;display:flex;flex-direction:column;justify-content:center',`<div class="g3-mono" style="font-size:22px;letter-spacing:4px;color:${ACC};margin-bottom:26px">${c.rotulo||''}</div><div style="font-size:${c.tam||120}px;font-weight:700;line-height:1;letter-spacing:-3.5px">${br(c.titulo)}</div><div style="width:180px;height:5px;background:${ACC};border-radius:3px;margin:40px 0 28px;transform-origin:0 50%"></div><div style="font-size:34px;color:#a1a1aa;line-height:1.35;max-width:900px">${c.sub||''}</div>`);el.appendChild(L);
 const N=n?D(`right:130px;top:0;height:1080px;display:flex;align-items:center;font-size:520px;font-weight:800;letter-spacing:-20px;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.13)`,n.padStart(2,'0')):null;if(N)el.appendChild(N);
 const [lab,tt,bar,sb]=L.children;
 return {el,upd(lt){surge(lab,lt,.05);surge(tt,lt,.18,40,.6);bar.style.transform=`scaleX(${EZ.sai(P(lt,.5,.6))})`;surge(sb,lt,.65);if(N){const k=EZ.sai(P(lt,.1,1.2));N.style.opacity=k;N.style.transform=`translateX(${(1-k)*80}px)`}}}};

// frase de destaque (no lugar da palavra gigante): rótulo + frase à esquerda
T.g3frase=c=>{const el=mk('div','cena');
 const L=D('left:150px;top:0;height:1080px;width:1500px;display:flex;flex-direction:column;justify-content:center',`${c.rotulo?`<div class="g3-mono" style="font-size:22px;letter-spacing:4px;color:${ACC};margin-bottom:28px">${c.rotulo}</div>`:'<div></div>'}<div class="tt" style="font-size:${c.tam||112}px;font-weight:700;line-height:1.04;letter-spacing:-3px">${br(c.texto).split(' ').map(w=>`<span style="display:inline-block">${w}</span>`).join(' ')}</div><div style="width:180px;height:5px;background:${ACC};border-radius:3px;margin-top:44px;transform-origin:0 50%"></div>${c.sub?`<div style="font-size:34px;color:#a1a1aa;margin-top:26px">${c.sub}</div>`:''}`);el.appendChild(L);
 const lab=L.children[0],tt=L.children[1],bar=L.children[2],sb=L.children[3],ws=[...tt.children];
 return {el,upd(lt){surge(lab,lt,.05);ws.forEach((w,i)=>surge(w,lt,.15+i*.07,34,.45));bar.style.transform=`scaleX(${EZ.sai(P(lt,.3+ws.length*.07,.6))})`;surge(sb,lt,.5+ws.length*.07)}}};

// número em destaque: cartão com ícone, rótulo, valor grande (contando) e explicação
T.g3dado=c=>{const el=mk('div','cena');const h=cab(el,c);const verde=c.cor==='verde'||c.cor==='#22c55e';
 const cw=1240,chh=440,x=(W-cw)/2,y=h?330:320;
 const card=D(`left:${x}px;top:${y}px;width:${cw}px;height:${chh}px;display:flex;align-items:center;gap:70px;padding:0 80px`,`${c.icone?tile(c.icone,240,true):''}<div style="flex:1;min-width:0"><div class="g3-mono" style="font-size:22px;color:${verde?VERDE:'#6b6b75'}">${c.rotulo||''}</div><div class="vv" style="font-size:${c.tamValor||150}px;font-weight:800;letter-spacing:-5px;line-height:1.05;margin:10px 0 6px;white-space:nowrap;color:${verde?VERDE:'#fff'};font-variant-numeric:tabular-nums"></div><div style="font-size:32px;color:#a1a1aa;line-height:1.3">${c.abaixo||''}</div></div>`,'g3-cx'+(verde?' ver':''));el.appendChild(card);
 const vv=card.querySelector('.vv');
 return {el,upd(lt){surge(h,lt,.05);surge(card,lt,.2,40,.55);vv.textContent=valor(c,lt,.45)}}};

// lista de itens em cartões numerados (no lugar de "icones"), com selo ✓/✗ e valor opcional
T.g3lista=c=>{const el=mk('div','cena');const h=cab(el,c);const it=c.itens||[],n=it.length;
 const gap=40,cw=Math.min(c.cw||380,(1680-gap*(n-1))/n),chh=c.ch||420,x0=(W-(n*cw+(n-1)*gap))/2,y=h?(c.y??350):(c.y??300);
 const cards=it.map((o,i)=>{const ok=o.selo==='ok',x=o.selo==='x';
  const d=D(`left:${x0+i*(cw+gap)}px;top:${y}px;width:${cw}px;height:${chh}px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:30px 26px;text-align:center`,`<span class="g3-num" style="position:absolute;left:22px;top:22px">${i+1}</span>${o.valor!=null?`<div style="font-size:${Math.min(96,cw/4.2)}px;font-weight:800;letter-spacing:-2px;color:${o.cor==='verde'?VERDE:'#fff'}">${o.valor}</div>`:tile(o.icone,Math.min(170,cw*.5),false)}<div style="font-size:${n>4?28:32}px;font-weight:700;margin-top:30px;line-height:1.2">${o.rotulo||''}</div>${o.sub?`<div style="font-size:22px;color:#a1a1aa;margin-top:8px">${o.sub}</div>`:''}`,'g3-cx'+(ok?' ver':''));el.appendChild(d);
  let s=null;if(ok||x){s=D(`right:-16px;top:-16px;background:${ok?VERDE:'#6b6b75'}`,ok?OK_SVG:X_SVG,'g3-selo');d.appendChild(s)}
  return {d,s,o}});
 return {el,upd(lt){surge(h,lt,.05);const st=c.stagger||.16;cards.forEach(({d,s,o},i)=>{const t0=c.em&&c.em[i]!=null?c.em[i]:.2+i*st;surge(d,lt,t0,40,.5);if(s)pula(s,lt,o.emSelo??t0+.5);if(o.selo==='x')d.style.opacity=Math.min(+d.style.opacity,lt>(o.emSelo??t0+.5)?.6:1)})}}};

// comparação em duas colunas (regra atual × regra nova; A × B): cartões com linhas, valor antigo riscado, novo em verde
T.g3regras=c=>{const el=mk('div','cena');const h=cab(el,c);const em=c.em||[.3,1.2];
 const lado=(o,b)=>{const ls=o.linhas||[];const cor=o.cor||(b?'verde':'cinza');
  const linhas=ls.map(l=>`<div class="g3-row"${l.destaque?` style="background:linear-gradient(90deg,transparent,rgba(34,197,94,.08));margin:0 -46px;padding-left:46px;padding-right:46px"`:''}><span class="k"${l.v==null?' style="font-size:34px;color:#fff;font-weight:600"':''}>${l.k||''}</span>${l.v!=null?`<span class="v" style="color:${l.cor==='verde'?VERDE:(l.risca||cor==='cinza'&&b===false&&!l.igual?'#7b7b84':'#fff')}">${l.v}${l.risca?'<i class="g3-risca"></i>':''}${l.x2?`<span class="g3-x2">${l.x2===true?'2×':l.x2}</span>`:''}${l.igual?'<span style="font-size:22px;color:#6b6b75;font-weight:600;margin-left:10px">igual</span>':''}</span>`:''}</div>`).join('');
  return `<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:20px"><div style="min-width:0">${o.selo?`<div class="g3-mono" style="font-size:20px;color:${cor==='verde'?VERDE:(cor==='acc'?ACC:'#6b6b75')}">${o.selo}</div>`:''}<div style="font-size:42px;font-weight:700;margin:10px 0 ${o.valor!=null||ls.length?26:0}px;color:${b?'#fff':'#a1a1aa'}">${o.nome||''}</div></div>${o.icone?tile(o.icone,110,b&&cor!=='cinza'):''}</div>${o.valor!=null||o.ate!=null?`<div class="vv" style="font-size:${o.tamValor||104}px;font-weight:800;letter-spacing:-3px;line-height:1.05;white-space:nowrap;position:relative;display:inline-block;color:${cor==='verde'?VERDE:(cor==='acc'?ACC:(b?'#fff':'#8a8a93'))}"></div>${o.sub?`<div style="font-size:28px;color:#a1a1aa;margin-top:14px">${o.sub}</div>`:''}`:''}${linhas}${o.nota?`<div style="margin-top:26px;display:inline-block;font-size:24px;font-weight:700;border-radius:10px;padding:8px 16px;${b?`background:rgba(34,197,94,.12);color:${VERDE}`:'background:#202026;color:#a1a1aa'}">${o.nota}</div>`:''}`};
 const nl=Math.max((c.a.linhas||[]).length,(c.b.linhas||[]).length),temV=c.a.valor!=null||c.a.ate!=null;
 const chh=c.ch||(130+(temV?(c.a.sub||c.b.sub?170:130):0)+nl*112+(c.a.nota||c.b.nota?80:0)+30),y=h?Math.max(270,600-chh/2):540-chh/2;
 const A_=D(`left:190px;top:${y}px;width:700px;min-height:${chh}px;padding:40px 46px`,lado(c.a,false),'g3-cx'+(c.a.cor==='acc'?' acc':''));
 const B_=D(`left:1030px;top:${y}px;width:700px;min-height:${chh}px;padding:40px 46px`,lado(c.b,true),'g3-cx'+((c.b.cor||'verde')==='verde'?' ver':(c.b.cor==='acc'?' acc':'')));
 const M=D(`left:890px;top:${y+chh/2-40}px;width:140px;text-align:center;font-size:44px;font-weight:800;color:${ACC}`,c.meio==='vs'?'vs':SETA());el.appendChild(A_);el.appendChild(M);el.appendChild(B_);
 const va=A_.querySelector('.vv'),vb=B_.querySelector('.vv');if(va&&c.risca!==false&&c.meio!=='vs'){const r=document.createElement('i');r.className='g3-risca';va.appendChild(r)}
 const rowsA=[...A_.querySelectorAll('.g3-row')],rowsB=[...B_.querySelectorAll('.g3-row')],riscas=[...A_.querySelectorAll('.g3-risca')];
 return {el,upd(lt){surge(h,lt,.05);surge(A_,lt,em[0],40,.55);pula(M,lt,em[1]-.15,.45);surge(B_,lt,em[1],40,.55);
  rowsA.forEach((r,i)=>surge(r,lt,em[0]+.2+i*.12,14,.4));rowsB.forEach((r,i)=>surge(r,lt,em[1]+.2+i*.15,14,.4));
  if(va){const t=va.firstChild;const txt=valor(c.a,lt,em[0]+.15);if(!va._t||va._t.nodeValue!==txt){if(!va._t){va._t=document.createTextNode('');va.insertBefore(va._t,va.firstChild)}va._t.nodeValue=txt}}
  if(vb){const txt=valor(c.b,lt,em[1]+.15);if(!vb._t){vb._t=document.createTextNode('');vb.insertBefore(vb._t,vb.firstChild)}vb._t.nodeValue=txt}
  riscas.forEach(r=>{r.style.transform=`rotate(-6deg) scaleX(${EZ.sai(P(lt,em[1]+.45,.4))})`})}}};

// linha do tempo / caminho: passos com ícone, número, título, explicação e data; conta opcional embaixo
T.g3linha=c=>{const el=mk('div','cena');const h=cab(el,c);const ps=c.passos||[],n=ps.length;
 const x0=c.x0??180,tw=W-2*x0,sw=Math.min(320,tw/n),yI=h?(c.conta?300:380):(c.conta?250:330);
 const cx=i=>x0+(n===1?tw/2:sw/2+i*(tw-sw)/(n-1));
 const trilho=D(`left:${cx(0)}px;top:${yI+168}px;width:${cx(n-1)-cx(0)}px;height:4px;background:#2a2a30;border-radius:2px`,`<div style="height:100%;width:0;background:${ACC};border-radius:2px"></div>`);el.appendChild(trilho);const fill=trilho.firstChild;
 const em=c.em||ps.map((p,i)=>p.em??.3+i*.45);
 const ns=ps.map((p,i)=>{const d=D(`left:${cx(i)-sw/2}px;top:${yI}px;width:${sw}px;text-align:center`,`<div class="tl" style="width:150px;height:150px;margin:0 auto">${tile(p.icone,150,false)}</div><div class="g3-num" style="margin:30px auto 18px;position:relative">${i+1}</div><div style="font-size:${n>4?27:30}px;font-weight:700;line-height:1.15">${p.titulo||''}</div>${p.sub?`<div style="font-size:21px;color:#a1a1aa;margin-top:6px;line-height:1.3">${p.sub}</div>`:''}${p.data?`<div class="g3-mono" style="margin-top:14px;font-size:19px;letter-spacing:2px;color:${ACC}">${p.data}</div>`:''}`);el.appendChild(d);return d});
 let conta=null;if(c.conta){const k=c.conta;conta=D(`left:${W/2-420}px;top:${yI+500}px;width:840px;height:100px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:38px;font-weight:800`,`<span>${k.de}</span>${SETA(56)}<span style="color:${VERDE}">${k.para}</span>${k.nota?`<span style="font-size:19px;font-weight:500;color:#6b6b75">${k.nota}</span>`:''}`,'g3-cx');el.appendChild(conta)}
 return {el,upd(lt){surge(h,lt,.05);let at=-1;em.forEach((t,i)=>{if(lt>=t)at=i});
  const kf=at<=0?0:(at+EZ.sai(P(lt,em[at],.5))-1)/(n-1);const kp=at<0?0:at===0?0:kf;fill.style.width=(cl(n>1?(at<=0?0:((at-1)+EZ.sai(P(lt,em[at]-.1,.5)))/(n-1)):1)*100)+'%';
  ns.forEach((d,i)=>{surge(d,lt,Math.min(em[i],(em[0]||0)+.15+i*.12),30,.5);const on=i===at;const tl=d.querySelector('.g3-tile'),nm=d.querySelector('.g3-num');tl.classList.toggle('on',on);nm.classList.toggle('ch',i<=at);d.style.opacity=Math.min(+d.style.opacity,i>at?.42:1)});
  if(conta)surge(conta,lt,c.conta.em??em[n-1]+.6,30,.5)}}};

// exemplo com dados: capa do vídeo + números + gráfico de visualizações com anotação e a conta
T.g3dados=c=>{const el=mk('div','cena');const h=cab(el,c);const y=h?300:240;
 const L=D(`left:120px;top:${y}px;width:600px`,`<div class="g3-cx" style="position:relative;overflow:hidden;border-radius:18px;aspect-ratio:16/9">${c.capa?`<img src="${src(c.capa)}" style="display:block;width:100%;height:100%;object-fit:cover">`:''}<span style="position:absolute;right:12px;bottom:12px;background:rgba(0,0,0,.8);font-size:18px;font-weight:700;border-radius:6px;padding:3px 8px">${c.dur||'12:04'}</span><span class="vir" style="position:absolute;left:14px;top:14px;background:${ACC};color:#111;font-size:18px;font-weight:900;border-radius:8px;padding:5px 12px">VIRAL</span></div><div style="font-size:26px;font-weight:700;margin-top:18px">${c.nome||''}</div><div style="display:flex;gap:44px;margin-top:24px">${(c.stats||[]).map(s=>`<div><div class="g3-mono" style="font-size:17px;letter-spacing:2px;color:#6b6b75">${s.k}</div><div class="sv" style="font-size:64px;font-weight:800;letter-spacing:-2px;font-variant-numeric:tabular-nums"></div></div>`).join('')}</div>`);el.appendChild(L);
 const G=c.grafico||{},pts=G.pontos||[2,3,5,8,12,20,40,90,170,240,262,275,282,286,288],mx=Math.max(...pts),gw=920,gh=300;
 const xy=pts.map((v,i)=>[i*gw/(pts.length-1),gh+80-v/mx*gh*.98]);const dP='M'+xy.map(p=>p.join(' ')).join(' L');const mi=G.marca?.i??Math.round(pts.length*.45);
 const C=D(`left:800px;top:${y-10}px;width:1000px;height:560px;padding:34px 40px`,`<div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:24px;font-weight:700">${G.titulo||'Visualizações · últimos 30 dias'}</div><div class="g3-mono" style="font-size:18px;color:#6b6b75">${G.fonte||'YouTube Studio'}</div></div><svg width="${gw}" height="400" viewBox="0 0 ${gw} 400" style="margin-top:18px;overflow:visible"><g stroke="#26262b"><path d="M0 80H${gw}M0 180H${gw}M0 280H${gw}M0 380H${gw}"/></g><g fill="#6b6b75" font-size="16" font-family="DejaVu Sans Mono">${(G.eixo||[]).map((t,i)=>`<text x="0" y="${72+i*100}">${t}</text>`).join('')}</g><defs><clipPath id="g3clip${c.t|0}"><rect class="cr" x="0" y="0" width="0" height="400"/></clipPath><linearGradient id="g3ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ACC}" stop-opacity=".35"/><stop offset="1" stop-color="${ACC}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#g3clip${c.t|0})"><path d="${dP} L${gw} 380 L0 380Z" fill="url(#g3ga)"/><path d="${dP}" fill="none" stroke="${ACC}" stroke-width="4" stroke-linejoin="round"/></g><g class="mk" opacity="0"><circle cx="${xy[mi][0]}" cy="${xy[mi][1]}" r="10" fill="#0a0a0b" stroke="${ACC}" stroke-width="4"/><g transform="translate(${xy[mi][0]+20},${xy[mi][1]-38})"><rect width="${(G.marca?.txt||'o vídeo explodiu').length*10.5+34}" height="46" rx="10" fill="#1d1d21" stroke="#3a3a42"/><text x="16" y="30" fill="#f5f5f4" font-size="19" font-family="Inter" font-weight="700">${G.marca?.txt||'o vídeo explodiu'}</text></g></g></svg>${c.conta?`<div class="ct" style="position:absolute;right:40px;bottom:34px;display:flex;align-items:center;gap:22px;background:rgba(34,197,94,.08);border:1px solid rgba(34,197,94,.45);border-radius:16px;padding:16px 26px"><span class="g3-mono" style="font-size:18px;letter-spacing:1px;color:#a1a1aa;text-transform:none">${c.conta.exp}</span><span class="cv" style="font-size:46px;font-weight:800;color:${VERDE};font-variant-numeric:tabular-nums"></span></div>`:''}`,'g3-cx');el.appendChild(C);
 const sv=[...L.querySelectorAll('.sv')],cr=C.querySelector('.cr'),mkk=C.querySelector('.mk'),ct=C.querySelector('.ct'),cv=C.querySelector('.cv'),vir=L.querySelector('.vir');
 const tG=c.emGrafico??.6,tC=c.conta?.em??tG+2.2;
 return {el,upd(lt){surge(h,lt,.05);surge(L,lt,.15,40,.55);surge(C,lt,.35,40,.55);pula(vir,lt,.6);(c.stats||[]).forEach((s,i)=>sv[i].textContent=valor(s,lt,.5+i*.2));
  cr.setAttribute('width',gw*EZ.suave(P(lt,tG,c.durGrafico||2)));const km=P(lt,tG+(c.durGrafico||2)*mi/(pts.length-1),.4);mkk.setAttribute('opacity',km);
  if(ct){surge(ct,lt,tC,20,.5);cv.textContent=valor(c.conta,lt,tC+.1)}}}};

/* ---------- chamadas numeradas ---------- */
// telas com chamadas: a janela encolhe para a esquerda (escala .79), as chamadas ficam em coluna à direita
const SC=.79,TX=30-SC*WX,TY=128-SC*WY;
const win2palco=(x,y)=>[TX+SC*(WX+x),TY+SC*(WY+y)];
// cenas do grid3: câmera quase parada (só um balanço leve), para o cabeçalho não encostar no topo
(R.cenas||[]).forEach(c=>{if(String(c.tipo).startsWith('g3')){c.deriva=c.deriva??.03;c.escala=c.escala??1;c.livre=true;c.batidas=c.batidas??false}});
(R.cenas||[]).forEach(c=>{if(c.chamadas&&c.chamadas.length){c.batidas=false;c.deriva=c.deriva??.015;c.amp=.25;c.livre=true}});
Object.keys(T).forEach(k=>{const orig=T[k];T[k]=c=>{const s=orig(c);if(!k.startsWith('g3')&&!c.cheia){s.el.style.scale='.92';s.el.style.translate='0 -6px'}if(!c.chamadas&&!c.cliques)return s;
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
