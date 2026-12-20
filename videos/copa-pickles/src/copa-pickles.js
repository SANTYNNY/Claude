/* gradação: feita no realce.js (07-paleta F) */
const GRADE='';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: O cachorro que achou a taça da Copa (biblioteca: CEN-82 salão de exposição, CEN-83 rua de Londres, CEN-84 sede no Rio, CEN-97 estúdio de TV, CEN-98 banquete, CEN-99 mapa-mesa) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo, no padrão das referências 06–10:
   cenários cheios, chão que reflete, luz quente pontual, luz de persiana, contraluz. */
const CT={};
{
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const sombra=o=>{o.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});return o};
/* ---------- texturas ---------- */
const TXC={
 piso:cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=226+sr()*14;g.fillStyle=`rgb(${v},${v-4},${v-10})`;g.fillRect(x*s,y*s,s,s)}g.fillStyle='#b9b2a6';for(let i=0;i<=8;i++){g.fillRect(i*s-2,0,4,h);g.fillRect(0,i*s-2,w,4)}suja(g,w,h,.2)}),
 azulejo:cvs(512,512,(g,w,h)=>{const s=42.6;for(let y=0;y<12;y++)for(let x=0;x<12;x++){const v=sr()*14;g.fillStyle=`rgb(${38+v},${150+v},${158+v})`;g.fillRect(x*s,y*s,s,s);g.fillStyle='rgba(255,255,255,.18)';g.fillRect(x*s+4,y*s+4,s*.4,4)}g.fillStyle='#e8efe9';for(let i=0;i<=12;i++){g.fillRect(i*s-1.5,0,3,h);g.fillRect(0,i*s-1.5,w,3)}}),
 parede:cvs(512,512,(g,w,h)=>{g.fillStyle='#F3E6CF';g.fillRect(0,0,w,h);for(let i=0;i<4000;i++){g.fillStyle=`rgba(${sr()<.5?255:180},${sr()<.5?240:160},200,.06)`;g.fillRect(sr()*w,sr()*h,2,2)}}),
 asfalto:cvs(512,512,(g,w,h)=>{g.fillStyle='#4a4d55';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=50+sr()*60;g.fillStyle=`rgba(${v},${v},${v+6},.5)`;g.fillRect(sr()*w,sr()*h,2,2)}suja(g,w,h,.5)}),
 calcada:cvs(512,512,(g,w,h)=>{g.fillStyle='#d9d2c4';g.fillRect(0,0,w,h);const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=200+sr()*30;g.fillStyle=`rgb(${v},${v-6},${v-16})`;g.fillRect(x*s+2,y*s+2,s-4,s-4)}suja(g,w,h,.3)}),
 madeira:cvs(512,512,(g,w,h)=>{for(let y=0;y<8;y++){const v=sr()*20;g.fillStyle=`rgb(${150+v},${96+v},${58+v})`;g.fillRect(0,y*64,w,64);g.strokeStyle='rgba(60,30,10,.25)';for(let k=0;k<6;k++){g.beginPath();g.moveTo(0,y*64+8+k*9);g.bezierCurveTo(w*.3,y*64+4+k*9,w*.6,y*64+14+k*9,w,y*64+8+k*9);g.stroke()}g.fillStyle='#5a3a22';g.fillRect(0,y*64,w,3);g.fillRect((y*173)%w,y*64,3,64)}}),
 tapete:cvs(512,512,(g,w,h)=>{g.fillStyle='#C8442C';g.fillRect(0,0,w,h);g.strokeStyle='#F2C230';g.lineWidth=18;g.strokeRect(30,30,w-60,h-60);g.strokeStyle='#2F5E9E';g.lineWidth=10;g.strokeRect(70,70,w-140,h-140);g.fillStyle='#F2C230';for(let i=0;i<5;i++){g.beginPath();g.arc(w/2,h/2,40+i*30,0,7);g.globalAlpha=.25;g.fill()}g.globalAlpha=1}),
 pata:cvs(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='rgba(60,40,30,.75)';g.beginPath();g.ellipse(64,80,26,22,0,0,7);g.fill();[[34,44],[54,30],[76,30],[96,44]].forEach(([x,y])=>{g.beginPath();g.ellipse(x,y,10,13,0,0,7);g.fill()})})};
/* ---------- placas (placas de texto 3D com pop V11) ---------- */
const placa=(txt,w,h,o)=>{const p=textPlane(txt,w,h,Object.assign({W:1024,cast:false,fs:Math.min(260,Math.round(1300/Math.max(4,txt.length)))},o));p.visible=false;return p};
const pop=(m,t,t0=.15,d=.4)=>{if(m.userData.s0==null)m.userData.s0=m.scale.x>.01?m.scale.x:1;m.visible=t>=t0;m.scale.setScalar(m.userData.s0*Math.max(.001,CV.V11.f(cl01((t-t0)/d))))};
CT.todas=[];const reg=p=>{CT.todas.push(p);return p};

/* ---------- texturas novas ---------- */
const sala3=(gp,W,D,H,pM,o={})=>{const fl=plane(W,D,o.piso||bump(std({map:rep(TXC.madeira,3,3),roughness:.35}),.02),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#e8e0d4',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});return fl};
/* parede do fundo com vão de janela (x0..x1, y0..y1) */
const paredeJanela=(gp,W,H,z,pM,x0,x1,y0,y1)=>{const P=(w,h,x,y)=>{const m=plane(w,h,pM,gp);m.position.set(x,y,z)};
 P(x0+W/2,H,(-W/2+x0)/2,H/2);P(W/2-x1,H,(x1+W/2)/2,H/2);P(x1-x0,y0,(x0+x1)/2,y0/2);P(x1-x0,H-y1,(x0+x1)/2,(y1+H)/2);
 const fM=std({color:'#f4f1ea',roughness:.5});box(x1-x0+.16,.1,.18,fM,(x0+x1)/2,y0,z,gp);box(x1-x0+.16,.1,.14,fM,(x0+x1)/2,y1,z,gp);[x0,(x0+x1)/2,x1].forEach(x=>box(.08,y1-y0,.12,fM,x,(y0+y1)/2,z,gp));box(x1-x0,.06,.1,fM,(x0+x1)/2,(y0+y1)/2,z,gp)};
/* prédios 3D lá fora: janelas acesas (noite) ou fachada clara (dia) */

/* ================= Cenários do roteiro 21 "O cachorro que achou a taça da Copa": CEN-82, 83, 84, 97, 98, 99 ================= */
/* ---------- texturas novas ---------- */
TXC.tijolo=cvs(512,512,(g,w,h)=>{g.fillStyle='#d9cfc0';g.fillRect(0,0,w,h);const bw=64,bh=26;for(let y=0;y<h/bh;y++)for(let x=-1;x<w/bw+1;x++){const v=sr()*30;g.fillStyle=`rgb(${150+v},${70+v*.6},${48+v*.4})`;g.fillRect(x*bw+(y%2?bw/2:0)+3,y*bh+3,bw-6,bh-6)}suja(g,w,h,.35)});
TXC.folhas=cvs(512,512,(g,w,h)=>{g.fillStyle='#2E6A2E';g.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const v=sr();g.fillStyle=v<.3?'#4E9A3E':v<.6?'#3A7E34':v<.85?'#24541F':'#7CC05A';g.beginPath();g.ellipse(sr()*w,sr()*h,5+sr()*6,3+sr()*3,sr()*3,0,7);g.fill()}});
TXC.parquet=cvs(512,512,(g,w,h)=>{const s=64;for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=sr()*24,hz=(x+y)%2;g.fillStyle=`rgb(${120+v},${72+v},${40+v})`;g.fillRect(x*s,y*s,s,s);g.strokeStyle='rgba(50,25,10,.35)';for(let k=8;k<s;k+=16){g.beginPath();if(hz){g.moveTo(x*s,y*s+k);g.lineTo(x*s+s,y*s+k)}else{g.moveTo(x*s+k,y*s);g.lineTo(x*s+k,y*s+s)}g.stroke()}}});
TXC.jornal=cvs(512,512,(g,w,h)=>{g.fillStyle='#ece6d6';g.fillRect(0,0,w,h);g.fillStyle='#2b2b2e';g.fillRect(24,24,w-48,40);
 for(let c=0;c<3;c++)for(let y=90;y<h-20;y+=14){if(c===1&&y>150&&y<330)continue;g.fillStyle='rgba(60,60,66,.55)';g.fillRect(24+c*160,y,140-(sr()<.15?50:0),6)}
 g.fillStyle='#9a968c';g.fillRect(184,150,140,180);suja(g,w,h,.25)});
