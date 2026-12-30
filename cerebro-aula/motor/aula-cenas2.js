/* Cenas L23–L28 e efeitos FX-D/FX-V (cerebro-aula/2-elementos.md §"Cenas de plataforma e 3D"), valem nas duas edições.
   L23 ytstudio  painel de monetização com requisitos enchendo (e meta que muda)
   L24 ytcanal   página do canal com o botão "Seja membro" e a janela de níveis
   L25 ytvideo   página do vídeo tocando um trecho do usuário, rola até a descrição e destaca uma linha
   L26 caderno   caderno sendo anotado à mão (lápis acompanhando o traço)
   L27 calendario calendário do mês com dias marcados em sequência e círculo desenhado
   L28 mesa3d    escritório em 3D (three.js): pessoa de costas no PC assistindo; a câmera entra na tela
   L29 viewsgrana vídeo com views subindo e, ao lado, o dinheiro
   L30 gravacao  gravação de tela do usuário, sincronizada com a narração, com zoom e caixas de destaque
   L31 vozia     app de voz com IA (estilo ElevenLabs): modo 'tts' (texto vira fala), 'vozes' (biblioteca) ou 'clonar' (grava 1 min e clona)
   L32 geminiapp app de imagem com IA (estilo Gemini): pedido digitado e a capa (imgs) aparecendo
   L33 yttransc  vídeo no YouTube com a aba Transcrição abrindo e o texto aparecendo
   L34 arrastar  arquivo arrastado da pasta para o Claude ou para o editor
   L35 estilos   grade de vídeos 16:9 tocando (2D, 3D, dinâmico), cada um destacado quando é dito
   L36 voltaanos calendário com as folhas voltando ano a ano (2026 → 2021) e a escrita "há 5 anos atrás"
   L37 ladoalado comparação lado a lado (antes → agora, A vs B), com o B em destaque (verde ou amarelo)
   L38 duracao   vídeo tocando com a duração embaixo aumentando ou diminuindo
   FX  c.fx=[{tipo:'dinheiro',t,x,y},{tipo:'views',t,de,ate,x,y}] em qualquer cena (som automático no mixador) */
