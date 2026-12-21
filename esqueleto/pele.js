/* ================= PELE: veste o esqueleto com as peças recortadas =================
   Cada peça é desenhada presa ao seu osso: imagem → posição de repouso → posição atual.
   O personagem não muda: as peças só giram, andam e (coxa sentada) encurtam no comprimento. */
(function(G){
const {fk,dir,add,R,dAng}=G.ESQ;
const angOf=(dx,dy)=>Math.atan2(dx,dy)/R;
const CONT='#231819';
const ORDEM=['peE','peD','canelaE','canelaD','coxaE','coxaD','quadril','tronco','CABECA','bracoE','anteE','maoE','bracoD','anteD','maoD'];

function prepara(ch,P,base){
 ch.recorte={P,img:{},cab:{}};
 for(const n in P.pecas){const i=new Image();i.src=base+'/'+P.pecas[n].png;ch.recorte.img[n]=i}
 for(const n in P.cabecas){const i=new Image();i.src=base+'/'+P.cabecas[n].png;ch.recorte.cab[n]=i}
 ch.recorte.maos={};for(const f in P.maos||{})for(const l in P.maos[f]){const i=new Image();i.src=base+'/'+P.maos[f][l].png;ch.recorte.maos[f+l]=i}
 ch.recorte.repouso=fk(ch,G.ESQ.NEUTRA);
}
function pronta(ch){return [...Object.values(ch.recorte.img),...Object.values(ch.recorte.cab),...Object.values(ch.recorte.maos)].every(i=>i.complete)}

/* rosto: escolhe a cabeça pronta que mais se aproxima da pose (troca seca) */
function qualCabeca(p,C){
 const g=p.giro||0,tem=n=>n in C,ag=Math.abs(g);
 const vista=n=>({n,vira:(C[n].olha==='esquerda')===(g>0)});
 if(ag>.62&&tem('perfil'))return vista('perfil');
 /* falando, o rosto de frente ganha: só ele tem as bocas da fala */
 if(ag>.3&&tem('tresquartos')&&!(p.boca==='fala'&&tem('A')))return vista('tresquartos');
 if(tem('A')){ /* kit completo */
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
 if(p.boca==='fala')return {n:p.abre>=1?'sorri':'neutra'};
 if(p.sobr>=.4)return {n:'malandro'};
 if(p.boca==='sorri'||p.boca==='o'||p.olhos==='arregalados')return {n:'sorri'};
 return {n:'neutra'};
}
/* mão pronta (apontando, punho, polegar...): o pulso fica no pulso do braço e a ponta vai na direção do osso da mão */
function maoPronta(c,ch,S,l,forma){
 const F=ch.recorte.P.maos?.[forma];if(!F)return false;
 const m=S['mao'+l];let best=null;
 for(const lado in F){const v=F[lado],wi=angOf(v.ponta[0]-v.pulso[0],v.ponta[1]-v.pulso[1]),d=dAng(wi,m.w);if(!best||Math.abs(d)<Math.abs(best.d))best={v,d,img:ch.recorte.maos[forma+lado]}}
 const v=best.v;c.save();c.translate(m.a[0],m.a[1]);c.rotate(-best.d*R);c.scale(ch.k,ch.k);c.translate(-v.pulso[0],-v.pulso[1]);c.drawImage(best.img,v.x,v.y);c.restore();
 return true;
}
function peca(c,ch,S,n,img,info,extra){
 const k=ch.k,q=ch.recorte.P.juntas.quadril,Rp=ch.recorte.repouso[n],W=S[n];
 const dw=W.w-Rp.w,s=(n==='cabeca'?1:(S[n].len/(Rp.len||1)))||1;
 c.save();c.translate(W.a[0],W.a[1]);c.rotate(-dw*R);
 if(Math.abs(s-1)>.01){const u=dir(Rp.w),m=s-1;c.transform(1+m*u[0]*u[0],m*u[0]*u[1],m*u[0]*u[1],1+m*u[1]*u[1],0,0)}
 c.translate(-Rp.a[0],-Rp.a[1]);c.translate(ch.x,ch.y);c.scale(k,k);c.translate(-q[0],-q[1]);
 if(extra)extra(c);
 c.drawImage(img,info.x,info.y);c.restore();
}

function personagem(c,ch,pose){
 const S=fk(ch,pose),P=ch.recorte.P;
 if(pose.sentado>.01){const y=S.quadril.a[1]+10;c.globalAlpha=Math.min(1,pose.sentado*1.4);c.fillStyle='#6b4b33';c.strokeStyle=CONT;c.lineWidth=4;
  c.fillRect(ch.x-190,y,380,26);c.strokeRect(ch.x-190,y,380,26);c.fillRect(ch.x-175,y+26,22,1000-y-26);c.fillRect(ch.x+153,y+26,22,1000-y-26);c.globalAlpha=1}
 c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.ellipse(S.quadril.a[0],1003,150,16,0,0,7);c.fill();
 for(const n of ORDEM){
  if(n==='CABECA'){const q=qualCabeca(pose,P.cabecas),inf=P.cabecas[q.n],cx=P.cabeca.centro[0];
   peca(c,ch,S,'cabeca',ch.recorte.cab[q.n],inf,q.vira?(cc=>{cc.translate(cx,0);cc.scale(-1,1);cc.translate(-cx,0)}):null);continue}
  if(n==='maoE'||n==='maoD'){const l=n.slice(-1);let f=pose['forma'+l];if(pose.controle&&(pose.controle==='ambas'||l==='E')&&f==='punho')f='segura';
   if(f&&f!=='relaxada'&&maoPronta(c,ch,S,l,f))continue}
  peca(c,ch,S,n,ch.recorte.img[n],P.pecas[n]);
 }
 if(pose.controle){const pal=l=>add(S['mao'+l].a,dir(S['mao'+l].w),S['mao'+l].len*.45);
  const p=pose.controle==='ambas'?[(pal('E')[0]+pal('D')[0])/2,(pal('E')[1]+pal('D')[1])/2]:pal('E');
  c.fillStyle='#1d1f24';c.strokeStyle=CONT;c.lineWidth=3;c.beginPath();c.roundRect(p[0]-42,p[1]-16,84,30,12);c.fill();c.stroke();
  c.fillStyle='#4fc3f7';c.beginPath();c.arc(p[0]+18,p[1]-2,4,0,7);c.fill()}
 return S;
}
G.PELE={prepara,pronta,personagem};
})(window);
