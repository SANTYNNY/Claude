/* gradação de cor do vídeo (07-paleta: acabamento): mais saturação e contraste, como os originais */
const GRADE='saturate(1.2) contrast(1.06)';R.domElement.style.filter=GRADE;
/* ================= CENÁRIOS 3D: AgendeGo, a prateleira do Rafael (biblioteca: CEN-62 barbearia, CEN-63 sala à noite) =================
   Personagens continuam cartões 2D; tudo aqui é cenário 3D com luz, sombra, textura e relevo.
   O celular é um objeto 3D cuja tela é a do app AgendeGo recriada (cores, logo e layout dos prints reais). */
{
const bump=(m,k)=>{m.bumpMap=m.map;m.bumpScale=k;return m};
const BB={};
const LOGO=new Image();LOGO.src='data:image/jpeg;base64,__LOGO__';
/* ---------- texturas (1024 px, com relevo) ---------- */
const TXB={
 /* piso xadrez preto e branco, gasto */
 piso:cvs(1024,1024,(g,w,h)=>{const s=128;for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x+y)%2?'#1f1d22':'#ece6da';g.fillRect(x*s,y*s,s,s)}g.strokeStyle='rgba(60,50,45,.5)';g.lineWidth=3;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s,h);g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}suja(g,w,h,.9)}),
 /* azulejo branco tipo metrô (meia parede) */
 azulejo:cvs(1024,512,(g,w,h)=>{g.fillStyle='#b9b4aa';g.fillRect(0,0,w,h);const bw=128,bh=64;for(let y=0;y<h/bh;y++)for(let x=-1;x<w/bw+1;x++){const ox=(y%2)*bw/2,X=x*bw+ox+3,Y=y*bh+3;const gr=g.createLinearGradient(X,Y,X,Y+bh);gr.addColorStop(0,'#fbf9f4');gr.addColorStop(1,'#e3ded3');g.fillStyle=gr;g.fillRect(X,Y,bw-6,bh-6);g.fillStyle='rgba(255,255,255,.7)';g.fillRect(X+6,Y+5,bw-30,5)}suja(g,w,h,.4)}),
 /* tijolo aparente atrás da prateleira */
 tijolo:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#d8cfc0';g.fillRect(0,0,w,h);const bw=128,bh=48;for(let y=0;y<h/bh;y++)for(let x=-1;x<w/bw+1;x++){const ox=(y%2)*bw/2;g.fillStyle=['#a8523a','#b45e42','#9a4a34','#b86a4c'][Math.floor(sr()*4)];g.fillRect(x*bw+ox+4,y*bh+4,bw-8,bh-8);g.fillStyle='rgba(0,0,0,.12)';g.fillRect(x*bw+ox+4,y*bh+bh-12,bw-8,8)}suja(g,w,h,.7)}),
 /* pintura da parede (verde-petróleo) com leve mancha */
 parede:cvs(1024,512,(g,w,h)=>{g.fillStyle='#3F7F78';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=sr()<.5?'rgba(255,255,255,.04)':'rgba(0,0,0,.05)';g.fillRect(sr()*w,sr()*h,3+sr()*6,3+sr()*6)}suja(g,w,h,.5)}),
 /* couro vermelho com costura */
 couro:cvs(512,512,(g,w,h)=>{g.fillStyle='#A82A26';g.fillRect(0,0,w,h);for(let i=0;i<400;i++){g.fillStyle='rgba(0,0,0,.08)';g.beginPath();g.arc(sr()*w,sr()*h,2+sr()*5,0,7);g.fill()}g.strokeStyle='rgba(255,220,200,.35)';g.setLineDash([10,8]);g.lineWidth=3;g.strokeRect(24,24,w-48,h-48);g.setLineDash([])}),
 /* espelho: azul frio com reflexos diagonais (não reflete de verdade) */
 espelho:cvs(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,w,h);gr.addColorStop(0,'#9fc3d6');gr.addColorStop(.5,'#5d7f93');gr.addColorStop(1,'#3d5566');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.28)';[[60,90],[150,40]].forEach(([x,l])=>{g.beginPath();g.moveTo(x,0);g.lineTo(x+l,0);g.lineTo(x+l-260,h);g.lineTo(x-260,h);g.closePath();g.fill()})}),
 /* poste de barbeiro: listras vermelho, branco e azul */
 poste:cvs(256,512,(g,w,h)=>{g.fillStyle='#f4f2ec';g.fillRect(0,0,w,h);g.save();g.translate(0,0);for(let i=-6;i<12;i++){g.fillStyle=i%2?'#C8302C':'#2F5E9E';g.beginPath();g.moveTo(0,i*64);g.lineTo(w,i*64-128);g.lineTo(w,i*64-128+34);g.lineTo(0,i*64+34);g.closePath();g.fill()}g.restore()}),
 /* teia de aranha (prateleira parada) */
 teia:cvs(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(240,240,240,.8)';g.lineWidth=1.6;for(let a=0;a<8;a++){g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a/7*PI/2)*w,Math.sin(a/7*PI/2)*h);g.stroke()}for(let r=30;r<w;r+=28){g.beginPath();for(let a=0;a<=8;a++){const q=a/8*PI/2,rr=r+(a%2)*6;a?g.lineTo(Math.cos(q)*rr,Math.sin(q)*rr):g.moveTo(Math.cos(q)*rr,Math.sin(q)*rr)}g.stroke()}}),
 /* pó: véu cinza pontilhado */
 po:cvs(256,128,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=`rgba(200,195,185,${.25+sr()*.4})`;g.fillRect(sr()*w,sr()*h,2,2)}const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(190,185,175,.55)');gr.addColorStop(1,'rgba(190,185,175,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)}),
 /* fachadas do outro lado da rua (janelas, toldo) */
 fachada:cvs(512,512,(g,w,h)=>{g.fillStyle='#e8d6b0';g.fillRect(0,0,w,h);for(let y=0;y<3;y++)for(let x=0;x<3;x++){g.fillStyle='#4a6a8a';g.fillRect(40+x*160,40+y*130,90,80);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(44+x*160,44+y*130,30,72);g.fillStyle='#8a5a32';g.fillRect(34+x*160,120+y*130,102,8)}g.fillStyle='#C8302C';g.fillRect(0,430,w,30);g.fillStyle='#f4f2ec';for(let x=0;x<w;x+=40)g.fillRect(x,430,20,30);suja(g,w,h,.6)}),
 /* sala: parede bege com textura e madeira do piso */
 bege:cvs(512,512,(g,w,h)=>{g.fillStyle='#d9c2a0';g.fillRect(0,0,w,h);for(let i=0;i<600;i++){g.fillStyle=sr()<.5?'rgba(255,255,255,.05)':'rgba(0,0,0,.05)';g.fillRect(sr()*w,sr()*h,4,4)}suja(g,w,h,.4)}),
 tapete:cvs(512,512,(g,w,h)=>{g.fillStyle='#8A4A6A';g.fillRect(0,0,w,h);g.strokeStyle='#E5B714';g.lineWidth=14;g.strokeRect(30,30,w-60,h-60);g.strokeStyle='#f3ead6';g.lineWidth=6;g.strokeRect(60,60,w-120,h-120);for(let i=0;i<2000;i++){g.fillStyle='rgba(0,0,0,.08)';g.fillRect(sr()*w,sr()*h,2,2)}}),
 cidade:cvs(512,512,(g,w,h)=>{g.fillStyle='#2b3350';g.fillRect(0,0,w,h);for(let y=20;y<h;y+=34)for(let x=16;x<w;x+=30){g.fillStyle=sr()<.45?'#FFC86A':'#1d2238';g.fillRect(x,y,16,20)}})
};
const tabM=bump(std({map:rep(TXM.tabua,2,2),roughness:.6}),.03);
const cromoM=std({color:'#d4d9df',roughness:.2,metalness:.9}),pretoM=std({color:'#1b1b1e',roughness:.5}),couroM=bump(std({map:TXB.couro,roughness:.45}),.02);
const vidroM=std({color:'#bfe0f0',roughness:.05,metalness:.1,transparent:true,opacity:.18,depthWrite:false});
const etiqueta=(txt,w=.34,h=.13,bg='#F4EFE2',fg='#231819',bd='#C8302C',fs=150)=>textPlane(txt,w,h,{bg,fg,border:bd,W:512,fs});
/* produtos da prateleira (3D): pote de pomada, frasco de óleo, perfume */
function pote(par,x,y,z,cor){const g=new T.Group();cyl(.14,.14,.16,std({color:cor,roughness:.4}),0,.08,0,g,20);cyl(.15,.15,.07,pretoM,0,.195,0,g,20);const l=new T.Mesh(new T.PlaneGeometry(.2,.08),std({color:'#F2F0EA',roughness:.8}));l.position.set(0,.08,.142);g.add(l);g.position.set(x,y,z);par.add(g);return g}
function oleo(par,x,y,z){const g=new T.Group();cyl(.07,.08,.26,std({color:'#B5651D',roughness:.15,metalness:.2,transparent:true,opacity:.92}),0,.13,0,g,16);cyl(.03,.03,.06,pretoM,0,.29,0,g,10);const b=new T.Mesh(new T.SphereGeometry(.04,10,8),pretoM);b.position.y=.34;g.add(b);const l=new T.Mesh(new T.PlaneGeometry(.11,.1),std({color:'#E8D8A8',roughness:.8}));l.position.set(0,.12,.081);g.add(l);g.position.set(x,y,z);par.add(g);return g}
function perfume(par,x,y,z,cor){const g=new T.Group();box(.2,.28,.1,std({color:cor,roughness:.05,metalness:.3,transparent:true,opacity:.85}),0,.14,0,g);box(.08,.07,.08,std({color:'#D9A931',roughness:.25,metalness:.8}),0,.315,0,g);const l=new T.Mesh(new T.PlaneGeometry(.12,.06),std({color:'#231819',roughness:.8}));l.position.set(0,.12,.051);g.add(l);g.position.set(x,y,z);par.add(g);return g}
const glow=(par,x,y,z,s,c='#FFE08A')=>{const g=glowSpr(c,s,.0);g.position.set(x,y,z);par.add(g);return g};
/* placa simples que surge (V11) */
const placa=(par,txt,x,y,z,w=2.6,h=.9,cor='#f3ead6',fg='#231819',bd='#C8302C',fs)=>{const p=textPlane(txt,w,h,{bg:cor,fg,border:bd,cast:true,W:1024,fs:fs||Math.min(170,1200/Math.max(...txt.split('\n').map(l=>l.length)))});p.position.set(x,y,z);p.visible=false;par.add(p);return p};