(window.AULA_EXT=window.AULA_EXT||[]).push(function(A){
const {R,W,H,T,EZ,P,cl,lerp,mk,place,anim,letras,animLetras,fmt,typed,ic,src,capa,TELAS,tela,focoCam,moveCursor,ytTopo,viewsTxt,YTLOGO,WW,WH,X,Y,vq}=A;
const g2=R.edicao==='grid2',g2c=g2||R.edicao==='grid3',ACC='#ffb21e',ACC2='#ffb21e';
const css=`
@font-face{font-family:"Caveat";src:url(fontes/Caveat.ttf)}
.c2-mao{font-family:"Caveat",cursive;font-weight:600}
.c2-yt{font-family:Roboto,"Inter",Arial,sans-serif;color:#f1f1f1}`;
document.head.appendChild(mk('style',null,null,css));
['ytstudio','ytcanal','ytvideo','mesa3d','gravacao'].forEach(t=>TELAS.add(t));
const sd0=n=>{let s=n*9301+49297;return()=>{s=(s*16807)%2147483647;return s/2147483647}};
const AV=['#e11d48','#2563eb','#16a34a','#f59e0b','#7c3aed','#0891b2'];
const btn=(t,bg,cor,extra='')=>`<span style="display:inline-flex;align-items:center;gap:10px;background:${bg};color:${cor};padding:12px 26px;border-radius:26px;font-weight:700;font-size:24px;${extra}">${t}</span>`;

/* ---------- L23 YouTube Studio: monetização ----------
 c.itens=[{rotulo,atual,meta,de?,unid?,muda:{t,meta,txt}}], c.em=[t de cada barra], c.verde (barras e números em verde), c.aviso={t,txt,vermelho?}, c.botao={t,txt}, c.canal */
const SICON={painel:'M4 4h7v9H4zM13 4h7v5h-7zM13 11h7v9h-7zM4 15h7v5H4z',conteudo:'M4 6h16v12H4zM10 9l5 3-5 3z',estat:'M5 20V10M12 20V4M19 20v-7',coment:'M4 5h16v11H9l-5 4z',mon:'M12 3v18M16 7c0-2-2-3-4-3s-4 1-4 3 2 3 4 3 4 1 4 3-2 3-4 3-4-1-4-3',pers:'M12 3l2 5 5 .5-4 3.5 1.5 5L12 14l-4.5 3L9 12 5 8.5 10 8z'};
const sIco=(d,cor)=>`<svg viewBox="0 0 24 24" style="width:30px;height:30px"><path d="${d}" fill="none" stroke="${cor}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
T.ytstudio=c=>{const S=tela(c,'studio.youtube.com/channel/monetization','#1f1f1f');const {el,win}=S;win.classList.add('c2-yt');
 const top=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'14px',padding:'0 30px',borderBottom:'1.5px solid #333'}),0,52,WW,78);
 top.innerHTML=`${YTLOGO}<span style="font-weight:800;font-size:30px;letter-spacing:-1px">Studio</span><span style="margin-left:250px;width:640px;height:48px;border:1.5px solid #444;border-radius:8px;display:flex;align-items:center;padding:0 18px;color:#888;font-size:22px">Pesquisar no seu canal</span><span style="margin-left:auto;width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#f59e0b,#ef4444)"></span>`;win.appendChild(top);
 const side=place(mk('div','abs',{borderRight:'1.5px solid #333'}),0,130,330,WH-130);
 const menu=[['painel','Painel'],['conteudo','Conteúdo'],['estat','Estatísticas'],['coment','Comentários'],['mon','Monetização'],['pers','Personalização']];
 side.innerHTML=`<div style="width:120px;height:120px;border-radius:50%;margin:34px auto 12px;background:linear-gradient(135deg,${AV[1]},${AV[4]})"></div><div style="text-align:center;font-size:24px;font-weight:700">Seu canal</div><div style="text-align:center;font-size:19px;color:#aaa;margin-bottom:26px">${c.canal||'Canal'}</div>`+
  menu.map(([k,n])=>`<div style="display:flex;align-items:center;gap:22px;padding:15px 34px;font-size:24px;${k==='mon'?'background:#2b2b2b;border-left:5px solid #ff3d3d;color:#fff;font-weight:700':'color:#ccc'}">${sIco(SICON[k],k==='mon'?'#ff3d3d':'#aaa')}${n}</div>`).join('');win.appendChild(side);
 const tit=place(mk('div','abs',{fontSize:'44px',fontWeight:800}),380,160);tit.textContent='Monetização';win.appendChild(tit);
 const abas=place(mk('div','abs',{display:'flex',gap:'40px',fontSize:'22px',fontWeight:600,color:'#aaa'}),380,236);abas.innerHTML='<span style="color:#fff;border-bottom:3px solid #fff;padding-bottom:12px">Visão geral</span><span>Anúncios</span><span>Clubes de membros</span><span>Compras</span>';win.appendChild(abas);
 const card=place(mk('div','abs',{background:'#282828',borderRadius:'18px',padding:'34px 40px'}),380,300,1180,0);card.style.height='auto';
 const it=c.itens||[];
 card.innerHTML=`<div style="font-size:32px;font-weight:800">Participe do Programa de Parcerias</div><div style="font-size:21px;color:#aaa;margin:10px 0 18px">Ganhe dinheiro com anúncios, membros e outros recursos quando atingir os requisitos.</div>`+
  it.map((o,i)=>`<div class="rq" style="display:flex;align-items:center;gap:26px;padding:22px 0;border-top:1.5px solid #3a3a3a">
   <div class="ok" style="width:56px;height:56px;border-radius:50%;border:3px solid #555;display:flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" style="width:30px;height:30px;opacity:0"><path d="M5 12l5 5 9-10" stroke="#0f0f0f" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
   <div style="flex:1"><div style="font-size:27px;font-weight:700">${o.rotulo}</div>
    <div style="position:relative;height:16px;border-radius:8px;background:#3d3d3d;margin-top:16px;overflow:hidden"><div class="br" style="position:absolute;left:0;top:0;bottom:0;width:0;border-radius:8px;background:#ff3d3d"></div></div></div>
   <div style="width:330px;text-align:right;font-variant-numeric:tabular-nums"><span class="nv" style="font-size:40px;font-weight:800"></span><span class="mt" style="font-size:26px;color:#aaa;margin-left:8px"></span><div class="sb" style="font-size:19px;color:#aaa;margin-top:4px">${o.unid||''}</div></div></div>`).join('')+
  `<div style="display:flex;align-items:center;gap:24px;margin-top:26px"><span class="ap" style="display:inline-block;padding:16px 44px;border-radius:12px;font-size:26px;font-weight:800;background:#3d3d3d;color:#777">${(c.botao&&c.botao.txt)||'Aplicar'}</span><span class="av" style="font-size:22px;color:#aaa"></span></div>`;
 win.appendChild(card);
 const rows=[...card.querySelectorAll('.rq')];const em=c.em||it.map((_,i)=>.6+i*.9);const VD=c.verde?'#22c55e':ACC,VB=c.verde?'#22c55e':'#ff3d3d';
 let aviso=null;if(c.aviso){const vm=c.aviso.vermelho;aviso=place(mk('div','abs',{background:vm?'#3a0d10':'#3b2f0a',border:vm?'2px solid #ff4d4f':'2px solid #f5b400',color:vm?'#ff8a8c':'#ffd75e',borderRadius:'14px',padding:'16px 26px',fontSize:'25px',fontWeight:700,zIndex:5,boxShadow:'0 20px 50px rgba(0,0,0,.5)'}),380,880);aviso.innerHTML=(c.aviso.vermelho?'⛔ ':'⚠ ')+c.aviso.txt;if(c.aviso.vermelho){aviso.style.fontSize='30px';aviso.style.padding='22px 32px'}win.appendChild(aviso)}
 const K=[];const bt=c.botao;if(bt&&bt.t!=null){K.push({t:bt.t-1,x:X(1100),y:Y(700)},{t:bt.t,x:X(470),y:Y(300+190+it.length*120+50),clique:true})}
 const cf=focoCam(c.foco||[{t:.2,x:X(970),y:Y(560),s:1.12}]);
 return {el,upd(lt){if(K.length&&!K._ok){K._ok=1;const ap=card.querySelector('.ap');K[1].x=X(card.offsetLeft+ap.offsetLeft+ap.offsetWidth/2);K[1].y=Y(card.offsetTop+ap.offsetTop+ap.offsetHeight/2)}
  S.base(lt,K);S.cam.style.transform=cf(lt);anim(card,lt,.15,'sobe');let todos=true;
  rows.forEach((r,i)=>{const o=it[i],t0=em[i]??.6;let meta=o.meta;const m=o.muda;let k=EZ.sai(P(lt,t0,1.3));
   let val=lerp(o.de??0,o.atual,k);if(m&&lt>m.t){meta=m.meta}
   const pr=cl(val/meta),feito=val>=meta-1e-6&&k>=1;if(!feito)todos=false;
   const br=r.querySelector('.br');br.style.width=(pr*100)+'%';br.style.background=feito?VD:VB;
   if(m&&lt>m.t-.05&&lt<m.t+.6){r.style.background=`rgba(245,180,0,${.18*(1-P(lt,m.t,.6))})`}else r.style.background='transparent';
   r.querySelector('.nv').textContent=Math.round(val).toLocaleString('pt-BR');const mt=r.querySelector('.mt');mt.textContent='/ '+meta.toLocaleString('pt-BR');
   if(m&&lt>m.t){const q=EZ.mola(P(lt,m.t,.5));mt.style.color='#ffd75e';mt.style.display='inline-block';mt.style.transform=`scale(${lerp(1.6,1,q)})`}else{mt.style.color='#aaa';mt.style.transform=''}
   const ok=r.querySelector('.ok');ok.style.background=feito?VD:'transparent';ok.style.borderColor=feito?VD:'#555';r.querySelector('.nv').style.color=c.verde&&feito?VD:'';ok.querySelector('svg').style.opacity=feito?1:0;anim(r,lt,t0-.35,'sobe',.45)});
  const ap=card.querySelector('.ap');const on=todos&&rows.length>0;ap.style.background=on?ACC2:'#3d3d3d';ap.style.color=on?'#0f0f0f':'#777';
  if(bt&&bt.t!=null&&lt>bt.t){card.querySelector('.av').innerHTML=`<span style="color:${ACC}">✓ Pedido enviado</span>`}
  if(aviso){aviso.style.top=(card.offsetTop+card.offsetHeight+28)+'px';aviso.style.display=lt>c.aviso.t?'block':'none';if(lt>c.aviso.t)anim(aviso,lt,c.aviso.t,'pop',.45)}}}};

/* ---------- L24 Página do canal com "Seja membro" ----------
 c.canal,c.handle,c.inscritos,c.nvideos,c.banner(img),c.avatar(img),c.itens(vídeos {titulo,img|video,views,quando}),
 c.emClique (clica em Seja membro), c.niveis=[{nome,preco,beneficios[]}], c.escolha, c.emEscolha,
 c.viral={i,t,de,ate,dur} (câmera vai no vídeo i, selo VIRAL e as views subindo, em milhões) */
T.ytcanal=c=>{const S=tela(c,'youtube.com/@'+(c.handle||'canal')+(c.emClique!=null?'/join':''));const {el,win}=S;win.classList.add('c2-yt');ytTopo(win);
 const ban=place(mk('div','abs',{borderRadius:'20px',overflow:'hidden'}),60,140,WW-120,230);
 const BN=['#e11d48','#2563eb','#16a34a','#f59e0b','#7c3aed','#0891b2','#ea580c','#db2777'];const bn=BN[(c.paleta??((c.canal||'').length))%BN.length];
 // logo aleatória (formas genéricas), escolhida pelo nome do canal
 const LG=['<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>','<path d="M12 2l2.9 6.9L22 9.6l-5.5 4.8L18.2 22 12 18.3 5.8 22l1.7-7.6L2 9.6l7.1-.7z"/>','<path d="M3 18l2-11 5 5 2-7 2 7 5-5 2 11z"/>','<path d="M12 2c3 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-5 3-7 0 3 1 4 3 4-1-3 0-6 0-8z"/>','<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4" fill="'+bn+'"/>','<path d="M4 4h16v16H4z" transform="rotate(45 12 12) scale(.8) translate(3 3)"/>','<path d="M12 3l9 16H3z"/>'];
 const hs=[...(c.canal||'c')].reduce((a,ch)=>a+ch.charCodeAt(0),0);const logo=`<svg viewBox="0 0 24 24" style="width:58%;height:58%"><g fill="#fff">${LG[(c.logo??hs)%LG.length]}</g></svg>`;
 ban.innerHTML=c.banner?`<img src="${src(c.banner)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`:`<div style="position:absolute;inset:0;background:${bn}"></div>`;win.appendChild(ban);
 const ini_=logo;const av=place(mk('div','abs',{borderRadius:'50%',overflow:'hidden',background:bn,display:'flex',alignItems:'center',justifyContent:'center',boxShadow:'0 0 0 6px #0f0f0f'}),60,400,190,190);av.innerHTML=c.avatar?`<img src="${src(c.avatar)}" style="width:100%;height:100%;object-fit:cover">`:logo;win.appendChild(av);
 const inf=place(mk('div','abs'),290,400,1200,200);
 inf.innerHTML=`<div style="font-size:52px;font-weight:800;letter-spacing:-1px">${c.canal||'Canal'}</div><div style="font-size:23px;color:#aaa;margin-top:8px"><b style="color:#f1f1f1">@${c.handle||'canal'}</b> • ${c.inscritos||'215 mil inscritos'} • ${c.nvideos||'312 vídeos'}</div><div style="font-size:22px;color:#aaa;margin-top:8px">${c.sobre||'Histórias e bastidores que ninguém conta ›'}</div>
  <div style="display:flex;gap:16px;margin-top:20px">${btn('Inscrever-se','#f1f1f1','#0f0f0f')}<span class="sm">${btn('Seja membro','transparent','#f1f1f1','border:2px solid #f1f1f1')}</span></div>`;win.appendChild(inf);
 const abas=place(mk('div','abs',{display:'flex',gap:'44px',fontSize:'24px',fontWeight:700,color:'#aaa',borderBottom:'1.5px solid #333',paddingBottom:'14px'}),60,640,WW-120);
 abas.innerHTML='<span style="color:#fff;border-bottom:3px solid #fff;padding-bottom:12px">Início</span><span>Vídeos</span><span>Shorts</span><span class="ab-m">Membros</span><span>Playlists</span>';win.appendChild(abas);
 const it=(c.itens||[]).slice(0,4);const cw=355,th=200;const cards=it.map((o,i)=>{const d=place(mk('div','abs'),60+i*(cw+26),700,cw,th+90);
  d.innerHTML=`<div style="position:absolute;left:0;top:0;width:${cw}px;height:${th}px;border-radius:14px;overflow:hidden">${capa(o.video?{video:o.video}:(o.capa||{img:o.img}),34)}</div><div style="position:absolute;left:0;top:${th+12}px;right:0;font-size:22px;font-weight:700;line-height:1.25">${o.titulo}</div><div style="position:absolute;left:0;top:${th+70}px;font-size:18px;color:#aaa" class="vw">${viewsTxt(o.views||.4)} de visualizações • ${o.quando||'há 1 semana'}</div>`;win.appendChild(d);return d});
 const VR=c.viral;let bdg=null;if(VR){bdg=mk('div','abs',{left:'14px',top:'14px',background:ACC,color:'#111',fontWeight:900,fontSize:'22px',borderRadius:'10px',padding:'6px 14px',zIndex:3});bdg.textContent='🔥 VIRAL';cards[VR.i||0].appendChild(bdg)}
 // janela de níveis
 const nv=c.niveis||[{nome:'Torcedor',preco:'R$ 2,00/mês',beneficios:['Selo de membro ao lado do nome','Emojis exclusivos']},{nome:'Camisa 10',preco:'R$ 3,00/mês',beneficios:['Tudo do nível anterior','Vídeos só para membros','Lives exclusivas']}];
 const ov=place(mk('div','abs',{background:'rgba(0,0,0,.62)',zIndex:8}),0,52,WW,WH-52);win.appendChild(ov);
 const md=place(mk('div','abs',{background:'#212121',borderRadius:'24px',padding:'40px 46px',boxShadow:'0 30px 90px rgba(0,0,0,.7)',zIndex:9}),(WW-1180)/2,150,1180);
 md.innerHTML=`<div style="display:flex;align-items:center;gap:20px"><span style="width:70px;height:70px;border-radius:50%;overflow:hidden;background:${bn};flex:none;display:flex;align-items:center;justify-content:center">${c.avatar?`<img src="${src(c.avatar)}" style="width:100%;height:100%;object-fit:cover">`:ini_}</span><div><div style="font-size:36px;font-weight:800">Seja membro de ${c.canal||'Canal'}</div><div style="font-size:21px;color:#aaa;margin-top:4px">Apoie o canal com um valor mensal e receba benefícios</div></div></div>
  <div style="display:flex;gap:30px;margin-top:34px">${nv.map((n,i)=>`<div class="nv" style="flex:1;background:#2c2c2c;border-radius:18px;padding:30px 32px;border:3px solid transparent">
   <div style="font-size:22px;color:#aaa;font-weight:700;text-transform:uppercase;letter-spacing:1px">${n.nome}</div><div style="font-size:50px;font-weight:800;margin:8px 0 18px">${n.preco}</div>
   ${n.beneficios.map(b=>`<div style="display:flex;gap:12px;align-items:flex-start;font-size:22px;color:#ddd;margin:10px 0"><span style="color:${ACC}">✓</span>${b}</div>`).join('')}
   <div class="pt" style="margin-top:24px;text-align:center;background:#3ea6ff;color:#0f0f0f;font-weight:800;font-size:24px;border-radius:24px;padding:14px">Participar</div></div>`).join('')}</div>`;win.appendChild(md);
 const tc=c.emClique,te=c.emEscolha,esc=c.escolha;const K=[];
 if(tc!=null){K.push({t:Math.max(.2,tc-1.1),x:X(900),y:Y(760)},{t:tc,x:X(290+150+170),y:Y(400+190),clique:true});
  if(te!=null&&esc!=null){const cwm=(1180-92-30*(nv.length-1))/nv.length;K.push({t:te,x:X((WW-1180)/2+46+esc*(cwm+30)+cwm/2),y:Y(150+150+330),clique:true})}}
 const cf=focoCam(c.foco||(VR?[{t:.3,x:X(700),y:Y(470),s:1.12},{t:VR.t,x:X(60+(VR.i||0)*381+177),y:Y(820),s:1.75}]:tc!=null?[{t:.3,x:X(700),y:Y(470),s:1.18},{t:tc+.2,x:W/2,y:H/2-20,s:1.02}]:[{t:.3,x:X(700),y:Y(470),s:1.15}]));
 return {el,upd(lt){if(K.length&&!K._ok){K._ok=1;const b=inf.querySelector('.sm');K[1].x=X(inf.offsetLeft+b.offsetLeft+b.offsetWidth/2);K[1].y=Y(inf.offsetTop+b.offsetTop+b.offsetHeight/2);
   if(K[2]){const d0=md.style.display;md.style.display='block';const pt=md.querySelectorAll('.pt')[esc];let x=pt.offsetLeft,y=pt.offsetTop,e=pt.offsetParent;while(e&&e!==md){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}K[2].x=X(md.offsetLeft+x+pt.offsetWidth/2);K[2].y=Y(md.offsetTop+y+pt.offsetHeight/2);md.style.display=d0}}
  S.base(lt,K);S.cam.style.transform=cf(lt);anim(ban,lt,.1,'zoom',.6);anim(av,lt,.3,'pop',.5);anim(inf,lt,.35,'sobe');anim(abas,lt,.5,'sobe');cards.forEach((d,i)=>anim(d,lt,.6+i*.08,'sobe'));
  const sm=inf.querySelector('.sm span');const hov=tc!=null&&lt>tc-.35;sm.style.background=hov?'#3f3f3f':'transparent';sm.style.transform=hov&&lt<tc+.25?'scale(.96)':'';
  if(VR){const d=cards[VR.i||0];const on=lt>VR.t;const q=EZ.mola(P(lt,VR.t,.6));d.firstChild.style.boxShadow=on?`0 0 0 ${lerp(0,6,q)}px ${ACC}, 0 0 40px ${ACC}88`:'none';bdg.style.display=on?'block':'none';if(on)anim(bdg,lt,VR.t+.2,'pop',.4);
   const k=EZ.sai(P(lt,VR.t+.3,VR.dur||2.2));const vw=d.querySelector('.vw');vw.innerHTML=`<b style="color:${on?ACC:'#aaa'};font-size:${on?24:18}px">${viewsTxt(lerp(VR.de??.01,VR.ate??1,on?k:0))} de visualizações</b>`}
  if(tc==null&&!VR){const g=.5+.5*Math.sin(lt*3);sm.style.boxShadow=lt>1.2?`0 0 0 ${3+3*g}px ${ACC}55`:'none'}
  const aberto=tc!=null&&lt>tc+.15;ov.style.display=md.style.display=aberto?'block':'none';
  if(aberto){ov.style.opacity=cl((lt-tc-.15)/.3);anim(md,lt,tc+.15,'pop',.45);md.querySelectorAll('.nv').forEach((n,i)=>{const on=te!=null&&esc===i&&lt>te-.25;n.style.borderColor=on?ACC:'transparent';n.style.transform=on?'translateY(-8px)':'';const pt=n.querySelector('.pt');pt.style.background=on&&lt>te?ACC:'#3ea6ff';pt.textContent=on&&lt>te?'✓ Membro':'Participar'})}}}};

/* ---------- L25 Página do vídeo: trecho tocando, rola até a descrição ----------
 c.video (videos-usuario/...mp4) ou c.img, c.titulo, c.canal, c.inscritos, c.views, c.quando, c.desc=[linhas], c.destaque (índice),
 c.emRolar, c.emMais (clica em "mais"), c.emDestaque, c.membro (mostra botão Seja membro), c.sugeridos=[{titulo,img,canal,views}] */
T.ytvideo=c=>{const S=tela(c,'youtube.com/watch?v=…');const {el,win}=S;win.classList.add('c2-yt');
 const vp=place(mk('div','abs',{overflow:'hidden'}),0,140,WW,WH-140);win.appendChild(vp);const pg=place(mk('div','abs'),0,0,WW,1600);vp.appendChild(pg);ytTopo(win);
 const pl=place(mk('div','abs',{borderRadius:'18px',overflow:'hidden',background:'#000'}),40,10,1060,596);pl.innerHTML=capa(c.video?{video:c.video,dur:' '}:{img:c.img,dur:' '},60)+
  `<div style="position:absolute;left:0;right:0;bottom:0;height:80px;background:linear-gradient(0deg,rgba(0,0,0,.7),transparent)"><div style="position:absolute;left:24px;right:24px;bottom:48px;height:6px;background:rgba(255,255,255,.3);border-radius:3px"><div class="pr" style="height:100%;width:0;background:#ff1f1f;border-radius:3px"></div></div><div class="tm" style="position:absolute;left:24px;bottom:12px;font-size:21px;font-weight:600"></div></div>`;pg.appendChild(pl);
 const inf=place(mk('div','abs'),40,626,1060);inf.innerHTML=`<div style="font-size:33px;font-weight:700;line-height:1.2">${c.titulo||'Título do vídeo'}</div><div style="display:flex;align-items:center;gap:16px;margin-top:18px;font-size:22px"><span style="width:54px;height:54px;border-radius:50%;overflow:hidden;background:${AV[0]};flex:none">${c.avatar?`<img src="${src(c.avatar)}" style="width:100%;height:100%;object-fit:cover">`:''}</span><div><div style="font-weight:700">${c.canal||'Canal'}</div><div style="color:#aaa;font-size:19px">${c.inscritos||'215 mil inscritos'}</div></div>${c.membro?`<span class="sm" style="margin-left:14px">${btn('Seja membro','transparent','#f1f1f1','border:2px solid #f1f1f1;font-size:21px;padding:9px 20px')}</span>`:''}<span style="margin-left:${c.membro?10:18}px">${btn('Inscrever-se','#f1f1f1','#0f0f0f','font-size:21px;padding:10px 22px')}</span><span style="margin-left:auto;background:#272727;padding:10px 22px;border-radius:24px;font-weight:600">👍 ${c.likes||'12 mil'}</span></div>`;pg.appendChild(inf);
 const ds=c.desc||['Neste vídeo eu conto a história completa.','','📩 Contato comercial: contato@seucanal.com'];
 const db=place(mk('div','abs',{background:'#272727',borderRadius:'16px',padding:'20px 24px',fontSize:'23px',lineHeight:1.55,overflow:'hidden'}),40,820,1060);
 db.innerHTML=`<div style="font-weight:700">${viewsTxt(c.views||1.2)} de visualizações  ${c.quando||'há 2 semanas'}</div>`+ds.map((l,i)=>`<div class="ln" style="position:relative;min-height:1.55em;border-radius:8px;padding:0 8px;margin:0 -8px"><span class="mk" style="position:absolute;left:0;top:2px;bottom:2px;width:0;border-radius:8px;background:${ACC}"></span><span class="tx" style="position:relative">${l||'&nbsp;'}</span></div>`).join('')+`<div class="mais" style="font-weight:700;margin-top:6px">…mais</div>`;pg.appendChild(db);
 const sug=(c.sugeridos||[]).slice(0,5).map((o,i)=>{const d=place(mk('div','abs'),1130,10+i*150,460,135);d.innerHTML=`<div style="position:absolute;left:0;top:0;width:236px;height:133px;border-radius:12px;overflow:hidden">${capa(o.video?{video:o.video}:{img:o.img},24)}</div><div style="position:absolute;left:252px;top:0;right:0;font-size:20px;font-weight:600;line-height:1.25">${o.titulo}</div><div style="position:absolute;left:252px;top:84px;font-size:17px;color:#aaa">${o.canal||c.canal||''} • ${viewsTxt(o.views||.5)}</div>`;pg.appendChild(d);return d});
 const tR=c.emRolar,tM=c.emMais??(tR!=null?tR+1:null),tD=c.emDestaque??(tM!=null?tM+.8:null),hi=c.destaque??ds.length-1;
 const linhasCurtas=2,lh=23*1.55;const K=[];
 if(tM!=null)K.push({t:Math.max(.2,tM-1),x:X(900),y:Y(700)},{t:tM,x:X(40+24+60),y:Y(140+820-(tR!=null?560:0)+20+lh*(linhasCurtas+1)+18),clique:true});
 return {el,upd(lt){const aberto=tM!=null&&lt>tM+.1;db.style.height=aberto?'auto':(20+lh*(linhasCurtas+1)+40)+'px';db.querySelector('.mais').textContent=aberto?'Mostrar menos':'…mais';
  db.querySelectorAll('.ln').forEach((l,i)=>{l.style.display=(!aberto&&i>=linhasCurtas)?'none':'block'});
  if(K.length&&!K._ok&&!aberto){K._ok=1;const m=db.querySelector('.mais');K[1].x=X(db.offsetLeft+m.offsetLeft+60);K[1].y=Y(140+db.offsetTop+m.offsetTop+m.offsetHeight/2-(tR!=null?560:0))}
  S.base(lt,K);anim(pl,lt,.05,'zoom',.5);anim(inf,lt,.2,'sobe');sug.forEach((d,i)=>anim(d,lt,.3+i*.07,'sobe'));anim(db,lt,.35,'sobe');
  const dur=c.duracaoVideo||612,prog=(c.inicioVideo||.22)+lt*.004;pl.querySelector('.pr').style.width=cl(prog)*100+'%';const s=Math.floor(cl(prog)*dur);pl.querySelector('.tm').textContent=`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')} / ${Math.floor(dur/60)}:${String(dur%60).padStart(2,'0')}`;
  const ky=tR!=null?EZ.aula(P(lt,tR,.9)):0;pg.style.transform=`translateY(${-560*ky}px)`;
  db.querySelectorAll('.ln').forEach((l,i)=>{if(!aberto&&i>=linhasCurtas)return;if(aberto&&i>=linhasCurtas)anim(l,lt,tM+.1+(i-linhasCurtas)*.07,'sobe',.4);
   const mk_=l.querySelector('.mk'),on=tD!=null&&i===hi&&lt>tD;const k=on?EZ.sai(P(lt,tD,.5)):0;mk_.style.width=(k*100)+'%';mk_.style.opacity=g2?.9:.85;l.querySelector('.tx').style.color=k>.5?'#0f0f0f':'#f1f1f1';l.querySelector('.tx').style.fontWeight=on?700:400});
  const sm=inf.querySelector('.sm span');if(sm&&c.emMembro!=null){const g=lt>c.emMembro;sm.style.boxShadow=g?`0 0 0 ${4+3*Math.sin(lt*5)}px ${ACC}`:'none';sm.style.borderColor=g?ACC:'#f1f1f1'}
  const cam=c.foco?null:(tD!=null?[{t:.2,x:X(570),y:Y(450),s:1.1},{t:tR,x:X(570),y:Y(520),s:1.05},{t:tD-.2,x:X(560),y:Y(140+820-560+80+lh*hi),s:1.35}]:[{t:.2,x:X(570),y:Y(450),s:1.16}]);
  S.cam.style.transform=focoCam(c.foco||cam)(lt)}}};

/* ---------- L26 Caderno anotado à mão ----------
 c.titulo, c.itens=[texto], c.em=[t], c.marca ('check'|'circulo'|null), c.destaque (índice circulado), c.emDestaque, c.rot (graus) */
const LAPIS='<svg viewBox="0 0 64 64" style="width:100%;height:100%;filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35))"><path d="M8 56l6-16 34-34 10 10-34 34z" fill="#f5b400" stroke="#3a2a00" stroke-width="2"/><path d="M8 56l6-16 10 10z" fill="#f3d9a4" stroke="#3a2a00" stroke-width="2"/><path d="M8 56l3-8 5 5z" fill="#222"/><path d="M48 6l10 10 3-3a3 3 0 0 0 0-4l-6-6a3 3 0 0 0-4 0z" fill="#ef8f9f" stroke="#3a2a00" stroke-width="2"/></svg>';
T.caderno=c=>{const el=mk('div','cena');const pw=c.w||1160,ph=c.h||820,px=(W-pw)/2,py=(H-ph)/2+20;
 const pp=place(mk('div','abs',{borderRadius:'10px',background:'#fbf7ea',boxShadow:'0 40px 90px rgba(0,0,0,.55),inset 0 0 60px rgba(150,120,60,.12)',transform:`rotate(${c.rot??-2}deg)`,overflow:'hidden'}),px,py,pw,ph);pp._base=`rotate(${c.rot??-2}deg)`;pp._flut=false;
 const L=74;pp.innerHTML=`<div style="position:absolute;inset:0;background:repeating-linear-gradient(180deg,transparent 0 ${L-2}px,rgba(70,120,200,.35) ${L-2}px ${L}px);background-position:0 128px"></div><div style="position:absolute;left:120px;top:0;bottom:0;width:2.5px;background:rgba(220,60,60,.55)"></div>`+
  `<div style="position:absolute;left:0;right:0;top:-14px;height:40px;display:flex;justify-content:space-around;padding:0 40px">${Array.from({length:14},()=>'<span style="width:22px;height:44px;border-radius:11px;background:linear-gradient(90deg,#555,#ddd 50%,#777);box-shadow:0 3px 4px rgba(0,0,0,.4)"></span>').join('')}</div>`;
 el.appendChild(pp);const ink=c.tinta||'#1f3a8a';
 const tt=place(mk('div','abs c2-mao',{fontSize:'70px',color:ink,whiteSpace:'nowrap'}),150,40);tt.textContent=c.titulo||'Anotações';pp.appendChild(tt);
 const it=c.itens||[];const em=c.em||it.map((_,i)=>.8+i*1.3);
 const ls=it.map((t,i)=>{const d=place(mk('div','abs c2-mao',{fontSize:'56px',color:ink,whiteSpace:'nowrap',lineHeight:1}),150,128+L*(i+1)-62);d.innerHTML=`<span class="tx">${t}</span>`;pp.appendChild(d);return d});
 const lap=place(mk('div','abs',{zIndex:5}),0,0,110,110);pp.appendChild(lap);lap.innerHTML=LAPIS;lap._flut=false;
 const circ=document.createElementNS('http://www.w3.org/2000/svg','svg');circ.setAttribute('viewBox','0 0 100 40');circ.setAttribute('preserveAspectRatio','none');Object.assign(circ.style,{position:'absolute',overflow:'visible'});
 circ.innerHTML=`<path d="M6 22 C 4 6, 92 2, 96 18 C 99 34, 20 40, 8 28 C 2 20, 30 8, 60 9" fill="none" stroke="${c.corDestaque||'#dc2626'}" stroke-width="2.6" stroke-linecap="round" vector-effect="non-scaling-stroke" style="stroke-width:5px"/>`;pp.appendChild(circ);
 const marcas=ls.map((d,i)=>{const m=place(mk('div','abs c2-mao',{fontSize:'64px',color:'#16a34a',opacity:0}),80,128+L*(i+1)-70);m.textContent='✓';pp.appendChild(m);return m});
 const cps=c.cps||16;
 return {el,upd(lt){anim(pp,lt,0,'zoom',.6);anim(tt,lt,.25,'nada');
  let px_=-1,py_=0;ls.forEach((d,i)=>{const t0=em[i],tx=d.querySelector('.tx');const n=it[i].length,dw=tx.offsetWidth||n*24;const k=cl((lt-t0)*cps/n);
   tx.style.clipPath=`inset(-20px ${(1-k)*100}% -20px 0)`;if(lt>=t0&&k<1){px_=150+dw*k;py_=128+L*(i+1)-62}
   if(c.marca==='check'){const q=P(lt,t0+n/cps+.05,.3);marcas[i].style.opacity=q;marcas[i].style.transform=`scale(${lerp(1.6,1,EZ.sai(q))})`}});
  if(px_>=0){lap.style.display='block';lap.style.left=(px_-12)+'px';lap.style.top=(py_-50+Math.sin(lt*38)*4)+'px';lap.style.transform=`rotate(${Math.sin(lt*21)*4}deg)`}else{const fim=em.length?em[em.length-1]+it[it.length-1].length/cps:0;const q=EZ.aula(P(lt,fim,.6));lap.style.display=lt<(em[0]||0)-.3?'none':'block';if(lt>fim){lap.style.left=lerp(150+((ls[ls.length-1]||{}).querySelector?ls[ls.length-1].querySelector('.tx').offsetWidth:0),pw-180,q)+'px';lap.style.top=lerp(128+L*ls.length-112,ph-200,q)+'px'}}
  const di=c.destaque,td=c.emDestaque;if(di!=null&&td!=null&&lt>td){const tx=ls[di].querySelector('.tx');const w=tx.offsetWidth+60;place(circ,150-30,128+L*(di+1)-72,w,82);const pa=circ.querySelector('path');const len=420;pa.style.strokeDasharray=len;pa.style.strokeDashoffset=len*(1-EZ.sai(P(lt,td,.6)));circ.style.display='block'}else circ.style.display='none'}}};

/* ---------- L27 Calendário ----------
 c.mes, c.ano, c.inicio (dia da semana do dia 1: 0=dom), c.dias, c.marcas=[{de,ate,t,rotulo}|{dia,t,rotulo,circulo:true}], c.hoje */
T.calendario=c=>{const el=mk('div','cena');const leg=(c.marcas||[]).some(m=>m.rotulo)?96:0;const cw=c.w||1060,ch=c.h||(leg?800:860),x0=(W-cw)/2,y0=(H-ch-leg)/2+20;
 const cd=place(mk('div','abs',{borderRadius:'26px',background:g2c?'linear-gradient(180deg,#232427,#17181a)':'#ffffff',boxShadow:g2c?'0 40px 90px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.12),0 0 0 1.5px rgba(255,255,255,.07)':'0 40px 90px rgba(0,10,50,.55)',color:g2c?'#f2f2f2':'#111',overflow:'visible'}),x0,y0,cw,ch+leg);el.appendChild(cd);
 const topo=place(mk('div','abs',{borderRadius:'26px 26px 0 0',background:g2c?'#2c2e31':'linear-gradient(180deg,#ffb21e,#f27a0c)'}),0,0,cw,150);topo.innerHTML=`<div style="position:absolute;left:46px;top:34px;font-size:64px;font-weight:800;letter-spacing:-1.5px;color:${g2c?ACC:'#fff'}">${c.mes||'Fevereiro'}</div><div style="position:absolute;right:46px;top:52px;font-size:42px;font-weight:600;color:${g2c?'#8a8f91':'rgba(255,255,255,.85)'}">${c.ano||''}</div>`;cd.appendChild(topo);
 const ar=place(mk('div','abs',{display:'flex',justifyContent:'space-around',padding:'0 120px'}),0,-26,cw,60);ar.innerHTML=Array.from({length:4},()=>`<span style="width:26px;height:60px;border-radius:13px;background:linear-gradient(90deg,#555,#ddd 50%,#777);box-shadow:0 4px 6px rgba(0,0,0,.4)"></span>`).join('');cd.appendChild(ar);
 const sem=['D','S','T','Q','Q','S','S'],cl_=(cw-80)/7,rh=(ch-150-100)/6;const hd=place(mk('div','abs',{display:'flex'}),40,168,cw-80,40);hd.innerHTML=sem.map(s=>`<span style="width:${cl_}px;text-align:center;font-size:24px;font-weight:700;color:${g2c?'#8a8f91':'#888'}">${s}</span>`).join('');cd.appendChild(hd);
 const ini=c.inicio??1,nd=c.dias||28;const cells=[];for(let d=1;d<=nd;d++){const p=ini+d-1,cx=40+(p%7)*cl_,cy=220+Math.floor(p/7)*rh;const e=place(mk('div','abs',{display:'flex',alignItems:'center',justifyContent:'center',fontSize:'38px',fontWeight:600,borderRadius:'18px',fontVariantNumeric:'tabular-nums'}),cx+6,cy+6,cl_-12,rh-12);e.textContent=d;e._flut=false;cd.appendChild(e);cells[d]=e}
 const mk_=c.marcas||[];const lg=place(mk('div','abs',{display:'flex',gap:'22px',justifyContent:'center',alignItems:'center'}),0,ch-4,cw,80);cd.appendChild(lg);
 const rot=mk_.map(m=>{const r=mk('div','g2c-ui',{display:m.rotulo?'flex':'none',alignItems:'center',gap:'12px',background:m.circulo?'transparent':ACC,color:m.circulo?(g2c?ACC:'#f27a0c'):'#111',border:m.circulo?`3px solid ${g2c?ACC:'#f27a0c'}`:'none',fontWeight:800,fontSize:'27px',borderRadius:'16px',padding:'10px 22px',whiteSpace:'nowrap'});r.innerHTML=`<span style="opacity:.75;font-variant-numeric:tabular-nums">${m.dia!=null?'dia '+m.dia:m.de+' a '+m.ate}</span><span>${m.rotulo||''}</span>`;lg.appendChild(r);return r});
 const circs=mk_.map(m=>{if(!m.circulo)return null;const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('viewBox','0 0 100 100');Object.assign(s.style,{position:'absolute',overflow:'visible',zIndex:3});s.innerHTML=`<path d="M50 6 C 80 4, 97 30, 94 55 C 90 85, 55 98, 30 90 C 5 80, 2 45, 16 24 C 26 10, 45 5, 62 9" fill="none" stroke="${g2c?ACC:'#f27a0c'}" stroke-width="6" stroke-linecap="round"/>`;cd.appendChild(s);return s});
 return {el,upd(lt){anim(cd,lt,0,'zoom',.6);hd.style.opacity=cl((lt-.2)/.3);
  for(let d=1;d<=nd;d++){const e=cells[d];anim(e,lt,.25+d*.012,'pop',.35);e.style.background='transparent';e.style.color='inherit';e.style.boxShadow='none'}
  if(c.hoje&&cells[c.hoje]){cells[c.hoje].style.boxShadow=`inset 0 0 0 3px ${g2c?'#8a8f91':'#999'}`}
  mk_.forEach((m,j)=>{if(lt<m.t)return;const a=m.de??m.dia,b=m.ate??m.dia;for(let d=a;d<=b;d++){const e=cells[d];if(!e)continue;const q=P(lt,m.t+(d-a)*.09,.3);if(q<=0)continue;if(!m.circulo){e.style.background=ACC;e.style.color='#111';e.style.transform=`scale(${lerp(.7,1,EZ.mola(q))})`}}
   const ea=cells[a],eb=cells[b];if(!ea||!eb)return;anim(rot[j],lt,m.t+(b-a)*.09+.15,'pop',.45);
   const s=circs[j];if(s){const e=ea;place(s,parseFloat(e.style.left)-14,parseFloat(e.style.top)-14,cl_+16,rh+16);const pa=s.querySelector('path');pa.style.strokeDasharray=330;pa.style.strokeDashoffset=330*(1-EZ.sai(P(lt,m.t,.55)));e.style.color=g2c?ACC:'#ef4444';e.style.fontWeight=800}})
  rot.forEach((r,j)=>{if(lt<mk_[j].t)r.style.opacity=0})}}};

/* ---------- L28 Escritório em 3D (three.js) ----------
 c.video / c.img: o que toca no monitor; c.titulo (título do vídeo na tela); c.emZoom: câmera entra na tela; c.rotulo (texto mono no canto)
 c.capas=[img…] na coluna de sugeridos da tela. A pessoa é estilizada (de costas), sem rosto, como figura de explicação. */
T.mesa3d=c=>{c.deriva=0;c.respira=0;c.batidas=false;c._bat=[];const el=mk('div','cena');const BW=2112,BH=1188;if(!window.THREE){el.textContent='three.js ausente';return {el,upd(){}}}
 const TH=THREE;const cv=document.createElement('canvas');cv.width=BW;cv.height=BH;Object.assign(cv.style,{position:'absolute',left:(W-BW)/2+'px',top:(H-BH)/2+'px',width:BW+'px',height:BH+'px'});el.appendChild(cv);
 const rd=new TH.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});rd.setPixelRatio(1);rd.setSize(BW,BH,false);rd.shadowMap.enabled=true;rd.shadowMap.type=TH.PCFSoftShadowMap;rd.outputEncoding=TH.sRGBEncoding;rd.toneMapping=TH.ACESFilmicToneMapping;rd.toneMappingExposure=1.05;
 const sc=new TH.Scene();const fundo=g2?0x0c1011:0x081433;sc.background=new TH.Color(fundo);sc.fog=new TH.Fog(fundo,5,11);
 const cam=new TH.PerspectiveCamera(36,BW/BH,.03,40);
 const M=(col,o={})=>new TH.MeshStandardMaterial(Object.assign({color:col,roughness:.78,metalness:0},o));
 const add=(g,m,x,y,z,sh=true)=>{const o=new TH.Mesh(g,m);o.position.set(x,y,z);o.castShadow=sh;o.receiveShadow=true;sc.add(o);return o};
 const box=(w,h,d,m,x,y,z)=>add(new TH.BoxGeometry(w,h,d),m,x,y,z);
 const cyl=(r1,r2,h,m,x,y,z,s=24)=>add(new TH.CylinderGeometry(r1,r2,h,s),m,x,y,z);
 const sph=(r,m,x,y,z)=>add(new TH.SphereGeometry(r,32,24),m,x,y,z);
 // sala
 const piso=add(new TH.PlaneGeometry(14,14),M(g2?0x2a2320:0x3b2d24,{roughness:.85}),0,0,0,false);piso.rotation.x=-Math.PI/2;
 const parede=add(new TH.PlaneGeometry(14,6),M(g2?0x1d2626:0x1c2b4a,{roughness:.95}),0,3,-1.75,false);
 const lado=add(new TH.PlaneGeometry(8,6),M(g2?0x182020:0x182644,{roughness:.95}),-2.6,3,1,false);lado.rotation.y=Math.PI/2;
 // prateleira, livros, quadro
 box(1.1,.03,.22,M(0x6b4a33),-.95,1.85,-1.63);const cores=[0xffb21e,0x2563eb,0xe11d48,0xf59e0b,0xf2f2f2,0x16a34a,0x7c3aed];
 for(let i=0;i<9;i++){const h=.18+((i*37)%7)/70;box(.05,h,.17,M(g2&&i%3?0x3a3f42:cores[i%cores.length]),-1.42+i*.075,1.865+h/2,-1.63)}
 const qd=box(.62,.42,.02,M(0x111111),.95,1.75,-1.73);const qi=add(new TH.PlaneGeometry(.56,.36),new TH.MeshStandardMaterial({color:g2?0xffb21e:0x3ea6ff,roughness:.6,emissive:g2?0x1a2005:0x061a33}),.95,1.75,-1.715,false);
 // mesa
 const madeira=M(g2?0x5a4130:0x6b4a33,{roughness:.6});box(1.9,.05,.85,madeira,0,.75,-1.05);[[-.88,-1.4],[.88,-1.4],[-.88,-.7],[.88,-.7]].forEach(([x,z])=>box(.05,.73,.05,M(0x222222,{metalness:.6,roughness:.4}),x,.365,z));
 // fita de LED atrás da mesa (acento)
 const led=box(1.8,.012,.012,new TH.MeshBasicMaterial({color:g2?0xffb21e:0x3ea6ff}),0,.78,-1.47);led.castShadow=false;
 // monitor
 const sx=1.04,sy=sx*9/16,mcY=1.16,mcZ=-1.18;box(sx+.05,sy+.05,.035,M(0x0b0b0c,{roughness:.35,metalness:.3}),0,mcY,mcZ-.02);cyl(.025,.03,.3,M(0x1b1b1d,{metalness:.5,roughness:.35}),0,.92,mcZ-.05);box(.32,.015,.2,M(0x1b1b1d,{metalness:.5,roughness:.35}),0,.783,mcZ-.02);
 const tcv=document.createElement('canvas');tcv.width=1600;tcv.height=900;const tx=tcv.getContext('2d');const tex=new TH.CanvasTexture(tcv);tex.encoding=TH.sRGBEncoding;tex.anisotropy=8;
 const telaM=add(new TH.PlaneGeometry(sx,sy),new TH.MeshBasicMaterial({map:tex,toneMapped:false}),0,mcY,mcZ+.0,false);
 // teclado, mouse, caneca, luminária, planta
 box(.46,.02,.15,M(0x1d1d20,{roughness:.5}),-.02,.785,-.72);box(.07,.025,.11,M(0x1d1d20,{roughness:.4}),.34,.787,-.72);
 cyl(.045,.04,.1,M(g2?0xffb21e:0xf2f2f2,{roughness:.4}),.62,.825,-.82);
 cyl(.08,.09,.02,M(0x222222,{metalness:.5}),-.72,.785,-1.25);cyl(.012,.012,.45,M(0x222222,{metalness:.5}),-.72,1.0,-1.25);const cup=cyl(.07,.11,.1,M(0x222222,{metalness:.5}),-.62,1.2,-1.2);cup.rotation.z=-.6;
 cyl(.08,.065,.16,M(0xc2b8a3),.78,.86,-1.3);for(let i=0;i<7;i++){const a=i*.9;sph(.07+((i*13)%5)/100,M(0x2f7d3b,{roughness:.9}),.78+Math.cos(a)*.06,1.0+(i%3)*.05,-1.3+Math.sin(a)*.06)}
 // cadeira
 const cad=M(0x1f2226,{roughness:.6});box(.52,.07,.5,cad,0,.5,-.1);const enc=box(.5,.5,.06,cad,0,.83,.17);enc.rotation.x=-.1;cyl(.03,.03,.42,M(0x333333,{metalness:.6}),0,.27,-.1);
 for(let i=0;i<5;i++){const p=box(.3,.03,.04,M(0x333333,{metalness:.6}),Math.cos(i*1.256)*.15,.06,-.1+Math.sin(i*1.256)*.15);p.rotation.y=-i*1.256}
 // pessoa (de costas)
 const camisa=M(g2?0x2b3a3a:0x1e3a8a,{roughness:.85}),pele=M(0xc68b62,{roughness:.7}),cabelo=M(0x1b1410,{roughness:.9});
 const tronco=add(new TH.CylinderGeometry(.17,.2,.42,28),camisa,0,.86,-.06);tronco.scale.set(1.15,1,.75);
 const ombros=[sph(.08,camisa,-.17,1.01,-.07),sph(.08,camisa,.17,1.01,-.07)];ombros.forEach(o=>o.scale.set(1,.9,.75));
 cyl(.05,.055,.08,pele,0,1.13,-.08);const cab=sph(.11,pele,0,1.27,-.09);cab.scale.set(1,1.12,1);const cab2=sph(.116,cabelo,0,1.3,-.07);cab2.scale.set(1,1.05,1);
 [-.11,.11].forEach(x=>sph(.025,pele,x,1.26,-.09));
 const braco=(x)=>{const a=new TH.Vector3(x*.2,1.0,-.1),b=new TH.Vector3(x*.17,.8,-.66);const d=b.clone().sub(a);const m=add(new TH.CylinderGeometry(.045,.04,d.length(),12),camisa,0,0,0);m.position.copy(a.clone().add(b).multiplyScalar(.5));m.quaternion.setFromUnitVectors(new TH.Vector3(0,1,0),d.clone().normalize());sph(.04,pele,b.x,b.y,b.z-.02);return m};braco(-1);braco(1);
 // luzes
 sc.add(new TH.HemisphereLight(g2?0x9fb7b0:0xa8c4ff,0x2a1d14,.45));
 const key=new TH.DirectionalLight(0xffe2c4,.9);key.position.set(-2.5,3.2,2.2);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-3,right:3,top:3,bottom:-3});key.shadow.bias=-.0005;sc.add(key);
 const luzTela=new TH.PointLight(g2?0xcfe8ff:0x9cc4ff,1.4,3.2,2);luzTela.position.set(0,1.16,-.95);sc.add(luzTela);
 const lamp=new TH.PointLight(0xffb36b,1.3,3,2);lamp.position.set(-.55,1.12,-1.1);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);sc.add(lamp);
 const acento=new TH.PointLight(g2?0xffb21e:0x3ea6ff,.7,2.2,2);acento.position.set(0,.85,-1.5);sc.add(acento);
 // imagens da tela (quadros do trecho pré-carregados: o render espera todas)
 const imgs=[];const pre=mk('div',null,{display:'none'});el.appendChild(pre);
 const ldImg=s=>{const im=new Image();im.src=src(s);pre.appendChild(im);return im};
 if(c.video)for(let i=0;i<90;i++)imgs.push(ldImg(vq(c.video,i)));else if(c.img)imgs.push(ldImg(c.img));
 const caps=(c.capas||[]).slice(0,4).map(ldImg);
 const rr=(x,y,w,h,r)=>{tx.beginPath();tx.moveTo(x+r,y);tx.arcTo(x+w,y,x+w,y+h,r);tx.arcTo(x+w,y+h,x,y+h,r);tx.arcTo(x,y+h,x,y,r);tx.arcTo(x,y,x+w,y,r);tx.closePath()};
 const cover=(im,x,y,w,h)=>{if(!im||!im.complete||!im.naturalWidth)return;const s=Math.max(w/im.naturalWidth,h/im.naturalHeight);const iw=im.naturalWidth*s,ih=im.naturalHeight*s;tx.save();rr(x,y,w,h,14);tx.clip();tx.drawImage(im,x+(w-iw)/2,y+(h-ih)/2,iw,ih);tx.restore()};
 const desenha=lt=>{tx.fillStyle='#0f0f0f';tx.fillRect(0,0,1600,900);tx.fillStyle='#ff1f1f';rr(36,26,54,38,10);tx.fill();tx.fillStyle='#fff';tx.beginPath();tx.moveTo(56,35);tx.lineTo(74,45);tx.lineTo(56,55);tx.fill();
  tx.font='800 32px Inter, Arial';tx.fillText('YouTube',100,57);tx.strokeStyle='#3a3a3a';tx.lineWidth=2;rr(520,22,560,46,23);tx.stroke();
  const k=imgs.length>1?Math.floor(Math.max(0,lt)*15)%imgs.length:0;tx.fillStyle='#000';rr(36,96,1040,585,16);tx.fill();cover(imgs[k],36,96,1040,585);
  tx.fillStyle='rgba(255,255,255,.3)';tx.fillRect(56,660,1000,6);tx.fillStyle='#ff1f1f';tx.fillRect(56,660,1000*cl(.18+lt*.01),6);
  tx.fillStyle='#f1f1f1';tx.font='700 34px Inter, Arial';tx.fillText(c.titulo||'',40,736);tx.fillStyle=AV[0];tx.beginPath();tx.arc(64,800,26,0,7);tx.fill();tx.fillStyle='#f1f1f1';tx.font='700 24px Inter, Arial';tx.fillText(c.canal||'',104,794);tx.fillStyle='#aaa';tx.font='20px Inter, Arial';tx.fillText(c.inscritos||'',104,822);
  tx.fillStyle='#f1f1f1';rr(330,776,170,48,24);tx.fill();tx.fillStyle='#0f0f0f';tx.font='700 22px Inter, Arial';tx.fillText('Inscrever-se',350,808);
  for(let i=0;i<4;i++){const y=96+i*150;tx.fillStyle='#272727';rr(1110,y,250,140,12);tx.fill();cover(caps[i],1110,y,250,140);tx.fillStyle='#ddd';tx.font='600 20px Inter, Arial';tx.fillText(['Vídeo recomendado','Assista também','Mais do canal','Em alta'][i],1376,y+30);tx.fillStyle='#888';tx.font='17px Inter, Arial';tx.fillText(['1,2 mi','840 mil','2,1 mi','310 mil'][i]+' views',1376,y+58)}
  tex.needsUpdate=true};
 // câmera: por cima do ombro → aproxima da tela (V02) → entra na tela; balanço de mão contínuo
 const tgt=new TH.Vector3(0,mcY,mcZ);const p0=new TH.Vector3(1.05,1.56,1.3),p1=new TH.Vector3(.8,1.46,.98),pz=new TH.Vector3(0,mcY,mcZ+.86);const L0=new TH.Vector3(-.08,1.04,-1.0);
 const tz=c.emZoom;const rot=c.rotulo?place(mk('div','abs '+(g2?'g2-rot':''),{left:'90px',top:'70px',fontFamily:'"JetBrains Mono",monospace',fontWeight:700,fontSize:'24px',letterSpacing:'.12em',color:ACC,textTransform:'uppercase',zIndex:3}),90,70):null;if(rot){rot.textContent=c.rotulo;el.appendChild(rot)}
 return {el,upd(lt){desenha(lt);const d=Math.max(1,c._dur||8);const k1=EZ.suave(P(lt,0,tz!=null?Math.max(1,tz):d));const pos=p0.clone().lerp(p1,k1),look=L0.clone();
  if(tz!=null){const k2=EZ.aula(P(lt,tz,1.3));pos.lerp(pz,k2);look.lerp(tgt,k2)}
  const sw=tz!=null&&lt>tz+1.3?.25:1;pos.x+=Math.sin(lt*.7)*.025*sw;pos.y+=Math.sin(lt*.53+1)*.015*sw;look.x+=Math.sin(lt*.41)*.02*sw;
  cam.position.copy(pos);cam.lookAt(look);tronco.scale.y=1+Math.sin(lt*1.6)*.012;cab.rotation.y=Math.sin(lt*.5)*.12;cab2.rotation.y=cab.rotation.y;
  rd.render(sc,cam);el.style.opacity=1;if(rot)anim(rot,lt,.4,'sobe',.5)}}};

