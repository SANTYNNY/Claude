/* =====================================================================
   vida.js: corpo, física e luz que contam a história
   (cerebro/3-movimento/11-corpo-fisica-luz.md, códigos M31–M40, E19–E21, FX55–FX62)

   Entra no montar.py DEPOIS de clima.js (usa CINE, CLIMAS, ATM).

   1. Poses novas (campo `pose` do ROTEIRO), em coordenadas do cartão como ele aparece:
        sentando / sentado / levantando (M31–M33, com cadeira desenhada atrás: assento:'cadeira'|'banco'|false)
        deitando / deitado (M34, o cartão gira no próprio plano; deitaLado:-1 deita para o outro lado)
        pulando (M35, física: agacha, impulso, parábola com g=9,8, aterrissa amortecendo), pulando_ciclo
        puxando_corda (M36, mão sobre mão, corpo inclinado contra a corda)
        agachado (M37), triste (M38, ombros caídos), desesperado (M39, mãos na cabeça, tremendo)
   2. Lógica do corpo (M40), sem "bug":
        - o passo segue a distância andada: o pé não escorrega (andar e correr);
        - quem se move sem walk:true anda sozinho; quando para, para de andar;
        - troca de pose grande (sentar, deitar, pular) leva 0,42 s com V05, não 0,24 s seco.
   3. Expressões novas: triste (E19), chorando (E20, lágrimas caindo), desesperado (E21).
   4. Física e luz (campo `vida` do plano):
        vida:{clarao:{t,forca,cor,dur}}            FX55 clarão (meteoro, explosão, raio): a cena inteira acende e apaga com V08/V04
        vida:{meteoro:{de:[x,y,z],para:[..],t,dur,impacto:true}}  FX56 bola de fogo com rastro que ilumina a cena e os personagens
        vida:{queda:{x,z,de,t,raio,obj:'caixa'}}   FX57 objeto que cai com gravidade; a sombra no chão cresce e escurece ao se aproximar
        sombraChegando(obj,{raio})                  FX57 sombra de aproximação para qualquer objeto
        rio(par,pontos,{largura,cor,vel})           FX58 líquido correndo (rio, suco, melaço): corrente, ondulação e reflexo
        liquidoVivo(mesh,{vel})                     FX58 faz qualquer superfície de líquido se mexer
        luzesBoate(par,x,y,z)                       FX59 boate: canhões de luz coloridos varrendo, globo espelhado, névoa (clima 'boate')
        luzCone(par,x,y,z,{alvo})                   FX60 luminária com cone de luz translúcido e poeira flutuando (clima 'quente')
   5. Climas novos: 'quente' (ambiente claro e quente, direção de arte aprovada em style frame) e 'boate'.
   ===================================================================== */
const VIDA={U:[],boate:[],blob:new Map(),cams:null,cfg:{},tl:null};
const _vl=(a,b,k)=>a+(b-a)*k,_v01=x=>Math.max(0,Math.min(1,x)),_vc=n=>(CV[n]||CV.suave).f;
/* ---------- 1. poses (ombros y 352, quadril y 520, chão y 800 antes do drop) ---------- */
const _iA=(q,i)=>[SH0[i][0]+(q[0]-SH1[i][0])/1.2,SH0[i][1]+(q[1]-SH1[i][1])/1.2];
const _iL=(q,i)=>[HP0[i][0]+(q[0]-HP1[i][0])/1.1,HP0[i][1]+(q[1]-HP1[i][1])/1.842];
const _mx=(A,B,k)=>A.map((p,i)=>[_vl(p[0],B[i][0],k),_vl(p[1],B[i][1],k)]);
function vMix(a,b,k){const o={R:_mx(a.R,b.R,k),L:_mx(a.L,b.L,k),legs:[_mx(a.legs[0],b.legs[0],k),_mx(a.legs[1],b.legs[1],k)],fR:k>.5?b.fR:a.fR,fL:k>.5?b.fL:a.fL};
 ['lean','tilt','drop','ly','rz'].forEach(n=>o[n]=_vl(a[n]||0,b[n]||0,k));return o}
function vKey(K,u){if(u<=K[0][0])return K[0][1];for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1];if(u<=b[0])return vMix(a[1],b[1],_vc(a[2]||'V07')((u-a[0])/Math.max(1e-6,b[0]-a[0])))}return K[K.length-1][1]}
function vOut(c,K,prop){c._ly=K.ly||0;c._rzT=K.rz||0;
 const o={arms:[],front:[],tilt:K.tilt||0,lean:K.lean||0,drop:K.drop||0,hand:null};
 (K.fR?o.front:o.arms).push([SH0[1],_iA(K.R[0],1),_iA(K.R[1],1)]);
 (K.fL?o.front:o.arms).push([SH0[0],_iA(K.L[0],0),_iA(K.L[1],0)]);
 o.legs=K.legs.map((l,i)=>l.map(p=>_iL(p,i)));if(prop)o.prop=prop;return o}
const PE={
 em:[[[236,520],[230,660],[221,796],[193,800]],[[276,520],[282,660],[291,796],[319,800]]],
 firme:[[[236,520],[205,660],[176,796],[152,800]],[[276,520],[313,653],[300,796],[324,800]]],
 dobra:[[[236,520],[212,612],[222,756],[196,760]],[[276,520],[300,612],[290,756],[316,760]]],
 senta:[[[236,520],[206,548],[212,692],[192,695]],[[276,520],[306,548],[300,692],[320,695]]],
 junto:[[[240,520],[240,660],[238,796],[226,800]],[[272,520],[272,660],[274,796],[286,800]]],
 encolhe:[[[236,520],[198,586],[226,650],[204,655]],[[276,520],[314,586],[286,650],[308,655]]]};
