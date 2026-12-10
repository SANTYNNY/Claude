/* Vestiário do Camp Nou (v3, cena 2): armários de madeira abertos com as camisas do uniforme salvo (barcelona_2016),
   chuteiras, banco comprido, ladrilho, painéis de luz fria e a porta do chuveiro com vapor. Banco em z=-2.2, assento 0,46 m. */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, rr, semente, texMadeira, texLadrilho, fundo, aoQuadro, pronto } from './base.js';
semente(23); fundo('#20242c');
const X0 = -6, X1 = 6, Z0 = -3.6, Z1 = 5, ALT = 3.0;
const tl = new THREE.TextureLoader(); const tEsc = tl.load('tex/escudo_barca.png');
/* camisa pendurada = mesmo uniforme que os jogadores vestem (listras finas grená e azul-marinho, manga azul com punho grená, gola V) */
const tCamisa = cv(512, 512, (c, w, h) => {
  const corpo = new Path2D(); corpo.moveTo(170, 40); corpo.lineTo(205, 30); corpo.quadraticCurveTo(256, 80, 307, 30); corpo.lineTo(342, 40); corpo.lineTo(480, 110); corpo.lineTo(440, 220);
  corpo.lineTo(375, 190); corpo.lineTo(380, 490); corpo.lineTo(132, 490); corpo.lineTo(137, 190); corpo.lineTo(72, 220); corpo.lineTo(32, 110); corpo.closePath();
  c.save(); c.clip(corpo); c.fillStyle = '#1b2a6b'; c.fillRect(0, 0, w, h);
  for (let x = 140; x < 380; x += 34) { c.fillStyle = '#a3123f'; c.fillRect(x, 30, 17, 470); }
  c.fillStyle = '#1b2a6b'; c.beginPath(); c.moveTo(170, 40); c.lineTo(32, 110); c.lineTo(72, 220); c.lineTo(137, 190); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(342, 40); c.lineTo(480, 110); c.lineTo(440, 220); c.lineTo(375, 190); c.closePath(); c.fill();
  c.strokeStyle = '#a3123f'; c.lineWidth = 14; c.beginPath(); c.moveTo(38, 128); c.lineTo(76, 210); c.moveTo(474, 128); c.lineTo(436, 210); c.stroke();
  c.fillStyle = 'rgba(0,0,0,0.22)'; c.fillRect(132, 300, 248, 190); c.restore();
  c.fillStyle = '#e9edf0'; c.beginPath(); c.moveTo(205, 30); c.lineTo(256, 92); c.lineTo(307, 30); c.quadraticCurveTo(256, 60, 205, 30); c.fill();
  c.strokeStyle = '#a3123f'; c.lineWidth = 8; c.beginPath(); c.moveTo(203, 32); c.lineTo(256, 96); c.lineTo(309, 32); c.stroke();
  c.strokeStyle = '#231819'; c.lineWidth = 7; c.stroke(corpo); });