/* ---------- L29 Views → dinheiro: vídeo tocando com as visualizações subindo e, ao lado, os ganhos subindo ----------
 c.video, c.titulo, c.de/c.ate (views), c.rpm (US$ por mil views), c.fxEm=[t…] (rajadas de dinheiro), c.carimbo={t,txt} */
T.viewsgrana=c=>{c.escala??=1;c.amp??=.45;const el=mk('div','cena');const d=Math.max(2,c._dur||8);
 const vc=place(mk('div','abs g2-ui',{borderRadius:'26px',background:'linear-gradient(180deg,#232427,#17181a)',boxShadow:'0 34px 80px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.12),0 0 0 1.5px rgba(255,255,255,.07)',overflow:'hidden'}),150,170,900,740);el.appendChild(vc);
 vc.innerHTML=`<div style="position:absolute;left:24px;top:24px;right:24px;height:480px;border-radius:16px;overflow:hidden;background:#000">${capa(c.video?{video:c.video,dur:' '}:{img:c.img,dur:' '},50)}<div style="position:absolute;left:18px;right:18px;bottom:16px;height:7px;border-radius:4px;background:rgba(255,255,255,.3)"><div class="pr" style="height:100%;width:0;border-radius:4px;background:#ff1f1f"></div></div></div>
  <div style="position:absolute;left:30px;top:530px;right:30px;font-size:34px;font-weight:700;color:#f2f2f2;line-height:1.2">${c.titulo||'Seu vídeo viralizou'}</div>
  <div style="position:absolute;left:30px;top:640px;display:flex;align-items:center;gap:16px;font-size:52px;font-weight:800;color:${ACC};font-variant-numeric:tabular-nums">${OLHO.replace('40px','54px').replace('40px','54px')}<span class="vw"></span><span style="font-size:28px;color:#8a8f91;font-weight:600">visualizações</span></div>`;
 const seta=place(mk('div','abs',{fontSize:'90px',color:ACC,fontWeight:900}),1080,420);seta.textContent='→';el.appendChild(seta);
 const mc=place(mk('div','abs g2-ui',{borderRadius:'26px',background:'linear-gradient(180deg,#232427,#17181a)',boxShadow:'0 34px 80px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.12),0 0 0 1.5px rgba(255,255,255,.07)',overflow:'hidden'}),1190,250,580,560);el.appendChild(mc);
 mc.innerHTML=`<div style="position:absolute;left:36px;top:34px;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:22px;letter-spacing:.12em;color:${ACC}">GANHOS DO VÍDEO</div>
  <div class="gn" style="position:absolute;left:36px;top:90px;font-size:84px;font-weight:800;color:#f2f2f2;letter-spacing:-2px;font-variant-numeric:tabular-nums"></div>
  <svg viewBox="0 0 500 220" style="position:absolute;left:36px;top:230px;width:508px;height:230px;overflow:visible"><path class="ln" d="" fill="none" stroke="${ACC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path class="ar" d="" fill="${ACC}" opacity=".12"/></svg>
  <div style="position:absolute;left:36px;bottom:30px;font-size:24px;color:#8a8f91">só com visualizações (AdSense)</div>`;
 let cb=null;if(c.carimbo){cb=place(mk('div','abs g2-ui',{border:'8px solid #e5484d',color:'#e5484d',borderRadius:'18px',padding:'10px 34px',fontSize:'64px',fontWeight:900,textTransform:'uppercase',letterSpacing:'2px',zIndex:20,background:'rgba(20,8,8,.7)',whiteSpace:'nowrap'}),0,0);cb.textContent=c.carimbo.txt||'erro';el.appendChild(cb)}
 const de=c.de??0,ate=c.ate??1000000,rpm=c.rpm??1.2;const pts=Array.from({length:40},(_,i)=>i/39);
 c.fx=(c.fx||[]).concat((c.fxEm||[1.2,3.4,5.6]).map(t=>({tipo:'dinheiro',t,x:1480,y:430,n:7})));
 return {el,upd(lt){anim(vc,lt,0,'esquerda',.6);anim(mc,lt,.35,'direita',.6);anim(seta,lt,.6,'pop',.4);
  const k=EZ.suave(P(lt,.3,d-.3)),v=lerp(de,ate,k);vc.querySelector('.vw').textContent=Math.round(v).toLocaleString('pt-BR');vc.querySelector('.pr').style.width=(15+70*k)+'%';
  mc.querySelector('.gn').textContent='US$ '+(v/1000*rpm).toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2});
  const n=Math.max(2,Math.round(k*39));const P_=pts.slice(0,n).map((x,i)=>[x*500,200-200*Math.pow(x,1.6)*(.9+.1*Math.sin(i*1.7))]);const dd='M'+P_.map(p=>p.map(q=>q.toFixed(1)).join(' ')).join(' L');
  mc.querySelector('.ln').setAttribute('d',dd);mc.querySelector('.ar').setAttribute('d',dd+` L${P_[P_.length-1][0].toFixed(1)} 220 L0 220 Z`);
  if(cb){const t=c.carimbo.t;cb.style.display=lt>t?'block':'none';if(lt>t){cb.style.left=(W/2-cb.offsetWidth/2)+'px';cb.style.top='450px';const q=EZ.mola(P(lt,t,.45));cb.style.transform=`rotate(-8deg) scale(${lerp(2.2,1,q)})`;cb.style.opacity=cl((lt-t)*6)}}}}};

