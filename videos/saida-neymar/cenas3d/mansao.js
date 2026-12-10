/* Mansão do Neymar em Castelldefels, à noite (v3, cena 4). Fachada moderna branca de dois andares com vidro iluminado,
   porta de madeira (centro x=0, plano z=0, abre para +z), campainha à direita, varanda em z 0..2,5, jardim, palmeiras,
   piscina à esquerda, portão e rua em z≈14, carro preto parado em x=6,z=15. Personagens na varanda: z≈1,2. */
import { THREE, S, grupo, cv, mat, luzMat, m, rbox, ponto, sol, rr, semente, texMadeira, texLadrilho, texRuido, texGrama, fundo, aoQuadro, pronto } from './base.js';
semente(41); fundo('#0d1430');
// céu noturno em degradê com estrelas
const ceu = cv(1024, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#060a22'); g.addColorStop(0.6, '#1a2350'); g.addColorStop(1, '#3a3560'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(255,255,255,${rr() * 0.8})`; c.fillRect(rr() * w, rr() * h * 0.6, 1.5, 1.5); } });
const cupula = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 16), new THREE.MeshBasicMaterial({ map: ceu, side: THREE.BackSide, fog: false })); S.add(cupula);
S.fog = new THREE.FogExp2(0x1a2040, 0.006);
// chão: grama, caminho de pedra, rua de asfalto, calçada
m(new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2), mat(0x5d7a68, { map: texGrama([30, 30], 10), roughness: 0.95 }), 'chao', 0, 0, 0, 0, false);
m(new THREE.BoxGeometry(2.2, 0.04, 12), mat(0xffffff, { map: texLadrilho('#cfc6b6', 'rgba(90,80,70,0.6)', 4, [1, 6]), roughness: 0.6 }), 'chao', 0, 0.02, 8, 0, false);
m(new THREE.BoxGeometry(120, 0.05, 8), mat(0xffffff, { map: texRuido('#2a2c30', 'rgba(200,200,200,A)', 9000, 2, 0.12, [30, 2]), roughness: 0.9 }), 'chao', 0, 0.025, 18, 0, false);
m(new THREE.BoxGeometry(120, 0.14, 2), mat(0xb0aca4, { roughness: 0.8 }), 'chao', 0, 0.07, 13.4, 0, false);
for (let x = -58; x < 60; x += 6) m(new THREE.BoxGeometry(3, 0.01, 0.18), luzMat(0xd8d2b0), 'chao', x, 0.06, 18, 0, false);
// casa: volumes brancos sobrepostos
const branco = mat(0xf0ece4, { roughness: 0.85, map: texRuido('#f0ece4', 'rgba(120,110,100,A)', 3000, 3, 0.08, [3, 2]) });
const pedra = mat(0xffffff, { map: texLadrilho('#7a6e62', 'rgba(40,32,26,0.7)', 6, [2, 2]), roughness: 0.9 });
m(new THREE.BoxGeometry(16, 3.6, 10), branco, 'casa', 0, 1.8, -5, 0.02);
m(new THREE.BoxGeometry(12, 3.2, 11), branco, 'casa', 2.5, 5.2, -5.2, 0.02);
m(new THREE.BoxGeometry(13, 0.25, 12.5), mat(0xe4e0d8), 'casa', 2.5, 6.9, -4.6, 0.02);   // laje do terraço em balanço
m(new THREE.BoxGeometry(17, 0.22, 3.2), mat(0xe4e0d8), 'casa', 0, 3.7, 1.1, 0.02);        // marquise sobre a varanda
for (const [x, y, w, h] of [[-1.26, 1.8, 1.08, 3.6], [1.26, 1.8, 1.08, 3.6], [0, 3.26, 1.44, 0.68]]) m(new THREE.BoxGeometry(w, h, 0.3), pedra, 'casa', x, y, 0.05, 0.015); // pedra em volta do vão da porta
for (const x of [-0.71, 0.71]) m(new THREE.BoxGeometry(0.02, 2.92, 0.3), mat(0x2a2420), 'casa', x, 1.46, 0.05, 0, false);
// vidraças iluminadas
const vidro = cv(256, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#ffd89a'); g.addColorStop(1, '#f5a85a'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.fillStyle = 'rgba(90,50,20,0.35)'; c.fillRect(w * 0.1, h * 0.55, w * 0.35, h * 0.45); c.fillRect(w * 0.6, h * 0.2, w * 0.08, h * 0.8); });
const vMat = new THREE.MeshBasicMaterial({ map: vidro, toneMapped: false });
for (const [x, y, w, h] of [[-5.2, 1.7, 4.6, 2.9], [5.4, 1.7, 4.4, 2.9], [0.5, 5.2, 9, 2.5]]) {
  m(new THREE.PlaneGeometry(w, h), vMat, 'casa', x, y, x === 0.5 ? 0.31 : 0.01, 0, false);
  for (let k = 0; k <= 3; k++) m(new THREE.BoxGeometry(0.07, h, 0.08), mat(0x222428, { metalness: 0.6, roughness: 0.4 }), 'casa', x - w / 2 + k * w / 3, y, x === 0.5 ? 0.34 : 0.05, 0.004); }
// porta de madeira dupla altura (pivô à esquerda; job.porta abre 0..1)
const pivo = new THREE.Group(); pivo.position.set(-0.7, 0, 0.22); grupo('casa').add(pivo);
const porta = new THREE.Mesh(new THREE.BoxGeometry(1.4, 2.9, 0.08), mat(0xffffff, { map: texMadeira([110, 64, 34], [1, 1], 7), roughness: 0.5 }));
porta.position.set(0.7, 1.45, 0); porta.castShadow = porta.receiveShadow = true; pivo.add(porta);
const pux = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.2, 0.06), mat(0x1a1a1c, { metalness: 1, roughness: 0.25 })); pux.position.set(1.25, 1.3, 0.08); pivo.add(pux);
m(new THREE.PlaneGeometry(1.42, 2.92), luzMat(0xffcf8a), 'casa', 0, 1.46, 0.01, 0, false);   // luz de dentro, aparece quando abre
// campainha com câmera, à direita da porta
m(rbox(0.12, 0.2, 0.05, 0.02), mat(0x1a1a1c, { metalness: 0.7, roughness: 0.3 }), 'casa', 1.05, 1.35, 0.23, 0);
const botao = m(new THREE.CylinderGeometry(0.022, 0.022, 0.02, 16).rotateX(Math.PI / 2), luzMat(0x6fd0ff), 'casa', 1.05, 1.31, 0.26, 0, false);
m(new THREE.CylinderGeometry(0.012, 0.012, 0.02, 12).rotateX(Math.PI / 2), luzMat(0x30303a), 'casa', 1.05, 1.41, 0.26, 0, false);
// número da casa
const num = cv(256, 128, (c, w, h) => { c.fillStyle = '#d9b27a'; c.font = 'bold 96px sans-serif'; c.textAlign = 'center'; c.fillText('11', w / 2, 100); });
m(new THREE.PlaneGeometry(0.45, 0.22), new THREE.MeshBasicMaterial({ map: num, transparent: true, toneMapped: false }), 'casa', -1.3, 2.4, 0.21, 0, false);
// arandelas
for (const x of [-1.55, 1.55]) { m(rbox(0.14, 0.4, 0.12, 0.03), mat(0x1a1a1c), 'casa', x, 2.1, 0.26, 0); m(new THREE.BoxGeometry(0.1, 0.3, 0.02), luzMat(0xffd28a), 'casa', x, 2.1, 0.33, 0, false); }
// varanda: piso de madeira, degraus, vasos
m(new THREE.BoxGeometry(8, 0.18, 2.6), mat(0xffffff, { map: texMadeira([140, 98, 62], [4, 1], 10, false), roughness: 0.6 }), 'casa', 0, 0.09, 1.3, 0.01);
for (let k = 0; k < 2; k++) m(new THREE.BoxGeometry(2.6, 0.09, 0.4), mat(0xd8d2c8), 'casa', 0, 0.045 + k * 0, 2.8 + k * 0.4 - 0.2, 0.006);
for (const x of [-2.6, 2.6]) { m(new THREE.CylinderGeometry(0.32, 0.26, 0.7, 18), mat(0x2a2a2e, { roughness: 0.5 }), 'casa', x, 0.53, 1.4, 0.008);
  for (let k = 0; k < 9; k++) { const f = m(new THREE.ConeGeometry(0.08, 1.1, 5), mat(0x2f7a3a), 'casa', x + (rr() - 0.5) * 0.3, 1.3, 1.4 + (rr() - 0.5) * 0.3, 0.006); f.rotation.set((rr() - 0.5) * 0.6, 0, (rr() - 0.5) * 0.6); } }
