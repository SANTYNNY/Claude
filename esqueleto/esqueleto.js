/* ================= ESQUELETO 2D (rig de recorte) =================
   Um boneco de ossos que depois recebe as peças recortadas da imagem do personagem.
   - Ângulos em graus. Direção 0 = para baixo, 90 = para a direita da tela, 180 = para cima.
   - E = lado esquerdo da TELA, D = lado direito da TELA.
   - Pose = desvios (graus) de cada osso + extras (rosto, mãos, IK).
   - IK: a pose pode pedir "mão em tal ponto" (testa, boca, boca do outro...) e o
     esqueleto calcula ombro e cotovelo sozinho. Assim o mesmo gesto serve para
     qualquer personagem, de qualquer tamanho.
   Todo movimento passa por uma curva V01–V17 (curvas.js). */
(function(G){
const R=Math.PI/180;
const dir=w=>[Math.sin(w*R),Math.cos(w*R)];
const xax=w=>[Math.cos(w*R),-Math.sin(w*R)];
const add=(p,v,k=1)=>[p[0]+v[0]*k,p[1]+v[1]*k];
const angOf=(dx,dy)=>Math.atan2(dx,dy)/R;
const dAng=(a,b)=>{let d=(b-a)%360;if(d>180)d-=360;if(d<-180)d+=360;return d};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));

/* ossos: p = pai, at = [x lateral, y ao longo do pai], rest = ângulo de repouso no mundo */
const OSSOS=[
 {n:'quadril',p:null,len:0,rest:180},
 {n:'tronco',p:'quadril',at:[0,0],len:140,rest:180},
 {n:'peito',p:'tronco',at:[0,140],len:115,rest:180},
 {n:'pescoco',p:'peito',at:[0,115],len:32,rest:180},
 {n:'cabeca',p:'pescoco',at:[0,32],len:150,rest:180},
 {n:'coxaE',p:'quadril',at:[44,-6],len:190,rest:-4},
 {n:'canelaE',p:'coxaE',at:[0,190],len:180,rest:-2},
 {n:'peE',p:'canelaE',at:[0,180],len:46,rest:-82},
 {n:'coxaD',p:'quadril',at:[-44,-6],len:190,rest:4},
 {n:'canelaD',p:'coxaD',at:[0,190],len:180,rest:2},
 {n:'peD',p:'canelaD',at:[0,180],len:46,rest:82},
 {n:'bracoE',p:'peito',at:[84,100],len:135,rest:-7},
 {n:'anteE',p:'bracoE',at:[0,135],len:125,rest:-3},
 {n:'maoE',p:'anteE',at:[0,125],len:36,rest:0},
 {n:'bracoD',p:'peito',at:[-84,100],len:135,rest:7},
 {n:'anteD',p:'bracoD',at:[0,135],len:125,rest:3},
 {n:'maoD',p:'anteD',at:[0,125],len:36,rest:0}];
const BY={};OSSOS.forEach(o=>BY[o.n]=o);
const RAIO=72; /* raio da cabeça */

/* atraso de cada osso (fração da duração): ação sobreposta, a ponta chega depois */
const ATRASO={peito:.03,pescoco:.06,cabeca:.12,anteE:.08,maoE:.18,anteD:.08,maoD:.18,canelaE:.06,peE:.12,canelaD:.06,peD:.12};

/* pose neutra: todos os campos existem aqui */
const NEUTRA={d:{},dx:0,dy:0,s:{},giro:0,acena:0,olhar:0,olharY:0,sobr:0,ergue:0,
 olhos:'abertos',boca:'neutra',abre:0,formaE:'relaxada',formaD:'relaxada',ik:{},sentado:0,controle:''};

