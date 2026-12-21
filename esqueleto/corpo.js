/* ================= CORPO DESENHADO + CABEÇA DO PERSONAGEM =================
   O corpo é desenhado em vetor sobre o esqueleto (proporção mais realista, sem emendas
   nas juntas: contorno de todos os segmentos primeiro, cor por cima).
   Só a cabeça (rostos, 3/4, perfil) e as mãos com forma vêm das folhas do personagem. */
(function(G){
const {fk,dir,xax,add,R,dAng}=G.ESQ;
const CONT='#231819';
/* esqueleto de proporção realista (px, y para baixo, quadril na origem): ~4,9 cabeças */
const JUNTAS={
 quadril:[0,0],peitoMeio:[0,-120],pescocoBase:[0,-245],pescocoTopo:[0,-272],cabecaTopo:[0,-480],
 ombroE:[-98,-222],cotoveloE:[-114,-80],pulsoE:[-118,38],maoPontaE:[-119,106],
 ombroD:[98,-222],cotoveloD:[114,-80],pulsoD:[118,38],maoPontaD:[119,106],
 ancaE:[-46,8],joelhoE:[-48,198],tornozeloE:[-50,378],dedoPeE:[-92,404],
 ancaD:[46,8],joelhoD:[48,198],tornozeloD:[50,378],dedoPeD:[92,404]};
const CAB={centro:[0,-372],raio:70,rosto:{testa:-42,olhos:0,boca:54,queixo:90,topo:-104}};
const ALTURA_CAB=208; /* topo do cabelo ao queixo */
const SOLA=414;

const COR={camisa:'#2a4fa3',camisaS:'#1f3c80',grena:'#a52d48',grenaS:'#82213a',short:'#2547a0',shortS:'#1a3478',
 meia:'#294c90',meiaS:'#1d3a72',pele:'#d28d63',peleS:'#b06f48',chut:'#f05583',chutS:'#c43865',sola:'#b5e03c'};

function rig(x,y){return G.ESQ.montaRig({juntas:JUNTAS,cabeca:CAB},1,x,y)}

function prepara(ch,P,base){
 ch.recorte={P,cab:{},maos:{},corpo:true};
 for(const n in P.cabecas){const i=new Image();i.src=base+'/'+P.cabecas[n].png;ch.recorte.cab[n]=i}
 for(const f in P.maos||{})for(const l in P.maos[f]){const i=new Image();i.src=base+'/'+P.maos[f][l].png;ch.recorte.maos[f+l]=i}
}
function pronta(ch){return [...Object.values(ch.recorte.cab),...Object.values(ch.recorte.maos)].every(i=>i.complete)}

/* ponto de repouso (px relativos ao quadril) levado para o mundo pelo osso dono */
function ponto(ch,S,osso,p){
 const Rp=ch.repouso[osso],W=S[osso],q=[ch.x+p[0],ch.y+p[1]];
 const v=[q[0]-Rp.a[0],q[1]-Rp.a[1]],dw=-(W.w-Rp.w)*R,cs=Math.cos(dw),sn=Math.sin(dw);
 let s=1;if(W.len&&Rp.len)s=W.len/Rp.len;
 const u=dir(Rp.w),al=v[0]*u[0]+v[1]*u[1],vv=[v[0]+(s-1)*al*u[0],v[1]+(s-1)*al*u[1]];
 return [W.a[0]+vv[0]*cs-vv[1]*sn,W.a[1]+vv[0]*sn+vv[1]*cs];
}
function caminho(c,pts){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);
 for(let i=1;i<=pts.length;i++){const a=pts[i%pts.length],b=pts[(i+1)%pts.length],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];c.quadraticCurveTo(a[0],a[1],m[0],m[1])}
 c.closePath()}
function forma(c,pts,cor,lw=4){caminho(c,pts);c.fillStyle=cor;c.fill();c.strokeStyle=CONT;c.lineWidth=lw;c.lineJoin='round';c.stroke()}