/* ---------- CEN-62: barbearia por dentro (dia) ---------- */
mkEnv('barbearia',gp=>{
 const ch=plane(9.2,11,bump(std({map:rep(TXB.piso,3,3.6),roughness:.35}),.01),gp);ch.rotation.x=-PI/2;ch.position.z=1;
 /* paredes: azulejo até 1,2 m e pintura acima; tijolo atrás da prateleira */
 const azM=bump(std({map:rep(TXB.azulejo,4,1),roughness:.3}),.02),pM=std({map:rep(TXB.parede,3,1),roughness:.85}),tjM=bump(std({map:rep(TXB.tijolo,1.4,1.6),roughness:.9}),.04);
 const fundo=(x,w,m1,m2)=>{const a=plane(w,1.2,m1,gp);a.position.set(x,.6,-4);const b=plane(w,3.2,m2,gp);b.position.set(x,2.8,-4)};
 fundo(1.7,5.8,azM,pM);const tj=plane(3.4,4.4,tjM,gp);tj.position.set(-2.9,2.2,-3.99);
 const lado=(x,r)=>{const a=plane(11,1.2,azM,gp);a.position.set(x,.6,1);a.rotation.y=r;const b=plane(11,3.2,pM,gp);b.position.set(x,2.8,1);b.rotation.y=r;return[a,b]};
 lado(-4.6,PI/2);
 /* parede direita com janela grande (vitrine) para a rua */
 const pd=(z,w,y,h,m)=>{const p=plane(w,h,m,gp);p.position.set(4.6,y,z);p.rotation.y=-PI/2};
 pd(-3.0,2.0,.6,1.2,azM);pd(-3.0,2.0,2.8,3.2,pM);pd(4.25,3.5,.6,1.2,azM);pd(4.25,3.5,2.8,3.2,pM);pd(.25,4.5,.45,.9,azM);pd(.25,4.5,3.8,1.2,pM);
 const vj=new T.Mesh(new T.PlaneGeometry(4.5,2.3),vidroM);vj.position.set(4.62,2.05,.25);vj.rotation.y=-PI/2;gp.add(vj);
 [[-2.0],[2.5]].forEach(([z])=>box(.12,2.5,.12,std({color:'#2b2b2e',roughness:.5}),4.6,2.05,z,gp));box(.14,.12,4.6,std({color:'#2b2b2e',roughness:.5}),4.6,3.22,.25,gp);box(.2,.08,4.6,std({color:'#e8e2d6',roughness:.6}),4.55,.92,.25,gp);
 /* letreiro na vitrine (de trás para a frente: lido do lado de fora) */
 const vt=textPlane('BARBEARIA',1.8,.36,{bg:'#3F7F78',fg:'#F4EFE2',border:'#E5B714',W:1024,fs:170,tr:true});vt.position.set(4.58,2.9,.25);vt.rotation.y=PI/2;gp.add(vt);
 const teto=plane(9.2,11,std({color:'#efe9de',roughness:.9}),gp);teto.rotation.x=PI/2;teto.position.set(0,4.4,1);
 /* rua lá fora: calçada, prédios do outro lado, árvore; céu pintado pela janela */
 const cal=plane(20,30,std({map:rep(TXM.pedra,8,12),roughness:.8}),gp);cal.rotation.x=-PI/2;cal.position.set(14,-.02,0);
 const faM=bump(std({map:TXB.fachada,roughness:.85}),.03);
 [[-14,'#e8d6b0'],[-6,'#c9e0d0'],[2,'#f2c6a8'],[10,'#d8d0f0']].forEach(([z,c])=>{const b=box(4,9,7.6,std({color:c,roughness:.9}),24,4.5,z,gp);const f=plane(7.4,9,faM,gp);f.position.set(21.98,4.5,z);f.rotation.y=-PI/2});
 cyl(.18,.24,3.2,std({color:'#6a5640',roughness:.9}),11,1.6,-3,gp,8);[[0,0],[.8,.4],[-.6,.6]].forEach(([a,b])=>{const m=new T.Mesh(new T.IcosahedronGeometry(1.3,1),std({color:'#4f8a3a',roughness:1}));m.position.set(11+a,3.8+b,-3+b);m.castShadow=true;gp.add(m)});
 /* poste de barbeiro girando (rotação contínua: V12 permitido) */
 BB.poste=cyl(.11,.11,1.0,std({map:TXB.poste,roughness:.3}),4.2,2.4,-2.7,gp,20);cyl(.14,.14,.08,cromoM,4.2,2.94,-2.7,gp,20);cyl(.14,.14,.08,cromoM,4.2,1.86,-2.7,gp,20);box(.3,.05,.05,cromoM,4.45,2.4,-2.7,gp);
 /* espelho com moldura e bancada de trabalho */
 const esp=plane(3.6,1.8,std({map:TXB.espelho,roughness:.05,metalness:.3}),gp);esp.position.set(1.9,2.35,-3.96);
 const mol=std({color:'#B08D3C',roughness:.35,metalness:.6});[[1.9,3.29,3.8,.1],[1.9,1.41,3.8,.1]].forEach(([x,y,w,h])=>box(w,h,.06,mol,x,y,-3.95,gp));[[.05],[3.75]].forEach(([x])=>box(.1,1.98,.06,mol,x,2.35,-3.95,gp));
 const bcM=std({color:'#6e4a2c',roughness:.55});box(4.8,1.0,.62,bcM,1.8,.5,-3.66,gp);box(5.0,.07,.72,std({color:'#2b2b2e',roughness:.25,metalness:.2}),1.8,1.035,-3.62,gp);
 [[.2],[1.4],[2.6]].forEach(([x])=>{box(1.0,.5,.02,std({color:'#5a3a22',roughness:.6}),x+.1,.55,-3.34,gp);cyl(.03,.03,.12,cromoM,x+.1,.62,-3.32,gp,8).rotation.z=PI/2});
 /* ferramentas na bancada: máquina, borrifador, pote de pentes azul, toalhas, pincel */
 const mq=new T.Group();box(.12,.32,.08,std({color:'#2b2b2e',roughness:.4}),0,.16,0,mq);box(.13,.05,.09,cromoM,0,.34,0,mq);mq.rotation.set(-PI/2+.2,0,.5);mq.position.set(2.3,1.11,-3.5);gp.add(mq);
 const bor=new T.Group();cyl(.07,.07,.24,std({color:'#2F5E9E',roughness:.3,transparent:true,opacity:.85}),0,.12,0,bor,14);box(.06,.1,.12,pretoM,0,.3,.02,bor);bor.position.set(3.1,1.07,-3.55);gp.add(bor);
 const jar=cyl(.12,.12,.34,std({color:'#3fb8c8',roughness:.05,transparent:true,opacity:.7}),2.75,1.24,-3.55,gp,18);for(let i=0;i<4;i++)box(.02,.32,.04,pretoM,2.7+i*.03,1.36,-3.55,gp);
 [0,1,2].forEach(i=>box(.4,.08,.3,std({color:['#f4f2ec','#3F7F78','#f4f2ec'][i],roughness:1}),3.65,1.11+i*.08,-3.55,gp));
 /* suporte do celular na ponta da bancada */
 box(.3,.04,.22,pretoM,.1,1.09,-3.45,gp);box(.3,.06,.04,pretoM,.1,1.12,-3.36,gp);const sup=box(.26,.5,.03,pretoM,.1,1.36,-3.53,gp);sup.rotation.x=-.22;
 /* cadeira de barbeiro: base cromada, assento e encosto de couro vermelho, braços, apoio de pés */
 const cad=new T.Group();cyl(.42,.5,.08,cromoM,0,.04,0,cad,28);cyl(.1,.12,.5,cromoM,0,.32,0,cad,14);box(1.1,.22,.9,couroM,0,.7,0,cad);box(1.1,.08,.95,cromoM,0,.56,0,cad);
 box(1.1,1.2,.22,couroM,0,1.35,-.42,cad);box(.6,.32,.16,couroM,0,2.1,-.44,cad);cyl(.03,.03,.3,cromoM,0,1.9,-.46,cad,8);
 [-1,1].forEach(s=>{box(.14,.12,.8,couroM,s*.6,1.0,-.02,cad);cyl(.03,.03,.28,cromoM,s*.6,.84,.25,cad,8)});
 box(.9,.05,.3,cromoM,0,.38,.55,cad);[-1,1].forEach(s=>cyl(.025,.025,.36,cromoM,s*.4,.5,.4,cad,8).rotation.x=.6);
 cad.position.set(1.7,0,-2.4);cad.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(cad);BB.cad=cad;
 /* banco de espera de madeira junto à parede esquerda, com revistas */
 const bco=new T.Group();box(.62,.08,3.6,tabM,0,.62,0,bco);[[-1.6],[0],[1.6]].forEach(([z])=>box(.08,.6,.5,std({color:'#2b2b2e',metalness:.4,roughness:.4}),0,.3,z,bco));box(.08,.6,3.6,tabM,-.3,1.0,0,bco);
 [[.1,.67,1.4,'#C8302C'],[.06,.68,1.45,'#2F5E9E']].forEach(([a,b,c,cl])=>{const r=box(.3,.02,.24,std({color:cl,roughness:.8}),a,b,c,bco);r.rotation.y=.3});
 bco.position.set(-4.2,0,.8);bco.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(bco);
 /* prateleira de produtos (tijolo atrás): 4 tábuas cheias */
 const ptM=std({color:'#7a4e2e',roughness:.6});const PX=-2.9,PZ=-3.72;
 [1.2,1.78,2.36,2.94].forEach(y=>box(2.9,.06,.5,ptM,PX,y,PZ,gp));[[-1.45],[1.45]].forEach(([d])=>box(.06,2.0,.5,ptM,PX+d,2.08,PZ,gp));
 [[-.9],[.9]].forEach(([d])=>{const s=box(.04,.04,.4,std({color:'#2b2b2e',metalness:.6}),PX+d,1.1,PZ,gp)});
 const cors=['#C8302C','#1e1e22','#2F5E9E','#E5B714','#3F7F78','#1e1e22'];
 BB.pomadas=[];for(let i=0;i<7;i++)BB.pomadas.push(pote(gp,PX-1.2+i*.4,1.23,PZ+.02,cors[i%6]));
 BB.oleos=[];for(let i=0;i<9;i++)BB.oleos.push(oleo(gp,PX-1.25+i*.31,1.81,PZ+.02));
 BB.perfumes=[];['#7aa6d8','#d8a07a','#9ad8b0','#d8d07a','#b89ad8','#7aa6d8'].forEach((c,i)=>BB.perfumes.push(perfume(gp,PX-1.15+i*.46,2.39,PZ+.02,c)));
 BB.caixas=[];for(let i=0;i<4;i++){const b=box(.5,.36,.34,std({color:['#E5B714','#f4f2ec','#C8302C','#f4f2ec'][i],roughness:.8}),PX-1.05+i*.7,3.15,PZ,gp);BB.caixas.push(b)}
 BB.prod=[...BB.pomadas,...BB.oleos,...BB.perfumes];
 BB.prodY=BB.prod.map(p=>p.position.y);
 /* etiquetas de preço na frente das tábuas */
 BB.precos=[['R$ 35',1.12],['R$ 25',1.7],['R$ 45',2.28]].map(([t,y])=>{const e=etiqueta(t,.5,.16);e.position.set(PX,y,PZ+.26);gp.add(e);e.userData.y0=y;return e});
 const pl=textPlane('PRODUTOS',1.3,.34,{bg:'#231819',fg:'#E5B714',border:'#E5B714',W:1024,fs:170});pl.position.set(PX,3.6,-3.96);gp.add(pl);
 /* realces (brilho quente) que acendem quando a narração cita cada produto */
 BB.realce=[glow(gp,PX,1.32,PZ+.3,1.3),glow(gp,PX,1.92,PZ+.3,1.3),glow(gp,PX,2.5,PZ+.3,1.3)];
 /* pó e teia (três meses parados) */
 const poM=std({map:TXB.po,transparent:true,depthWrite:false,roughness:1});BB.po=[1.2,1.78,2.36].map(y=>{const p=new T.Mesh(new T.PlaneGeometry(2.8,.5),poM);p.position.set(PX,y+.33,PZ+.27);p.visible=false;gp.add(p);return p});
 BB.teia=[];[[PX-1.42,2.92,1],[PX+1.42,2.92,-1],[PX+1.42,1.76,-1]].forEach(([x,y,s])=>{const m=new T.Mesh(new T.PlaneGeometry(.7,.7),std({map:TXB.teia,transparent:true,depthWrite:false,side:T.DoubleSide,roughness:1}));m.position.set(x+s*-.35,y-.35,PZ+.24);m.scale.x=s;m.rotation.z=0;m.visible=false;gp.add(m);BB.teia.push(m)});
 BB.graos=[];for(let i=0;i<70;i++){const m=glowSpr('#fff6e0',.05,.55);m.visible=false;gp.add(m);BB.graos.push({m,x:PX+(sr()-.5)*3,y:1+sr()*2.4,z:PZ+.3+sr()*1.2,f:.2+sr()*.5,p:sr()*7})}
 /* relógio de parede acima da porta da prateleira */
 const rel=new T.Group();cyl(.34,.34,.06,std({color:'#f4f2ec',roughness:.5}),0,0,0,rel,32).rotation.x=PI/2;const ar=new T.Mesh(new T.TorusGeometry(.34,.035,8,32),std({color:'#231819',roughness:.4}));rel.add(ar);
 for(let i=0;i<12;i++){const m=box(.02,.06,.01,pretoM,Math.sin(i/12*PI*2)*.27,Math.cos(i/12*PI*2)*.27,.035,rel);m.rotation.z=-i/12*PI*2}
 BB.pH=new T.Group();box(.03,.17,.012,pretoM,0,.07,.045,BB.pH);rel.add(BB.pH);BB.pM=new T.Group();box(.022,.26,.012,pretoM,0,.11,.055,BB.pM);rel.add(BB.pM);BB.pS=new T.Group();box(.01,.27,.01,std({color:'#C8302C'}),0,.1,.065,BB.pS);rel.add(BB.pS);
 rel.position.set(-.55,3.5,-3.95);gp.add(rel);
 /* néon quente sobre o espelho (o bloom só pega luz quente) */
 const nT=cvs(1024,192,(g,w,h)=>{g.clearRect(0,0,w,h);g.font='900 118px "Archivo Black",sans-serif';g.textAlign='center';g.textBaseline='middle';g.shadowColor='#FF8A3A';g.shadowBlur=26;g.fillStyle='#FFB060';g.fillText('BARBEARIA DO RAFA',w/2,h/2+6);g.shadowBlur=0;g.fillStyle='#FFE2B0';g.fillText('BARBEARIA DO RAFA',w/2,h/2+6)});
 const neon=new T.Mesh(new T.PlaneGeometry(3.4,.64),new T.MeshBasicMaterial({map:nT,transparent:true,toneMapped:false,depthWrite:false}));neon.position.set(1.9,3.82,-3.94);gp.add(neon);
 /* lâmpadas tubulares no teto e luz da janela */
 [[-2.6,-1.6],[1.8,-1.6],[-2.6,1.6],[1.8,1.6]].forEach(([x,z])=>{box(1.6,.06,.2,std({color:'#cfd5db',metalness:.5}),x,4.36,z,gp);box(1.5,.05,.12,emis('#FFFFFF',1.6),x,4.32,z,gp)});
 const hemi=new T.HemisphereLight('#fff4e6','#6a5a4a',.9);gp.add(hemi);
 const lu=dirL(gp,'#ffe2b0',1.6,v3(26,12,6),v3(0,0,-1.6),9);
 const pf=new T.PointLight('#fff2dc',.55,14,2);pf.position.set(0,3.9,0);gp.add(pf);const pf2=new T.PointLight('#fff2dc',.45,12,2);pf2.position.set(-2.6,3.9,-2);gp.add(pf2);
 const sp=new T.SpotLight('#fff0d8',1.1,9,PI/4,.6,1);sp.position.set(1.7,4.3,-1.4);sp.target.position.set(1.7,0,-2.4);sp.castShadow=true;sp.shadow.mapSize.set(2048,2048);sp.shadow.bias=-.0004;gp.add(sp,sp.target);
 /* feixes de sol entrando pela vitrine, com poeira dançando */
 BB.feixes=[[-.8],[.6],[1.6]].map(([z])=>feixe(gp,v3(4.6,3.0,z),v3(2.4,0,z-.4),.25,.9,'#FFE6B0',.07));
 /* textos que surgem (V11) */
 BB.p3m=placa(gp,'3 MESES\nDEPOIS',PX,2.25,-2.6,1.9,1.0,'#f3ead6','#231819','#C8302C',150);
 BB.ficha=new T.Group();{const f=cyl(.16,.16,.035,std({color:'#D9A931',roughness:.25,metalness:.8}),0,0,0,BB.ficha,28);f.rotation.x=PI/2;const fT=cvs(256,256,(g,w,h)=>{g.fillStyle='#D9A931';g.fillRect(0,0,w,h);g.strokeStyle='#8a6a1e';g.lineWidth=14;g.beginPath();g.arc(128,128,100,0,7);g.stroke();g.fillStyle='#6a4e12';g.fillRect(60,118,136,20);g.fillRect(118,60,20,136)});const fc=new T.Mesh(new T.CircleGeometry(.155,28),std({map:fT,roughness:.3,metalness:.6}));fc.position.z=.019;BB.ficha.add(fc)}
 BB.ficha.visible=false;gp.add(BB.ficha);
 BB.vend=[];for(let i=0;i<6;i++){const e=etiqueta('VENDIDO',.56,.17,'#44BD78','#FFFFFF','#2A7A4A',96);e.visible=false;gp.add(e);BB.vend.push(e)}
 return{nome:'Barbearia por dentro',janela:true,bg:'#1a120c',hemi,sol:lu,
  upd:(t)=>{BB.poste.material.map.offset.y=-t*.5}}});