/* ---------- L30 Gravação de tela do usuário (sincronizada com a narração) ----------
 c.grav = pasta dos quadros (NNNNN.jpg, a partir de 00001), c.fps (30), c.n (total), c.ofs (s somados ao tempo da aula)
 c.rw/c.rh = tamanho da gravação (1920×1080), c.url = barra de endereço
 c.foco=[{t,x,y,s,d}] em coordenadas da GRAVAÇÃO (câmera entra no ponto), c.marcas=[{t,ate,x,y,w,h,rotulo,lado:'cima'|'baixo'|'dir'}] caixas amarelo-laranja desenhadas
 c.etiqueta = selo no topo */
T.gravacao=c=>{c.deriva=0;c.respira=c.respira??.35;const el=mk('div','cena');const rw=c.rw||1920,rh=c.rh||1080,fps=c.fps||30,N=c.n||1e9,k0=WW/rw;
 const cam=mk('div','abs',{left:0,top:0,width:W+'px',height:H+'px',transformOrigin:'0 0'});el.appendChild(cam);
 const win=A.janelaApp(cam,c.url||'youtube.com','#0f0f0f');win._flut=false;
 const im=place(mk('img','abs',{objectFit:'cover'}),0,52,WW,Math.round(rh*k0));im._flut=false;win.appendChild(im);
 const sx=x=>A.WX+x*k0,sy=y=>A.WY+52+y*k0; // gravação → palco
 const K=[{t:0,x:W/2,y:H/2,s:1},...(c.foco||[]).map(f=>({t:f.t,x:sx(f.x),y:sy(f.y),s:f.s,d:f.d}))].sort((a,b)=>a.t-b.t);
 const camEm=lt=>{let x=K[0].x,y=K[0].y,s=K[0].s;for(let i=1;i<K.length;i++){const b=K[i];if(lt<b.t)break;const q=EZ.aula(P(lt,b.t,b.d||.9));x=lerp(x,b.x,q);y=lerp(y,b.y,q);s=lerp(s,b.s,q)}return {x,y,s}};
 const lay=mk('div','abs',{left:0,top:0,width:W+'px',height:H+'px',zIndex:40,pointerEvents:'none'});el.appendChild(lay);
 const ms=(c.marcas||[]).map(m=>{const b=mk('div','abs',{border:`5px solid ${ACC}`,borderRadius:'14px',boxShadow:`0 0 0 9999px rgba(0,0,0,${m.escurece??.42}),0 0 30px ${ACC}88`});b._flut=false;lay.appendChild(b);
  let r=null;if(m.rotulo){r=mk('div','abs',{background:ACC,color:'#0d0f0c',fontWeight:800,fontSize:'34px',padding:'10px 24px',borderRadius:'40px',whiteSpace:'nowrap',boxShadow:'0 14px 40px rgba(0,0,0,.5)'});r.innerHTML=m.rotulo;r._flut=false;lay.appendChild(r)}return {m,b,r}});
 let eti=null;if(c.etiqueta){eti=place(mk('div','abs',{background:'rgba(13,15,12,.92)',border:`2px solid ${ACC}`,color:ACC,fontFamily:'"JetBrains Mono",monospace',fontSize:'24px',letterSpacing:'3px',padding:'10px 24px',borderRadius:'30px',zIndex:45}),0,24);eti.textContent=c.etiqueta;eti._flut=false;el.appendChild(eti)}
 return {el,upd(lt){const f=Math.min(N,Math.max(1,Math.round((c.t+lt+(c.ofs||0))*fps)+1));const sr=src(c.grav+'/'+String(f).padStart(5,'0')+'.jpg');if(im._s!==sr){im._s=sr;im.src=sr}
  anim(win,lt,0,'zoom',.6);const v=camEm(lt);cam.style.transform=`translate(${W/2-v.s*v.x}px,${H/2-v.s*v.y}px) scale(${v.s})`;
  const ps=(x,y)=>[W/2+v.s*(sx(x)-v.x),H/2+v.s*(sy(y)-v.y)];
  for(const o of ms){const m=o.m,on=lt>=m.t&&lt<(m.ate??1e9);o.b.style.display=on?'block':'none';if(o.r)o.r.style.display=on?'block':'none';if(!on)continue;
   const [x1,y1]=ps(m.x,m.y),[x2,y2]=ps(m.x+m.w,m.y+m.h),pad=10,q=EZ.mola(P(lt,m.t,.45)),out=m.ate!=null?P(lt,m.ate-.25,.25):0;
   o.b.style.left=(x1-pad)+'px';o.b.style.top=(y1-pad)+'px';o.b.style.width=(x2-x1+2*pad)+'px';o.b.style.height=(y2-y1+2*pad)+'px';o.b.style.transform=`scale(${lerp(1.25,1,q)})`;o.b.style.opacity=cl((lt-m.t)*5)*(1-out);
   if(o.r){const rw_=o.r.offsetWidth,rh_=o.r.offsetHeight,lado=m.lado||'cima';let rx=(x1+x2)/2-rw_/2,ry=lado==='baixo'?y2+pad+22:y1-pad-rh_-22;if(lado==='dir'){rx=x2+pad+26;ry=(y1+y2)/2-rh_/2}
    rx=Math.max(30,Math.min(W-rw_-30,rx));ry=Math.max(30,Math.min(H-rh_-30,ry));o.r.style.left=rx+'px';o.r.style.top=ry+'px';const qr=EZ.mola(P(lt,m.t+.15,.45));o.r.style.transform=`translateY(${(1-qr)*30}px) scale(${lerp(.6,1,qr)})`;o.r.style.opacity=cl((lt-m.t-.15)*6)*(1-out)}}
  if(eti){eti.style.left=(W/2-eti.offsetWidth/2)+'px';anim(eti,lt,.3,'sobe')}}}};

