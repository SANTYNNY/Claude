// Molde do cavalo de 4 patas (2-personagens/02-personagens.md, "Animais de 4 patas"). Precisa de dogBody() de cachorro-4-patas.js.
// Cartão: {quad:true, cavalo:true, cor, esc, crina}; no montar.py: if(c.quad){(c.cavalo?drawHorse:drawDog)(g,c,t,dt);return}
/* ===== cavalo de 4 patas (molde de bicho de verdade, 02-personagens "Animais de 4 patas"; ficha melaco-pipa) =====
   de lado, corpo na horizontal, 4 patas compridas com casco, pescoço forte para a frente e para cima,
   cabeça comprida com focinho, crina e rabo escuros. Nada de humano: sem braços, não segura objetos.
   Silhueta única: primeiro o contorno de todas as partes, depois o preenchimento (sem linhas internas). */
function drawHorse(g,c,t,dt){
 const GYp=800,run=!!c.walk,ph=t+(c.ph||0),f=run?Math.sin(ph/.5*PI*2):0,br=(pp(ph,1.6,CV.easy.f)*2-1)*3,bob=run?Math.abs(Math.sin(ph/.5*PI*2))*14:0;
 const cx=226,cy=500+br*.4-bob,cor=c.cor,esc=c.esc,cr=c.crina||'#2a1e16',casco='#2a2220';
 const leg=(pts,col,w)=>{g.lineCap='round';g.lineJoin='round';const P=()=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]))};
  g.strokeStyle=OL;g.lineWidth=w+14;P();g.stroke();g.strokeStyle=col;g.lineWidth=w;P();g.stroke();const e=pts[pts.length-1];
  g.fillStyle=casco;g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(e[0]-15,e[1]-16);g.lineTo(e[0]+15,e[1]-16);g.lineTo(e[0]+19,e[1]+4);g.lineTo(e[0]-17,e[1]+4);g.closePath();g.fill();g.stroke()};
 const sw=k=>f*34*k,lift=k=>run?Math.max(0,f*k)*40:0;
 /* patas do lado de lá */
 leg([[338,cy+40],[350+sw(-1),cy+150-lift(-1)*.5],[344+sw(-1.3),GYp-12-lift(-1)]],esc,24);
 leg([[132,cy+40],[110+sw(1),cy+140],[126+sw(1.2),cy+215-lift(1)*.4],[122+sw(1.3),GYp-12-lift(1)]],esc,24);
 /* rabo */
 const rs=Math.sin(ph*(run?9:2.4))*(run?18:7);
 const rabo=()=>{g.beginPath();g.moveTo(86,cy-40);g.quadraticCurveTo(30+rs,cy+40,46+rs*1.4,cy+170);g.quadraticCurveTo(62+rs,cy+176,74+rs*.6,cy+150);g.quadraticCurveTo(70,cy+40,102,cy-14);g.closePath()};
 g.lineWidth=OLW;g.strokeStyle=OL;g.lineJoin='round';rabo();g.stroke();g.fillStyle=cr;rabo();g.fill();
 /* partes do corpo */
 const corpo=()=>{dogBody(g,cx,cy,150,74)};
 const pesc=()=>{g.beginPath();g.moveTo(300,cy-40);g.quadraticCurveTo(350,cy-130,392,cy-218);g.lineTo(446,cy-190);g.quadraticCurveTo(410,cy-110,384,cy+20);g.closePath()};
 const HX=420,HY=cy-232,ang=.62;
 const cabeca=()=>{g.beginPath();g.ellipse(HX,HY,44,40,0,0,7);g.moveTo(HX+20,HY);g.ellipse(HX+40,HY+52,34,58,-ang,0,7)};
 const orelha=()=>{g.beginPath();g.moveTo(HX-26,HY-28);g.lineTo(HX-30,HY-74);g.lineTo(HX-4,HY-36);g.closePath()};
 g.lineWidth=OLW*2;g.strokeStyle=OL;[orelha,corpo,pesc,cabeca].forEach(p=>{p();g.stroke()});
 g.fillStyle=esc;[orelha,corpo,pesc,cabeca].forEach(p=>{p();g.fill()});
 /* cel shading: luz de cima (2 tons) */
 g.save();g.beginPath();g.rect(0,0,CW,cy+18);g.clip();g.fillStyle=cor;[corpo,pesc,cabeca].forEach(p=>{p();g.fill()});g.restore();
 g.save();corpo();g.clip();g.fillStyle=esc;g.beginPath();g.ellipse(cx+10,cy+70,170,46,0,0,7);g.fill();g.restore();
 /* coleira de tração (arreio) */
 g.save();pesc();g.clip();g.fillStyle='#5a3a22';g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(296,cy-70);g.quadraticCurveTo(350,cy-40,392,cy-10);g.lineTo(380,cy+20);g.quadraticCurveTo(340,cy-10,288,cy-36);g.closePath();g.fill();g.stroke();g.restore();
 /* crina ao longo do pescoço */
 const cs=run?Math.sin(ph*12)*6:0;g.fillStyle=cr;g.strokeStyle=OL;g.lineWidth=7;g.beginPath();g.moveTo(HX-30,HY-30);
 for(let i=0;i<=6;i++){const k=i/6,x=lp(HX-24,300,k),y=lp(HY-20,cy-44,k);g.quadraticCurveTo(x-26+cs,y-6,x-14,y+18)}g.lineTo(312,cy-30);g.quadraticCurveTo(360,cy-120,HX-6,HY-10);g.closePath();g.fill();g.stroke();
 /* topete */
 g.beginPath();g.moveTo(HX-6,HY-38);g.quadraticCurveTo(HX+30,HY-46,HX+34,HY-14);g.quadraticCurveTo(HX+14,HY-24,HX-6,HY-22);g.closePath();g.fill();g.stroke();
 /* rosto: olho de ponto com sobrancelha, narina, boca */
 const e=c.exp,ass=['choque','espanto','medo','grito'].includes(e),feliz=['feliz','alivio'].includes(e);
 g.fillStyle='#ffffff';g.strokeStyle=OL;g.lineWidth=5;g.beginPath();g.ellipse(HX+12,HY+4,ass?15:11,ass?17:12,0,0,7);g.fill();g.stroke();
 g.fillStyle=OL;g.beginPath();g.ellipse(HX+15,HY+5,ass?5:6,ass?6:8,0,0,7);g.fill();
 g.lineWidth=6;g.beginPath();if(ass){g.moveTo(HX-4,HY-26);g.quadraticCurveTo(HX+14,HY-36,HX+30,HY-24)}else if(feliz){g.moveTo(HX-2,HY-16);g.quadraticCurveTo(HX+14,HY-24,HX+28,HY-16)}else{g.moveTo(HX-2,HY-18);g.lineTo(HX+28,HY-16)}g.stroke();
 const MX=HX+40+Math.sin(ang)*48,MY=HY+52+Math.cos(ang)*48;
 g.fillStyle=OL;g.beginPath();g.ellipse(MX+6,MY-10,6,9,-.6,0,7);g.fill();
 g.lineWidth=5;g.beginPath();if(ass){g.fillStyle='#5a1f24';g.ellipse(MX-12,MY+14,9,12,-.6,0,7);g.fill();g.stroke()}else{g.moveTo(MX-24,MY+16);g.quadraticCurveTo(MX-10,MY+(feliz?26:18),MX+2,MY+12);g.stroke()}
 /* patas do lado de cá */
 leg([[318,cy+44],[332+sw(1),cy+150-lift(1)*.5],[326+sw(1.3),GYp-10-lift(1)]],cor,26);
 leg([[150,cy+46],[126+sw(-1),cy+146],[144+sw(-1.2),cy+218-lift(-1)*.4],[140+sw(-1.3),GYp-10-lift(-1)]],cor,26)}