TXC.papelParede=cvs(512,512,(g,w,h)=>{g.fillStyle='#E8D6A8';g.fillRect(0,0,w,h);g.fillStyle='#D9B878';for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.beginPath();g.ellipse(x*64+(y%2?32:0),y*64+32,12,20,0,0,7);g.fill()}g.strokeStyle='rgba(160,110,60,.35)';g.lineWidth=3;for(let x=0;x<w;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}});
TXC.oceano=cvs(1024,1024,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,100,w/2,h/2,700);gr.addColorStop(0,'#3B8FD0');gr.addColorStop(1,'#1E5C9E');g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.strokeStyle='rgba(255,255,255,.14)';g.lineWidth=2;for(let i=0;i<=12;i++){g.beginPath();g.moveTo(i*w/12,0);g.lineTo(i*w/12,h);g.stroke();g.beginPath();g.moveTo(0,i*h/12);g.lineTo(w,i*h/12);g.stroke()}
 g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=3;for(let i=0;i<60;i++){const x=sr()*w,y=sr()*h;g.beginPath();g.arc(x,y,12,PI*1.1,PI*1.9);g.stroke();g.beginPath();g.arc(x+22,y,12,PI*1.1,PI*1.9);g.stroke()}});
TXC.carpete=cvs(512,512,(g,w,h)=>{g.fillStyle='#5A2A3A';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr()*40;g.fillStyle=`rgba(${110+v},${60+v},${80+v},.4)`;g.fillRect(sr()*w,sr()*h,2,2)}});
/* bilhete de resgate: recortes coloridos colados, sem letras */
TXC.bilhete=cvs(512,384,(g,w,h)=>{g.fillStyle='#f4efe2';g.fillRect(0,0,w,h);const cs=['#E0303A','#2F8FD0','#F2C230','#231819','#3EAA6E','#E86AA8'];
 for(let r=0;r<5;r++){let x=30;while(x<w-60){const bw=26+sr()*30,bh=40+sr()*14;g.save();g.translate(x+bw/2,50+r*64);g.rotate((sr()-.5)*.3);g.fillStyle=cs[Math.floor(sr()*cs.length)];g.fillRect(-bw/2,-bh/2,bw,bh);g.restore();x+=bw+6+(sr()<.2?24:0)}}});
/* foto do Pickles para os jornais: silhueta 4 patas, preto e branco */
TXC.fotoCao=cvs(512,512,(g,w,h)=>{g.fillStyle='#ece6d6';g.fillRect(0,0,w,h);g.fillStyle='#2b2b2e';g.fillRect(20,20,w-40,60);for(let y=110;y<h-20;y+=16){g.fillStyle='rgba(60,60,66,.5)';g.fillRect(20,y,150,7);g.fillRect(w-170,y,150,7)}
 g.fillStyle='#bdb7aa';g.fillRect(185,110,142,190);g.fillStyle='#231819';g.beginPath();g.ellipse(250,220,46,26,0,0,7);g.fill();g.beginPath();g.ellipse(292,180,20,22,0,0,7);g.fill();g.beginPath();g.ellipse(312,190,16,9,.2,0,7);g.fill();
 g.fillStyle='#f4f2ee';g.beginPath();g.ellipse(282,212,12,18,0,0,7);g.fill();g.strokeStyle='#231819';g.lineWidth=7;[[220,240],[236,240],[266,240],[282,236]].forEach(([x,y])=>{g.beginPath();g.moveTo(x,y);g.lineTo(x,276);g.stroke()});g.beginPath();g.moveTo(206,214);g.quadraticCurveTo(186,236,192,262);g.stroke();
 g.fillStyle='#F2C230';g.beginPath();g.moveTo(214,262);g.lineTo(236,262);g.lineTo(232,290);g.lineTo(218,290);g.closePath();g.fill()});
const OURO=()=>std({color:'#F2C230',metalness:.85,roughness:.22,emissive:'#7a5208',emissiveIntensity:.25});
/* a taça: objeto original e estilizado (figura alada dourada segurando um vaso), base de pedra azul sem logo nem inscrição */
function taca(s=1){const t=new T.Group(),o=OURO();
 cyl(.11,.13,.12,std({color:'#2a4fa0',roughness:.35,metalness:.2}),0,.06,0,t,8);cyl(.1,.1,.02,o,0,.13,0,t,8);
 const corpo=new T.Mesh(new T.LatheGeometry([[0,.14],[.06,.15],[.045,.2],[.035,.27],[.05,.31],[.03,.34],[0,.35]].map(([x,y])=>new T.Vector2(x,y)),20),o);t.add(corpo);
 [-1,1].forEach(k=>{const a=new T.Mesh(new T.SphereGeometry(.07,14,10),o);a.scale.set(.35,1.25,.7);a.position.set(k*.05,.33,-.01);a.rotation.z=-k*.55;t.add(a)});
 const vaso=new T.Mesh(new T.LatheGeometry([[0,.36],[.03,.37],[.05,.4],[.085,.47],[.095,.5],[.09,.51]].map(([x,y])=>new T.Vector2(x,y)),24),o);vaso.material.side=T.DoubleSide;t.add(vaso);
 t.scale.setScalar(s*1.6);sombra(t);return t}
const cerca=(gp,x0,x1,z,h=1.1,d=.7)=>{const m=bump(std({map:rep(TXC.folhas,Math.round((x1-x0)/1.2),1),roughness:.9}),.06);box(x1-x0,h,d,m,(x0+x1)/2,h/2,z,gp);
 for(let x=x0;x<x1;x+=.32){const b=new T.Mesh(new T.SphereGeometry(.22+sr()*.1,10,8),m);b.position.set(x+sr()*.1,h-.05+sr()*.12,z+(sr()-.5)*d*.8);b.castShadow=true;gp.add(b);
  const f=new T.Mesh(new T.SphereGeometry(.16+sr()*.06,10,8),m);f.position.set(x+.15,.2+sr()*.7,z+d/2-.02);gp.add(f)}};