// piscina à esquerda com luz azul
m(new THREE.BoxGeometry(7, 0.2, 4.6), mat(0xe8e2d6), 'casa', -12, 0.1, 3, 0.01);
const agua = cv(256, 256, (c, w, h) => { c.fillStyle = '#2fb6e6'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 2;
  for (let i = 0; i < 40; i++) { c.beginPath(); const x = rr() * w, y = rr() * h; c.moveTo(x, y); c.quadraticCurveTo(x + 15, y - 8, x + 30, y); c.stroke(); } }, [2, 2]);
m(new THREE.PlaneGeometry(6.4, 4).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: agua, toneMapped: false, color: 0x9ae6ff }), 'casa', -12, 0.21, 3, 0, false);
ponto(0x40c8ff, 6, -12, 0.6, 3, false, 9);
// muro baixo, portão aberto e luminárias de jardim
for (const [x0, x1] of [[-30, -3], [3, 30]]) m(new THREE.BoxGeometry(x1 - x0, 1.1, 0.35), branco, 'muro', (x0 + x1) / 2, 0.55, 12.4, 0.012);
for (const x of [-3, 3]) m(new THREE.BoxGeometry(0.5, 1.8, 0.5), pedra, 'muro', x, 0.9, 12.4, 0.012);
for (const z of [4, 7, 10]) for (const x of [-1.5, 1.5]) { m(new THREE.CylinderGeometry(0.05, 0.05, 0.6, 10), mat(0x1a1a1c), 'jardim', x, 0.3, z, 0.004); m(new THREE.SphereGeometry(0.09, 12, 8), luzMat(0xffe0a8), 'jardim', x, 0.62, z, 0, false); ponto(0xffd6a0, 1.2, x, 0.5, z, false, 3); }
// palmeiras
function palmeira(x, z, h) { const g = grupo('jardim'); const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.22, h, 10), mat(0x7a5a3c, { roughness: 1 })); tr.position.set(x, h / 2, z); tr.rotation.z = (rr() - 0.5) * 0.12; tr.castShadow = true; g.add(tr);
  for (let k = 0; k < 9; k++) { const a = k / 9 * Math.PI * 2; const f = new THREE.Mesh(new THREE.ConeGeometry(0.35, 3, 4).scale(1, 1, 0.12), mat(0x2e6a34, { side: THREE.DoubleSide }));
    f.position.set(x + Math.cos(a) * 1.2, h - 0.2, z + Math.sin(a) * 1.2); f.rotation.set(Math.sin(a) * 1.15, 0, -Math.cos(a) * 1.15); f.castShadow = true; g.add(f); } }
