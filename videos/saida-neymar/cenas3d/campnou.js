/* Camp Nou à noite (v3, cena 1): fachada, praça e cidade por fora; arquibancada em 3 anéis, refletores,
   telão com o placar, gramado com marcação e a boca do túnel por dentro. Unidades em metros; campo 105×68 no centro. */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, sol, rr, semente, texRuido, fundo, aoQuadro, pronto, OURO } from './base.js';
semente(7);
fundo('#0a0c22');
S.fog = new THREE.FogExp2(0x1a1838, 0.0022);
/* céu: cúpula com degradê e estrelas */
const tCeu = cv(1024, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#05061a'); g.addColorStop(0.55, '#1a1a48'); g.addColorStop(0.8, '#3a2a5a'); g.addColorStop(1, '#5a3a60');
  c.fillStyle = g; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(255,255,240,${0.3 + rr() * 0.7})`; const s = rr() < 0.08 ? 2 : 1; c.fillRect(rr() * w, rr() * h * 0.6, s, s); } });
const ceu = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ map: tCeu, side: THREE.BackSide, fog: false, toneMapped: false }));
grupo('ceu').add(ceu);
/* gramado com faixas e marcação (pintado num canvas só) */
const L = 105, A = 68, SX = 1.32;
const tCampo = cv(2100, 1360, (c, w, h) => { const n = 18;
  for (let i = 0; i < n; i++) { c.fillStyle = i % 2 ? '#2f7d36' : '#3a8c40'; c.fillRect(i * w / n, 0, w / n, h); }
  for (let i = 0; i < 60000; i++) { const x = rr() * w, y = rr() * h; c.strokeStyle = rr() < 0.5 ? 'rgba(20,60,20,0.25)' : 'rgba(140,200,120,0.18)'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rr() - .5) * 2, y - 3 - rr() * 3); c.stroke(); }
  const k = w / (L + 10), ox = 5 * k, oy = (h - A * k) / 2; c.strokeStyle = 'rgba(245,245,240,0.92)'; c.lineWidth = 0.13 * k;
  c.strokeRect(ox, oy, L * k, A * k); c.beginPath(); c.moveTo(w / 2, oy); c.lineTo(w / 2, oy + A * k); c.stroke();
  c.beginPath(); c.arc(w / 2, h / 2, 9.15 * k, 0, Math.PI * 2); c.stroke();
  for (const s of [0, 1]) { const x0 = s ? ox + L * k : ox, d = s ? -1 : 1;
    c.strokeRect(Math.min(x0, x0 + d * 16.5 * k), h / 2 - 20.16 * k, 16.5 * k, 40.32 * k); c.strokeRect(Math.min(x0, x0 + d * 5.5 * k), h / 2 - 9.16 * k, 5.5 * k, 18.32 * k);
    c.beginPath(); c.arc(x0 + d * 11 * k, h / 2, 9.15 * k, s ? Math.PI * 0.7 : -Math.PI * 0.3, s ? Math.PI * 1.3 : Math.PI * 0.3); c.stroke(); }
  c.fillStyle = 'rgba(245,245,240,0.92)'; c.beginPath(); c.arc(w / 2, h / 2, 0.3 * k, 0, 7); c.fill(); });
m(new THREE.PlaneGeometry(L + 10, (L + 10) * 1360 / 2100).rotateX(-Math.PI / 2), mat(0xffffff, { map: tCampo, roughness: 0.95 }), 'campo', 0, 0, 0, 0, false);
m(new THREE.CircleGeometry(46, 96).scale(SX, 1, 1).rotateX(-Math.PI / 2), mat(0x24452a, { roughness: 1 }), 'campo', 0, -0.02, 0, 0, false);
/* traves */
for (const s of [-1, 1]) { const x = s * L / 2, b = mat(0xf4f4f0, { roughness: 0.4 });
  m(new THREE.CylinderGeometry(0.06, 0.06, 2.44, 10), b, 'campo', x, 1.22, -3.66, 0.02); m(new THREE.CylinderGeometry(0.06, 0.06, 2.44, 10), b, 'campo', x, 1.22, 3.66, 0.02);
  m(new THREE.CylinderGeometry(0.06, 0.06, 7.44, 10).rotateX(Math.PI / 2), b, 'campo', x, 2.44, 0, 0.02);
  const rede = new THREE.Mesh(new THREE.BoxGeometry(2, 2.44, 7.3), new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.18, wireframe: true })); rede.position.set(x + s * 1, 1.22, 0); grupo('campo').add(rede); }
/* torcida: canvas com cabeças em fileiras, nas cores do clube (azul, grená, amarelo, branco) */
const tTorcida = cv(1024, 512, (c, w, h) => { c.fillStyle = '#20182a'; c.fillRect(0, 0, w, h);
  const cores = ['#1d3a8a', '#8a1a3a', '#c9a227', '#e8e4dc', '#23305e', '#6a1630', '#d8cfc0', '#2b2b38'];
  for (let y = 6; y < h; y += 10) for (let x = (y / 10 % 2) * 5; x < w; x += 10) { c.fillStyle = cores[Math.floor(rr() * cores.length)]; c.fillRect(x, y, 7, 6); c.fillStyle = `rgba(${200 + rr() * 50},${150 + rr() * 50},${120 + rr() * 40},0.9)`; c.beginPath(); c.arc(x + 3.5, y - 1, 2.6, 0, 7); c.fill(); } }, [30, 2]);
const tCadeira = cv(512, 256, (c, w, h) => { c.fillStyle = '#7a1a34'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { c.fillStyle = y % 16 ? '#5f1428' : '#8f2440'; c.fillRect(0, y, w, 4); } }, [30, 2]);
/* anéis de arquibancada: perfil em degraus girado em torno do campo (elipse) */
function anel(r0, r1, y0, y1, passos, tex, nome) {
  const pts = []; for (let i = 0; i <= passos; i++) { const r = r0 + (r1 - r0) * i / passos, y = y0 + (y1 - y0) * i / passos; pts.push(new THREE.Vector2(r, y)); pts.push(new THREE.Vector2(r + (r1 - r0) / passos * 0.98, y)); }
  const g = new THREE.LatheGeometry(pts, 120); g.scale(SX, 1, 1);
  return m(g, mat(0xffffff, { map: tex, roughness: 0.9, side: THREE.DoubleSide }), nome, 0, 0, 0, 0, false); }
anel(44, 62, 1.2, 14, 24, tTorcida, 'arquibancada');
m(new THREE.LatheGeometry([new THREE.Vector2(62, 14), new THREE.Vector2(63, 14), new THREE.Vector2(63, 17), new THREE.Vector2(62, 17)], 120).scale(SX, 1, 1), mat(0x2a2a40, { roughness: 0.6 }), 'arquibancada', 0, 0, 0, 0, false);
anel(63, 78, 17, 30, 20, tTorcida, 'arquibancada');
m(new THREE.LatheGeometry([new THREE.Vector2(78, 30), new THREE.Vector2(79, 30), new THREE.Vector2(79, 33), new THREE.Vector2(78, 33)], 120).scale(SX, 1, 1), mat(0x2a2a40), 'arquibancada', 0, 0, 0, 0, false);
anel(79, 92, 33, 46, 18, tTorcida, 'arquibancada');
/* muro do campo com placas de LED (azul e grená, sem marca) e mureta */
const tLed = cv(1024, 64, (c, w, h) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#1d3a8a' : '#8a1a3a'; c.fillRect(i * w / 16, 0, w / 16, h); c.fillStyle = '#e8c24a'; c.font = 'bold 34px sans-serif'; c.fillText('FCB', i * w / 16 + 18, 44); } }, [-6, 1]);
m(new THREE.CylinderGeometry(43.6, 43.6, 1.0, 120, 1, true).scale(SX, 1, 1), new THREE.MeshBasicMaterial({ map: tLed, side: THREE.DoubleSide, toneMapped: false }), 'arquibancada', 0, 0.5, 0, 0, false);
/* cobertura + anel de refletores no alto */
m(new THREE.LatheGeometry([new THREE.Vector2(84, 52), new THREE.Vector2(96, 50), new THREE.Vector2(96, 51), new THREE.Vector2(84, 53)], 120).scale(SX, 1, 1), mat(0xdcdce4, { roughness: 0.5, side: THREE.DoubleSide }), 'cobertura', 0, 0, 0, 0, false);
for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, x = Math.cos(a) * 85 * SX, z = Math.sin(a) * 85;
  const b = m(new THREE.BoxGeometry(6, 1.4, 0.6), luzMat(0xfffbe8), 'refletores', x, 51, z, 0, false); b.lookAt(0, 0, 0); }
/* telão no anel de cima, atrás do gol (lado +x) */
const tPlacar = cv(1600, 640, (c, w, h) => { c.fillStyle = '#05060c'; c.fillRect(0, 0, w, h); c.strokeStyle = '#c9a227'; c.lineWidth = 10; c.strokeRect(14, 14, w - 28, h - 28);
  c.textAlign = 'center'; c.fillStyle = '#f2f2f2'; c.font = 'bold 130px sans-serif'; c.fillText('BARÇA', w * 0.25, 230); c.fillText('R. MADRID', w * 0.75, 230);
  c.fillStyle = '#ffcc33'; c.font = 'bold 260px sans-serif'; c.fillText('1', w * 0.25, 500); c.fillText('3', w * 0.75, 500); c.fillStyle = '#f2f2f2'; c.font = 'bold 150px sans-serif'; c.fillText('×', w * 0.5, 470);
  c.fillStyle = '#ff5555'; c.font = 'bold 64px sans-serif'; c.fillText('FIM DE JOGO', w * 0.5, 600); });
const placarMat = new THREE.MeshBasicMaterial({ map: tPlacar, toneMapped: false });
const pl = new THREE.Group(); grupo('telao').add(pl);
const moldura = new THREE.Mesh(rbox(26, 11, 1.2, 0.3), mat(0x15151c, { roughness: 0.4, metalness: 0.4 })); pl.add(moldura);
const tela = new THREE.Mesh(new THREE.PlaneGeometry(24.5, 9.8), placarMat); tela.position.z = 0.62; pl.add(tela);
pl.position.set(88 * SX * 0.82, 43, 0); pl.lookAt(0, 30, 0);
for (const dz of [-8, 8]) m(new THREE.BoxGeometry(1, 20, 1), mat(0x2a2a30), 'telao', 88 * SX * 0.84, 30, dz, 0.03);
/* boca do túnel no lado -z (linha lateral), escura, com luz de dentro */
const concreto = mat(0x9a96a0, { roughness: 0.85 });
for (const s of [-1, 1]) m(new THREE.BoxGeometry(1.2, 5, 1.6), concreto, 'tunel', s * 4.2, 2.5, -42.4, 0.03);
m(new THREE.BoxGeometry(9.6, 1.2, 1.6), concreto, 'tunel', 0, 5.6, -42.4, 0.03);
m(new THREE.PlaneGeometry(7.2, 5), new THREE.MeshBasicMaterial({ color: 0x0b0a10 }), 'tunel', 0, 2.5, -42.9, 0, false);
for (let k = 0; k < 4; k++) m(new THREE.PlaneGeometry(7.2 - k * 1.2, 0.12), luzMat(0x6a6070), 'tunel', 0, 4.6 - k * 0.35, -42.85, 0, false);   // luzes do corredor sumindo
m(new THREE.BoxGeometry(7, 0.15, 0.1), luzMat(0xfff2d0), 'tunel', 0, 4.95, -41.58, 0, false);
ponto(0xfff0d0, 40, 0, 4, -45, false, 12);
const banco = mat(0x1d3a8a, { roughness: 0.4, transparent: true, opacity: 0.85 });
for (const s of [-1, 1]) m(rbox(10, 2.2, 2.2, 0.4), banco, 'tunel', s * 12, 1.1, -42.5, 0.03);
/* FORA: fachada do estádio (colunas e faixas acesas), praça, postes, cidade */
m(new THREE.CylinderGeometry(97, 99, 50, 120, 1, true).scale(SX, 1, 1), mat(0xbfbac0, { roughness: 0.8, side: THREE.DoubleSide }), 'fachada', 0, 25, 0, 0, false);
for (let i = 0; i < 90; i++) { const a = i / 90 * Math.PI * 2, x = Math.cos(a) * 99.4 * SX, z = Math.sin(a) * 99.4;
  const col = m(new THREE.BoxGeometry(1.6, 50, 1.2), mat(0x8a8590, { roughness: 0.7 }), 'fachada', x, 25, z, 0.04); col.lookAt(0, 25, 0); }
for (const y of [12, 24, 36]) m(new THREE.CylinderGeometry(99.6, 99.6, 1.2, 120, 1, true).scale(SX, 1, 1), luzMat(0xfff0c8), 'fachada', 0, y, 0, 0, false);
for (const y of [5, 30]) m(new THREE.CylinderGeometry(99.7, 99.7, 3, 120, 1, true).scale(SX, 1, 1), new THREE.MeshBasicMaterial({ color: 0x23409a, toneMapped: false, side: THREE.DoubleSide }), 'fachada', 0, y, 0, 0, false);
const tPraca = cv(1024, 1024, (c, w, h) => { c.fillStyle = '#3a3a44'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(20,20,26,0.5)'; c.lineWidth = 2;
  for (let i = 0; i <= 16; i++) { c.beginPath(); c.moveTo(i * 64, 0); c.lineTo(i * 64, h); c.stroke(); c.beginPath(); c.moveTo(0, i * 64); c.lineTo(w, i * 64); c.stroke(); }
  for (let i = 0; i < 6000; i++) { c.fillStyle = `rgba(255,255,255,${rr() * 0.04})`; c.fillRect(rr() * w, rr() * h, 3, 3); } }, [30, 30]);
m(new THREE.PlaneGeometry(900, 900).rotateX(-Math.PI / 2), mat(0xffffff, { map: tPraca, roughness: 0.9 }), 'fora', 0, -0.05, 0, 0, false);
for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2, r = 128, x = Math.cos(a) * r * SX, z = Math.sin(a) * r;
  m(new THREE.CylinderGeometry(0.25, 0.3, 9, 8), mat(0x22222a), 'fora', x, 4.5, z, 0.04); m(new THREE.SphereGeometry(0.8, 10, 8), luzMat(0xffd89a), 'fora', x, 9.2, z, 0, false); }
for (let i = 0; i < 160; i++) { let a = rr() * Math.PI * 2; if (Math.abs(((a - 3.93 + 9.42) % 6.28) - 3.14) < 0.45) a += 0.9; const r = 210 + rr() * 380, x = Math.cos(a) * r, z = Math.sin(a) * r, hh = 15 + rr() * 60, ww = 18 + rr() * 30;
  const tj = cv(64, 128, (c, w, h) => { c.fillStyle = '#1c1c2c'; c.fillRect(0, 0, w, h); for (let y = 6; y < h; y += 10) for (let xx = 5; xx < w; xx += 10) if (rr() < 0.4) { c.fillStyle = rr() < 0.7 ? '#ffd27a' : '#9fc0ff'; c.fillRect(xx, y, 5, 6); } }, [Math.ceil(ww / 10), Math.ceil(hh / 20)]);
  const p = m(new THREE.BoxGeometry(ww, hh, ww * 0.8), mat(0xffffff, { map: tj, emissive: 0xffffff, emissiveMap: tj, emissiveIntensity: 0.7, roughness: 0.9 }), 'cidade', x, hh / 2, z, 0, false); p.rotation.y = rr() * 3; }
const halo = cv(256, 256, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, 'rgba(255,245,220,0.9)'); g.addColorStop(0.4, 'rgba(255,235,200,0.25)'); g.addColorStop(1, 'rgba(255,235,200,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h); });
for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
  sp.position.set(Math.cos(a) * 85 * SX, 52, Math.sin(a) * 85); sp.scale.set(26, 26, 1); grupo('refletores').add(sp); }
const cupula = new THREE.Mesh(new THREE.SphereGeometry(120, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2.4), new THREE.MeshBasicMaterial({ color: 0x5a4a6a, transparent: true, opacity: 0.18, blending: THREE.AdditiveBlending, side: THREE.BackSide, depthWrite: false, fog: false }));
cupula.scale.set(SX, 0.6, 1); grupo('ceu').add(cupula);
/* luz: refletores fortes de cima (sombra dura no gramado), céu frio, fachada quente */
S.add(new THREE.HemisphereLight(0x6f78c8, 0x23202a, 0.9));
sol(0xfff6e0, 2.6, [30, 120, -40], [0, 0, 0], 70);
const sol2 = new THREE.DirectionalLight(0xfff6e0, 1.2); sol2.position.set(-40, 110, 50); S.add(sol2);
for (const [x, z] of [[0, 0], [-35, 0], [35, 0]]) ponto(0xfff4dc, 900, x, 45, z, false);
ponto(0xffd8a0, 2500, 0, 30, -150, false); ponto(0xffd8a0, 2500, -160, 30, 0, false);
/* por quadro: o placar pisca (luz do telão) */
aoQuadro(j => { placarMat.color.setScalar(j.placar ?? 1); });
pronto();
