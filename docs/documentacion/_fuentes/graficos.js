// Exporta como imagen (../diagramas/*.png) los diseños gráficos de graficos/*.html
// (FODA y mapa de empatía), que luego se insertan en sus documentos.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.join(__dirname, 'graficos');
  const browser = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const page = await browser.newPage({ deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const size = await page.evaluate(() => { const b = document.body.getBoundingClientRect(); return { w: Math.ceil(b.width), h: Math.ceil(b.height) }; });
    await page.setViewportSize({ width: size.w, height: size.h });
    const out = path.join(__dirname, '..', 'diagramas', f.replace(/\.html$/, '.png'));
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width: size.w, height: size.h } });
    console.log('PNG:', path.basename(out));
    await page.close();
  }
  await browser.close();
})();
