// Renderiza as placas 3D da sala (fundo + camada da frente) para cada quadro pedido em jobs.json.
// Uso: node render.js <cena> <jobs.json> <pasta_saida>
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const RAIZ = __dirname, CENA = process.argv[2], JOBS = process.argv[3], OUT = process.argv[4];
const TIPOS = { '.webp': 'image/webp', '.jpg': 'image/jpeg', '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const f = path.join(RAIZ, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(RAIZ) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TIPOS[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0);
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const jobs = JSON.parse(fs.readFileSync(JOBS, 'utf8'));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  p.on('pageerror', e => console.log('erro:', e.message));
  await p.goto(`http://localhost:${srv.address().port}/cena.html?c=${CENA}`);
  await p.waitForFunction(() => window.pronto && window.quadro, null, { timeout: 120000 });
  const anc = {}, t0 = Date.now();
  for (const [i, j] of jobs.entries()) {
    const r = await p.evaluate(j => window.quadro(j), j);
    fs.writeFileSync(path.join(OUT, `${j.id}_bg.png`), Buffer.from(r.bg.split(',')[1], 'base64'));
    if (r.fg) fs.writeFileSync(path.join(OUT, `${j.id}_fg.png`), Buffer.from(r.fg.split(',')[1], 'base64'));
    anc[j.id] = r.ancoras;
    if (i % 20 === 0) console.log(`${i + 1}/${jobs.length}  ${((Date.now() - t0) / 1000 / (i + 1)).toFixed(2)} s/quadro`);
  }
  const fa = path.join(OUT, 'ancoras.json'); const velho = fs.existsSync(fa) ? JSON.parse(fs.readFileSync(fa, 'utf8')) : {};
  fs.writeFileSync(fa, JSON.stringify(Object.assign(velho, anc)));   // mescla: render parcial não apaga âncoras dos outros quadros
  await b.close(); srv.close(); console.log('pronto', jobs.length);
})();
