/* ================= FUNDO REALISTA (referências 11–13, 07-paleta seção G) =================
   Deixa o cenário 3D mais perto dos originais sem mexer nos personagens, que continuam 2D chapados:
   - céu pintado de nuvens grandes, de borda definida, cobrindo o céu (refaz TXM.diaCeu se existir ceuPintado);
   - sol baixo e quente: sombras longas, lado escuro azulado, menos luz ambiente;
   - mais cor e contraste quente/frio na gradação do fundo (realce.js), com bloom contido;
   - chão com relevo (lama, neve, areia) em vez de placa lisa;
   - pinheiros recortados (copa irregular, facetada) no lugar dos cones lisos;
   - montanhas/ilhas em camadas na névoa;
   - poças que refletem o céu.
   Uso: este arquivo entra depois de realce.js (o novo_projeto.py já monta assim). No FIM do arquivo da cena chame, por exemplo:
     fundoRealista({ceu:true, sol:true, grade:true,
       relevo:{trilhaD:{amp:.35,trilhaZ:0}, terraD:{amp:.12}},
       pinheiros:{envs:['trilhaD','cidadeA'], cor:'1e4a34'},
       montanhas:{trilhaD:-75, cidadeA:-45},
       pocas:{terraD:[[-1.2,-7.2,1.1],[2.2,-10.5,1.4]]}});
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
 Object.entries(o.relevo||{}).forEach(([k,c])=>{const E=ENVS[k];if(!E)return;const amp=c.amp||.2;
  E.gp.children.slice().forEach(m=>{if(!m.isMesh||!m.geometry||m.geometry.type!=='PlaneGeometry')return;const P=m.geometry.parameters;if(P.width<50||P.height<15)return;
   const g=new T.PlaneGeometry(P.width,P.height,Math.min(260,P.width*2),Math.min(260,P.height*2)),a=g.attributes.position;
   for(let i=0;i<a.count;i++){const x=a.getX(i),y=a.getY(i),wx=x+m.position.x,wz=-y+m.position.z;let h=ruido(wx,wz)*amp+ruido(wx*3.1,wz*2.7)*amp*.18;
    if(c.trilhaZ!=null)h*=Math.min(1,Math.max(0,(Math.abs(wz-c.trilhaZ)-1)/2.2));a.setZ(i,Math.max(-.02,h+amp*.4))}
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
}
