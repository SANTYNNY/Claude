/* ================= ELENCO "Táxis do Marne" (molde da biblioteca, figurinos com tokens 07-paleta) ================= */
const CAST=[
 {id:'lulu',nome:'Lulu',papel:'o taxista',cor:'#7A2436',esc:'#4D1522',exp:'tedio',pose:'parado',hair:'chofer',peito:'cachecol'},
 {id:'gallieni',nome:'Gallieni',papel:'o general',cor:'#1F2F55',esc:'#121B33',exp:'determinado',pose:'parado',hair:'kepi',peito:'botoes',bigode:'#F4F2EC',oculos:true},
 {id:'soldado',nome:'Soldado',papel:'soldado francês',cor:'#3F4E7E',esc:'#2A3558',exp:'neutro',pose:'parado',hair:'kepi_sold',peito:'cinto',calca:'#C8302C'},
 {id:'alemao',nome:'Alemão',papel:'soldado alemão',cor:'#6F7C8C',esc:'#4F5A68',exp:'determinado',pose:'parado',hair:'pickel',peito:'cinto',calca:'#5a6472'},
 {id:'ministro',nome:'Ministro',papel:'o ministro',cor:'#2A2630',esc:'#17141B',exp:'neutro',pose:'parado',hair:'cartola',peito:'colete',bigode:'#3a2a22'}];
function hair(g,c,hx,hy,hr){g.strokeStyle=OL;g.lineWidth=10;g.lineJoin='round';
 const S2=(f,col)=>{g.fillStyle=col;g.beginPath();f();g.fill();g.stroke()};
 if(c.hair==='chofer'){ /* boné de chofer preto com aba brilhante e emblema de latão */
  S2(()=>{g.moveTo(hx-150,hy-78);g.quadraticCurveTo(hx-160,hy-190,hx,hy-196);g.quadraticCurveTo(hx+168,hy-190,hx+156,hy-78);g.closePath()},'#1A1A20');
  S2(()=>{g.rect(hx-152,hy-104,308,30)},'#26262e');
  S2(()=>{g.moveTo(hx-40,hy-76);g.quadraticCurveTo(hx+80,hy-96,hx+176,hy-60);g.quadraticCurveTo(hx+80,hy-50,hx-40,hy-76)},'#0d0d12');
  g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.ellipse(hx+80,hy-74,46,6,-.1,0,7);g.fill();
  g.lineWidth=6;S2(()=>{g.arc(hx+10,hy-134,18,0,7)},'#B08D3C')}
 if(c.hair==='kepi'||c.hair==='kepi_sold'){ /* quepe francês: copa vermelha inclinada, faixa azul, aba preta; general com galões dourados */
  const gen=c.hair==='kepi';
  S2(()=>{g.moveTo(hx-140,hy-92);g.lineTo(hx-112,hy-226);g.quadraticCurveTo(hx,hy-246,hx+124,hy-232);g.lineTo(hx+146,hy-92);g.closePath()},'#C8302C');
  S2(()=>{g.rect(hx-142,hy-138,288,48)},gen?'#1F2F55':'#2A3558');
  if(gen){g.strokeStyle='#D9A931';g.lineWidth=7;[hx-130,hx+132].forEach(x=>{});for(let k=0;k<3;k++){g.beginPath();g.moveTo(hx-118+k*4,hy-150-k*24);g.lineTo(hx+128-k*4,hy-160-k*24);g.stroke()}
   g.fillStyle='#D9A931';for(let i=0;i<7;i++){g.beginPath();g.ellipse(hx-110+i*36,hy-114,13,7,.5,0,7);g.fill()}g.strokeStyle=OL;g.lineWidth=10}
  S2(()=>{g.moveTo(hx-60,hy-90);g.quadraticCurveTo(hx+40,hy-100,hx+150,hy-70);g.quadraticCurveTo(hx+40,hy-62,hx-60,hy-90)},'#0d0d12');
  g.lineWidth=6;S2(()=>{g.arc(hx,hy-92,10,0,7)},'#D9A931')}
 if(c.hair==='pickel'){ /* capacete de ponta alemão (token capacete-pickel) */
  S2(()=>{g.moveTo(hx-154,hy-70);g.quadraticCurveTo(hx-160,hy-214,hx,hy-218);g.quadraticCurveTo(hx+160,hy-214,hx+156,hy-70);g.quadraticCurveTo(hx,hy-96,hx-154,hy-70)},'#302A35');
  S2(()=>{g.moveTo(hx-150,hy-74);g.quadraticCurveTo(hx-30,hy-52,hx+180,hy-58);g.quadraticCurveTo(hx+20,hy-90,hx-150,hy-74)},'#1f1a24');
  g.lineWidth=7;S2(()=>{g.moveTo(hx-26,hy-212);g.lineTo(hx-14,hy-232);g.lineTo(hx,hy-300);g.lineTo(hx+14,hy-232);g.lineTo(hx+26,hy-212);g.closePath()},'#D9A931');
  S2(()=>{g.moveTo(hx,hy-188);g.quadraticCurveTo(hx+54,hy-170,hx+40,hy-110);g.quadraticCurveTo(hx,hy-96,hx-40,hy-110);g.quadraticCurveTo(hx-54,hy-170,hx,hy-188)},'#D9A931');
  g.fillStyle='rgba(255,255,255,.18)';g.beginPath();g.ellipse(hx-70,hy-170,40,14,-.6,0,7);g.fill()}
 if(c.hair==='cartola'){ /* cartola preta + cabelo grisalho nas laterais */
  g.lineWidth=8;[-1,1].forEach(s=>S2(()=>{g.ellipse(hx+s*132,hy-50,30,46,0,0,7)},'#b9b4ad'));g.lineWidth=10;
  S2(()=>{g.rect(hx-104,hy-330,208,210)},'#16141b');S2(()=>{g.rect(hx-104,hy-168,208,30)},'#3a2b3a');
  S2(()=>{g.ellipse(hx,hy-122,188,30,0,0,7)},'#16141b');g.fillStyle='rgba(255,255,255,.14)';g.fillRect(hx-80,hy-320,22,180)}}