const poste=(gp,x,z,noite)=>{const pm=std({color:'#232628',metalness:.5,roughness:.5});cyl(.06,.09,3.2,pm,x,1.6,z,gp,10);cyl(.14,.14,.12,pm,x,.06,z,gp,10);box(.5,.05,.05,pm,x+.22,3.1,z,gp);
 const lt=new T.Group();box(.26,.04,.26,pm,0,.2,0,lt);box(.2,.3,.2,emis(noite?'#FFD27A':'#e8e2c8',noite?2.2:.2),0,0,0,lt);box(.24,.03,.24,pm,0,-.16,0,lt);lt.position.set(x+.44,2.85,z);gp.add(lt);
 if(noite){const l=new T.PointLight('#FFC870',1.3,6,2);l.position.set(x+.44,2.7,z+.3);gp.add(l);const gl=glowSpr('#FFD27A',1.4,.8);gl.position.set(x+.44,2.85,z+.05);gp.add(gl)}};
const casas=(gp,z,noite)=>{const portas=['#B0302C','#2A5A9E','#2E7A4E','#1E1E22','#B0302C','#E0A830'];
 for(let i=0;i<8;i++){const x=-14+i*4,c=new T.Group(),H=6.4;box(4,H,3,std({map:rep(TXC.tijolo,3,4),roughness:.85}),0,H/2,0,c);
  const tel=new T.Mesh(new T.CylinderGeometry(.01,2.3,1.4,4,1),std({color:'#4a3e3a',roughness:.8}));tel.rotation.y=PI/4;tel.scale.z=.7;tel.position.y=H+.7;c.add(tel);
  box(.5,1,.5,std({map:rep(TXC.tijolo,1,1)}),1.2,H+.9,0,c);[-.12,.12].forEach(k=>cyl(.07,.07,.3,std({color:'#B0502E'}),1.2+k,H+1.5,0,c,8));
  box(.95,2.0,.08,std({color:portas[i%6],roughness:.4}),-.9,1.0,1.52,c);box(1.15,.12,.2,std({color:'#f2f0ea'}),-.9,2.06,1.55,c);cyl(.04,.04,.04,std({color:'#caa65a',metalness:.8}),-.6,1.0,1.58,c,8).rotation.x=PI/2;
  [[.8,1.3],[.8,3.6],[-.9,3.6],[.8,5.3],[-.9,5.3]].forEach(([x2,y])=>{box(1.0,1.15,.08,std({color:'#f2f0ea',roughness:.5}),x2,y,1.52,c);
   box(.82,.97,.06,noite&&sr()<.6?emis(sr()<.5?'#FFD27A':'#FFB860',1.4):std({color:'#3a4a66',roughness:.08,metalness:.5}),x2,y,1.56,c);box(.06,.97,.04,std({color:'#f2f0ea'}),x2,y,1.6,c);box(1.1,.08,.18,std({color:'#f2f0ea'}),x2,y-.6,1.6,c)});
  c.position.set(x,0,z);gp.add(sombra(c));
  box(.25,.6,3.2,std({map:rep(TXC.tijolo,2,1),roughness:.85}),x+2,.3,z+3.1,gp)}};
const vitrine=(gp,x,z,cor)=>{const v=new T.Group();box(.8,1.0,.8,std({color:cor||'#f2efe8',roughness:.35}),0,.5,0,v);box(.9,.06,.9,std({color:'#caa65a',metalness:.8,roughness:.25}),0,1.03,0,v);
 const vm=new T.MeshStandardMaterial({color:'#dff2ff',transparent:true,opacity:.16,roughness:.02,metalness:.3,depthWrite:false});
 const tampa=new T.Group();[[0,.4,.38,.74,.8,.02],[0,.4,-.38,.74,.8,.02],[.38,.4,0,.02,.8,.74],[-.38,.4,0,.02,.8,.74],[0,.8,0,.76,.02,.76]].forEach(([a,b,c,w,h,d])=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),vm);m.position.set(a,b,c);tampa.add(m)});
 [[-.38,-.38],[.38,-.38],[-.38,.38],[.38,.38]].forEach(([a,c])=>box(.03,.8,.03,std({color:'#caa65a',metalness:.8,roughness:.25}),a,.4,c,tampa));tampa.position.y=1.06;v.add(tampa);v.position.set(x,0,z);gp.add(sombra(v));
 const tc=taca(1);tc.position.set(x,1.06,z);gp.add(tc);const l=new T.PointLight('#FFE2A0',1.4,3,2);l.position.set(x,2.2,z+.4);gp.add(l);return {v,tampa,tc,l}};
const cordao=(gp,a,b,y)=>{const pm=std({color:'#caa65a',metalness:.85,roughness:.25});[a,b].forEach(p=>{cyl(.03,.03,.9,pm,p.x,.45,p.z,gp,8);cyl(.12,.12,.03,pm,p.x,.015,p.z,gp,12);const s=new T.Mesh(new T.SphereGeometry(.05,10,8),pm);s.position.set(p.x,.92,p.z);gp.add(s)});
 const m=v3((a.x+b.x)/2,y-.22,(a.z+b.z)/2);const tb=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([v3(a.x,y,a.z),m,v3(b.x,y,b.z)]),16,.025,8),std({color:'#8E1424',roughness:.6}));tb.castShadow=true;gp.add(tb)};