for (const [x, z, h] of [[-7, 6, 7], [-16, 8, 8.5], [8.5, 7, 7.5], [15, 4, 8], [-20, -2, 9]]) palmeira(x, z, h);
// sebes
for (const x of [-5.5, -9, 6, 10]) { const s = m(rbox(3, 1, 1, 0.3), mat(0x2b5e30, { map: texRuido('#2b5e30', 'rgba(10,30,10,A)', 3000, 4, 0.5) }), 'jardim', x, 0.5, 11.3, 0.012); }
// carro preto parado na rua (sedã esportivo, sem marca)
const carro = grupo('carro'); const lata = mat(0x0c0d10, { metalness: 0.85, roughness: 0.22, envMapIntensity: 1.4 });
function c(geo, mt, x, y, z) { const k = new THREE.Mesh(geo, mt); k.position.set(x, y, z); k.castShadow = k.receiveShadow = true; carro.add(k); return k; }
c(rbox(4.7, 0.7, 1.9, 0.25), lata, 0, 0.6, 0); c(rbox(2.6, 0.55, 1.7, 0.3), lata, -0.2, 1.15, 0);
c(new THREE.BoxGeometry(2.4, 0.42, 1.72), mat(0x1c2433, { metalness: 0.9, roughness: 0.05 }), -0.2, 1.14, 0);
for (const [x, z] of [[-1.5, 0.9], [1.5, 0.9], [-1.5, -0.9], [1.5, -0.9]]) { const r = c(new THREE.CylinderGeometry(0.36, 0.36, 0.26, 24).rotateX(Math.PI / 2), mat(0x111111), x, 0.36, z); c(new THREE.CylinderGeometry(0.22, 0.22, 0.27, 16).rotateX(Math.PI / 2), mat(0x8a8c92, { metalness: 1, roughness: 0.3 }), x, 0.36, z); }
for (const z of [-0.7, 0.7]) { c(new THREE.BoxGeometry(0.05, 0.1, 0.4), luzMat(0xffffff), 2.36, 0.75, z); c(new THREE.BoxGeometry(0.05, 0.08, 0.45), luzMat(0xff2a2a), -2.36, 0.78, z); }
carro.position.set(6, 0.05, 15.8);
ponto(0xffffff, 3, 8.8, 0.7, 15.8, false, 6);
// postes de rua
for (const x of [-18, 0, 18]) { m(new THREE.CylinderGeometry(0.08, 0.1, 6, 10), mat(0x2a2a2e), 'rua', x, 3, 21.6, 0.006); m(new THREE.BoxGeometry(1.2, 0.12, 0.3), mat(0x2a2a2e), 'rua', x, 6, 21.1, 0.006);
  m(new THREE.BoxGeometry(0.6, 0.04, 0.2), luzMat(0xffe2b0), 'rua', x, 5.93, 20.8, 0, false); ponto(0xffd9a0, 20, x, 5.6, 20.6, false, 22); }