/* ---------- L31 vozia: app de voz com IA (estilo ElevenLabs): texto vira fala, biblioteca de vozes ou clonagem ---------- */
const AVC=['linear-gradient(135deg,#f97316,#facc15)','linear-gradient(135deg,#22c55e,#14b8a6)','linear-gradient(135deg,#6366f1,#ec4899)','linear-gradient(135deg,#0ea5e9,#22d3ee)','linear-gradient(135deg,#a855f7,#f43f5e)','linear-gradient(135deg,#84cc16,#22c55e)'];
const ONDA=(n,h,cor,sd)=>{const r=sd0(sd||5);return Array.from({length:n},(_,i)=>{const a=6+Math.abs(Math.sin(i*.55)*Math.sin(i*.17+1))*h*.8+r()*h*.2;return `<i style="display:inline-block;width:5px;margin-right:4px;height:${a}px;background:${cor};border-radius:3px;vertical-align:middle"></i>`}).join('')};
T.vozia=c=>{const S=tela(c,c.url||'elevenlabs.io/app/speech-synthesis','#ffffff');const {el,win}=S;win.style.color='#111';const modo=c.modo||'tts';
 const side=place(mk('div','abs',{background:'#fafafa',borderRight:'1px solid #e5e5e5',padding:'26px 22px',boxSizing:'border-box'}),0,52,290,WH-52);
 const menu=[['Início','M3 11l9-7 9 7v9H3z'],['Vozes','M12 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM4 21c0-4 4-6 8-6s8 2 8 6'],['Texto para fala','M4 6h16M4 12h10M4 18h13'],['Clonar voz','M12 3v12M8 9h8M6 21h12'],['Efeitos sonoros','M4 12h3l4-6v12l-4-6M16 8c2 2 2 6 0 8']];
 const ativo={tts:2,vozes:1,clonar:3}[modo];
 side.innerHTML=`<div style="font-weight:800;font-size:30px;letter-spacing:-1px;margin-bottom:34px"><span style="letter-spacing:-3px">II</span>ElevenLabs</div>`+menu.map(([t,p],i)=>`<div style="display:flex;align-items:center;gap:14px;font-size:22px;padding:12px 14px;border-radius:10px;margin-bottom:6px;${i===ativo?'background:#ececec;font-weight:700':'color:#444'}"><svg viewBox="0 0 24 24" style="width:24px;height:24px"><path d="${p}" stroke="#333" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>${t}</div>`).join('');win.appendChild(side);
 const cr=c.creditos||{};const crd=place(mk('div','abs',{border:'1.5px solid #e5e5e5',borderRadius:'30px',padding:'10px 24px',fontSize:'23px',fontWeight:700,background:'#fff',fontVariantNumeric:'tabular-nums',boxShadow:'0 6px 20px rgba(0,0,0,.06)'}),WW-370,72,330);crd.innerHTML='<span style="color:#888;font-weight:500">Créditos </span><span class="n"></span>';win.appendChild(crd);
 const tit=place(mk('div','abs',{fontSize:'40px',fontWeight:800,letterSpacing:'-1px'}),340,80);tit.textContent=c.titulo||({tts:'Texto para fala',vozes:'Biblioteca de vozes',clonar:'Clonar voz'}[modo]);win.appendChild(tit);
 const K=[],its=[];let tick=()=>{};
 if(modo==='tts'){const txt=c.texto||'';const iniT=c.emTexto??.5,cps=c.cps||38,tG=c.emGerar??(iniT+txt.length/cps+.6);
  const area=place(mk('div','abs',{border:'1.5px solid #e5e5e5',borderRadius:'18px',padding:'28px 32px',fontSize:'30px',lineHeight:1.45,color:'#111',boxSizing:'border-box'}),340,160,880,520);area.innerHTML='<div class="q"></div><div class="cc" style="position:absolute;right:24px;bottom:18px;font-size:19px;color:#999"></div>';win.appendChild(area);
  const vz=c.vozes||['Rafael · Narrador','Bia · Calma','Léo · Documentário','Duda · Animada'];const iv=c.voz??0,tV=c.emVoz??Math.max(.3,iniT-.1);
  const pv=place(mk('div','abs',{border:'1.5px solid #e5e5e5',borderRadius:'18px',padding:'20px',boxSizing:'border-box'}),1250,160,WW-1290,520);pv.innerHTML='<div style="font-size:21px;font-weight:700;color:#666;margin-bottom:14px">Voz</div>';win.appendChild(pv);
  const rows=vz.map((n,i)=>{const d=mk('div',null,{display:'flex',alignItems:'center',gap:'14px',padding:'12px',borderRadius:'12px',fontSize:'21px',marginBottom:'6px'});d.innerHTML=`<span style="width:44px;height:44px;border-radius:50%;background:${AVC[i%AVC.length]};flex:none"></span><span>${n}</span>`;pv.appendChild(d);return d});
  K.push({t:tV,x:X(1250+150),y:Y(160+70+iv*68+28),clique:true});
  const bt=place(mk('div','abs',{background:'#111',color:'#fff',borderRadius:'30px',padding:'16px 40px',fontSize:'24px',fontWeight:700}),1220-250,700);bt.textContent='Gerar fala';win.appendChild(bt);
  K.push({t:tG,x:X(1220-130),y:Y(728),clique:true});
  const pl=place(mk('div','abs',{border:'1.5px solid #e5e5e5',borderRadius:'18px',background:'#fafafa',overflow:'hidden',whiteSpace:'nowrap',boxSizing:'border-box',padding:'0 24px 0 100px'}),340,790,WW-380,110);
  pl.innerHTML=`<span style="position:absolute;left:24px;top:27px;width:56px;height:56px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:26px;height:26px"><path d="M8 5l11 7-11 7z" fill="#fff"/></svg></span><div class="w" style="position:absolute;left:100px;top:0;height:110px;line-height:110px;overflow:hidden;width:0">${ONDA(150,64,'#111',3)}</div><div class="h" style="position:absolute;top:14px;width:3px;height:82px;background:#ef4444"></div><span style="position:absolute;right:24px;top:8px;font-size:17px;color:#888">narracao.mp3</span>`;win.appendChild(pl);
  tick=lt=>{const [s,ok]=typed(txt,lt,iniT,cps);area.querySelector('.q').innerHTML=s+(lt<tG?`<span style="display:inline-block;width:2px;height:32px;background:#111;vertical-align:-6px;opacity:${Math.floor(lt*2.4)%2?0:1}"></span>`:'');area.querySelector('.cc').textContent=s.length+' / 5.000';
   rows.forEach((d,i)=>{d.style.background=(i===iv&&lt>=tV)?'#f0f0f0':'transparent';d.style.boxShadow=(i===iv&&lt>=tV)?'inset 0 0 0 2px #111':'none'});
   bt.style.transform=lt>tG&&lt<tG+.25?'scale(.94)':'';const ger=lt>=tG+.3;pl.style.display=ger?'block':'none';if(ger){anim(pl,lt,tG+.3,'sobe',.45);const w=EZ.sai(P(lt,tG+.45,1.1))*(WW-380-130);pl.querySelector('.w').style.width=w+'px';pl.querySelector('.h').style.left=(100+((lt-tG-1.6)>0?((lt-tG-1.6)*160)%(WW-520):w))+'px'}};
  c._crT=tG+.4}
 if(modo==='vozes'){const vz=c.vozes||[];const tI=c.em||vz.map((_,i)=>.4+i*.12);const tP=c.emPlay??1.2,ip=c.play??1;
  vz.forEach((v,i)=>{const col=i%3,row=Math.floor(i/3);const d=place(mk('div','abs',{border:'1.5px solid #e5e5e5',borderRadius:'18px',padding:'20px',boxSizing:'border-box',display:'flex',gap:'18px',alignItems:'center',background:'#fff'}),340+col*420,170+row*150,400,130);
   d.innerHTML=`<span style="width:70px;height:70px;border-radius:50%;background:${AVC[i%AVC.length]};flex:none;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" class="pl" style="width:30px;height:30px"><path d="M8 5l11 7-11 7z" fill="#fff"/></svg><span class="eq" style="display:none;gap:3px;align-items:flex-end;height:30px"></span></span><span><div style="font-size:23px;font-weight:700">${v.nome}</div><div style="font-size:18px;color:#777;margin-top:4px">${v.tipo||'Narração'}</div><div style="font-size:16px;color:#999;margin-top:4px">${v.lang||'Português'}</div></span>`;
   win.appendChild(d);its.push({d,t:tI[i],i})});
  K.push({t:tP,x:X(340+(ip%3)*420+55),y:Y(170+Math.floor(ip/3)*150+65),clique:true});
  tick=lt=>{its.forEach(({d,t,i})=>{anim(d,lt,t,'sobe',.4);const on=i===ip&&lt>=tP;d.style.boxShadow=on?'0 0 0 3px #111,0 16px 40px rgba(0,0,0,.12)':'none';const eq=d.querySelector('.eq');d.querySelector('.pl').style.display=on?'none':'block';eq.style.display=on?'flex':'none';if(on)eq.innerHTML=[0,1,2,3].map(k=>`<i style="width:5px;background:#fff;border-radius:2px;height:${8+Math.abs(Math.sin(lt*9+k*1.7))*22}px"></i>`).join('')})}}
 if(modo==='clonar'){const tR=c.emGravar??.6,dR=c.durGravar??3,tOk=c.emPronto??(tR+dR+.5);
  const cx=340+(WW-380)/2;const mic=place(mk('div','abs',{width:'220px',height:'220px',borderRadius:'50%',background:'#111',display:'flex',alignItems:'center',justifyContent:'center'}),cx-110,200);mic.innerHTML='<svg viewBox="0 0 24 24" style="width:100px;height:100px"><rect x="9" y="3" width="6" height="11" rx="3" fill="#fff"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>';win.appendChild(mic);
  const halo=place(mk('div','abs',{width:'220px',height:'220px',borderRadius:'50%',border:'6px solid #ef4444'}),cx-110,200);win.appendChild(halo);
  const tm=place(mk('div','abs',{fontSize:'64px',fontWeight:800,textAlign:'center',fontVariantNumeric:'tabular-nums'}),cx-200,450,400);win.appendChild(tm);
  const sub=place(mk('div','abs',{fontSize:'24px',color:'#777',textAlign:'center'}),cx-400,540,800);sub.textContent=c.dica||'Grave cerca de 1 minuto da sua voz';win.appendChild(sub);
  const wv=place(mk('div','abs',{height:'120px',lineHeight:'120px',overflow:'hidden',whiteSpace:'nowrap',textAlign:'center'}),340,600,WW-380);wv.innerHTML=ONDA(170,100,'#ef4444',9);win.appendChild(wv);
  const ok=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'20px',border:'2px solid #16a34a',background:'#f0fdf4',borderRadius:'20px',padding:'20px 34px',fontSize:'30px',fontWeight:800,color:'#14532d',boxShadow:'0 20px 50px rgba(0,0,0,.12)'}),cx-300,760,600);
  ok.innerHTML=`<span style="width:64px;height:64px;border-radius:50%;background:${AVC[2]};flex:none"></span><span>${c.nomeVoz||'Sua voz'}<div style="font-size:20px;color:#15803d;font-weight:600">✓ voz clonada, pronta para narrar</div></span>`;win.appendChild(ok);
  tick=lt=>{const gr=lt>=tR&&lt<tR+dR;const k=cl((lt-tR)/dR);const s=Math.round(k*60);tm.textContent=`0:${String(s).padStart(2,'0')}`.replace('0:60','1:00');tm.style.color=gr?'#ef4444':'#111';
   halo.style.opacity=gr?(1-((lt*1.4)%1)):0;halo.style.transform=`scale(${1+((lt*1.4)%1)*.5})`;mic.style.background=gr?'#ef4444':'#111';
   wv.style.clipPath=`inset(0 ${(1-k)*100}% 0 0)`;wv.style.opacity=lt>=tR?1:.15;[...wv.children].forEach((b,i)=>{if(i%3===0)b.style.transform=gr?`scaleY(${.5+Math.abs(Math.sin(lt*11+i))*.7})`:''});
   ok.style.display=lt>=tOk?'flex':'none';if(lt>=tOk)anim(ok,lt,tOk,'pop',.5)}}
 const tC=cr.em??(c._crT??99);
 const cf=focoCam(c.foco||(modo==='tts'?[{t:.3,x:X(780),y:Y(400),s:1.22},{t:(c.emGerar??3)+.2,x:X(980),y:Y(700),s:1.12}]:modo==='clonar'?[{t:.3,x:X(340+(WW-380)/2),y:Y(470),s:1.12}]:[{t:.3,x:X(950),y:Y(360),s:1.08}]));
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);anim(tit,lt,.15,'sobe',.4);
  const de=cr.de??10000,ate=cr.ate??de;const v=Math.round(lerp(de,ate,EZ.sai(P(lt,tC,cr.dur||1))));crd.querySelector('.n').textContent=v.toLocaleString('pt-BR');crd.style.boxShadow=lt>tC&&lt<tC+(cr.dur||1)?'0 0 0 3px #ef4444':'0 6px 20px rgba(0,0,0,.06)';
  tick(lt)}}};