/* o motor base já tinha uma 'rua' (Paris): sai da cena para não ficar por baixo da rua de Londres */
if(ENVS.rua){S.remove(ENVS.rua.gp);delete ENVS.rua}
/* ---------- CEN-82: salão de exposição (dia / noite) ---------- */
const expo=noite=>gp=>{const W=9,H=4.2,D=8,pM=std({color:'#5E1418',roughness:.85});
 const fl=plane(W,D,bump(std({map:rep(TXC.parquet,4,4),roughness:.28}),.02),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#2a1e1a',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});
 const fundo=plane(W,H,pM,gp);fundo.position.set(0,H/2,-4);const mad=std({map:rep(TXC.madeira,4,1),color:'#7a4a2a',roughness:.45});box(W,1.0,.06,mad,0,.5,-3.96,gp);
 [-W/2+.05,W/2-.05].forEach(x=>box(.06,1.0,D,mad,x,.5,-D/2+2,gp));
 /* colunas brancas e quadros com moldura dourada */
 [[-3.2,-3.6],[3.2,-3.6],[-3.6,-.5],[3.6,-.5]].forEach(([x,z])=>{cyl(.28,.28,H,std({color:'#efe8da',roughness:.5}),x,H/2,z,gp,20);box(.75,.2,.75,std({color:'#efe8da'}),x,.1,z,gp);box(.75,.2,.75,std({color:'#efe8da'}),x,H-.1,z,gp)});
 const quadro=(x,y,z,ry,w,h,c1,c2)=>{const t=cvs(256,256,(g,W2,H2)=>{const gr=g.createLinearGradient(0,0,0,H2);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(0,0,W2,H2);g.fillStyle='rgba(30,60,30,.7)';g.beginPath();g.moveTo(0,H2*.7);for(let i=0;i<=8;i++)g.lineTo(i*W2/8,H2*(.55+sr()*.2));g.lineTo(W2,H2);g.lineTo(0,H2);g.fill()});
  const q=new T.Group();box(w+.16,h+.16,.06,std({color:'#caa65a',metalness:.8,roughness:.3}),0,0,0,q);const p=plane(w,h,std({map:t,roughness:.7}),q);p.position.z=.035;q.position.set(x,y,z);q.rotation.y=ry;gp.add(q)};
 quadro(-1.9,2.3,-3.93,0,1.2,.9,'#F2B880','#8AB0D8');quadro(1.9,2.3,-3.93,0,1.2,.9,'#9AD0F0','#F2D8A0');quadro(-4.45,2.2,-1.6,PI/2,1.1,.85,'#E8A0A0','#F2E0B0');quadro(4.45,2.2,-1.6,-PI/2,1.1,.85,'#B8E0C8','#F0C890');
 /* vitrine no centro, com cordões de veludo */
 const vt=vitrine(gp,0,-2.4,noite?'#8a8070':undefined);CT[noite?'vitN':'vitD']=vt;
 cordao(gp,v3(-1.0,0,-1.5),v3(1.0,0,-1.5),.85);cordao(gp,v3(-1.0,0,-1.5),v3(-1.0,0,-3.3),.85);cordao(gp,v3(1.0,0,-1.5),v3(1.0,0,-3.3),.85);
 if(noite){/* noite: luar azul pelas janelas altas, tampa aberta, um cordão no chão */
  [-2.2,0,2.2].forEach(x=>{const j=plane(1.0,1.3,emis('#4a6ab8',.9),gp);j.position.set(x,3.3,-3.95)});feixe(gp,v3(0,3.3,-3.9),v3(.3,0,-1.2),.5,1.3,'#7f9fff',.08);
  vt.tampa.rotation.x=-.9;vt.tampa.position.set(0,1.38,-.32);vt.l.intensity=.25;
  const hemi=new T.HemisphereLight('#6a7ac0','#1a1420',.55);gp.add(hemi);const lu=dirL(gp,'#8fa6ff',.9,v3(-2,8,-9),v3(0,0,-2),6,2048);
  const lt=new T.SpotLight('#cfe0ff',3,8,.32,.5,1.5);lt.position.set(-2.5,1.6,1.2);lt.target.position.set(0,1.2,-2.4);lt.castShadow=true;gp.add(lt,lt.target);CT.lantE=lt;
  return{nome:'Salão de exposição à noite',bg:'#0b0d18',hemi,sol:lu,expo:.62,realce:{dofB:.5,refl:.14}}}
 [-2.2,0,2.2].forEach(x=>{const s=new T.Group();cyl(.12,.16,.25,std({color:'#222',metalness:.6,roughness:.3}),0,0,0,s,12);const gl=glowSpr('#FFE9B8',.6,.9);gl.position.y=-.14;s.add(gl);s.position.set(x,H-.15,-2.2);gp.add(s)});
 feixe(gp,v3(0,H-.2,-2.4),v3(0,1.1,-2.4),.12,.6,'#FFE9B8',.1);feixe(gp,v3(-2.2,H-.2,-2.2),v3(-1.9,1.8,-3.9),.1,.7,'#FFE9B8',.12);feixe(gp,v3(2.2,H-.2,-2.2),v3(1.9,1.8,-3.9),.1,.7,'#FFE9B8',.12);
 const hemi=new T.HemisphereLight('#fff0dc','#5a2a20',.85);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.3,v3(3,9,5),v3(0,0,-2),6,2048);
 return{nome:'Salão de exposição',bg:'#1a0f0c',hemi,sol:lu,expo:.6,realce:{dofB:.45,refl:.14}}};
mkEnv('expo',expo(false));mkEnv('expoNoite',expo(true));

/* ---------- CEN-83: rua de casinhas de tijolo de Londres (dia / noite) ---------- */
const rua=noite=>gp=>{
 const asf=plane(60,30,bump(std({map:rep(TXC.asfalto,12,6),roughness:noite?.35:.7}),.02),gp);asf.rotation.x=-PI/2;asf.position.set(0,0,14);
 const cal=plane(60,3.6,bump(std({map:rep(TXC.calcada,24,2),color:'#a89e90',roughness:noite?.4:.8}),.02),gp);cal.rotation.x=-PI/2;cal.position.set(0,.12,-.95);box(60,.14,.2,std({color:'#bdb6a8',roughness:.8}),0,.07,.85,gp);
 const jard=plane(60,3,std({color:'#4E8A3A',roughness:.95}),gp);jard.rotation.x=-PI/2;jard.position.set(0,.13,-4.2);
 cerca(gp,-14,-.6,-2.95);cerca(gp,.6,14,-2.95);box(1.2,.05,.7,std({map:rep(TXC.calcada,1,1)}),0,.15,-2.95,gp);
 [-.62,.62].forEach(x=>{cyl(.09,.09,1.25,std({map:rep(TXC.tijolo,1,1)}),x,.62,-2.95,gp,8)});
 casas(gp,-7.2,noite);[-6,0,6].forEach(x=>poste(gp,x,-2.2,noite));
 /* carro antigo estacionado e caixa de correio vermelha (genéricos) */
 const car=new T.Group(),cm=std({color:'#2E5E8E',metalness:.4,roughness:.3});box(3.2,.6,1.4,cm,0,.55,0,car);const cb=new T.Mesh(new T.SphereGeometry(.9,16,10,0,PI*2,0,PI/2),cm);cb.scale.set(1.3,.6,.75);cb.position.y=.82;car.add(cb);
 box(1.6,.4,1.3,std({color:'#2a3446',roughness:.05,metalness:.6}),.1,1.02,0,car);[[-1.05,.7],[1.05,.7],[-1.05,-.7],[1.05,-.7]].forEach(([x,z])=>{const r=cyl(.3,.3,.18,std({color:'#1a1a1a'}),x,.3,z,car,16);r.rotation.x=PI/2});
 [-1.62,1.62].forEach(x=>{const f=glowSpr(noite?'#FFE9B8':'#ffffff',noite?.5:.15,.9);f.position.set(x,.6,.5);car.add(f)});car.position.set(4.8,0,2.0);gp.add(sombra(car));
 const cx=new T.Group();cyl(.25,.25,1.2,std({color:'#C8302C',roughness:.4}),0,.6,0,cx,16);const tp=new T.Mesh(new T.SphereGeometry(.27,16,8,0,PI*2,0,PI/2),std({color:'#C8302C',roughness:.4}));tp.position.y=1.2;cx.add(tp);box(.26,.04,.05,std({color:'#1a1a1a'}),0,1.0,.24,cx);cx.position.set(-3.2,.12,-1.6);gp.add(sombra(cx));
 /* o embrulho de jornal debaixo da cerca e a taça dentro */
 const pac=new T.Group();box(.42,.2,.3,std({map:TXC.jornal,roughness:.8}),0,.1,0,pac);[[-.1,.2,.1,.3],[.12,.2,-.05,-.4]].forEach(([x,y,z,r])=>{const d=plane(.3,.2,std({map:TXC.jornal,side:T.DoubleSide,roughness:.8}),pac);d.position.set(x,y+.02,z);d.rotation.set(-PI/2+.5,r,0)});
 pac.position.set(1.6,.14,-2.42);pac.rotation.y=.3;pac.visible=false;gp.add(sombra(pac));CT[noite?'pacN':'pac']=pac;
 const tr=taca(1.05);tr.position.set(1.6,.14,-2.4);tr.visible=false;gp.add(tr);CT[noite?'tacaRuaN':'tacaRua']=tr;
 if(noite){const hemi=new T.HemisphereLight('#3a4a8a','#141018',.5);gp.add(hemi);const lu=dirL(gp,'#8fa6ff',.7,v3(-10,14,-8),v3(0,0,-2),10,2048);
  CT.lant=[0,1].map(i=>{const l=new T.SpotLight('#eaf2ff',3.5,14,.26,.45,1.4);l.castShadow=true;gp.add(l,l.target);const f=feixe(gp,v3(0,0,0),v3(0,0,-4),.04,.6,'#dfe9ff',.18);f.visible=false;return{l,f}});
  return{nome:'Rua de Londres à noite',ceu:true,bg:'#0b0f22',hemi,sol:lu,expo:.6,realce:{dofB:.4,refl:.22}}}
 const hemi=new T.HemisphereLight('#dfe8ff','#6a5a3a',.95);gp.add(hemi);const lu=dirL(gp,'#fff0d8',2.0,v3(8,12,9),v3(0,0,-2),12,2048);
 return{nome:'Rua de Londres',ceu:true,bg:'#8FC6F5',hemi,sol:lu,expo:.7,realce:{dofB:.35,refl:.06}}};
