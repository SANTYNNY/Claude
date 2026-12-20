// Molde do cachorro de 4 patas (2-personagens/02-personagens.md, seção "Animais de 4 patas").
// Para usar: cole no src/personagens.js do projeto, marque o cartão com quad:true e ponha no montar.py:
// chars = troca(chars, "c.tr=(c.tr||0)+dt;c.et=(c.et||0)+dt;", "c.tr=(c.tr||0)+dt;c.et=(c.et||0)+dt;if(c.quad){drawDog(g,c,t,dt);return}")
// Precisa de orelhas() e hair() do projeto videos/cachorro-tosa.
/* ===== cachorro de 4 patas (ficha: 2-personagens/fichas/cachorro-4-patas) =====
   vista de lado com a cabeça em 3/4: corpo horizontal (peito fundo, barriga recolhida),
   4 patas com patinha oval (as de trás com jarrete), focinho comprido para a frente, rabo na linha da coluna.
   Lulu: corpo quadrado (comprimento ≈ altura da cernelha), perna ≈ altura do peito, orelha pequena em pé,
   rabo de pluma enrolado sobre as costas. Nada de humano: sem braços, sem mãos, não segura objetos. */
function dogBody(g,cx,cy,rx,ry){g.beginPath();g.moveTo(cx-rx,cy-ry*.1);
 g.bezierCurveTo(cx-rx,cy-ry*1.0,cx+rx*.5,cy-ry*1.12,cx+rx*.95,cy-ry*.5);
 g.bezierCurveTo(cx+rx*1.15,cy+ry*.2,cx+rx*.85,cy+ry*1.1,cx+rx*.35,cy+ry*1.02);
 g.bezierCurveTo(cx,cy+ry*.92,cx-rx*.35,cy+ry*.72,cx-rx*.7,cy+ry*.86);
 g.bezierCurveTo(cx-rx*1.02,cy+ry*.9,cx-rx*1.05,cy+ry*.4,cx-rx,cy-ry*.1);g.closePath()}
function dogLeg(g,pts,col,w){g.lineCap='round';g.lineJoin='round';
 const P=()=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]))};
 g.strokeStyle=OL;g.lineWidth=w+15;P();g.stroke();g.strokeStyle=col;g.lineWidth=w;P();g.stroke();
 const e=pts[pts.length-1];g.fillStyle=col;g.strokeStyle=OL;g.lineWidth=7;g.beginPath();g.ellipse(e[0]+8,e[1]-4,w*.78,w*.46,0,0,7);g.fill();g.stroke();
 g.lineWidth=4;g.beginPath();g.moveTo(e[0]+8,e[1]-8);g.lineTo(e[0]+8,e[1]+2);g.moveTo(e[0]+20,e[1]-7);g.lineTo(e[0]+20,e[1]+1);g.stroke()}
function plume(g,pts,r0,r1,col){const C=pts.map((p,i)=>[p[0],p[1],lp(r0,r1,i/Math.max(1,pts.length-1))]);
 g.fillStyle=OL;C.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r+6.5,0,7);g.fill()});g.fillStyle=col;C.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill()})}
const qpts=(a,c,b,n)=>Array.from({length:n},(_,i)=>{const t=i/(n-1),u=1-t;return[u*u*a[0]+2*u*t*c[0]+t*t*b[0],u*u*a[1]+2*u*t*c[1]+t*t*b[1]]});
function dogTail(g,c,t,by){const tp=c.raboT||'enrolado',w=Math.sin((t+c.ph)*(c.exp==='feliz'?9:3))*(c.exp==='feliz'?10:4),col=c.rabo||c.cor;
 if(tp==='enrolado')plume(g,qpts([138,by-48],[60+w,by-170],[200+w*.5,by-118],9),30,22,col);
 else if(tp==='baixo')plume(g,qpts([130,by-30],[60,by-10+w],[70+w,by+80],8),20,13,col);
 else if(tp==='pompom'){g.strokeStyle=OL;g.lineWidth=20;g.lineCap='round';g.beginPath();g.moveTo(134,by-40);g.quadraticCurveTo(100,by-90,96+w,by-120);g.stroke();g.strokeStyle=col;g.lineWidth=9;g.stroke();plume(g,[[96+w,by-128]],26,26,c.cab)}
 else{g.strokeStyle=OL;g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(136,by-44);g.lineTo(108+w*.5,by-84);g.stroke();g.strokeStyle=col;g.lineWidth=11;g.stroke()}}
