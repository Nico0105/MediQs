// Convierte cada HTML de ./html en PDF (../<nombre>.pdf) con Chromium.
// Uso: node render.js [filtro]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.join(__dirname, 'html');
  const filter = process.argv[2] || '';
  const browser = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html') && f.includes(filter))) {
    const page = await browser.newPage({ deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const meta = await page.evaluate(() => ({ header: document.body.dataset.header || '' }));
    const out = path.join(__dirname, '..', f.replace(/\.html$/, '.pdf'));
    const opts = { path: out, preferCSSPageSize: true, printBackground: true };
    if (meta.header) {
      opts.displayHeaderFooter = true;
      opts.headerTemplate = `<div style="width:100%;font-family:Carlito,Calibri,sans-serif;font-size:8.5px;color:#555;padding:0 0.95in;display:flex;"><div style="width:52%;border-bottom:0.5px solid #999;padding-bottom:3px">${meta.header}</div><div style="flex:1;border-bottom:0.5px solid #999;padding-bottom:3px">Página <span class="pageNumber" style="font-size:11px"></span></div></div>`;
      opts.footerTemplate = '<span></span>';
    }
    const shot = await page.$('#shot');
    if (shot) {
      const name = await shot.getAttribute('data-shot');
      await page.setViewportSize({ width: 1500, height: 900 });
      await shot.screenshot({ path: path.join(__dirname, '..', 'diagramas', name + '.png'), scale: 'device' });
    }
    await page.pdf(opts);
    console.log('PDF:', path.basename(out));
    await page.close();
  }
  await browser.close();
})();
