/* PSG (v3, cena 9). Duas locações no mesmo arquivo:
   A) Estádio de Paris à noite (origem): arquibancada retangular colada no campo (cadeiras azul e vermelho), palco no círculo central
      com painel azul e escudo, holofotes, flashes (job.flash 0..1), confete (job.confete 0..1). Neymar no palco: (0, 0.6, 0), de frente para +z.
   B) Sala de coletiva (x=500): painel azul com escudo repetido, mesa com microfones, cadeiras de repórteres. Neymar sentado atrás da mesa em (500, 0, -2.6). */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, sol, rr, semente, texGrama, texRuido, texMadeira, fundo, aoQuadro, pronto } from './base.js';
semente(91); fundo('#070a1c');
const tl = new THREE.TextureLoader(); const tEsc = tl.load('tex/escudo_psg.png'); tEsc.colorSpace = THREE.SRGBColorSpace;
const AZ = 0x123a8a, VM = 0xd4202e;
// ---------- A) estádio ----------
const ceu = new THREE.Mesh(new THREE.SphereGeometry(700, 24, 12), new THREE.MeshBasicMaterial({ color: 0x0a0e26, side: THREE.BackSide, fog: false })); S.add(ceu);
const campo = cv(2048, 1400, (c, w, h) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#2f7a36' : '#3a8a40'; c.fillRect(i * w / 16, 0, w / 16, h); }
  for (let i = 0; i < 50000; i++) { const x = rr() * w, y = rr() * h; c.strokeStyle = rr() < 0.5 ? 'rgba(20,60,25,0.3)' : 'rgba(120,190,110,0.2)'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rr() - 0.5) * 3, y - 4 - rr() * 3); c.stroke(); }
  c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 6; c.strokeRect(60, 60, w - 120, h - 120); c.beginPath(); c.moveTo(w / 2, 60); c.lineTo(w / 2, h - 60); c.stroke(); c.beginPath(); c.arc(w / 2, h / 2, 150, 0, 7); c.stroke(); });
m(new THREE.PlaneGeometry(105, 68).rotateX(-Math.PI / 2), mat(0xc8dcc8, { map: campo, roughness: 0.95 }), 'estadio', 0, 0, 0, 0, false);
m(new THREE.PlaneGeometry(140, 100).rotateX(-Math.PI / 2), mat(0x2a6a32), 'estadio', 0, -0.01, 0, 0, false);
// arquibancadas: cadeiras em degraus (textura de cadeiras com torcida em silhueta), quatro lados retos
const cad = cv(1024, 512, (c, w, h) => { c.fillStyle = '#0e1e48'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 16) for (let x = 0; x < w; x += 12) { const r = rr();
    c.fillStyle = r < 0.55 ? ['#e0d4c0', '#c43030', '#1e3a8a', '#f2f2f2', '#2a2a2a'][Math.floor(rr() * 5)] : (r < 0.8 ? '#1d4bb0' : '#c41e2a'); c.fillRect(x + 2, y + 3, 8, 10);
    if (r < 0.55) { c.fillStyle = 'rgba(30,20,15,0.8)'; c.beginPath(); c.arc(x + 6, y + 3, 3, 0, 7); c.fill(); } } }, [4, 2]);
const cadMat = mat(0xffffff, { map: cad, roughness: 0.9 });
function arq(x, z, w, rot) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; grupo('estadio').add(g);
  const geo = new THREE.PlaneGeometry(w, 30); const k = new THREE.Mesh(geo, cadMat); k.rotation.x = -0.6; k.position.set(0, 9, -12); k.receiveShadow = true; g.add(k);
  const k2 = new THREE.Mesh(new THREE.PlaneGeometry(w, 18), cadMat); k2.rotation.x = -0.75; k2.position.set(0, 27, -30); g.add(k2);
  const fx = new THREE.Mesh(new THREE.BoxGeometry(w, 1.4, 0.3), mat(0x0c1a3a)); fx.position.set(0, 18.6, -22.2); g.add(fx);
  const led = cv(1024, 64, (c, ww, hh) => { c.fillStyle = '#0d2a7a'; c.fillRect(0, 0, ww, hh); c.fillStyle = '#fff'; c.font = 'bold 40px sans-serif'; for (let i = 0; i < 6; i++) c.fillText('PARIS', 20 + i * 170, 46); c.fillStyle = '#d4202e'; c.fillRect(0, 56, ww, 8); }, [w / 40, 1]);
  const l = new THREE.Mesh(new THREE.PlaneGeometry(w, 1), new THREE.MeshBasicMaterial({ map: led, toneMapped: false })); l.position.set(0, 0.6, -0.4); g.add(l);
  const tet = new THREE.Mesh(new THREE.BoxGeometry(w + 20, 0.8, 24), mat(0x1a1e2c)); tet.position.set(0, 42, -30); tet.castShadow = true; g.add(tet);
  const fl = new THREE.Mesh(new THREE.BoxGeometry(w * 0.9, 0.4, 0.6), luzMat(0xf4f8ff)); fl.position.set(0, 41.4, -18.5); g.add(fl); }