/* membro: segmentos [a,b,largA,largB,cor,corSombra]; contorno de todos antes da cor = sem emenda */
function seg(c,a,b,wa,wb){
 /* cápsula afunilada: quadrilátero + círculo em cada ponta, todos no mesmo sentido (sem buracos) */
 const d=[b[0]-a[0],b[1]-a[1]],L=Math.hypot(...d)||1,n=[-d[1]/L,d[0]/L];
 const q=[[a[0]+n[0]*wa/2,a[1]+n[1]*wa/2],[b[0]+n[0]*wb/2,b[1]+n[1]*wb/2],[b[0]-n[0]*wb/2,b[1]-n[1]*wb/2],[a[0]-n[0]*wa/2,a[1]-n[1]*wa/2]];
 let ar=0;for(let i=0;i<4;i++){const p=q[i],r=q[(i+1)%4];ar+=p[0]*r[1]-r[0]*p[1]}
 const ccw=ar<0;c.beginPath();c.moveTo(...q[0]);for(let i=1;i<4;i++)c.lineTo(...q[i]);c.closePath();
 c.moveTo(a[0]+wa/2,a[1]);c.arc(a[0],a[1],wa/2,0,2*Math.PI,ccw);c.moveTo(b[0]+wb/2,b[1]);c.arc(b[0],b[1],wb/2,0,2*Math.PI,ccw)}
function membro(c,segs){
 c.fillStyle=CONT;for(const s of segs){seg(c,s[0],s[1],s[2]+8,s[3]+8);c.fill()}
 for(const s of segs){seg(c,s[0],s[1],s[2],s[3]);c.fillStyle=s[4];c.fill();
  /* sombra de 2 tons: faixa do lado direito (luz vem da esquerda) */
  c.save();seg(c,s[0],s[1],s[2],s[3]);c.clip();const d=[s[1][0]-s[0][0],s[1][1]-s[0][1]],L=Math.hypot(...d)||1,n=[-d[1]/L,d[0]/L],sg=n[0]>=0?1:-1;
  const off=(w)=>[n[0]*sg*w*.42,n[1]*sg*w*.42];const o1=off(s[2]),o2=off(s[3]);
  c.strokeStyle=s[5];c.lineCap='round';c.lineWidth=Math.max(s[2],s[3])*.42;c.beginPath();c.moveTo(s[0][0]+o1[0],s[0][1]+o1[1]);c.lineTo(s[1][0]+o2[0],s[1][1]+o2[1]);c.stroke();c.restore()}
}
const lerp=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];