/* ---------- CEN-63: sala do cliente à noite ---------- */
mkEnv('sala',gp=>{
 const ch=plane(10,10,tabM,gp);ch.rotation.x=-PI/2;ch.position.z=1;
 const tp=plane(3.6,2.4,std({map:TXB.tapete,roughness:1}),gp);tp.rotation.x=-PI/2;tp.position.set(0,.01,-1.1);
 const bgM=bump(std({map:rep(TXB.bege,3,2),roughness:.9}),.02);
 /* parede do fundo com janela grande (cidade à noite lá fora) */
 const pw=(x,y,w,h)=>{const p=plane(w,h,bgM,gp);p.position.set(x,y,-3.5)};pw(-3.5,2.2,4,4.4);pw(3.5,2.2,4,4.4);pw(0,.55,3,1.1);pw(0,3.9,3,1);
 const lt=plane(10,4.4,bgM,gp);lt.rotation.y=PI/2;lt.position.set(-4.5,2.2,1);const rt=plane(10,4.4,bgM,gp);rt.rotation.y=-PI/2;rt.position.set(4.5,2.2,1);
 const jm=std({color:'#f4f2ec',roughness:.6});[[0,1.1,3.1,.08],[0,3.4,3.1,.08]].forEach(([x,y,w,h])=>box(w,h,.1,jm,x,y,-3.5,gp));[[-1.5],[0],[1.5]].forEach(([x])=>box(.08,2.3,.1,jm,x,2.25,-3.5,gp));
 const vj=new T.Mesh(new T.PlaneGeometry(3,2.3),vidroM);vj.position.set(0,2.25,-3.5);gp.add(vj);
 /* cidade: prédios com janelas acesas */
 const cM=std({map:TXB.cidade,roughness:.9,emissive:'#ffffff',emissiveMap:TXB.cidade,emissiveIntensity:.9});
 [[-10,-26,8,22],[-3,-30,6,30],[3,-24,7,18],[10,-28,8,26],[-16,-34,7,16],[16,-36,8,20]].forEach(([x,z,w,h])=>{const b=new T.Mesh(new T.BoxGeometry(w,h,6),cM);b.position.set(x,h/2-4,z);gp.add(b)});
 /* sofá azul de três lugares com almofadas */
 const sfM=bump(std({map:rep(TXM.saco,2,2),color:'#3f5f9a',roughness:.95}),.02);
 const sf=new T.Group();box(3.0,.36,1.0,sfM,0,.36,0,sf);box(3.0,.9,.3,sfM,0,.85,-.42,sf);[-1,1].forEach(s=>box(.32,.62,1.0,sfM,s*1.6,.5,0,sf));
 [[-.75],[.75]].forEach(([x])=>box(1.36,.14,.86,std({color:'#4a6eaa',roughness:.95}),x,.6,.04,sf));
 const alm=box(.5,.42,.16,std({color:'#E5B714',roughness:1}),-1.1,.86,-.18,sf);alm.rotation.z=.2;
 [[-1.4,-.4],[1.4,-.4],[-1.4,.4],[1.4,.4]].forEach(([a,b])=>cyl(.04,.03,.18,std({color:'#5a3a22'}),a,.09,b,sf,8));
 sf.position.set(0,0,-2.55);sf.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});gp.add(sf);
 /* abajur de pé (luz quente), mesinha com caneca, quadro e planta */
 cyl(.18,.22,.04,pretoM,2.3,.02,-2.6,gp,18);cyl(.025,.025,2.0,pretoM,2.3,1.02,-2.6,gp,8);const cup=cyl(.22,.34,.4,std({color:'#f2e6c8',roughness:.8,emissive:'#ffcc80',emissiveIntensity:.5,side:T.DoubleSide}),2.3,2.1,-2.6,gp,24);
 const ab=new T.PointLight('#FFC27A',1.6,9,2);ab.position.set(2.3,1.9,-2.5);ab.castShadow=true;ab.shadow.mapSize.set(1024,1024);gp.add(ab);const gw=glowSpr('#FFB45A',1.4,.55);gw.position.set(2.3,2.05,-2.5);gp.add(gw);
 box(.6,.5,.6,std({color:'#6e4a2c',roughness:.6}),-2.2,.25,-2.5,gp);cyl(.07,.06,.14,std({color:'#C8302C',roughness:.5}),-2.1,.57,-2.4,gp,14);
 const qd=textPlane('',1.0,.7,{bg:'#E5B714',border:'#231819'});qd.position.set(-3.0,2.5,-3.48);gp.add(qd);
 cyl(.2,.16,.4,std({color:'#b0502e',roughness:.9}),-3.8,.2,-2.9,gp,14);for(let i=0;i<5;i++){const m=new T.Mesh(new T.IcosahedronGeometry(.32,0),std({color:'#3e7a3a',roughness:1}));m.position.set(-3.8+(sr()-.5)*.4,.7+i*.18,-2.9+(sr()-.5)*.3);m.castShadow=true;gp.add(m)}
 const hemi=new T.HemisphereLight('#b8c4ff','#3a2a20',.5);gp.add(hemi);
 const lu=dirL(gp,'#aab8ff',.5,v3(-6,10,-14),v3(0,0,-2),8,2048);
 const tv=new T.PointLight('#9aa8ff',.4,8,2);tv.position.set(0,2.6,1.5);gp.add(tv);
 return{nome:'Sala do cliente à noite',janela:true,bg:'#141B3A',hemi,sol:lu,lua:v3(-30,40,-120)}});

