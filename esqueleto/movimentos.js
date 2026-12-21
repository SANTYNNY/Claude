/* ================= TESTE DE MOVIMENTOS =================
   16 movimentos tirados do vídeo de referência do usuário (ref = tempo no vídeo dele).
   Cada troca de pose usa uma curva V (cerebro/3-movimento/09-curvas-de-movimento.md):
   troca de pose V10 · chegada/reação V04 · olhar V07 · ciclos V06. */
(function(G){
const {resolve,mistura,ATRASO,cl}=G.ESQ;
const CV=G.VEL_CURVAS;

const CH={
 A:{x:1000,y:630,cor:{camisa:'#4a78c8',calca:'#2c3e66'},pele:'#e9c9a8',fase:0},
 B:{x:1420,y:630,cor:{camisa:'#c8574a',calca:'#663030'},pele:'#e2bd98',fase:1.7}};
/* com ?pele=<nome>, o personagem A recebe o esqueleto medido na imagem dele */
const PELE=G.PELE_NOME&&G.PECAS&&G.PECAS[G.PELE_NOME];
const CORPO=PELE&&G.CORPO_DESENHADO&&G.CORPO;
if(CORPO){const y=1000-CORPO.SOLA;Object.assign(CH.A,CORPO.rig(1000,y),{y})}
else if(PELE){const k=820/(PELE.sola_y-PELE.juntas.cabecaTopo[1]),q=PELE.juntas.quadril,y=1000-(PELE.sola_y-q[1])*k;Object.assign(CH.A,G.ESQ.montaRig(PELE,k,1000,y),{y})}
const K={A:[],B:[]},FALA={A:[],B:[]},BLOCOS=[];
/* espelho: um gesto feito por B vira o mesmo gesto feito por A (troca lados e sinais) */
const tl=n=>n.replace(/E$/,'#').replace(/D$/,'E').replace(/#$/,'D');
function espelha(p){
 const o=JSON.parse(JSON.stringify(p));
 if(p.d){o.d={};for(const n in p.d)o.d[/[ED]$/.test(n)?tl(n):n]=-p.d[n]}
 if(p.s){o.s={};for(const n in p.s)o.s[/[ED]$/.test(n)?tl(n):n]=p.s[n]}
 if(p.ik){o.ik={};for(const l in p.ik){const a=Object.assign({},p.ik[l]);a.alvo=/[ED]$/.test(a.alvo)?tl(a.alvo):a.alvo;if(a.dx!=null)a.dx=-a.dx;if(a.maoW!=null)a.maoW=-a.maoW;o.ik[tl(l)]=a}}
 if('formaE'in p||'formaD'in p){o.formaE=p.formaD;o.formaD=p.formaE}
 for(const k of['giro','olhar','dx'])if(k in p)o[k]=-p[k];
 return o;
}
let TROCA=false;
const outro=c=>c==='A'?'B':'A';
const vai=(c,t,pose,curva='V10',dur=.27)=>{if(TROCA){c=outro(c);pose=espelha(pose)}K[c].push({t,pose,curva,dur})};
const fala=(c,a,b)=>FALA[TROCA?outro(c):c].push([a,b]);
const m=(...ps)=>{const o={d:{},s:{},ik:{}};ps.forEach(p=>{for(const k in p){if(k==='d'||k==='s'||k==='ik')Object.assign(o[k],p[k]);else o[k]=p[k]}});return o};

let t=0;
function bloco(titulo,ref,curvas,len,fn,troca){BLOCOS.push({t0:t,t1:t+len,n:BLOCOS.length+1,titulo,ref,curvas});TROCA=!!(troca&&PELE);fn(t,len);TROCA=false;t+=len}

const N={};
const coxa=c=>(CH[c].by?CH[c].by.coxaE.len:190);
const SENT={s:{coxaE:PELE&&!CORPO?.6:.32,coxaD:PELE&&!CORPO?.6:.32},d:{coxaE:-30,coxaD:30,canelaE:30,canelaD:-30},sentado:1};
const sent=c=>m(SENT,{dy:coxa(c)*(PELE&&!CORPO&&c==='A'?.42:.68)});
const JOGA={ik:{E:{alvo:'colo',dx:-30,dy:-62,cot:'fora',maoW:118},D:{alvo:'colo',dx:30,dy:-62,cot:'fora',maoW:-118}},formaE:'punho',formaD:'punho',controle:'ambas'};

vai('A',0,N);vai('B',0,N);

bloco('Parado: respirar e piscar','00:07','V06 respiração · piscar seco',2.6,()=>{});

bloco('Cabeça baixa, triste','00:07','V04 chegada lenta',3.4,(t0,L)=>{
 const P=m({acena:.9,sobr:-1,boca:'triste',olharY:.7,d:{cabeca:-4,bracoE:3,bracoD:-3,peito:-2}});
 vai('A',t0+.1,P,'V04',.75);vai('B',t0+.4,m(P,{d:{cabeca:5}}),'V04',.75);
 vai('A',t0+L-.6,N,'V07',.5);vai('B',t0+L-.5,N,'V07',.5)});

bloco('Mão na testa','00:09','V04 mão chega · V07 volta',3.4,(t0,L)=>{
 vai('B',t0+.1,m({ik:{D:{alvo:'testa',dx:8,dy:-4,cot:'fora',maoW:-100}},formaD:'aberta',olhos:'fechados',sobr:-1,boca:'triste',acena:.35,d:{cabeca:7}}),'V04',.55);
 vai('B',t0+L-.6,N,'V07',.5)},true);

bloco('Puxa a camisa / mão na boca','00:09','V04',3.2,(t0,L)=>{
 vai('A',t0+.1,m({ik:{D:{alvo:'boca',dx:4,dy:16,cot:'baixo',maoW:180}},formaD:'punho',sobr:-.8,olhar:.3,acena:.2}),'V04',.5);
 vai('A',t0+L-.6,N,'V07',.5)});

bloco('Olhar para o lado','00:12','V07 olhar',3.4,(t0,L)=>{
 vai('A',t0+.1,m({giro:.85,olhar:.9,sobr:-.3,d:{cabeca:-4}}),'V07',.6);
 vai('A',t0+1.6,m({giro:.25,olhar:.2,sobr:-.5,acena:.3}),'V07',.55);
 vai('B',t0+.5,m({giro:-.5,olhar:-.8}),'V07',.6);
 vai('A',t0+L-.6,N,'V07',.5);vai('B',t0+L-.6,N,'V07',.5)});

bloco('Braço aberto mostrando o lado','00:16','V04 braço · V10 batida',3.6,(t0,L)=>{
 const P=m({ik:{E:{alvo:'ombroE',dx:-215,dy:110,cot:'baixo',maoW:-70}},formaE:'aberta',giro:-.4,olhar:-.5,sobr:-.4});
 vai('A',t0+.1,P,'V04',.5);
 vai('A',t0+1.3,m(P,{ik:{E:{alvo:'ombroE',dx:-200,dy:70,cot:'baixo',maoW:-80}}}),'V10',.27);
 vai('A',t0+1.9,P,'V10',.27);
 fala('A',t0+.3,t0+L-.7);vai('A',t0+L-.6,N,'V07',.5)});

bloco('Falar gesticulando','00:21','V10 batidas de gesto · V07 olhar',3.8,(t0,L)=>{
 const g1=m({ik:{D:{alvo:'peito',dx:95,dy:60,cot:'baixo',maoW:150}},formaD:'aberta',giro:-.45,olhar:-.6,ergue:.4});
 const g2=m(g1,{ik:{D:{alvo:'peito',dx:70,dy:15,cot:'baixo',maoW:172}}});
 vai('B',t0+.1,g1,'V04',.45);
 for(let i=0,tt=t0+.75;tt<t0+L-.9;i++,tt+=.55)vai('B',tt,i%2?g1:g2,'V10',.27);
 fala('B',t0+.2,t0+L-.7);
 vai('A',t0+.3,m({giro:.6,olhar:.8}),'V07',.6);
 vai('B',t0+L-.6,N,'V07',.5);vai('A',t0+L-.5,N,'V07',.5)},true);

bloco('Tapar a boca do outro','00:28','V05 passo · V04 mão · V04 reação',4,(t0,L)=>{
 vai('A',t0+.1,m({dx:PELE?140:105,d:{quadril:-8,coxaE:6,coxaD:-8},giro:.7,olhar:.8,boca:'sorri',ik:{D:{alvo:'B.boca',dx:-4,dy:4,cot:'baixo',maoW:85}},formaD:'aberta'}),'V05',.6);
 vai('B',t0+.55,m({giro:-.5,olhar:-.9,olhos:'arregalados',ergue:1,sobr:-.3,dx:PELE?-35:0,d:{quadril:PELE?9:6}}),'V04',.4);
 vai('A',t0+L-.7,N,'V05',.55);vai('B',t0+L-.6,N,'V07',.5)});

bloco('Apontar','00:43','V10 antecipação · V04 aponta',3.4,(t0,L)=>{
 vai('A',t0+.1,m({ik:{D:{alvo:'peito',dx:40,dy:25,cot:'baixo',maoW:160}},formaD:'punho',d:{peito:3}}),'V10',.22);
 vai('A',t0+.38,m({ik:{D:{alvo:'ombroD',dx:205,dy:-35,cot:'baixo',maoW:100}},formaD:'aponta',giro:.3,ergue:.5,sobr:.2}),'V04',.45);
 fala('A',t0+.5,t0+L-.8);vai('A',t0+L-.6,N,'V07',.5)});

bloco('Mãos juntas na frente','00:46','V04',3,(t0,L)=>{
 vai('B',t0+.1,m({ik:{E:{alvo:'barriga',dx:-12,dy:20,cot:'fora',maoW:110},D:{alvo:'barriga',dx:12,dy:20,cot:'fora',maoW:-110}},formaE:'punho',formaD:'punho',boca:'sorri',giro:-.2,acena:.2}),'V04',.5);
 vai('B',t0+L-.6,N,'V07',.5)},true);

bloco('Sentar e jogar videogame','00:54','V04 senta · V06 ciclo dos dedos · V10 inclina',4.8,(t0,L)=>{
 const PA=m(sent('A'),JOGA,{olharY:-.4}),PB=m(sent('B'),JOGA,{olharY:-.4});
 vai('A',t0+.1,PA,'V04',.7);vai('B',t0+.3,PB,'V04',.7);
 vai('A',t0+1.7,m(PA,{d:{quadril:6,cabeca:5},boca:'o',olhos:'arregalados'}),'V10',.27);
 vai('A',t0+2.6,PA,'V10',.27);
 vai('B',t0+2.2,m(PB,{d:{quadril:-6,cabeca:-6},sobr:.6}),'V10',.27);
 vai('B',t0+3.1,PB,'V10',.27)});

bloco('Polegar para o lado','01:07','V10 pose · V04 levanta',3.8,(t0,L)=>{
 const PA=m(sent('A'),JOGA,{ik:{D:{alvo:'ombroD',dx:85,dy:60,cot:'baixo',maoW:90}},formaD:'polegar',controle:'E',giro:-.3,olhar:-.3,boca:'sorri'});
 vai('A',t0+.1,PA,'V10',.27);
 vai('B',t0+.5,m(sent('B'),JOGA,{olhar:-.8,giro:-.15,boca:'sorri'}),'V07',.5);
 fala('A',t0+.4,t0+1.9);
 vai('A',t0+L-.85,N,'V04',.7);vai('B',t0+L-.7,N,'V04',.7)});

bloco('Cochichar','01:18','V04',3.2,(t0,L)=>{
 vai('A',t0+.1,m({d:{quadril:-7},giro:.7,olhar:.9,sobr:.45,ik:{D:{alvo:'boca',dx:44,dy:6,cot:'baixo',maoW:178}},formaD:'aberta'}),'V04',.5);
 vai('B',t0+.4,m({giro:-.25,olhar:-.9,ergue:.6}),'V07',.5);
 fala('A',t0+.5,t0+L-.3)});

bloco('Pedir silêncio (shh)','01:19','V10 troca seca',2.8,(t0,L)=>{
 vai('B',t0+.05,m({ik:{E:{alvo:'boca',dx:-2,dy:30,cot:'baixo',maoW:180}},formaE:'dedo',ergue:.7,olhar:-.6,giro:-.2}),'V10',.27);
 vai('A',t0+.35,m({giro:.6,olhar:.8,boca:'o',olhos:'arregalados',ergue:.8}),'V04',.4)},true);

bloco('Dedo levantado: "espera aí"','01:21','V10 · V10 balanço do dedo',3.4,(t0,L)=>{
 const P=m({ik:{E:{alvo:'ombroE',dx:-10,dy:-120,cot:'baixo',maoW:180}},formaE:'dedo',giro:-.5,olhar:-.6,ergue:.8,sobr:-.2});
 vai('B',t0+.05,P,'V10',.27);
 [.6,.9,1.2,1.5].forEach((d,i)=>vai('B',t0+d,m(P,{ik:{E:{alvo:'ombroE',dx:-10,dy:-120,cot:'baixo',maoW:i%2?180:166}}}),'V10',.22));
 fala('B',t0+.2,t0+L-.6);
 vai('A',t0+.1,m({giro:.55,olhar:.8,boca:'neutra',sobr:-.3}),'V07',.5);
 vai('B',t0+L-.55,N,'V07',.5);vai('A',t0+L-.5,N,'V07',.5)},true);

bloco('Alongar','01:24','V04 · V07 volta',3.8,(t0,L)=>{
 vai('A',t0+.1,m({ik:{D:{alvo:'ombroE',dx:30,dy:40,cot:'baixo',maoW:-90},E:{alvo:'cotoveloD',dx:0,dy:4,cot:'baixo',maoW:80}},formaD:'aberta',formaE:'punho',giro:.3,olharY:-.6,boca:'o'}),'V04',.6);
 vai('B',t0+.3,m({ik:{E:{alvo:'cabecaTopo',dx:70,dy:-55,cot:'cima',maoW:120}},formaE:'aberta',d:{quadril:-10,tronco:-6,cabeca:-6},olharY:-.8,olhar:-.4,boca:'o'}),'V04',.7);
 vai('A',t0+L-.7,N,'V07',.55);vai('B',t0+L-.6,N,'V07',.55)},true);

bloco('Fim','—','',1.2,()=>{});
const DURACAO=t;

/* ---------- avaliação ---------- */
const memo={A:{},B:{}};
function bruto(id,tt,mundo){
 const ks=K[id];let i=0;for(let j=0;j<ks.length;j++)if(ks[j].t<=tt)i=j;
 const k=ks[i],to=resolve(CH[id],k.pose,mundo);
 if(i===0)return to;
 if(!memo[id][i])memo[id][i]=bruto(id,k.t-1e-4,mundo);
 const from=memo[id][i],f=CV[k.curva].f;
 const uf=n=>f(cl((tt-k.t-(ATRASO[n]||0)*k.dur)/k.dur));
 const o=mistura(from,to,uf);
 /* mão com alvo: a palma anda em linha (pela frente do corpo) e o braço segue por IK */
 for(const l of['E','D']){const a=to.ik?.[l]||from.ik?.[l];if(!a)continue;
  const u=uf('ante'+l);if(u<=0||u>=1)continue;
  const pf=palma(CH[id],from,l),pt=palma(CH[id],to,l);
  const p=[pf.p[0]+(pt.p[0]-pf.p[0])*u,pf.p[1]+(pt.p[1]-pf.p[1])*u],w=pf.w+G.ESQ.dAng(pf.w,pt.w)*u;
  G.ESQ.ik(G.ESQ.fk(CH[id],o),o,l,{abs:p,maoW:w,cot:a.cot},mundo)}
 return o;
}
function palma(ch,pose,l){const S=G.ESQ.fk(ch,pose),m=S['mao'+l];return {p:G.ESQ.add(m.a,G.ESQ.dir(m.w),m.len*.5),w:m.w}}
function camadas(id,p,tt){
 const ch=CH[id],ph=ch.fase;
 /* respiração: ciclo V06 (seno) */
 const r=Math.sin(2*Math.PI*(tt+ph)/3.4);
 p.d.peito=(p.d.peito||0)+r*.9;p.d.cabeca=(p.d.cabeca||0)-r*.6;p.dy+= -r*1.6;
 if(!p.ik?.E)p.d.bracoE=(p.d.bracoE||0)-r*1.2;if(!p.ik?.D)p.d.bracoD=(p.d.bracoD||0)+r*1.2;
 /* dedos no controle: ciclo V06 rápido */
 if(p.controle){const j=Math.sin(2*Math.PI*tt/.42+ph);p.d.maoE=(p.d.maoE||0)+j*4;if(p.controle==='ambas')p.d.maoD=(p.d.maoD||0)-j*4}
 /* fala: boca em 3 formas, troca seca a cada 3 quadros */
 for(const [a,b] of FALA[id])if(tt>=a&&tt<=b){const q=Math.floor(tt*10);const seq=[2,1,0,2,3,1,2,0,1,3,1,0];p.boca='fala';p.abre=seq[(q+Math.round(ph*3))%seq.length];
  p.acena=(p.acena||0)+.06*Math.sin(tt*7)}
 /* piscar: seco, 3 quadros */
 const per=3.1+ph*.4,u=((tt+ph*1.3)%per);if(u<.1&&p.olhos==='abertos')p.olhos='piscando';
 return p;
}
let ultimo={};
function estado(tt){
 const mundo=Object.assign({},ultimo),out={};
 for(const id of['B','A']){const p=camadas(id,bruto(id,tt,mundo),tt);out[id]=mundo[id]={pose:p,S:G.ESQ.fk(CH[id],p)}}
 ultimo=out;return out;
}
G.MOV={CH,K,BLOCOS,DURACAO,estado};
})(window);
