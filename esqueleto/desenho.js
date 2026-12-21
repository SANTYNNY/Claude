/* ================= DESENHO DO ESQUELETO DE TESTE =================
   Desenha o boneco só com ossos e volumes simples (sem arte), para aprovar o movimento.
   Depois, cada osso recebe a peça recortada da imagem do personagem (mesmo pivô). */
(function(G){
const {fk,ancora,dir,xax,add,R,RAIO}=G.ESQ;
const CONT='#231819';

function capsula(c,a,b,w,cor){c.lineCap='round';c.strokeStyle=CONT;c.lineWidth=w+7;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
 c.strokeStyle=cor;c.lineWidth=w;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
function osso(c,a,b){c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=2.5;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
function junta(c,p,r=6){c.fillStyle='#ffb347';c.strokeStyle=CONT;c.lineWidth=2;c.beginPath();c.arc(p[0],p[1],r,0,7);c.fill();c.stroke()}

function mao(c,S,lado,forma,cor){
 const m=S['mao'+lado],w=m.w,p=add(m.a,dir(w),18),d=dir(w);
 const dedo=(ang,len,lw)=>{const e=add(p,dir(w+ang),len);capsula(c,add(p,dir(w+ang),8),e,lw,cor)};
 if(forma==='aberta'){[-34,-12,10,32].forEach(a=>dedo(a,30,8));dedo(lado==='E'?75:-75,22,8)}
 if(forma==='aponta'||forma==='dedo')dedo(0,40,9);
 if(forma==='polegar')dedo(0,30,11);
 const r=forma==='punho'||forma==='aponta'||forma==='dedo'||forma==='polegar'?17:19;
 c.fillStyle=forma==='punho'?shade(cor):cor;c.strokeStyle=CONT;c.lineWidth=3.5;c.beginPath();c.arc(p[0],p[1],r,0,7);c.fill();c.stroke();
 return p;
}
function shade(h){const n=parseInt(h.slice(1),16),f=.78;return'#'+[16,8,0].map(s=>Math.round(((n>>s)&255)*f).toString(16).padStart(2,'0')).join('')}

function rosto(c,S,pose,cor,pele){
 const ca=S.cabeca,cen=add(ca.a,dir(ca.w),75),g=pose.giro||0,gx=g*26,gy=(pose.acena||0)*16;
 c.save();c.translate(cen[0],cen[1]);c.rotate(-(ca.w-180)*R);
 /* orelhas: a do lado para onde ele vira some */
 [[-1,1+g],[1,1-g]].forEach(([s,k])=>{k=Math.max(0,Math.min(1.4,k));if(k<.15)return;c.fillStyle=pele;c.strokeStyle=CONT;c.lineWidth=3.5;
  c.beginPath();c.ellipse(s*(RAIO-4)+gx*.4,4+gy*.3,13*k,17,0,0,7);c.fill();c.stroke()});
 c.fillStyle=pele;c.strokeStyle=CONT;c.lineWidth=4.5;c.beginPath();c.ellipse(0,0,RAIO*(1-Math.abs(g)*.06),RAIO*1.06,0,0,7);c.fill();c.stroke();
 /* cruz de referência do rosto (mostra giro e cabeça baixa) */
 c.strokeStyle='rgba(35,24,25,.18)';c.lineWidth=2;c.beginPath();c.ellipse(gx*.5,0,Math.max(4,RAIO*(1-Math.abs(g))*.95),RAIO,0,0,7);c.stroke();
 c.beginPath();c.moveTo(-RAIO,gy-2);c.quadraticCurveTo(gx*1.2,gy+10,RAIO,gy-2);c.stroke();
 const ol=(pose.olhar||0)*5,oy=(pose.olharY||0)*4,er=(pose.ergue||0)*8,sb=pose.sobr||0;
 const esp=24*(1-Math.abs(g)*.35);
 [-1,1].forEach(s=>{const ex=s*esp+gx,ey=-6+gy;
  /* olhos */
  c.fillStyle=CONT;c.strokeStyle=CONT;c.lineWidth=3.5;
  const fech=pose.olhos==='fechados'||pose.olhos==='piscando';
  if(fech){c.beginPath();c.arc(ex,ey-2,8,.15*Math.PI,.85*Math.PI);c.stroke()}
  else if(pose.olhos==='arregalados'){c.fillStyle='#fff';c.beginPath();c.arc(ex,ey,11,0,7);c.fill();c.stroke();c.fillStyle=CONT;c.beginPath();c.arc(ex+ol,ey+oy,5,0,7);c.fill()}
  else{c.beginPath();c.ellipse(ex+ol,ey+oy,5.5,8.5,0,0,7);c.fill()}
  /* sobrancelhas: -1 triste (ponta de dentro sobe), +1 brava */
  const by=ey-22-er;c.lineWidth=5;c.beginPath();c.moveTo(ex+s*13,by);c.lineTo(ex-s*11,by+sb*8);c.stroke();
 });
 /* nariz */
 c.strokeStyle=CONT;c.lineWidth=3.5;c.beginPath();c.moveTo(gx*1.25,10+gy);c.lineTo(gx*1.25+(g>=0?6:-6),24+gy);c.lineTo(gx*1.25,26+gy);c.stroke();
 /* boca: 3 formas para a fala (fechada, meio, aberta) = 3 recortes depois */
 const mx=gx*1.15,my=42+gy;c.lineWidth=4;c.fillStyle='#7a2630';
 const b=pose.boca;
 if(b==='fala'){const a=pose.abre||0;if(a<1){c.beginPath();c.moveTo(mx-12,my);c.lineTo(mx+12,my);c.stroke()}else{const h=a<2?7:a<3?14:10;c.beginPath();c.ellipse(mx,my+h*.3,12,h,0,0,7);c.fill();c.stroke()}}
 else if(b==='triste'){c.beginPath();c.arc(mx,my+12,13,1.2*Math.PI,1.8*Math.PI);c.stroke()}
 else if(b==='sorri'){c.beginPath();c.arc(mx,my-8,15,.2*Math.PI,.8*Math.PI);c.stroke()}
 else if(b==='o'){c.beginPath();c.ellipse(mx,my+2,7,9,0,0,7);c.fill();c.stroke()}
 else{c.beginPath();c.moveTo(mx-12,my);c.lineTo(mx+12,my);c.stroke()}
 c.restore();
}

function personagem(c,ch,pose){
 const S=fk(ch,pose),cor=ch.cor,pele=ch.pele;
 if(pose.sentado>.01){const y=S.quadril.a[1]+14;c.globalAlpha=Math.min(1,pose.sentado*1.4);c.fillStyle='#6b4b33';c.strokeStyle=CONT;c.lineWidth=4;
  c.fillRect(ch.x-190,y,380,26);c.strokeRect(ch.x-190,y,380,26);c.fillRect(ch.x-175,y+26,22,1000-y-26);c.fillRect(ch.x+153,y+26,22,1000-y-26);c.globalAlpha=1}
 /* sombra no chão */
 c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.ellipse(S.quadril.a[0],1003,150,16,0,0,7);c.fill();
 /* pernas */
 for(const l of['E','D']){capsula(c,S['coxa'+l].a,S['coxa'+l].b,44,cor.calca);capsula(c,S['canela'+l].a,S['canela'+l].b,38,cor.calca);
  const p=S['pe'+l];capsula(c,p.a,p.b,24,'#30343c')}
 /* tronco: trapézio quadril → ombros */
 const hE=S.coxaE.a,hD=S.coxaD.a,oE=S.bracoE.a,oD=S.bracoD.a;
 capsula(c,S.pescoco.a,S.pescoco.b,34,pele);
 c.fillStyle=cor.camisa;c.strokeStyle=CONT;c.lineWidth=4.5;c.lineJoin='round';
 c.beginPath();c.moveTo(hE[0]+14,hE[1]+20);c.lineTo(oE[0]+8,oE[1]-12);c.quadraticCurveTo(S.pescoco.a[0],S.pescoco.a[1]-18,oD[0]-8,oD[1]-12);c.lineTo(hD[0]-14,hD[1]+20);c.closePath();c.fill();c.stroke();
 rosto(c,S,pose,cor,pele);
 /* braços na frente */
 const palmas={};
 for(const l of['E','D']){capsula(c,S['braco'+l].a,S['braco'+l].b,36,cor.camisa);capsula(c,S['ante'+l].a,S['ante'+l].b,30,pele);palmas[l]=mao(c,S,l,pose['forma'+l],pele)}
 if(pose.controle){const p=pose.controle==='ambas'?[(palmas.E[0]+palmas.D[0])/2,(palmas.E[1]+palmas.D[1])/2]:palmas.E;
  c.fillStyle='#1d1f24';c.strokeStyle=CONT;c.lineWidth=3;c.beginPath();c.roundRect(p[0]-42,p[1]-16,84,30,12);c.fill();c.stroke();
  c.fillStyle='#4fc3f7';c.beginPath();c.arc(p[0]+18,p[1]-2,4,0,7);c.fill()}
 /* ossos e juntas por cima, para conferir o rig */
 ['tronco','peito','pescoco','coxaE','canelaE','coxaD','canelaD','bracoE','anteE','bracoD','anteD'].forEach(n=>osso(c,S[n].a,S[n].b));
 ['tronco','peito','pescoco','cabeca','coxaE','canelaE','peE','coxaD','canelaD','peD','bracoE','anteE','maoE','bracoD','anteD','maoD'].forEach(n=>junta(c,S[n].a,n==='tronco'?8:5.5));
 return S;
}
G.DESENHO={personagem};
})(window);
