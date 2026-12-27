/* ================= CENÁRIOS 3D: Táxis do Marne (biblioteca: CEN-34, CEN-35, CEN-36, CEN-13, CEN-20, CEN-09, CEN-11) ================= */
const glowTex=cvs(128,128,(g)=>{const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.25,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
glowTex.wrapS=glowTex.wrapT=T.ClampToEdgeWrapping;
const glowSpr=(c,s,o=.9)=>{const sp=new T.Sprite(new T.SpriteMaterial({map:glowTex,color:c,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:o}));sp.scale.set(s,s,1);return sp};
const emis=(c,i=1.5)=>std({color:c,emissive:c,emissiveIntensity:i});
const cyl=(rt,rb,h,m,x,y,z,par,seg=16)=>{const c=new T.Mesh(new T.CylinderGeometry(rt,rb,h,seg),m);c.position.set(x,y,z);c.castShadow=c.receiveShadow=true;par.add(c);return c};
const beam=(a,b,r,m,par)=>{const d=b.clone().sub(a),len=d.length(),c=new T.Mesh(new T.CylinderGeometry(r,r,len,6),m);c.position.copy(a).add(b).multiplyScalar(.5);c.quaternion.setFromUnitVectors(v3(0,1,0),d.normalize());c.castShadow=true;par.add(c);return c};
const plane=(w,h,m,par)=>{const p=new T.Mesh(new T.PlaneGeometry(w,h),m);p.receiveShadow=true;par.add(p);return p};
const textPlane=(txt,w,h,o={})=>{const W2=o.W||512,H2=Math.round(W2*h/w);const t=cvs(W2,H2,(g)=>{g.fillStyle=o.bg||'#f3ead6';g.fillRect(0,0,W2,H2);if(o.border){g.strokeStyle=o.border;g.lineWidth=W2*.03;g.strokeRect(W2*.03,W2*.03,W2-W2*.06,H2-W2*.06)}
 g.fillStyle=o.fg||'#231819';g.textAlign='center';g.textBaseline='middle';g.font=`900 ${o.fs||H2*.5}px "Archivo Black",sans-serif`;String(txt).split('\n').forEach((l,i,a)=>g.fillText(l,W2/2,H2/2+(i-(a.length-1)/2)*(o.fs||H2*.5)*1.05))});t.wrapS=t.wrapT=T.ClampToEdgeWrapping;
 const m=new T.Mesh(new T.PlaneGeometry(w,h),std({map:t,roughness:.8,transparent:!!o.tr,emissive:o.em?'#fff':'#000',emissiveMap:o.em?t:null,emissiveIntensity:o.em||0}));m.castShadow=!!o.cast;m.receiveShadow=true;return m};

/* ---------- texturas ---------- */
/* céu pintado: gradiente por altura + nuvens de ruído fbm com base iluminada e topo em sombra */
function ceuPintado(w,h,cores,nv){return cvs(w,h,(g)=>{const im=g.createImageData(w,h),d=im.data,n=mkNoise(nv.seed,64,32);
 const hex=c=>[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)];const C=cores.map(([p,c])=>[p,hex(c)]);
 const grad=v=>{for(let i=0;i<C.length-1;i++)if(v<=C[i+1][0]){const k=(v-C[i][0])/(C[i+1][0]-C[i][0]);return C[i][1].map((x,j)=>x+(C[i+1][1][j]-x)*k)}return C[C.length-1][1]};
 const luz=hex(nv.luz),som=hex(nv.sombra),E=nv.esc,FY=32*E*2.2;
 for(let y=0;y<h;y++){const v=y/h,band=smooth(nv.v0,nv.v0+.08,v)*(1-smooth(nv.v1-.06,nv.v1,v)),base=grad(v);
  for(let x=0;x<w;x++){const u=x/w,o=(y*w+x)*4;let r=base[0],gg=base[1],b=base[2];
   if(band>0){const f=fbm(n,u*64*E,v*FY,5),a=smooth(nv.cob,nv.cob+(nv.borda||.24),f)*band;
    if(a>0){const fu=fbm(n,u*64*E,(v-.018)*FY,5);let lit=cl01(.5+(f-fu)*7);if(nv.baixo)lit=1-lit;   /* topo (dia) ou base (alvorada) iluminados */
     r+=(som[0]+(luz[0]-som[0])*lit-r)*a*nv.op;gg+=(som[1]+(luz[1]-som[1])*lit-gg)*a*nv.op;b+=(som[2]+(luz[2]-som[2])*lit-b)*a*nv.op}}
   d[o]=r;d[o+1]=gg;d[o+2]=b;d[o+3]=255}}
 g.putImageData(im,0,0);if(nv.estrelas)for(let i=0;i<1400;i++){g.fillStyle=`rgba(255,255,255,${.3+sr()*.6})`;g.beginPath();g.arc(sr()*w,sr()*h*.46,sr()<.05?1.6:.7,0,7);g.fill()}})}
const TXM={
 /* paralelepípedo molhado: pedras arredondadas cinza-azuladas, rejunte escuro */
 pedra:cvs(512,512,(g,w,h)=>{g.fillStyle='#1d1f26';g.fillRect(0,0,w,h);const s=32;for(let y=0;y<h/s;y++)for(let x=-1;x<w/s+1;x++){const ox=(y%2)*s/2,cx=x*s+ox+s/2,cy=y*s+s/2,v=70+sr()*40;
  const gr=g.createRadialGradient(cx-5,cy-6,2,cx,cy,s*.55);gr.addColorStop(0,`rgb(${v+30},${v+34},${v+44})`);gr.addColorStop(1,`rgb(${v-30},${v-28},${v-20})`);g.fillStyle=gr;g.beginPath();g.ellipse(cx,cy,s*.44,s*.4,0,0,7);g.fill()}
  suja(g,w,h,.6)}),
 /* fachada haussmanniana: pedra creme, janelas altas, sacadas de ferro, mansarda de zinco */
 fachada:[0,1,2].map(k=>cvs(512,1024,(g,w,h)=>{g.fillStyle=['#D8CBB0','#CFC0A2','#DDD2BA'][k];g.fillRect(0,0,w,h);
  for(let y=150;y<h;y+=14){g.fillStyle='rgba(0,0,0,.06)';g.fillRect(0,y,w,2)}
  g.fillStyle='#6E7887';g.fillRect(0,0,w,150);g.fillStyle='#59616e';for(let x=0;x<w;x+=18)g.fillRect(x,0,3,150);
  const fl=[[190,130],[350,140],[520,140],[690,140],[860,150]];
  fl.forEach(([y,hh],f)=>{for(let i=0;i<4;i++){const x=40+i*120;const lit=sr()<(k===1?.55:.4);
   g.fillStyle='#8c7e66';g.fillRect(x-8,y-8,76,hh+16);g.fillStyle=lit?'#FFC86A':'#26314d';g.fillRect(x,y,60,hh);
   if(lit){g.fillStyle='rgba(255,240,200,.6)';g.fillRect(x+4,y+4,24,hh-8)}g.fillStyle='#3a3226';g.fillRect(x+28,y,4,hh);g.fillRect(x,y+hh*.45,60,4)}
   if(f===0||f===3){g.fillStyle='#16151a';g.fillRect(10,y+hh-6,w-20,8);for(let x=14;x<w-14;x+=10)g.fillRect(x,y+hh-40,3,36);g.fillRect(10,y+hh-42,w-20,5)}});
  g.fillStyle='#3b2f25';for(let i=0;i<4;i++)g.fillRect(40+i*120,h-110,60,110);g.fillStyle='rgba(255,200,110,.85)';if(k!==2)g.fillRect(160,h-100,60,90);suja(g,w,h,.8)})),
 cascalho:cvs(512,512,(g,w,h)=>{g.fillStyle='#8a8070';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=sr();g.fillStyle=v<.4?'#a39782':v<.75?'#6f6658':v<.95?'#bdb29a':'#4f4a42';g.fillRect(sr()*w,sr()*h,2+sr()*2,2+sr()*2)}}),
 grama:cvs(256,256,(g,w,h)=>{g.fillStyle='#2f4a2a';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){g.fillStyle=sr()<.5?'#3b5a33':'#24391f';g.fillRect(sr()*w,sr()*h,1,3)}}),
 terra:cvs(512,512,(g,w,h)=>{g.fillStyle='#6b5038';g.fillRect(0,0,w,h);for(let i=0;i<120;i++){const x=sr()*w,y=sr()*h,r=8+sr()*30,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(150,110,70,.35)':'rgba(40,28,18,.35)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
  for(let i=0;i<40;i++){g.strokeStyle='rgba(40,28,18,.4)';g.lineWidth=2;g.beginPath();const y=sr()*h;g.moveTo(0,y);g.bezierCurveTo(w*.3,y+sr()*20-10,w*.6,y+sr()*20-10,w,y)} }),
 lama:cvs(1024,1024,(g,w,h)=>{g.fillStyle='#7a4a28';g.fillRect(0,0,w,h);for(let i=0;i<90;i++){g.strokeStyle='rgba(45,25,12,.3)';g.lineWidth=1+sr()*2;g.beginPath();let x=sr()*w,y=sr()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=sr()*40-20;y+=sr()*40-20;g.lineTo(x,y)}g.stroke()}for(let i=0;i<520;i++){const x=sr()*w,y=sr()*h,r=10+sr()*45,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,sr()<.5?'rgba(196,120,64,.4)':'rgba(60,34,18,.45)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}}),
 tabua:cvs(1024,1024,(g,w,h)=>{const n=8;for(let i=0;i<n;i++){const v=sr();g.fillStyle=v<.33?'#6d4a2e':v<.66?'#7b5535':'#5e3f27';g.fillRect(i*w/n,0,w/n,h);for(let k=0;k<14;k++){g.strokeStyle=`rgba(${sr()<.5?'30,18,8':'150,100,60'},.25)`;g.lineWidth=1+sr()*2;g.beginPath();const x=i*w/n+sr()*w/n;g.moveTo(x,0);g.bezierCurveTo(x+sr()*10-5,h*.3,x+sr()*10-5,h*.7,x+sr()*8-4,h);g.stroke()}
  for(let k=0;k<26;k++){const x=i*w/n+sr()*w/n,a=.18+sr()*.3;g.strokeStyle=`rgba(${sr()<.6?'28,15,6':'176,122,74'},${a})`;g.lineWidth=1+sr()*3.5;g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+sr()*16-8,h*.33,x+sr()*16-8,h*.66,x+sr()*12-6,h);g.stroke()}
  if(sr()<.6){const kx=i*w/n+w/n*(.3+sr()*.4),ky=sr()*h;for(let r=22;r>3;r-=4){g.strokeStyle=`rgba(30,16,6,${.25+(22-r)/40})`;g.lineWidth=2;g.beginPath();g.ellipse(kx,ky,r*.55,r*1.6,0,0,7);g.stroke()}}
  g.fillStyle='rgba(0,0,0,.6)';g.fillRect(i*w/n,0,5,h);g.fillStyle='rgba(255,220,170,.12)';g.fillRect(i*w/n+5,0,3,h);g.fillStyle='#2a2a2a';[40,h-40].forEach(y=>{g.beginPath();g.arc(i*w/n+w/n/2,y,4,0,7);g.fill()})}suja(g,w,h,.7)}),
 saco:cvs(512,512,(g,w,h)=>{g.fillStyle='#b9a47a';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=6)for(let x=0;x<w;x+=6){const o=((x+y)/6)%2;g.fillStyle=o?'rgba(60,40,20,.22)':'rgba(255,240,210,.14)';g.fillRect(x,y,o?6:3,o?3:6)}for(let i=0;i<40;i++){const x=sr()*w,y=sr()*h,r=20+sr()*60,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(90,60,30,.25)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}}),
 papel:cvs(256,256,(g,w,h)=>{g.fillStyle='#efe6cf';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,50,40,.35)';g.lineWidth=2;for(let y=40;y<h-20;y+=18){g.beginPath();g.moveTo(24,y);g.lineTo(w-24-sr()*60,y);g.stroke()}}),
 estrelas:ceuPintado(2048,1024,[[0,'#070a1c'],[.42,'#141B3A'],[.5,'#2a3358'],[.53,'#1a2040'],[1,'#0a0c18']],{seed:5,v0:.28,v1:.5,esc:1,cob:.6,op:.55,luz:'#5d6a9c',sombra:'#0d1230',estrelas:true}),
 estrelasVelho:cvs(8,8,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#070a1c');gr.addColorStop(.5,'#141B3A');gr.addColorStop(.62,'#2a3358');gr.addColorStop(1,'#0a0c18');g.fillStyle=gr;g.fillRect(0,0,w,h);for(let i=0;i<1600;i++){g.fillStyle=`rgba(255,255,255,${.3+sr()*.6})`;g.beginPath();g.arc(sr()*w,sr()*h*.5,sr()<.05?1.8:.8,0,7);g.fill()}}),
 alvorada:ceuPintado(2048,1024,[[0,'#5c6aa6'],[.33,'#A6ADCE'],[.47,'#F2C27A'],[.5,'#e89a5a'],[.52,'#7a5a52'],[1,'#3a2a2a']],{seed:9,v0:.2,v1:.49,esc:.8,cob:.52,op:.85,luz:'#FBDDAE',sombra:'#B7A6C8',baixo:true}),
 alvoradaVelha:cvs(8,8,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#5c6aa6');gr.addColorStop(.35,'#A6ADCE');gr.addColorStop(.5,'#F2C27A');gr.addColorStop(.56,'#e89a5a');gr.addColorStop(1,'#3a2a2a');g.fillStyle=gr;g.fillRect(0,0,w,h);
  for(let i=0;i<14;i++){const x=sr()*w,y=h*(.18+sr()*.25),r=40+sr()*90;g.fillStyle=`rgba(255,${210+sr()*30},${180+sr()*40},.28)`;g.beginPath();g.ellipse(x,y,r*1.8,r*.35,0,0,7);g.fill()}}),
 diaCeu:ceuPintado(2048,1024,[[0,'#0E7EE7'],[.45,'#8FC6F5'],[.5,'#cfe3f5'],[.52,'#9aa6b4'],[1,'#6a7480']],{seed:3,v0:.18,v1:.49,esc:1.1,cob:.52,op:1,luz:'#FFFFFF',sombra:'#8A9DCB'}),
 diaVelho:cvs(8,8,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#0E7EE7');gr.addColorStop(.5,'#8FC6F5');gr.addColorStop(1,'#cfe3f5');g.fillStyle=gr;g.fillRect(0,0,w,h);
  for(let i=0;i<16;i++){const x=sr()*w,y=h*(.1+sr()*.35),r=30+sr()*60;g.fillStyle='rgba(255,255,255,.9)';for(let k=0;k<5;k++){g.beginPath();g.arc(x+k*r*.5,y+Math.sin(k)*r*.2,r*(.5+.3*Math.sin(k*2)),0,7);g.fill()}}})
};
[TXM.estrelas,TXM.alvorada,TXM.diaCeu].forEach(t=>{t.wrapS=T.RepeatWrapping;t.wrapT=T.ClampToEdgeWrapping});
const ceu=new T.Mesh(new T.SphereGeometry(400,48,24),new T.MeshBasicMaterial({map:TXM.estrelas,side:T.BackSide,fog:false,toneMapped:false}));S.add(ceu);
const CEUS={noite:TXM.estrelas,alvorada:TXM.alvorada,dia:TXM.diaCeu};
const lua=glowSpr('#fff4d8',26,1);const luaD=new T.Mesh(new T.CircleGeometry(3.2,40),new T.MeshBasicMaterial({color:'#fdf3d6',fog:false,toneMapped:false}));S.add(lua,luaD);