const BR={
 solto:{L:[[148,458],[155,554]],R:[[364,458],[357,554]]},
 caido:{L:[[168,472],[186,576]],R:[[344,472],[326,576]],f:1},
 joelho:{L:[[164,470],[206,540]],R:[[348,470],[306,540]],f:1},
 tras:{L:[[150,452],[116,540]],R:[[362,452],[396,540]]},
 cima:{L:[[146,300],[156,212]],R:[[366,300],[356,212]]},
 abre:{L:[[128,420],[84,468]],R:[[384,420],[428,468]]},
 cabeca:{L:[[100,300],[138,198]],R:[[412,300],[374,198]],f:1},
 corpo:{L:[[172,460],[174,560]],R:[[340,460],[338,560]]}};
const KP=(b,l,x={})=>Object.assign({L:BR[b].L,R:BR[b].R,fL:!!BR[b].f,fR:!!BR[b].f,legs:PE[l]},x);
const V_EM=KP('solto','em'),V_SENT=KP('joelho','senta',{drop:105});
const VP={};
VP.sentado=c=>vOut(c,V_SENT);
VP.sentando=c=>vOut(c,vKey([[0,V_EM,'V07'],[.22,KP('tras','dobra',{drop:32}),'V05'],[.6,Object.assign({},V_SENT,{drop:112}),'V09'],[.72,V_SENT]],c.tr||0));
VP.levantando=c=>vOut(c,vKey([[0,V_SENT,'V07'],[.22,KP('joelho','senta',{drop:96,tilt:.06}),'V05'],[.62,KP('solto','em',{drop:-6}),'V09'],[.74,V_EM]],c.tr||0));
VP.agachado=c=>vOut(c,KP('joelho','dobra',{drop:42}));
VP.deitado=c=>vOut(c,KP('corpo','junto',{rz:Math.PI/2,ly:.22*(c.s||1)}));
VP.deitando=c=>{const D=KP('corpo','junto',{rz:Math.PI/2,ly:.22*(c.s||1)});return vOut(c,vKey([[0,V_EM,'V07'],[.3,KP('joelho','dobra',{drop:42}),'V05'],[.85,D,'V04'],[1,D]],c.tr||0))};
function _pulo(c,u){const s=c.s||1,v=Math.sqrt(2*9.8*.55*s),T=2*v/9.8,a0=.2;
 const AG=KP('tras','dobra',{drop:42}),EST=KP('cima','em',{drop:-14}),AR=KP('abre','encolhe'),POU=KP('abre','dobra',{drop:44});
 let K,ly=0;
 if(u<a0)K=vMix(V_EM,AG,_vc('V07')(u/a0));
 else if(u<a0+T){const ta=u-a0,k=ta/T;ly=v*ta-4.9*ta*ta;K=k<.25?vMix(EST,AR,_vc('V05')(k/.25)):k<.78?AR:vMix(AR,EST,_vc('V07')((k-.78)/.22))}
 else{const tl=u-a0-T;K=tl<.1?vMix(EST,POU,_vc('V08')(tl/.1)):tl<.45?vMix(POU,V_EM,_vc('V09')((tl-.1)/.35)):V_EM}
 return vOut(c,Object.assign({},K,{ly:Math.max(0,ly)}))}
VP.pulando=c=>_pulo(c,c.tr||0);
VP.pulando_ciclo=c=>{const s=c.s||1,T=2*Math.sqrt(2*9.8*.55*s)/9.8,P=.2+T+.5;return _pulo(c,((c.tr||0)+(c.ph||0)*0)%P)};
VP.puxando_corda=c=>{const f=pp((c.tr||0)+(c.ph||0),.5,_vc('V06'))*2-1,s=c.corda||1;
 const K={R:[[380,436],[418+34*f,452]],L:[[300,474],[452-34*f,446]],fR:false,fL:true,legs:PE.firme,lean:-s*(.17+.03*f),tilt:-.04,drop:10+4*Math.abs(f)};
 if(s<0){K.R=[[212,474],[60+34*f,446]];K.L=[[132,436],[94-34*f,452]];K.fR=true;K.fL=false}
 const h=s>0?K.L[1]:K.R[1],q=_iA(h,1);return vOut(c,K,{k:'corda',x:q[0],y:q[1],lean:K.lean,lado:s})};
VP.triste=c=>vOut(c,KP('caido','em',{drop:8,tilt:.07}));
VP.desesperado=c=>{const t=c.tr||0;return vOut(c,KP('cabeca','em',{tilt:Math.sin(t*15)*.05,drop:6+3*Math.sin(t*9)}))};
const _poseV=pose;pose=function(c,t){const f=VP[c.pose];if(f)return f(c,t);c._ly=0;c._rzT=0;return _poseV(c,t)};
/* corda: sai da mão e vai reta para fora do quadro (na horizontal do mundo, mesmo com o corpo inclinado) */
const _dpV=drawProp;drawProp=function(g,p,t){if(p.k!=='corda')return _dpV(g,p,t);
 const a=-(p.lean||0),s=p.lado||1,L=700,x2=p.x+s*Math.cos(a)*L,y2=p.y+s*Math.sin(a)*L;
 g.save();g.lineCap='round';[[18,OL],[10,'#c89656']].forEach(([w,col])=>{g.lineWidth=w;g.strokeStyle=col;g.beginPath();g.moveTo(p.x-s*30,p.y+4);g.quadraticCurveTo((p.x+x2)/2,(p.y+y2)/2+14,x2,y2);g.stroke()});g.restore()};