mkEnv('rua',rua(false));mkEnv('ruaNoite',rua(true));

/* ---------- CEN-97: estúdio de TV dos anos 60 ---------- */
mkEnv('estudio',gp=>{const fl=plane(14,12,std({color:'#2a2a30',roughness:.15,metalness:.1}),gp);fl.rotation.x=-PI/2;fl.position.z=-2;
 const ft=cvs(1024,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#2F6FC8');gr.addColorStop(1,'#1B3E80');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.12)';for(let i=0;i<14;i++){g.beginPath();g.arc(sr()*w,sr()*h,30+sr()*80,0,7);g.fill()}
  g.strokeStyle='rgba(255,210,80,.6)';g.lineWidth=10;g.beginPath();g.arc(w/2,h*.55,180,0,7);g.stroke();g.beginPath();g.arc(w/2,h*.55,120,0,7);g.stroke()});
 const pano=new T.Mesh(new T.CylinderGeometry(6,6,4.4,40,1,true,-PI*.32,PI*.64),std({map:ft,side:T.BackSide,roughness:.8,emissive:'#1B3E80',emissiveIntensity:.25}));pano.rotation.y=PI;pano.position.set(0,2.2,1.6);gp.add(pano);
 /* mesa com toalha, onde o Pickles posa de gravata */
 box(1.8,.08,.9,std({color:'#B0302C',roughness:.7}),0,.76,-2.2,gp);box(1.82,.7,.04,std({color:'#B0302C',roughness:.7}),0,.4,-1.76,gp);
 const mic=new T.Group();cyl(.015,.015,.35,std({color:'#888',metalness:.8}),0,.17,0,mic,6);const cap=new T.Mesh(new T.SphereGeometry(.05,12,8),std({color:'#333',metalness:.6,roughness:.4}));cap.position.y=.36;mic.add(cap);mic.position.set(-.55,.8,-2.0);gp.add(mic);
 /* refletores de estúdio e câmera de TV em tripé */
 const ref=(x,z,ry)=>{const r=new T.Group(),pm=std({color:'#1e1e22',metalness:.6,roughness:.4});cyl(.03,.03,2.4,pm,0,1.2,0,r,6);[0,1,2].forEach(i=>{const p=beam(v3(0,.1,0),v3(Math.cos(i*2.1)*.5,0,Math.sin(i*2.1)*.5),.02,pm,r)});
  const h=new T.Group();cyl(.25,.3,.4,pm,0,0,0,h,16).rotation.x=PI/2;const l=new T.Mesh(new T.CircleGeometry(.24,20),emis('#FFF2D0',3));l.position.z=.21;h.add(l);const gl=glowSpr('#FFF2D0',1.6,.9);gl.position.z=.3;h.add(gl);h.position.y=2.4;h.rotation.y=ry;r.add(h);r.position.set(x,0,z);gp.add(sombra(r))};
 ref(-2.6,-.4,.9);ref(2.6,-.4,-.9);ref(-3.2,-3.4,.4);
 const tv=new T.Group(),tm=std({color:'#7a7f88',metalness:.5,roughness:.35});box(.7,.55,.9,tm,0,1.55,0,tv);const lente=cyl(.14,.16,.35,std({color:'#111',metalness:.7,roughness:.2}),0,1.55,-.6,tv,16);lente.rotation.x=PI/2;
 const vid=new T.Mesh(new T.CircleGeometry(.11,20),std({color:'#223',roughness:.02,metalness:.9}));vid.position.set(0,1.55,-.78);vid.rotation.y=PI;tv.add(vid);
 [0,1,2].forEach(i=>beam(v3(0,1.25,0),v3(Math.cos(i*2.1+.5)*.6,0,Math.sin(i*2.1+.5)*.6),.025,std({color:'#1e1e22'}),tv));const red=new T.Mesh(new T.SphereGeometry(.05,10,8),emis('#FF2020',3));red.position.set(0,1.86,-.3);tv.add(red);CT.onair=red;
 tv.position.set(1.7,0,.2);tv.rotation.y=-.5;gp.add(sombra(tv));
 cyl(1.2,1.2,.02,std({color:'#3a3a44',roughness:.3}),0,.01,-2.2,gp,30);
 const hemi=new T.HemisphereLight('#d8e4ff','#2a2a3a',.7);gp.add(hemi);const lu=dirL(gp,'#fff4e0',1.6,v3(-4,6,5),v3(0,0,-2),6,2048);
 const sp=new T.SpotLight('#FFF2D0',2.2,12,.5,.5,1.2);sp.position.set(2.6,2.6,-.2);sp.target.position.set(0,.9,-2.2);gp.add(sp,sp.target);
 return{nome:'Estúdio de TV',bg:'#0c1020',hemi,sol:lu,expo:.85,realce:{dofB:.5,refl:.2}}});

