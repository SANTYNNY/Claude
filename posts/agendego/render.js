const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/posts.html');
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['p1','p2','p3','p4','p5'])
    await p.locator('#' + id).screenshot({ path: `${__dirname}/post-${id.slice(1)}.png` });
  await b.close();
})();