/* ---------- táxi Renault de 1914 (vermelho, capota preta, rodas de raio, faróis de latão) ---------- */
const MT={ver:std({color:'#9E2A23',roughness:.35,metalness:.25}),pre:std({color:'#16151A',roughness:.45,metalness:.3}),lat:std({color:'#B08D3C',roughness:.3,metalness:.85}),
 mad:std({color:'#C9A36A',roughness:.6}),pneu:std({color:'#1b1b1e',roughness:.9}),vid:std({color:'#2a3550',roughness:.1,metalness:.5}),couro:std({color:'#3a2418',roughness:.7})};
function makeTaxi(det=true,cor){const g=new T.Group();const ver=cor?std({color:cor,roughness:.35,metalness:.25}):MT.ver;
 box(1.5,.18,3.9,MT.pre,0,.62,0,g);                                 /* chassi */
 const capo=box(1.0,.62,.95,ver,0,1.0,-1.45,g);                     /* capô */
 box(1.06,.66,.1,MT.lat,0,1.0,-1.95,g);                             /* radiador */
 box(1.5,.5,1.95,ver,0,1.0,.85,g);                                  /* cabine embaixo */
 box(1.5,.7,1.95,MT.pre,0,1.6,.85,g);                               /* cabine em cima */
 box(1.6,.08,2.1,MT.pre,0,2.0,.85,g);                               /* teto */
 if(det){box(1.46,.42,.04,MT.vid,0,1.62,-.13,g);[-1,1].forEach(s=>{box(.04,.4,1.5,MT.vid,s*.76,1.62,.85,g)})}
 box(1.5,.12,.5,MT.couro,0,1.0,-.45,g);box(1.5,.6,.12,MT.couro,0,1.22,-.2,g);   /* banco do motorista */
 if(det){const vol=new T.Mesh(new T.TorusGeometry(.2,.03,8,20),MT.pre);vol.position.set(.38,1.48,-.78);vol.rotation.x=-.9;g.add(vol);beam(v3(.38,1.0,-1.0),v3(.38,1.45,-.8),.025,MT.pre,g)}
 [-1,1].forEach(s=>{const p=cyl(.11,.13,.2,MT.lat,s*.42,1.42,-1.95,g,12);p.rotation.x=PI/2;g.userData['farol'+s]=p});
 const rodas=[];[[-.78,-1.25],[.78,-1.25],[-.78,1.3],[.78,1.3]].forEach(([x,z])=>{const w=new T.Group();w.position.set(x,.45,z);
  const pn=new T.Mesh(new T.TorusGeometry(.38,.08,8,det?24:12),MT.pneu);pn.rotation.y=PI/2;pn.castShadow=true;w.add(pn);
  if(det){for(let i=0;i<10;i++){const a=i/10*PI*2;beam(v3(0,0,0),v3(0,Math.sin(a)*.34,Math.cos(a)*.34),.022,MT.mad,w)}const hub=new T.Mesh(new T.CylinderGeometry(.08,.08,.14,12),MT.lat);hub.rotation.z=PI/2;w.add(hub)}
  else{const d=new T.Mesh(new T.CylinderGeometry(.33,.33,.06,12),MT.mad);d.rotation.z=PI/2;w.add(d)}
  g.add(w);rodas.push(w)});
 [-1,1].forEach(s=>{const f=new T.Mesh(new T.CylinderGeometry(.5,.5,.3,12,1,true,0,PI),MT.pre);f.rotation.z=PI/2;f.rotation.x=0;f.position.set(s*.78,.55,-1.25);f.rotation.set(0,0,s*PI/2);g.add(f);
  box(.3,.05,1.35,MT.pre,s*.78,.6,.0,g)});                          /* paralamas e estribo */
 const gl=[-1,1].map(s=>{const sp=glowSpr('#ffd9a0',1.6,.85);sp.position.set(s*.42,1.42,-2.1);g.add(sp);return sp});
 g.userData.rodas=rodas;g.userData.glow=gl;return g}