/* ---------- CEN-98: salão de banquete da festa ---------- */
mkEnv('banquete',gp=>{const W=10,H=4.2,D=8,pM=std({map:rep(TXC.papelParede,4,2),roughness:.85});
 const fl=plane(W,D,bump(std({map:rep(TXC.parquet,4,4),roughness:.3}),.02),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#efe4cc',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});const fundo=plane(W,H,pM,gp);fundo.position.set(0,H/2,-4);
 box(W,.9,.06,std({map:rep(TXC.madeira,4,1),color:'#7a4a2a'}),0,.45,-3.96,gp);box(W,.1,.1,std({color:'#caa65a',metalness:.8,roughness:.3}),0,3.6,-3.94,gp);
 [-3.2,0,3.2].forEach(x=>{const j=plane(1.3,2.0,emis('#2a3a6a',.5),gp);j.position.set(x,2.2,-3.95);box(1.5,.1,.12,std({color:'#f2f0ea'}),x,1.18,-3.92,gp);
  [-1,1].forEach(k=>{const c=plane(.45,2.4,std({color:'#8E1424',roughness:.7,side:T.DoubleSide}),gp);c.position.set(x+k*.82,2.2,-3.9)})});
 /* bandeirinhas coloridas */
 const cs=['#E0303A','#F2F0EA','#2F5EAE','#F2C230','#3EAA6E'];for(let row=0;row<2;row++){const z=-3.2+row*1.6;for(let i=0;i<24;i++){const x=-4.6+i*.4,y=3.75-Math.sin(i/23*PI)*.45;const f=new T.Mesh(new T.ConeGeometry(.12,.26,3),std({color:cs[i%5],roughness:.7}));f.rotation.x=PI;f.position.set(x,y,z);gp.add(f)}}
 /* mesa comprida, toalha branca, velas, pratos, taças e a Taça no centro */
 box(4.8,.08,1.1,std({color:'#f6f3ec',roughness:.8}),0,.78,-2.2,gp);box(4.82,.55,.02,std({color:'#f6f3ec',roughness:.8}),0,.5,-1.64,gp);
 for(let i=0;i<7;i++){const x=-2.1+i*.7;cyl(.17,.15,.02,std({color:'#ffffff',roughness:.3}),x,.83,-1.95,gp,20);cyl(.03,.02,.16,std({color:'#e8f4ff',transparent:true,opacity:.5,roughness:.05}),x+.22,.9,-2.05,gp,10)}
 [-1.5,1.5].forEach(x=>{cyl(.04,.08,.4,std({color:'#caa65a',metalness:.8,roughness:.3}),x,1.0,-2.3,gp,10);[-.15,0,.15].forEach(k=>{cyl(.02,.02,.16,std({color:'#f6f3ec'}),x+k,1.28,-2.3,gp,8);const f=glowSpr('#FFC870',.22,1);f.position.set(x+k,1.4,-2.3);gp.add(f)});const l=new T.PointLight('#FFB860',.9,3.5,2);l.position.set(x,1.5,-2.1);gp.add(l)});
 const tb=taca(1);tb.position.set(0,.82,-2.3);gp.add(tb);CT.tacaB=tb;
 [-3.4,3.4].forEach(x=>{const c=new T.Group();box(.6,.06,.6,std({color:'#7a4a2a'}),0,.5,0,c);box(.6,.8,.06,std({color:'#7a4a2a'}),0,.9,-.28,c);[[-.27,-.27],[.27,-.27],[-.27,.27],[.27,.27]].forEach(([a,b])=>cyl(.025,.025,.5,std({color:'#5a3a22'}),a,.25,b,c,6));c.position.set(x,0,-2.3);gp.add(sombra(c))});
 /* lustres */
 [-2.4,2.4].forEach(x=>{const lu=new T.Group();cyl(.01,.01,.6,std({color:'#caa65a'}),0,-.3,0,lu,4);const anel=new T.Mesh(new T.TorusGeometry(.45,.03,8,24),std({color:'#caa65a',metalness:.8,roughness:.3}));anel.rotation.x=PI/2;anel.position.y=-.6;lu.add(anel);
  for(let i=0;i<8;i++){const g2=glowSpr('#FFE2A0',.3,1);g2.position.set(Math.cos(i*PI/4)*.45,-.5,Math.sin(i*PI/4)*.45);lu.add(g2)}const l=new T.PointLight('#FFD8A0',1.2,6,2);l.position.y=-.7;lu.add(l);lu.position.set(x,H,-2);gp.add(lu)});
 CT.confete=[];for(let i=0;i<60;i++){const m=new T.Mesh(new T.PlaneGeometry(.05,.08),new T.MeshBasicMaterial({color:cs[i%5],side:T.DoubleSide}));m.visible=false;gp.add(m);CT.confete.push({m,x:(sr()-.5)*5,z:-1.2+sr()*-1.6,d:sr()*1.5,r:sr()*6})}
 const hemi=new T.HemisphereLight('#fff0dc','#5a3a2a',.8);gp.add(hemi);const lu=dirL(gp,'#fff0d0',1.2,v3(3,9,5),v3(0,0,-2),6,2048);
 return{nome:'Salão de banquete',bg:'#1a0f0c',hemi,sol:lu,expo:.82,realce:{dofB:.45,refl:.12}}});

/* ---------- CEN-99: mapa-mesa 3D (Inglaterra → Brasil) ---------- */
mkEnv('mapa',gp=>{const oc=plane(14,10,bump(std({map:TXC.oceano,roughness:.35}),.01),gp);oc.rotation.x=-PI/2;oc.position.set(-1.5,0,-1);
 const mad=std({map:rep(TXC.madeira,6,1),color:'#8a5a32',roughness:.45});box(14.6,.3,.3,mad,-1.5,.0,4.15,gp);box(14.6,.3,.3,mad,-1.5,.0,-6.15,gp);box(.3,.3,10.6,mad,-8.65,0,-1,gp);box(.3,.3,10.6,mad,5.65,0,-1,gp);
 const terra=(pts,cor,h)=>{const sh=new T.Shape(pts.map(([lo,la])=>new T.Vector2(lo/20,la/20)));const geo=new T.ExtrudeGeometry(sh,{depth:h,bevelEnabled:true,bevelThickness:.02,bevelSize:.03,bevelSegments:2});const m=new T.Mesh(geo,std({color:cor,roughness:.7}));m.rotation.x=-PI/2;m.castShadow=m.receiveShadow=true;gp.add(m);return m};
 const L='#7DBF5A';
 terra([[-10,36],[-9,43],[-2,44],[-5,48],[2,51],[8,54],[10,57],[5,62],[15,69],[28,71],[40,67],[45,45],[28,41],[26,36],[15,38],[12,44],[3,42],[-5,36]],L,.12);
 CT.ing=terra([[-5,50],[1,51],[2,53],[-1,55],[-2,58],[-5,58.5],[-6,56],[-3,54],[-5,52]],'#4E9A3E',.16);terra([[-10,52],[-6,52],[-6,55],[-8,55],[-10,54]],L,.12);
 terra([[-17,21],[-10,30],[-6,36],[10,37],[32,31],[35,28],[43,12],[51,12],[40,-3],[40,-15],[33,-26],[20,-35],[17,-28],[12,-15],[13,-5],[9,4],[-8,4],[-15,10]],'#D8B060',.12);
 terra([[-80,9],[-72,12],[-62,10],[-50,2],[-35,-6],[-39,-14],[-41,-22],[-48,-26],[-53,-34],[-58,-38],[-65,-41],[-68,-50],[-72,-53],[-75,-46],[-71,-30],[-70,-18],[-77,-13],[-81,-5],[-78,2]],L,.12);
 CT.br=terra([[-60,5],[-51,4],[-50,2],[-35,-6],[-39,-14],[-41,-22],[-48,-26],[-53,-33],[-57,-30],[-58,-20],[-60,-14],[-66,-10],[-73,-8],[-70,-4],[-67,1]],'#2FAE4E',.2);
 terra([[-80,9],[-87,15],[-97,16],[-105,22],[-117,32],[-124,40],[-125,49],[-135,58],[-150,60],[-160,66],[-125,70],[-95,70],[-80,63],[-65,60],[-55,50],[-70,43],[-76,35],[-81,26],[-90,29],[-97,27],[-97,20],[-90,21],[-87,15]],L,.12);
 /* bússola decorativa (sem letras) */
 const bus=cvs(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#f2ead0';g.lineWidth=6;g.beginPath();g.arc(128,128,100,0,7);g.stroke();g.fillStyle='#f2ead0';for(let i=0;i<4;i++){g.save();g.translate(128,128);g.rotate(i*PI/2);g.beginPath();g.moveTo(0,-110);g.lineTo(16,0);g.lineTo(-16,0);g.closePath();g.fill();g.restore()}});
 const bp=plane(1.4,1.4,new T.MeshBasicMaterial({map:bus,transparent:true,opacity:.8}),gp);bp.rotation.x=-PI/2;bp.position.set(3.6,.01,1.8);
 const tm=taca(.55);tm.position.set(-.1,.16,-2.6);gp.add(tm);CT.tacaM=tm;
 CT.rota=new T.Mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(v3(-.1,.3,-2.6),v3(-1.5,2.2,-1.2),v3(-2.4,.3,.6)),40,.02,6),new T.MeshBasicMaterial({color:'#FFE27A',transparent:true,opacity:.9}));CT.rota.geometry.setDrawRange(0,0);gp.add(CT.rota);
 const est=new T.Shape();for(let i=0;i<10;i++){const r=i%2?.05:.12,a=i*PI/5-PI/2;i?est.lineTo(Math.cos(a)*r,Math.sin(a)*r):est.moveTo(Math.cos(a)*r,Math.sin(a)*r)}
 CT.estrelas=[-1,0,1].map(k=>{const m=new T.Mesh(new T.ExtrudeGeometry(est,{depth:.04,bevelEnabled:false}),std({color:'#FFD21F',metalness:.6,roughness:.25,emissive:'#7a5a08',emissiveIntensity:.5}));m.position.set(-2.4+k*.22,.95+(k?0:.08),.6);m.visible=false;gp.add(m);return m});
 const hemi=new T.HemisphereLight('#fff6e8','#4a5a6a',.9);gp.add(hemi);const lu=dirL(gp,'#fff0d8',1.8,v3(5,10,6),v3(-1.5,0,-1),9,2048);
 return{nome:'Mapa-mesa',bg:'#1a1410',hemi,sol:lu,expo:.5,realce:{dofB:.35,refl:.08}}});

