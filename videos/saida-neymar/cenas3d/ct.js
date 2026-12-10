/* CT do Barça (Ciutat Esportiva), de dia (v3, cena 6 e 7). Campo de treino com faixas, cones, bolas, estacas, mini-gols,
   alambrado verde, prédio de vidro do CT com escudo, árvores e morros. Jogadores no gramado: y=0, região x -8..8, z -6..6.
   Saída do CT (cena 7): portão do prédio em x=-26, z=-30. */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, sol, rr, semente, texGrama, texRuido, texLadrilho, texPiso, fundo, pronto } from './base.js';
semente(57); fundo('#9cc8ee');
const ceu = cv(1024, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#4f93d6'); g.addColorStop(0.7, '#a9d2f2'); g.addColorStop(1, '#e6f2fa'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 18; i++) { const x = rr() * w, y = 40 + rr() * h * 0.45; for (let k = 0; k < 7; k++) { c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.ellipse(x + k * 14 - 40, y + (rr() - 0.5) * 8, 22 + rr() * 16, 10 + rr() * 6, 0, 0, 7); c.fill(); } } });
S.add(new THREE.Mesh(new THREE.SphereGeometry(500, 32, 16), new THREE.MeshBasicMaterial({ map: ceu, side: THREE.BackSide, fog: false })));
S.fog = new THREE.Fog(0xcfe4f4, 90, 420);
// gramado de treino com marcações
const campo = cv(2048, 1400, (c, w, h) => { for (let i = 0; i < 14; i++) { c.fillStyle = i % 2 ? '#3f8f3c' : '#4c9f46'; c.fillRect(i * w / 14, 0, w / 14, h); }
  for (let i = 0; i < 60000; i++) { const x = rr() * w, y = rr() * h; c.strokeStyle = rr() < 0.5 ? 'rgba(25,70,25,0.3)' : 'rgba(140,200,110,0.22)'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rr() - 0.5) * 3, y - 4 - rr() * 4); c.stroke(); }
  c.strokeStyle = 'rgba(255,255,255,0.92)'; c.lineWidth = 6; c.strokeRect(60, 60, w - 120, h - 120); c.beginPath(); c.moveTo(w / 2, 60); c.lineTo(w / 2, h - 60); c.stroke();
  c.beginPath(); c.arc(w / 2, h / 2, 150, 0, 7); c.stroke(); c.strokeRect(60, h / 2 - 330, 270, 660); c.strokeRect(w - 330, h / 2 - 330, 270, 660); });
m(new THREE.PlaneGeometry(105, 70).rotateX(-Math.PI / 2), mat(0xd8e8d0, { map: campo, roughness: 0.95 }), 'campo', 0, 0, 0, 0, false);
m(new THREE.PlaneGeometry(600, 600).rotateX(-Math.PI / 2), mat(0x6aa04e, { map: texGrama([60, 60], 10), roughness: 1 }), 'campo', 0, -0.02, 0, 0, false);
// treino: cones em zigue-zague, estacas, bolas, mini-gols, escada de agilidade
const corCone = [0xff7a1a, 0xffd21a];
for (let i = 0; i < 10; i++) m(new THREE.ConeGeometry(0.12, 0.3, 16), mat(corCone[i % 2], { roughness: 0.5 }), 'treino', -9 + i * 1.6, 0.15, (i % 2 ? 1 : -1) * 1.2 - 8, 0.006);
for (let i = 0; i < 6; i++) { m(new THREE.CylinderGeometry(0.03, 0.03, 1.6, 8), mat(i % 2 ? 0xffd21a : 0xe02a2a), 'treino', 6 + i * 1.2, 0.8, 4, 0.004); m(new THREE.SphereGeometry(0.06, 8, 6), mat(0x222222), 'treino', 6 + i * 1.2, 1.62, 4, 0); }
const bola = cv(256, 128, (c, w, h) => { c.fillStyle = '#fafafa'; c.fillRect(0, 0, w, h); c.fillStyle = '#1d3a8a'; for (let i = 0; i < 10; i++) { c.beginPath(); c.arc((i % 5) * 52 + 26 + (i > 4 ? 26 : 0), i > 4 ? 90 : 38, 12, 0, 7); c.fill(); } });
for (let i = 0; i < 14; i++) m(new THREE.SphereGeometry(0.11, 18, 12), mat(0xffffff, { map: bola, roughness: 0.4 }), 'treino', -12 + rr() * 6, 0.11, 6 + rr() * 3, 0.006);
for (const [x, z, r] of [[-20, -2, Math.PI / 2], [20, 2, -Math.PI / 2]]) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; grupo('treino').add(g);
  for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.2, 8), mat(0xffffff)); t.position.set(s * 1.5, 0.6, 0); t.castShadow = true; g.add(t); }
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 3, 8).rotateZ(Math.PI / 2), mat(0xffffff)); tr.position.y = 1.2; tr.castShadow = true; g.add(tr);
  const rede = new THREE.Mesh(new THREE.PlaneGeometry(3, 1.2), new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.35, side: THREE.DoubleSide })); rede.position.set(0, 0.6, -0.6); rede.rotation.x = 0.4; g.add(rede); }
