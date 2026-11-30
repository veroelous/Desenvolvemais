// Arte de post único (1080x1350) na identidade D+ (ver carrosseis/README.md).
// Uso: node gerar_post_dmais.js lote.json [saida_prefixo]
// lote.json: { "prefixo": "...", "posts": [ {kicker, titulo, frase, tema} ] }
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const pref = process.argv[3] || cfg.prefixo;
const MODELO = path.resolve(__dirname, '../../carrosseis/modelo');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const html = (p, n, tot) => `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="dmais.css">
<style>
html,body{background:#ECECEA}
.post{width:1080px;height:1350px;background:var(--papel);padding:64px var(--margem) 66px;display:flex;flex-direction:column}
.titulo{font-size:${p.titulo.length>34?66:78}px;margin-top:54px}
.bloco{margin-top:48px;background:var(--tinta);color:#fff;border-radius:var(--raio);padding:64px 60px;flex:1 1 auto;display:flex;flex-direction:column;justify-content:center}
.bloco .q{font-size:${p.frase.length>70?50:60}px;font-weight:800;letter-spacing:-0.03em;line-height:1.12}
.bloco .q::before{content:"";display:block;width:64px;height:8px;background:var(--acento);margin-bottom:36px;border-radius:4px}
.assin{margin-top:auto;padding-top:34px;display:flex;justify-content:space-between;align-items:flex-end;font-size:24px;color:var(--suave)}
.assin strong{display:block;color:var(--tinta);font-size:30px;font-weight:700}
</style></head><body><div class="post">
<div class="topo"><div class="esq"><img class="logo-mini" src="marca/circulo.png" style="height:40px"><span>Desenvolve Mais</span><span class="div"></span><span>${esc(p.tema)}</span></div></div>
<div class="titulo"><div class="kicker" style="margin-bottom:22px">${esc(p.kicker)}</div>${esc(p.titulo)}</div>
<div class="bloco"><div class="q">${esc(p.frase)}</div></div>
<div class="assin"><div><strong>Manoel Gonçalves</strong>Desenvolve Mais</div><div style="text-align:right">Da vida no automático<br>para uma vida com direção</div></div>
</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const tmp = path.join(MODELO, '_tmp_post.html');
  for (const [i, p] of cfg.posts.entries()) {
    fs.writeFileSync(tmp, html(p, i + 1, cfg.posts.length));
    await pg.goto('file://' + tmp, { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(__dirname, `${pref}-${i + 1}.png`), clip: { x: 0, y: 0, width: 1080, height: 1350 } });
  }
  fs.unlinkSync(tmp); await b.close();
})();