/* cadeira, banco: atrás do personagem (destination-over), no próprio cartão */
function vAssento(g,c){const tipo=c.assento||'cadeira',W=c.madeira||'#b0733e',Wd='#7f4a25';
 g.save();g.globalCompositeOperation='destination-over';g.lineJoin='round';g.strokeStyle=OL;g.lineWidth=7;
 const R=(x,y,w,h,col,r=6)=>{g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,r);g.fill();g.stroke()};
 R(150,642,20,158,Wd,4);R(342,642,20,158,Wd,4);
 g.strokeStyle='rgba(60,30,10,.35)';g.lineWidth=3;g.beginPath();g.moveTo(146,632);g.lineTo(366,632);g.stroke();g.strokeStyle=OL;g.lineWidth=7;
 R(132,620,248,28,W,9);
 R(178,642,16,128,Wd,4);R(318,642,16,128,Wd,4);
 if(tipo==='cadeira'){R(172,384,20,250,Wd,6);R(320,384,20,250,Wd,6);R(160,360,192,50,W,12)}
 g.restore()}
/* ---------- 3. expressões novas ---------- */
function _vf(g,hx,hy){const ex=46,ey=hy-6,my=hy+56;
 const L=(pts,w=9,col=EYE)=>{g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.strokeStyle=col;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()};
 return{ex,ey,my,L,brow:(s,o,i,w=14)=>L([[hx+s*(ex+22),ey-44+o],[hx+s*(ex-16),ey-44+i]],w),
  oval:(s,dx=0,dy=0,k=1)=>{g.fillStyle=EYE;g.beginPath();g.ellipse(hx+s*ex+dx,ey+dy,9.5*k,12.5*k,0,0,7);g.fill()},
  Q:(x1,y1,cx,cy,x2,y2,w=9)=>{g.lineWidth=w;g.lineCap='round';g.strokeStyle=EYE;g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo(cx,cy,x2,y2);g.stroke()}}}
function _gota(g,x,y,k,col){g.fillStyle=col;g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(x,y-14*k);g.quadraticCurveTo(x+11*k,y+5*k,x,y+9*k);g.quadraticCurveTo(x-11*k,y+5*k,x,y-14*k);g.fill();g.stroke()}
const VFACE={
 triste(g,c,hx,hy,t){const F=_vf(g,hx,hy),bl=((t+(c.ph||0))%4.2)<.16;
  [-1,1].forEach(s=>{if(bl)F.L([[hx+s*F.ex-13,F.ey+7],[hx+s*F.ex+13,F.ey+7]],8);else{F.oval(s,0,7,.95);F.L([[hx+s*(F.ex+17),F.ey-1],[hx+s*(F.ex-15),F.ey-9]],7)}});
  F.brow(-1,10,-14);F.brow(1,10,-14);F.Q(hx-24,F.my+14,hx,F.my-6,hx+24,F.my+14)},
 chorando(g,c,hx,hy,t){const F=_vf(g,hx,hy);
  [-1,1].forEach(s=>F.Q(hx+s*F.ex-15,F.ey+5,hx+s*F.ex,F.ey-9,hx+s*F.ex+15,F.ey+5,8));
  F.brow(-1,12,-18);F.brow(1,12,-18);
  [-1,1].forEach(s=>{const x=hx+s*(F.ex+3);g.fillStyle='#7cc8ff';g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(x-7,F.ey+9);g.quadraticCurveTo(x+s*5,F.ey+58,x-3,F.ey+94);g.lineTo(x+9,F.ey+94);g.quadraticCurveTo(x+s*11,F.ey+56,x+7,F.ey+9);g.closePath();g.fill();g.stroke();
   for(let k=0;k<2;k++){const u=(t*1.6+k*.5+(s>0?.25:0))%1;g.globalAlpha=1-u*.7;_gota(g,x+2,F.ey+104+u*80,1,'#7cc8ff');g.globalAlpha=1}});
  const w=30,o=Math.sin(t*12)*3;g.fillStyle='#3a0d14';g.strokeStyle=EYE;g.lineWidth=7;g.beginPath();g.moveTo(hx-w,F.my+22+o);g.quadraticCurveTo(hx,F.my-14,hx+w,F.my+22+o);g.quadraticCurveTo(hx,F.my+8,hx-w,F.my+22+o);g.fill();g.stroke()},
 desesperado(g,c,hx,hy,t){const F=_vf(g,hx,hy),j=Math.sin(t*31)*2;g.save();g.translate(j,0);
  [-1,1].forEach(s=>{g.fillStyle='#fff';g.strokeStyle=EYE;g.lineWidth=7;g.beginPath();g.arc(hx+s*F.ex,F.ey,25,0,7);g.fill();g.stroke();g.fillStyle=EYE;g.beginPath();g.arc(hx+s*F.ex+Math.sin(t*23+s)*2.5,F.ey+4,6,0,7);g.fill()});
  F.brow(-1,16,-24);F.brow(1,16,-24);
  g.beginPath();g.moveTo(hx-34,F.my+30);g.quadraticCurveTo(hx-30,F.my-12,hx,F.my-14);g.quadraticCurveTo(hx+30,F.my-12,hx+34,F.my+30);g.quadraticCurveTo(hx,F.my+20,hx-34,F.my+30);g.closePath();
  g.fillStyle='#3a0d14';g.fill();g.save();g.clip();g.fillStyle='#fff';g.fillRect(hx-36,F.my-18,72,14);g.restore();g.strokeStyle=EYE;g.lineWidth=7;g.stroke();g.restore();
  [[-1,0],[1,.5]].forEach(([s,o])=>{const u=(t*1.8+o)%1;g.globalAlpha=1-u;_gota(g,hx+s*(120+u*34),hy-70-Math.sin(u*Math.PI)*30+u*24,1.5,TOK.suor);g.globalAlpha=1})}};
