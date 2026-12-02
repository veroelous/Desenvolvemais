const { chromium } = require('playwright');
const fs = require('fs');
const [S, SPEC, OUT] = process.argv.slice(2);
const F = S + '/fonts2';
const clips = JSON.parse(fs.readFileSync(SPEC));
const BASE = `
@font-face{font-family:'ArchivoX';font-weight:800;src:url('file://${F}/archivo-latin-800-normal.ttf')}
@font-face{font-family:'ArchivoX';font-weight:700;src:url('file://${F}/archivo-latin-700-normal.ttf')}
html,body{margin:0;padding:0;background:transparent;width:1920px;height:1080px;overflow:hidden}`;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function hl(c) {
  return `<style>${BASE}</style>
<div style="position:absolute;left:96px;top:72px;display:flex;align-items:stretch;filter:drop-shadow(0 6px 18px rgba(0,0,0,.38))">
 <div style="width:8px;background:#A86B45"></div>
 <div style="background:rgba(23,63,66,.96);padding:22px 36px 24px 28px;max-width:650px">
  <div style="font:700 20px ArchivoX;letter-spacing:.22em;color:#D08A5C">A HISTÓRIA DA ESTER · PARTE ${c.part}</div>
  <div style="font:800 46px/1.12 ArchivoX;color:#F3EFE6;margin-top:10px;text-transform:uppercase">${esc(c.title)}</div>
 </div></div>`;
}
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const c of clips) {
    fs.writeFileSync(OUT + '/tmp.html', `<html><body>${hl(c)}</body></html>`);
    await p.goto('file://' + OUT + '/tmp.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(120);
    await p.screenshot({ path: `${OUT}/hl_${c.id}.png`, omitBackground: true });
  }
  await b.close(); console.log('ok');
})();