arq(0, -40, 110, 0); arq(0, 40, 110, Math.PI); arq(-58, 0, 75, Math.PI / 2); arq(58, 0, 75, -Math.PI / 2);
// palco no centro: tablado, painel azul com escudo, telão, pilares de luz
m(rbox(10, 0.6, 6, 0.08), mat(0x111a33, { roughness: 0.4 }), 'palco', 0, 0.3, -1, 0.012);
m(new THREE.BoxGeometry(10, 0.02, 6), mat(0xffffff, { map: texRuido('#1a2b5c', 'rgba(255,255,255,A)', 2000, 2, 0.15) }), 'palco', 0, 0.61, -1, 0, false);
const painel = cv(1024, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#1f4fb8'); g.addColorStop(1, '#0c2470'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.fillStyle = '#d4202e'; c.fillRect(w * 0.47, 0, w * 0.06, h); c.fillStyle = '#fff'; c.fillRect(w * 0.455, 0, w * 0.015, h); c.fillRect(w * 0.53, 0, w * 0.015, h);
  c.font = 'bold 84px sans-serif'; c.textAlign = 'center'; c.fillText('BIENVENUE', w * 0.22, h * 0.86); c.fillText('NEYMAR', w * 0.78, h * 0.86); });
m(new THREE.BoxGeometry(11, 5.5, 0.3), mat(0x0a0f22), 'palco', 0, 3.35, -4.1, 0.015);
m(new THREE.PlaneGeometry(10.6, 5.1), new THREE.MeshBasicMaterial({ map: painel, toneMapped: false, color: 0xd8d8d8 }), 'palco', 0, 3.35, -3.94, 0, false);
m(new THREE.PlaneGeometry(2.6, 2.6), new THREE.MeshBasicMaterial({ map: tEsc, transparent: true, toneMapped: false }), 'palco', 0, 3.7, -3.92, 0, false);
for (const x of [-6, 6]) { m(new THREE.BoxGeometry(0.4, 6, 0.4), mat(0x1a1a22, { metalness: 0.7 }), 'palco', x, 3, -3.8, 0.008); for (let k = 0; k < 4; k++) m(new THREE.CylinderGeometry(0.18, 0.18, 0.2, 12).rotateX(Math.PI / 2), luzMat(0xfff4d8), 'palco', x, 1.4 + k * 1.3, -3.55, 0, false); }
// fumaça baixa no palco
const fum = cv(256, 256, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, 'rgba(200,215,255,0.45)'); g.addColorStop(1, 'rgba(200,215,255,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h); });
for (let i = 0; i < 10; i++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: fum, transparent: true, depthWrite: false, opacity: 0.35 })); sp.position.set(-5 + rr() * 10, 0.9, -3 + rr() * 2); sp.scale.set(4, 1.6, 1); grupo('palco').add(sp); }
// confete (azul, vermelho, branco), caindo conforme job.confete
const confete = new THREE.Group(); grupo('palco').add(confete); const cf = [];
for (let i = 0; i < 260; i++) { const k = new THREE.Mesh(new THREE.PlaneGeometry(0.08, 0.14), new THREE.MeshBasicMaterial({ color: [0x1d4bb0, 0xd4202e, 0xffffff][i % 3], side: THREE.DoubleSide, toneMapped: false }));
  const d = { x: -7 + rr() * 14, z: -4 + rr() * 9, y0: 8 + rr() * 8, v: 4 + rr() * 3, r: rr() * 6 }; cf.push([k, d]); confete.add(k); }