for (let i = 0; i <= 8; i++) m(new THREE.BoxGeometry(0.9, 0.02, 0.05), mat(0xffd21a), 'treino', -4, 0.01, 8 + i * 0.45, 0, false);
// bolsa de coletes (reserva = laranja) e mesa com garrafas
m(rbox(0.9, 0.45, 0.5, 0.15), mat(0x1d3a8a, { roughness: 0.9 }), 'treino', 3, 0.23, -4.5, 0.008);
for (let i = 0; i < 4; i++) { const k = m(rbox(0.5, 0.04, 0.4, 0.02), mat(0xff7a1a, { roughness: 0.9 }), 'treino', 3.8 + (rr() - 0.5) * 0.4, 0.05 + i * 0.04, -4.4 + (rr() - 0.5) * 0.3, 0.004); k.rotation.y = rr(); }
m(new THREE.BoxGeometry(1.6, 0.05, 0.7), mat(0xe8e8e8), 'treino', -2, 0.8, -6, 0.008);
for (const x of [-2.6, 2.6]) for (const z of [-0.3, 0.3]) m(new THREE.CylinderGeometry(0.025, 0.025, 0.8, 6), mat(0x888888), 'treino', -2 + x * 0.25, 0.4, -6 + z, 0);
for (let i = 0; i < 8; i++) m(new THREE.CylinderGeometry(0.04, 0.04, 0.24, 10), mat(i % 2 ? 0x1d3a8a : 0xa50044, { roughness: 0.4 }), 'treino', -2.6 + i * 0.17, 0.95, -6, 0.004);
// alambrado verde em volta
const tela = cv(256, 256, (c, w, h) => { c.strokeStyle = 'rgba(40,90,50,0.9)'; c.lineWidth = 3; for (let i = -h; i < w; i += 16) { c.beginPath(); c.moveTo(i, 0); c.lineTo(i + h, h); c.stroke(); c.beginPath(); c.moveTo(i + h, 0); c.lineTo(i, h); c.stroke(); } }, [60, 2]);
const telaMat = new THREE.MeshStandardMaterial({ map: tela, transparent: true, alphaTest: 0.3, side: THREE.DoubleSide, roughness: 0.8 });
for (const [x, z, w, r] of [[-44.5, -40, 31, 0], [18.5, -40, 83, 0], [0, 40, 120, 0], [-60, 0, 80, Math.PI / 2], [60, 0, 80, Math.PI / 2]]) {
  const t = m(new THREE.PlaneGeometry(w, 4), telaMat, 'cerca', x, 2, z, 0, true); t.rotation.y = r;
  for (let k = -w / 2; k <= w / 2; k += 5) { const px = r ? x : x + k, pz = r ? z + k : z; m(new THREE.CylinderGeometry(0.05, 0.05, 4.1, 6), mat(0x2d5a36), 'cerca', px, 2.05, pz, 0.004); } }