const _faceV=face;face=function(g,c,hx,hy,t){const f=VFACE[c.exp];if(f)return f(g,c,hx,hy,t);return _faceV(g,c,hx,hy,t)};
/* ---------- 2. lógica do corpo ---------- */
const V_SENTA=new Set(['sentado','sentando','levantando']);
const V_GRANDE=new Set(['sentado','sentando','levantando','deitado','deitando','pulando','pulando_ciclo','agachado','triste','desesperado']);
const V_ACAO=new Set(['pulando','pulando_ciclo','sentado','sentando','levantando','deitado','deitando','agachado','puxando_corda','empurrando','arrastando','pendurado','correndo','girando','cavando']);
const _dcV=drawChar;drawChar=function(g,c,t,dt=0){
 if(c.quad)return _dcV(g,c,t,dt);
 const sp=c._sp||0;
 if(!c.walk&&!c.float&&sp>.35&&!V_ACAO.has(c.pose)){c.walk=true;c._aw=true}
 if(c._aw&&(sp<.12||V_ACAO.has(c.pose))){c.walk=false;c._aw=false}
 const vn=(c.pose==='correndo'?1.15:.69)*(c.s||1);
 c._wph=(c._wph??t)+((c.walk||c.pose==='correndo')&&sp>.08?dt*sp/vn:dt);
 if(c.pose!==c.pp){const big=V_GRANDE.has(c.pose)||V_GRANDE.has(c.pp);c._gd=big?.42:.24;c._gc=big?(CV.V05?'V05':'suave'):'estalo'}
 const gd0=gestDur,gc0=gestCurve;gestDur=c._gd||gd0;gestCurve=c._gc||gc0;
 _dcV(g,c,c._wph,dt);gestDur=gd0;gestCurve=gc0;
 if(V_SENTA.has(c.pose)&&c.assento!==false)vAssento(g,c)};
/* ---------- 4. física e luz ---------- */
function _texRadial(n=128,branco=false){const cv=document.createElement('canvas');cv.width=cv.height=n;const g=cv.getContext('2d'),im=g.createImageData(n,n);   /* pixel a pixel: gradiente de canvas às vezes sobe vazio para o WebGL */
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const r=Math.hypot(x-n/2+.5,y-n/2+.5)/(n/2),a=r>=1?0:Math.pow(1-r*r,1.6),i=(y*n+x)*4,v=branco?255:0;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=Math.round(a*255)}
 g.putImageData(im,0,0);return new T.CanvasTexture(cv)}
const V_TXS=_texRadial(),V_TXL=_texRadial(128,true);
/* mancha suave no chão: discos concêntricos sem textura (textura preta com alfa sobe vazia em alguns navegadores) */
function _decal(par,cor='#000'){const g=new T.Group(),D=[];for(let k=0;k<16;k++){const r=1-k*.058,d=new T.Mesh(new T.CircleGeometry(r*.5,40),new T.MeshBasicMaterial({color:cor,transparent:true,depthWrite:false,fog:false,opacity:.1,polygonOffset:true,polygonOffsetFactor:-2-k}));d.rotation.x=-Math.PI/2;d.renderOrder=3+k;g.add(d);D.push(d)}
 Object.defineProperty(g,'material',{value:{set opacity(o){D.forEach(d=>d.material.opacity=Math.min(.4,o/5))},get opacity(){return D[0].material.opacity*5}}});(par||S).add(g);(VIDA.decais||(VIDA.decais=[])).push(g);return g}
/* direção para o sol do cenário atual (para a sombra cair do lado certo) */
const _vsd=v3();function _solDir(){const E=ENVS[envKey]||{},L=E.sol;if(!L||!L.intensity)return _vsd.set(0,1,0);const a=L.getWorldPosition(v3()),b=L.target.getWorldPosition(v3());return _vsd.copy(a).sub(b).normalize()}
/* FX57 sombra de aproximação: quanto mais perto do chão, menor, mais escura e mais nítida */
function sombraChegando(obj,o={}){const m=_decal(S);const raio=o.raio||.8;
 VIDA.U.push(()=>{let v=obj.visible,p=obj.parent;while(v&&p){v=p.visible;p=p.parent}m.visible=v;if(!v)return;
  const w=obj.getWorldPosition(v3()),y0=(o.chaoY??CLI.chaoY??0),h=Math.max(0,w.y-y0),d=_solDir(),k=Math.min(h,40)/Math.max(.25,d.y)*(o.sol??0);   /* sol:1 = física pura (com sol baixo a sombra cai longe); padrão de desenho dos originais: logo embaixo */
  m.position.set(w.x-d.x*k,y0+(o.alt??.07),w.z-d.z*k);const sc=raio*2*(1+h*.09);m.scale.set(sc,1,sc);m.material.opacity=Math.min(.82,.95/(1+h*.22))});return m}