/* ---------- CELULAR 3D com a tela do AgendeGo (recriada dos prints reais) ---------- */
const TW=540,TH=1170,telaC=document.createElement('canvas');telaC.width=TW;telaC.height=TH;const tg=telaC.getContext('2d');
const telaT=new T.CanvasTexture(telaC);telaT.encoding=T.sRGBEncoding;telaT.anisotropy=8;
BB.fone=new T.Group();{const corpo=new T.Mesh(new T.BoxGeometry(.36,.76,.035),std({color:'#16181f',roughness:.3,metalness:.6}));corpo.castShadow=true;BB.fone.add(corpo);
 const borda=new T.Mesh(new T.BoxGeometry(.37,.77,.028),std({color:'#7C3AED',roughness:.3,metalness:.5}));BB.fone.add(borda);
 const scr=new T.Mesh(new T.PlaneGeometry(.335,.727),new T.MeshBasicMaterial({map:telaT,toneMapped:false}));scr.position.z=.0185;BB.fone.add(scr);BB.scr=scr}
BB.fone.visible=false;S.add(BB.fone);
const UI={bg:'#0F1424',card:'#151C2F',bd:'#28324C',txt:'#F4F5FA',sub:'#98A2B8',roxo:'#7C3AED',roxo2:'#8B5CF6',verde:'#22C55E'};
const F=(w,s)=>`${w} ${s}px Inter,Archivo,sans-serif`;
const rr=(x,y,w,h,r,fill,stroke,lw=2)=>{tg.beginPath();tg.roundRect(x,y,w,h,r);if(fill){tg.fillStyle=fill;tg.fill()}if(stroke){tg.strokeStyle=stroke;tg.lineWidth=lw;tg.stroke()}};
const txt=(s,x,y,f,c,al='left')=>{tg.font=f;tg.fillStyle=c;tg.textAlign=al;tg.textBaseline='alphabetic';tg.fillText(s,x,y)};
const logo=(x,y,s)=>{if(LOGO.complete&&LOGO.naturalWidth){tg.save();tg.beginPath();tg.roundRect(x,y,s,s,s*.22);tg.clip();tg.drawImage(LOGO,x,y,s,s);tg.restore()}else rr(x,y,s,s,s*.22,UI.roxo)};
const brl=v=>'R$ '+v.toFixed(2).replace('.',',');
function barra(hora,claro){txt(hora,36,46,F(700,24),claro?'#111':'#fff');tg.fillStyle='#fff';[0,1,2,3].forEach(i=>tg.fillRect(TW-118+i*10,40-i*5,7,6+i*5));rr(TW-66,26,38,20,5,null,'#fff',2);tg.fillRect(TW-63,29,26,14)}
const ico={barba:(x,y)=>{tg.fillStyle='#f4f2ec';tg.fillRect(x,y,84,84);tg.fillStyle='#2a1e1a';tg.beginPath();tg.moveTo(x+18,y+30);tg.quadraticCurveTo(x+42,y+92,x+66,y+30);tg.quadraticCurveTo(x+42,y+56,x+18,y+30);tg.fill();tg.fillStyle='#cfd5db';tg.fillRect(x+56,y+10,10,30)},
 pomada:(x,y)=>{tg.fillStyle='#f4f2ec';tg.fillRect(x,y,84,84);rr(x+14,y+22,56,14,4,'#1e1e22');rr(x+16,y+36,52,34,5,'#C8302C');tg.fillStyle='#f4f2ec';tg.fillRect(x+24,y+46,36,10)},
 perfume:(x,y)=>{tg.fillStyle='#f4f2ec';tg.fillRect(x,y,84,84);rr(x+34,y+12,16,14,2,'#D9A931');rr(x+20,y+26,44,48,6,'#7aa6d8');tg.fillStyle='rgba(255,255,255,.5)';tg.fillRect(x+26,y+32,8,34);tg.fillStyle='#231819';tg.fillRect(x+30,y+48,24,10)}};