// prédio do CT: vidro e concreto, com faixa grená e escudo simplificado
const vid = cv(512, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#9fc6e2'); g.addColorStop(1, '#5d86a8'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.strokeStyle = 'rgba(30,40,50,0.9)'; c.lineWidth = 8; for (let x = 0; x <= w; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } c.beginPath(); c.moveTo(0, h / 2); c.lineTo(w, h / 2); c.stroke();
  c.fillStyle = 'rgba(255,255,255,0.38)'; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(i * 64 + 8, 0); c.lineTo(i * 64 + 34, 0); c.lineTo(i * 64 + 8, h * 0.8); c.fill(); }
  c.fillStyle = 'rgba(255,240,200,0.55)'; for (let i = 0; i < 8; i++) if (i % 3 !== 1) c.fillRect(i * 64 + 14, h / 2 - 20, 36, 8); }, [4, 1]);
const concreto = mat(0xffffff, { map: texRuido('#e2ded6', 'rgba(90,80,70,A)', 5000, 3, 0.1, [6, 2]) });
m(new THREE.BoxGeometry(60, 9, 14), concreto, 'predio', -20, 4.5, -52, 0.03);
m(new THREE.PlaneGeometry(56, 6.4), mat(0xffffff, { map: vid, metalness: 0.4, roughness: 0.15, envMapIntensity: 1.2 }), 'predio', -20, 4.2, -44.98, 0, false);
m(new THREE.BoxGeometry(62, 0.5, 16), mat(0xf4f2ee), 'predio', -20, 9.2, -52, 0.02);
m(new THREE.BoxGeometry(60.2, 0.6, 0.1), mat(0xa50044), 'predio', -20, 8.2, -44.9, 0);
m(new THREE.BoxGeometry(60.2, 0.3, 0.1), mat(0x1d3a8a), 'predio', -20, 7.75, -44.9, 0);
const tl = new THREE.TextureLoader(); const tEsc = tl.load('tex/escudo_barca.png'); tEsc.colorSpace = THREE.SRGBColorSpace;
m(new THREE.PlaneGeometry(2.6, 2.6), new THREE.MeshBasicMaterial({ map: tEsc, transparent: true }), 'predio', -6, 6.9, -44.8, 0, false);
// portão de saída (cena 7): grade azul-marinho com faixa grená e placa do escudo; atrás dela a rua de dia (nada de buraco preto)
const rua = cv(512, 400, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#7fb6e6'); g.addColorStop(0.55, '#cfe6f6'); g.addColorStop(0.56, '#8fb07a'); g.addColorStop(1, '#a9a196'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 7; i++) { const x = 30 + i * 72; c.fillStyle = '#6a4a30'; c.fillRect(x - 4, 150, 8, 70); c.fillStyle = ['#3c8040', '#2f6e35'][i % 2]; c.beginPath(); c.ellipse(x, 140, 34, 40, 0, 0, 7); c.fill(); c.strokeStyle = '#3a281e'; c.lineWidth = 3; c.stroke(); }
  c.fillStyle = '#e8e2d6'; c.fillRect(0, 300, w, 10); });