/* sombra de contato dos personagens (clima com sombraMole): mancha suave no pé, cresce e clareia no pulo */
function _blob(c){let m=VIDA.blob.get(c);if(!m){m=_decal(S);VIDA.blob.set(c,m)}return m}
/* luzes da cena que tingem personagens (meteoro, boate, clarão) */
const V_FL=new T.AmbientLight('#fff2d8',0);S.add(V_FL);
const V_MET=(()=>{const g=new T.Group();g.visible=false;S.add(g);
 const sp=(cor,s,o)=>{const m=new T.Sprite(new T.SpriteMaterial({map:V_TXL,color:cor,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));m.scale.set(s,s,1);return m};
 const nuc=sp('#ffffff',1.6,1),hal=sp('#ffb35a',7,.9);g.add(nuc,hal);
 const rastro=[];for(let i=0;i<22;i++){const m=sp(i<6?'#fff1c8':'#ff8a3a',3.2*(1-i/26),.85*(1-i/24));S.add(m);m.visible=false;rastro.push(m)}
 const L=new T.PointLight('#ffb766',0,90,1.1);g.add(L);return{g,rastro,L}})();
function _metPos(o,u){const a=o.de,b=o.para,k=u*.72+u*u*.28;return v3(_vl(a[0],b[0],k),_vl(a[1],b[1],k),_vl(a[2],b[2],k))}
VIDA.U.push((t,dt,tp)=>{const o=VIDA.cfg.meteoro;const M=V_MET;
 if(!o){M.g.visible=false;M.rastro.forEach(r=>r.visible=false);M.L.intensity=0;return}
 const u=(tp-(o.t||0))/(o.dur||2),on=u>=0&&u<=1;M.g.visible=on;M.L.intensity=on?(o.luz||9)*(1+.12*Math.sin(t*41)):0;
 M.rastro.forEach((r,i)=>{const ui=u-i*.011;r.visible=on&&ui>=0;if(r.visible)r.position.copy(_metPos(o,ui))});if(!on)return;
 const p=_metPos(o,u);M.g.position.copy(p);
 CAST.forEach(c=>{if(!c.vis)return;const d=p.distanceTo(c.mesh.position),k=Math.pow(Math.max(0,1-d/90),2)*1.3;c._ta.add(new T.Color('#ff9a4a').multiplyScalar(k))})});
/* FX55 clarão */
VIDA.U.push((t,dt,tp)=>{const L=[].concat(VIDA.cfg.clarao||[]);if(!L.length){V_FL.intensity=0;return}
 let f=0;const col=new T.Color('#fff2d8');
 L.forEach(o=>{const u=tp-(o.t||0);if(u<0)return;const a=.06,d=o.dur||1;const k=u<a?_vc('V08')(u/a):Math.max(0,1-_vc('V04')(_v01((u-a)/d)));if(k*(o.forca||2)>f){f=k*(o.forca||2);if(o.cor)col.set(o.cor)}});
 if(CLI.exp0)R.toneMappingExposure=CLI.exp0*(1+f*.8);V_FL.color.copy(col);V_FL.intensity=f*1.4;
 CAST.forEach(c=>{if(c.vis)c._ta.add(col.clone().multiplyScalar(f*.32))})});
/* FX57 queda com gravidade */
const V_CAIXA=(()=>{const cv=document.createElement('canvas');cv.width=cv.height=256;const g=cv.getContext('2d');g.fillStyle='#b87a42';g.fillRect(0,0,256,256);g.strokeStyle='#6d4322';g.lineWidth=10;g.strokeRect(5,5,246,246);
 g.lineWidth=5;for(let i=1;i<4;i++){g.beginPath();g.moveTo(0,i*64);g.lineTo(256,i*64);g.stroke()}g.lineWidth=12;g.beginPath();g.moveTo(10,10);g.lineTo(246,246);g.stroke();
 const m=new T.Mesh(new T.BoxGeometry(1,1,1),new T.MeshStandardMaterial({map:new T.CanvasTexture(cv),roughness:.8}));m.castShadow=m.receiveShadow=true;m.visible=false;S.add(m);sombraChegando(m,{raio:.75});return m})();
VIDA.U.push((t,dt,tp)=>{const o=VIDA.cfg.queda,m=V_CAIXA;if(!o){m.visible=false;return}const s=o.tam||1,y0=(o.chaoY??CLI.chaoY??0)+s/2;
 const u=tp-(o.t||0),h0=o.de||14,tc=Math.sqrt(2*h0/9.8);m.visible=u>-5;m.scale.set(s,s,s);
 let y=h0+y0;if(u>0)y=Math.max(y0,y0+h0-4.9*u*u);
 if(u>tc){const b=u-tc,bt=.32,bh=.18*s;y=b<bt?y0+bh*Math.sin(Math.PI*b/bt)*(1-b/bt*.3):y0;const sq=b<.12?1-.18*Math.sin(Math.PI*b/.12):1;m.scale.set(s*(2-sq),s*sq,s*(2-sq));y-=(1-sq)*s/2}
 m.position.set(o.x||0,y,o.z||0);m.rotation.y=(o.giro||.4)*Math.min(u,tc)});
/* FX58 líquido que corre: normal de ondas que desliza + listras de corrente + ondulação no vértice */
function _texOndas(){const n=256,cv=document.createElement('canvas');cv.width=cv.height=n;const g=cv.getContext('2d'),im=g.createImageData(n,n),W=[[1,2,.9,0],[3,1,.5,1.3],[2,5,.35,2.1],[5,3,.25,.7],[7,6,.15,2.9]];
 const H=(x,y)=>W.reduce((s,[a,b,k,f])=>s+k*Math.sin(2*Math.PI*(a*x+b*y)/n+f),0);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const dx=H(x+1,y)-H(x-1,y),dy=H(x,y+1)-H(x,y-1),l=Math.hypot(dx*2,dy*2,1),i=(y*n+x)*4;im.data[i]=(-dx*2/l*.5+.5)*255;im.data[i+1]=(-dy*2/l*.5+.5)*255;im.data[i+2]=(1/l*.5+.5)*255;im.data[i+3]=255}
 g.putImageData(im,0,0);const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;return t}
