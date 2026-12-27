/* ================= FUNDO REALISTA (referências 11–13, 07-paleta seção G) =================
   Deixa o cenário 3D mais perto dos originais sem mexer nos personagens, que continuam 2D chapados:
   - céu pintado de nuvens grandes, de borda definida, cobrindo o céu (refaz TXM.diaCeu se existir ceuPintado);
   - sol baixo e quente: sombras longas, lado escuro azulado, menos luz ambiente;
   - mais cor e contraste quente/frio na gradação do fundo (realce.js), com bloom contido;
   - chão com relevo (lama, neve, areia) em vez de placa lisa;
   - pinheiros recortados (copa irregular, facetada) no lugar dos cones lisos;
   - montanhas/ilhas em camadas na névoa;
   - poças que refletem o céu;
   - chão com material de verdade: textura pintada com ondas de vento, trilha batida com sulcos e pegadas, pedras e galhos (opção chao).
   Uso: este arquivo entra depois de realce.js (o novo_projeto.py já monta assim). No FIM do arquivo da cena chame, por exemplo:
     fundoRealista({ceu:true, sol:true, grade:true,
       relevo:{trilhaD:{amp:.35,trilhaZ:0}, terraD:{amp:.12}},
       pinheiros:{envs:['trilhaD','cidadeA'], cor:'1e4a34'},
       montanhas:{trilhaD:-75, cidadeA:-45},
       pocas:{terraD:[[-1.2,-7.2,1.1],[2.2,-10.5,1.4]]},
       chao:{trilhaD:{tipo:'neve',trilhaZ:0,largura:1}, terraD:{tipo:'lama'}});
   Tudo é opcional. Confira antes e depois com uma folha de quadros (diag.js) antes de renderizar. */