const escCam = new THREE.MeshBasicMaterial({ map: tEsc, transparent: true }); tEsc.colorSpace = THREE.SRGBColorSpace;
m(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0).rotateX(-Math.PI / 2), mat(0xffffff, { map: texLadrilho('#8c949c', 'rgba(40,46,54,0.8)', 10, [6, 4]), roughness: 0.35, envMapIntensity: 0.8 }), 'sala', 0, 0, (Z0 + Z1) / 2, 0, false);
m(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0).rotateX(Math.PI / 2), mat(0xe6e8ea), 'sala', 0, ALT, (Z0 + Z1) / 2, 0, false);
const azulejo = mat(0xffffff, { map: texLadrilho('#e9edf0', 'rgba(120,130,140,0.85)', 8, [5, 2]), roughness: 0.3, envMapIntensity: 0.7 });
m(new THREE.PlaneGeometry(X1 - X0, ALT), azulejo, 'sala', 0, ALT / 2, Z0, 0, false);
m(new THREE.PlaneGeometry(Z1 - Z0, ALT).rotateY(Math.PI / 2), azulejo, 'sala', X0, ALT / 2, (Z0 + Z1) / 2, 0, false);
m(new THREE.PlaneGeometry(Z1 - Z0, ALT).rotateY(-Math.PI / 2), azulejo, 'sala', X1, ALT / 2, (Z0 + Z1) / 2, 0, false);
// faixa azul e grená na parede
for (const [y, c] of [[1.95, 0x23409a], [1.85, 0x8a1a3a]]) { m(new THREE.BoxGeometry(X1 - X0, 0.1, 0.02), mat(c), 'sala', 0, y, Z0 + 0.62, 0, false); }
// armários abertos
const madeira = mat(0xffffff, { map: texMadeira([136, 100, 68], [1, 1], 4), roughness: 0.55 });
const madeiraEsc = mat(0xffffff, { map: texMadeira([92, 66, 46], [1, 1], 4), roughness: 0.6 });
const nums = ['3', '5', '8', '10', '11', '14', '18', '20', '22', '23'];
for (let i = 0; i < 10; i++) { const x = X0 + 0.7 + i * 1.18;
  m(new THREE.BoxGeometry(1.1, 2.3, 0.04), madeiraEsc, 'armarios', x, 1.15, Z0 + 0.04, 0.008);
  for (const s of [-1, 1]) m(new THREE.BoxGeometry(0.05, 2.3, 0.6), madeira, 'armarios', x + s * 0.57, 1.15, Z0 + 0.3, 0.008);
  m(new THREE.BoxGeometry(1.16, 0.06, 0.6), madeira, 'armarios', x, 2.32, Z0 + 0.3, 0.008);
  m(new THREE.BoxGeometry(1.1, 0.05, 0.56), madeira, 'armarios', x, 1.95, Z0 + 0.3, 0.008);
  m(new THREE.BoxGeometry(1.1, 0.05, 0.56), madeira, 'armarios', x, 0.42, Z0 + 0.3, 0.008);
  m(new THREE.BoxGeometry(1.16, 0.42, 0.62), madeira, 'armarios', x, 0.21, Z0 + 0.31, 0.008);
  const placa = cv(128, 64, (c, w, h) => { c.fillStyle = '#c9a227'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a1a0a'; c.font = 'bold 44px sans-serif'; c.textAlign = 'center'; c.fillText(nums[i], w / 2, 48); });
  m(new THREE.PlaneGeometry(0.3, 0.15), mat(0xffffff, { map: placa, metalness: 0.6, roughness: 0.3 }), 'armarios', x, 2.12, Z0 + 0.58, 0, false);
  m(new THREE.CylinderGeometry(0.01, 0.01, 0.9, 6).rotateZ(Math.PI / 2), mat(0xc0c0c8, { metalness: 1, roughness: 0.3 }), 'armarios', x, 1.82, Z0 + 0.32, 0, false);
  const cm = m(new THREE.PlaneGeometry(0.78, 0.78), new THREE.MeshStandardMaterial({ map: tCamisa, alphaTest: 0.5, roughness: 0.8, side: THREE.DoubleSide }), 'armarios', x, 1.4, Z0 + 0.3, 0, true);
  cm.rotation.y = (rr() - 0.5) * 0.25;
  { const e = new THREE.Mesh(new THREE.PlaneGeometry(0.1, 0.1), escCam); e.position.set(0.12, 0.12, 0.004); cm.add(e); }
  for (const s of [-1, 1]) { const b = m(rbox(0.12, 0.08, 0.28, 0.035), mat(i % 3 ? 0x1d3a8a : 0x202024, { roughness: 0.4 }), 'armarios', x + s * 0.1, 0.49, Z0 + 0.35, 0.006); b.rotation.y = s * 0.1; }
  if (i % 2) m(rbox(0.5, 0.3, 0.3, 0.06), mat(0x1d3a8a, { roughness: 0.8 }), 'armarios', x, 2.1, Z0 + 0.32, 0.006); }
// banco comprido de madeira (assento a 0,46 m) — onde os dois sentam
m(rbox(7.5, 0.07, 0.42, 0.02), madeira, 'banco', 0, 0.46, -2.2, 0.01);
for (const x of [-3.3, -1.1, 1.1, 3.3]) m(new THREE.BoxGeometry(0.08, 0.43, 0.34), mat(0x3a3a40, { metalness: 0.6, roughness: 0.4 }), 'banco', x, 0.215, -2.2, 0.01);
// toalha e garrafinha no banco
m(rbox(0.5, 0.06, 0.35, 0.03), mat(0xf4f4f4, { roughness: 1 }), 'banco', -2.6, 0.52, -2.2, 0.01);
m(new THREE.CylinderGeometry(0.035, 0.035, 0.22, 14), mat(0x9fd0ff, { transparent: true, opacity: 0.7, roughness: 0.1 }), 'banco', 2.3, 0.6, -2.15, 0.006);
// porta do chuveiro (lado direito) com vapor
m(new THREE.BoxGeometry(0.1, 2.3, 1.3), mat(0x15181c), 'sala', X1 - 0.02, 1.15, 1.0, 0, false);
m(new THREE.PlaneGeometry(1.2, 2.2).rotateY(-Math.PI / 2), luzMat(0x9aa6b2), 'sala', X1 - 0.08, 1.1, 1.0, 0, false);
const vapor = cv(256, 256, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, 'rgba(255,255,255,0.5)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h); });
for (let i = 0; i < 6; i++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: vapor, transparent: true, depthWrite: false, opacity: 0.5 })); sp.position.set(X1 - 0.5 - rr() * 0.6, 1.2 + rr() * 1.4, 0.5 + rr() * 1.1); sp.scale.setScalar(1.2 + rr()); grupo('sala').add(sp); }
// teto: painéis de luz fria
for (const x of [-3.5, 0, 3.5]) for (const z of [-1.6, 1.6]) m(new THREE.BoxGeometry(1.6, 0.04, 0.6), luzMat(0xf2f6ff), 'sala', x, ALT - 0.03, z, 0, false);
S.add(new THREE.HemisphereLight(0xe8f0ff, 0x6a6058, 0.9));
for (const x of [-3.5, 0, 3.5]) { const sp = new THREE.SpotLight(0xf2f6ff, 30, 0, 1.0, 0.8, 2); sp.position.set(x, ALT - 0.1, 0.2); sp.target.position.set(x * 0.9, 0, -2); sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sp.shadow.bias = -0.001; sp.shadow.radius = 5; S.add(sp, sp.target); }
ponto(0xfff0dc, 4, 0, 2.2, 3.5);
pronto();