function _texCorrente(cor){const n=256,cv=document.createElement('canvas');cv.width=cv.height=n;const g=cv.getContext('2d');g.fillStyle=cor;g.fillRect(0,0,n,n);
 const c=new T.Color(cor),cl=c.clone().lerp(new T.Color('#fff'),.35),cs=c.clone().multiplyScalar(.78);let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
 for(let i=0;i<46;i++){const x=r()*n,y=r()*n,l=30+r()*90,w=2+r()*5;g.strokeStyle=(i%3?'#'+cl.getHexString():'#'+cs.getHexString());g.globalAlpha=.25+r()*.35;g.lineWidth=w;g.lineCap='round';
  for(const oy of[-n,0,n]){g.beginPath();g.moveTo(x+Math.sin(y*.05)*6,y+oy);g.quadraticCurveTo(x+8,y+l/2+oy,x+Math.sin((y+l)*.05)*6,y+l+oy);g.stroke()}}
 g.globalAlpha=1;const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;t.encoding=T.sRGBEncoding;return t}
const V_ONDAS=_texOndas();
function liquidoVivo(mesh,o={}){const mat=mesh.material,vel=o.vel||[0,.4],nm=V_ONDAS.clone();nm.needsUpdate=true;nm.repeat.set(o.esc||3,o.esc||3);mat.normalMap=nm;mat.normalScale=new T.Vector2(o.forca||.55,o.forca||.55);
 mat.roughness=o.rug??.16;mat.metalness=o.metal??.1;mat.needsUpdate=true;const U={value:0};
 mat.onBeforeCompile=sh=>{sh.uniforms.uT=U;sh.vertexShader='uniform float uT;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n transformed.z+=(sin(position.x*1.7+uT*2.4)*.5+sin(position.y*2.3-uT*3.1)*.35)*'+(o.onda??.035).toFixed(3)+';')};
 VIDA.U.push((t,dt)=>{U.value=t;nm.offset.x+=vel[0]*dt*.12;nm.offset.y+=vel[1]*dt*.12;if(mat.map&&o.corrente!==false){mat.map.offset.x+=vel[0]*dt*.2;mat.map.offset.y+=vel[1]*dt*.2}});return mesh}
function rio(par,pts,o={}){const W=o.largura||2,N=90,cur=new T.CatmullRomCurve3(pts.map(p=>v3(p[0],o.y??.03,p[1])));const pos=[],uv=[],idx=[];let L=0,prev=null;
 for(let i=0;i<=N;i++){const u=i/N,p=cur.getPointAt(u),tg=cur.getTangentAt(u),nx=-tg.z,nz=tg.x;if(prev)L+=p.distanceTo(prev);prev=p;
  pos.push(p.x+nx*W/2,p.y,p.z+nz*W/2,p.x-nx*W/2,p.y,p.z-nz*W/2);uv.push(0,L/W,1,L/W);if(i<N){const a=i*2;idx.push(a,a+2,a+1,a+1,a+2,a+3)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();if(g.attributes.normal.getY(0)<0){for(let i=0;i<idx.length;i+=3){const t=idx[i+1];idx[i+1]=idx[i+2];idx[i+2]=t}g.setIndex(idx);g.computeVertexNormals()}
 const map=_texCorrente(o.cor||'#6b3a12');const mat=new T.MeshStandardMaterial({map,color:'#ffffff',roughness:o.rug??.32,metalness:0,envMapIntensity:o.reflexo??.35});
 const m=new T.Mesh(g,mat);m.receiveShadow=true;par.add(m);
 /* a ondulação de rio é no y do mundo: aqui o vértice já está deitado, então ondula em y */
 const nm=V_ONDAS.clone();nm.needsUpdate=true;nm.repeat.set(2,2);mat.normalMap=nm;mat.normalScale=new T.Vector2(o.forca||.6,o.forca||.6);const U={value:0},A=(o.onda??.04).toFixed(3);
 mat.onBeforeCompile=sh=>{sh.uniforms.uT=U;sh.vertexShader='uniform float uT;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n transformed.y+=(sin(position.x*1.9+uT*2.2)*.5+sin(position.z*2.6-uT*3.0)*.35)*'+A+';')};
 const vel=o.vel??.7;VIDA.U.push((t,dt)=>{U.value=t;map.offset.y-=vel*dt/W;nm.offset.y-=vel*1.35*dt/W*.5;nm.offset.x=Math.sin(t*.4)*.05});return m}
/* FX59 boate */
function _texFeixe(cor){const cv=document.createElement('canvas');cv.width=8;cv.height=256;const g=cv.getContext('2d'),gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.25,'rgba(255,255,255,.35)');gr.addColorStop(.6,'rgba(255,255,255,1)');gr.addColorStop(1,'rgba(255,255,255,.9)');g.fillStyle=gr;g.fillRect(0,0,8,256);return new T.CanvasTexture(cv)}
const V_FEIXE=_texFeixe();
function _feixe(cor,ang,Lc,op){const r=Math.tan(ang)*Lc,ge=new T.ConeGeometry(r,Lc,28,1,true);ge.translate(0,-Lc/2,0);ge.rotateX(-Math.PI/2);
 return new T.Mesh(ge,new T.MeshBasicMaterial({map:V_FEIXE,color:cor,transparent:true,opacity:op,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,toneMapped:false}))}
