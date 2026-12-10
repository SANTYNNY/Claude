/* Base comum dos cenários 3D da v3 (mesmo padrão da sala3d): renderizador, materiais, contorno de desenho,
   texturas pintadas em canvas e a API window.quadro(job) → {bg, fg, ancoras}.
   Os personagens NÃO entram aqui: são recortes 2D colados depois (ep3.py), nas âncoras projetadas. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { desenho2D } from './desenho2d.js';
export { THREE };
export const W = 1920, H = 1080, OL = 0x3a281e;
export const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true });
R.setPixelRatio(1); R.setSize(W, H); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.1; R.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(R.domElement);
export const S = new THREE.Scene();
const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
export const cam = new THREE.PerspectiveCamera(40, W / H, 0.05, 2000);
const GR = {}; export function grupo(n) { if (!GR[n]) { GR[n] = new THREE.Group(); GR[n].name = n; S.add(GR[n]); } return GR[n]; }
let sd = 11; export const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
export function semente(v) { sd = v; }
export function cv(w, h, fn, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; }
export function mat(c, o = {}) { return new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.7, metalness: 0, envMapIntensity: 0.35 }, o)); }
export function luzMat(c) { return new THREE.MeshBasicMaterial({ color: c, toneMapped: false }); }
export const OURO = mat(0xd9a640, { metalness: 1, roughness: 0.28, envMapIntensity: 1.2 });
/* contorno de desenho: casca invertida empurrada pela normal (traço castanho, como no cenário 2D) */
function contorno(esp) { const mc = new THREE.MeshBasicMaterial({ color: OL, side: THREE.BackSide });
  mc.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', `vec3 transformed = position + normal * ${esp.toFixed(4)};`); }; return mc; }
const MC = {}; 
export function m(geo, mt, g, x = 0, y = 0, z = 0, cont = 0.011, sombra = true) {
  const me = new THREE.Mesh(geo, mt); me.position.set(x, y, z); me.castShadow = sombra; me.receiveShadow = true; grupo(g).add(me);
  if (cont) { MC[cont] = MC[cont] || contorno(cont); me.add(new THREE.Mesh(geo, MC[cont])); }
  return me; }
export function rbox(w, h, d, r) {
  r = Math.min(r, w / 2 - 0.001, h / 2 - 0.001, d / 2 - 0.001); const s = new THREE.Shape(), x = -w / 2 + r, y = -h / 2 + r, ww = w - 2 * r, hh = h - 2 * r;
  s.moveTo(x, y - r); s.lineTo(x + ww, y - r); s.quadraticCurveTo(x + ww + r, y - r, x + ww + r, y); s.lineTo(x + ww + r, y + hh);
  s.quadraticCurveTo(x + ww + r, y + hh + r, x + ww, y + hh + r); s.lineTo(x, y + hh + r); s.quadraticCurveTo(x - r, y + hh + r, x - r, y + hh);
  s.lineTo(x - r, y); s.quadraticCurveTo(x - r, y - r, x, y - r);
  const g = new THREE.ExtrudeGeometry(s, { depth: Math.max(0.0001, d - 2 * r), bevelEnabled: true, bevelThickness: r, bevelSize: r * 0.98, bevelSegments: 6, curveSegments: 8 });
  g.translate(0, 0, -(d - 2 * r) / 2); return g; }
export function ponto(c, i, x, y, z, sombra = false, dist = 0) { const l = new THREE.PointLight(c, i, dist, 2); l.position.set(x, y, z); l.castShadow = sombra;
  if (sombra) { l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.002; l.shadow.radius = 6; } S.add(l); return l; }
export function sol(c, i, pos, alvo, area = 30, mapa = 2048) { const l = new THREE.DirectionalLight(c, i); l.position.set(...pos); l.target.position.set(...alvo); S.add(l, l.target);
  l.castShadow = true; Object.assign(l.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: 0.5, far: 400 }); l.shadow.mapSize.set(mapa, mapa); l.shadow.bias = -0.0005; l.shadow.normalBias = 0.02; l.shadow.radius = 4; return l; }
