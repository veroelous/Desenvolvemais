// Desenha a Roda da Vida em SVG.
// Uso: <div class="roda" data-notas="7,4,6,8,3,5,2,6" data-rotulos="1" data-tema="claro|escuro"></div>
// data-notas vazio = roda em branco (só a grade).
(function () {
  const AREAS = ['Saúde','Família','Relacionamentos','Trabalho','Finanças','Desenvolvimento','Lazer','Propósito'];
  const NS = 'http://www.w3.org/2000/svg';
  function el(n, a) { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); return e; }
  function pt(cx, cy, r, ang) { return [cx + r * Math.cos(ang), cy + r * Math.sin(ang)]; }
  document.querySelectorAll('.roda').forEach(box => {
    const escuro = box.dataset.tema === 'escuro';
    const rot = box.dataset.rotulos === '1';
    const notas = (box.dataset.notas || '').split(',').filter(Boolean).map(Number);
    const S = 1000, cx = S / 2, cy = S / 2, R = rot ? 300 : 460;
    const linha = escuro ? 'rgba(255,255,255,.28)' : '#C9C9C5';
    const texto = escuro ? '#FFFFFF' : '#151515';
    const svg = el('svg', { viewBox: rot ? `-170 0 ${S + 340} ${S}` : `0 0 ${S} ${S}` });
    const n = 8, passo = 2 * Math.PI / n, ini = -Math.PI / 2 - passo / 2;
    // fatias preenchidas
    notas.forEach((v, i) => {
      const r = R * v / 10, a0 = ini + i * passo, a1 = a0 + passo;
      const [x0, y0] = pt(cx, cy, r, a0), [x1, y1] = pt(cx, cy, r, a1);
      const baixa = v <= 4;
      svg.appendChild(el('path', { d: `M${cx},${cy} L${x0},${y0} A${r},${r} 0 0 1 ${x1},${y1} Z`,
        fill: baixa ? '#DB4721' : (escuro ? '#FFFFFF' : '#151515'), 'fill-opacity': baixa ? 0.95 : (escuro ? 0.85 : 0.88) }));
    });
    // grade
    for (let k = 2; k <= 10; k += 2) svg.appendChild(el('circle', { cx, cy, r: R * k / 10, fill: 'none', stroke: linha, 'stroke-width': k === 10 ? 4 : 2 }));
    for (let i = 0; i < n; i++) { const [x, y] = pt(cx, cy, R, ini + i * passo); svg.appendChild(el('line', { x1: cx, y1: cy, x2: x, y2: y, stroke: linha, 'stroke-width': 2 })); }
    // rótulos
    if (rot) AREAS.forEach((a, i) => {
      const ang = ini + (i + 0.5) * passo, [x, y] = pt(cx, cy, R + 52, ang);
      const c = Math.cos(ang);
      const t = el('text', { x, y, fill: texto, 'font-family': 'Inter', 'font-weight': 700, 'font-size': 40, 'letter-spacing': '-0.5',
        'text-anchor': Math.abs(c) < 0.3 ? 'middle' : (c > 0 ? 'start' : 'end'), 'dominant-baseline': 'middle' });
      t.textContent = a; svg.appendChild(t);
      if (notas.length) { const [nx, ny] = pt(cx, cy, R + 52, ang); const s = el('text', { x: nx, y: ny + 44, fill: notas[i] <= 4 ? '#DB4721' : (escuro ? '#BDBDBD' : '#5E5E5E'), 'font-family': 'Inter', 'font-weight': 600, 'font-size': 32,
        'text-anchor': Math.abs(c) < 0.3 ? 'middle' : (c > 0 ? 'start' : 'end'), 'dominant-baseline': 'middle' }); s.textContent = notas[i]; svg.appendChild(s); }
    });
    box.appendChild(svg);
  });
})();