function fk(ch,pose){
 const S={};const d=pose.d||{},s=pose.s||{};
 for(const o of OSSOS){
  const len=o.len*(s[o.n]??1);
  if(!o.p){const w=o.rest+(d[o.n]||0);S[o.n]={a:[ch.x+pose.dx,ch.y+pose.dy],w,len};S[o.n].b=S[o.n].a;continue}
  const P=S[o.p],w=P.w+(o.rest-BY[o.p].rest)+(d[o.n]||0);
  const oy=BY[o.p].len>0?P.len*(o.at[1]/BY[o.p].len):o.at[1];
  const a=add(add(P.a,dir(P.w),oy),xax(P.w),o.at[0]);
  S[o.n]={a,w,len,b:add(a,dir(w),len)};
 }
 return S;
}
/* pontos de apoio para IK e para o desenho */
function ancora(S,pose,nome){
 const c=S.cabeca,cen=add(c.a,dir(c.w),75*(pose.s?.cabeca??1)),up=dir(c.w),lx=xax(c.w);
 const gx=-(pose.giro||0)*26; /* lx aponta para a esquerda da tela quando a cabeça está de pé */
 const gy=(pose.acena||0)*16; /* cabeça baixa: o rosto desce */
 const f=(u,x=0)=>add(add(cen,up,u*RAIO-gy),lx,x+gx);
 switch(nome){
  case 'cabecaCentro':return cen;
  case 'testa':return f(.5);
  case 'olhos':return f(.08);
  case 'boca':return f(-.48);
  case 'queixo':return f(-.85);
  case 'cabecaTopo':return add(cen,up,RAIO*1.05);
  case 'peito':return add(S.peito.a,dir(S.peito.w),70);
  case 'barriga':return add(S.tronco.a,dir(S.tronco.w),55);
  case 'colo':return add(S.quadril.a,[0,-10]);
  case 'ombroE':return S.bracoE.a;case 'ombroD':return S.bracoD.a;
  case 'cotoveloE':return S.anteE.a;case 'cotoveloD':return S.anteD.a;
  case 'quadril':return S.quadril.a;
 }
 return cen;
}
/* IK de dois ossos: palma da mão no alvo */
function ik(S,pose,lado,alvo,mundo){
 const br=S['braco'+lado],an=S['ante'+lado],mao=S['mao'+lado];
 let T;
 if(alvo.alvo.includes('.')){const [id,nm]=alvo.alvo.split('.');const o=mundo[id];T=o?ancora(o.S,o.pose,nm):ancora(S,pose,'peito')}
 else T=ancora(S,pose,alvo.alvo);
 T=add(T,[alvo.dx||0,alvo.dy||0]);
 const Sh=br.a,L1=br.len,L2=an.len;
 const wm=alvo.maoW??angOf(T[0]-Sh[0],T[1]-Sh[1]);
 const W=add(T,dir(wm),-mao.len*.5); /* pulso */
 let dx=W[0]-Sh[0],dy=W[1]-Sh[1],dd=Math.hypot(dx,dy);dd=cl(dd,Math.abs(L1-L2)+1,L1+L2-.5);
 const a=angOf(dx,dy),al=Math.acos(cl((L1*L1+dd*dd-L2*L2)/(2*L1*dd),-1,1))/R;
 const lad=lado==='E'?-1:1;
 const pref={fora:[lad,.35],baixo:[lad*.3,1],dentro:[-lad,.3],cima:[lad*.4,-1]}[alvo.cot||'fora'];
 let best=null;
 for(const sg of[1,-1]){const w1=a+sg*al,E=add(Sh,dir(w1),L1),sc=(E[0]-Sh[0])*pref[0]+(E[1]-Sh[1])*pref[1];if(!best||sc>best.sc)best={w1,E,sc}}
 const W2=add(Sh,[dx,dy].map(v=>v/Math.hypot(dx,dy)*dd));
 const w2=angOf(W2[0]-best.E[0],W2[1]-best.E[1]);
 const pai=S.peito.w;
 pose.d['braco'+lado]=dAng(pai+(BY['braco'+lado].rest-BY.peito.rest),best.w1);
 pose.d['ante'+lado]=dAng(best.w1+(BY['ante'+lado].rest-BY['braco'+lado].rest),w2);
 pose.d['mao'+lado]=dAng(w2+(BY['mao'+lado].rest-BY['ante'+lado].rest),wm);
}
/* pose final em ângulos (resolve o IK) */
function resolve(ch,p,mundo){
 const pose=JSON.parse(JSON.stringify(Object.assign({},NEUTRA,p)));pose.d=pose.d||{};
 for(const lado of['E','D']){if(pose.ik&&pose.ik[lado]){const S=fk(ch,pose);ik(S,pose,lado,pose.ik[lado],mundo)}}
 /* segundo passo: um braço pode apontar para o cotovelo do outro */
 for(const lado of['E','D']){if(pose.ik&&pose.ik[lado]&&String(pose.ik[lado].alvo).startsWith('cotovelo')){const S=fk(ch,pose);ik(S,pose,lado,pose.ik[lado],mundo)}}
 return pose;
}
const NUM=['dx','dy','giro','acena','olhar','olharY','sobr','ergue','abre','sentado'];
function mistura(A,B,uf){
 const u=uf('');const o=Object.assign({},B);o.d={};o.s={};
 const nomes=new Set([...Object.keys(A.d),...Object.keys(B.d)]);
 nomes.forEach(n=>{const a=A.d[n]||0,b=B.d[n]||0;o.d[n]=a+dAng(a,b)*uf(n)});
 const ns=new Set([...Object.keys(A.s||{}),...Object.keys(B.s||{})]);
 ns.forEach(n=>{const a=A.s?.[n]??1,b=B.s?.[n]??1;o.s[n]=a+(b-a)*uf(n)});
 NUM.forEach(k=>{const bo=k==='giro'||k==='acena'||k==='olhar'||k==='olharY'?uf('cabeca'):u;o[k]=A[k]+(B[k]-A[k])*bo});
 return o;
}
G.ESQ={OSSOS,BY,RAIO,ATRASO,NEUTRA,fk,ancora,resolve,mistura,dir,xax,add,dAng,cl,R};
})(typeof window!=='undefined'?window:globalThis);