/* texturas comuns, pintadas à mão em canvas (traço e manchas, nada de foto) */
export function texRuido(base, mancha, n = 4000, tam = 3, a = 0.06, rep) { return cv(512, 512, (c, w, h) => { c.fillStyle = base; c.fillRect(0, 0, w, h);
  for (let i = 0; i < n; i++) { c.fillStyle = mancha.replace('A', (rr() * a).toFixed(3)); c.fillRect(rr() * w, rr() * h, tam, tam); } }, rep); }
export function texGrama(rep = [8, 8], faixas = 8) { return cv(1024, 1024, (c, w, h) => {
  for (let i = 0; i < faixas; i++) { c.fillStyle = i % 2 ? '#3d8a3a' : '#4a9a44'; c.fillRect(0, i * h / faixas, w, h / faixas); }
  for (let i = 0; i < 26000; i++) { const x = rr() * w, y = rr() * h; c.strokeStyle = rr() < 0.5 ? 'rgba(30,80,30,0.35)' : 'rgba(120,190,100,0.25)'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rr() - 0.5) * 3, y - 4 - rr() * 4); c.stroke(); } }, rep); }
export function texMadeira(cor = [120, 76, 44], rep, tabuas = 6, vert = true) { return cv(512, 512, (c, w, h) => {
  for (let i = 0; i < tabuas; i++) { const k = rr(); c.fillStyle = `rgb(${cor[0] + k * 24},${cor[1] + k * 16},${cor[2] + k * 10})`;
    if (vert) c.fillRect(i * w / tabuas, 0, w / tabuas, h); else c.fillRect(0, i * h / tabuas, w, h / tabuas);
    c.strokeStyle = 'rgba(40,24,14,0.34)'; c.lineWidth = 3;                     // veio grosso: sobrevive ao filtro de pintura do modo 2D
    for (let q = 0; q < 4; q++) { c.beginPath(); if (vert) { const x = i * w / tabuas + rr() * w / tabuas; c.moveTo(x, 0); c.bezierCurveTo(x + 8, h * 0.3, x - 8, h * 0.6, x + 3, h); }
      else { const y = i * h / tabuas + rr() * h / tabuas; c.moveTo(0, y); c.bezierCurveTo(w * 0.3, y + 6, w * 0.6, y - 6, w, y + 2); } c.stroke(); }
    if (rr() < 0.7) { c.fillStyle = 'rgba(40,24,14,0.3)'; const nx = vert ? i * w / tabuas + (0.3 + rr() * 0.4) * w / tabuas : rr() * w, ny = vert ? rr() * h : i * h / tabuas + (0.3 + rr() * 0.4) * h / tabuas;
      c.beginPath(); c.ellipse(nx, ny, vert ? 6 : 14, vert ? 14 : 6, 0, 0, 7); c.fill(); }                          // nó da madeira
    c.fillStyle = 'rgba(40,24,14,0.7)'; if (vert) c.fillRect(i * w / tabuas, 0, 4, h); else c.fillRect(0, i * h / tabuas, w, 4); } }, rep); }
/* piso de pedra em dois tons com junta grossa (padrão desenhado, legível depois do filtro de pintura) */
export function texPiso(a, b, junta, n = 6, rep) { return cv(512, 512, (c, w, h) => { const t = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { c.fillStyle = (i + j) % 2 ? a : b; c.fillRect(i * t, j * t, t, t);
    c.fillStyle = 'rgba(255,255,255,0.10)'; c.fillRect(i * t + 6, j * t + 6, t * 0.5, 5); }
  c.strokeStyle = junta; c.lineWidth = 6; for (let i = 0; i <= n; i++) { c.beginPath(); c.moveTo(i * t, 0); c.lineTo(i * t, h); c.stroke(); c.beginPath(); c.moveTo(0, i * t); c.lineTo(w, i * t); c.stroke(); } }, rep); }