function luzesBoate(par,x,y,z,o={}){const g=new T.Group();g.visible=false;par.add(g);VIDA.boate.push(g);const cores=o.cores||['#ff2bd6','#22e0ff','#ffd21f','#3dff7a','#ff3b3b'];const S0=[];
 cores.forEach((cor,i)=>{const a=i/cores.length*Math.PI*2,px=x+Math.cos(a)*2.2,pz=z+Math.sin(a)*1.4;const L=new T.SpotLight(cor,3.2,30,.3,.55,1.1);L.position.set(px,y,pz);const tg=new T.Object3D();g.add(L,tg);L.target=tg;
  const f=_feixe(cor,.3,10,o.feixe??.07);f.position.copy(L.position);g.add(f);const cx=new T.Mesh(new T.CylinderGeometry(.16,.22,.36,12),new T.MeshStandardMaterial({color:'#1a1a22',roughness:.4,metalness:.6}));cx.position.set(px,y+.2,pz);g.add(cx);
  S0.push({L,tg,f,ph:i*1.7,w:.7+.23*i,cor:new T.Color(cor)})});
 const bola=new T.Mesh(new T.IcosahedronGeometry(.5,1),new T.MeshStandardMaterial({color:'#d8d8e8',metalness:1,roughness:.12,flatShading:true,emissive:'#332244'}));bola.position.set(x,y+.6,z);g.add(bola);
 const N=260,pa=new Float32Array(N*3),pc=new Float32Array(N*3);for(let i=0;i<N;i++){const th=Math.acos(2*((i*.618)%1)-1),ph=i*2.399;pa[i*3]=Math.sin(th)*Math.cos(ph)*7;pa[i*3+1]=Math.cos(th)*3.5;pa[i*3+2]=Math.sin(th)*Math.sin(ph)*7;const c=new T.Color(cores[i%cores.length]).lerp(new T.Color('#fff'),.5);pc[i*3]=c.r;pc[i*3+1]=c.g;pc[i*3+2]=c.b}
 const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(pa,3));pg.setAttribute('color',new T.BufferAttribute(pc,3));
 const brilhos=new T.Points(pg,new T.PointsMaterial({size:.16,map:V_TXL,vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));brilhos.position.set(x,y-1.2,z);g.add(brilhos);
 const _p=v3(),_d=v3(),_c=v3();
 VIDA.U.push(t=>{if(!g.visible)return;bola.rotation.y=t*.8;brilhos.rotation.y=t*.8;
  S0.forEach(s=>{const R=o.raio||3.6;s.tg.position.set(x+Math.cos(t*s.w+s.ph)*R,0,z+Math.sin(t*s.w*1.3+s.ph)*R*.8);s.f.lookAt(s.tg.getWorldPosition(_p));const d=s.L.getWorldPosition(_c).distanceTo(_p);s.f.scale.set(1,1,d/10);s.L.intensity=3.2*(.75+.25*Math.sin(t*6+s.ph))});
  CAST.forEach(c=>{if(!c.vis)return;const q=v3(c.mesh.position.x,c.mesh.position.y+1.1,c.mesh.position.z);S0.forEach(s=>{const lp0=s.L.getWorldPosition(_c);_d.copy(s.tg.getWorldPosition(_p)).sub(lp0).normalize();const cc=q.clone().sub(lp0).normalize().dot(_d);const k=_v01((cc-Math.cos(.42))/(1-Math.cos(.42)));c._ta.add(s.cor.clone().multiplyScalar(k*k*1.1))})})});return g}
