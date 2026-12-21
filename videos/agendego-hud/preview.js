const { chromium } = require('playwright');
(async () => {
  const ts = process.argv.slice(2).map(Number);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + __dirname + '/index.html');
  await p.evaluate(() => document.fonts.ready);
  for (const t of ts) { await p.evaluate(t => render(t), t); await p.waitForTimeout(30);
    await p.screenshot({ path: `/tmp/claude-0/s/323875483650/scratchpad/pv_${t}.jpg`, type: 'jpeg', quality: 80 }); }
  await b.close();
})();