const ENVS={};let envKey='';
const mkEnv=(k,o)=>{const gp=new T.Group();gp.visible=false;S.add(gp);ENVS[k]=Object.assign({gp,upd:()=>{}},o(gp));return ENVS[k]};
function dirL(gp,c,i,p,tg,ext=20,ms=4096){const l=new T.DirectionalLight(c,i);l.position.copy(p);l.target.position.copy(tg);l.castShadow=true;l.shadow.mapSize.set(ms,ms);l.shadow.bias=-.0005;const sc=l.shadow.camera;sc.left=sc.bottom=-ext;sc.right=sc.top=ext;sc.near=1;sc.far=200;gp.add(l,l.target);return l}
const feixeTex=cvs(64,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.15,'rgba(255,255,255,.9)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 const gx=g.createLinearGradient(0,0,w,0);gx.addColorStop(0,'rgba(0,0,0,1)');gx.addColorStop(.5,'rgba(0,0,0,0)');gx.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=gx;g.fillRect(0,0,w,h)});
feixeTex.wrapS=T.RepeatWrapping;
function feixe(par,de,ate,r0,r1,cor,op){const d=ate.clone().sub(de),len=d.length();const geo=new T.CylinderGeometry(r0,r1,len,24,1,true);geo.translate(0,-len/2,0);
 const m=new T.Mesh(geo,new T.MeshBasicMaterial({map:feixeTex,color:cor,transparent:true,opacity:op,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false,toneMapped:false}));
 m.position.copy(de);m.quaternion.setFromUnitVectors(v3(0,-1,0),d.normalize());m.renderOrder=5;par.add(m);return m}
const lampM=emis('#FFC86A',2.2),ferroM=std({color:'#1F3A2E',roughness:.5,metalness:.6});
function lampiao(gp,x,z,luz){cyl(.07,.1,3.4,ferroM,x,1.7,z,gp,8);box(.34,.42,.34,lampM,x,3.55,z,gp);cyl(.02,.26,.22,ferroM,x,3.86,z,gp,4);const sp=glowSpr('#FFC86A',2.4,.9);sp.position.set(x,3.55,z);gp.add(sp);feixe(gp,v3(x,3.4,z),v3(x,0,z),.15,1.6,'#FFC86A',.16);
 if(luz){const p=new T.PointLight('#FFB45A',2.2,13,1.6);p.position.set(x,3.3,z);gp.add(p)}}

/* ---------- CEN-34: rua de Paris, 1914 ---------- */
let taxiLulu;const ruaTaxis=[];
mkEnv('rua',gp=>{const chao=plane(16,200,std({map:rep(TXM.pedra,6,75),roughness:.22,metalness:.15}),gp);chao.rotation.x=-PI/2;chao.position.set(0,0,-50);
 [-1,1].forEach(s=>{const c=box(2,.15,200,std({color:'#7d776c',roughness:.8}),s*5,.075,-50,gp);
  for(let i=0;i<10;i++){const z=8-i*9.2,f=TXM.fachada[(i+(s>0?1:0))%3];const m=[std({color:'#a89b80'}),std({color:'#a89b80'}),std({color:'#59616e'}),std({color:'#59616e'}),std({map:f,emissive:'#fff',emissiveMap:f,emissiveIntensity:.32,roughness:.8}),std({map:f,emissive:'#fff',emissiveMap:f,emissiveIntensity:.32,roughness:.8})];
   const b=new T.Mesh(new T.BoxGeometry(9.2,14,8),m);b.rotation.y=s>0?-PI/2:PI/2;b.position.set(s*10,7,z);b.receiveShadow=true;gp.add(b)}});
 [[-4.4,5],[4.4,-4],[-4.4,-13],[4.4,-22],[-4.4,-31],[4.4,-40]].forEach(([x,z],i)=>lampiao(gp,x,z,i<3));
 /* Torre Eiffel ao fundo (silhueta de treliça com luzinhas) */
 const tw=new T.Group(),twM=std({color:'#3a2f2a',roughness:.7,metalness:.4});const H2=46,leg=(y)=>9*Math.pow(1-y/H2,1.6)+.6;
 for(let s=0;s<4;s++){const a=PI/4+s*PI/2;for(let k=0;k<12;k++){const y0=k*H2/12,y1=(k+1)*H2/12;beam(v3(Math.cos(a)*leg(y0),y0,Math.sin(a)*leg(y0)),v3(Math.cos(a)*leg(y1),y1,Math.sin(a)*leg(y1)),.35*(1-k/14),twM,tw)}}
 [7,17,32].forEach(y=>{const p=new T.Mesh(new T.BoxGeometry(leg(y)*1.6+1,.6,leg(y)*1.6+1),twM);p.position.y=y;tw.add(p)});beam(v3(0,44,0),v3(0,52,0),.25,twM,tw);
 for(let i=0;i<30;i++){const y=sr()*44,a=sr()*PI*2,sp=glowSpr('#FFC86A',.9,.8);sp.position.set(Math.cos(a)*leg(y),y,Math.sin(a)*leg(y));tw.add(sp)}
 tw.position.set(4,0,-150);gp.add(tw);
 taxiLulu=makeTaxi(true);taxiLulu.position.set(1.9,0,0);gp.add(taxiLulu);
 [[-2.2,-9,0],[1.9,-14,0],[-2,-22,PI],[2,-30,0]].forEach(([x,z,r])=>{const t=makeTaxi(false);t.position.set(x,0,z);t.rotation.y=r;gp.add(t);ruaTaxis.push(t)});
 const carroMin=makeTaxi(true,'#1d1c22');carroMin.position.set(-1.8,0,3);gp.add(carroMin);
 const hemi=new T.HemisphereLight('#7f8fd0','#1a140e',.55);gp.add(hemi);const lu=dirL(gp,'#aab8ff',.7,v3(-14,30,-30),v3(0,0,-6),26);
 return{nome:'Rua de Paris, 1914',ceu:'noite',fog:['#141B3A',40,260],hemi,sol:lu,carroMin}});

/* ---------- CEN-35: esplanada dos Invalides ---------- */
const invTaxis=[];let taxiInv;
mkEnv('invalides',gp=>{const ch=plane(80,120,std({map:rep(TXM.cascalho,14,20),roughness:.9}),gp);ch.rotation.x=-PI/2;ch.position.set(0,0,-30);
 [-1,1].forEach(s=>{const gm=plane(8,90,std({map:rep(TXM.grama,3,30),roughness:1}),gp);gm.rotation.x=-PI/2;gm.position.set(s*16,.01,-30)});
 /* Dôme des Invalides: corpo de pedra, tambor com colunas, cúpula dourada, lanterna e agulha */
 const pedraM=std({map:TXM.fachada[2],emissive:'#fff',emissiveMap:TXM.fachada[2],emissiveIntensity:.25,roughness:.85}),cre=std({map:rep(TXM.pedra,4,3),color:'#b9ad94',roughness:.85});
 box(34,11,10,[cre,cre,std({color:'#59616e'}),cre,pedraM,pedraM],0,5.5,-62,gp);box(14,15,12,cre,0,7.5,-58,gp);
 cyl(6.2,6.4,7,cre,0,18,-60,gp,32);for(let i=0;i<20;i++){const a=i/20*PI*2;cyl(.28,.28,6.4,std({color:'#efe6d2'}),Math.cos(a)*6.5,18,-60+Math.sin(a)*6.5,gp,8)}
 const ouro=std({color:'#D9A931',roughness:.28,metalness:.9,emissive:'#6a4a10',emissiveIntensity:.35});
 const dome=new T.Mesh(new T.SphereGeometry(6.4,40,20,0,PI*2,0,PI/2),std({color:'#2d3340',roughness:.4,metalness:.6}));dome.position.set(0,21.5,-60);dome.scale.y=1.35;gp.add(dome);
 for(let i=0;i<16;i++){const a=i/16*PI*2;const rib=new T.Mesh(new T.TorusGeometry(6.45,.12,6,30,PI/2),ouro);rib.position.set(0,21.5,-60);rib.rotation.set(0,a,PI/2);rib.scale.set(1.35,1,1);gp.add(rib)}
 cyl(1.1,1.4,3,ouro,0,31.5,-60,gp,16);cyl(.05,.5,5,ouro,0,35.5,-60,gp,8);
 const dl=new T.SpotLight('#ffd890',2.5,70,PI/7,.5,1);dl.position.set(0,6,-30);dl.target.position.set(0,24,-60);gp.add(dl,dl.target);
 /* fileiras de táxis com faróis acesos, virados para quem chega */
 for(let r=0;r<6;r++)for(let c=0;c<4;c++){const x=-7.5+c*5,z=-r*5.4;const det=r===0&&c===2;const t=makeTaxi(det);t.position.set(x,0,z);t.rotation.y=PI;gp.add(t);invTaxis.push(t);if(det)taxiInv=t}
 [[-12,6],[12,6],[-12,-8],[12,-8],[-12,-22],[12,-22]].forEach(([x,z],i)=>lampiao(gp,x,z,i<2));
 const hemi=new T.HemisphereLight('#7f8fd0','#1a140e',.5);gp.add(hemi);const lu=dirL(gp,'#aab8ff',.8,v3(-20,34,10),v3(0,0,-8),30);
 const fr=new T.PointLight('#ffd9a0',2.2,18,1.6);fr.position.set(2.5,2.2,4);gp.add(fr);
 const placa=textPlane('600 TÁXIS',5,1.4,{bg:'#1f2f55',fg:'#f3ead6',border:'#D9A931',cast:true});placa.position.set(0,5.2,3);gp.add(placa);placa.visible=false;
 beam(v3(-2.2,0,3),v3(-2.2,4.5,3),.06,ferroM,gp);beam(v3(2.2,0,3),v3(2.2,4.5,3),.06,ferroM,gp);
 return{nome:'Esplanada dos Invalides',ceu:'noite',fog:['#141B3A',40,190],hemi,sol:lu,placa,lua:v3(-9,50,-150)}});

/* ---------- CEN-36: estrada do interior à noite (comboio) ---------- */
const PATH=s=>v3(s,0,5*Math.sin(s/30)),PTAN=s=>v3(1,0,5/30*Math.cos(s/30)).normalize();
const comboio=[];let pBordeaux,p25;
mkEnv('estrada',gp=>{const ch=plane(500,300,std({map:rep(TXM.grama,60,40),color:'#556b4a',roughness:1}),gp);ch.rotation.x=-PI/2;ch.position.set(40,-.02,0);
 /* fita da estrada seguindo a curva */
 const N=320,pos=[],uv=[],idx=[];for(let i=0;i<=N;i++){const s=-120+i*1.2,p=PATH(s),t=PTAN(s),n=v3(-t.z,0,t.x);[-1,1].forEach(k=>{const q=p.clone().add(n.clone().multiplyScalar(k*2));pos.push(q.x,.01,q.z);uv.push(k<0?0:1,i*.3)});if(i<N){const a=i*2;idx.push(a,a+2,a+1,a+1,a+2,a+3)}}
 const rg=new T.BufferGeometry();rg.setAttribute('position',new T.Float32BufferAttribute(pos,3));rg.setAttribute('uv',new T.Float32BufferAttribute(uv,2));rg.setIndex(idx);rg.computeVertexNormals();
 const road=new T.Mesh(rg,std({map:rep(TXM.terra,1,1),roughness:.95,side:T.DoubleSide}));road.receiveShadow=true;gp.add(road);
 /* plátanos dos dois lados */
 const tronco=std({color:'#6f6555',roughness:.9}),copa=std({color:'#243a22',roughness:1});
 for(let s=-110;s<200;s+=8){const p=PATH(s),t=PTAN(s),n=v3(-t.z,0,t.x);[-1,1].forEach(k=>{const q=p.clone().add(n.clone().multiplyScalar(k*(3.6+sr()*.6)));cyl(.18,.26,4.2,tronco,q.x,2.1,q.z,gp,7);
  const c=new T.Mesh(new T.IcosahedronGeometry(1.9+sr()*.6,1),copa);c.position.set(q.x,4.8+sr()*.6,q.z);c.scale.set(1,.85,1);c.castShadow=true;gp.add(c)})}
 for(let i=0;i<10;i++){const t=makeTaxi(i<3);gp.add(t);comboio.push(t)}
 const carroMin=makeTaxi(false,'#1d1c22');gp.add(carroMin);carroMin.visible=false;
 pBordeaux=textPlane('BORDEAUX →',2.6,.7,{bg:'#f3ead6',fg:'#1F2F55',border:'#C8302C',cast:true});{const p=PATH(30),n=v3(0,0,1);pBordeaux.position.set(p.x,2.2,p.z+3.2);gp.add(pBordeaux);beam(v3(p.x,0,p.z+3.25),v3(p.x,2,p.z+3.25),.05,ferroM,gp)}
 p25=new T.Group();{const d=new T.Mesh(new T.CircleGeometry(.6,40),std({map:cvs(256,256,(g)=>{g.fillStyle='#fff';g.beginPath();g.arc(128,128,126,0,7);g.fill();g.strokeStyle='#C8302C';g.lineWidth=34;g.beginPath();g.arc(128,128,108,0,7);g.stroke();g.fillStyle='#231819';g.font='900 96px "Archivo Black",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('25',128,124);g.font='700 30px Archivo,sans-serif';g.fillText('km/h',128,182)}),roughness:.6}));
  d.position.y=2.1;d.castShadow=true;p25.add(d);beam(v3(0,0,-.02),v3(0,1.6,-.02),.05,ferroM,p25);const p=PATH(60);p25.position.set(p.x,0,p.z+3);gp.add(p25)}
 const hemi=new T.HemisphereLight('#6f7fc0','#120e0a',.45);gp.add(hemi);const lu=dirL(gp,'#aab8ff',.75,v3(-20,40,30),v3(0,0,0),40);
 const fl=new T.PointLight('#ffd9a0',2,16,1.6);gp.add(fl);
 return{nome:'Estrada à noite',ceu:'noite',fog:['#141B3A',25,140],hemi,sol:lu,carroMin,fl,lua:v3(120,70,-200),
  upd:(t)=>{const lead=4*t-30;comboio.forEach((c,i)=>{const s=lead-i*8,p=PATH(s),tg=PTAN(s);c.position.copy(p);c.rotation.y=Math.atan2(-tg.x,-tg.z);c.userData.rodas.forEach(w=>w.rotation.x-=.16)});
   const l=comboio[0].position;fl.position.set(l.x+3,2,l.z)}}});

/* ---------- CEN-13 adaptado: gabinete do general (e, de dia, o Tesouro) ---------- */
let mapaTex,calTex,calFolha,trem,papelReq,carimbo,pilha,placaConta,mapaArrow=0,mapaRecua=0;
function drawMapa(){const g=mapaTex.userData.g,w=1024,h=640;g.fillStyle='#e9dcb8';g.fillRect(0,0,w,h);g.fillStyle='rgba(120,90,40,.12)';for(let i=0;i<60;i++){g.beginPath();g.arc(sr()*w,sr()*h,20+sr()*60,0,7);g.fill()}
 g.strokeStyle='rgba(90,70,40,.25)';g.lineWidth=1;for(let x=0;x<w;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}for(let y=0;y<h;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}
 g.strokeStyle='#4a7fc1';g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(1000,150);g.bezierCurveTo(820,220,760,120,620,250);g.bezierCurveTo(540,320,520,330,470,380);g.stroke();
 g.lineWidth=7;g.beginPath();g.moveTo(470,380);g.bezierCurveTo(400,430,300,420,40,520);g.stroke();
 g.fillStyle='#2f5f9a';g.font='italic 900 36px "Archivo Black",sans-serif';g.save();g.translate(760,200);g.rotate(-.2);g.fillText('LA MARNE',0,0);g.restore();
 g.fillStyle='#C8302C';g.beginPath();g.arc(420,420,46,0,7);g.fill();g.strokeStyle='#231819';g.lineWidth=6;g.stroke();g.fillStyle='#231819';g.font='900 44px "Archivo Black",sans-serif';g.fillText('PARIS',350,510);
 g.font='700 26px Archivo,sans-serif';g.fillText('BORDEAUX ↓',60,610);
 const k=cl01(mapaArrow)*(1-.55*cl01(mapaRecua));if(k>0){const x0=980,y0=40,x1=lp(x0,520,k),y1=lp(y0,350,k);g.strokeStyle='#16151A';g.lineWidth=34;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();
  const a=Math.atan2(y1-y0,x1-x0)+(mapaRecua>.5?PI:0);const hx=mapaRecua>.5?x1:x1,hy=y1;g.fillStyle='#16151A';g.beginPath();g.moveTo(hx+Math.cos(a)*40,hy+Math.sin(a)*40);g.lineTo(hx+Math.cos(a+2.4)*46,hy+Math.sin(a+2.4)*46);g.lineTo(hx+Math.cos(a-2.4)*46,hy+Math.sin(a-2.4)*46);g.fill();
  if(k>.95&&mapaRecua<.1){g.fillStyle='#fff';g.strokeStyle='#C8302C';g.lineWidth=6;g.beginPath();g.roundRect(560,250,190,74,12);g.fill();g.stroke();g.fillStyle='#C8302C';g.font='900 50px "Archivo Black",sans-serif';g.fillText('50 km',575,305)}}
 mapaTex.needsUpdate=true}
function drawCal(d){const g=calTex.userData.g,w=256,h=320;g.fillStyle='#f6f1e4';g.fillRect(0,0,w,h);g.fillStyle='#C8302C';g.fillRect(0,0,w,70);g.fillStyle='#fff';g.font='900 34px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('SET 1914',w/2,48);
 g.fillStyle='#231819';g.font='900 170px "Archivo Black",sans-serif';g.fillText(d,w/2,240);g.font='700 26px Archivo,sans-serif';g.fillText(d==7?'DOMINGO':'SÁBADO',w/2,295);g.textAlign='left';calTex.needsUpdate=true}
mkEnv('gabinete',gp=>{const W2=10,D=9,H2=4.4,tab=std({map:rep(TXM.tabua,2,1),roughness:.85});
 /* parede do fundo em 4 peças em volta do vão da janela (x −3,7…−1,5; y 1,65…3,35): a luz de fora entra pelo vão e desenha a janela no chão */
 const pm=std({map:rep(TXM.tabua,3,1.2),roughness:.85}),wall=(x0,x1,y0,y1)=>{const p=new T.Mesh(new T.PlaneGeometry(x1-x0,y1-y0),pm);p.position.set((x0+x1)/2,(y0+y1)/2,-4);p.receiveShadow=p.castShadow=true;gp.add(p)};
 wall(-5,-3.7,0,H2);wall(-1.5,5,0,H2);wall(-3.7,-1.5,0,1.65);wall(-3.7,-1.5,3.35,H2);
 [-1,1].forEach(s=>{const p=plane(D,H2,std({map:rep(TXM.tabua,3,1.2),roughness:.85}),gp);p.rotation.y=-s*PI/2;p.position.set(s*W2/2,H2/2,.5);p.castShadow=true});
 const fl=plane(W2,D,std({map:rep(TXM.tabua,3,3),roughness:.7}),gp);fl.rotation.x=-PI/2;fl.position.set(0,0,.5);
 const tz=std({color:'#8f96a0',roughness:.5,metalness:.6});const ce=plane(W2,D,tz,gp);ce.rotation.x=PI/2;ce.position.set(0,H2,.5);ce.castShadow=true;for(let i=0;i<10;i++)box(.08,.06,D,std({color:'#6d737c',metalness:.6,roughness:.4}),-4.5+i,H2-.03,.5,gp);
 /* lá fora, em 3D: a rua de Paris vista do 2º andar (o céu é o da luz da cena) */
 const fora=new T.Group();gp.add(fora);const chF=plane(80,60,std({map:rep(TXM.pedra,10,8),roughness:.3,metalness:.1}),fora);chF.rotation.x=-PI/2;chF.position.set(-2,-6,-34);
 for(let i=0;i<7;i++){const f=TXM.fachada[i%3],fm=std({map:f,emissive:'#fff',emissiveMap:f,emissiveIntensity:.35,roughness:.8}),gm=std({color:'#59616e'});
  const b2=new T.Mesh(new T.BoxGeometry(9.2,16,8),[gm,gm,gm,gm,fm,fm]);b2.position.set(-30+i*9.4,2,-26);fora.add(b2)}
 const lamps=new T.Group();lamps.position.y=-6;fora.add(lamps);for(let i=0;i<4;i++)lampiao(lamps,-12+i*7,-16,false);
 for(let i=0;i<3;i++){const t=makeTaxi(false);t.position.set(-8+i*5,-6,-20+(i%2)*1.5);t.rotation.y=PI/2;fora.add(t)}
 const vidro=new T.Mesh(new T.PlaneGeometry(2.2,1.7),std({color:'#9fb6d8',transparent:true,opacity:.08,roughness:.05,metalness:.9}));vidro.position.set(-2.6,2.5,-3.99);gp.add(vidro);
 const feixeJan=feixe(gp,v3(-2.6,2.5,-3.95),v3(-.2,0,2.2),.95,1.6,'#FFE2B0',.2);
 [[0,.9],[0,-.9]].forEach(([x,y])=>box(2.4,.1,.12,tab,-2.6,2.5+y,-3.94,gp));[-1.15,0,1.15].forEach(x=>box(.1,1.9,.12,tab,-2.6+x,2.5,-3.94,gp));
 /* calendário de parede (a folha do dia 6 cai) */
 calTex=cvs(256,320,()=>{});drawCal(6);const cb=new T.Mesh(new T.PlaneGeometry(.8,1),std({map:calTex,roughness:.8}));cb.position.set(2.4,2.6,-3.97);gp.add(cb);
 const fTex=cvs(256,320,()=>{});{const sv=calTex;calTex=fTex;drawCal(6);calTex=sv}drawCal(7);
 calFolha=new T.Group();const fm=new T.Mesh(new T.PlaneGeometry(.8,1),std({map:fTex,roughness:.8,side:T.DoubleSide}));fm.position.y=-.5;calFolha.add(fm);calFolha.position.set(2.4,3.1,-3.95);gp.add(calFolha);
 /* mesa com o mapa */
 mapaTex=cvs(1024,640,()=>{});drawMapa();
 box(3.4,.1,2.2,tab,0,1.05,0,gp);[[-1.5,-.95],[1.5,-.95],[-1.5,.95],[1.5,.95]].forEach(([x,z])=>box(.12,1,.12,tab,x,.5,z,gp));
 const mp=new T.Mesh(new T.PlaneGeometry(3.2,2),std({map:mapaTex,roughness:.85}));mp.rotation.x=-PI/2;mp.position.set(0,1.106,0);mp.receiveShadow=true;gp.add(mp);
 /* miniaturas: bandeirinhas e o trenzinho lotado */
 [[-.6,.3,'#C8302C'],[.2,-.4,'#1F2F55'],[.9,-.6,'#16151A'],[1.2,-.7,'#16151A']].forEach(([x,z,c])=>{beam(v3(x,1.1,z),v3(x,1.4,z),.008,std({color:'#555'}),gp);box(.14,.09,.01,std({color:c}),x+.07,1.36,z,gp)});
 trem=new T.Group();const tm=std({color:'#2b2f3a',metalness:.6,roughness:.4}),tr2=std({color:'#7a2436',roughness:.5});
 box(.34,.18,.14,tm,0,.09,0,trem);cyl(.06,.06,.22,tm,.2,.1,0,trem,10).rotation.z=PI/2;cyl(.025,.025,.1,tm,.25,.22,0,trem,8);for(let i=1;i<4;i++){box(.3,.14,.14,tr2,-i*.36,.07,0,trem);
  for(let k=0;k<7;k++){const s=new T.Mesh(new T.CylinderGeometry(.018,.018,.07,6),std({color:k%2?'#3F4E7E':'#C8302C'}));s.position.set(-i*.36+(k%4)*.06-.09,.17+Math.floor(k/4)*.05,(k%2)*.05-.025);trem.add(s)}}
 trem.position.set(-.2,1.11,.35);trem.rotation.y=-.5;gp.add(trem);
 const fum=[];for(let i=0;i<6;i++){const sp=glowSpr('#ddd',.25,.5);sp.position.set(.25,.35+i*.07,0);trem.add(sp);fum.push(sp)}
 /* papel de requisição e carimbo */
 papelReq=new T.Group();{const p=new T.Mesh(new T.PlaneGeometry(.6,.8),std({map:cvs(256,340,(g,w,h)=>{g.fillStyle='#efe6cf';g.fillRect(0,0,w,h);g.fillStyle='#231819';g.font='700 18px Archivo,sans-serif';g.fillText('GOUVERNEMENT MILITAIRE',22,40);g.fillText('DE PARIS',80,64);g.strokeStyle='rgba(60,50,40,.4)';g.lineWidth=2;for(let y=100;y<300;y+=20){g.beginPath();g.moveTo(22,y);g.lineTo(w-22-sr()*60,y);g.stroke()}}),roughness:.9}));p.rotation.x=-PI/2;papelReq.add(p);
  const st=new T.Mesh(new T.PlaneGeometry(.56,.2),new T.MeshBasicMaterial({map:cvs(256,92,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#C8302C';g.lineWidth=7;g.strokeRect(6,6,w-12,h-12);g.fillStyle='#C8302C';g.font='900 38px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('RÉQUISITION',w/2,62)}),transparent:true}));st.rotation.x=-PI/2;st.rotation.z=.15;st.position.set(0,.003,.05);st.visible=false;papelReq.add(st);papelReq.userData.st=st}
 papelReq.position.set(.6,1.11,.5);gp.add(papelReq);
 carimbo=new T.Group();cyl(.12,.12,.1,std({color:'#3a2418'}),0,.05,0,carimbo,16);cyl(.04,.05,.3,std({color:'#6d4a2e'}),0,.25,0,carimbo,10);const kn=new T.Mesh(new T.SphereGeometry(.08,12,8),std({color:'#6d4a2e'}));kn.position.y=.42;carimbo.add(kn);carimbo.position.set(.6,1.6,.55);gp.add(carimbo);
 /* Tesouro: pilha de recibos, carimbo PAGO, placa da conta */
 pilha=new T.Group();for(let i=0;i<26;i++){const r=new T.Mesh(new T.BoxGeometry(.42,.012,.3),std({map:TXM.papel,roughness:.9}));r.position.set((sr()-.5)*.08,i*.014,(sr()-.5)*.08);r.rotation.y=(sr()-.5)*.4;r.castShadow=true;pilha.add(r)}pilha.position.set(-.5,1.11,.3);pilha.visible=false;gp.add(pilha);
 const pago=new T.Mesh(new T.PlaneGeometry(.5,.2),new T.MeshBasicMaterial({map:cvs(256,100,(g,w,h)=>{g.strokeStyle='#1f7a3a';g.lineWidth=8;g.strokeRect(6,6,w-12,h-12);g.fillStyle='#1f7a3a';g.font='900 56px "Archivo Black",sans-serif';g.textAlign='center';g.fillText('PAGO',w/2,72)}),transparent:true}));pago.rotation.x=-PI/2;pago.rotation.z=-.2;pago.position.set(-.5,1.5,.3);pago.visible=false;gp.add(pago);
 placaConta=textPlane('70.012 F',2.6,.9,{bg:'#f3ead6',fg:'#C8302C',border:'#231819',cast:true});placaConta.position.set(0,2.6,-1.6);placaConta.visible=false;gp.add(placaConta);
 const lamp=new T.Group();beam(v3(0,H2,0),v3(0,3.5,0),.015,std({color:'#222'}),lamp);const ab=new T.Mesh(new T.ConeGeometry(.34,.24,20,1,true),std({color:'#1F3A2E',side:T.DoubleSide,metalness:.5,roughness:.4}));ab.position.y=3.4;lamp.add(ab);
 const lb=new T.Mesh(new T.SphereGeometry(.09,12,8),emis('#FFC86A',3));lb.position.y=3.3;lamp.add(lb);const lg=glowSpr('#FFC86A',1.4,.8);lg.position.y=3.3;lamp.add(lg);gp.add(lamp);
 const pl=new T.PointLight('#FFC08a',2.6,12,1.3);pl.position.set(0,3.2,0);pl.castShadow=true;pl.shadow.mapSize.set(1024,1024);pl.shadow.bias=-.002;gp.add(pl);
 const hemi=new T.HemisphereLight('#8a90b8','#2a1a10',.45);gp.add(hemi);const sol=dirL(gp,'#fff2d8',0,v3(-9.5,11,-17),v3(-.4,0,1.4),10,2048);
 return{nome:'Gabinete',ceu:null,janela:true,bg:'#0d0a08',hemi,sol,pl,pago,trem,fum,feixeJan,fora,
  upd:(t,dt)=>{fum.forEach((s,i)=>{const u=((t*.8+i/6)%1);s.position.set(.25-u*.25,.3+u*.5,0);s.material.opacity=.5*(1-u);s.scale.setScalar(.12+u*.3)})}}});

/* ---------- CEN-20 adaptado: dentro do táxi (painel, volante, taxímetro, banco de trás) ---------- */
let taxTex,taxVal=0,taxRun=false,taxBand,fundoTaxi;
function drawTax(){const g=taxTex.userData.g,w=256,h=200;g.fillStyle='#0f0e10';g.fillRect(0,0,w,h);g.fillStyle='#e9dcb8';g.beginPath();g.roundRect(14,14,w-28,h-28,14);g.fill();g.fillStyle='#231819';g.font='700 22px Archivo,sans-serif';g.textAlign='center';g.fillText('TAXAMÈTRE',w/2,48);
 g.fillStyle='#16151A';g.fillRect(30,66,w-60,70);g.fillStyle='#FFC86A';g.font='700 52px "Courier New",monospace';g.fillText(taxVal.toFixed(2).replace('.',','),w/2,118);g.fillStyle='#231819';g.font='700 20px Archivo,sans-serif';g.fillText('FRANCS',w/2,165);g.textAlign='left';taxTex.needsUpdate=true}
mkEnv('taxi',gp=>{const ver=std({color:'#7a2420',roughness:.6}),mad=std({color:'#6d4a2e',roughness:.5}),pre=MT.pre;
 box(1.9,.5,.12,mad,0,1.15,-1.0,gp);box(1.9,.08,.6,pre,0,1.42,-1.2,gp);                  /* painel */
 [-1,1].forEach(s=>box(.08,1.2,.08,pre,s*.95,1.9,-1.05,gp));box(1.98,.08,.08,pre,0,2.5,-1.05,gp);box(1.9,.06,3.6,pre,0,2.55,.6,gp);  /* colunas do para-brisa e teto */
 const vol=new T.Mesh(new T.TorusGeometry(.26,.035,10,28),pre);vol.position.set(.42,1.45,-.62);vol.rotation.x=-.85;gp.add(vol);beam(v3(.42,1.0,-1.0),v3(.42,1.42,-.66),.03,pre,gp);
 box(1.9,.16,.7,MT.couro,0,.72,-.05,gp);box(1.9,.8,.14,MT.couro,0,1.15,.35,gp);              /* banco do motorista */
 box(.08,1.5,2.0,ver,-1.0,1.4,1.35,gp);box(.08,1.5,2.0,ver,1.0,1.4,1.35,gp);box(2.0,1.5,.08,ver,0,1.4,2.4,gp);   /* cabine de trás */
 box(1.9,.2,.7,MT.couro,0,.78,2.0,gp);box(1.9,.8,.16,MT.couro,0,1.25,2.32,gp);
 const vidT=std({color:'#9fb6d8',transparent:true,opacity:.14,roughness:.05,metalness:.9});[-1,1].forEach(s=>box(.04,.5,.9,vidT,s*1.03,1.75,1.4,gp));box(.9,.45,.04,vidT,0,1.8,2.45,gp);
 box(2,.08,4,pre,0,.62,.7,gp);
 /* taxímetro de latão com bandeirinha */
 taxTex=cvs(256,200,()=>{});drawTax();const tx=new T.Group();box(.42,.36,.2,MT.lat,0,0,0,tx);const fc=new T.Mesh(new T.PlaneGeometry(.38,.3),std({map:taxTex,emissive:'#fff',emissiveMap:taxTex,emissiveIntensity:.25,roughness:.5}));fc.position.z=.101;tx.add(fc);
 taxBand=new T.Group();beam(v3(0,0,0),v3(0,.34,0),.018,MT.lat,taxBand);const bd=textPlane('LIBRE',.26,.14,{bg:'#C8302C',fg:'#fff',cast:true});bd.position.set(0,.36,0);taxBand.add(bd);taxBand.position.set(.2,.18,.02);tx.add(taxBand);
 tx.position.set(-.55,1.62,-.86);tx.rotation.y=.35;gp.add(tx);
 /* lá fora: fundo pintado e árvores que passam */
 fundoTaxi={inv:cvs(1024,512,(g,w,h)=>{g.fillStyle='#141B3A';g.fillRect(0,0,w,h);g.fillStyle='#232a44';g.fillRect(0,h*.55,w,h);g.fillStyle='#D9A931';g.beginPath();g.ellipse(w*.62,h*.3,70,90,0,PI,0);g.fill();g.fillRect(w*.62-70,h*.3,140,90);g.fillRect(w*.62-6,h*.3-150,12,70);
   g.fillStyle='#c9bca0';g.fillRect(w*.3,h*.42,w*.65,h*.14);for(let i=0;i<30;i++){g.fillStyle='#ffd9a0';g.beginPath();g.arc(40+i*33,h*.72+(i%3)*14,5,0,7);g.fill()}}),
  est:cvs(1024,512,(g,w,h)=>{g.fillStyle='#141B3A';g.fillRect(0,0,w,h);g.fillStyle='#10140f';g.fillRect(0,h*.58,w,h);g.fillStyle='#3b3226';g.beginPath();g.moveTo(w*.46,h*.58);g.lineTo(w*.54,h*.58);g.lineTo(w,h);g.lineTo(0,h);g.fill();
   for(let i=0;i<6;i++){const x=w*.5+(i-2.5)*14*(1-i*.1),y=h*.6+i*4;g.fillStyle='rgba(255,217,160,.9)';g.beginPath();g.arc(x,y,3+i,0,7);g.fill()}for(let i=0;i<40;i++){g.fillStyle=`rgba(255,255,255,${.3+sr()*.5})`;g.fillRect(sr()*w,sr()*h*.5,2,2)}}),
  dia:cvs(1024,512,(g,w,h)=>{g.fillStyle='#8FC6F5';g.fillRect(0,0,w,h);for(let i=0;i<8;i++){g.fillStyle=['#D8CBB0','#CFC0A2','#DDD2BA'][i%3];g.fillRect(i*130,h*.15,124,h*.6);g.fillStyle='#6E7887';g.fillRect(i*130,h*.15,124,30);for(let k=0;k<6;k++){g.fillStyle='#26314d';g.fillRect(i*130+14+(k%3)*36,h*.25+Math.floor(k/3)*70,20,44)}}g.fillStyle='#7d776c';g.fillRect(0,h*.75,w,h)})};
 const bgM=new T.MeshBasicMaterial({map:fundoTaxi.est,toneMapped:false,fog:false});const bg=new T.Mesh(new T.PlaneGeometry(16,8),bgM);bg.position.set(0,2.2,-9);gp.add(bg);
 const arv=[];for(let i=0;i<8;i++){const a=new T.Group();cyl(.15,.2,4,std({color:'#2a2a24'}),0,2,0,a,6);const c=new T.Mesh(new T.IcosahedronGeometry(1.4,1),std({color:'#162414',roughness:1}));c.position.y=4.4;a.add(c);a.position.set(i%2?3.2:-3.2,0,-8+i*2.2);gp.add(a);arv.push(a)}
 const gr=plane(12,24,std({color:'#20261c',roughness:1}),gp);gr.rotation.x=-PI/2;gr.position.set(0,0,-4);
 const hemi=new T.HemisphereLight('#7f8fd0','#1a140e',.55);gp.add(hemi);const sol=dirL(gp,'#aab8ff',.6,v3(-4,8,-6),v3(0,1,0),6,1024);
 const pl=new T.PointLight('#ffd09a',1.6,6,1.5);pl.position.set(-.5,2.2,-.4);gp.add(pl);
 return{nome:'Dentro do táxi',ceu:null,bg:'#141B3A',hemi,sol,pl,bgM,bg,gr,arv,mov:false,
  upd:(t,dt)=>{const E=ENVS.taxi;arv.forEach(a=>{a.visible=E.mov&&!hostK;if(E.mov){a.position.z+=dt*9;if(a.position.z>4)a.position.z-=17.6}});
   if(taxRun){taxVal+=dt*(E.rapido?55:1.3);drawTax()}}}});

/* ---------- CEN-09 + CEN-11: campo do Marne e trincheira alemã ---------- */
mkEnv('campo',gp=>{const nz=mkNoise(21,32,32),crat=[];
 const altura=(x,z)=>{const quieto=Math.max(smooth(4,9,Math.abs(z+30)),0)*smooth(2,6,Math.abs(z+44.3))*(Math.abs(x)<16&&z>-18&&z<4?.18:1);
  let h=(fbm(nz,x*.06+9,z*.06+9,4)-.5)*1.6*quieto+(fbm(nz,x*.5,z*.5,2)-.5)*.12*quieto;crat.forEach(([cx,cz,r])=>{const d=Math.hypot(x-cx,z-cz);h-=.45*Math.exp(-((d/r)**2))});return h};
 const geo=new T.PlaneGeometry(420,420,210,210);geo.rotateX(-PI/2);const pa=geo.attributes.position,cols=[];
 const ch=new T.Mesh(geo,std({map:rep(TXM.lama,40,40),bumpMap:rep(TXM.lama,40,40),bumpScale:.06,roughness:.62,metalness:.04,vertexColors:true}));ch.receiveShadow=true;gp.add(ch);ch.position.z=-30;
 ch.userData.fazer=()=>{for(let i=0;i<pa.count;i++){const x=pa.getX(i),z=pa.getZ(i)-30;const y=altura(x,z);pa.setY(i,y);const v=fbm(nz,x*.03,z*.03,3);const k=.72+v*.55,w=cl01(-y*1.2);cols.push(k*(1-w*.25),k*(1-w*.3),k*(1-w*.2))}
  geo.setAttribute('color',new T.Float32BufferAttribute(cols,3));geo.computeVertexNormals()};
 /* crateras com água refletindo o céu */
 for(let i=0;i<9;i++){const x=(sr()-.5)*40,z=-6-sr()*40;if(Math.abs(z+30)<5)continue;const r=1+sr()*1.6;crat.push([x,z,r*1.1]);const rim=new T.Mesh(new T.TorusGeometry(r,.35,8,24),std({map:TXM.lama,roughness:.8}));rim.rotation.x=-PI/2;rim.scale.z=.5;rim.position.set(x,.05,z);rim.receiveShadow=rim.castShadow=true;gp.add(rim);
  const w=new T.Mesh(new T.CircleGeometry(r*.85,24),std({color:'#6a7da6',roughness:.05,metalness:.8}));w.rotation.x=-PI/2;w.position.set(x,-.22,z);gp.add(w);rim.position.y=-.05}
 ch.userData.fazer();
 /* arame farpado */
 const fio=std({color:'#2a2622',metalness:.6,roughness:.5});for(let x=-20;x<20;x+=2.4){beam(v3(x,0,-12),v3(x+.2,1.3,-12),.05,std({color:'#4a3a2a'}),gp)}for(let k=0;k<3;k++)beam(v3(-20,.4+k*.35,-12),v3(18,.4+k*.35,-12),.012,fio,gp);
 /* árvores mortas */
 const mt=std({color:'#3a2c22',roughness:1});[[-12,-18],[9,-22],[16,-8],[-6,-40]].forEach(([x,z])=>{beam(v3(x,0,z),v3(x+.3,4.5,z),.2,mt,gp);beam(v3(x+.2,3,z),v3(x+1.6,4.4,z+.4),.07,mt,gp);beam(v3(x+.25,3.6,z),v3(x-1.2,4.8,z-.3),.06,mt,gp)});
 /* rio Marne e a placa */
 const rio=plane(160,7,std({color:'#5d78a8',roughness:.04,metalness:.85}),gp);rio.rotation.x=-PI/2;rio.position.set(0,-.02,-30);
 [-1,1].forEach(s=>{const b=box(160,.4,1.2,std({map:rep(TXM.grama,30,1),roughness:1}),0,.1,-30+s*4,gp)});
 const pm=textPlane('LA MARNE',2.4,.7,{bg:'#f3ead6',fg:'#1F2F55',border:'#231819',cast:true});pm.position.set(3,1.9,-25.2);gp.add(pm);beam(v3(3,0,-25.3),v3(3,1.6,-25.3),.06,std({color:'#4a3a2a'}),gp);
 /* trincheira alemã: sacos de areia e tábuas */
 const sc=std({map:TXM.saco,bumpMap:TXM.saco,bumpScale:.03,roughness:.95});for(let r=0;r<3;r++)for(let i=0;i<14;i++){const s=new T.Mesh(new T.SphereGeometry(.5,16,10),sc);s.scale.set(.98,.4,.6);s.position.set(-6+i*.92+(r%2)*.46+(sr()-.5)*.06,.2+r*.34,-44+(sr()-.5)*.08);s.rotation.y=(sr()-.5)*.2;s.castShadow=s.receiveShadow=true;gp.add(s)}
 box(13,1.4,.1,std({map:rep(TXM.tabua,4,.5),roughness:.9}),0,.7,-45,gp);
 const peri=new T.Group();box(.18,1.2,.18,std({color:'#6F7C8C',metalness:.5,roughness:.5}),0,.6,0,peri);box(.18,.18,.34,std({color:'#6F7C8C',metalness:.5}),0,1.2,.1,peri);peri.position.set(2.2,.6,-44.3);gp.add(peri);
 const sun=glowSpr('#ffd9a0',40,.9);sun.position.set(-60,8,-200);gp.add(sun);
 const hemi=new T.HemisphereLight('#c8b8d8','#3a2416',.6);gp.add(hemi);const sol=dirL(gp,'#ffd9a0',1.6,v3(-40,14,-60),v3(0,0,-20),40);
 return{nome:'Campo do Marne',ceu:'alvorada',fog:['#A6ADCE',40,220],hemi,sol,sun}});

/* ---------- relevo nas texturas (07-paleta E): o próprio desenho vira mapa de relevo ---------- */
{const BUMP=new Map([[TXM.pedra.image,.06],[TXM.tabua.image,.035],[TXM.cascalho.image,.04],[TXM.terra.image,.04],[TXM.grama.image,.03],...TXM.fachada.map(f=>[f.image,.02])]);
 Object.values(ENVS).forEach(E=>E.gp.traverse(o=>{if(!o.material)return;(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{if(m.map&&!m.bumpMap&&BUMP.has(m.map.image)){m.bumpMap=m.map;m.bumpScale=BUMP.get(m.map.image);m.needsUpdate=true}})}))}

/* ---------- o táxi por dentro fica DENTRO de um cenário 3D (regra: fundo sempre 3D) ---------- */
const HOST={est:'estrada',inv:'invalides',dia:'rua'};let hostK=null;
const ancora=()=>hostK==='estrada'?comboio[2]:hostK==='invalides'?taxiInv:taxiLulu;
const _hm=new T.Matrix4(),_ht=new T.Matrix4();
function hostUpd(){if(!hostK)return;const a=ancora(),H=ENVS[hostK].gp;a.updateMatrix();_hm.copy(a.matrix).invert();_ht.makeTranslation(0,-.2,0);H.matrixAutoUpdate=false;H.matrix.copy(_ht.multiply(_hm));H.matrixWorldNeedsUpdate=true}

/* ---------- luz por clima (07-paleta C) ---------- */
const LUZ={
 noite:{bg:'#141B3A',ceu:'noite',hemi:.55,sol:.75,solC:'#aab8ff',fog:'#141B3A',tint:'#B6B9D6',exp:1.0},
 alvorada:{bg:'#A6ADCE',ceu:'alvorada',hemi:.75,sol:1.7,solC:'#ffd9a0',fog:'#c9b8b0',tint:'#FFEED8',exp:1.05},
 dia:{bg:'#8FC6F5',ceu:'dia',hemi:.9,sol:2.0,solC:'#fff3e0',fog:'#cfe3f5',tint:'#FFFFFF',exp:1.0},
 interior:{bg:'#0d0a08',ceu:'noite',hemi:.45,sol:0,solC:'#fff',fog:null,tint:'#FFF0DC',exp:1.05},
 interiorDia:{bg:'#0d0a08',ceu:'dia',hemi:.9,sol:1.4,solC:'#fff6e8',fog:null,tint:'#FFFFFF',exp:1.0}};
let luzK='noite';
function setEnv(k,lz){
 if(hostK){const H=ENVS[hostK].gp;H.matrixAutoUpdate=true;H.position.set(0,0,0);H.rotation.set(0,0,0);H.updateMatrix();ancora().visible=true;hostK=null}
 envKey=k;const E=ENVS[k];if(k==='taxi')hostK=HOST[E.fundo||'est'];
 Object.entries(ENVS).forEach(([n,v])=>v.gp.visible=(n===k||n===hostK));
 luzK=lz||luzK;const L=LUZ[luzK],V=hostK?ENVS[hostK]:E,Lh=hostK?LUZ[luzK==='interiorDia'?'dia':luzK==='interior'?'noite':luzK]:L;
 const cK=(V.ceu||V.janela)?L.ceu:null;ceu.visible=!!cK;if(cK)ceu.material.map=CEUS[cK],ceu.material.needsUpdate=true;
 lua.visible=luaD.visible=cK==='noite';if(lua.visible){const p=V.lua||v3(-40,60,-200);lua.position.copy(p);luaD.position.copy(p).add(v3(0,0,1));luaD.lookAt(0,0,0)}
 S.background=new T.Color(V.bg&&!V.ceu&&!V.janela?V.bg:Lh.bg);S.fog=V.fog?new T.Fog(new T.Color(Lh.fog||V.fog[0]),V.fog[1],V.fog[2]):null;if(V.sun)V.sun.visible=!/noite|interior$/.test(luzK);
 if(E.hemi)E.hemi.intensity=L.hemi*(hostK?.5:1);if(E.sol){E.sol.intensity=hostK?0:L.sol;E.sol.color.set(L.solC)}
 if(hostK){if(V.hemi)V.hemi.intensity=Lh.hemi;if(V.sol){V.sol.intensity=Lh.sol;V.sol.color.set(Lh.solC)}}
 R.toneMappingExposure=L.exp;
 CAST.forEach(c=>c.mesh.material.color.set(L.tint));EXTRAS.forEach(x=>x.material.color.set(L.tint));
 if(k==='gabinete'){const d=luzK==='interiorDia';E.pl.intensity=d?.6:2.6;E.feixeJan.material.color.set(d?'#FFE2B0':'#8fa2e0');E.feixeJan.material.opacity=d?.22:.05}
 if(k==='taxi'){E.bg.visible=E.gr.visible=!hostK;if(!hostK){E.bgM.map=fundoTaxi[E.fundo||'est'];E.bgM.needsUpdate=true}ancora().visible=false;hostUpd()}}
