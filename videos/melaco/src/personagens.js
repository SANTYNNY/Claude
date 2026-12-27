/* ================= ELENCO "O cachorro que salvou uma cidade" (roteiro 46) | antes: "Duas bombas" (roteiro 40) | antes: "Hachiko, o cachorro que esperou" (roteiro 38) | antes: "O homem da montanha" (roteiro 34) | antes: "O homem que plantou uma floresta" (roteiro 31) | antes: "3 dias no fundo do mar" (roteiro 42) | antes: "As bolinhas pretas no vidro do carro" (roteiro 35) | antes: "A tampa do bueiro redonda" (roteiro 37) | antes: "Os 33 mineiros" (roteiro 32) | antes: "O cachorro que achou a taça da Copa" (roteiro 21; molde da biblioteca, Pickles no molde de 4 patas) ================= */
const CAST=[
 {id:'lia',nome:'Dona Lia',papel:'vizinha esperta do bairro do porto (lenço vermelho, avental, balde de lata)',cor:'#7B4DB8',esc:'#55308A',exp:'feliz',pose:'parado',hair:'lenco',lencoC:'#C8302C',peito:'avental'},
 {id:'nico',nome:'Nico',papel:'menino entregador (boné marrom, suspensórios, bochecha suja)',cor:'#F2A93A',esc:'#C07A1E',exp:'feliz',pose:'parado',hair:'bone',boneC:'#7A5232',peito:'suspensorio',suja:true,s:.86},
 {id:'otavio',nome:'Seu Otávio',papel:'gerente do tanque (terno cinza, colete, bigode fino, cartola baixa, pincel)',cor:'#76808E',esc:'#525B68',exp:'deboche',pose:'parado',hair:'cartola',peito:'colete',bigode:'#2a2220'},
 {id:'bruno',nome:'Bruno',papel:'operário do porto (macacão azul, boné, braços fortes)',cor:'#2F6FD0',esc:'#1F4C96',exp:'neutro',pose:'parado',hair:'curto',peito:'macacao'},
 {id:'juiz',nome:'O juiz',papel:'juiz do tribunal antigo (toga preta, peruca branca baixa, óculos redondos)',cor:'#26222A',esc:'#141216',exp:'determinado',pose:'parado',hair:'peruca',peito:'toga',oc:true},
 {id:'nicoV',nome:'Nico adulto',papel:'o Nico décadas depois (casaco marrom, chapéu, bigodinho)',cor:'#8E5A30',esc:'#663C1C',exp:'neutro',pose:'parado',hair:'chapeu',peito:'botoes',bigode:'#3a2a1a'},
 {id:'morador',nome:'Morador',papel:'vizinho que passa na rua (casaco cinza-azulado, boina)',cor:'#4F6A8E',esc:'#364A66',exp:'neutro',pose:'parado',hair:'boina',peito:'botoes'},
 {id:'pipa',nome:'Pipa',papel:'cavalo de carroça marrom (molde de 4 patas, de lado; nada de humano)',quad:true,cavalo:true,cor:'#8A5A32',esc:'#62401F',cab:'#8A5A32',cabS:'#62401F',crina:'#2a1e16',exp:'neutro',pose:'parado'}];
/* cachorro (variação animal do molde): orelhas atrás da cabeça, focinho claro com nariz preto */
function orelhas(g,c,hx,hy,hr){g.strokeStyle=OL;g.lineWidth=12;g.lineJoin='round';const t=c.orelhas;
 [-1,1].forEach(s=>{g.fillStyle=c.cabS;g.beginPath();
  if(t==='pontuda'){g.moveTo(hx+s*hr*.22,hy-hr*.86);g.quadraticCurveTo(hx+s*hr*.82,hy-hr*1.62,hx+s*hr*1.02,hy-hr*1.3);g.quadraticCurveTo(hx+s*hr*1.18,hy-hr*.8,hx+s*hr*.98,hy-hr*.3);g.closePath();g.fill();g.stroke();
   g.fillStyle='#F4C9B8';g.beginPath();g.moveTo(hx+s*hr*.45,hy-hr*.82);g.quadraticCurveTo(hx+s*hr*.82,hy-hr*1.34,hx+s*hr*.94,hy-hr*1.14);g.quadraticCurveTo(hx+s*hr*1.0,hy-hr*.8,hx+s*hr*.9,hy-hr*.5);g.closePath();g.fill()}
  else if(t==='caida'){g.ellipse(hx+s*hr*.98,hy-hr*.05,hr*.32,hr*.62,s*.25,0,7);g.fill();g.stroke()}
  else{for(let k=0;k<3;k++){g.beginPath();g.arc(hx+s*hr*1.0,hy-hr*.3+k*hr*.32,hr*.24,0,7);g.fill();g.stroke()}}})}