const ITENS=[['barba','Barba','Barba completa com toalha quente',25],['pomada','Pomada modeladora','Efeito seco, fixação forte',35],['perfume','Perfume masculino','Fragrância amadeirada 50 ml',45]];
/* tela "Aproveite e adicione": sel = itens marcados (0..1 cada, para o toque), tot = total mostrado, toque = [x,y,k] */
function telaBump(st){tg.fillStyle=UI.bg;tg.fillRect(0,0,TW,TH);const gr=tg.createRadialGradient(TW*.8,TH*.1,10,TW*.8,TH*.1,520);gr.addColorStop(0,'rgba(124,58,237,.22)');gr.addColorStop(1,'rgba(124,58,237,0)');tg.fillStyle=gr;tg.fillRect(0,0,TW,TH);
 barra('19:42');
 logo(30,78,50);txt('Barbearia do Rafa',94,112,F(700,26),UI.txt);txt('Agendamento online',94,138,F(400,18),UI.sub);
 rr(20,170,TW-40,560,22,UI.card,UI.bd);
 tg.fillStyle='rgba(124,58,237,.25)';tg.beginPath();tg.arc(62,218,22,0,7);tg.fill();txt('3',62,227,F(800,24),UI.roxo2,'center');txt('Aproveite e adicione',98,228,F(700,30),UI.txt);
 ITENS.forEach(([k,n,d,v],i)=>{const y=262+i*152,s=st.sel[i]||0;rr(40,y,TW-80,136,16,s>.5?'rgba(124,58,237,.14)':'#111829',s>.5?UI.roxo:UI.bd,s>.5?3:2);
  tg.strokeStyle=UI.roxo2;tg.lineWidth=3;tg.beginPath();tg.arc(76,y+68,13,0,7);tg.stroke();if(s>0){tg.fillStyle=UI.roxo;tg.beginPath();tg.arc(76,y+68,13*Math.min(1,s*1.2),0,7);tg.fill();if(s>.6){tg.strokeStyle='#fff';tg.lineWidth=3.5;tg.beginPath();tg.moveTo(69,y+68);tg.lineTo(74,y+74);tg.lineTo(84,y+62);tg.stroke()}}
  tg.save();tg.beginPath();tg.roundRect(104,y+26,84,84,14);tg.clip();ico[k](104,y+26);tg.restore();
  txt(n,204,y+50,F(700,23),UI.txt);tg.font=F(400,16);const L=[];let cur='';d.split(' ').forEach(w=>{const q=cur?cur+' '+w:w;if(tg.measureText(q).width>150&&cur){L.push(cur);cur=w}else cur=q});L.push(cur);L.slice(0,3).forEach((l,j)=>txt(l,204,y+76+j*20,F(400,16),UI.sub));
  txt('+ '+brl(v),TW-56,y+84,F(800,21),UI.roxo2,'right')});
 rr(20,750,TW-40,268,22,UI.card,UI.bd);txt('Resumo do Agendamento',48,800,F(700,27),UI.txt);
 const ex=ITENS.filter((_,i)=>(st.sel[i]||0)>.5).map(x=>x[1].split(' ')[0]);
 [['Profissional','Rafael'],['Serviço(s)',ex.length?'Corte + '+ex.length+' extra'+(ex.length>1?'s':''):'1 Corte cabelo'],['Data/Hora','22/12 às 10:00']].forEach(([a,b],i)=>{txt(a,48,848+i*38,F(400,20),UI.sub);txt(b,TW-48,848+i*38,F(600,20),UI.txt,'right')});
 tg.fillStyle=UI.bd;tg.fillRect(48,948,TW-96,2);txt('Total',48,992,F(700,22),UI.txt);
 const big=1+.18*(st.pulso||0);tg.save();tg.translate(TW-48,994);tg.scale(big,big);txt(brl(st.tot),0,0,F(800,34),UI.roxo2,'right');tg.restore();
 const on=st.sel.some(s=>s>.5);const gb=tg.createLinearGradient(0,1040,TW,1110);gb.addColorStop(0,on?'#7C3AED':'#4a3a7a');gb.addColorStop(1,on?'#9B6BFF':'#4a3a7a');rr(20,1036,TW-40,76,16,gb);txt('Confirmar Agendamento  →',TW/2,1084,F(700,24),on?'#fff':'#a89cc8','center');
 if(st.toque){const[x,y,k]=st.toque;if(k>0&&k<1){tg.fillStyle=`rgba(255,255,255,${.5*(1-k)})`;tg.beginPath();tg.arc(x,y,20+60*k,0,7);tg.fill();tg.fillStyle=`rgba(255,255,255,${.85*(1-k)})`;tg.beginPath();tg.arc(x,y,18,0,7);tg.fill()}}
 rr(TW/2-70,TH-22,140,6,3,'#fff')}