/* ---------- L32 geminiapp: app de imagem com IA (estilo Gemini): pedido digitado e a capa aparecendo ---------- */
const ESTRELA=(id)=>`<svg viewBox="0 0 24 24" style="width:100%;height:100%"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4b400"/><stop offset=".35" stop-color="#ea4335"/><stop offset=".6" stop-color="#4285f4"/><stop offset="1" stop-color="#34a853"/></linearGradient></defs><path d="M12 0C12 6.6 17.4 12 24 12C17.4 12 12 17.4 12 24C12 17.4 6.6 12 0 12C6.6 12 12 6.6 12 0Z" fill="url(#${id})"/></svg>`;
let GID=0;
T.geminiapp=c=>{const S=tela(c,c.url||'gemini.google.com/app','#131314');const {el,win}=S;win.style.color='#e3e3e3';const gid='gm'+(GID++);
 const side=place(mk('div','abs',{background:'#1e1f20'}),0,52,84,WH-52);side.innerHTML=['M4 6h16M4 12h16M4 18h16','M12 5v14M5 12h14'].map(p=>`<svg viewBox="0 0 24 24" style="display:block;width:30px;height:30px;margin:28px auto"><path d="${p}" stroke="#bbb" stroke-width="2" fill="none" stroke-linecap="round"/></svg>`).join('');win.appendChild(side);
 const nm=place(mk('div','abs',{fontSize:'28px',fontWeight:500,color:'#e3e3e3'}),120,76);nm.innerHTML='Gemini <span style="font-size:20px;color:#999">⌄</span>';win.appendChild(nm);
 const ped=c.pedido||'';const iniP=c.emPedido??.4,cps=c.cps||40,tE=c.emEnvio??(iniP+ped.length/cps+.3);const tI=c.emImagem??(tE+1.4);
 const ola=place(mk('div','abs',{fontSize:'64px',fontWeight:600,background:'linear-gradient(90deg,#4285f4,#9b72cb 45%,#d96570)',WebkitBackgroundClip:'text',color:'transparent',textAlign:'center'}),0,250,WW);ola.textContent=c.ola||'Olá, criador';win.appendChild(ola);
 const cx=280,cw=WW-560;const inp=place(mk('div','abs',{background:'#1e1f20',borderRadius:'32px',padding:'24px 34px 70px',fontSize:'27px',lineHeight:1.35,color:'#e3e3e3',boxSizing:'border-box'}),cx,400,cw,170);
 inp.innerHTML='<div class="q"></div><div style="position:absolute;left:30px;bottom:18px;font-size:22px;color:#aaa;display:flex;gap:22px"><span>＋</span><span style="border:1.5px solid #444;border-radius:20px;padding:2px 16px">🖼 Imagem</span></div><div style="position:absolute;right:20px;bottom:14px;width:48px;height:48px;border-radius:50%;background:#2a2b2c;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:26px;height:26px"><path d="M5 12h14M13 6l6 6-6 6" stroke="#e3e3e3" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></div>';win.appendChild(inp);
 const bol=place(mk('div','abs',{background:'#2a2b2c',borderRadius:'26px 6px 26px 26px',padding:'18px 28px',fontSize:'25px',lineHeight:1.35,maxWidth:'860px'}),0,110);bol.textContent=ped;bol.style.left='auto';bol.style.right='200px';win.appendChild(bol);
 const est=place(mk('div','abs',{width:'50px',height:'50px'}),200,250);est.innerHTML=ESTRELA(gid);win.appendChild(est);
 const msg=place(mk('div','abs',{fontSize:'25px',color:'#c4c7c5'}),270,258);msg.textContent=c.resposta||'Aqui está a sua capa:';win.appendChild(msg);
 const imgs=c.imgs||[];const iw=imgs.length>1?600:880,ih=Math.round(iw*9/16),gap=36;const x0=270;
 const cards=imgs.map((s,i)=>{const d=place(mk('div','abs',{borderRadius:'20px',overflow:'hidden',background:'#1e1f20'}),x0+i*(iw+gap),320,iw,ih);d.innerHTML=`<img src="${src(s)}" style="width:100%;height:100%;object-fit:cover"><div class="sh" style="position:absolute;inset:0;background:linear-gradient(110deg,#1e1f20 30%,#3a3b3d 50%,#1e1f20 70%);background-size:300% 100%"></div>`;win.appendChild(d);return d});
 const tag=place(mk('div','abs',{fontSize:'20px',color:'#c4c7c5',display:'flex',gap:'26px'}),x0,320+ih+24);tag.innerHTML='<span>👍</span><span>👎</span><span>⤓ Baixar</span><span>↻ Gerar de novo</span>';win.appendChild(tag);
 const K=c.cursor?[{t:tE-.8,x:X(cx+cw-200),y:Y(560)},{t:tE,x:X(cx+cw-44),y:Y(532),clique:true}]:[];
 const cf=focoCam(c.foco||[{t:Math.max(0,iniP-.2),x:X(WW/2),y:Y(470),s:1.3},{t:tE+.1,x:X(WW/2),y:Y(470),s:1.02},{t:tI+.2,x:X(x0+(imgs.length*(iw+gap)-gap)/2),y:Y(320+ih/2),s:imgs.length>1?1.12:1.18}]);
 return {el,upd(lt){S.base(lt,K);S.cam.style.transform=cf(lt);const env=lt>=tE;const [s]=typed(ped,lt,iniP,cps);
  ola.style.display=env?'none':'block';anim(ola,lt,.1,'sobe',.5);inp.style.display=env?'none':'block';inp.querySelector('.q').innerHTML=s+`<span style="display:inline-block;width:2px;height:28px;background:#fff;vertical-align:-5px;opacity:${Math.floor(lt*2.4)%2?0:1}"></span>`;
  bol.style.display=env?'block':'none';if(env)anim(bol,lt,tE,'sobe',.4);est.style.display=lt>tE+.3?'block':'none';est.style.transform=lt<tI?`rotate(${lt*240}deg) scale(${.85+Math.sin(lt*8)*.15})`:'';msg.style.display=lt>tI-.3?'block':'none';
  cards.forEach((d,i)=>{const t=tE+.6+i*.15;d.style.display=lt>=t?'block':'none';if(lt<t)return;anim(d,lt,t,'pop',.45);const sh=d.querySelector('.sh');const k=P(lt,tI+i*.25,.8);sh.style.backgroundPosition=`${100-(lt*120)%100}% 0`;sh.style.opacity=1-k;d.querySelector('img').style.filter=`blur(${(1-k)*18}px)`});
  tag.style.display=lt>tI+.9?'flex':'none';if(lt>tI+.9)anim(tag,lt,tI+.9,'sobe',.4)}}};
['vozia','geminiapp'].forEach(t=>TELAS.add(t));

/* ---------- L33 yttransc: vídeo tocando no YouTube e a aba "Transcrição" abrindo ao lado, com o texto aparecendo linha a linha ----------
 c.video (trecho do usuário) ou c.img, c.titulo, c.canal, c.linhas=[texto], c.emAbrir (clique no botão), c.emLinhas=[t] (opcional), c.emCopiar (seleciona e copia) */
