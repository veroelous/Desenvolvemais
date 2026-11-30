#!/usr/bin/env node
// Gera os PNGs (1080x1440) de um carrossel D+.
// Uso: node carrosseis/gerar.js carrosseis/<pasta> [arquivo.html]  (padrão: carrossel.html)
// Saída: <pasta>/png/slide-01.png, slide-02.png, ...
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

(async () => {
  const pasta = path.resolve(process.argv[2] || '.');
  const html = path.join(pasta, process.argv[3] || 'carrossel.html');
  if (!fs.existsSync(html)) { console.error('Não achei', html); process.exit(1); }
  const saida = path.join(pasta, 'png');
  fs.mkdirSync(saida, { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1600 }, deviceScaleFactor: 1 });
  await page.goto('file://' + html);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForLoadState('networkidle');

  const slides = await page.$$('.slide');
  for (let i = 0; i < slides.length; i++) {
    const nome = `slide-${String(i + 1).padStart(2, '0')}.png`;
    await slides[i].screenshot({ path: path.join(saida, nome) });
    console.log('ok', nome);
  }
  await browser.close();
})();
