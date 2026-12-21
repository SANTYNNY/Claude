// Renderiza quadro a quadro: t = quadro/30 (tempo exato, sem relógio real).
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.env.FRAMES || '/tmp/claude-0/s/323875483650/scratchpad/frames';
const TOTAL = Math.round(59.7 * 30), WORKERS = 4;
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  await Promise.all([...Array(WORKERS).keys()].map(async w => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', e => console.log('ERR', e.message));
    await p.goto('file://' + __dirname + '/index.html');
    await p.evaluate(() => document.fonts.ready);
    for (let f = w; f < TOTAL; f += WORKERS) {
      await p.evaluate(t => render(t), f / 30);
      await p.screenshot({ path: `${OUT}/${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
  }));
  await b.close();
})();