T.yttransc=c=>{const S=tela(c,'youtube.com/watch?v=…');const {el,win}=S;win.classList.add('c2-yt');ytTopo(win);
 const pl=place(mk('div','abs',{borderRadius:'18px',overflow:'hidden',background:'#000'}),40,150,1000,563);pl.innerHTML=capa(c.video?{video:c.video,dur:' '}:{img:c.img,dur:' '},60)+`<div style="position:absolute;left:24px;right:24px;bottom:22px;height:6px;background:rgba(255,255,255,.3);border-radius:3px"><div class="pr" style="height:100%;width:30%;background:#ff1f1f;border-radius:3px"></div></div>`;win.appendChild(pl);
 const inf=place(mk('div','abs'),40,730,1000);inf.innerHTML=`<div style="font-size:31px;font-weight:700;line-height:1.2">${c.titulo||'Título do vídeo'}</div><div style="display:flex;align-items:center;gap:14px;margin-top:16px;font-size:22px"><span style="width:50px;height:50px;border-radius:50%;background:${c.cor||'#e11d48'}"></span><b>${c.canal||'Canal'}</b><span class="bt" style="margin-left:auto;display:inline-flex;align-items:center;gap:10px;background:#272727;padding:12px 24px;border-radius:24px;font-weight:600">📄 Mostrar transcrição</span></div>`;win.appendChild(inf);
 const pn=place(mk('div','abs',{background:'#1f1f1f',borderRadius:'16px',overflow:'hidden',border:'1px solid #333'}),1065,150,520,760);
 pn.innerHTML=`<div style="display:flex;align-items:center;padding:20px 24px;border-bottom:1px solid #333;font-size:27px;font-weight:700">Transcrição<span style="margin-left:auto;color:#aaa;font-size:30px">✕</span></div><div class="ls" style="position:absolute;left:0;right:0;top:76px;bottom:0;overflow:hidden"><div class="in" style="position:absolute;left:0;right:0;top:0"></div></div>`;win.appendChild(pn);
 const ln=c.linhas||[];const tA=c.emAbrir??.9;const tL=c.emLinhas||ln.map((_,i)=>tA+.5+i*.38);const inn=pn.querySelector('.in');
 const rows=ln.map((s,i)=>{const d=mk('div',null,{display:'flex',gap:'18px',padding:'12px 24px',fontSize:'23px',lineHeight:1.35,borderRadius:'10px',margin:'2px 8px'});const sg=8+i*6;d.innerHTML=`<span style="flex:none;background:#3a3a3a;color:#ddd;border-radius:8px;padding:2px 10px;font-size:19px;height:28px;font-variant-numeric:tabular-nums">${Math.floor(sg/60)}:${String(sg%60).padStart(2,'0')}</span><span class="tx">${s}</span>`;inn.appendChild(d);return d});
 const bt=inf.querySelector('.bt');const K=[{t:Math.max(.1,tA-.9),x:X(700),y:Y(500)},{t:tA,x:X(870),y:Y(800),clique:true}];
 const tC=c.emCopiar;if(tC!=null)K.push({t:tC,x:X(1110),y:Y(260),d:.5},{t:tC+.8,x:X(1500),y:Y(800),d:.8});
 return {el,upd(lt){S.base(lt,K);anim(pl,lt,.05,'zoom',.5);anim(inf,lt,.2,'sobe');
  const ab=lt>=tA;pn.style.display=ab?'block':'none';if(ab)anim(pn,lt,tA,'direita',.5);bt.style.background=ab?'#f1f1f1':'#272727';bt.style.color=ab?'#0f0f0f':'#f1f1f1';
  pl.querySelector('.pr').style.width=(30+lt*.6)+'%';let cur=-1;
  rows.forEach((d,i)=>{const on=lt>=tL[i];d.style.display=on?'flex':'none';if(on){anim(d,lt,tL[i],'sobe',.35);cur=i}});
  rows.forEach((d,i)=>{const sel=tC!=null&&lt>tC&&i<=Math.floor(EZ.suave(P(lt,tC,.8))*(rows.length-1));d.style.background=sel?'rgba(62,166,255,.35)':(i===cur?'#333':'transparent')});
  const h=rows.reduce((a,d)=>a+(d.style.display==='none'?0:d.offsetHeight+4),0);inn.style.transform=`translateY(${-Math.max(0,h-660)}px)`;
  const cam=c.foco||[{t:.2,x:X(810),y:Y(530),s:1.04},{t:tA+.2,x:X(812),y:Y(530),s:1.06}];S.cam.style.transform=focoCam(cam)(lt)}}};

/* ---------- L34 arrastar: arquivo sendo arrastado da pasta para o Claude (ou para o editor) ----------
 c.arquivos=[{nome,img?,video?}], c.em=[t de cada arrasto], c.destino ('claude'|'editor'), c.pedido (texto no campo do Claude), c.pasta (nome da pasta) */
T.arrastar=c=>{const el=mk('div','cena');const cam=mk('div','abs',{left:0,top:0,width:W+'px',height:H+'px',transformOrigin:'0 0'});el.appendChild(cam);
 const jan=(x,y,w,h,tit,bg)=>{const j=place(mk('div','abs',{background:bg,borderRadius:'20px',overflow:'hidden',boxShadow:'0 40px 100px rgba(0,0,0,.6),0 0 0 1.5px rgba(255,255,255,.12)'}),x,y,w,h);j.innerHTML=`<div style="height:48px;background:#202124;display:flex;align-items:center;gap:10px;padding:0 20px;font-size:19px;color:#ccc"><i style="width:14px;height:14px;border-radius:50%;background:#ff5f57"></i><i style="width:14px;height:14px;border-radius:50%;background:#febc2e"></i><i style="width:14px;height:14px;border-radius:50%;background:#28c840"></i><span style="margin-left:18px">${tit}</span></div>`;cam.appendChild(j);return j};
 const A=jan(90,170,700,740,'📁 '+(c.pasta||'Downloads'),'#1c1c1e');const dst=c.destino||'claude';
 const B=jan(860,140,970,800,dst==='claude'?'claude.ai':'Editor de vídeo — projeto','#262624');
 const arq=c.arquivos||[];const em=c.em||arq.map((_,i)=>.9+i*1.1);
 const ico=o=>o.img||o.video?capa(o.video?{video:o.video,dur:' '}:{img:o.img,dur:' '},14):`<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#333;font-size:44px">${/\.(mp3|wav)$/.test(o.nome)?'🎵':/\.png$/.test(o.nome)?'🖼️':'📄'}</div>`;
 const fs=arq.map((o,i)=>{const d=place(mk('div','abs',{textAlign:'center',fontSize:'19px',color:'#ddd'}),30+(i%3)*220,80+Math.floor(i/3)*210,200,190);d.innerHTML=`<div style="position:relative;width:180px;height:110px;margin:0 auto;border-radius:10px;overflow:hidden;border:1.5px solid #444">${ico(o)}</div><div style="margin-top:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${o.nome}</div>`;A.appendChild(d);return d});
 let zona,chips=[];
 if(dst==='claude'){B.insertAdjacentHTML('beforeend',`<div style="position:absolute;left:0;right:0;top:110px;text-align:center;font-size:40px;color:#ececec;font-family:Georgia,serif"><span style="display:inline-block;width:46px;height:46px;vertical-align:-8px;margin-right:14px">${ic('claude')}</span>${c.titulo||'Vamos montar o seu vídeo'}</div>`);
  zona=place(mk('div','abs',{background:'#30302e',border:'2px solid #444',borderRadius:'26px'}),60,250,850,440);B.appendChild(zona);
  zona.innerHTML=`<div class="cp" style="position:absolute;left:26px;right:26px;top:22px;display:flex;flex-wrap:wrap;gap:14px"></div><div style="position:absolute;left:30px;bottom:74px;right:30px;font-size:26px;color:#bbb">${c.pedido||'Aqui estão os arquivos para montar o vídeo.'}</div><div style="position:absolute;left:30px;bottom:20px;font-size:30px;color:#999">+</div><div style="position:absolute;right:20px;bottom:16px;width:46px;height:46px;border-radius:12px;background:#d97757;display:flex;align-items:center;justify-content:center;color:#fff;font-size:28px">↑</div>`}
 else{zona=place(mk('div','abs',{background:'#1b1b1d',border:'2px dashed #555',borderRadius:'16px'}),40,90,890,640);B.appendChild(zona);zona.innerHTML=`<div style="padding:16px 20px;font-size:22px;color:#aaa;font-weight:600">Mídia do projeto</div><div class="cp" style="position:absolute;left:20px;right:20px;top:64px;display:flex;flex-wrap:wrap;gap:16px"></div>`}
 const cp=zona.querySelector('.cp');chips=arq.map(o=>{const d=mk('div',null,{display:'flex',alignItems:'center',gap:'12px',background:'#1f1e1d',border:'1.5px solid #555',borderRadius:'14px',padding:'8px 16px 8px 8px',fontSize:'20px',color:'#eee',position:'relative'});d.innerHTML=`<span style="position:relative;width:96px;height:54px;border-radius:8px;overflow:hidden;flex:none">${ico(o)}</span>${o.nome}<span style="position:absolute;right:-10px;top:-10px;width:30px;height:30px;border-radius:50%;background:#2ea043;color:#fff;font-size:18px;display:flex;align-items:center;justify-content:center">✓</span>`;cp.appendChild(d);return d});
 const fan=place(mk('div','abs',{borderRadius:'10px',overflow:'hidden',border:'2px solid #fff',boxShadow:'0 26px 50px rgba(0,0,0,.6)',zIndex:55,opacity:.92}),0,0,180,110);cam.appendChild(fan);
 const cu=mk('div','abs',{width:'46px',height:'46px',zIndex:60});cu.innerHTML=`<svg viewBox="0 0 24 24" style="width:100%;height:100%;filter:drop-shadow(0 3px 6px rgba(0,0,0,.55))"><path d="M4 2l16 11-7 1 4 8-3 1.5-4-8-5 5z" fill="#fff" stroke="#111" stroke-width="1.3" stroke-linejoin="round"/></svg>`;cam.appendChild(cu);
 const pos=i=>({x:90+30+(i%3)*220+100,y:170+80+Math.floor(i/3)*210+55}),alvo={x:860+60+425,y:140+250+220};const D=.75;
 return {el,upd(lt){anim(A,lt,0,'esquerda',.55);anim(B,lt,.12,'zoom',.6);fs.forEach((d,i)=>anim(d,lt,.25+i*.06,'pop',.4));
  let cx=alvo.x-200,cy=alvo.y+260,arr=-1,k=0;
  for(let i=0;i<arq.length;i++){const t=em[i],p=pos(i);if(lt<t-.5)break;const a=EZ.aula(P(lt,t-.5,.5));if(lt<t){const q=i?alvo:{x:alvo.x-200,y:alvo.y+260};cx=lerp(q.x,p.x,a);cy=lerp(q.y,p.y,a)}else if(lt<t+D){arr=i;k=EZ.aula(P(lt,t,D));cx=lerp(p.x,alvo.x,k);cy=lerp(p.y,alvo.y,k)-Math.sin(k*Math.PI)*90}else{cx=alvo.x;cy=alvo.y}}
  cu.style.display=lt>(em[0]||0)-.6?'block':'none';cu.style.left=cx+'px';cu.style.top=cy+'px';
  fan.style.display=arr>=0?'block':'none';if(arr>=0){fan.innerHTML=ico(arq[arr]);fan.style.left=(cx-70)+'px';fan.style.top=(cy-40)+'px';fan.style.transform=`rotate(${-6+k*6}deg) scale(${1+.12*Math.sin(k*Math.PI)})`}
  fs.forEach((d,i)=>{d.style.opacity=lt>=em[i]&&lt<em[i]+D?.35:1});
  const hov=arr>=0&&k>.6;zona.style.borderColor=hov?'#ffb21e':(dst==='claude'?'#444':'#555');zona.style.boxShadow=hov?'0 0 0 6px rgba(255,178,30,.35)':'none';
  chips.forEach((d,i)=>{const t=em[i]+D;d.style.display=lt>=t?'flex':'none';if(lt>=t)anim(d,lt,t,'pop',.4)});
  cam.style.transform=focoCam(c.foco||[{t:.2,x:W/2,y:H/2+20,s:1.04}])(lt)}}};

/* ---------- L35 estilos: grade de vídeos 16:9 tocando (ex.: 2D, 3D, dinâmico), cada um destacado quando é dito ----------
 c.itens=[{video|img,rotulo}], c.em=[t], c.selos=['ok'|'x'|null], c.emSelos=[t], c.titulo */
T.estilos=c=>{const el=mk('div','cena');const it=c.itens||[],n=it.length,vt=!!c.vertical;const cw=c.cw||(vt?360:(n>2?570:780)),ch=Math.round(vt?cw*16/9:cw*9/16),gap=vt?80:40,x0=(W-(n*cw+(n-1)*gap))/2,y=c.y??(vt?(H-ch)/2+40:(H-ch)/2+10);
 const tit=c.titulo?place(mk('div','titulo-cena abs',{left:0,right:0,textAlign:'center',fontSize:vt?'52px':'64px',fontWeight:800,color:'#fff'}),0,vt?y-100:y-170,W):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 const em=c.em||it.map((_,i)=>.2+i*.5);const sl=c.selos||[],es=c.emSelos||em.map(t=>t+.6);
 const cs=it.map((o,i)=>{const d=place(mk('div','abs',{borderRadius:'18px',overflow:'hidden',boxShadow:'0 30px 70px rgba(0,0,0,.6)',border:'3px solid rgba(255,255,255,.18)'}),x0+i*(cw+gap),y,cw,ch);d.innerHTML=capa(o.video?{video:o.video,dur:' ',t0:em[i]}:{img:o.img,dur:' '},40)+`<div style="position:absolute;left:18px;top:16px;background:rgba(0,0,0,.6);color:#fff;font-size:20px;font-weight:700;border-radius:10px;padding:4px 12px">▶ ${vt?'9:16':'16:9'}</div>`;el.appendChild(d);
  const l=place(mk('div','legenda abs',{textAlign:'center'}),x0+i*(cw+gap)-40,y+ch+(vt?16:30),cw+80);l.textContent=o.rotulo||'';el.appendChild(l);
  const s=sl[i]?place(mk('div',sl[i]==='ok'?'selo-ok':'selo-x',null,ic(sl[i]==='ok'?'ok':'x')),x0+i*(cw+gap)+cw-50,y-18):null;if(s)el.appendChild(s);return {d,l,s}});
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');let cur=-1;cs.forEach(({d,l,s},i)=>{anim(d,lt,em[i],'pop',.5);anim(l,lt,em[i]+.12,'sobe');if(lt>=em[i])cur=i;if(s)anim(s,lt,es[i],'pop',.45)});
  cs.forEach(({d},i)=>{const on=i===cur;d.style.borderColor=on?'#ffb21e':'rgba(255,255,255,.18)';d.style.boxShadow=on?'0 0 0 4px rgba(255,178,30,.35),0 30px 70px rgba(0,0,0,.6)':'0 30px 70px rgba(0,0,0,.6)'})}}};
/* ---------- L36 voltaanos: calendário de mesa com as folhas voltando ano a ano (ex.: 2026 → 2021) e a escrita aparecendo ----------
 c.de (ano inicial), c.ate (ano final; maior que de = folhas indo para a frente), c.ini, c.dur, c.texto, c.emTexto, c.destaque=[i,f] (letras em amarelo), c.sub */