/* couro capitonê: gomos verticais em dois tons e costura grossa */
export function texCouro(base, escuro, costura, gomos = 6, rep) { return cv(512, 512, (c, w, h) => { c.fillStyle = base; c.fillRect(0, 0, w, h); const t = w / gomos;
  for (let i = 0; i < gomos; i++) { c.fillStyle = escuro; c.fillRect(i * t, 0, t * 0.22, h); c.fillStyle = 'rgba(255,255,255,0.06)'; c.fillRect(i * t + t * 0.45, 0, t * 0.12, h); }
  c.strokeStyle = costura; c.lineWidth = 4; c.setLineDash([14, 10]); for (let i = 0; i <= gomos; i++) { c.beginPath(); c.moveTo(i * t + t * 0.24, 0); c.lineTo(i * t + t * 0.24, h); c.stroke(); } }, rep); }
export function texLadrilho(base, junta, n = 8, rep) { return cv(512, 512, (c, w, h) => { c.fillStyle = base; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 2500; i++) { c.fillStyle = `rgba(0,0,0,${rr() * 0.05})`; c.fillRect(rr() * w, rr() * h, 3, 3); }
  c.strokeStyle = junta; c.lineWidth = 3; for (let i = 0; i <= n; i++) { c.beginPath(); c.moveTo(i * w / n, 0); c.lineTo(i * w / n, h); c.stroke(); c.beginPath(); c.moveTo(0, i * h / n); c.lineTo(w, i * h / n); c.stroke(); } }, rep); }
export function texTexto(w, h, fn) { return cv(w, h, fn); }
/* API: cada cenário registra atualiza(job) para luzes/telões que mudam por quadro */
let FUNDO = new THREE.Color('#0b0d1e'); export function fundo(c) { FUNDO = c instanceof THREE.Color ? c : new THREE.Color(c); S.background = FUNDO; }
let ATUALIZA = () => {}; export function aoQuadro(fn) { ATUALIZA = fn; }
function proj(p) { const v = new THREE.Vector3(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; }
window.quadro = (job) => {
  cam.position.set(...job.cam); cam.fov = job.fov; cam.updateProjectionMatrix(); cam.lookAt(...job.alvo);
  if (job.rolo) cam.rotateZ(job.rolo);
  ATUALIZA(job);
  for (const g of Object.values(GR)) g.visible = !(job.esconde || []).includes(g.name); S.background = FUNDO;
  rend(); const bg = R.domElement.toDataURL('image/png');
  let fg = null;
  if (job.fg && job.fg.length) {
    for (const [n, g] of Object.entries(GR)) g.visible = job.fg.includes(n);
    const soltos = S.children.filter(o => (o.isMesh || o.isSprite || o.isPoints) && !Object.values(GR).includes(o)); soltos.forEach(o => o.visible = false);
    S.background = null; R.setClearColor(0x000000, 0); rend(); fg = R.domElement.toDataURL('image/png');
    for (const g of Object.values(GR)) g.visible = true; S.background = FUNDO;
    soltos.forEach(o => o.visible = true);
  }
  const anc = {};
  for (const [n, a] of Object.entries(job.ancoras || {})) {
    const [x, y, z, h] = a, b = proj([x, y, z]), t = proj([x, y + h, z]);
    const d = cam.position.distanceTo(new THREE.Vector3(x, y, z)), fr = new THREE.Vector3(x, y, z).sub(cam.position).dot(cam.getWorldDirection(new THREE.Vector3()));
    anc[n] = { x: b[0], y: b[1], h: Math.hypot(t[0] - b[0], t[1] - b[1]), dist: d, frente: fr > 0.2 };
  }
  return { bg, fg, ancoras: anc, cam: { pos: job.cam, alvo: job.alvo, fov: job.fov } };
};
/* estilo do cenário: '2d' (padrão, desenho chapado com traço) ou '3d' (render realista da v3) — ?estilo=3d na URL */
const ESTILO = new URLSearchParams(location.search).get('estilo') || '2d';
let D2 = null; function rend() { if (D2) D2.render(); else R.render(S, cam); }
export function pronto(op = {}) { setTimeout(() => { if (ESTILO === '2d') D2 = desenho2D(THREE, R, S, cam, W, H, op); window.pronto = true; }, 300); }