/* FX60 luminária com cone de luz e poeira (clima 'quente') */
function luzCone(par,x,y,z,o={}){const g=new T.Group();par.add(g);const cor=o.cor||'#ffd59a',alvo=o.alvo||[x,0,z];
 const cabo=new T.Mesh(new T.CylinderGeometry(.02,.02,o.cabo||1.6,6),new T.MeshStandardMaterial({color:'#2a2220'}));cabo.position.set(x,y+(o.cabo||1.6)/2+.2,z);g.add(cabo);
 const cup=new T.Mesh(new T.ConeGeometry(.42,.38,28,1,true),new T.MeshStandardMaterial({color:o.cupula||'#6f7a3a',roughness:.5,side:T.DoubleSide}));cup.position.set(x,y+.05,z);g.add(cup);
 const lamp=new T.Mesh(new T.SphereGeometry(.13,16,10),new T.MeshBasicMaterial({color:'#fff6df',toneMapped:false}));lamp.position.set(x,y-.08,z);g.add(lamp);
 const halo=new T.Sprite(new T.SpriteMaterial({map:V_TXL,color:cor,transparent:true,opacity:.75,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));halo.scale.set(1.3,1.3,1);halo.position.copy(lamp.position);g.add(halo);
 const L=new T.SpotLight(cor,o.forca||2.6,o.alcance||12,o.angulo||.55,.85,1.3);L.position.set(x,y-.05,z);L.castShadow=true;L.shadow.mapSize.set(1024,1024);L.shadow.radius=8;L.shadow.bias=-.0008;const tg=new T.Object3D();tg.position.set(...alvo);g.add(L,tg);L.target=tg;
 const Lc=Math.hypot(alvo[0]-x,alvo[1]-y,alvo[2]-z),fx=_feixe(cor,(o.angulo||.55)*.92,Lc,o.feixe??.1);fx.position.set(x,y-.05,z);g.add(fx);fx.lookAt(...alvo);fx.updateMatrixWorld();
 const N=170,pa=new Float32Array(N*3),SD=[];for(let i=0;i<N;i++)SD.push([Math.random(),Math.random(),Math.random(),Math.random()]);
 const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(pa,3));
 const po=new T.Points(pg,new T.PointsMaterial({size:.035,map:V_TXL,color:'#ffe9c4',transparent:true,opacity:.85,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));g.add(po);
 const dir=v3(alvo[0]-x,alvo[1]-y,alvo[2]-z).normalize(),ax1=v3(1,0,0).cross(dir).normalize(),ax2=dir.clone().cross(ax1).normalize(),tn=Math.tan((o.angulo||.55)*.8);
 VIDA.U.push(t=>{for(let i=0;i<N;i++){const s=SD[i],d=((s[0]+t*.012*(1+s[3]))%1)*Lc*.95+.2,r=Math.sqrt(s[1])*d*tn,a=s[2]*6.283+t*.05*(s[3]-.5);
  const p=v3(x,y,z).addScaledVector(dir,d).addScaledVector(ax1,Math.cos(a)*r+Math.sin(t*.7+i)*.04).addScaledVector(ax2,Math.sin(a)*r+Math.cos(t*.6+i)*.04);pa[i*3]=p.x;pa[i*3+1]=p.y;pa[i*3+2]=p.z}pg.attributes.position.needsUpdate=true;
  L.intensity=(o.forca||2.6)*(1+.02*Math.sin(t*7.3))});return g}
/* ---------- 5. climas novos ---------- */
CLIMAS.quente={sol:.25,hemi:1.05,hemiC:'#ffe6c4',hemiG:'#7a5a3a',exp:1.08,sat:.96,cont:.94,raios:0,tint:'#FFF1E0',frio:[.03,.012,-.012],quente:[.075,.04,-.035],sombraMole:true,quenteLook:true};
CLIMAS.boate={hora:'noite',ceu:'noite',sol:.04,hemi:.16,hemiC:'#4a2a8a',hemiG:'#120a20',fog:'#0c0618',fogK:.55,exp:.9,sat:1.25,cont:1.12,raios:0,tint:'#5a4a86',frio:[.02,-.02,.1],quente:[.06,0,.04]};
/* ---------- quadro a quadro ---------- */
function vidaNovoPlano(){const s=(rtI>=0&&ROTEIRO[rtI])||{};VIDA.cfg=Object.assign({},s.vida||{});
 if(VIDA.cfg.meteoro&&VIDA.cfg.meteoro.impacto){const m=VIDA.cfg.meteoro;VIDA.cfg.clarao=[].concat(VIDA.cfg.clarao||[],[{t:(m.t||0)+(m.dur||2),forca:2.6,cor:'#ffd6a0',dur:1.5}])}
 CAST.forEach(c=>{c._tb=c.mesh.material.color.clone();c._ly=0;
  /* pose grande (sentado, deitado...) não passa para o plano seguinte se o plano não pedir */
  if(V_GRANDE.has(c.pose)&&!(s.acoes||[]).some(a=>a.p===c.id&&a.pose)){c.pose='parado';c._rz=0;c._rzT=0}});
 const C=CLIMAS[CLI.tipo]||{};VIDA.boate.forEach(g=>g.visible=CLI.tipo==='boate');
 if(C.quenteLook){const P=RLC.p;P.bloom=.12;P.lim=.95;P.vinh=.42;CINE.pal=CINE.palQ}else CINE.pal=CINE.palF;
 if(CLI.tipo==='boate'){const P=RLC.p;P.bloom=.4;P.lim=.8;P.vinh=.62}}
function vidaFrame(t){const dt=Math.min(.1,Math.max(0,t-(VIDA.tl??t)));VIDA.tl=t;if(CAMS!==VIDA.cams){VIDA.cams=CAMS;vidaNovoPlano()}
 const tp=rtT,C=CLIMAS[CLI.tipo]||{};
 CAST.forEach(c=>{if(!c.vis)return;const m=c.mesh,p=m.position;if(CINE.on||!c._tb)c._tb=m.material.color.clone();(c._ta||(c._ta=new T.Color())).setRGB(0,0,0);
  if(c._px!==undefined&&dt>0){const d=Math.hypot(p.x-c._px,p.z-c._pz);c._sp=d>2?0:_vl(c._sp||0,d/dt,.35)}c._px=p.x;c._pz=p.z});
 VIDA.U.forEach(f=>f(t,dt,tp));
 CAST.forEach(c=>{const m=c.mesh,b=VIDA.blob.get(c);if(!c.vis){if(b)b.visible=false;return}
  m.material.color.copy(c._tb).add(c._ta);
  c._rz=(c._rz||0)+((c._rzT||0)-(c._rz||0))*(1-Math.exp(-dt*14));m.rotation.z=c._rz*(c.deitaLado||1);
  if(c._ly)m.position.y+=c._ly;
  const mole=!!C.sombraMole;m.castShadow=!mole;
  if(mole||b){const B=_blob(c);B.visible=mole;if(mole){const h=c._ly||0,s=c.s||1,dz=Math.abs(c._rz||0)>.8?2.4:1;B.position.set(m.position.x,(CLI.chaoY||0)+.05,m.position.z);B.scale.set(.95*s*dz*(1+h*.6),1,.55*s*(1+h*.6));B.material.opacity=.5/(1+h*2.5)}}})}
ATM.push({G:S,u:vidaFrame});
/* campos extras das ações (assento, deitaLado, corda, madeira) passam para o personagem */
if(typeof applyA==='function'){const _vA=applyA;applyA=function(a){_vA(a);const c=CB(a.p);if(c)['assento','deitaLado','corda','madeira'].forEach(k=>{if(a[k]!==undefined)c[k]=a[k]})}}
