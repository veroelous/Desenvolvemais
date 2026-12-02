const { chromium } = require('playwright');
const fs = require('fs');
const S = process.argv[2];
const WK = process.argv[3] || 'work2';
const A = JSON.parse(fs.readFileSync(S + '/' + WK + '/assets.json'));
const F = S + '/fonts2';
const ICONS = {
 person:'<circle cx="24" cy="16" r="7"/><path d="M10 41c0-8 6-13 14-13s14 5 14 13"/>',
 house:'<path d="M7 23 24 8l17 15"/><path d="M12 20v20h24V20"/><path d="M20 40V28h8v12"/>',
 heart:'<path d="M24 40C9 29 8 20 14 15c4-3 8-1 10 3 2-4 6-6 10-3 6 5 5 14-10 25z"/>',
 family:'<circle cx="24" cy="15" r="5"/><circle cx="11" cy="21" r="4"/><circle cx="37" cy="21" r="4"/><path d="M14 40c0-7 4-12 10-12s10 5 10 12"/><path d="M3 37c0-5 3-8 8-8"/><path d="M45 37c0-5-3-8-8-8"/>',
 train:'<rect x="10" y="8" width="28" height="26" rx="6"/><rect x="15" y="14" width="8" height="8" rx="1"/><rect x="25" y="14" width="8" height="8" rx="1"/><path d="M10 28h28"/><circle cx="17" cy="38" r="2.5"/><circle cx="31" cy="38" r="2.5"/><path d="M5 44h38"/>',
 stairs:'<path d="M7 41h11V31h10V21h10V10"/><path d="M33 10h5v5"/>',
 mountain:'<path d="M4 41 18 14l9 14 6-8 11 21z"/>',
 flame:'<path d="M24 5c2 9 10 12 10 23 0 7-5 13-10 13s-10-5-10-12c0-5 3-8 5-11 1 4 3 5 4 4 1-4-1-10 1-17z"/>',
 book:'<path d="M24 14c-6-4-13-4-18-2v25c5-2 12-2 18 2 6-4 13-4 18-2V12c-5-2-12-2-18 2z"/><path d="M24 14v25"/>',
 shield:'<path d="M24 6l14 5v12c0 9-6 15-14 19-8-4-14-10-14-19V11z"/>',
 chat:'<path d="M8 10h32v22H22l-8 7v-7H8z"/>',
 star:'<path d="M24 6l5.2 11 12 1.6-8.8 8.3 2.2 11.9L24 32.2 13.4 38.8l2.2-11.9L6.8 18.6l12-1.6z"/>',
 pencil:'<path d="M8 40l3-10L32 9l7 7-21 21z"/><path d="M29 12l7 7"/>',
 sun:'<circle cx="24" cy="24" r="7"/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11 11l4 4M33 33l4 4M37 11l-4 4M15 33l-4 4"/>',
 people2:'<circle cx="17" cy="16" r="5"/><circle cx="34" cy="22" r="4"/><path d="M7 41c0-7 4-12 10-12s10 5 10 12"/><path d="M26 41c0-5 3-9 8-9s8 4 8 9"/>'
};
const BASE = `
@font-face{font-family:'ArchivoX';font-weight:800;src:url('file://${F}/archivo-latin-800-normal.ttf')}
@font-face{font-family:'ArchivoX';font-weight:700;src:url('file://${F}/archivo-latin-700-normal.ttf')}
@font-face{font-family:'SerifX';font-style:italic;font-weight:400;src:url('file://${F}/source-serif-4-latin-400-italic.ttf')}
@font-face{font-family:'SerifX';font-style:normal;font-weight:600;src:url('file://${F}/source-serif-4-latin-600-normal.ttf')}
html,body{margin:0;padding:0;background:transparent;width:1920px;height:1080px;overflow:hidden}`;
const pad = n => String(n).padStart(2, '0');
function lt(i, c) {
  return `<style>${BASE}</style>
<div style="position:absolute;left:96px;top:72px;display:flex;align-items:stretch;filter:drop-shadow(0 6px 18px rgba(0,0,0,.35))">
 <div style="width:7px;background:#A86B45"></div>
 <div style="background:rgba(23,63,66,.95);padding:20px 34px 20px 26px;display:flex;align-items:center;gap:24px">
  <svg width="54" height="54" viewBox="0 0 48 48" fill="none" stroke="#F3EFE6" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${ICONS[c.icon]}</svg>
  <div>
   <div style="font:700 21px ArchivoX;letter-spacing:.22em;color:#D08A5C">CAPÍTULO ${pad(i + 1)}</div>
   <div style="font:800 36px/1.18 ArchivoX;color:#F3EFE6;letter-spacing:.01em;margin-top:6px;text-transform:uppercase;max-width:470px">${c.title}</div>
  </div>
 </div></div>`;
}
function quote(q) {
  return `<style>${BASE}</style>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(27,28,26,.80) 0%,rgba(27,28,26,.58) 26%,rgba(27,28,26,0) 44%)"></div>
<div style="position:absolute;left:104px;top:290px;width:500px">
 <div style="font:600 170px/0.8 SerifX;color:#A86B45;height:90px">“</div>
 <div style="font:italic 400 47px/1.3 SerifX;color:#F3EFE6;margin-top:6px">${q.text}</div>
 <div style="width:64px;height:3px;background:#A86B45;margin:28px 0 14px"></div>
 <div style="font:700 22px ArchivoX;letter-spacing:.24em;color:#B5AEA3">ESTER</div>
</div>`;
}
const CARD = `<style>${BASE}</style><div style="position:absolute;inset:0;background:radial-gradient(ellipse 62% 70% at 50% 46%,#1f3a3b 0%,#1A1C1B 72%)"></div>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const out = S + '/' + WK + '/gfx';
  async function shot(html, name, transparent) {
    fs.writeFileSync(out + '/tmp.html', `<html><body>${html}</body></html>`);
    await p.goto('file://' + out + '/tmp.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: out + '/' + name, omitBackground: transparent });
  }
  for (let i = 0; i < A.chapters.length; i++) await shot(lt(i, A.chapters[i]), `lt_${pad(i)}.png`, true);
  for (let i = 0; i < A.quotes.length; i++) await shot(quote(A.quotes[i]), `q_${pad(i)}.png`, true);
  await shot(CARD, 'card_bg.png', false);
  await b.close();
  console.log('ok');
})();
