/* Paris ao entardecer (v3, cena 8). Avenida ao longo de x, prédios haussmannianos nos dois lados (z=±16), árvores, postes,
   Torre Eiffel ao fundo em (40,0,-150). Carro preto com interior (assentos, painel, janelas abertas) na posição job.carro (x),
   faixa z=2. Dentro do carro: banco de trás em x=carro-0.6, olhos do passageiro em y≈1.15; janela esquerda olha para -z (a torre). */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, sol, rr, semente, texRuido, texLadrilho, texCouro, texMadeira, fundo, aoQuadro, pronto } from './base.js';
semente(75); fundo('#f2b67a');
const ceu = cv(1024, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#3a4f8a'); g.addColorStop(0.45, '#c98a8a'); g.addColorStop(0.75, '#f4b06a'); g.addColorStop(1, '#ffd59a'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 14; i++) { const x = rr() * w, y = 60 + rr() * h * 0.4; c.fillStyle = 'rgba(255,190,150,0.55)'; for (let k = 0; k < 6; k++) { c.beginPath(); c.ellipse(x + k * 18, y + (rr() - 0.5) * 6, 30 + rr() * 20, 6 + rr() * 4, 0, 0, 7); c.fill(); } } });
S.add(new THREE.Mesh(new THREE.SphereGeometry(600, 32, 16), new THREE.MeshBasicMaterial({ map: ceu, side: THREE.BackSide, fog: false })));
S.fog = new THREE.Fog(0xf0b888, 120, 520);
// avenida, calçadas de pedra, faixas
m(new THREE.PlaneGeometry(1200, 22).rotateX(-Math.PI / 2), mat(0xffffff, { map: texRuido('#3a3a40', 'rgba(220,220,220,A)', 9000, 2, 0.12, [100, 2]), roughness: 0.85 }), 'rua', 0, 0, 0, 0, false);
for (const z of [-13.5, 13.5]) m(new THREE.BoxGeometry(1200, 0.15, 5), mat(0xffffff, { map: texLadrilho('#b6a68e', 'rgba(70,60,50,0.55)', 10, [240, 1]), roughness: 0.8 }), 'rua', 0, 0.075, z, 0, false);
for (let x = -600; x < 600; x += 8) m(new THREE.BoxGeometry(4, 0.01, 0.2), luzMat(0xe8e0c8), 'rua', x, 0.01, 0, 0, false);
// prédios haussmannianos: pedra creme, varandas de ferro, telhado de zinco azul-cinza com mansardas
const fach = cv(512, 512, (c, w, h) => { c.fillStyle = '#e8d6b4'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 4000; i++) { c.fillStyle = `rgba(120,90,60,${rr() * 0.08})`; c.fillRect(rr() * w, rr() * h, 3, 3); }
  c.strokeStyle = 'rgba(150,120,90,0.35)'; c.lineWidth = 2; for (let y = 0; y < h; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
  for (let f = 0; f < 5; f++) for (let k = 0; k < 4; k++) { const x = 30 + k * 125, y = 40 + f * 96; const luz = rr() < 0.35;
    c.fillStyle = luz ? '#ffcf7a' : '#3a4250'; c.fillRect(x, y, 56, 70); c.strokeStyle = '#efe4cc'; c.lineWidth = 6; c.strokeRect(x - 4, y - 4, 64, 78);
    if (f === 1 || f === 3) { c.strokeStyle = '#1c1c20'; c.lineWidth = 3; c.strokeRect(x - 12, y + 52, 80, 22); for (let b = 0; b < 8; b++) { c.beginPath(); c.moveTo(x - 12 + b * 10, y + 52); c.lineTo(x - 12 + b * 10, y + 74); c.stroke(); } } }
  c.fillStyle = '#5a4a3a'; c.fillRect(0, h - 40, w, 40); }, [1, 1]);
const fMat = mat(0xffffff, { map: fach, roughness: 0.85 });
const zinco = mat(0x6a7486, { roughness: 0.5, metalness: 0.3 });
for (const lado of [-1, 1]) for (let x = -300; x < 300; x += 22) { if (lado < 0 && x > -90 && x < 170) continue; const w = 21, h = 18 + rr() * 3, z = lado * (16 + 7);
  m(new THREE.BoxGeometry(w, h, 14), [mat(0xd8c4a0), mat(0xd8c4a0), mat(0xd8c4a0), mat(0xd8c4a0), fMat, fMat][0] && fMat, 'predios', x, h / 2, z, 0.03);
  const tel = m(new THREE.BoxGeometry(w, 4, 10), zinco, 'predios', x, h + 2, z, 0.02); tel.geometry = new THREE.CylinderGeometry(4.2, 7, 4, 4, 1).rotateY(Math.PI / 4).scale(w / 10, 1, 1.4); 
  for (let k = 0; k < 3; k++) m(new THREE.BoxGeometry(1.4, 1.6, 1.2), mat(0xe8d6b4), 'predios', x - 6 + k * 6, h + 1.4, z - lado * 7.2, 0.008);
  for (let k = 0; k < 3; k++) m(new THREE.CylinderGeometry(0.4, 0.4, 2.4, 8), mat(0xb06a4a), 'predios', x - 7 + k * 7, h + 4.2, z + lado * 1, 0.006); }
// árvores alinhadas e postes de ferro
for (const lado of [-1, 1]) for (let x = -300; x < 300; x += 11) { if (lado < 0 && x > -90 && x < 170 && Math.round(x / 11) % 3) continue;
  m(new THREE.CylinderGeometry(0.15, 0.2, 3.2, 8), mat(0x5a4632), 'arvores', x, 1.6, lado * 12.6, 0.006);
  for (let k = 0; k < 3; k++) m(new THREE.IcosahedronGeometry(1.6 + rr() * 0.5, 1), mat([0x6a8a3a, 0x7a9a40, 0x5e7e34][k], { flatShading: true }), 'arvores', x + (rr() - 0.5) * 1.6, 4 + rr(), lado * 12.6 + (rr() - 0.5) * 1.2, 0.01);
  if (Math.round(x / 11) % 2) { m(new THREE.CylinderGeometry(0.07, 0.11, 4.4, 8), mat(0x1e2a24, { metalness: 0.5 }), 'arvores', x + 5.5, 2.2, lado * 11.8, 0.004);
    m(new THREE.SphereGeometry(0.28, 12, 8), luzMat(0xffe3a8), 'arvores', x + 5.5, 4.6, lado * 11.8, 0, false); } }
// cais do Sena no lado esquerdo: parapeito de pedra, rio, margem oposta baixa com árvores
m(new THREE.BoxGeometry(260, 1.0, 0.6), mat(0xffffff, { map: texLadrilho('#cdbb9a', 'rgba(90,75,55,0.6)', 6, [60, 1]), roughness: 0.85 }), 'cais', 40, 0.5, -15.8, 0.012);
const rio = cv(512, 512, (c, w, h) => { c.fillStyle = '#5a7a96'; c.fillRect(0, 0, w, h); for (let i = 0; i < 300; i++) { c.strokeStyle = rr() < 0.5 ? 'rgba(255,200,140,0.35)' : 'rgba(30,50,70,0.3)'; c.lineWidth = 2; const x = rr() * w, y = rr() * h; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 20 + rr() * 30, y); c.stroke(); } }, [20, 6]);
m(new THREE.PlaneGeometry(260, 70).rotateX(-Math.PI / 2), mat(0xffffff, { map: rio, roughness: 0.15, metalness: 0.2 }), 'cais', 40, -1.5, -52, 0, false);
m(new THREE.BoxGeometry(260, 2, 50), mat(0x7a8a5a, { roughness: 1 }), 'cais', 40, -0.6, -112, 0, false);
for (let i = 0; i < 40; i++) m(new THREE.IcosahedronGeometry(2.4 + rr(), 1), mat([0x5e7e34, 0x6a8a3a][i % 2], { flatShading: true }), 'cais', -80 + i * 6.5, 2.5, -90 - rr() * 6, 0.01);
for (let i = 0; i < 10; i++) { const h = 12 + rr() * 6; m(new THREE.BoxGeometry(18, h, 10), fMat, 'cais', -100 + i * 30 + (i > 3 && i < 6 ? 200 : 0), h / 2, -175, 0.02); }
// Torre Eiffel (treliça de ferro cor bronze, ~120 m)
const trel = cv(128, 256, (c, w, h) => { c.strokeStyle = '#4a3a2c'; c.lineWidth = 6; c.strokeRect(3, 3, w - 6, h - 6);
  for (let y = 0; y < h; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y + 32); c.moveTo(w, y); c.lineTo(0, y + 32); c.stroke(); } });