/* tela de bloqueio com a notificação de agendamento (o barbeiro recebe) */
function telaNotif(st){const gr=tg.createLinearGradient(0,0,0,TH);gr.addColorStop(0,'#2a1d5a');gr.addColorStop(1,'#0F1424');tg.fillStyle=gr;tg.fillRect(0,0,TW,TH);barra('10:12');
 txt('10:12',TW/2,250,F(300,130),'#fff','center');txt('segunda-feira, 22 de dezembro',TW/2,300,F(500,24),'#d8d4f0','center');
 const k=st.k||0;if(k>0){const y=lp(-200,360,k);tg.save();tg.globalAlpha=Math.min(1,k*1.5);rr(24,y,TW-48,250,28,'rgba(244,245,250,.94)');logo(46,y+24,44);txt('AgendeGo',102,y+56,F(700,22),'#1a1a2e');txt('agora',TW-50,y+56,F(400,20),'#666','right');
  txt('Novo agendamento ✓',46,y+104,F(800,27),'#111');txt('Caio · Corte + Barba + Pomada + Perfume',46,y+142,F(500,20),'#333');txt('22/12 às 10:00',46,y+176,F(400,21),'#555');
  rr(46,y+194,222,40,12,'rgba(34,197,94,.15)');txt('+ R$ 105,00 em extras',60,y+221,F(800,19),'#15803d');txt('Total '+brl(st.tot||145),TW-50,y+221,F(800,22),'#5B21B6','right');tg.restore()}
 rr(TW/2-70,TH-22,140,6,3,'#fff')}