function focinho(g,c,hx,hy){g.strokeStyle=OL;g.lineWidth=9;g.fillStyle=c.id==='pastor'?'#E0B07A':'#FBEBD8';
 /* focinho de cachorro: largo e baixo, nariz grande arredondado, boca em "w" */
 g.beginPath();g.ellipse(hx,hy+74,92,60,0,0,7);g.fill();g.stroke();
 g.fillStyle='#231819';g.beginPath();g.ellipse(hx,hy+48,34,24,0,0,7);g.fill();
 g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.ellipse(hx-12,hy+40,11,6,-.3,0,7);g.fill();
 g.strokeStyle=OL;g.lineWidth=7;g.beginPath();g.moveTo(hx,hy+72);g.lineTo(hx,hy+92);g.moveTo(hx-40,hy+96);g.quadraticCurveTo(hx-20,hy+110,hx,hy+92);g.quadraticCurveTo(hx+20,hy+110,hx+40,hy+96);g.stroke();
 if(c.lingua){const b=Math.sin(performance.now()/1000*14)*6;g.lineWidth=7;g.fillStyle='#F06A7A';g.beginPath();g.moveTo(hx-26,hy+100);g.quadraticCurveTo(hx-30,hy+156+b,hx,hy+160+b);g.quadraticCurveTo(hx+30,hy+156+b,hx+26,hy+100);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#C8485A';g.lineWidth=4;g.beginPath();g.moveTo(hx,hy+108);g.lineTo(hx,hy+144+b);g.stroke()}
 }
function hair(g,c,hx,hy,hr){hair0(g,c,hx,hy,hr);
 if(c.hair==='peruca'){ /* peruca branca baixa de juiz: cachos nas laterais e topo ondulado */
  g.save();g.strokeStyle=OL;g.lineWidth=9;const W='#F2EFE6';
  [-1,1].forEach(s=>{for(let i=0;i<3;i++){g.fillStyle=W;g.beginPath();g.ellipse(hx+s*(150+i*6),hy-40+i*52,40,30,0,0,7);g.fill();g.stroke()}});
  g.fillStyle=W;g.beginPath();g.moveTo(hx-160,hy-60);g.quadraticCurveTo(hx-170,hy-214,hx,hy-218);g.quadraticCurveTo(hx+170,hy-214,hx+160,hy-60);
  for(let i=0;i<=6;i++){const x=hx+160-i*320/6;g.quadraticCurveTo(x+26,hy-124,x,hy-100+(i%2)*14)}g.closePath();g.fill();g.stroke();
  g.strokeStyle='rgba(120,110,100,.55)';g.lineWidth=4;[-90,-30,30,90].forEach(d=>{g.beginPath();g.arc(hx+d,hy-170,22,.3,2.8);g.stroke()});g.restore()}
 if(c.suja){g.save();g.fillStyle='rgba(110,70,40,.45)';[[hx+86,hy+40,26,14],[hx+108,hy+58,10,6]].forEach(([x,y,a,b])=>{g.beginPath();g.ellipse(x,y,a,b,-.3,0,7);g.fill()});g.restore()}
 if(c.faixa){g.save();g.fillStyle='#F8F6F0';g.strokeStyle=OL;g.lineWidth=8;g.beginPath();g.moveTo(hx-160,hy-70);g.quadraticCurveTo(hx,hy-118,hx+160,hy-70);g.lineTo(hx+156,hy-118);g.quadraticCurveTo(hx,hy-166,hx-156,hy-118);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(120,110,100,.5)';g.lineWidth=4;[-80,0,80].forEach(d=>{g.beginPath();g.moveTo(hx+d-20,hy-150);g.lineTo(hx+d+20,hy-96);g.stroke()});g.restore()}
 if(c.oc){g.save();g.lineWidth=7;g.strokeStyle='#2a2220';[-1,1].forEach(s=>{g.beginPath();g.arc(hx+s*48,hy-4,30,0,7);g.stroke()});g.beginPath();g.moveTo(hx-18,hy-8);g.quadraticCurveTo(hx,hy-18,hx+18,hy-8);g.stroke();g.restore()}}
function hair0(g,c,hx,hy,hr){g.strokeStyle=OL;g.lineWidth=10;g.lineJoin='round';
 const S2=(f,col)=>{g.fillStyle=col;g.beginPath();f();g.fill();g.stroke()};
 if(c.hair==='poodle'){ /* topete de poodle: cachos redondos no alto da cabeça */
  [[-70,-170,48],[0,-196,56],[70,-170,48],[-118,-120,36],[118,-120,36]].forEach(([x,y,r])=>S2(()=>{g.arc(hx+x,hy+y,r,0,7)},c.cabS))}
 if(c.hair==='laco'){ /* franjinha presa com laço vermelho (yorkshire) */
  S2(()=>{g.moveTo(hx-60,hy-150);g.quadraticCurveTo(hx,hy-250,hx+60,hy-150);g.quadraticCurveTo(hx,hy-176,hx-60,hy-150)},'#9a8a7a');
  S2(()=>{g.moveTo(hx,hy-206);g.lineTo(hx-62,hy-240);g.lineTo(hx-58,hy-176);g.closePath()},'#E0303A');S2(()=>{g.moveTo(hx,hy-206);g.lineTo(hx+62,hy-240);g.lineTo(hx+58,hy-176);g.closePath()},'#E0303A');S2(()=>{g.arc(hx,hy-206,16,0,7)},'#C8202A')}
 if(c.hair==='cacheado'){ /* cabelo cacheado volumoso preso no alto, com faixa */
  const cl='#3a2420';[[-150,-60,56],[-150,-130,60],[-90,-190,66],[0,-212,70],[90,-190,66],[150,-130,60],[150,-60,56],[0,-290,58]].forEach(([x,y,r])=>S2(()=>{g.arc(hx+x,hy+y,r,0,7)},cl));
  S2(()=>{g.moveTo(hx-150,hy-150);g.quadraticCurveTo(hx,hy-210,hx+150,hy-150);g.lineTo(hx+150,hy-126);g.quadraticCurveTo(hx,hy-186,hx-150,hy-126);g.closePath()},'#E5B714')}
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
 if(c.hair==='quepe'){ /* quepe de campanha cáqui com aba e pano na nuca (sem insígnia de guerra) */
  const cq=c.id==='onodaB'?'#6E6440':'#7E7048';
  S2(()=>{g.moveTo(hx-176,hy-40);g.lineTo(hx-190,hy+70);g.lineTo(hx-130,hy+40);g.lineTo(hx-150,hy-60);g.closePath()},cq);S2(()=>{g.moveTo(hx+176,hy-40);g.lineTo(hx+190,hy+70);g.lineTo(hx+130,hy+40);g.lineTo(hx+150,hy-60);g.closePath()},cq);
  S2(()=>{g.moveTo(hx-160,hy-70);g.quadraticCurveTo(hx-166,hy-218,hx,hy-222);g.quadraticCurveTo(hx+166,hy-218,hx+160,hy-70);g.quadraticCurveTo(hx,hy-96,hx-160,hy-70)},cq);
  S2(()=>{g.moveTo(hx-110,hy-78);g.quadraticCurveTo(hx,hy-104,hx+110,hy-78);g.quadraticCurveTo(hx+60,hy-40,hx,hy-46);g.quadraticCurveTo(hx-60,hy-40,hx-110,hy-78)},'#4e4530');
  g.lineWidth=6;S2(()=>{g.arc(hx,hy-150,11,0,7)},'#B08D3C');g.lineWidth=10;
  if(c.id==='onodaB'){g.strokeStyle='rgba(35,24,25,.5)';g.lineWidth=4;[[-80,-180,-50,-150],[60,-200,90,-170],[-120,-120,-100,-100]].forEach(([a,b,c2,d])=>{g.beginPath();g.moveTo(hx+a,hy+b);g.lineTo(hx+c2,hy+d);g.stroke()});g.strokeStyle=OL;g.lineWidth=10}}
 if(c.hair==='chapeu'){ /* chapéu de pano (de mochileiro) */
  S2(()=>{g.ellipse(hx,hy-108,220,46,0,0,7)},'#3E7A6E');S2(()=>{g.moveTo(hx-140,hy-110);g.quadraticCurveTo(hx-130,hy-230,hx,hy-232);g.quadraticCurveTo(hx+130,hy-230,hx+140,hy-110);g.closePath()},'#4E8A7E');
  S2(()=>{g.rect(hx-140,hy-140,280,24)},'#C8302C')}
 if(c.hair==='grisalho'){ /* careca no alto, cabelo grisalho nas laterais */
  g.lineWidth=8;[-1,1].forEach(s=>S2(()=>{g.ellipse(hx+s*150,hy-60,34,62,s*.15,0,7)},'#c9c4bc'));g.lineWidth=10}
 if(c.hair==='palha'){ /* chapéu de palha de abas largas */
  S2(()=>{g.ellipse(hx,hy-118,250,54,0,0,7)},'#E3C27A');S2(()=>{g.moveTo(hx-130,hy-120);g.quadraticCurveTo(hx-124,hy-236,hx,hy-238);g.quadraticCurveTo(hx+124,hy-236,hx+130,hy-120);g.closePath()},'#D9B566');
  S2(()=>{g.rect(hx-130,hy-150,260,28)},'#6a4a2a');g.strokeStyle='rgba(120,90,40,.5)';g.lineWidth=3;for(let a=-220;a<240;a+=26){g.beginPath();g.moveTo(hx+a,hy-104);g.lineTo(hx+a*.9,hy-132);g.stroke()}g.strokeStyle=OL;g.lineWidth=10}
 if(c.hair==='coque'){ /* cabelo preso em coque, franja lateral */
  const cl=c.id==='medico'?'#4a3326':'#2a1e1a';S2(()=>{g.arc(hx+10,hy-196,62,0,7)},cl);S2(()=>{g.moveTo(hx-170,hy-30);g.quadraticCurveTo(hx-176,hy-176,hx,hy-180);g.quadraticCurveTo(hx+170,hy-178,hx+172,hy-40);g.quadraticCurveTo(hx+120,hy-130,hx-10,hy-120);g.quadraticCurveTo(hx-110,hy-120,hx-170,hy-30)},cl)}
 if(c.hair==='topete'){ /* topete curto escuro */
  S2(()=>{g.moveTo(hx-150,hy-80);g.quadraticCurveTo(hx-150,hy-200,hx-20,hy-206);g.quadraticCurveTo(hx+130,hy-236,hx+160,hy-150);g.quadraticCurveTo(hx+120,hy-170,hx+60,hy-150);g.quadraticCurveTo(hx-60,hy-150,hx-150,hy-80)},'#3a2a22')}
 if(c.hair==='furazerka'){ /* bibico polonês cáqui (furażerka), inclinado */
  const cor=c.id==='wojtek'?'#8A7248':'#9C8556';hy-=c.orelhas?10:0;
  S2(()=>{g.moveTo(hx-150,hy-92);g.quadraticCurveTo(hx-60,hy-200,hx+70,hy-196);g.quadraticCurveTo(hx+150,hy-176,hx+160,hy-104);g.quadraticCurveTo(hx,hy-130,hx-150,hy-92)},cor);
  g.lineWidth=6;S2(()=>{g.moveTo(hx-140,hy-98);g.quadraticCurveTo(hx,hy-136,hx+156,hy-112);g.lineTo(hx+156,hy-100);g.quadraticCurveTo(hx,hy-122,hx-140,hy-86);g.closePath()},'#6E5B36');
  S2(()=>{g.moveTo(hx-60,hy-150);g.lineTo(hx-44,hy-162);g.lineTo(hx-30,hy-150);g.lineTo(hx-44,hy-138);g.closePath()},'#E8E2D0');g.lineWidth=10}
 if(c.hair==='rogatywka'){ /* quepe polonês de quatro pontas (rogatywka) com aba preta e águia */
  S2(()=>{g.moveTo(hx-140,hy-100);g.lineTo(hx-176,hy-226);g.lineTo(hx,hy-250);g.lineTo(hx+176,hy-226);g.lineTo(hx+140,hy-100);g.closePath()},'#8A7248');
  S2(()=>{g.rect(hx-142,hy-140,284,42)},'#6E5B36');
  S2(()=>{g.moveTo(hx-120,hy-96);g.quadraticCurveTo(hx,hy-120,hx+150,hy-80);g.quadraticCurveTo(hx,hy-64,hx-120,hy-96)},'#0d0d12');
  g.lineWidth=6;S2(()=>{g.moveTo(hx,hy-186);g.lineTo(hx+22,hy-164);g.lineTo(hx,hy-146);g.lineTo(hx-22,hy-164);g.closePath()},'#D9D4C4');g.lineWidth=10}
 if(c.hair==='capacete'){ /* capacete de mineiro: cúpula, aba, friso no meio e lanterna na frente (sem logo) */
  const y0=hy-hr*.55;S2(()=>{g.moveTo(hx-hr*.86,y0);g.bezierCurveTo(hx-hr*.9,hy-hr*1.45,hx-hr*.4,hy-hr*1.6,hx,hy-hr*1.6);g.bezierCurveTo(hx+hr*.4,hy-hr*1.6,hx+hr*.9,hy-hr*1.45,hx+hr*.86,y0);g.closePath()},c.capC||'#F2C230');
  g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.ellipse(hx-hr*.42,hy-hr*1.2,hr*.24,hr*.09,-.6,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(hx-hr*.16,hy-hr*1.42,hr*.05,0,7);g.fill();
  g.beginPath();g.moveTo(hx,hy-hr*1.6);g.lineTo(hx,y0);g.stroke();
  S2(()=>{g.ellipse(hx,y0,hr*1.02,hr*.14,0,0,7)},c.capC||'#F2C230');
  if(c.lamp!==false){S2(()=>{g.roundRect(hx-hr*.2,hy-hr*1.12,hr*.4,hr*.3,hr*.08)},'#3a3a40');S2(()=>{g.arc(hx,hy-hr*.97,hr*.11,0,7)},'#FFF4B0');
   const gr=g.createRadialGradient(hx,hy-hr*.97,2,hx,hy-hr*.97,hr*.5);gr.addColorStop(0,'rgba(255,244,176,.55)');gr.addColorStop(1,'rgba(255,244,176,0)');g.fillStyle=gr;g.beginPath();g.arc(hx,hy-hr*.97,hr*.5,0,7);g.fill()}
  return}
 if(c.hair==='bobby'){ /* capacete alto de guarda londrino (genérico): cúpula azul-escura, aba fina, botão no topo, emblema redondo sem brasão */
  const y0=hy-hr*.62;S2(()=>{g.moveTo(hx-hr*.62,y0);g.bezierCurveTo(hx-hr*.66,hy-hr*1.5,hx-hr*.36,hy-hr*1.82,hx,hy-hr*1.84);g.bezierCurveTo(hx+hr*.36,hy-hr*1.82,hx+hr*.66,hy-hr*1.5,hx+hr*.62,y0);g.closePath()},'#1A2236');
  S2(()=>{g.ellipse(hx,y0,hr*.86,hr*.13,0,0,7)},'#141B2E');S2(()=>{g.arc(hx,hy-hr*1.86,hr*.08,0,7)},'#C9CCD2');S2(()=>{g.arc(hx,hy-hr*1.08,hr*.17,0,7)},'#C9CCD2');return}
 if(c.hair==='capuz'){ /* capuz de parka com borda de pelo branco em volta do rosto */
  g.save();g.fillStyle=c.cor;g.strokeStyle=OL;g.lineWidth=10;g.beginPath();g.ellipse(hx,hy-6,hr*1.16,hr*1.12,0,0,7);g.ellipse(hx,hy+8,hr*.8,hr*.8,0,0,7,true);g.fill('evenodd');g.stroke();
  g.fillStyle='#F2EEE6';g.lineWidth=6;for(let i=0;i<22;i++){const a=i/22*PI*2;g.beginPath();g.arc(hx+Math.cos(a)*hr*.86,hy+8+Math.sin(a)*hr*.86,hr*.13,0,7);g.fill();g.stroke()}g.restore();g.lineWidth=10}
 if(c.hair==='boina'){ /* boina preta francesa, inclinada, com cabinho */
  S2(()=>{g.ellipse(hx+18,hy-128,186,62,-.12,0,7)},'#1D1B22');
  g.fillStyle='rgba(255,255,255,.12)';g.beginPath();g.ellipse(hx-40,hy-150,80,16,-.12,0,7);g.fill();
  g.lineWidth=7;S2(()=>{g.moveTo(hx+14,hy-188);g.lineTo(hx+20,hy-214);g.lineTo(hx+30,hy-188);g.closePath()},'#1D1B22');g.lineWidth=10}
 if(c.hair==='stahlhelm'){ /* capacete alemão Stahlhelm: cúpula e aba que desce nas laterais */
  hy-=34;
  S2(()=>{g.moveTo(hx-190,hy+6);g.lineTo(hx-168,hy-60);g.quadraticCurveTo(hx-170,hy-222,hx,hy-226);g.quadraticCurveTo(hx+170,hy-222,hx+168,hy-60);g.lineTo(hx+190,hy+6);g.quadraticCurveTo(hx+150,hy-20,hx+140,hy-62);g.quadraticCurveTo(hx,hy-88,hx-140,hy-62);g.quadraticCurveTo(hx-150,hy-20,hx-190,hy+6)},'#4E5648');
  g.fillStyle='rgba(255,255,255,.14)';g.beginPath();g.ellipse(hx-60,hy-168,50,20,-.4,0,7);g.fill();
  g.lineWidth=6;g.fillStyle='#3A4136';[[-122,-110],[122,-110]].forEach(([x,y])=>{g.beginPath();g.arc(hx+x,hy+y,9,0,7);g.fill();g.stroke()});g.lineWidth=10}
 if(c.hair==='lenco'){ /* cabelo curto + lenço amarrado na testa, pontas soltas atrás */
  S2(()=>{g.moveTo(hx-150,hy-60);g.quadraticCurveTo(hx-156,hy-196,hx,hy-200);g.quadraticCurveTo(hx+156,hy-196,hx+150,hy-60);g.quadraticCurveTo(hx+120,hy-130,hx,hy-136);g.quadraticCurveTo(hx-120,hy-130,hx-150,hy-60)},'#1e1612');
  const lc=c.lencoC||'#F2F0E8';S2(()=>{g.moveTo(hx-156,hy-96);g.quadraticCurveTo(hx,hy-150,hx+156,hy-96);g.lineTo(hx+154,hy-64);g.quadraticCurveTo(hx,hy-118,hx-154,hy-64);g.closePath()},lc);
  S2(()=>{g.moveTo(hx-150,hy-86);g.quadraticCurveTo(hx-210,hy-70,hx-230,hy-20);g.lineTo(hx-200,hy-26);g.quadraticCurveTo(hx-190,hy-64,hx-148,hy-72);g.closePath()},lc);
  S2(()=>{g.moveTo(hx-150,hy-80);g.quadraticCurveTo(hx-196,hy-50,hx-196,hy+10);g.lineTo(hx-172,hy+4);g.quadraticCurveTo(hx-170,hy-46,hx-146,hy-68);g.closePath()},lc);
  if(c.barbaB){ /* barba branca cheia (Dashrath velho) */ S2(()=>{g.moveTo(hx-128,hy+10);g.quadraticCurveTo(hx-120,hy+120,hx-60,hy+170);g.quadraticCurveTo(hx-30,hy+200,hx,hy+212);g.quadraticCurveTo(hx+30,hy+200,hx+60,hy+170);g.quadraticCurveTo(hx+120,hy+120,hx+128,hy+10);g.quadraticCurveTo(hx+90,hy+70,hx,hy+86);g.quadraticCurveTo(hx-90,hy+70,hx-128,hy+10)},c.barbaB);}}
 if(c.hair==='curto'){ /* cabelo bem curto, rente à cabeça */
  S2(()=>{g.moveTo(hx-150,hy-60);g.quadraticCurveTo(hx-156,hy-196,hx,hy-200);g.quadraticCurveTo(hx+156,hy-196,hx+150,hy-60);g.quadraticCurveTo(hx+120,hy-130,hx,hy-136);g.quadraticCurveTo(hx-120,hy-130,hx-150,hy-60)},'#1e1612');
  g.save();g.strokeStyle='rgba(255,255,255,.2)';g.lineWidth=5;g.beginPath();g.arc(hx-30,hy-150,60,3.6,4.6);g.stroke();g.restore();}
 if(c.hair==='bone'){ /* boné virado para trás: copa arredondada, aba curta atrás, botãozinho no topo e franja de cabelo na frente */
  const bc=c.boneC||'#2F6FB0';S2(()=>{g.moveTo(hx-150,hy-70);g.quadraticCurveTo(hx-158,hy-200,hx,hy-204);g.quadraticCurveTo(hx+158,hy-200,hx+150,hy-70);g.quadraticCurveTo(hx,hy-96,hx-150,hy-70)},bc);
  S2(()=>{g.moveTo(hx-140,hy-82);g.quadraticCurveTo(hx-230,hy-80,hx-250,hy-48);g.quadraticCurveTo(hx-200,hy-50,hx-120,hy-66);g.closePath()},'#1F4E80');
  S2(()=>{g.arc(hx,hy-202,12,0,7)},bc);g.save();g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=6;g.beginPath();g.moveTo(hx,hy-196);g.quadraticCurveTo(hx+70,hy-180,hx+120,hy-110);g.stroke();g.restore();
  S2(()=>{g.moveTo(hx+60,hy-86);g.quadraticCurveTo(hx+110,hy-60,hx+148,hy-66);g.quadraticCurveTo(hx+130,hy-90,hx+60,hy-86)},'#3a2a22');}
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
 if(c.rabo){g.save();g.strokeStyle=OL;g.lineWidth=8;g.fillStyle=c.rabo;g.beginPath();g.moveTo(330,by+150);g.quadraticCurveTo(420,by+130,404,by+50);g.quadraticCurveTo(396,by+20,372,by+40);g.quadraticCurveTo(388,by+90,322,by+118);g.closePath();g.fill();g.stroke();g.restore();g.strokeStyle=OL;g.lineWidth=4}
 if(c.peito==='juba'||c.peito==='mascara'){const cl=c.peito==='juba'?'#FBE3B8':'#F2F2F0';g.fillStyle=cl;g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(176,by+20);
  for(let i=0;i<=8;i++){const x=176+i*20,y=by+20+Math.sin(i/8*PI)*86;g.quadraticCurveTo(x-10,y+22,x,y)}g.lineTo(336,by+20);g.closePath();g.fill();g.stroke();g.lineWidth=4}
 if(c.peito==='casaco'){g.fillStyle='#F2F0EA';g.fillRect(170,by+2,172,26);g.strokeRect(170,by+2,172,26);g.fillStyle='#F2F0EA';[0,1,2].forEach(i=>{g.beginPath();g.arc(256,by+70+i*40,9,0,7);g.fill();g.stroke()});
  g.save();g.globalCompositeOperation='source-atop';g.fillStyle='rgba(255,255,255,.18)';for(let y=by+40;y<by+220;y+=28)g.fillRect(140,y,240,6);g.restore()}
 if(c.peito==='raspado'){g.fillStyle='rgba(180,90,70,.25)';for(let i=0;i<40;i++){const a=i*2.39,r=(i*37)%90;g.beginPath();g.arc(256+Math.cos(a)*r*.9,by+110+Math.sin(a)*r,2.4,0,7);g.fill()}
  g.fillStyle=c.cab;g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(186,by+10);g.quadraticCurveTo(256,by+50,326,by+10);g.quadraticCurveTo(256,by+28,186,by+10);g.fill();g.stroke();g.lineWidth=4}
 if(c.peito==='falhas'){[[210,by+70,30,22],[290,by+120,36,26],[236,by+170,24,18],[300,by+40,20,16]].forEach(([x,y,a,b])=>{g.fillStyle='#F1BFAF';g.beginPath();g.ellipse(x,y,a,b,.4,0,7);g.fill();g.setLineDash([5,5]);g.stroke();g.setLineDash([])})}
 if(c.peito==='nos'){g.strokeStyle='#7a4e20';g.lineWidth=7;[[206,by+60],[288,by+90],[236,by+150],[306,by+170],[256,by+40],[200,by+130]].forEach(([x,y])=>{g.beginPath();for(let a=0;a<14;a+=.5){const r=4+a*1.6;g.lineTo(x+Math.cos(a*1.7)*r,y+Math.sin(a*1.7)*r)}g.stroke()});g.strokeStyle=OL;g.lineWidth=4}
 if(c.peito==='sela'){g.save();g.globalCompositeOperation='source-atop';g.fillStyle='#C88A4A';g.beginPath();g.ellipse(256,by+200,140,90,0,0,7);g.fill();g.restore()}
 if(c.peito==='avental'){g.fillStyle='#2A8A96';g.beginPath();g.moveTo(206,by+30);g.lineTo(306,by+30);g.lineTo(320,by+210);g.lineTo(192,by+210);g.closePath();g.fill();g.stroke();g.fillStyle='#F2F0EA';g.fillRect(226,by+110,60,40);g.strokeRect(226,by+110,60,40);
  g.fillStyle='#231819';g.font='900 20px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('🐾',256,by+138);g.strokeStyle='#14505A';g.lineWidth=6;g.beginPath();g.moveTo(206,by+30);g.lineTo(216,by);g.moveTo(306,by+30);g.lineTo(296,by);g.stroke();g.strokeStyle=OL;g.lineWidth=4}
 if(c.peito==='tinta'){[['#C8302C',212,by+70,16],['#2F6FD0',300,by+110,12],['#E5B714',236,by+140,10],['#C8302C',318,by+64,7]].forEach(([cl,x,y,r])=>{g.fillStyle=cl;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.beginPath();g.arc(x+r*1.3,y+r*.7,r*.35,0,7);g.fill()})}
 if(c.peito==='listras'){g.save();g.globalCompositeOperation='source-atop';g.fillStyle='#F2F0EA';for(let i=0;i<5;i++){const w=[48,58,62,60,50][i];g.fillRect(256-w,by+34+i*30,2*w,12)};g.restore()}
 if(c.peito==='botoes'){g.fillStyle='#D9A931';[0,1,2,3].forEach(i=>[-1,1].forEach(s=>{g.beginPath();g.arc(256+s*28,by+70+i*34,7,0,7);g.fill();g.stroke()}));g.fillStyle='#C8302C';g.fillRect(196,by+46,28,8);g.fillStyle='#D9A931';g.beginPath();g.arc(300,by+60,12,0,7);g.fill();g.stroke()}
 if(c.peito==='farda'){g.fillStyle='#4e4530';g.fillRect(166,by+140,180,16);g.strokeRect(166,by+140,180,16);g.fillStyle='#B08D3C';g.fillRect(246,by+138,20,20);g.strokeRect(246,by+138,20,20);
  [[196,by+60],[290,by+60]].forEach(([x,y])=>{g.fillStyle=c.esc;g.fillRect(x,y,40,34);g.strokeRect(x,y,40,34);g.beginPath();g.moveTo(x,y+12);g.lineTo(x+40,y+12);g.stroke()});
  g.strokeStyle='#3a3020';g.lineWidth=8;g.beginPath();g.moveTo(190,by+16);g.lineTo(330,by+140);g.stroke();g.strokeStyle=OL;g.lineWidth=4;
  if(c.remendos){[[214,by+110,'#9a8a5a'],[300,by+30,'#6a5e3a']].forEach(([x,y,cl])=>{g.fillStyle=cl;g.fillRect(x,y,34,30);g.strokeRect(x,y,34,30);g.setLineDash([4,4]);g.strokeRect(x+4,y+4,26,22);g.setLineDash([])})}}
 if(c.peito==='mochila'){g.fillStyle='#2F5E9E';[[200,1],[312,-1]].forEach(([x])=>{g.fillRect(x,by+6,22,170);g.strokeRect(x,by+6,22,170)});g.fillStyle='#b8b8b8';[[205,by+90],[317,by+90]].forEach(([x,y])=>{g.fillRect(x,y,12,14);g.strokeRect(x,y,12,14)});
  g.fillStyle='#F2F0EA';g.font='900 34px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('✿',262,by+120)}
 if(c.peito==='terno'){g.fillStyle='#F2F0EA';g.beginPath();g.moveTo(226,by+6);g.lineTo(286,by+6);g.lineTo(256,by+110);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(248,by+14);g.lineTo(264,by+14);g.lineTo(268,by+90);g.lineTo(256,by+104);g.lineTo(244,by+90);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#2b2f3a';g.lineWidth=5;g.beginPath();g.moveTo(220,by+6);g.lineTo(250,by+120);g.moveTo(292,by+6);g.lineTo(262,by+120);g.stroke();g.strokeStyle=OL;g.lineWidth=4}
 if(c.peito==='xadrez'){g.save();g.globalCompositeOperation='source-atop';g.fillStyle='rgba(40,20,15,.28)';for(let x=150;x<380;x+=44)g.fillRect(x,by,14,220);for(let y=by;y<by+220;y+=44)g.fillRect(140,y,240,14);g.restore()}
 if(c.peito==='guardanapo'){g.save();g.globalCompositeOperation='source-atop';g.fillStyle='#F2F0EA';for(let i=0;i<6;i++)g.fillRect(140,by+40+i*30,232,12);g.restore();
  g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#FFFFFF';g.beginPath();g.moveTo(206,by+6);g.lineTo(306,by+6);g.lineTo(256,by+96);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(228,by+16);g.lineTo(284,by+16);g.lineTo(256,by+66);g.closePath();g.globalAlpha=.25;g.fill();g.globalAlpha=1}
 if(c.peito==='jaleco'){g.strokeStyle='#9a958a';g.lineWidth=5;g.beginPath();g.moveTo(256,by+10);g.lineTo(256,by+190);g.stroke();g.strokeStyle=OL;g.lineWidth=4;g.fillStyle='#7FB2C9';g.beginPath();g.moveTo(222,by+8);g.lineTo(290,by+8);g.lineTo(256,by+64);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#2b2b2e';g.lineWidth=7;g.beginPath();g.moveTo(214,by+14);g.quadraticCurveTo(200,by+110,246,by+120);g.stroke();g.beginPath();g.moveTo(298,by+14);g.quadraticCurveTo(314,by+90,276,by+118);g.stroke();g.fillStyle='#b8b8b8';g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.arc(262,by+124,14,0,7);g.fill();g.stroke();
  g.fillStyle='#E3DFD6';g.fillRect(300,by+70,44,40);g.strokeRect(300,by+70,44,40);g.fillStyle='#2F5E9E';g.fillRect(312,by+56,6,30);g.fillStyle='#C8302C';g.fillRect(324,by+60,6,26)}
 if(c.peito==='barriga'){g.save();g.fillStyle='#C99A68';g.beginPath();g.ellipse(262,by+118,70,86,0,0,7);g.fill();g.restore()}
 if(c.peito==='cinto'){g.fillStyle='#5a3a22';g.fillRect(170,by+140,172,18);g.strokeRect(170,by+140,172,18);g.fillStyle='#B08D3C';g.fillRect(244,by+138,24,22);g.strokeRect(244,by+138,24,22);
  g.fillStyle='#B08D3C';[0,1,2].forEach(i=>{g.beginPath();g.arc(256,by+50+i*28,6,0,7);g.fill();g.stroke()})}
 if(c.peito==='colete'){g.fillStyle='#f3f1ec';g.beginPath();g.moveTo(222,by+8);g.lineTo(290,by+8);g.lineTo(256,by+110);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(256,by+26);g.lineTo(234,by+14);g.lineTo(234,by+40);g.closePath();g.moveTo(256,by+26);g.lineTo(278,by+14);g.lineTo(278,by+40);g.closePath();g.fill();g.stroke();
  g.fillStyle='#d9d2c4';g.beginPath();g.arc(300,by+150,8,0,7);g.fill()}
 if(c.peito==='neoprene'){g.fillStyle='#F2C230';[-1,1].forEach(k=>{g.beginPath();g.moveTo(256+k*58,by+14);g.lineTo(256+k*80,by+14);g.lineTo(256+k*86,by+200);g.lineTo(256+k*62,by+200);g.closePath();g.fill();g.stroke()});g.beginPath();g.roundRect(226,by+30,60,40,10);g.fillStyle='#3a3a44';g.fill();g.stroke();}
 if(c.peito==='macacao'){g.fillStyle=c.esc;[-1,1].forEach(k=>{g.beginPath();g.roundRect(256+k*44-12,by+4,24,90,8);g.fill();g.stroke()});g.beginPath();g.roundRect(206,by+90,100,70,12);g.fill();g.stroke();
  g.fillStyle='#E8E8E0';g.fillRect(170,by+178,172,14);g.strokeRect(170,by+178,172,14);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(170,by+181,172,4)}
 if(c.peito==='refletivo'){g.fillStyle=c.vest||'#C8E83A';g.beginPath();g.moveTo(196,by+8);g.lineTo(316,by+8);g.lineTo(330,by+200);g.lineTo(182,by+200);g.closePath();g.fill();g.stroke();g.fillStyle=c.cor;g.beginPath();g.moveTo(236,by+8);g.lineTo(276,by+8);g.lineTo(256,by+80);g.closePath();g.fill();g.stroke();
  g.fillStyle='#E8E8E0';g.fillRect(186,by+120,140,14);g.fillRect(184,by+160,144,14);g.strokeRect(186,by+120,140,14);g.strokeRect(184,by+160,144,14)}
 if(c.peito==='gola'){g.fillStyle='#C8302C';g.beginPath();g.moveTo(206,by+12);g.quadraticCurveTo(256,by+40,306,by+12);g.lineTo(296,by+30);g.quadraticCurveTo(256,by+66,216,by+30);g.closePath();g.fill();g.stroke();g.lineWidth=6;g.beginPath();g.moveTo(166,by+150);g.lineTo(186,by+150);g.moveTo(326,by+150);g.lineTo(346,by+150);g.stroke();g.lineWidth=OLW}
 if(c.peito==='suspensorio'){g.fillStyle='#5a3a22';[-1,1].forEach(k=>{g.beginPath();g.moveTo(256+k*34,by+4);g.lineTo(256+k*46,by+4);g.lineTo(256+k*58,by+170);g.lineTo(256+k*44,by+170);g.closePath();g.fill();g.stroke();g.fillStyle='#D9A931';g.beginPath();g.arc(256+k*50,by+150,7,0,7);g.fill();g.stroke();g.fillStyle='#5a3a22'});
  g.fillStyle='#4a5a6a';g.beginPath();g.moveTo(170,by+170);g.lineTo(342,by+170);g.lineTo(346,by+214);g.lineTo(166,by+214);g.closePath();g.save();g.globalCompositeOperation='source-atop';g.fill();g.restore()}
 if(c.peito==='toga'){g.fillStyle='#F4F2EC';[-1,1].forEach(k=>{g.beginPath();g.moveTo(256,by+10);g.lineTo(256+k*22,by+12);g.lineTo(256+k*16,by+84);g.lineTo(256,by+80);g.closePath();g.fill();g.stroke()});
  g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=6;[-60,-20,20,60].forEach(d=>{g.beginPath();g.moveTo(256+d,by+100);g.lineTo(256+d*1.3,by+220);g.stroke()});g.strokeStyle=OL;g.lineWidth=4}
 if(c.peito==='cachecol'){g.fillStyle='#8b8f99';g.beginPath();g.moveTo(186,by+18);g.quadraticCurveTo(256,by+56,326,by+18);g.lineTo(326,by+46);g.quadraticCurveTo(256,by+84,186,by+46);g.closePath();g.fill();g.stroke();
  g.beginPath();g.moveTo(290,by+50);g.lineTo(318,by+140);g.lineTo(290,by+146);g.lineTo(272,by+56);g.closePath();g.fill();g.stroke();g.strokeStyle='rgba(0,0,0,.25)';[0,1].forEach(i=>{g.beginPath();g.moveTo(282+i*10,by+60);g.lineTo(300+i*10,by+136);g.stroke()})}}
function barba(g,c,hx,hy){g.fillStyle=c.barba;const fr=x=>{const v=Math.sin(x)*43758.5453;return v-Math.floor(v)};for(let i=0;i<260;i++){const a=PI*.15+fr(i*12.99)*PI*.7,r=105+fr(i*78.23)*52;g.globalAlpha=.32;g.beginPath();g.arc(hx+Math.cos(a)*r,hy+Math.sin(a)*r*.8,2,0,7);g.fill()}g.globalAlpha=1}
function drawProp(g,p,t){
 if(p.k==='caixote'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=7;g.fillStyle='#B07840';g.beginPath();g.roundRect(-70,-60,140,100,6);g.fill();g.stroke();g.strokeStyle='#7a4e24';g.lineWidth=5;[-25,10].forEach(y=>{g.beginPath();g.moveTo(-66,y);g.lineTo(66,y);g.stroke()});g.strokeStyle='#E8D8A8';g.lineWidth=8;g.beginPath();g.moveTo(0,-62);g.lineTo(0,42);g.stroke();g.restore();return}
 if(p.k==='martelo'){g.save();g.translate(p.x,p.y-6);const per=.9,tt=(typeof rtT!=='undefined')?rtT:t,ph=(tt%per)/per,k=ph<.7?CV.V03.f(ph/.7):1-CV.V08.f((ph-.7)/.3);g.rotate(-1.5+k*1.6);g.strokeStyle=OL;g.lineWidth=6;
  g.fillStyle='#8a5a32';g.beginPath();g.roundRect(-8,-150,16,160,6);g.fill();g.stroke();g.fillStyle='#5a5e66';g.beginPath();g.roundRect(-44,-186,88,44,8);g.fill();g.stroke();g.fillStyle='rgba(255,255,255,.35)';g.fillRect(-36,-180,60,8);g.restore();return}

 if(p.k==='maquina'){g.save();g.translate(p.x,p.y-10);g.rotate(-.5+Math.sin(t*40)*.03);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#2F5E9E';g.beginPath();g.roundRect(-22,-120,44,150,18);g.fill();g.stroke();g.fillStyle='#b9c0c7';g.beginPath();g.rect(-26,-140,52,24);g.fill();g.stroke();
  g.fillStyle='#e8ecef';for(let x=-22;x<24;x+=8)g.fillRect(x,-148,4,10);g.fillStyle='#8ad16a';g.beginPath();g.arc(0,-40,6,0,7);g.fill();g.restore();return}
 if(p.k==='escova'){g.save();g.translate(p.x,p.y-10);g.rotate(-.6+Math.sin(t*9)*.25);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#E0303A';g.beginPath();g.roundRect(-9,-40,18,90,6);g.fill();g.stroke();g.fillStyle='#E0303A';g.beginPath();g.roundRect(-46,-92,92,52,12);g.fill();g.stroke();
  g.strokeStyle='#d0d4d8';g.lineWidth=3;for(let x=-38;x<40;x+=8){g.beginPath();g.moveTo(x,-92);g.lineTo(x,-108);g.stroke()}g.restore();return}
 if(p.k==='tesoura'){g.save();g.translate(p.x,p.y-20);const o=Math.abs(Math.sin(t*8))*.35;g.strokeStyle=OL;g.lineWidth=6;[-1,1].forEach(s=>{g.save();g.rotate(-.3+s*o);g.fillStyle='#d0d4d8';g.beginPath();g.moveTo(-4,0);g.lineTo(4,0);g.lineTo(2,-120);g.lineTo(-2,-120);g.closePath();g.fill();g.stroke();g.fillStyle='#E5B714';g.beginPath();g.arc(s*14,26,16,0,7);g.fill();g.stroke();g.restore()});g.restore();return}
 if(p.k==='rifle'){g.save();g.translate(p.x,p.y);g.rotate(-.9);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#6a4a2a';g.beginPath();g.moveTo(-150,-14);g.lineTo(10,-12);g.lineTo(30,10);g.lineTo(-40,14);g.lineTo(-150,22);g.closePath();g.fill();g.stroke();g.fillStyle='#3a3a3e';g.beginPath();g.rect(10,-12,170,14);g.fill();g.stroke();g.beginPath();g.rect(-10,-18,40,8);g.fill();g.stroke();g.restore();return}
 if(p.k==='panfleto'){g.save();g.translate(p.x,p.y-20);g.rotate(-.15+Math.sin(t*3)*.05);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#F4EFE2';g.beginPath();g.rect(-46,-70,92,110);g.fill();g.stroke();g.fillStyle='#C8302C';g.fillRect(-36,-58,72,16);g.fillStyle='#231819';for(let y=-30;y<30;y+=12)g.fillRect(-36,y,72-((y+40)%30),5);g.restore();return}
 if(p.k==='camera'){g.save();g.translate(p.x,p.y-30);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#2b2b2e';g.beginPath();g.roundRect(-50,-34,100,64,10);g.fill();g.stroke();g.fillStyle='#9aa3ad';g.beginPath();g.arc(6,-2,24,0,7);g.fill();g.stroke();g.fillStyle='#26314d';g.beginPath();g.arc(6,-2,13,0,7);g.fill();g.fillStyle='#b8b8b8';g.fillRect(-42,-46,26,12);g.strokeRect(-42,-46,26,12);g.restore();return}
 if(p.k==='livro'){g.save();g.translate(p.x,p.y-20);g.rotate(-.1);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#2F5E9E';g.beginPath();g.rect(-56,-44,112,80);g.fill();g.stroke();g.fillStyle='#F4EFE2';g.fillRect(-50,28,100,8);g.fillStyle='#D9A931';g.fillRect(-36,-24,72,10);g.restore();return}
 if(p.k==='garfo'){g.save();g.translate(p.x,p.y);g.rotate(-.15);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#D8DDE3';g.beginPath();g.roundRect(-9,-40,18,110,6);g.fill();g.stroke();g.beginPath();g.moveTo(-30,-40);g.lineTo(30,-40);g.lineTo(26,-70);g.lineTo(-26,-70);g.closePath();g.fill();g.stroke();
  [-22,-7,7,22].forEach(x=>{g.beginPath();g.roundRect(x-5,-150,10,84,4);g.fill();g.stroke()});g.fillStyle='rgba(255,255,255,.7)';g.fillRect(-4,-30,4,80);g.restore();return}
 if(p.k==='pedaco'){g.save();g.translate(p.x,p.y-20);g.rotate(Math.sin(t*4)*.08);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#F2F0EA';g.beginPath();g.moveTo(-50,-30);g.lineTo(40,-44);g.lineTo(56,10);g.lineTo(10,38);g.lineTo(-44,22);g.closePath();g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(-48,-6);g.lineTo(50,-20);g.lineTo(54,-4);g.lineTo(-46,10);g.closePath();g.fill();g.fillStyle='#9aa3ad';[[-30,-14],[20,-24],[30,16]].forEach(([x,y])=>{g.beginPath();g.arc(x,y,5,0,7);g.fill()});g.restore();return}
 if(p.k==='serra'){g.save();g.translate(p.x,p.y);g.rotate(-.35+Math.sin(t*14)*.12);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#C8302C';g.beginPath();g.roundRect(-14,-20,28,70,8);g.fill();g.stroke();g.fillStyle='#9aa3ad';g.beginPath();g.moveTo(-6,-20);g.lineTo(-6,-170);g.lineTo(54,-170);g.lineTo(54,-150);g.lineTo(10,-150);g.lineTo(10,-20);g.closePath();g.fill();g.stroke();
  g.fillStyle='#cfd5db';g.beginPath();g.moveTo(50,-150);g.lineTo(50,-20);for(let y=-20;y>-150;y-=12){g.lineTo(58,y-6);g.lineTo(50,y-12)}g.closePath();g.fill();g.stroke();g.restore();return}
 if(p.k==='copo'){g.save();g.translate(p.x,p.y);g.rotate(-.1);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='rgba(200,230,250,.9)';g.beginPath();g.moveTo(-34,-90);g.lineTo(34,-90);g.lineTo(26,10);g.lineTo(-26,10);g.closePath();g.fill();g.stroke();g.fillStyle='#6FB7E0';g.beginPath();g.moveTo(-31,-60);g.lineTo(31,-60);g.lineTo(26,6);g.lineTo(-26,6);g.closePath();g.fill();
  g.fillStyle='#E5B714';g.fillRect(-30,-66,60,8);g.fillStyle='#9aa3ad';[[-10,-20],[8,-34],[4,-6]].forEach(([x,y])=>{g.fillRect(x-7,y-5,14,10)});g.fillStyle='rgba(255,255,255,.6)';g.fillRect(-24,-84,6,80);g.restore();return}
 if(p.k==='prancheta'){g.save();g.translate(p.x,p.y-30);g.rotate(-.12);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#8a5a32';g.beginPath();g.roundRect(-46,-64,92,124,6);g.fill();g.stroke();g.fillStyle='#F4EFE2';g.fillRect(-36,-48,72,98);g.fillStyle='#b8b8b8';g.beginPath();g.roundRect(-20,-72,40,18,4);g.fill();g.stroke();g.strokeStyle='#2F5E9E';g.lineWidth=4;for(let y=-34;y<40;y+=16){g.beginPath();g.moveTo(-28,y);g.lineTo(26,y);g.stroke()}g.restore();return}
 if(p.k==='banana'){g.save();g.translate(p.x,p.y-20);g.rotate(.4);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#F2CF3A';g.beginPath();g.moveTo(-60,-30);g.quadraticCurveTo(0,40,64,-34);g.quadraticCurveTo(0,10,-60,-30);g.closePath();g.fill();g.stroke();g.fillStyle='#5a3a22';g.fillRect(58,-42,12,12);g.restore();return}
 if(p.k==='caixa'){g.save();g.translate(p.x,p.y+10);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#7C6A3E';g.beginPath();g.rect(-78,-60,156,92);g.fill();g.stroke();g.lineWidth=4;g.beginPath();g.moveTo(-78,-30);g.lineTo(78,-30);g.stroke();g.fillStyle='#E5B714';g.font='900 26px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('25 PDR',0,12);g.restore();return}
 if(p.k==='cerveja'){g.save();g.translate(p.x,p.y);g.rotate(-.25);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#6B3A12';g.beginPath();g.moveTo(-18,0);g.lineTo(-18,-60);g.quadraticCurveTo(-18,-78,-8,-86);g.lineTo(-8,-108);g.lineTo(8,-108);g.lineTo(8,-86);g.quadraticCurveTo(18,-78,18,-60);g.lineTo(18,0);g.closePath();g.fill();g.stroke();g.fillStyle='#E8D8A8';g.fillRect(-16,-50,32,24);g.strokeRect(-16,-50,32,24);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(-12,-80,6,60);g.restore();return}
 if(p.k==='cigarro'){g.save();g.translate(p.x,p.y-30);g.rotate(-.3);g.strokeStyle=OL;g.lineWidth=4;g.fillStyle='#F2F0EA';g.fillRect(-40,-7,64,14);g.strokeRect(-40,-7,64,14);g.fillStyle='#D9A931';g.fillRect(24,-7,18,14);g.strokeRect(24,-7,18,14);g.fillStyle='#FF7A2A';g.beginPath();g.arc(-42,0,6,0,7);g.fill();g.strokeStyle='rgba(200,200,200,.6)';g.lineWidth=5;g.beginPath();g.moveTo(-46,-6);g.bezierCurveTo(-60,-30+Math.sin(t*3)*6,-36,-50,-52,-80);g.stroke();g.restore();return}
 if(p.k==='mamadeira'){g.save();g.translate(p.x,p.y);g.rotate(-.4);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#F4EFE2';g.beginPath();g.roundRect(-20,-70,40,74,8);g.fill();g.stroke();g.fillStyle='#E8D2AE';g.fillRect(-18,-30,36,32);g.fillStyle='#C8302C';g.beginPath();g.moveTo(-10,-70);g.quadraticCurveTo(0,-104,10,-70);g.closePath();g.fill();g.stroke();g.restore();return}
 if(p.k==='pincel'){g.save();g.translate(p.x,p.y);g.rotate(-.5+Math.sin(t*5)*.15);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#8a5a32';g.beginPath();g.roundRect(-7,-90,14,80,5);g.fill();g.stroke();g.fillStyle='#b8b8b8';g.beginPath();g.rect(-9,-104,18,16);g.fill();g.stroke();g.fillStyle='#C8302C';g.beginPath();g.moveTo(-9,-104);g.quadraticCurveTo(0,-140,9,-104);g.closePath();g.fill();g.stroke();g.restore();return}
 if(p.k==='binoculo'){g.save();g.translate(p.x,p.y-40);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#3e4436';[-24,24].forEach(x=>{g.beginPath();g.roundRect(x-20,-34,40,64,10);g.fill();g.stroke()});g.fillStyle='#7aa0d0';[-24,24].forEach(x=>{g.beginPath();g.ellipse(x,-34,16,6,0,0,7);g.fill();g.stroke()});g.restore();return}
 if(p.k==='microfone'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#9a9a9a';g.beginPath();g.roundRect(-7,-70,14,66,4);g.fill();g.stroke();g.fillStyle='#2b2b2e';g.beginPath();g.ellipse(0,-90,24,28,0,0,7);g.fill();g.stroke();g.strokeStyle='#6a6a6a';g.lineWidth=2;for(let y=-108;y<-72;y+=8){g.beginPath();g.moveTo(-18,y);g.lineTo(18,y);g.stroke()}g.restore();return}
 if(p.k==='mala'){g.save();g.translate(p.x,p.y);g.rotate(Math.sin(t*6)*.05);g.strokeStyle=OL;g.lineWidth=6;g.fillStyle='#7a4e2e';g.beginPath();g.roundRect(-50,14,100,74,8);g.fill();g.stroke();g.beginPath();g.moveTo(-16,14);g.lineTo(-16,0);g.lineTo(16,0);g.lineTo(16,14);g.stroke();
  g.fillStyle='#B08D3C';g.fillRect(-46,40,92,6);g.restore();return}
 if(p.k==='notas'){g.save();g.translate(p.x,p.y);g.strokeStyle=OL;g.lineWidth=4;[-.35,0,.3].forEach((a,i)=>{g.save();g.rotate(a);g.fillStyle=['#c9d6a3','#a9c3e0','#e8d8a8'][i];g.beginPath();g.roundRect(-36,-74,72,52,5);g.fill();g.stroke();g.fillStyle='#231819';g.font='900 18px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('100',0,-40);g.restore()});g.restore();return}
 if(p.k==='papel'){g.save();g.translate(p.x,p.y);g.rotate(-.2);g.strokeStyle=OL;g.lineWidth=4;g.fillStyle='#efe6cf';g.beginPath();g.rect(-30,-80,64,84);g.fill();g.stroke();g.strokeStyle='#C8302C';g.strokeRect(-24,-40,52,16);g.restore();return}}
/* figurantes em coro (M11): mesmos desenhos do personagem, vários cartões no 3D */
const EXTRAS=[];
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
 const cx=250,cy=622+br*.5-bob+(c.deita?118:0),rx=126,ry=78,by=cy;
 const cor=c.pelo||c.cor,esc=c.peloS||c.esc,perna=c.perna||cor,pernaS=c.pernaS||esc;
 g.save();
 /* patas do lado de lá (mais escuras), atrás do corpo */
 const sw=k=>s*26*k;
 if(c.deita){[[180,0],[300,0]].forEach(([x])=>{g.fillStyle=pernaS;g.strokeStyle=OL;g.lineWidth=OLW;g.beginPath();g.ellipse(x,GYp-22,40,20,0,0,7);g.fill();g.stroke()})}else{dogLeg(g,[[300,cy+30],[302+sw(-1),GYp-70],[296+sw(-1.2),GYp-10]],pernaS,28);
 dogLeg(g,[[186,cy+34],[164+sw(1),cy+120],[176+sw(1.2),GYp-10]],pernaS,30);}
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
 if(c.arreio){g.fillStyle='#C8302C';g.fillRect(cx+40,cy-ry*1.2,22,ry*2.4);g.fillRect(cx-rx,cy-ry*.62,rx*2,16)}
 g.restore();
 g.lineWidth=OLW;g.strokeStyle=OL;dogBody(g,cx,cy,rx,ry);g.stroke();
 /* pelo da linha das costas (ar de pelagem) */
 if(!['raspado','casaco'].includes(P)&&c.pelagem!==false){g.strokeStyle=OL;g.lineWidth=5;g.lineCap='round';[[-80,-74],[-30,-84],[20,-82]].forEach(([dx,dy])=>{g.beginPath();g.moveTo(cx+dx,cy+dy+14);g.lineTo(cx+dx+10,cy+dy+30);g.stroke()})}
 /* patas do lado de cá: dianteira reta, traseira com jarrete */
 if(c.deita){g.fillStyle=perna;g.strokeStyle=OL;g.lineWidth=OLW;g.beginPath();g.roundRect(cx+40,GYp-44,150,40,20);g.fill();g.stroke();g.beginPath();g.ellipse(cx-80,GYp-24,46,22,0,0,7);g.fill();g.stroke()}else{dogLeg(g,[[cx-70,cy+28],[cx-96-sw(1),cy+104],[cx-80-sw(1.2),GYp-10]],perna,34);
 dogLeg(g,[[cx+74,cy+38],[cx+80-sw(-1),GYp-60],[cx+76-sw(-1.2),GYp-10]],perna,32);}
 /* juba (lulu): babado de pelo em volta do pescoço */
 if(P==='juba'){const R=[];for(let i=0;i<11;i++){const a=-.4+i/10*PI*1.25;R.push([cx+112+Math.cos(a)*48,cy-58+Math.sin(a)*46])}plume(g,R,30,30,c.juba||'#FBE3B8')}
 if(P==='casaco'){g.fillStyle='#F2F0EA';g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.ellipse(cx+100,cy-30,22,44,.3,0,7);g.fill();g.stroke()}
 if(c.gravata){g.save();g.translate(cx+108,cy-62);g.rotate(.5);g.fillStyle='#C8302C';g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(0,0);g.lineTo(-34,-20);g.lineTo(-34,20);g.closePath();g.moveTo(0,0);g.lineTo(34,-20);g.lineTo(34,20);g.closePath();g.fill();g.stroke();g.beginPath();g.arc(0,0,10,0,7);g.fill();g.stroke();g.restore()}
 /* cabeça em 3/4, na frente e no alto; focinho comprido para a frente */
 const hx=256,hy=226,hr=148,HS=c.cabE||.6,HX=cx+124+(c.fareja?18:0),HY=cy-150+br*.4-bob*.3+(c.fareja?118:0);
 c.lkt=(c.lkt||0)+dt;if(c.look!==c.lkT){c.lkF=c.lookV||0;c.lkT=c.look;c.lkt=0}c.lookV=lp(c.lkF||0,c.look||0,CV.suave.f(cl01(c.lkt/.3)));
 g.save();g.translate(HX,HY);g.rotate(c.fareja?.38+.05*Math.sin(t*14):(c.inclina?-.22:(c.exp==='desconfiado'?-.08:0)));g.scale(HS,HS);g.translate(-hx,-hy);
 if(c.orelhas)orelhas(g,c,hx-10,hy,hr*.92);g.fillStyle=c.cabS||TOK.sombra;headPath(g,hx,hy,hr);g.fill();
 g.save();headPath(g,hx,hy,hr);g.clip();g.fillStyle=c.cab||TOK.cabeca;g.beginPath();g.ellipse(hx-hr*.08,hy-hr*.14,hr*1.0,hr*.94,0,0,7);g.fill();g.restore();
 if(c.focBranco){g.save();headPath(g,hx,hy,hr);g.clip();g.fillStyle='#F4F2EE';g.beginPath();g.ellipse(hx+44,hy-30,30,110,.18,0,7);g.fill();g.restore()}
 g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();
 hair(g,c,hx,hy,hr);
 g.save();g.translate(30+c.lookV*20,-14);face(g,c,hx,hy,t);g.restore();
 focinhoQ(g,c,hx,hy);
 g.restore();
 g.restore()}
/* brilho do personagem (pedido do usuário: textura mais brilhosa). Continua 2D chapado: só um reflexo especular desenhado
   dentro do contorno do corpo (faixa clara na borda iluminada, mancha de brilho e pontinho), sem degradê de volume 3D. */
function brilho(g,c,by){const B=BODY;if(!B)return;g.save();beanPath(g,B.cx,by,B.w,B.h);g.clip();
 g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.ellipse(B.cx+L2D.x*B.w*.2,by+B.h*.34,B.w*.42,B.h*.5,0,0,7);g.fill();
 g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.ellipse(B.cx+L2D.x*B.w*.34,by+B.h*.3,B.w*.07,B.h*.2,-.18*L2D.x,0,7);g.fill();
 g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.ellipse(B.cx+L2D.x*B.w*.3,by+B.h*.08,B.w*.045,B.w*.035,0,0,7);g.fill();
 g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=B.w*.04;beanPath(g,B.cx+L2D.x*B.w*.05,by-B.h*.02,B.w,B.h);g.stroke();g.restore()}
function brilhoCab(g,hx,hy,hr){g.save();headPath(g,hx,hy,hr);g.clip();
 g.fillStyle='rgba(255,255,255,1)';g.beginPath();g.ellipse(hx+L2D.x*hr*.5,hy-hr*.45,hr*.16,hr*.09,.7*L2D.x,0,7);g.fill();g.restore()}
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