const tMat = new THREE.MeshStandardMaterial({ map: trel, color: 0xc08a5a, transparent: true, alphaTest: 0.4, side: THREE.DoubleSide, roughness: 0.6, metalness: 0.3 });
const torre = new THREE.Group(); torre.position.set(40, 0, -150); grupo('torre').add(torre);
function trecho(y0, y1, l0, l1) { const g = new THREE.CylinderGeometry(l1 * 0.7071, l0 * 0.7071, y1 - y0, 4, 1, true).rotateY(Math.PI / 4); const t = trel.clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, Math.max(1, Math.round((y1 - y0) / 5))); t.needsUpdate = true; const mt = tMat.clone(); mt.map = t; const k = new THREE.Mesh(g, mt); k.position.y = (y0 + y1) / 2; torre.add(k); }
const perfil = [[0, 40], [12, 30], [22, 22], [34, 17], [50, 12], [70, 8], [90, 5.5], [108, 3.4], [118, 2]];
for (let i = 0; i < perfil.length - 1; i++) trecho(perfil[i][0], perfil[i + 1][0], perfil[i][1], perfil[i + 1][1]);
for (const [y, l] of [[22, 24], [58, 11], [108, 4]]) { const p = new THREE.Mesh(new THREE.BoxGeometry(l, 1.6, l), mat(0x8a5e3c)); p.position.y = y; torre.add(p); }
const ant = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.6, 10, 6), mat(0x8a5e3c)); ant.position.y = 123; torre.add(ant);
const arcoG = new THREE.TorusGeometry(13, 1, 6, 24, Math.PI); for (const r of [0, Math.PI / 2]) { const a = new THREE.Mesh(arcoG, tMat); a.position.y = 3; a.rotation.y = r; a.scale.set(1, 0.9, 1); torre.add(a); }
const brilho = new THREE.PointLight(0xffc070, 50, 80, 2); brilho.position.set(0, 60, 10); torre.add(brilho);
// carro preto com interior aberto (janelas sem vidro para a câmera ver dentro e fora)
const carro = new THREE.Group(); grupo('carro').add(carro);
const lata = mat(0x0c0d10, { metalness: 0.8, roughness: 0.25, envMapIntensity: 1.5 }), couro = mat(0xffffff, { map: texCouro('#a8836a', 'rgba(80,50,34,0.28)', 'rgba(240,226,200,0.55)', 4, [1, 1]), roughness: 0.65 }), nogueira = mat(0xffffff, { map: texMadeira([110, 66, 40], [4, 1], 3, false), roughness: 0.4 }), painel = mat(0x1e1e22, { roughness: 0.6 });
function p(geo, mt, x, y, z) { const k = new THREE.Mesh(geo, mt); k.position.set(x, y, z); k.castShadow = k.receiveShadow = true; carro.add(k); return k; }
p(rbox(1.35, 0.7, 2, 0.22), lata, 1.85, 0.7, 0); p(rbox(0.8, 0.75, 2, 0.22), lata, -2.12, 0.72, 0);   // capô e porta-malas
p(new THREE.BoxGeometry(3.0, 0.05, 1.95), lata, -0.28, 1.53, 0);                                          // teto
const forro = mat(0xece6dc, { map: texRuido('#ece6dc', 'rgba(90,70,50,A)', 6000, 2, 0.08), roughness: 0.95 });
p(new THREE.BoxGeometry(2.9, 0.02, 1.85), forro, -0.28, 1.5, 0);                                         // forro do teto
for (const x of [-1.74, -0.35, 1.15]) for (const z of [-0.94, 0.94]) p(new THREE.BoxGeometry(x === -0.35 ? 0.08 : 0.14, 0.52, 0.05), lata, x, 1.26, z);   // colunas A, B, C
for (const z of [-0.95, 0.95]) { p(new THREE.BoxGeometry(2.95, 0.66, 0.05), lata, -0.28, 0.68, z);                          // portas (lado de fora)
  p(new THREE.BoxGeometry(2.9, 0.5, 0.03), mat(0x2a2522, { roughness: 0.7 }), -0.28, 0.72, z * 0.97);                       // painel interno
  p(new THREE.BoxGeometry(2.9, 0.09, 0.035), nogueira, -0.28, 0.93, z * 0.965);                                              // friso de madeira
  p(rbox(2.6, 0.06, 0.1, 0.02), couro, -0.35, 0.82, z * 0.92);                                                              // apoio de braço
  p(new THREE.BoxGeometry(2.9, 0.04, 0.08), mat(0xb8a68a, { metalness: 0.6, roughness: 0.3 }), -0.28, 1.0, z * 0.96); }     // friso da janela