/* abertura do app e chamada final (teste grátis) */
function telaLogo(st){tg.fillStyle=UI.bg;tg.fillRect(0,0,TW,TH);const gr=tg.createRadialGradient(TW/2,TH*.42,10,TW/2,TH*.42,600);gr.addColorStop(0,'rgba(124,58,237,.45)');gr.addColorStop(1,'rgba(124,58,237,0)');tg.fillStyle=gr;tg.fillRect(0,0,TW,TH);barra('10:00');
 const s=CV.V11.f(cl01(st.k||0));tg.save();tg.translate(TW/2,TH*.36);tg.scale(s,s);logo(-110,-110,220);tg.restore();
 txt('AgendeGo',TW/2,TH*.36+180,F(800,54),'#fff','center');
 if(st.cta){txt('Agenda cheia',TW/2,TH*.36+250,F(500,28),UI.sub,'center');txt('vendendo mais',TW/2,TH*.36+286,F(500,28),UI.sub,'center');
  const c=CV.V11.f(cl01(st.c||0));if(c>0){tg.save();tg.translate(TW/2,TH*.36+360);tg.scale(c,c);rr(-190,-38,380,76,38,'rgba(34,197,94,.16)',UI.verde,3);txt('7 DIAS GRÁTIS',0,14,F(800,34),UI.verde,'center');tg.restore()}
  const b=CV.V11.f(cl01(st.b||0));if(b>0){const pz=1+.05*Math.sin((st.t||0)*8);tg.save();tg.translate(TW/2,TH*.36+480);tg.scale(b*pz,b*pz);const gb=tg.createLinearGradient(-200,0,200,0);gb.addColorStop(0,'#7C3AED');gb.addColorStop(1,'#A06BFF');rr(-200,-44,400,88,22,gb);txt('Saiba mais  →',0,14,F(800,34),'#fff','center');tg.restore()}}
 else txt('Agendamento online',TW/2,TH*.36+230,F(500,28),UI.sub,'center');
 if(st.toque){const[x,y,k]=st.toque;if(k>0&&k<1){tg.fillStyle=`rgba(255,255,255,${.5*(1-k)})`;tg.beginPath();tg.arc(x,y,20+70*k,0,7);tg.fill()}}
 rr(TW/2-70,TH-22,140,6,3,'#fff')}
let telaSt={m:'logo',k:1};
const telaDraw=()=>{if(!BB.fone.visible)return;const st=telaSt;if(st.m==='bump')telaBump(st);else if(st.m==='notif')telaNotif(st);else telaLogo(st);telaT.needsUpdate=true};
/* onde o celular fica: no suporte da bancada (barbearia) ou na mão do cliente (sala) */
const POSF={bancada:[[.1,1.47,-3.47],[-.22,0,0],1],sala:[[.06,1.22,-1.75],[-.12,0,0],1],perto:[[.1,1.3,-3.3],[-.2,0,0],1]};
function poeFone(k){const P=POSF[k];ENVS[envKey].gp.add(BB.fone);BB.fone.position.set(...P[0]);BB.fone.rotation.set(...P[1]);BB.fone.scale.setScalar(P[2]);BB.fone.visible=true}

/* ---------- efeitos ---------- */
const pop=(m,t,t0=.2,d=.45)=>{if(m.userData.s0==null)m.userData.s0=m.scale.x>.01?m.scale.x:1;m.visible=t>=t0;m.scale.setScalar(m.userData.s0*Math.max(.001,CV.V11.f(cl01((t-t0)/d))))};
const FT=i=>{const f=(ROTEIRO[rtI]||{}).ft||[];return f[i]!=null?f[i]:99};
const reset=()=>{BB.p3m.visible=false;BB.ficha.visible=false;BB.fone.visible=false;BB.po.forEach(p=>p.visible=false);BB.teia.forEach(p=>p.visible=false);BB.graos.forEach(p=>p.m.visible=false);
 BB.prod.forEach((p,i)=>{p.visible=true;p.position.y=BB.prodY[i];p.scale.setScalar(1)});BB.realce.forEach(g=>g.material.opacity=0);BB.precos.forEach(e=>{e.rotation.z=0;e.position.y=e.userData.y0;e.scale.setScalar(1)});BB.vend.forEach(e=>e.visible=false);
 BB.feixes.forEach(f=>f.material.opacity=.07);relogio(10,10)};
