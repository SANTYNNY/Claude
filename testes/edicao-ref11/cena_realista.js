/* ===== realismo de foto: texturas reais + chão molhado espelhado ===== */
espelho({esc:.5,niveis:[{y:1.5,z:[-18,-1.1]},{y:.01,z:[-1,3.4]},{y:1.5}]});
['terraD','trinchN'].forEach(k=>{const E=ENVS[k];const noite=k==='trinchN';
 trocar(E.gp,o=>{const g=o.geometry,P=g.parameters||{},m=o.material;
  if(g.type==='PlaneGeometry'&&P.width>=50&&Math.abs(o.position.y-1.5)<.05&&P.height>=15)return molhar(texReal('lama',P.width/5,P.height/5,{relevo:1.4}),{y:1.5,k:noite?.85:.75,lim:.6,esc:.07,umido:.2,escurece:.6});
  if(g.type==='PlaneGeometry'&&P.width>=50&&o.position.y<.1)return molhar(texReal('tabuas',P.width/2.2,P.height/2.2),{y:.01,k:noite?.7:.5,lim:.55,esc:.25,umido:.3});
  const hx=m.color?m.color.getHexString():'';
  if(['a89a8a','8a8090'].includes(hx))return texReal('barranco',(P.width||1)/3,Math.max(.5,(P.height||1)/3),{relevo:1.5});
  if(m.map&&hx==='ffffff'&&Math.abs(m.roughness-.7)<.01&&!m.transparent)return texReal('tabuas',Math.max(1,(P.width||1)/2),Math.max(.3,(P.height||1)/2));
  if(['e8e2d0','a8a090'].includes(hx))return texReal('estopa',2,1,{cor:noite?'#9a927f':'#d8ccb0',relevo:1.2});
  if(m.color&&m.color.getHexString()==='5a5650')return texReal('pedra',1,1,{relevo:1.5});
  if(m.color&&m.color.getHexString()==='3a2e26')return texReal('casca',1,2,{relevo:1.5});
  return null})});
{const mc=texReal('casca',2,3,{relevo:1.8,cor:'#ffffff'});mc.emissive=new T.Color('#2a2018');mc.emissiveMap=mc.map;ED.tronco.traverse(o=>{if(o.isMesh)o.material=mc});
 const mt=texReal('tabuas',1,1);ED.canhao.traverse(o=>{if(o.isMesh&&o.material.color&&o.material.color.getHexString()==='4a3626')o.material=mt});
 ED.lamp.traverse(o=>{if(o.isMesh&&o.geometry.type==='BoxGeometry')o.material=mt})}
/* as poças de metal do fundo-realista saem: a água agora é a máscara do chão molhado */
['terraD','trinchN'].forEach(k=>ENVS[k].gp.traverse(o=>{if(o.isMesh&&o.geometry.type==='CircleGeometry'&&o.material.metalness===1)o.visible=false}));
R.shadowMap.type=T.PCFSoftShadowMap;

['terraD','trinchN'].forEach(k=>{const E=ENVS[k];E.expo=(E.expo||1)*(k==='terraD'?1.45:1.3);if(E.hemi)E.hemi.intensity*=1.35});
/* noite de tempestade cinza-azulada (como a referência 11 · 12–22 s), não roxa */
{const t=cvs(1024,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);[[0,'#141a26'],[.25,'#242c3c'],[.42,'#3d4860'],[.5,'#5e6a84'],[.53,'#4a5468'],[1,'#20242e']].forEach(([a,c])=>gr.addColorStop(a,c));g.fillStyle=gr;g.fillRect(0,0,w,h);
  let s=5;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let i=0;i<160;i++){const x=r()*w,y=h*(.08+r()*.42),R=20+r()*70,gg=g.createRadialGradient(x,y,0,x,y,R);const c=r()<.5?'90,100,124':'40,46,60';gg.addColorStop(0,`rgba(${c},.55)`);gg.addColorStop(1,`rgba(${c},0)`);g.fillStyle=gg;g.fillRect(x-R,y-R,2*R,2*R)}
  const m=g.createRadialGradient(w*.62,h*.2,0,w*.62,h*.2,60);m.addColorStop(0,'rgba(240,244,255,1)');m.addColorStop(.15,'rgba(220,230,255,.9)');m.addColorStop(1,'rgba(160,180,220,0)');g.fillStyle=m;g.fillRect(0,0,w,h)});
 t.encoding=T.sRGBEncoding;CEUS.noite=t;LUZ.noite.fog='#2e3646';
 Object.assign(RLC_LUZ.noite,{frio:[.0,.01,.04],quente:[.06,.03,-.02],sat:1.1,vib:.25});
 const E=ENVS.trinchN;E.fog=['#2e3646',10,55];if(E.hemi){E.hemi.color.set('#8090b0');E.hemi.groundColor.set('#2a2a30')}if(E.sol)E.sol.color.set('#b8c8f0')}
luzCinema({envs:['terraD','trinchN'],ao:.65,aoR:.6,piso:.32,desfoque:.6,contraste:1.2,sombra:{tam:12,res:4096,raio:3},nevoa:{y:1.5,z:-14,op:.28},poeira:true});