T.voltaanos=c=>{const el=mk('div','cena',{perspective:'2200px'});const de=c.de??2026,ate=c.ate??2021,n=Math.abs(de-ate),dir=ate<de?-1:1;
 const cw=560,ch=600,x=(W-cw)/2,y=110;
 const folha=(ano,mes)=>`<div style="position:absolute;inset:0;border-radius:0 0 26px 26px;background:linear-gradient(180deg,#fffdf6,#f1ece0);box-shadow:inset 0 -10px 30px rgba(120,90,40,.12)"><div style="position:absolute;left:0;right:0;top:70px;text-align:center;font-size:40px;font-weight:700;letter-spacing:6px;color:#8a7a62">${mes}</div><div style="position:absolute;left:0;right:0;top:130px;text-align:center;font-size:230px;font-weight:900;letter-spacing:-10px;color:#1b1209;font-variant-numeric:tabular-nums">${ano}</div></div>`;
 const base=place(mk('div','abs',{borderRadius:'26px',boxShadow:'0 50px 110px rgba(0,0,0,.6)'}),x,y,cw,ch);el.appendChild(base);base._flut=false;
 const topo=place(mk('div','abs',{borderRadius:'26px 26px 0 0',background:'linear-gradient(180deg,#ffb21e,#f27a0c)',zIndex:3}),0,0,cw,96);
 topo.innerHTML=``+[0,1,2,3,4,5].map(i=>`<span style="position:absolute;top:-26px;left:${70+i*84}px;width:22px;height:56px;border-radius:11px;background:linear-gradient(90deg,#555,#e8e8e8 50%,#777);box-shadow:0 3px 5px rgba(0,0,0,.45)"></span>`).join('');base.appendChild(topo);
 const corpo=place(mk('div','abs',{overflow:'visible',transformStyle:'preserve-3d'}),0,96,cw,ch-96);base.appendChild(corpo);
 const sob=mk('div','abs',{left:0,top:0,width:'100%',height:'100%'});const vira=mk('div','abs',{left:0,top:0,width:'100%',height:'100%',transformOrigin:'50% 0',backfaceVisibility:'hidden',zIndex:2});corpo.appendChild(sob);corpo.appendChild(vira);
 const som=mk('div','abs',{left:0,top:0,width:'100%',height:'100%',background:'linear-gradient(180deg,rgba(0,0,0,.35),transparent 60%)',zIndex:1,pointerEvents:'none'});corpo.appendChild(som);
 const tx=place(mk('div','abs',{left:0,right:0,textAlign:'center',fontSize:'120px',fontWeight:900,letterSpacing:'-3px',color:'#fff'}),0,y+ch+50,W);el.appendChild(tx);const sp=letras(tx,c.texto||'há 5 anos atrás');tx._flut=false;
 const sb=c.sub?place(mk('div','abs legenda-s',{left:0,right:0,textAlign:'center'}),0,y+ch+200,W):null;if(sb){sb.textContent=c.sub;el.appendChild(sb)}
 const ini=c.ini??.35,dur=c.dur??1.9,tT=c.emTexto??.5;let ult='';
 return {el,upd(lt){anim(base,lt,0,'pop',.55);const u=EZ.aula(P(lt,ini,dur))*n;const i=Math.min(n-1,Math.floor(u)),f=u>=n?1:u-i;
  const aV=de+dir*i,aS=de+dir*(i+1),k=aV+'|'+aS;if(k!==ult){ult=k;vira.innerHTML=folha(aV,'JANEIRO');sob.innerHTML=folha(aS,'JANEIRO')}
  const ang=-f*180;vira.style.transform=`rotateX(${ang}deg)`;vira.style.display=f<.5?'block':'none';som.style.opacity=f<1?(1-Math.abs(f-.5)*2)*.8:0;
  const fim=lt>ini+dur;const g=fim?EZ.sai(P(lt,ini+dur,.5)):0;base.style.boxShadow=`0 50px 110px rgba(0,0,0,.6),0 0 0 ${8*g}px rgba(255,178,30,${.55*g}),0 0 ${90*g}px rgba(255,178,30,${.45*g})`;
  if(fim)base.style.transform+=` scale(${1+.04*Math.sin(Math.min(1,P(lt,ini+dur,.4))*Math.PI)})`;
  animLetras(sp,lt,tT,.035,.45);const dq=c.destaque||[3,10];sp.forEach((s,j)=>{s.style.color=j>=dq[0]&&j<dq[1]?'#ffb21e':'#fff'});if(sb)anim(sb,lt,tT+.6,'sobe')}}};

['yttransc'].forEach(t=>TELAS.add(t));

/* ---------- L37 ladoalado: comparação lado a lado (antes → agora, A vs B) ----------
 c.titulo, c.a / c.b = {rotulo, valor | de,ate,pre,suf,dec, icone|img, sub, cor:'verde'|'acc'|'cinza'}, c.em=[ta,tb], c.meio ('→' ou 'vs'), c.risca (risca o A quando o B entra) */
T.ladoalado=c=>{const el=mk('div','cena');const em=c.em||[.15,.8];const cw=660,ch=560,gap=200,x0=(W-2*cw-gap)/2,y=c.titulo?300:250;
 const CR={verde:'#22c55e',acc:ACC,cinza:'#9a8f80'};
 const tit=c.titulo?place(mk('div','abs',{textAlign:'center',fontSize:'60px',fontWeight:800,color:'#fff'}),0,140,W):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 const lados=[c.a||{},c.b||{}].map((o,i)=>{const cor=CR[o.cor||(i?'acc':'cinza')]||o.cor;const d=place(mk('div','abs',{borderRadius:'34px',background:'linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.02))',border:`3px solid ${i?cor:'rgba(255,255,255,.14)'}`,boxShadow:i?`0 0 60px ${cor}33,0 40px 90px rgba(0,0,0,.55)`:'0 40px 90px rgba(0,0,0,.5)'}),x0+i*(cw+gap),y,cw,ch);
  const topo=o.img?`<img src="${src(o.img)}" style="width:150px;height:150px;border-radius:32px;object-fit:cover">`:(o.icone?`<div style="width:150px;height:150px;display:flex;align-items:center;justify-content:center;color:${i?cor:'#cfc6b8'}">${ic(o.icone)}</div>`:'');
  d.innerHTML=`<div style="position:absolute;left:0;right:0;top:44px;display:flex;justify-content:center">${topo}</div><div class="rt" style="position:absolute;left:0;right:0;top:${topo?220:110}px;text-align:center;font-size:36px;font-weight:700;color:${i?'#fff':'#bdb3a5'}">${o.rotulo||''}</div><div class="vl" style="position:absolute;left:0;right:0;top:${topo?280:170}px;text-align:center;font-size:${o.tam||130}px;font-weight:900;letter-spacing:-4px;color:${cor};font-variant-numeric:tabular-nums;white-space:nowrap"></div><div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;font-size:30px;font-weight:600;color:#d8cfc2">${o.sub||''}</div><div class="rs" style="position:absolute;left:12%;top:${topo?370:260}px;height:10px;width:0;background:#e5484d;border-radius:6px;transform:rotate(-8deg);opacity:.85"></div>`;
  el.appendChild(d);return {d,o,vl:d.querySelector('.vl'),rs:d.querySelector('.rs')}});
 const mid=place(mk('div','abs',{textAlign:'center',fontSize:c.meio==='vs'?'84px':'120px',fontWeight:900,color:ACC}),x0+cw,y+ch/2-80,gap);mid.textContent=c.meio||'→';el.appendChild(mid);
 return {el,upd(lt){if(tit)anim(tit,lt,0,'sobe');lados.forEach(({d,o,vl,rs},i)=>{anim(d,lt,em[i],i?'pop':'sobe',.5);const k=EZ.sai(P(lt,em[i]+.15,o.dur||1.0));
   vl.textContent=o.ate!=null?(o.pre||'')+fmt(lerp(o.de||0,o.ate,k),o.dec||0)+(o.suf||''):(o.valor||'');
   if(i===0&&c.risca){rs.style.width=(76*EZ.sai(P(lt,em[1]+.2,.35)))+'%'}
   if(i===1&&lt>em[1]){const q=EZ.mola(P(lt,em[1]+.1,.6));vl.style.transform=`scale(${lerp(.6,1,q)})`}});
  anim(mid,lt,em[1]-.15,'pop',.4)}}};
/* ---------- L38 duracao: vídeo tocando e, embaixo, a duração dele aumentando ou diminuindo ----------
 c.video|c.img, c.titulo, c.tempos=[{em,seg,rotulo}] (a duração anima de um para o outro), c.rotulo (acima do número) */
T.duracao=c=>{const el=mk('div','cena');const vw=1000,vh=562,x=(W-vw)/2,y=70;const tp=c.tempos||[{em:0,seg:600}];
 const v=place(mk('div','abs',{borderRadius:'24px',overflow:'hidden',boxShadow:'0 40px 100px rgba(0,0,0,.6)',border:'3px solid rgba(255,255,255,.16)'}),x,y,vw,vh);
 v.innerHTML=capa(c.video?{video:c.video,dur:' ',t0:0}:{img:c.img,dur:' '},40)+`<div style="position:absolute;left:0;right:0;bottom:0;height:90px;background:linear-gradient(0deg,rgba(0,0,0,.75),transparent)"></div><div style="position:absolute;left:26px;right:26px;bottom:24px;height:9px;border-radius:5px;background:rgba(255,255,255,.3)"><div class="pg" style="height:100%;width:0;border-radius:5px;background:#ff2d2d"></div></div><div class="tc" style="position:absolute;right:26px;bottom:44px;color:#fff;font-size:26px;font-weight:700;font-variant-numeric:tabular-nums"></div>`;el.appendChild(v);
 const tit=c.titulo?place(mk('div','abs',{textAlign:'center',fontSize:'30px',fontWeight:700,color:'#e9e1d4'}),0,y+vh+22,W):null;if(tit){tit.textContent=c.titulo;el.appendChild(tit)}
 const box=place(mk('div','abs',{display:'flex',alignItems:'center',justifyContent:'center',gap:'34px'}),0,y+vh+80,W,230);
 box.innerHTML=`<div style="width:120px;height:120px;border-radius:30px;background:rgba(255,178,30,.12);border:3px solid ${ACC};display:flex;align-items:center;justify-content:center;color:${ACC}">${ic('relogio')}</div><div><div style="font-size:30px;font-weight:700;color:#cfc6b8">${c.rotulo||'duração do vídeo'}</div><div class="nm" style="min-width:600px;font-size:150px;font-weight:900;letter-spacing:-5px;line-height:1;color:#fff;font-variant-numeric:tabular-nums"></div></div><div class="rl" style="min-width:300px;font-size:44px;font-weight:800;color:${ACC}"></div>`;el.appendChild(box);
 const nm=box.querySelector('.nm'),rl=box.querySelector('.rl'),pg=v.querySelector('.pg'),tc=v.querySelector('.tc');
 const hms=s=>{s=Math.round(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),ss=s%60;return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(ss).padStart(2,'0')};
 return {el,upd(lt){anim(v,lt,0,'pop',.5);if(tit)anim(tit,lt,.15,'sobe');anim(box,lt,.25,'sobe');
  let i=0;while(i+1<tp.length&&lt>=tp[i+1].em)i++;const a=i>0?tp[i-1].seg:tp[0].seg,b=tp[i].seg;const k=EZ.suave(P(lt,tp[i].em,.9));const s=lerp(a,b,i>0?k:1);
  nm.textContent=hms(s);rl.textContent=tp[i].rotulo||'';if(i>0&&lt-tp[i].em<.6){const q=EZ.mola(P(lt,tp[i].em,.6));rl.style.transform=`scale(${lerp(1.4,1,q)})`}else rl.style.transform='';
  const pos=(lt*40)%Math.max(60,s);pg.style.width=(pos/Math.max(1,s)*100)+'%';tc.textContent=hms(pos)+' / '+hms(s)}}};
/* ---------- FX: dinheiro e views por cima de qualquer cena ---------- */
const NOTA=`<svg viewBox="0 0 120 60" style="width:100%;height:100%"><rect x="2" y="2" width="116" height="56" rx="6" fill="#4caf50" stroke="#1b5e20" stroke-width="3"/><rect x="10" y="9" width="100" height="42" rx="4" fill="none" stroke="#c8e6c9" stroke-width="2"/><circle cx="60" cy="30" r="14" fill="#81c784" stroke="#1b5e20" stroke-width="2"/><text x="60" y="37" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="20" fill="#1b5e20">$</text></svg>`;
const MOEDA=`<svg viewBox="0 0 60 60" style="width:100%;height:100%"><circle cx="30" cy="30" r="27" fill="#f5b400" stroke="#8a5a00" stroke-width="3"/><circle cx="30" cy="30" r="19" fill="none" stroke="#ffe08a" stroke-width="2.5"/><text x="30" y="39" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="24" fill="#8a5a00">$</text></svg>`;
const OLHO='<svg viewBox="0 0 24 24" style="width:40px;height:40px"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3.2" fill="currentColor"/></svg>';
function fxCamada(c){const lay=mk('div','abs',{left:0,top:0,width:W+'px',height:H+'px',zIndex:50,pointerEvents:'none'});const its=[];
 (c.fx||[]).forEach((f,j)=>{const x=f.x??W/2,y=f.y??H/2;
  if(f.tipo==='dinheiro'){const rnd=sd0(j+3);const n=f.n||12;for(let i=0;i<n;i++){const moeda=i%3===2;const d=mk('div','abs',{width:(moeda?58:112)+'px',height:(moeda?58:56)+'px'},moeda?MOEDA:NOTA);d._flut=false;lay.appendChild(d);
    its.push({d,t:f.t+i*.03,x,y,vx:(rnd()-.5)*900,vy:-(650+rnd()*650),r:(rnd()-.5)*720,dur:1.7+rnd()*.5,w:moeda?58:112,h:moeda?58:56})}}
  if(f.tipo==='views'){const d=place(mk('div','abs',{display:'flex',alignItems:'center',gap:'14px',background:'rgba(15,15,15,.92)',color:'#fff',borderRadius:'40px',padding:'14px 30px 14px 22px',fontSize:'40px',fontWeight:800,boxShadow:'0 20px 50px rgba(0,0,0,.5),0 0 0 2px '+ACC,fontVariantNumeric:'tabular-nums',whiteSpace:'nowrap'}),x,y);
   d.innerHTML=`<span style="color:${ACC};display:flex">${OLHO}</span><span class="n"></span>`;d._flut=false;lay.appendChild(d);its.push({d,f,views:true})}});
 return {lay,upd(lt){for(const o of its){if(o.views){const f=o.f,k=P(lt,f.t,.45);o.d.style.display=lt<f.t||lt>f.t+(f.dur||2.6)?'none':'flex';if(lt<f.t)continue;
    const v=lerp(f.de??0,f.ate??1000,EZ.sai(P(lt,f.t+.2,f.dur?f.dur*.6:1.5)));o.d.querySelector('.n').textContent=(f.fmt==='mi'?viewsTxt(v/1e6):Math.round(v).toLocaleString('pt-BR'))+(f.suf??' views');
    o.d.style.left=(f.x??W/2)-o.d.offsetWidth/2+'px';const out=P(lt,f.t+(f.dur||2.6)-.35,.35);o.d.style.transform=`translateY(${-(lt-f.t)*12}px) scale(${lerp(.5,1,EZ.mola(k))*(1-out*.2)})`;o.d.style.opacity=cl(k*3)*(1-out);continue}
   const tt=lt-o.t;if(tt<0||tt>o.dur){o.d.style.display='none';continue}o.d.style.display='block';const g=1500;const px=o.x+o.vx*tt,py=o.y+o.vy*tt+.5*g*tt*tt;
   o.d.style.left=(px-o.w/2)+'px';o.d.style.top=(py-o.h/2)+'px';o.d.style.transform=`rotate(${o.r*tt}deg) scale(${lerp(.4,1,EZ.sai(cl(tt/.25)))})`;o.d.style.opacity=1-P(tt,o.dur-.4,.4)}}}}
for(const k of Object.keys(T)){const f0=T[k];T[k]=c=>{const f=f0(c);if(!c.fx||!c.fx.length)return f;const L=fxCamada(c);f.el.appendChild(L.lay);const u=f.upd;f.upd=lt=>{u(lt);L.upd(lt)};return f}}
});