function fundoRealista(o){o=o||{};
 const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
 const ruido=(x,y)=>Math.sin(x*.21+Math.sin(y*.13)*2)*.5+Math.sin(y*.37+x*.07)*.3+Math.sin((x+y)*.9)*.08+Math.sin(x*1.7-y*1.3)*.04;
 /* 1) céu: nuvens grandes de borda definida, topo branco-quente, base cinza-azulada (11 · 0–6 s) */
 if(o.ceu&&typeof ceuPintado==='function'&&typeof TXM!=='undefined'&&TXM.diaCeu){
  const n=ceuPintado(2048,1024,[[0,'#0E7EE7'],[.45,'#8FC6F5'],[.5,'#cfe3f5'],[.52,'#9aa6b4'],[1,'#6a7480']],Object.assign({seed:3,v0:0,v1:.5,esc:.5,cob:.5,borda:.1,op:1,luz:'#FFF6EA',sombra:'#6874AE'},o.ceu===true?{}:o.ceu));
  TXM.diaCeu.image=n.image;TXM.diaCeu.needsUpdate=true}
 /* 2) sol baixo e quente; menos ambiente; exposição e névoa ajustadas (11 · 50–60 s; 13 · 40–48 s) */
 if(o.sol)Object.values(ENVS).forEach(E=>{if(!E||!E.sol||(E.ceu&&E.ceu!=='dia'))return;const L=E.sol,tg=L.target.position,dist=L.position.distanceTo(tg),d=L.position.clone().sub(tg);
  d.y=Math.abs(d.y)*.38+1;d.setLength(dist);L.position.copy(tg).add(d);L.color.set('#ffe0b4');L.intensity*=1.3;
  if(E.hemi){E.hemi.intensity*=.62;E.hemi.groundColor&&E.hemi.groundColor.set('#6a7cb8')}
  if(E.expo)E.expo*=.74;if(E.fog&&E.fog[0])E.fog=[E.fog[0],E.fog[1]*1.6,E.fog[2]*1.5]});
 /* 3) gradação do fundo: mais cor, mais contraste quente/frio, bloom contido (medidas da seção G) */
 if(o.grade&&typeof RLC_LUZ!=='undefined'){
  Object.assign(RLC_LUZ.dia,{sat:1.40,vib:.48,cont:1.16,bloom:.22,lim:.93,sol:1.0,frio:[-.02,.015,.075],quente:[.075,.035,-.045]});
  Object.assign(RLC_LUZ.alvorada,{sat:1.42,vib:.50,cont:1.12,bloom:.55})}
 /* 4) chão com relevo: troca planos grandes por malha ondulada (trilhaZ deixa a trilha lisa) */
 const alt={};const hAt=(k,x,z)=>{const c=alt[k];if(!c)return 0;let h=ruido(x,z)*c.amp+ruido(x*3.1,z*2.7)*c.amp*.18+c.amp*.4;if(c.trilhaZ!=null)h*=Math.min(1,Math.max(0,(Math.abs(z-c.trilhaZ)-(c.largura||1))/2.2));return Math.max(-.02,h)};
 Object.entries(o.relevo||{}).forEach(([k,c])=>{const E=ENVS[k];if(!E)return;const amp=c.amp||.2;alt[k]=Object.assign({amp},c);
  E.gp.children.slice().forEach(m=>{if(!m.isMesh||!m.geometry||m.geometry.type!=='PlaneGeometry')return;const P=m.geometry.parameters;if(P.width<50||P.height<15)return;
   const g=new T.PlaneGeometry(P.width,P.height,Math.min(260,P.width*2),Math.min(260,P.height*2)),a=g.attributes.position;
   for(let i=0;i<a.count;i++){const x=a.getX(i),y=a.getY(i),wx=x+m.position.x,wz=-y+m.position.z;let h=ruido(wx,wz)*amp+ruido(wx*3.1,wz*2.7)*amp*.18;
    h+=amp*.4;if(c.trilhaZ!=null)h*=Math.min(1,Math.max(0,(Math.abs(wz-c.trilhaZ)-(c.largura||1))/2.2));a.setZ(i,Math.max(-.02,h))}
   g.computeVertexNormals();m.geometry.dispose();m.geometry=g;m.material.roughness=Math.min(m.material.roughness??1,.5);m.receiveShadow=true})});
 /* 5) pinheiros recortados: copa irregular e facetada no lugar do cone liso */
 if(o.pinheiros){const cor=(o.pinheiros.cor||'1e4a34').replace('#','');(o.pinheiros.envs||[]).forEach(k=>{const E=ENVS[k];if(!E)return;
  E.gp.traverse(m=>{if(!(m.isMesh&&m.geometry&&m.geometry.type==='ConeGeometry'&&m.material.color&&m.material.color.getHexString()===cor))return;
   const P=m.geometry.parameters,g=new T.ConeGeometry(P.radius,P.height,14,4,true),a=g.attributes.position;
   for(let i=0;i<a.count;i++){const y=a.getY(i),x=a.getX(i),z=a.getZ(i);if(Math.hypot(x,z)>1e-3){const k2=1+.22*Math.sin(Math.atan2(z,x)*7+y*9)+(rnd(i)-.5)*.25;a.setX(i,x*k2);a.setZ(i,z*k2);if(y<-P.height*.45)a.setY(i,y-.06*rnd(i+5))}}
   g.computeVertexNormals();m.geometry=g;m.material=new T.MeshStandardMaterial({color:'#'+cor,roughness:.9,flatShading:true,side:T.DoubleSide})})})}
 /* 6) montanhas em camadas na névoa, com pico de neve (ou ilhas: passe {z, neve:false, cor}) */
 Object.entries(o.montanhas||{}).forEach(([k,c])=>{const E=ENVS[k];if(!E)return;const z0=typeof c==='number'?c:c.z,neve=c.neve!==false,cm=c.cor||'#8a9cbc';
  for(let i=0;i<9;i++){const h=12+rnd(i)*16,g=new T.ConeGeometry(h*1.1,h,9,3),a=g.attributes.position;
   for(let j=0;j<a.count;j++){a.setX(j,a.getX(j)*(1+(rnd(j+i*50)-.5)*.3));a.setZ(j,a.getZ(j)*(1+(rnd(j+i*90)-.5)*.3))}g.computeVertexNormals();
   const m=new T.Mesh(g,new T.MeshStandardMaterial({color:cm,roughness:.9,flatShading:true}));m.position.set(-70+i*18+rnd(i+3)*8,h/2-1,z0-rnd(i+7)*20);E.gp.add(m);
   if(neve){const p=new T.Mesh(new T.ConeGeometry(h*.42,h*.36,9),new T.MeshStandardMaterial({color:'#f4f8ff',roughness:.7,flatShading:true}));p.position.set(m.position.x,h-h*.18-1,m.position.z);E.gp.add(p)}}});
 /* 7) poças que refletem o céu (borda suave) */
 const ps=Object.entries(o.pocas||{});if(ps.length){
  const am=cvs(128,128,(g,w,h)=>{const gr=g.createRadialGradient(64,64,10,64,64,64);gr.addColorStop(0,'#fff');gr.addColorStop(.7,'#ddd');gr.addColorStop(1,'#000');g.fillStyle=gr;g.fillRect(0,0,w,h)});
  const pm=new T.MeshStandardMaterial({color:'#a8b8d4',roughness:.04,metalness:1,alphaMap:am,transparent:true});
  ps.forEach(([k,L])=>{const E=ENVS[k];if(!E)return;L.forEach(([x,z,r,y])=>{const m=new T.Mesh(new T.CircleGeometry(r,40),pm);m.rotation.x=-Math.PI/2;m.scale.y=.6;m.position.set(x,y??.012,z);E.gp.add(m)})})}
 /* 8) chão com material de verdade (11 · 0–10 s): textura pintada (ondas de vento, manchas, brilho), relevo fino,
       trilha batida com sulcos e pegadas, pedras e galhos saindo do chão, manchas grandes que quebram a repetição.
       chao:{env:{tipo:'neve'|'lama', trilhaZ, largura, pedras, galhos, y (altura do chão), x:[x1,x2], z:[zPerto,zLonge]}} */
 const PAL={neve:{base:'#e2e9f5',claro:'#ffffff',sombra:'#a9badc',mancha:'#9aaccc',trilha:'#cdd5e2',sulco:'#7f92b8',sujo:'#8c7f72',pedra:'#4c515c',rug:.75},
            lama:{base:'#6e5442',claro:'#8f735c',sombra:'#3f3027',mancha:'#2c241e',trilha:'#4d3c30',sulco:'#241c16',sujo:'#2a2119',pedra:'#5a5650',rug:.62}};
 Object.entries(o.chao||{}).forEach(([k,c])=>{const E=ENVS[k];if(!E)return;const P=Object.assign({},PAL[c.tipo||'neve'],c.cores||{}),Y0=c.y||0,XR=c.x||[-20,20],ZR=c.z||[5,-30],rx=()=>XR[0]+r()*(XR[1]-XR[0]),rz=()=>ZR[0]+r()*(ZR[1]-ZR[0]);let sd=(c.seed||7)*101;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
  const tex=(w,h,f,rx,ry)=>{const t=cvs(w,h,f);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;return t};
  /* textura principal: base + manchas suaves + ondas de vento (par luz/sombra) + pontinhos de brilho */
  const pinta=(g,w,h,bump)=>{g.fillStyle=bump?'#808080':P.base;g.fillRect(0,0,w,h);
   for(let i=0;i<90;i++){const x=r()*w,y=r()*h,R=20+r()*90,gr=g.createRadialGradient(x,y,0,x,y,R);const cc=bump?(r()<.5?'#606060':'#a0a0a0'):(r()<.6?P.sombra:P.claro);gr.addColorStop(0,cc+(bump?'90':'55'));gr.addColorStop(1,cc+'00');g.fillStyle=gr;g.fillRect(x-R,y-R,2*R,2*R)}
   for(let i=0;i<220;i++){let x=r()*w,y=r()*h;const L=40+r()*120,a=(r()-.5)*.5,cv=(r()-.5)*.02;g.lineWidth=1+r()*2.5;
    for(const [dy,cc] of [[0,bump?'#4a4a4a':P.sombra],[-2,bump?'#c8c8c8':P.claro]]){g.strokeStyle=cc;g.globalAlpha=bump?.8:.6;g.beginPath();let xx=x,yy=y+dy,aa=a;g.moveTo(xx,yy);for(let s2=0;s2<L;s2+=6){aa+=cv;xx+=Math.cos(aa)*6;yy+=Math.sin(aa)*6;g.lineTo(xx,yy)}g.stroke()}}
   g.globalAlpha=1;if(!bump)for(let i=0;i<1800;i++){g.fillStyle=r()<.75?'rgba(255,255,255,.9)':'rgba(120,140,190,.35)';g.fillRect(r()*w,r()*h,1+r()*1.5,1+r()*1.5)}};
  const map=tex(1024,1024,(g,w,h)=>pinta(g,w,h,false),14,14),bm=tex(1024,1024,(g,w,h)=>pinta(g,w,h,true),14,14);
  map.encoding=T.sRGBEncoding;
  E.gp.children.forEach(m=>{if(!m.isMesh||!m.geometry||m.geometry.type!=='PlaneGeometry'||m.geometry.parameters.width<50||m.geometry.parameters.height<15)return;
   m.material=new T.MeshStandardMaterial({map,bumpMap:bm,bumpScale:.06,roughness:P.rug,color:c.cor||'#ffffff',envMapIntensity:(c.tipo==='lama'?.35:1)});m.receiveShadow=true});
  /* manchas grandes (quebra a repetição, dá "sujeira" de chão pisado) */
  const manch=cvs(256,256,(g,w,h)=>{const gr=g.createRadialGradient(128,128,0,128,128,128);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
  for(let i=0;i<(c.manchas===false?0:26);i++){const x=rx()*1.5,z=rz();if(c.trilhaZ!=null&&Math.abs(z-c.trilhaZ)<2.5)continue;const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshStandardMaterial({color:r()<.5?P.mancha:P.sujo,map:manch,transparent:true,opacity:.35,depthWrite:false,roughness:1}));
   m.rotation.x=-Math.PI/2;m.rotation.z=r()*6;m.scale.set(2+r()*6,1+r()*3,1);m.position.set(x,Y0+hAt(k,x,z)+.03,z);m.renderOrder=1;E.gp.add(m)}
  /* trilha batida: sulcos dos patins, pegadas, sujeira; bordas suaves */
  if(c.trilhaZ!=null){const L=c.largura||1;
   const tm=tex(1024,256,(g,w,h)=>{g.fillStyle=P.trilha;g.fillRect(0,0,w,h);
     for(let i=0;i<60;i++){g.fillStyle=(r()<.5?P.sujo:P.sombra)+'30';g.beginPath();g.ellipse(r()*w,h*.2+r()*h*.6,10+r()*40,3+r()*8,0,0,7);g.fill()}
     for(const y0 of [.36,.64]){g.strokeStyle=P.sulco;g.globalAlpha=.85;g.lineWidth=7;g.beginPath();g.moveTo(0,h*y0);for(let x=0;x<=w;x+=16)g.lineTo(x,h*y0+Math.sin(x*.01)*2);g.stroke();
      g.strokeStyle=P.claro;g.globalAlpha=.7;g.lineWidth=2;g.beginPath();g.moveTo(0,h*y0-5);for(let x=0;x<=w;x+=16)g.lineTo(x,h*y0-5+Math.sin(x*.01)*2);g.stroke()}
     g.globalAlpha=.55;for(let i=0;i<150;i++){const x=r()*w,y=h*(.42+r()*.16);g.fillStyle=P.sulco;g.beginPath();g.ellipse(x,y,4,3,0,0,7);g.fill();for(let d=0;d<3;d++){g.beginPath();g.arc(x-4+d*4,y-5,1.6,0,7);g.fill()}}
     g.globalAlpha=1;const im=g.getImageData(0,0,w,h),D=im.data;for(let y=0;y<h;y++){const e=Math.min(1,Math.min(y,h-y)/(h*.18));for(let x=0;x<w;x++)D[(y*w+x)*4+3]=255*e}g.putImageData(im,0,0)},8,1);
   tm.encoding=T.sRGBEncoding;
   E.gp.children.forEach(m=>{if(m.isMesh&&m.geometry&&m.geometry.type==='PlaneGeometry'&&m.geometry.parameters.width>=50&&m.geometry.parameters.height<4)m.visible=false});
   const tr=new T.Mesh(new T.PlaneGeometry(140,L*2.6),new T.MeshStandardMaterial({map:tm,transparent:true,depthWrite:false,roughness:.85}));tr.rotation.x=-Math.PI/2;tr.position.set(0,Y0+.012,c.trilhaZ);tr.receiveShadow=true;tr.renderOrder=2;E.gp.add(tr)}
  /* pedras meio enterradas (com neve em cima, se for neve) e galhos/capim secos */
  const pm=new T.MeshStandardMaterial({color:P.pedra,roughness:.85,flatShading:true}),nm=new T.MeshStandardMaterial({color:'#f6f9ff',roughness:.7,flatShading:true}),gm=new T.MeshStandardMaterial({color:'#4a3a2c',roughness:1});
  for(let i=0;i<(c.pedras??70);i++){const x=rx(),z=rz();if(c.trilhaZ!=null&&Math.abs(z-c.trilhaZ)<(c.largura||1)+.6)continue;const s3=.1+Math.pow(r(),2)*.75,y=Y0+hAt(k,x,z);
   const g=new T.DodecahedronGeometry(1,0),a2=g.attributes.position;for(let j=0;j<a2.count;j++){a2.setX(j,a2.getX(j)*(.8+r()*.4));a2.setY(j,a2.getY(j)*(.8+r()*.4))}g.computeVertexNormals();
   const m=new T.Mesh(g,pm);m.scale.set(s3*(1+r()*.6),s3*.55,s3);m.rotation.y=r()*6;m.position.set(x,y-s3*.15,z);m.castShadow=m.receiveShadow=true;E.gp.add(m);
   if((c.tipo||'neve')==='neve'&&r()<.75){const n=new T.Mesh(new T.SphereGeometry(1,7,4,0,6.3,0,1.3),nm);n.scale.set(s3*1.05,s3*.25,s3*.95);n.position.set(x,y+s3*.3,z);n.castShadow=true;E.gp.add(n)}}
  for(let i=0;i<(c.galhos??70);i++){const x=rx(),z=rz();if(c.trilhaZ!=null&&Math.abs(z-c.trilhaZ)<(c.largura||1)+.4)continue;const y=Y0+hAt(k,x,z),tf=new T.Group();
   for(let j=0;j<3+r()*4;j++){const hh=.12+r()*.3,m=new T.Mesh(new T.CylinderGeometry(.004,.01,hh,3),gm);m.position.y=hh/2;m.rotation.set((r()-.5)*.9,0,(r()-.5)*.9);tf.add(m)}
   tf.position.set(x,y,z);E.gp.add(tf)}
 });

}
