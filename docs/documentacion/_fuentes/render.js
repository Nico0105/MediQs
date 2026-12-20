// Convierte cada HTML de ./html en PDF (../<nombre>.pdf) con Chromium.
// Encabezado y pie con el formato institucional Escuela Da Vinci (plantilla PL04).
// Uso: node render.js [filtro]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const logo = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(__dirname, 'recursos', 'logo_davinci.jpg')).toString('base64');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const header = (right) => `
<div style="width:100%;padding:0 0.95in 0 0.92in;font-family:Arial,'Liberation Sans',sans-serif;-webkit-print-color-adjust:exact;">
 <div style="display:flex;align-items:stretch;border:0.75pt solid #000;height:0.5in;">
  <div style="display:flex;align-items:center;flex:1;padding-left:3px;">
   <img src="${logo}" style="height:0.4in;margin-right:5px">
   <div style="font-family:'DejaVu Sans',Tahoma,sans-serif;font-size:7.2pt;line-height:1.25;color:#000"><b>Escuela Da Vinci</b><br>Carrera Analista de Sistemas</div>
  </div>
  <div style="width:42%;display:flex;align-items:center;font-family:'DejaVu Sans',sans-serif;font-size:7.2pt;line-height:1.25;color:#000"><div><b>${esc(right)}</b><br>Seminario de Sistemas</div></div>
 </div>
</div>`;
const footer = (form) => `
<div style="width:100%;padding:0 1in;font-family:Arial,'Liberation Sans',sans-serif;font-size:6.8pt;color:#000;-webkit-print-color-adjust:exact;">
 <div style="border-top:1.2pt solid #ffbcbc;padding-top:7px;display:flex;justify-content:space-between;"><span style="letter-spacing:0.3pt">Escuela Da Vinci - Analista de Sistemas</span><span>Página <span class="pageNumber"></span></span></div>
 <div style="margin-top:9px;letter-spacing:0.3pt">${esc(form)}</div>
</div>`;
(async () => {
  const dir = path.join(__dirname, 'html');
  const filter = process.argv[2] || '';
  const browser = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html') && f.includes(filter))) {
    const page = await browser.newPage({ deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const meta = await page.evaluate(() => ({ h: document.body.dataset.dvHeader || '', f: document.body.dataset.dvForm || '' }));
    const out = path.join(__dirname, '..', f.replace(/\.html$/, '.pdf'));
    const opts = { path: out, preferCSSPageSize: true, printBackground: true };
    if (meta.h) { opts.displayHeaderFooter = true; opts.headerTemplate = header(meta.h); opts.footerTemplate = footer(meta.f); }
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