/* ---------- CEN-84: sede no Rio, à noite (1983) ---------- */
mkEnv('rio',gp=>{const W=8,H=3.4,D=7,pM=std({map:rep(TXC.madeira,4,2),color:'#8a6040',roughness:.5});
 const fl=plane(W,D,std({map:rep(TXC.carpete,4,4),roughness:.95}),gp);fl.rotation.x=-PI/2;fl.position.z=-D/2+2;
 const teto=plane(W,D,std({color:'#d8d4cc',roughness:1}),gp);teto.rotation.x=PI/2;teto.position.set(0,H,-D/2+2);
 [[-W/2,PI/2],[W/2,-PI/2]].forEach(([x,r])=>{const w=plane(D,H,pM,gp);w.position.set(x,H/2,-D/2+2);w.rotation.y=r});
 paredeJanela(gp,W,H,-3.5,pM,-3.2,3.2,.5,3.0);
 /* lá fora: morros do Rio com luzes da cidade, mar e um morro de pedra em forma de pão */
 const mar=plane(80,40,std({color:'#0a1838',roughness:.1,metalness:.4}),gp);mar.rotation.x=-PI/2;mar.position.set(0,-2,-30);
 const morro=(x,z,r,h,c)=>{const m=new T.Mesh(new T.SphereGeometry(r,24,16,0,PI*2,0,PI/2),std({color:c,roughness:.9}));m.scale.y=h/r;m.position.set(x,-2,z);gp.add(m)};
 morro(-9,-34,6,7,'#14241c');morro(-2,-40,9,9,'#101c18');morro(9,-36,7,8,'#14241c');morro(4.5,-22,1.8,6,'#2a2a30');morro(2.4,-24,2.4,3,'#1a2620');
 for(let i=0;i<140;i++){const g2=glowSpr(sr()<.7?'#FFD27A':'#ffffff',.25+sr()*.25,.9);g2.position.set(-16+sr()*32,-1.8+sr()*1.5,-20-sr()*14);gp.add(g2)}
 for(let i=0;i<30;i++){const g2=glowSpr('#FFD27A',.5,.25);g2.position.set(-12+sr()*24,-1.95,-14-sr()*6);g2.scale.set(.15,.9,1);gp.add(g2)}
 /* escritório: armário de troféus, quadro, mesa, vaso e a vitrine */
 box(1.4,2.2,.5,std({color:'#5a3a22',roughness:.4}),-2.9,1.1,-3.1,gp);for(let i=0;i<3;i++){box(1.3,.04,.42,std({color:'#caa65a',metalness:.7}),-2.9,.6+i*.55,-3.05,gp);cyl(.06,.08,.22,OURO(),-3.2+i*.3,.72+i*.55,-3.0,gp,12)}
 box(1.6,.06,.8,std({color:'#5a3a22',roughness:.4}),2.6,.76,-2.6,gp);cyl(.18,.12,.35,std({color:'#E86A5A'}),3.3,.95,-2.7,gp,12);
 const vt=vitrine(gp,0,-2.3,'#8a7f72');vt.l.intensity=.6;CT.vitR=vt;
 CT.cacos=[];for(let i=0;i<16;i++){const m=new T.Mesh(new T.PlaneGeometry(.06+sr()*.08,.05+sr()*.06),new T.MeshStandardMaterial({color:'#e8f6ff',transparent:true,opacity:.55,roughness:.02,metalness:.5,side:T.DoubleSide}));m.rotation.set(-PI/2,0,sr()*6);m.position.set((sr()-.5)*1.4,.015,-2.3+(sr()-.5)*1.2+.4);m.visible=false;gp.add(m);CT.cacos.push(m)}
 CT.alarme=new T.PointLight('#FF2020',0,9,2);CT.alarme.position.set(0,3,-1);gp.add(CT.alarme);
 const lt=new T.SpotLight('#eaf2ff',0,10,.25,.45,1.4);lt.position.set(-2.5,1.5,1.2);lt.castShadow=true;gp.add(lt,lt.target);CT.lantR=lt;
 const hemi=new T.HemisphereLight('#5a6aa8','#1a1014',.55);gp.add(hemi);const lu=dirL(gp,'#8fa6ff',.8,v3(-2,8,-9),v3(0,0,-2),6,2048);
 return{nome:'Sede no Rio à noite',bg:'#070a18',hemi,sol:lu,expo:1.0,realce:{dofB:.45,refl:.1}}});

/* ---------- efeitos (FX) ---------- */
let SH={};
const esconde=()=>{[CT.pac,CT.pacN,CT.tacaRua,CT.tacaRuaN].forEach(m=>{if(m)m.visible=false});CT.lant.forEach(o=>{o.l.intensity=0;o.f.visible=false});CT.confete.forEach(c=>c.m.visible=false);
 CT.estrelas.forEach(e=>e.visible=false);CT.rota.geometry.setDrawRange(0,0);CT.cacos.forEach(c=>c.visible=false);CT.alarme.intensity=0;CT.lantR.intensity=0;CT.vitR.tc.visible=true;
 [CT.vitD,CT.vitN].forEach(v=>{v.tc.visible=true;v.tc.scale.setScalar(1.6)});CT.tacaM.position.set(-.1,.16,-2.6);CT.tacaB.position.y=.82;FXE.forEach(m=>m.visible=false)};
