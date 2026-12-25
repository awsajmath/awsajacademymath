// Bigger numbers on the small grids, graphs and scales of a printed sheet (audit 10-08, 25 Dec: labels were about 6 pt).
// Each label under 9 pt grows until it is 9 pt or has no more room: it must stay inside its picture, touch no other label,
// and keep the same place against every line and shape (outside stays outside, inside stays inside). Nothing else moves.
//   node lessons/_kit/grow_labels.js PORT [--write] [--from=REV] lessons/<slug>/sheet.html ...     (serve the repo root on PORT)
// --from=REV: work from the pages as they were in that commit (to run a page again with other rules).
// Safe to run again. After --write: fit_cells.js --check, reprint_text.py --remap, add_keys.py, publish.py --write.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = A.shift(), WRITE = A.includes('--write'), REV = (A.find(x => x.startsWith('--from=')) || '').slice(7), F = A.filter(x => !x.startsWith('--'));
const ROOT = path.join(__dirname, '..', '..');
function grow() {
  const GOAL = 9 / 0.75, EPS = 0.6, out = [];
  document.querySelectorAll('svg').forEach((s, si) => {
    if (s.querySelector('svg') || s.parentElement.closest('svg')) return;
    const box = s.getBoundingClientRect(); if (!box.width) return;
    const px = t => { const m = t.getScreenCTM(); return parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.b, m.d); };
    const twin = (a, b) => a.textContent === b.textContent && Math.abs(a.getBoundingClientRect().left - b.getBoundingClientRect().left) < 1.5 && Math.abs(a.getBoundingClientRect().top - b.getBoundingClientRect().top) < 1.5;   // a letter and its white outline
    const T = [...s.querySelectorAll('text')].filter(t => t.textContent.trim() && !t.querySelector('tspan')); if (!T.length) return;
    let small = T.filter(t => /^[-−]?[\d,.]+$|^[A-Z]$|^[xy]$/.test(t.textContent.trim()) && px(t) < GOAL - 0.7 && Math.abs(t.getScreenCTM().b) < 1e-6 && t.getAttribute('y') != null), TW = new Map(T.map(t => [t, T.filter(o => o !== t && twin(o, t))])); if (!small.length) return;
    const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
    // the ink of a label, not its line box
    const ink = t => { const r = R(t), h = r[3] - r[1], f = px(t), c = (r[1] + r[3]) / 2 + f * 0.02; return [r[0], c - f * 0.38, r[2], c + f * 0.38]; };
    const G = [...s.querySelectorAll('line,rect,circle,ellipse,polygon,polyline,path,image,use')].filter(e => !e.closest('defs,clipPath,mask,marker,pattern')).map(e => { const r = R(e), w = (parseFloat(getComputedStyle(e).strokeWidth) || 0) / 2; return e.tagName === 'line' || r[2] - r[0] < 2 || r[3] - r[1] < 2 ? [r[0] - w, r[1] - w, r[2] + w, r[3] + w] : r; });
    const rel = (a, b) => a[2] <= b[0] + EPS || b[2] <= a[0] + EPS || a[3] <= b[1] + EPS || b[3] <= a[1] + EPS ? 'o' : a[0] >= b[0] - EPS && a[2] <= b[2] + EPS && a[1] >= b[1] - EPS && a[3] <= b[3] + EPS ? 'i' : 'x';
    const close = (a, b, f) => rel([a[0] - f * 0.2, a[1] - f * 0.16, a[2] + f * 0.2, a[3] + f * 0.16], b) !== 'o', near = new Map(T.map(t => [t, new Set()]));   // near: pairs that are close already
    const was = new Map(small.map(t => [t, G.map(g => rel(ink(t), g))])), size = new Map(small.map(t => [t, [parseFloat(getComputedStyle(t).fontSize), +t.getAttribute('y')]]));
    const fits = t => { const a = ink(t); if (a[0] < box.left || a[1] < box.top || a[2] > box.right || a[3] > box.bottom) return false;
      if (T.some(o => o !== t && !TW.get(t).includes(o) && close(a, ink(o), px(t)) && !near.get(t).has(o))) return false; const w = was.get(t); return G.every((g, i) => w[i] === 'x' || rel(a, g) === w[i]); };
    T.forEach(t => T.forEach(o => { if (o !== t && close(ink(t), ink(o), px(t))) near.get(t).add(o); })); small = small.filter(t => fits(t)); if (!small.length) return;   // a label that touches something already stays as it is
    // all the labels of one size grow together, so an axis keeps one size
    const row = t => small.filter(o => Math.abs(size.get(o)[1] - size.get(t)[1]) < 0.5 && Math.abs(size.get(o)[0] - size.get(t)[0]) < 0.01);
    const by = {}; small.forEach(t => (by[size.get(t)[0].toFixed(2)] = by[size.get(t)[0].toFixed(2)] || []).push(t));
    for (const k in by) { const L = by[k], from = px(L[0]); let best = 1;
      const set = (z, dy) => L.forEach((t, i) => { const [f, y] = size.get(t); t.style.fontSize = f * z + 'px'; t.setAttribute('y', y + dy[i]); }), moves = f => [0.35, 0.72, 0].map(c => c * f);
      const D = L.map(() => 0); let D1 = D.slice();
      for (let z = 1.06; from * z <= GOAL + 0.3; z += 0.06) { let all = true; const D2 = [];
        const done = new Set(); L.forEach(t => { t.style.fontSize = size.get(t)[0] * z + 'px'; t.setAttribute('y', size.get(t)[1] + 0.35 * size.get(t)[0] * (z - 1)); });
        L.forEach(t => { if (done.has(t)) return; const W = row(t), g = size.get(t)[0] * (z - 1); let ok = false; for (const m of moves(g)) { W.forEach(o => o.setAttribute('y', size.get(o)[1] + m)); if (W.every(fits)) { ok = true; W.forEach(o => { D2[L.indexOf(o)] = m; }); break; } } W.forEach(o => done.add(o)); all = all && ok; });
        if (!all) break; best = z; D1 = D2; }
      set(best, D1); L.forEach(t => { const [f] = size.get(t); t.style.fontSize = ''; if (!t.getAttribute('style')) t.removeAttribute('style'); });
      if (best > 1) { L.forEach((t, i) => { const [f, y] = size.get(t); t.setAttribute('y', y); out.push({ si, ti: T.indexOf(t), all: [...s.querySelectorAll('text')].indexOf(t), f, y, nf: +(f * best).toFixed(2), ny: +(y + D1[i]).toFixed(2), a: +(from * 0.75).toFixed(1), b: +(from * best * 0.75).toFixed(1), attr: t.getAttribute('font-size'), txt: t.textContent }); }); }
      else L.forEach((t, i) => t.setAttribute('y', size.get(t)[1])); } });
  return out;
}
(async () => {
  const read = f => REV ? require('child_process').execSync(`git show ${REV}:${f}`, { cwd: ROOT, maxBuffer: 1e9 }).toString() : fs.readFileSync(path.join(ROOT, f), 'utf8');
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 1200 } }); await p.route(/^https?:\/\/(?!127\.0\.0\.1)|sheetkey|sitefb/, r => r.abort()); let n = 0;
  if (REV) await p.route(/\/(sheet|extra)\.html/, r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: read(new URL(r.request().url()).pathname.slice(1)) }));
  for (const f of F) {
    await p.goto(`http://127.0.0.1:${PORT}/${f}`, { waitUntil: 'load' }); await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready);
    const L = await p.evaluate(grow); if (!L.length) { console.log('  nothing', f); continue; }
    let h = read(f); const S = []; h.replace(/<svg\b[\s\S]*?<\/svg>/g, (m, i) => { S.push([i, m]); });
    const by = {}; L.forEach(x => (by[x.si] = by[x.si] || []).push(x)); let bad = 0;
    for (const si of Object.keys(by).map(Number).sort((a, c) => c - a)) { let [at, m] = S[si] || []; if (!m) { bad++; continue; } let k = -1;
      const u = m.replace(/<text\b[^>]*>/g, t => { k++; const x = by[si].find(q => q.all === k); if (!x) return t; if (!/\sfont-size="/.test(t)) t = t.replace('<text', `<text font-size="${x.f}"`); return t.replace(/font-size="[^"]*"/, `font-size="${x.nf}"`).replace(/\sy="[^"]*"/, ` y="${x.ny}"`); });
      h = h.slice(0, at) + u + h.slice(at + m.length); }
    const z = L.map(x => x.a), y = L.map(x => x.b); console.log(bad ? 'BAD' : 'ok ', f, Object.keys(by).length, 'pictures', L.length, 'labels', Math.min(...z), 'pt ->', Math.min(...y), 'to', Math.max(...y));
    if (WRITE && !bad) { fs.writeFileSync(path.join(ROOT, f), h); n++; }
  }
  await b.close(); console.log(n, 'pages written');
})();