// vizinhança ao fundo: casas escuras com poucas janelas
for (let i = 0; i < 14; i++) { const x = -60 + i * 9 + rr() * 3, h = 3.5 + rr() * 3, zc = 31 + rr() * 4, w = 6 + rr() * 2;
  m(new THREE.BoxGeometry(w, h, 6), mat([0x6a6f8a, 0x7a6f68, 0x5e6a7a][i % 3], { roughness: 0.9 }), 'rua', x, h / 2, zc, 0.02);
  m(new THREE.BoxGeometry(w + 0.6, 0.2, 6.6), mat(0x3a3a48), 'rua', x, h + 0.1, zc, 0.01);
  for (let k = 0; k < 2; k++) if (rr() < 0.7) m(new THREE.PlaneGeometry(1.1, 0.9).rotateY(Math.PI), luzMat(rr() < 0.5 ? 0xffc670 : 0xffe0a0), 'rua', x - 1.5 + k * 3, h * 0.55, zc - 3.02, 0, false); }
// luz: lua fria + luz quente da varanda
S.add(new THREE.HemisphereLight(0x5a6aa8, 0x1a1a22, 0.75));
sol(0x9fb0ff, 1.4, [-40, 60, 50], [0, 0, 0], 30);
const sp = new THREE.SpotLight(0xffc888, 60, 0, 0.9, 0.6, 2); sp.position.set(0, 3.55, 1.6); sp.target.position.set(0, 0, 2.2); sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sp.shadow.radius = 5; S.add(sp, sp.target);
ponto(0xffc070, 5, 0, 1.5, -0.8, false, 6);
aoQuadro(j => { pivo.rotation.y = (j.porta ?? 0) * 1.5; botao.material.color.set((j.campainha ?? 0) > 0.5 ? 0xffffff : 0x6fd0ff); });
pronto();
