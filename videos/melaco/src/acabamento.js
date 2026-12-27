/* ================= ACABAMENTO DE IMAGEM (07-paleta D2: bloom forte nas luzes; E: granulado sutil) =================
   Feito sobre o quadro já renderizado (não muda o tom do 3D): brilho extraído em 1/6 da resolução,
   desfocado e somado em "screen"; granulado de filme por cima. Tudo determinístico por quadro. */
const bloomA=document.getElementById('bloomA'),bloomB=document.getElementById('bloomB'),grao=document.getElementById('grao');
const bctx=bloomA.getContext('2d',{willReadFrequently:true}),bctxB=bloomB.getContext('2d'),gctx=grao.getContext('2d');
let posN=0;const gs={v:12345};const gr=()=>(gs.v=(gs.v*16807)%2147483647)/2147483647;
const BLOOM={lim:170,ganho:1.4};
function posFx(){const W=R.domElement.width,H=R.domElement.height;if(!W)return;const bw=Math.round(W/6),bh=Math.round(H/6);
 if(bloomA.width!==bw){bloomA.width=bloomB.width=bw;bloomA.height=bloomB.height=bh}
 bctx.drawImage(R.domElement,0,0,bw,bh);const im=bctx.getImageData(0,0,bw,bh),d=im.data,L=BLOOM.lim,k=BLOOM.ganho/(255-L);
 for(let i=0;i<d.length;i+=4){const m=Math.max(d[i],d[i+1],d[i+2]);const q=(d[i]-d[i+2]-20)/45;const f=m>L&&q>0?(m-L)*k*Math.min(1,q):0;d[i]*=f;d[i+1]*=f;d[i+2]*=f;d[i+3]=255}   /* só luz quente (lampião, farol, janela, sol): a cabeça branca não brilha */
 bctx.putImageData(im,0,0);bctxB.drawImage(bloomA,0,0);
 /* granulado: muda a cada quadro, bem leve */
 posN++;if(grao.width!==240){grao.width=240;grao.height=426}const gi=gctx.createImageData(240,426),q=gi.data;gs.v=(posN*7919)%2147483646+1;
 for(let i=0;i<q.length;i+=4){const v=gr()*255;q[i]=q[i+1]=q[i+2]=v;q[i+3]=255}gctx.putImageData(gi,0,0)}