function dogMouth(g,c,mx,my){const e=c.exp;g.strokeStyle=OL;g.lineWidth=7;g.lineCap='round';g.beginPath();
 if(['choque','espanto','medo'].includes(e)){g.fillStyle='#5a1f24';g.ellipse(mx,my+14,16,20,0,0,7);g.fill();g.stroke();return}
 if(['feliz','alivio','deboche','comemora'].includes(e)||c.lingua){g.moveTo(mx-46,my);g.quadraticCurveTo(mx-20,my+26,mx+6,my+6)}
 else if(['nervoso','preocupado','tedio'].includes(e)){g.moveTo(mx-44,my+14);g.quadraticCurveTo(mx-20,my-2,mx+4,my+12)}
 else{g.moveTo(mx-44,my+8);g.lineTo(mx+4,my+8)}g.stroke();
 if(c.lingua){const b=Math.sin(t0q()*14)*6;g.lineWidth=7;g.fillStyle='#F06A7A';g.beginPath();g.moveTo(mx-30,my+12);g.quadraticCurveTo(mx-34,my+66+b,mx-8,my+70+b);g.quadraticCurveTo(mx+16,my+64+b,mx+8,my+10);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#C8485A';g.lineWidth=4;g.beginPath();g.moveTo(mx-12,my+20);g.lineTo(mx-12,my+56+b);g.stroke()}}
let _tq=0;const t0q=()=>_tq;
function focinhoQ(g,c,hx,hy){const fx=hx+96,fy=hy+64;g.strokeStyle=OL;g.lineWidth=9;g.fillStyle=c.id==='pastor'?'#E0B07A':c.id==='husky'?'#F2F2F0':'#FBEBD8';
 g.beginPath();g.moveTo(hx+10,fy-42);g.quadraticCurveTo(hx+150,fy-66,hx+196,fy-24);g.quadraticCurveTo(hx+214,fy+12,hx+176,fy+38);g.quadraticCurveTo(hx+90,fy+66,hx+20,fy+40);g.quadraticCurveTo(hx-6,fy,hx+10,fy-42);g.closePath();g.fill();g.stroke();
 g.fillStyle='#231819';g.beginPath();g.ellipse(hx+192,fy-26,28,22,.2,0,7);g.fill();
 g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.ellipse(hx+182,fy-34,9,5,-.3,0,7);g.fill();
 dogMouth(g,c,hx+170,fy+14)}
function drawDog(g,c,t,dt){_tq=t;
 const GYp=802,s=c.walk?(pp(t,.4,CV.easy.f)*2-1):0,br=(pp(t+c.ph,1.5,CV.easy.f)*2-1)*4,bob=c.walk?pp(t,.2,CV.suave.f)*8:0;
 const cx=250,cy=622+br*.5-bob,rx=126,ry=78,by=cy;
 const cor=c.pelo||c.cor,esc=c.peloS||c.esc,perna=c.perna||cor,pernaS=c.pernaS||esc;
 g.save();
 /* patas do lado de lá (mais escuras), atrás do corpo */
 const sw=k=>s*26*k;
 dogLeg(g,[[300,cy+30],[302+sw(-1),GYp-70],[296+sw(-1.2),GYp-10]],pernaS,28);
 dogLeg(g,[[186,cy+34],[164+sw(1),cy+120],[176+sw(1.2),GYp-10]],pernaS,30);
 dogTail(g,c,t,cy);
 /* corpo: 2 tons de cel shading */
 g.fillStyle=esc;dogBody(g,cx,cy,rx,ry);g.fill();
 g.save();dogBody(g,cx,cy,rx,ry);g.clip();g.fillStyle=cor;g.beginPath();g.ellipse(cx-10,cy-36,rx*1.1,ry*.95,0,0,7);g.fill();
 const P=c.peito;
 if(P==='mascara'||P==='sela'){g.fillStyle=P==='sela'?'#C88A4A':'#F2F2F0';g.beginPath();g.ellipse(cx+20,cy+ry*.95,rx*1.1,ry*.55,0,0,7);g.fill()}
 if(P==='casaco'){g.fillStyle=c.cor;g.fillRect(cx-rx*.85,cy-ry*1.2,rx*1.7,ry*1.45);g.fillStyle='#F2F0EA';g.fillRect(cx-rx*.85,cy+ry*.2,rx*1.7,12);g.fillRect(cx+rx*.62,cy-ry*1.2,18,ry*1.5);
  g.fillStyle='rgba(255,255,255,.16)';for(let x=cx-rx*.8;x<cx+rx*.6;x+=30)g.fillRect(x,cy-ry*1.2,8,ry*1.4)}
 if(P==='raspado'){g.fillStyle='rgba(180,90,70,.3)';for(let i=0;i<70;i++){const a=i*2.39,r=(i*37)%110;g.beginPath();g.arc(cx+Math.cos(a)*r,cy+Math.sin(a)*r*.6,2.4,0,7);g.fill()}}
 if(P==='falhas'){[[cx-60,cy-20,34,22],[cx+30,cy+20,40,26],[cx-10,cy-50,24,16],[cx+80,cy-30,20,15]].forEach(([x,y,a,b])=>{g.fillStyle='#F1BFAF';g.beginPath();g.ellipse(x,y,a,b,.3,0,7);g.fill();g.strokeStyle='rgba(35,24,25,.6)';g.lineWidth=4;g.setLineDash([5,5]);g.stroke();g.setLineDash([])})}
 if(P==='nos'){g.strokeStyle='#7a4e20';g.lineWidth=7;[[cx-70,cy-20],[cx+10,cy-40],[cx+60,cy+10],[cx-20,cy+30],[cx-90,cy+30]].forEach(([x,y])=>{g.beginPath();for(let a=0;a<14;a+=.5){const r=4+a*1.6;g.lineTo(x+Math.cos(a*1.7)*r,y+Math.sin(a*1.7)*r)}g.stroke()})}
 g.restore();
 g.lineWidth=OLW;g.strokeStyle=OL;dogBody(g,cx,cy,rx,ry);g.stroke();
 /* pelo da linha das costas (ar de pelagem) */
 if(!['raspado','casaco'].includes(P)&&c.pelagem!==false){g.strokeStyle=OL;g.lineWidth=5;g.lineCap='round';[[-80,-74],[-30,-84],[20,-82]].forEach(([dx,dy])=>{g.beginPath();g.moveTo(cx+dx,cy+dy+14);g.lineTo(cx+dx+10,cy+dy+30);g.stroke()})}
 /* patas do lado de cá: dianteira reta, traseira com jarrete */
 dogLeg(g,[[cx-70,cy+28],[cx-96-sw(1),cy+104],[cx-80-sw(1.2),GYp-10]],perna,34);
 dogLeg(g,[[cx+74,cy+38],[cx+80-sw(-1),GYp-60],[cx+76-sw(-1.2),GYp-10]],perna,32);
 /* juba (lulu): babado de pelo em volta do pescoço */
 if(P==='juba'){const R=[];for(let i=0;i<11;i++){const a=-.4+i/10*PI*1.25;R.push([cx+112+Math.cos(a)*48,cy-58+Math.sin(a)*46])}plume(g,R,30,30,'#FBE3B8')}
 if(P==='casaco'){g.fillStyle='#F2F0EA';g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.ellipse(cx+100,cy-30,22,44,.3,0,7);g.fill();g.stroke()}
 /* cabeça em 3/4, na frente e no alto; focinho comprido para a frente */
 const hx=256,hy=226,hr=148,HS=c.cabE||.6,HX=cx+124,HY=cy-150+br*.4-bob*.3;
 c.lkt=(c.lkt||0)+dt;if(c.look!==c.lkT){c.lkF=c.lookV||0;c.lkT=c.look;c.lkt=0}c.lookV=lp(c.lkF||0,c.look||0,CV.suave.f(cl01(c.lkt/.3)));
 g.save();g.translate(HX,HY);g.rotate(c.exp==='desconfiado'?-.08:0);g.scale(HS,HS);g.translate(-hx,-hy);
 if(c.orelhas)orelhas(g,c,hx-10,hy,hr*.92);g.fillStyle=c.cabS||TOK.sombra;headPath(g,hx,hy,hr);g.fill();
 g.save();headPath(g,hx,hy,hr);g.clip();g.fillStyle=c.cab||TOK.cabeca;g.beginPath();g.ellipse(hx-hr*.08,hy-hr*.14,hr*1.0,hr*.94,0,0,7);g.fill();g.restore();
 g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();
 hair(g,c,hx,hy,hr);
 g.save();g.translate(30+c.lookV*20,-14);face(g,c,hx,hy,t);g.restore();
 focinhoQ(g,c,hx,hy);
 g.restore();
 g.restore()}
