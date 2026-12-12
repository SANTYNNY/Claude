// Render quadro a quadro: node build/render.js [inicio fim] [--teste k1,k2,...]
// Lê build/out/cortado.mp4, desenha cada quadro em index.html e grava build/out/final.mp4 com a voz.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), OUT = path.join(__dirname, 'out');
const TL = JSON.parse(fs.readFileSync(path.join(__dirname, 'timeline.json'), 'utf8'));
const FPS = 30, N = TL.frames, NV = TL.vid_frames;

function jpegStream(proc, onFrame) { // separa JPEGs de um fluxo mjpeg
  let buf = Buffer.alloc(0);
  proc.stdout.on('data', d => {
    buf = Buffer.concat([buf, d]);
    for (;;) {
      const s = buf.indexOf(Buffer.from([0xff, 0xd8])); if (s < 0) break;
      const e = buf.indexOf(Buffer.from([0xff, 0xd9]), s + 2); if (e < 0) break;
      onFrame(buf.subarray(s, e + 2)); buf = buf.subarray(e + 2);
    }
  });
}
async function newPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('console', m => { if (m.type() === 'error') console.error('[pagina]', m.text()); });
  await page.goto('file://' + path.join(ROOT, 'index.html'));
  await page.evaluate(tl => window.setup(tl), TL);
  return page;
}
async function worker(browser, a, b, file) {
  const page = await newPage(browser);
  const dec = spawn('ffmpeg', ['-v', 'error', '-ss', (a / FPS).toFixed(4), '-i', path.join(OUT, 'cortado.mp4'),
    '-frames:v', String(Math.max(0, Math.min(b, NV) - a)), '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '3', '-']);
  const enc = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', String(FPS), file]);
  const q = []; let done = false, wake = null;
  jpegStream(dec, f => { q.push(f); if (wake) { wake(); wake = null; } });
  dec.on('close', () => { done = true; if (wake) { wake(); wake = null; } });
  let k = a;
  while (k < b) {
    if (k >= NV) { await page.evaluate(k => window.frame(k, null), k); enc.stdin.write(await page.screenshot({ type: 'jpeg', quality: 94 })); k++; continue; }
    if (!q.length) { if (done) break; await new Promise(r => wake = r); continue; }
    const f = q.shift();
    await page.evaluate(([k, s]) => window.frame(k, s), [k, 'data:image/jpeg;base64,' + f.toString('base64')]);
    enc.stdin.write(await page.screenshot({ type: 'jpeg', quality: 94 }));
    if ((k - a) % 150 === 0) console.log(`  ${path.basename(file)}: quadro ${k}/${b}`);
    k++;
  }
  enc.stdin.end(); await new Promise(r => enc.on('close', r)); await page.close();
  if (k !== b) throw new Error(`faltaram quadros em ${file}: ${k} de ${b}`);
}
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const ti = process.argv.indexOf('--teste');
  if (ti > 0) { // quadros soltos para conferência
    const ks = process.argv[ti + 1].split(',').map(Number); const page = await newPage(browser);
    fs.mkdirSync(path.join(OUT, 'teste'), { recursive: true });
    for (const k of ks) {
      if (k >= NV) { await page.evaluate(k => window.frame(k, null), k); await page.screenshot({ path: path.join(OUT, 'teste', `q${String(k).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 85 }); continue; }
      const jpg = execFileSync('ffmpeg', ['-v', 'error', '-ss', (k / FPS).toFixed(4), '-i', path.join(OUT, 'cortado.mp4'), '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '3', '-']);
      await page.evaluate(([k, s]) => window.frame(k, s), [k, 'data:image/jpeg;base64,' + jpg.toString('base64')]);
      await page.screenshot({ path: path.join(OUT, 'teste', `q${String(k).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 85 });
    }
    await browser.close(); return;
  }
  const a0 = +(process.argv[2] || 0), b0 = +(process.argv[3] || N), W = 4;
  const step = Math.ceil((b0 - a0) / W), parts = [];
  for (let i = 0; i < W; i++) { const a = a0 + i * step, b = Math.min(b0, a + step); if (a < b) parts.push([a, b, path.join(OUT, `parte${i}.mp4`)]); }
  const t = Date.now();
  await Promise.all(parts.map(([a, b, f]) => worker(browser, a, b, f)));
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'lista.txt'), parts.map(p => `file '${p[2]}'`).join('\n'));
  const final = path.join(OUT, 'final.mp4');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(OUT, 'lista.txt'),
    '-ss', (a0 / FPS).toFixed(4), '-t', ((b0 - a0) / FPS).toFixed(4), '-i', path.join(OUT, 'mix.wav'),
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final]);
  console.log('pronto', final, ((Date.now() - t) / 1000).toFixed(0) + ' s');
})();