p(new THREE.BoxGeometry(0.05, 0.55, 1.85), new THREE.MeshStandardMaterial({ color: 0x8aa0b8, transparent: true, opacity: 0.18, roughness: 0.05 }), 1.2, 1.25, 0).rotation.z = 0.45;
const vidroLat = new THREE.MeshStandardMaterial({ color: 0x9ab0c8, transparent: true, opacity: 0.2, roughness: 0.03, metalness: 0.6, envMapIntensity: 1.5, depthWrite: false });
for (const z of [-0.955, 0.955]) { const v = new THREE.Mesh(new THREE.PlaneGeometry(2.88, 0.5), vidroLat); v.position.set(-0.29, 1.26, z); carro.add(v); }
{ const v = new THREE.Mesh(new THREE.PlaneGeometry(1.85, 0.5), vidroLat); v.rotation.y = Math.PI / 2; v.rotation.x = 0; v.position.set(-1.8, 1.24, 0); carro.add(v); }
p(new THREE.BoxGeometry(4.5, 0.05, 1.85), mat(0x1a1716), 0, 0.42, 0);                                     // assoalho
p(rbox(0.62, 0.17, 1.75, 0.06), couro, -0.98, 0.54, 0); p(rbox(0.17, 0.62, 1.75, 0.06), couro, -1.36, 0.92, 0).rotation.z = -0.12;   // banco de trás
for (const z of [-0.5, 0, 0.5]) p(new THREE.BoxGeometry(0.02, 0.5, 0.01), mat(0x9a866a), -1.27, 0.95, z + 0.25);                          // costuras
for (const z of [-0.45, 0.45]) { p(rbox(0.55, 0.16, 0.62, 0.05), couro, 0.48, 0.55, z); p(rbox(0.15, 0.6, 0.58, 0.05), couro, 0.18, 0.9, z).rotation.z = -0.1; p(rbox(0.12, 0.2, 0.34, 0.04), couro, 0.13, 1.3, z); }
p(rbox(0.45, 0.28, 1.85, 0.06), painel, 1.0, 0.92, 0); p(new THREE.BoxGeometry(0.03, 0.08, 1.8), nogueira, 0.77, 0.9, 0); p(new THREE.BoxGeometry(0.02, 0.08, 0.5), luzMat(0x6fb8ff), 0.78, 1.0, 0);
p(new THREE.TorusGeometry(0.18, 0.025, 8, 20).rotateY(Math.PI / 2).rotateZ(-0.4), painel, 0.74, 1.06, -0.45);
for (const [x, z] of [[-1.55, 0.95], [1.55, 0.95], [-1.55, -0.95], [1.55, -0.95]]) { p(new THREE.CylinderGeometry(0.36, 0.36, 0.26, 24).rotateX(Math.PI / 2), mat(0x111111), x, 0.36, z); p(new THREE.CylinderGeometry(0.22, 0.22, 0.27, 16).rotateX(Math.PI / 2), mat(0x8a8c92, { metalness: 1, roughness: 0.3 }), x, 0.36, z); }
for (const z of [-0.7, 0.7]) { p(new THREE.BoxGeometry(0.05, 0.1, 0.4), luzMat(0xffffff), 2.52, 0.68, z); p(new THREE.BoxGeometry(0.05, 0.08, 0.45), luzMat(0xff2a2a), -2.52, 0.7, z); }
const luzDentro = new THREE.PointLight(0xffd8b0, 0.9, 6, 0); luzDentro.position.set(-0.2, 1.1, 0); carro.add(luzDentro);
// outros carros parados/em cruzeiro
for (let i = 0; i < 16; i++) { const k = new THREE.Group(); const cor = [0x8a1c1c, 0xe8e8e8, 0x2a4a7a, 0x3a3a3a][i % 4];
  const b = new THREE.Mesh(rbox(4.2, 0.6, 1.8, 0.2), mat(cor, { metalness: 0.6, roughness: 0.3 })); b.position.y = 0.6; b.castShadow = true; k.add(b);
  const t = new THREE.Mesh(rbox(2.2, 0.5, 1.6, 0.25), mat(cor, { metalness: 0.6, roughness: 0.3 })); t.position.set(-0.2, 1.1, 0); t.castShadow = true; k.add(t);
  k.position.set(-280 + i * 37 + rr() * 10, 0, i % 2 ? -8.5 : 8.6); grupo('trafego').add(k); }
// luz de fim de tarde (sol baixo e quente vindo do fundo-esquerda)
S.add(new THREE.HemisphereLight(0xffd2b0, 0x6a5050, 0.95));
const sl = sol(0xffb070, 2.4, [-120, 45, -80], [0, 0, 0], 40, 4096);
aoQuadro(j => { const x = j.carro ?? 0; carro.position.set(x, 0, 3); sl.position.set(x - 120, 45, -80); sl.target.position.set(x, 0, 0); sl.target.updateMatrixWorld(); });
pronto();
