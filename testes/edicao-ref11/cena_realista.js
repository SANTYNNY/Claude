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