m(new THREE.PlaneGeometry(4, 3.2), mat(0xffffff, { map: rua, roughness: 1 }), 'predio', -26, 1.6, -44.93, 0, false);
const grade = mat(0x1d3a8a, { roughness: 0.5, metalness: 0.3 }), grena = mat(0xa50044, { roughness: 0.5 });
for (let i = 0; i <= 16; i++) m(new THREE.BoxGeometry(0.06, 2.9, 0.06), grade, 'predio', -28 + i * 0.25, 1.45, -44.82, 0.006);
for (const y of [0.12, 1.5, 2.88]) m(new THREE.BoxGeometry(4.1, 0.12, 0.1), grade, 'predio', -26, y, -44.8, 0.008);
m(new THREE.BoxGeometry(4.1, 0.22, 0.12), grena, 'predio', -26, 2.62, -44.78, 0.008);
for (const x of [-28.25, -23.75]) m(new THREE.BoxGeometry(0.5, 3.6, 0.5), mat(0xffffff, { map: texLadrilho('#d9d2c4', 'rgba(70,60,50,0.7)', 4, [1, 3]) }), 'predio', x, 1.8, -44.75, 0.012);
const placaE = cv(256, 256, (c, w, h) => { c.fillStyle = '#f4f2ee'; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 6, 0, 7); c.fill(); c.strokeStyle = '#a50044'; c.lineWidth = 12; c.stroke(); });
m(new THREE.CircleGeometry(0.32, 32), new THREE.MeshBasicMaterial({ map: placaE }), 'predio', -26, 3.0, -44.72, 0, false);
m(new THREE.PlaneGeometry(0.5, 0.5), new THREE.MeshBasicMaterial({ map: tEsc, transparent: true }), 'predio', -26, 3.0, -44.71, 0, false);
m(new THREE.BoxGeometry(5, 0.3, 2.5), mat(0xf4f2ee), 'predio', -26, 3.4, -43.8, 0.01);
m(new THREE.BoxGeometry(5.02, 0.12, 2.52), grena, 'predio', -26, 3.22, -43.8, 0);
// piso de pedra em dois tons e floreiras com arbustos dos dois lados do portão
m(new THREE.BoxGeometry(14, 0.06, 10), mat(0xffffff, { map: texPiso('#cfc6b4', '#b9ae98', 'rgba(70,58,46,0.75)', 6, [4, 3]) }), 'predio', -26, 0.03, -40, 0, false);
for (const x of [-30.2, -21.8]) { m(rbox(2.2, 0.6, 0.9, 0.08), mat(0xffffff, { map: texLadrilho('#9a8f80', 'rgba(50,40,30,0.7)', 4, [2, 1]) }), 'predio', x, 0.3, -43.9, 0.012);
  for (let k = 0; k < 4; k++) m(new THREE.IcosahedronGeometry(0.32 + rr() * 0.12, 1), mat([0x3c8040, 0x2f6e35, 0x4c9a48][k % 3], { flatShading: true }), 'predio', x - 0.75 + k * 0.5, 0.78, -43.9 + (rr() - 0.5) * 0.3, 0.008); }
// árvores, morros e torres de luz
function arvore(x, z, s) { const g = grupo('fundo'); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.18 * s, 0.26 * s, 2.4 * s, 8), mat(0x6a4a30)); t.position.set(x, 1.2 * s, z); t.castShadow = true; g.add(t);
  for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.IcosahedronGeometry((1.3 + rr() * 0.6) * s, 1), mat([0x2f6e35, 0x3c8040, 0x2a5f30][k % 3], { flatShading: true })); f.position.set(x + (rr() - 0.5) * 1.6 * s, (2.8 + rr() * 1.4) * s, z + (rr() - 0.5) * 1.6 * s); f.castShadow = true; g.add(f); } }
for (let i = 0; i < 40; i++) { const a = rr() * Math.PI * 2; const r = 70 + rr() * 30; const x = Math.cos(a) * r, z = Math.sin(a) * r * 0.8; if (z < -40 && x > -55 && x < 15) continue; arvore(x, z, 1.4 + rr() * 0.8); }
for (let i = 0; i < 9; i++) { const h = m(new THREE.SphereGeometry(60 + rr() * 40, 20, 10), mat(0x6f9a62, { flatShading: true, roughness: 1 }), 'fundo', -240 + i * 60, -30, 220 + rr() * 60, 0, false); h.scale.y = 0.6; }
for (let i = 0; i < 9; i++) { const h = m(new THREE.SphereGeometry(60 + rr() * 40, 20, 10), mat(0x7aa06c, { flatShading: true, roughness: 1 }), 'fundo', -240 + i * 60, -30, -230 - rr() * 60, 0, false); h.scale.y = 0.55; }
for (const [x, z] of [[-55, -38], [55, -38], [-55, 38], [55, 38]]) { m(new THREE.CylinderGeometry(0.25, 0.4, 22, 10), mat(0xb8b8b8, { metalness: 0.5 }), 'fundo', x, 11, z, 0.01); m(new THREE.BoxGeometry(4, 2, 0.6), mat(0x444448), 'fundo', x, 22, z, 0.01); }
// luz de dia: sol forte de lado (sombras longas e nítidas)
S.add(new THREE.HemisphereLight(0xcfe4ff, 0x4a5a38, 0.55));
sol(0xfff0d6, 2.6, [40, 55, 30], [0, 0, 0], 32, 4096);
pronto();
