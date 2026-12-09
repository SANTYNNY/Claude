/* ================= CURVAS DE VELOCIDADE V01–V17 (cerebro/3-movimento/09-curvas-de-movimento.md) =================
   Cada curva é definida pelo GRÁFICO DE VELOCIDADE estudado (velocidade × tempo, de 0 a 1).
   A posição é a integral da velocidade, normalizada para ir de 0 a 1 (tabela de 2048 pontos).
   Uso: CV.V02.f(u) devolve a posição (0→1) para o tempo normalizado u (0→1).
   Funciona no navegador (motor) e no node (folha de conferência). */
(function(G){
const lor=(t,c,w)=>1/(1+((t-c)/w)**2), gau=(t,c,w)=>Math.exp(-(((t-c)/w)**2)), c01=x=>Math.max(0,Math.min(1,x));
/* pico assimétrico: largura à esquerda (subida) e à direita (descida) */
const ap=(t,c,wl,wr,k=lor)=>t<c?k(t,c,wl):k(t,c,wr);
/* velocidade que começa e termina parada: tira a linha de base para v(0)=v(1)=0 */
const zero=v=>{const a=v(0),b=v(1);return t=>Math.max(0,v(t)-((1-t)*a+t*b))};
const VEL={
 V01:{n:'Pico agudo',v:zero(t=>lor(t,.5,.035))},
 V02:{n:'Pico',v:zero(t=>lor(t,.5,.1))},
 V03:{n:'Arranque tardio',v:zero(t=>ap(t,.86,.14,.035))},
 V04:{n:'Freio longo',v:zero(t=>ap(t,.22,.06,.16))},
 V05:{n:'Sino assimétrico',v:t=>t<.33?Math.sin(Math.PI/2*t/.33):.5+.5*Math.cos(Math.PI*(t-.33)/.67)},
 V06:{n:'Seno',v:t=>Math.sin(Math.PI*t)},
 V07:{n:'Chegada macia',v:zero(t=>t<.26?gau(t,.26,.1):lor(t,.26,.15))},
 V08:{n:'Acelera até o impacto',v:t=>t},
 V09:{n:'Sai embalado',v:t=>1-t*t},
 V10:{n:'Estalo',v:t=>Math.exp(-6*t)},
 V11:{n:'Estalo que passa e volta',v:t=>(1-t)**2-.13*gau(t,.88,.075)},
 V12:{n:'Constante',v:t=>1},
 V13:{n:'Avança e respira',v:zero(t=>gau(t,.29,.13)+gau(t,.62,.115))},
 V14:{n:'Dois estalos',v:zero(t=>lor(t,.27,.035)+lor(t,.72,.035))},
 V15:{n:'Três estalos',v:zero(t=>lor(t,.17,.02)+lor(t,.5,.02)+lor(t,.83,.02))},
 V16:{n:'Dois estalos com pausa longa',v:zero(t=>lor(t,.21,.022)+lor(t,.79,.022))},
 V17:{n:'Chega e assenta',v:zero(t=>lor(t,.28,.05)+.1*gau(t,.7,.1))}};
const N=2048;
function tabela(v){const P=new Float64Array(N+1);let s=0;P[0]=0;for(let i=1;i<=N;i++){s+=(v((i-1)/N)+v(i/N))/2;P[i]=s}for(let i=0;i<=N;i++)P[i]/=s;
 const f=u=>{if(u<=0)return 0;if(u>=1)return 1;const x=u*N,i=Math.floor(x);return P[i]+(P[i+1]-P[i])*(x-i)};return f}
const CVN={};Object.entries(VEL).forEach(([k,o])=>{CVN[k]={n:k+' '+o.n,f:tabela(o.v),vel:o.v}});
G.VEL_CURVAS=CVN;
/* no motor: as curvas antigas passam a usar as curvas estudadas (todo movimento usa V01–V17) */
G.aplicaCurvas=CV=>{const map={chicote:'V01',pico:'V02',arranque:'V03',freio:'V04',geo:'V05',easy:'V06',linear:'V12',pico_suave:'V07',suave:'V07',
  estalo:'V10',estalo_vivo:'V17',passa:'V11',passa_curto:'V11',mola:'V11',quique:'V08',antecipa:'V03',respira:'V13',dois:'V14',deriva:'V17'};
 Object.assign(CV,CVN);Object.entries(map).forEach(([a,b])=>{CV[a]={n:CVN[b].n,f:CVN[b].f,de:b}});return CV};
})(typeof window!=='undefined'?window:globalThis);
if(typeof module!=='undefined')module.exports=globalThis.VEL_CURVAS;