function relogio(h,m){BB.pH.rotation.z=-(h%12+m/60)/12*PI*2;BB.pM.rotation.z=-m/60*PI*2;BB.pS.rotation.z=-((m*7)%60)/60*PI*2}
const graos=t=>BB.graos.forEach((g,i)=>{g.m.visible=true;g.m.position.set(g.x+Math.sin(t*g.f+g.p)*.25,g.y+Math.sin(t*g.f*.7+g.p*2)*.2,g.z)});
/* produtos vendidos: some da prateleira com V08 (cai para dentro), aparece a etiqueta VENDIDO */
const VEND=[1,3,5,8,11,14];
Object.assign(FX,{
 limpa:{s(){reset()}},
 /* prateleira cheia, citada item a item (pomada, óleo, perfume): realce quente + produto sobe e volta (V04) */
 itens:{s(){reset()},u(t){[0,1,2].forEach(i=>{const k=cl01((t-FT(i))/.5),G=[BB.pomadas,BB.oleos,BB.perfumes][i];BB.realce[i].material.opacity=k>0?.18*Math.sin(Math.min(1,k*1.4)*PI*.5):0;
  G.forEach((p,j)=>{const q=cl01((t-FT(i)-j*.03)/.35);p.scale.setScalar(1+.22*Math.sin(CV.V04.f(q)*PI))})})}},
 precos:{s(){reset()},u(t){BB.precos.forEach((e,i)=>{const k=cl01((t-.15-i*.18)/.4);e.scale.setScalar(Math.max(.001,CV.V11.f(k)))})}},
 p3m:{s(){reset();BB.po.forEach(p=>p.visible=true);BB.teia.forEach(p=>p.visible=true)},u(t){pop(BB.p3m,t,.15,.45);graos(t)},e(){BB.p3m.visible=false}},
 /* três meses depois: pó, teia, grãos de poeira no feixe; a etiqueta de preço entorta (V08) */
 po:{s(){reset();BB.po.forEach(p=>p.visible=true);BB.teia.forEach(p=>p.visible=true);BB.feixes.forEach(f=>f.material.opacity=.11)},u(t){graos(t);const k=cl01((t-.9)/.35);BB.precos[0].rotation.z=-.35*CV.V08.f(k)+(t>1.25?.06*CV.V09.f(cl01((t-1.25)/.4)):0);BB.precos[0].position.y=BB.precos[0].userData.y0-.04*CV.V08.f(k)}},
 poFica:{s(){reset();BB.po.forEach(p=>p.visible=true);BB.teia.forEach(p=>p.visible=true);BB.precos[0].rotation.z=-.3},u(t){graos(t)}},
 /* "caiu a ficha": ficha dourada cai na cabeça do Rafael (V08), quica (V09) e rola para o chão */
 ficha:{s(){reset();BB.ficha.visible=true},u(t){const c=CB('rafael').mesh.position,top=c.y+2.02,k=cl01((t-FT(0)+.32)/.32);
  let y=lp(top+2.4,top,CV.V08.f(k));if(k>=1){const q=cl01((t-FT(0))/.55);y=top+.35*Math.sin(q*PI)-(q>=1?0:0);if(q>=1){const r=cl01((t-FT(0)-.55)/.5);y=lp(top,0.17,CV.V05.f(r))}}
  BB.ficha.position.set(c.x+.08,y,c.z+.25);BB.ficha.rotation.set(0,0,t*7);if(k>=1&&!tremor)tremor=[t,.3]}},
 /* relógio correndo até a "hora certa" e travando (V08) */
 relogio:{s(){reset()},u(t){const k=cl01(t/Math.min(FT(0),4)),m=lp(0,60*3+30,CV.V08.f(k));relogio(Math.floor(9+m/60),m%60)}},
 /* celular */
 foneLogo:{s(){reset();poeFone('bancada');telaSt={m:'logo',k:0}},u(t){telaSt.k=cl01((t-.3)/.45);telaDraw()}},
 foneSala:{s(){reset();poeFone('sala');telaSt={m:'bump',sel:[0,0,0],tot:40}},u(){telaDraw()}},
 /* "Aproveite e adicione": cada extra é tocado na palavra (barba, pomada, perfume); o total sobe no resumo */
 bump:{s(){reset();poeFone('sala');telaSt={m:'bump',sel:[0,0,0],tot:40}},u(t){const P=[[76,330],[76,482],[76,634]];let tot=40,tq=null,pul=0;
  [0,1,2].forEach(i=>{const k=cl01((t-FT(i))/.25);telaSt.sel[i]=k;if(k>=1)tot+=ITENS[i][3];const r=(t-FT(i)+.05)/.5;if(r>0&&r<1)tq=[P[i][0],P[i][1],r];const pz=(t-FT(i)-.25)/.35;if(pz>0&&pz<1)pul=Math.sin(pz*PI)});
  telaSt.tot=tot;telaSt.toque=tq;telaSt.pulso=pul;telaDraw()}},
 bumpTudo:{s(){reset();poeFone('sala');telaSt={m:'bump',sel:[1,1,1],tot:145}},u(t){const k=cl01((t-FT(0))/.6);telaSt.pulso=Math.sin(Math.min(1,k)*PI);telaSt.toque=k>0&&k<1?[TW/2,1074,k]:null;telaDraw()}},
 notif:{s(){reset();poeFone('bancada');telaSt={m:'notif',k:0,tot:145}},u(t){telaSt.k=CV.V04.f(cl01((t-.35)/.5));telaDraw()}},
 cta:{s(){reset();poeFone('bancada');telaSt={m:'logo',k:1,cta:true,c:0,b:0}},u(t){telaSt.t=t;telaSt.c=cl01((t-FT(0))/.4);telaSt.b=cl01((t-FT(1))/.4);const r=(t-FT(2))/.5;telaSt.toque=r>0&&r<1?[TW/2,TH*.36+480,r]:null;telaDraw()}},
 /* produtos saindo da prateleira (vendidos) */
 vendido:{s(){reset();VEND.forEach((j,n)=>{BB.prod[j].visible=false;const p=BB.prod[j];BB.vend[n].position.set(p.position.x,p.position.y+.12,p.position.z+.25);BB.vend[n].visible=true;BB.vend[n].scale.setScalar(1)})},u(){}},
 vendendo:{s(){reset()},u(t){VEND.forEach((j,n)=>{const t0=.3+n*.32,k=cl01((t-t0)/.3),p=BB.prod[j];p.visible=k<1;p.scale.setScalar(Math.max(.001,1-CV.V08.f(k)));
  const e=BB.vend[n];e.position.set(p.position.x,BB.prodY[j]+.12,p.position.z+.25);pop(e,t,t0+.2,.35)})}}
});
window.__BB=BB;
}