/* bigode em "M" (biblioteca: esconde a parte de cima da boca) */
function bigode(g,c,hx,hy){const y=hy+40;g.fillStyle=c.bigode;g.strokeStyle=OL;g.lineWidth=8;g.beginPath();g.moveTo(hx,y-14);
 g.bezierCurveTo(hx-30,y-34,hx-80,y-30,hx-108,y+8);g.bezierCurveTo(hx-80,y+4,hx-56,y+22,hx-30,y+14);g.quadraticCurveTo(hx-12,y+6,hx,y+12);
 g.quadraticCurveTo(hx+12,y+6,hx+30,y+14);g.bezierCurveTo(hx+56,y+22,hx+80,y+4,hx+108,y+8);g.bezierCurveTo(hx+80,y-30,hx+30,y-34,hx,y-14);g.closePath();g.fill();g.stroke()}
function pince(g,hx,hy){g.lineWidth=6;g.strokeStyle='#B08D3C';[-1,1].forEach(s=>{g.beginPath();g.arc(hx+s*46,hy-6,25,0,7);g.stroke()});g.beginPath();g.moveTo(hx-21,hy-10);g.quadraticCurveTo(hx,hy-22,hx+21,hy-10);g.stroke();
 g.beginPath();g.moveTo(hx+71,hy-2);g.quadraticCurveTo(hx+110,hy+60,hx+80,hy+120);g.stroke()}
/* peito: detalhes de figurino em linha fina */
function peito(g,c,by){g.strokeStyle=OL;g.lineWidth=4;
 if(c.peito==='botoes'){g.fillStyle='#D9A931';[0,1,2,3].forEach(i=>[-1,1].forEach(s=>{g.beginPath();g.arc(256+s*28,by+70+i*34,7,0,7);g.fill();g.stroke()}));g.fillStyle='#C8302C';g.fillRect(196,by+46,28,8);g.fillStyle='#D9A931';g.beginPath();g.arc(300,by+60,12,0,7);g.fill();g.stroke()}
 if(c.peito==='cinto'){g.fillStyle='#5a3a22';g.fillRect(170,by+140,172,18);g.strokeRect(170,by+140,172,18);g.fillStyle='#B08D3C';g.fillRect(244,by+138,24,22);g.strokeRect(244,by+138,24,22);
  g.fillStyle='#B08D3C';[0,1,2].forEach(i=>{g.beginPath();g.arc(256,by+50+i*28,6,0,7);g.fill();g.stroke()})}
 if(c.peito==='colete'){g.fillStyle='#f3f1ec';g.beginPath();g.moveTo(222,by+8);g.lineTo(290,by+8);g.lineTo(256,by+110);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(256,by+26);g.lineTo(234,by+14);g.lineTo(234,by+40);g.closePath();g.moveTo(256,by+26);g.lineTo(278,by+14);g.lineTo(278,by+40);g.closePath();g.fill();g.stroke();
  g.fillStyle='#d9d2c4';g.beginPath();g.arc(300,by+150,8,0,7);g.fill()}
 if(c.peito==='cachecol'){g.fillStyle='#8b8f99';g.beginPath();g.moveTo(186,by+18);g.quadraticCurveTo(256,by+56,326,by+18);g.lineTo(326,by+46);g.quadraticCurveTo(256,by+84,186,by+46);g.closePath();g.fill();g.stroke();
  g.beginPath();g.moveTo(290,by+50);g.lineTo(318,by+140);g.lineTo(290,by+146);g.lineTo(272,by+56);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(0,0,0,.25)';[0,1].forEach(i=>{g.beginPath();g.moveTo(282+i*10,by+60);g.lineTo(300+i*10,by+136);g.stroke()})}}
function drawProp(g,p,t){
 if(p.k==='mala'){g.save();g.translate(p.x,p.y);g.rotate(Math.sin(t*6)*.05);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#7a4e2e';g.beginPath();g.roundRect(-50,14,100,74,8);g.fill();g.stroke();g.beginPath();g.moveTo(-16,14);g.lineTo(-16,0);g.lineTo(16,0);g.lineTo(16,14);g.stroke();
  g.fillStyle='#B08D3C';g.fillRect(-46,40,92,6);g.restore();return}
 if(p.k==='notas'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=4;[-.35,0,.3].forEach((a,i)=>{g.save();g.rotate(a);g.fillStyle=['#c9d6a3','#a9c3e0','#e8d8a8'][i];g.beginPath();g.roundRect(-36,-74,72,52,5);g.fill();g.stroke();g.fillStyle='#231819';g.font='900 18px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('100',0,-40);g.restore()});g.restore();return}
 if(p.k==='papel'){g.save();g.translate(p.x,p.y);g.rotate(-.2);g.strokeStyle=OL;g.lineWidth=4;g.fillStyle='#efe6cf';g.beginPath();g.rect(-30,-80,64,84);g.fill();g.stroke();g.strokeStyle='#C8302C';g.strokeRect(-24,-40,52,16);g.restore();return}}
/* figurantes em coro (M11): mesmos desenhos do personagem, vários cartões no 3D */
const EXTRAS=[];