function perna(c,S,l){
 const co=S['coxa'+l],ca=S['canela'+l],pe=S['pe'+l];
 const joelho=co.b,meiaTopo=lerp(ca.a,ca.b,.12),faixa=lerp(ca.a,ca.b,.24);
 membro(c,[[lerp(co.a,co.b,.5),joelho,70,54,COR.pele,COR.peleS],[joelho,meiaTopo,54,58,COR.pele,COR.peleS],
  [meiaTopo,lerp(ca.a,ca.b,.55),58,50,COR.meia,COR.meiaS],[lerp(ca.a,ca.b,.55),ca.b,50,36,COR.meia,COR.meiaS]]);
 /* faixa grená da meia */
 c.save();seg(c,meiaTopo,ca.b,48,34);c.clip();c.strokeStyle=COR.grena;c.lineWidth=14;const n=xax(ca.w);
 c.beginPath();c.moveTo(faixa[0]+n[0]*40,faixa[1]+n[1]*40);c.lineTo(faixa[0]-n[0]*40,faixa[1]-n[1]*40);c.stroke();c.restore();
 /* chuteira: cabedal rosa por cima de uma sola verde */
 const t=ca.b,pt=pe.b,ad=[pt[0]-t[0],pt[1]-t[1]],L=Math.hypot(...ad),an=Math.atan2(ad[1],ad[0]);
 const cx=(t[0]+pt[0])/2,cy=(t[1]+pt[1])/2;
 c.save();c.translate(cx,cy+6);c.strokeStyle=CONT;c.lineWidth=4;
 const sx=Math.sign(ad[0])||1;c.scale(sx,1);
 c.fillStyle=COR.sola;c.beginPath();c.roundRect(-L*.8,6,L*1.65,11,5);c.fill();c.stroke();
 c.fillStyle=COR.chut;c.beginPath();c.moveTo(-L*.75,10);c.quadraticCurveTo(-L*.85,-22,-L*.25,-24);c.quadraticCurveTo(L*.3,-18,L*.85,4);c.quadraticCurveTo(L*.9,12,L*.7,12);c.lineTo(-L*.75,12);c.closePath();c.fill();c.stroke();
 c.fillStyle=COR.chutS;c.beginPath();c.moveTo(L*.1,-14);c.quadraticCurveTo(L*.5,-8,L*.8,6);c.lineTo(L*.2,8);c.closePath();c.fill();
 c.restore();
}
function braco(c,S,l){
 const b=S['braco'+l],a=S['ante'+l],m=S['mao'+l];
 const manga=lerp(b.a,b.b,.5),ombro=lerp(b.a,b.b,.2);
 membro(c,[[ombro,manga,62,60,COR.camisa,COR.camisaS],[manga,b.b,48,42,COR.pele,COR.peleS],[a.a,a.b,42,32,COR.pele,COR.peleS]]);
 /* barra da manga */
 const n=xax(b.w);c.strokeStyle=CONT;c.lineWidth=3.5;c.beginPath();c.moveTo(manga[0]+n[0]*31,manga[1]+n[1]*31);c.lineTo(manga[0]-n[0]*31,manga[1]-n[1]*31);c.stroke();
}
function maoRelaxada(c,S,l){
 const m=S['mao'+l],d=dir(m.w),n=xax(m.w),p=add(m.a,d,26),lado=l==='E'?1:-1;
 c.save();c.translate(p[0],p[1]);c.rotate(Math.atan2(d[1],d[0])-Math.PI/2);
 c.fillStyle=COR.pele;c.strokeStyle=CONT;c.lineWidth=3.5;
 c.scale(1.2,1.2);c.beginPath();c.ellipse(lado*15,-8,7,14,lado*.5,0,7);c.fill();c.stroke();
 c.beginPath();c.ellipse(0,0,17,27,0,0,7);c.fill();c.stroke();
 c.strokeStyle='rgba(35,24,25,.5)';c.lineWidth=2;for(const x of[-7,0,7]){c.beginPath();c.moveTo(x,8);c.lineTo(x,24);c.stroke()}
 c.restore();
}
const angOf=(dx,dy)=>Math.atan2(dx,dy)/R;
function maoPronta(c,ch,S,l,forma){
 const F=ch.recorte.P.maos?.[forma];if(!F)return false;
 const m=S['mao'+l];let best=null;
 for(const lado in F){const v=F[lado],wi=angOf(v.ponta[0]-v.pulso[0],v.ponta[1]-v.pulso[1]),d=dAng(wi,m.w);if(!best||Math.abs(d)<Math.abs(best.d))best={v,d,img:ch.recorte.maos[forma+lado]}}
 const v=best.v,r=ch.recorte.P.maos.aberta.E,lr=Math.hypot(r.ponta[0]-r.pulso[0],r.ponta[1]-r.pulso[1]);
 const k=112/lr; /* mão aberta = 96 px, do pulso à ponta */
 c.save();c.translate(m.a[0],m.a[1]);c.rotate(-best.d*R);c.scale(k,k);c.translate(-v.pulso[0],-v.pulso[1]);c.drawImage(best.img,v.x,v.y);c.restore();
 return true;
}
function tronco(c,ch,S){
 const P=(o,p)=>ponto(ch,S,o,p);
 const pts=[P('peito',[-26,-246]),P('peito',[-76,-238]),P('bracoE',[-122,-214]),P('bracoE',[-104,-176]),P('peito',[-86,-150]),
  P('tronco',[-76,-70]),P('tronco',[-80,6]),P('tronco',[80,6]),P('tronco',[76,-70]),P('peito',[86,-150]),P('bracoD',[104,-176]),
  P('bracoD',[122,-214]),P('peito',[76,-238]),P('peito',[26,-246]),P('peito',[0,-208])];
 forma(c,pts,COR.camisa);
 /* listras grenás, presas ao peito */
 c.save();caminho(c,pts);c.clip();
 const o=P('tronco',[0,0]),u=dir(S.peito.w),x=xax(S.peito.w);
 for(const sx of[-60,-20,20,60]){const a=add(add(o,x,-sx),u,-40),b=add(add(o,x,-sx),u,300);c.strokeStyle=COR.grena;c.lineWidth=24;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
 /* sombra do lado direito e dobra embaixo do peito */
 c.fillStyle='rgba(15,20,60,.22)';const s1=add(add(o,x,-35),u,-20),s2=add(add(o,x,-35),u,300);
 c.beginPath();c.moveTo(s1[0],s1[1]);c.lineTo(s2[0],s2[1]);c.lineTo(s2[0]+x[0]*-200,s2[1]+x[1]*-200);c.lineTo(s1[0]+x[0]*-200,s1[1]+x[1]*-200);c.fill();
 c.restore();caminho(c,pts);c.strokeStyle=CONT;c.lineWidth=4.5;c.stroke();
 /* gola em V */
 const g=[P('peito',[-26,-244]),P('peito',[0,-200]),P('peito',[26,-244])];
 c.strokeStyle=COR.grenaS;c.lineWidth=7;c.beginPath();c.moveTo(...g[0]);c.lineTo(...g[1]);c.lineTo(...g[2]);c.stroke();
 c.strokeStyle=CONT;c.lineWidth=3;c.stroke();
 /* barra da camisa */
 const h1=P('tronco',[-78,-8]),h2=P('tronco',[78,-8]);c.lineWidth=2.5;c.strokeStyle='rgba(35,24,25,.6)';c.beginPath();c.moveTo(...h1);c.lineTo(...h2);c.stroke();
}
function calcao(c,ch,S){
 const P=(o,p)=>ponto(ch,S,o,p);
 const pts=[P('quadril',[-80,-4]),P('quadril',[80,-4]),P('coxaD',[92,50]),P('coxaD',[96,128]),P('coxaD',[8,136]),P('quadril',[0,74]),
  P('coxaE',[-8,136]),P('coxaE',[-96,128]),P('coxaE',[-92,50])];
 forma(c,pts,COR.short);
 c.save();caminho(c,pts);c.clip();c.fillStyle='rgba(10,15,50,.25)';const a=P('quadril',[25,-10]),b=P('coxaD',[30,120]);
 c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(a[0]+200,a[1]);c.lineTo(b[0]+200,b[1]);c.lineTo(b[0],b[1]);c.fill();
 /* faixa lateral grená */
 for(const [o,x] of[['coxaE',-88],['coxaD',88]]){const p1=P(o,[x,0]),p2=P(o,[x+(x<0?-4:4),128]);c.strokeStyle=COR.grena;c.lineWidth=9;c.beginPath();c.moveTo(...p1);c.lineTo(...p2);c.stroke()}
 c.restore();caminho(c,pts);c.strokeStyle=CONT;c.lineWidth=4.5;c.stroke();
}
function qualCabeca(p,C){
 const g=p.giro||0,ag=Math.abs(g),tem=n=>n in C;
 const vista=n=>({n,vira:(C[n].olha==='esquerda')===(g>0)});
 if(ag>.62&&tem('perfil'))return vista('perfil');
 if(ag>.3&&tem('tresquartos')&&p.boca!=='fala')return vista('tresquartos');
 if(p.boca==='fala')return {n:['neutra','E','A','O'][p.abre|0]||'A'};
 if(p.olhos==='fechados'||p.olhos==='piscando')return {n:'fechados'};
 if(p.olhos==='arregalados')return {n:'susto'};
 if(p.boca==='o')return {n:'O'};
 if(p.boca==='triste'||p.sobr<=-.6)return {n:'triste'};
 if(p.sobr>=.8)return {n:'bravo'};
 if(p.sobr>=.35)return {n:'pensativo'};
 if(p.boca==='sorri')return {n:'E'};
 return {n:'neutra'};
}
function cabeca(c,ch,S,pose){
 const P=ch.recorte.P,q=qualCabeca(pose,P.cabecas),inf=P.cabecas[q.n],img=ch.recorte.cab[q.n];
 const N=P.cabecas.neutra,k=ALTURA_CAB/N.h,cx=P.juntas.pescocoTopo[0],queixo=N.y+N.h;
 const ca=S.cabeca,ancora=add(ca.a,dir(ca.w),6); /* o queixo cobre o topo do pescoço */
 c.save();c.translate(ancora[0],ancora[1]);c.rotate(-(ca.w-180)*R);c.scale(k,k);
 /* acena (cabeça baixa): o desenho desce um pouco */
 c.translate(0,(pose.acena||0)*14);
 c.translate(-cx,-queixo);
 if(q.vira){c.translate(cx,0);c.scale(-1,1);c.translate(-cx,0)}
 c.drawImage(img,inf.x,inf.y);c.restore();
}
function personagem(c,ch,pose){
 const S=fk(ch,pose);
 if(!ch.repouso)ch.repouso=fk(ch,G.ESQ.NEUTRA);
 if(pose.sentado>.01){const y=S.quadril.a[1]+40;c.globalAlpha=Math.min(1,pose.sentado*1.4);c.fillStyle='#6b4b33';c.strokeStyle=CONT;c.lineWidth=4;
  c.fillRect(ch.x-190,y,380,26);c.strokeRect(ch.x-190,y,380,26);c.fillRect(ch.x-175,y+26,22,1000-y-26);c.fillRect(ch.x+153,y+26,22,1000-y-26);c.globalAlpha=1}
 c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.ellipse(S.quadril.a[0],1003,150,16,0,0,7);c.fill();
 perna(c,S,'E');perna(c,S,'D');calcao(c,ch,S);
 /* pescoço */
 membro(c,[[S.pescoco.a,add(S.pescoco.b,dir(S.cabeca.w),14),50,46,COR.pele,COR.peleS]]);
 tronco(c,ch,S);
 cabeca(c,ch,S,pose);
 for(const l of['E','D']){braco(c,S,l);let f=pose['forma'+l];if(pose.controle&&(pose.controle==='ambas'||l==='E')&&f==='punho')f='segura';
  if(!(f&&f!=='relaxada'&&maoPronta(c,ch,S,l,f)))maoRelaxada(c,S,l)}
 if(pose.controle){const pal=l=>add(S['mao'+l].a,dir(S['mao'+l].w),30);
  const p=pose.controle==='ambas'?[(pal('E')[0]+pal('D')[0])/2,(pal('E')[1]+pal('D')[1])/2]:pal('E');
  c.fillStyle='#1d1f24';c.strokeStyle=CONT;c.lineWidth=3;c.beginPath();c.roundRect(p[0]-46,p[1]-17,92,32,12);c.fill();c.stroke();
  c.fillStyle='#4fc3f7';c.beginPath();c.arc(p[0]+20,p[1]-2,4,0,7);c.fill()}
 return S;
}
G.CORPO={rig,prepara,pronta,personagem,SOLA};
})(window);
