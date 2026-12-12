/* ================= ELENCO "Táxis do Marne" (molde da biblioteca, figurinos com tokens 07-paleta) ================= */
const CAST=[
 {id:'teo',nome:'Teo',papel:'o soldado-artista',cor:'#5C6B3A',esc:'#3B4626',exp:'deboche',pose:'parado',hair:'m1',peito:'tinta'},
 {id:'sarge',nome:'Sargento Nico',papel:'o sargento do som',cor:'#4A5530',esc:'#2F3720',exp:'determinado',pose:'parado',hair:'fones',peito:'cinto'},
 {id:'ciclista',nome:'Ciclista',papel:'francês de bicicleta',cor:'#2F5E9E',esc:'#1E3F6B',exp:'choque',pose:'parado',hair:'boina',peito:'listras',bigode:'#3a2a22'},
 {id:'vigia',nome:'Vigia',papel:'oficial alemão de binóculo',cor:'#6B7563',esc:'#474F42',exp:'desconfiado',pose:'parado',hair:'stahlhelm',peito:'cinto'}];
function hair(g,c,hx,hy,hr){g.strokeStyle=OL;g.lineWidth=10;g.lineJoin='round';
 const S2=(f,col)=>{g.fillStyle=col;g.beginPath();f();g.fill();g.stroke()};
 if(c.hair==='m1'||c.hair==='fones'){ /* capacete M1 americano (com rede no Teo; liso e com fones no sargento) */
  hy-=34;
  const cor=c.hair==='m1'?'#58653B':'#4B5532';
  S2(()=>{g.moveTo(hx-176,hy-58);g.quadraticCurveTo(hx-176,hy-226,hx,hy-230);g.quadraticCurveTo(hx+176,hy-226,hx+176,hy-58);g.quadraticCurveTo(hx,hy-84,hx-176,hy-58)},cor);
  S2(()=>{g.moveTo(hx-196,hy-50);g.quadraticCurveTo(hx,hy-96,hx+196,hy-50);g.quadraticCurveTo(hx+200,hy-34,hx+180,hy-36);g.quadraticCurveTo(hx,hy-72,hx-180,hy-36);g.quadraticCurveTo(hx-200,hy-34,hx-196,hy-50)},'#3E4729');
  g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.ellipse(hx-70,hy-170,46,20,-.5,0,7);g.fill();
  if(c.hair==='m1'){g.save();g.beginPath();g.moveTo(hx-176,hy-58);g.quadraticCurveTo(hx-176,hy-226,hx,hy-230);g.quadraticCurveTo(hx+176,hy-226,hx+176,hy-58);g.closePath();g.clip();
   g.strokeStyle='rgba(30,26,18,.55)';g.lineWidth=4;for(let x=-220;x<240;x+=34){g.beginPath();g.moveTo(hx+x,hy-60);g.lineTo(hx+x+120,hy-240);g.stroke();g.beginPath();g.moveTo(hx+x,hy-60);g.lineTo(hx+x-120,hy-240);g.stroke()}g.restore();
   g.strokeStyle=OL;g.lineWidth=10; /* pincel atrás da orelha, com tinta vermelha na ponta */
   S2(()=>{g.moveTo(hx+150,hy+44);g.lineTo(hx+236,hy-84);g.lineTo(hx+250,hy-74);g.lineTo(hx+164,hy+54);g.closePath()},'#C99A5B');
   S2(()=>{g.moveTo(hx+236,hy-84);g.quadraticCurveTo(hx+262,hy-116,hx+262,hy-136);g.quadraticCurveTo(hx+270,hy-102,hx+250,hy-74);g.closePath()},'#C8302C')}
  else{g.lineWidth=9;S2(()=>{g.arc(hx-168,hy+38,40,0,7)},'#2A2A2E');S2(()=>{g.arc(hx+168,hy+38,40,0,7)},'#2A2A2E');
   g.fillStyle='#FFC86A';g.beginPath();g.arc(hx+168,hy+38,10,0,7);g.fill()}
  g.lineWidth=10}
 if(c.hair==='boina'){ /* boina preta francesa, inclinada, com cabinho */
  S2(()=>{g.ellipse(hx+18,hy-128,186,62,-.12,0,7)},'#1D1B22');
  g.fillStyle='rgba(255,255,255,.12)';g.beginPath();g.ellipse(hx-40,hy-150,80,16,-.12,0,7);g.fill();
  g.lineWidth=7;S2(()=>{g.moveTo(hx+14,hy-188);g.lineTo(hx+20,hy-214);g.lineTo(hx+30,hy-188);g.closePath()},'#1D1B22');g.lineWidth=10}
 if(c.hair==='stahlhelm'){ /* capacete alemão Stahlhelm: cúpula e aba que desce nas laterais */
  hy-=34;
  S2(()=>{g.moveTo(hx-190,hy+6);g.lineTo(hx-168,hy-60);g.quadraticCurveTo(hx-170,hy-222,hx,hy-226);g.quadraticCurveTo(hx+170,hy-222,hx+168,hy-60);g.lineTo(hx+190,hy+6);g.quadraticCurveTo(hx+150,hy-20,hx+140,hy-62);g.quadraticCurveTo(hx,hy-88,hx-140,hy-62);g.quadraticCurveTo(hx-150,hy-20,hx-190,hy+6)},'#4E5648');
  g.fillStyle='rgba(255,255,255,.14)';g.beginPath();g.ellipse(hx-60,hy-168,50,20,-.4,0,7);g.fill();
  g.lineWidth=6;g.fillStyle='#3A4136';[[-122,-110],[122,-110]].forEach(([x,y])=>{g.beginPath();g.arc(hx+x,hy+y,9,0,7);g.fill();g.stroke()});g.lineWidth=10}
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
 if(c.peito==='tinta'){[['#C8302C',212,by+70,16],['#2F6FD0',300,by+110,12],['#E5B714',236,by+140,10],['#C8302C',318,by+64,7]].forEach(([cl,x,y,r])=>{g.fillStyle=cl;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.beginPath();g.arc(x+r*1.3,y+r*.7,r*.35,0,7);g.fill()})}
 if(c.peito==='listras'){g.save();g.globalCompositeOperation='source-atop';g.fillStyle='#F2F0EA';for(let i=0;i<5;i++){const w=[48,58,62,60,50][i];g.fillRect(256-w,by+34+i*30,2*w,12)};g.restore()}
 if(c.peito==='botoes'){g.fillStyle='#D9A931';[0,1,2,3].forEach(i=>[-1,1].forEach(s=>{g.beginPath();g.arc(256+s*28,by+70+i*34,7,0,7);g.fill();g.stroke()}));g.fillStyle='#C8302C';g.fillRect(196,by+46,28,8);g.fillStyle='#D9A931';g.beginPath();g.arc(300,by+60,12,0,7);g.fill();g.stroke()}
 if(c.peito==='cinto'){g.fillStyle='#5a3a22';g.fillRect(170,by+140,172,18);g.strokeRect(170,by+140,172,18);g.fillStyle='#B08D3C';g.fillRect(244,by+138,24,22);g.strokeRect(244,by+138,24,22);
  g.fillStyle='#B08D3C';[0,1,2].forEach(i=>{g.beginPath();g.arc(256,by+50+i*28,6,0,7);g.fill();g.stroke()})}
 if(c.peito==='colete'){g.fillStyle='#f3f1ec';g.beginPath();g.moveTo(222,by+8);g.lineTo(290,by+8);g.lineTo(256,by+110);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(256,by+26);g.lineTo(234,by+14);g.lineTo(234,by+40);g.closePath();g.moveTo(256,by+26);g.lineTo(278,by+14);g.lineTo(278,by+40);g.closePath();g.fill();g.stroke();
  g.fillStyle='#d9d2c4';g.beginPath();g.arc(300,by+150,8,0,7);g.fill()}
 if(c.peito==='cachecol'){g.fillStyle='#8b8f99';g.beginPath();g.moveTo(186,by+18);g.quadraticCurveTo(256,by+56,326,by+18);g.lineTo(326,by+46);g.quadraticCurveTo(256,by+84,186,by+46);g.closePath();g.fill();g.stroke();
  g.beginPath();g.moveTo(290,by+50);g.lineTo(318,by+140);g.lineTo(290,by+146);g.lineTo(272,by+56);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(0,0,0,.25)';[0,1].forEach(i=>{g.beginPath();g.moveTo(282+i*10,by+60);g.lineTo(300+i*10,by+136);g.stroke()})}}
function drawProp(g,p,t){
 if(p.k==='pincel'){g.save();g.translate(p.x,p.y);g.rotate(-.5+Math.sin(t*5)*.15);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#8a5a32';g.beginPath();g.roundRect(-7,-90,14,80,5);g.fill();g.stroke();g.fillStyle='#b8b8b8';g.beginPath();g.rect(-9,-104,18,16);g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(-9,-104);g.quadraticCurveTo(0,-140,9,-104);g.closePath();g.fill();g.stroke();g.restore();return}
 if(p.k==='binoculo'){g.save();g.translate(p.x,p.y-40);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#3e4436';[-24,24].forEach(x=>{g.beginPath();g.roundRect(x-20,-34,40,64,10);g.fill();g.stroke()});g.fillStyle='#7aa0d0';[-24,24].forEach(x=>{g.beginPath();g.ellipse(x,-34,16,6,0,0,7);g.fill();g.stroke()});g.restore();return}
 if(p.k==='microfone'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#9a9a9a';g.beginPath();g.roundRect(-7,-70,14,66,4);g.fill();g.stroke();g.fillStyle='#2b2b2e';g.beginPath();g.ellipse(0,-90,24,28,0,0,7);g.fill();g.stroke();g.strokeStyle='#6a6a6a';g.lineWidth=2;for(let y=-108;y<-72;y+=8){g.beginPath();g.moveTo(-18,y);g.lineTo(18,y);g.stroke()}g.restore();return}
 if(p.k==='mala'){g.save();g.translate(p.x,p.y);g.rotate(Math.sin(t*6)*.05);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#7a4e2e';g.beginPath();g.roundRect(-50,14,100,74,8);g.fill();g.stroke();g.beginPath();g.moveTo(-16,14);g.lineTo(-16,0);g.lineTo(16,0);g.lineTo(16,14);g.stroke();
  g.fillStyle='#B08D3C';g.fillRect(-46,40,92,6);g.restore();return}
 if(p.k==='notas'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=4;[-.35,0,.3].forEach((a,i)=>{g.save();g.rotate(a);g.fillStyle=['#c9d6a3','#a9c3e0','#e8d8a8'][i];g.beginPath();g.roundRect(-36,-74,72,52,5);g.fill();g.stroke();g.fillStyle='#231819';g.font='900 18px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('100',0,-40);g.restore()});g.restore();return}
 if(p.k==='papel'){g.save();g.translate(p.x,p.y);g.rotate(-.2);g.strokeStyle=OL;g.lineWidth=4;g.fillStyle='#efe6cf';g.beginPath();g.rect(-30,-80,64,84);g.fill();g.stroke();g.strokeStyle='#C8302C';g.strokeRect(-24,-40,52,16);g.restore();return}}
/* figurantes em coro (M11): mesmos desenhos do personagem, vários cartões no 3D */
const EXTRAS=[];