/* objetos do efeito que ficam presos à câmera (jornais, bilhete, flashes) */
const FXE=[];const camObj=m=>{m.visible=false;S.add(m);FXE.push(m);return m};
const frente=(d,dx=0,dy=0)=>{const f=v3(0,0,-1).applyQuaternion(cam.quaternion),r=v3(1,0,0).applyQuaternion(cam.quaternion),u=v3(0,1,0).applyQuaternion(cam.quaternion);return cam.position.clone().add(f.multiplyScalar(d)).add(r.multiplyScalar(dx)).add(u.multiplyScalar(dy))};
CT.jornais=[0,1,2,3].map(i=>camObj(new T.Mesh(new T.PlaneGeometry(.62,.62),new T.MeshBasicMaterial({map:TXC.fotoCao,side:T.DoubleSide,toneMapped:false}))));
CT.bil=camObj(new T.Mesh(new T.PlaneGeometry(.5,.375),new T.MeshBasicMaterial({map:TXC.bilhete,side:T.DoubleSide,toneMapped:false})));
CT.flash=camObj(glowSpr('#ffffff',3,1));
CT.cheiro=[];for(let i=0;i<14;i++)CT.cheiro.push(camObj(glowSpr('#d8ffd0',.16,.7)));
CT.raios=camObj(new T.Group());for(let i=0;i<12;i++){const m=new T.Mesh(new T.PlaneGeometry(.06,1.4),new T.MeshBasicMaterial({color:'#FFE27A',transparent:true,opacity:.5,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));m.geometry.translate(0,.75,0);m.rotation.z=i*PI/6;CT.raios.add(m)}
CT.glow=camObj(glowSpr('#FFE27A',1.4,.9));
const nariz=()=>{const c=CB('pickles');return v3(c.x+.42*(c.s||1)/.72,(c.y||0)+.3,c.z+.05)};
const tRel=k=>SH[k]!=null?SH[k]:.4;
Object.assign(FX,{
 limpa:{s(){esconde()}},
 /* a taça some da vitrine (V08 para dentro) */
 some:{s(){esconde()},u(t){const v=SH.env==='expoNoite'?CT.vitN:CT.vitD,k=cl01((t-tRel('someT'))/.35);v.tc.scale.setScalar(1.6*Math.max(.001,1-CV.V08.f(k)));v.tc.visible=k<1}},
 vazia:{s(){esconde();CT.vitN.tc.visible=false;CT.vitD.tc.visible=false}},
 lanterna:{s(){esconde()},u(t){const L=CT.lantE;if(L){L.intensity=3;L.target.position.set(Math.sin(t*1.3)*1.2,1.1,-2.6)}}},
 lanternas:{s(){esconde()},u(t){CT.lant.forEach((o,i)=>{const c=CB(i?'guarda2':'guarda');if(!c||!c.vis){o.l.intensity=0;o.f.visible=false;return}const a=v3(c.x+.25,1.2,c.z+.1),b=v3(c.x+2.2*Math.cos(t*1.1+i*2),.1,c.z-2.2+1.2*Math.sin(t*.9+i));
  o.l.intensity=2.5;o.l.position.copy(a);o.l.target.position.copy(b);o.f.visible=true;o.f.position.copy(a);o.f.lookAt(b);o.f.rotateX(-PI/2)})}},
 bilhete:{s(){esconde()},u(t){const k=CV.V05.f(cl01(t/1.0));const m=CT.bil;m.visible=true;m.position.copy(frente(1.4,.2*Math.sin(t*3)*(1-k),.9-.9*k));m.quaternion.copy(cam.quaternion);m.rotateZ(.4*Math.sin(t*4)*(1-k)+.06);m.rotateX(.6*(1-k))}},
 tacaRua:{s(){esconde();CT.tacaRua.visible=true},u(t){CT.glow.visible=true;CT.glow.position.copy(CT.tacaRua.position).add(v3(0,.55,.1));CT.glow.scale.setScalar(.9+.1*Math.sin(t*5))}},
 cheiro:{s(){esconde();CT.pac.visible=true},u(t){const a=v3(1.55,.3,-2.35),b=nariz();CT.cheiro.forEach((m,i)=>{const k=((t*.55+i/CT.cheiro.length)%1);m.visible=t>.2;m.position.copy(a).lerp(b,CV.V05.f(k));m.position.y+=Math.sin(k*PI*3+i)*.08+Math.sin(k*PI)*.12;m.material.opacity=.7*Math.sin(k*PI)})}},
 pacote:{s(){esconde();CT.pac.visible=true}},
 abre:{s(){esconde();CT.pac.visible=true},u(t){const k=cl01((t-tRel('abreT'))/.5);CT.pac.visible=k<.5;CT.tacaRua.visible=k>0;CT.tacaRua.scale.setScalar(1.68*Math.max(.001,CV.V11.f(k)));
  CT.raios.visible=CT.glow.visible=k>0;const p=CT.tacaRua.position.clone().add(v3(0,.5,.05));CT.raios.position.copy(p);CT.raios.quaternion.copy(cam.quaternion);CT.raios.rotateZ(t*.6);CT.raios.scale.setScalar(Math.max(.001,CV.V11.f(k))*(.9+.08*Math.sin(t*6)));CT.glow.position.copy(p);CT.glow.scale.setScalar(1.6*CV.V11.f(k))}},
 jornal:{s(){esconde()},u(t){CT.jornais.forEach((m,i)=>{const k=CV.V05.f(cl01((t-i*.35)/.7));m.visible=t>i*.35;m.position.copy(frente(5-3.6*k,(i%2?.5:-.5)*(1-.4*k)+(i-1.5)*.1,(i<2?.25:-.3)));m.quaternion.copy(cam.quaternion);m.rotateZ((1-k)*PI*4+(i-1.5)*.15)})}},
 flashes:{s(){esconde()},u(t){const ph=(t*2.6)%1,on=ph<.12;CT.flash.visible=on;if(on){const c=CB('jorn');CT.flash.position.copy(c&&c.vis?v3(c.x+.3,1.5,c.z+.2):frente(2,-.6,.3));CT.flash.scale.setScalar(2.5+ph*10)}}},
 gravata:{s(){esconde()},u(t){if(CT.onair)CT.onair.material.emissiveIntensity=2+1.5*Math.sin(t*6)}},
 confete:{s(){esconde()},u(t){CT.confete.forEach(c=>{const k=t-c.d;c.m.visible=k>0;c.m.position.set(c.x+Math.sin(k*2+c.r)*.15,3.6-((k*.9)%3.4),c.z);c.m.rotation.set(k*3+c.r,k*2,c.r)})}},
 ergue:{s(){esconde()},u(t){const k=CV.V04.f(cl01((t-tRel('ergueT'))/.5));CT.tacaB.position.y=.82+k*1.35;CT.confete.forEach(c=>{const k2=t-c.d-.4;c.m.visible=k2>0;c.m.position.set(c.x+Math.sin(k2*2+c.r)*.15,3.6-((k2*.9)%3.4),c.z);c.m.rotation.set(k2*3+c.r,k2*2,c.r)})}},
 voa:{s(){esconde()},u(t){const k=CV.V05.f(cl01((t-tRel('voaT'))/1.4)),cv=new T.QuadraticBezierCurve3(v3(-.1,.16,-2.6),v3(-1.5,2.0,-1.2),v3(-2.4,.2,.6));CT.tacaM.position.copy(cv.getPoint(k));CT.tacaM.rotation.y=t*1.5;
  CT.rota.geometry.setDrawRange(0,Math.floor(k*40)*6*6);
  CT.estrelas.forEach((e,i)=>{const kk=cl01((t-tRel('triT')-i*.12)/.35);e.visible=kk>0;e.scale.setScalar(Math.max(.001,CV.V11.f(kk))*1.4);e.lookAt(cam.position)})}},
 tri:{s(){esconde();CT.tacaM.position.set(-2.4,.2,.6);CT.rota.geometry.setDrawRange(0,40*36)},u(t){CT.tacaM.rotation.y=t*.8;CT.estrelas.forEach((e,i)=>{const kk=cl01((t-tRel('triT')-i*.15)/.35);e.visible=kk>0;e.scale.setScalar(Math.max(.001,CV.V11.f(kk))*.8);e.lookAt(cam.position)})}},
 rioTaca:{s(){esconde()},u(t){CT.lantR.intensity=0}},
 roubo:{s(){esconde();CT.vitR.tc.visible=false;CT.cacos.forEach(c=>c.visible=true)},u(t){CT.alarme.intensity=2.2*(.5+.5*Math.sin(t*9));CT.lantR.intensity=2.2;CT.lantR.target.position.set(Math.sin(t*1.4)*1.8,.3,-2.0)}}
});
window.onShot=s=>{SH=s};
}
/* sem escritas na tela: só a legenda (pedido do usuário) */
const titEl=document.getElementById('tit');function titSet(){}if(titEl)titEl.style.display='none';