// flashes dos fotógrafos na arquibancada baixa
const flashes = []; for (let i = 0; i < 40; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.25, 8, 6), luzMat(0xffffff)); f.position.set(-50 + rr() * 100, 2 + rr() * 6, (rr() < 0.5 ? -1 : 1) * (36 + rr() * 6)); grupo('estadio').add(f); flashes.push(f); }
S.add(new THREE.HemisphereLight(0x6a80c8, 0x1a2a1a, 0.5));
const sl = sol(0xe8f0ff, 2.2, [20, 60, 40], [0, 0, 0], 20, 4096);
for (const [x, z] of [[-30, -30], [30, -30], [-30, 30], [30, 30]]) ponto(0xdfe8ff, 400, x, 40, z, false, 120);
const spot = new THREE.SpotLight(0xffffff, 900, 0, 0.18, 0.5, 2); spot.position.set(0, 30, 24); spot.target.position.set(0, 1.5, 0); spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); spot.shadow.radius = 3; S.add(spot, spot.target);
for (const x of [-4, 4]) ponto(x < 0 ? 0x3060ff : 0xff3040, 30, x, 2.5, 1.5, false, 10);
// ---------- B) sala de coletiva (x=500) ----------
const B = 500; const sala = 'coletiva';
m(new THREE.PlaneGeometry(14, 12).rotateX(-Math.PI / 2), mat(0x2a2f3a, { map: texRuido('#2a2f3a', 'rgba(255,255,255,A)', 6000, 2, 0.05, [4, 4]) }), sala, B, 0, 0, 0, false);
m(new THREE.PlaneGeometry(14, 4.5), mat(0x1a1f2c), sala, B, 2.25, -6, 0, false);
for (const s of [-1, 1]) m(new THREE.PlaneGeometry(12, 4.5).rotateY(-s * Math.PI / 2), mat(0x232838), sala, B + s * 7, 2.25, 0, 0, false);
m(new THREE.PlaneGeometry(14, 12).rotateX(Math.PI / 2), mat(0x15181f), sala, B, 4.5, 0, 0, false);
// painel de fundo: escudo repetido em grade diagonal sobre azul
const fundoPainel = cv(1024, 512, (c, w, h) => { c.fillStyle = '#0f2a78'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,0.08)'; for (let x = 0; x < w; x += 128) c.fillRect(x, 0, 2, h); });
m(new THREE.BoxGeometry(8, 3.4, 0.12), mat(0xffffff, { map: fundoPainel, roughness: 0.6 }), sala, B, 1.9, -4.4, 0.01);
for (let r = 0; r < 3; r++) for (let k = 0; k < 6; k++) m(new THREE.PlaneGeometry(0.75, 0.75), new THREE.MeshBasicMaterial({ map: tEsc, transparent: true, color: 0xe0e0e0 }), sala, B - 3.3 + k * 1.32 + (r % 2) * 0.66, 0.85 + r * 1.05, -4.33, 0, false);
const faixa = cv(1024, 64, (c, w, h) => { c.fillStyle = '#d4202e'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 40px sans-serif'; c.textAlign = 'center'; c.fillText('CONFÉRENCE DE PRESSE', w / 2, 46); });
m(new THREE.PlaneGeometry(8, 0.45), new THREE.MeshBasicMaterial({ map: faixa }), sala, B, 3.4, -4.33, 0, false);
// mesa com toalha azul, placa com nome, microfones, garrafas
m(new THREE.BoxGeometry(4.2, 0.78, 0.9), mat(0x14307a, { roughness: 0.8 }), 'mesa', B, 0.39, -2.0, 0.012);
m(new THREE.BoxGeometry(4.3, 0.05, 1.0), mat(0xf2f2f2), 'mesa', B, 0.8, -2.0, 0.01);
const nome = cv(512, 128, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = '#0f2a78'; c.font = 'bold 72px sans-serif'; c.textAlign = 'center'; c.fillText('NEYMAR JR', w / 2, 92); });
{ const k = m(new THREE.BoxGeometry(0.9, 0.22, 0.02), mat(0xffffff, { map: nome }), 'mesa', B, 0.95, -1.62, 0.004); k.rotation.x = -0.25; }
for (let i = 0; i < 7; i++) { const x = B - 0.6 + i * 0.2, cor = [0xd4202e, 0x1d4bb0, 0xf2f2f2, 0x222222, 0xf5c518, 0x2a9a4a, 0xd4202e][i];
  const h = m(new THREE.CylinderGeometry(0.012, 0.012, 0.32, 6), mat(0x202020), 'mesa', x, 0.98, -1.85, 0);
  h.rotation.x = 0.35; const c = m(new THREE.CylinderGeometry(0.03, 0.025, 0.12, 10), mat(0x1a1a1a, { roughness: 0.3 }), 'mesa', x, 1.15, -1.78, 0.003); c.rotation.x = 0.35;
  m(new THREE.BoxGeometry(0.07, 0.07, 0.03), mat(cor), 'mesa', x, 1.07, -1.79, 0.003); }
for (const x of [-1.3, 1.3]) { m(new THREE.CylinderGeometry(0.035, 0.035, 0.22, 12), mat(0x9fd0ff, { transparent: true, opacity: 0.7, roughness: 0.1 }), 'mesa', B + x, 0.93, -2.1, 0.004); m(new THREE.CylinderGeometry(0.04, 0.04, 0.12, 12), mat(0xffffff, { transparent: true, opacity: 0.4 }), 'mesa', B + x + 0.15, 0.88, -2.05, 0.004); }
// cadeira do Neymar (atrás da mesa) e cadeiras dos repórteres
m(rbox(0.55, 0.08, 0.5, 0.03), mat(0x111111), sala, B, 0.48, -2.65, 0.008); m(rbox(0.5, 0.7, 0.07, 0.03), mat(0x111111), sala, B, 0.9, -2.9, 0.008);
for (let r = 0; r < 4; r++) for (let k = 0; k < 7; k++) { const x = B - 4.2 + k * 1.4 + (r % 2) * 0.3, z = 1.2 + r * 1.2;
  m(rbox(0.48, 0.06, 0.45, 0.02), mat(0x3a3e4a), sala, x, 0.46, z, 0.006); m(rbox(0.46, 0.45, 0.05, 0.02), mat(0x3a3e4a), sala, x, 0.72, z + 0.22, 0.006);
  for (const [dx, dz] of [[-0.2, -0.18], [0.2, -0.18], [-0.2, 0.18], [0.2, 0.18]]) m(new THREE.CylinderGeometry(0.012, 0.012, 0.45, 6), mat(0x888888, { metalness: 0.8 }), sala, x + dx, 0.22, z + dz, 0); }
// tripés com câmeras no fundo da sala
for (const x of [-3.5, -1.2, 1.2, 3.5]) { for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; const p = m(new THREE.CylinderGeometry(0.015, 0.015, 1.5, 6), mat(0x222222), sala, B + x + Math.cos(a) * 0.25, 0.7, 5.5 + Math.sin(a) * 0.25, 0); p.rotation.set(Math.sin(a) * 0.3, 0, -Math.cos(a) * 0.3); }
  m(rbox(0.35, 0.28, 0.55, 0.05), mat(0x1a1a1a, { roughness: 0.35 }), sala, B + x, 1.55, 5.5, 0.006); m(new THREE.CylinderGeometry(0.09, 0.11, 0.25, 14).rotateX(Math.PI / 2), mat(0x0a0a0a, { roughness: 0.2 }), sala, B + x, 1.55, 5.1, 0.004); }
// luz de coletiva: dois softbox frontais + contra azul
for (const x of [-2.5, 2.5]) { const sp = new THREE.SpotLight(0xfff6ea, 60, 0, 0.7, 0.8, 2); sp.position.set(B + x, 3.6, 3); sp.target.position.set(B, 1, -2.5); sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sp.shadow.radius = 6; S.add(sp, sp.target);
  m(new THREE.BoxGeometry(0.8, 0.6, 0.1), luzMat(0xfffaf0), sala, B + x, 3.6, 3.2, 0, false); }
ponto(0x5a80ff, 12, B, 3.6, -3.8, false, 8);
const flashSala = new THREE.PointLight(0xffffff, 0, 12, 2); flashSala.position.set(B + 1, 2, 3); S.add(flashSala);
aoQuadro(j => { const t = j.confete ?? 0;
  for (const [k, d] of cf) { const y = d.y0 - t * d.v * 3; k.visible = t > 0 && y > 0.62; k.position.set(d.x + Math.sin(t * 6 + d.r) * 0.4, Math.max(0.62, y), d.z); k.rotation.set(t * 5 + d.r, t * 3 + d.r, 0); }
  const fl = j.flash ?? 0; flashes.forEach((f, i) => { f.visible = ((i * 7919 + Math.floor(fl * 37)) % 9) < 2 && fl > 0; });
  flashSala.intensity = fl > 0 && (Math.floor(fl * 23) % 4 === 0) ? 25 : 0; });
pronto();
