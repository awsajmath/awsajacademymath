// The new problems on the printed pages: the lines to fill in and the picture together fill the row, and nothing runs over.
// In print layout: 1. the largest lines (full size down to 62%) that stay on one line each and leave the picture most of its size,
// 2. the picture takes the room that is left, 3. squared paper goes when there is no room for it.
//   node fit_lines.js [--room=12] <paper.html>@<problem id>,<problem id> ...      then balance_rows.js
const fs = require('fs'), path = require('path'), http = require('http'); const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..', '..'), TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.png': 'image/png' };
const scale = (s, f) => s.replace(/([\d.]+)mm/g, (m, v) => (v * f).toFixed(2) + 'mm').replace(/var\(--bh\)/g, `(var(--bh) * ${f.toFixed(2)})`);

const measure = `((ids, ROOM, scale) => ids.map(q => {
  const c = document.querySelector('.cell[data-q="' + q + '"]'); if (!c) return { q, none: 1 };
  const b = c.closest('.blk'), P = [...c.querySelectorAll('p.ans, p.frame, p.choices')].filter(p => !p.closest('.qh')), G = c.querySelector('.gridpad'), V = c.querySelector('.vis'), s = V && V.querySelector('svg');
  const E = P.flatMap(p => [p, ...p.querySelectorAll('[style]')]).filter(e => e.getAttribute('style')).map(e => [e, e.getAttribute('style')]);
  // no empty paper beside or over the picture, so that it prints larger
  let crop = ''; if (s) { let X = 1e9, Y = 1e9, Z = -1e9, W = -1e9; for (const e of s.children) { if (!e.getBBox || /^(defs|style|title|desc|clipPath)$/.test(e.tagName)) continue; const B = e.getBBox(), m = e.transform && e.transform.baseVal.consolidate(); if (!B.width && !B.height) continue; const T = m ? m.matrix : { a: 1, b: 0, c: 0, d: 1, e: 0, f: 0 };
    for (const [x, y] of [[B.x, B.y], [B.x + B.width, B.y], [B.x, B.y + B.height], [B.x + B.width, B.y + B.height]]) { const u = T.a * x + T.c * y + T.e, v = T.b * x + T.d * y + T.f; X = Math.min(X, u); Z = Math.max(Z, u); Y = Math.min(Y, v); W = Math.max(W, v); } }
    const v = s.viewBox.baseVal; X = Math.max(v.x, X - 5); Y = Math.max(v.y, Y - 5); Z = Math.min(v.x + v.width, Z + 5); W = Math.min(v.y + v.height, W + 5);
    if (Z - X > 20 && W - Y > 20 && (Z - X < .94 * v.width || W - Y < .94 * v.height)) { crop = [X, Y, Z - X, W - Y].map(n => +n.toFixed(1)).join(' '); s.setAttribute('viewBox', crop); } }
  const vb = s && s.viewBox.baseVal, cs = getComputedStyle(c), inner = c.getBoundingClientRect().width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 6;
  const want = s ? Math.min(inner / vb.width, 1.15) * vb.height : 0;
  const bar = [...b.children].filter(e => e.classList.contains('bar')).reduce((n, e) => n + e.offsetHeight, 0);
  let avail = parseFloat(b.style.height) - bar - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom) - ROOM;
  const pic = h => { if (!s) return; const w = h * vb.width / vb.height; s.style.cssText = 'max-height:none !important;max-width:none !important;width:' + w + 'px;height:' + h + 'px;min-height:0 !important'; V.style.setProperty('min-height', '0', 'important'); };
  const tall = e => Math.max(0, ...[e, ...(e.matches('.vis') ? e.querySelectorAll('svg') : [])].map(x => x.getBoundingClientRect().height)) + 5;                 // margins here share out the empty room: they do not count
  let ncol = 0; const cols1 = () => ncol ? inner / ncol - 14 : 0;
  let grid = !!G; if (G) G.style.setProperty('display', 'none', 'important');
  const others = [...c.children].filter(e => e !== G && !e.classList.contains('gapfill'));
  others.forEach(e => { e.style.setProperty('flex', 'none', 'important'); if (!e.matches('.qh')) e.style.setProperty('min-height', '0', 'important'); });      // their own height, not the share of the row they stretch to
  const total = () => others.reduce((n, e) => n + tall(e), 0);
  // on one line, with room to spare: the PDF printer sets words a little wider than the browser
  const wraps = () => P.some(p => {
    const h = p.getBoundingClientRect().height, U = [...p.querySelectorAll('.u, .nw')], row = [...p.children].filter(x => x.matches('.u'));
    [p, ...U].forEach(x => x.style.setProperty('white-space', 'nowrap', 'important')); p.style.setProperty('flex-wrap', 'nowrap', 'important'); row.forEach(x => x.style.setProperty('flex-shrink', '0', 'important'));
    const one = p.getBoundingClientRect().height, R = row.map(x => { const r = document.createRange(); r.selectNodeContents(x); return r.getBoundingClientRect(); }).filter(r => r.width), w = R.length ? Math.max(...R.map(r => r.right)) - Math.min(...R.map(r => r.left)) : 0;
    [p, ...U].forEach(x => x.style.whiteSpace = ''); p.style.flexWrap = ''; row.forEach(x => x.style.flexShrink = '');
    return h > one * 1.3 || w > (cols1() || inner) * .93; });
  const set = f => E.forEach(([e, t]) => { e.setAttribute('style', scale(t, f)); if (others.includes(e)) { e.style.setProperty('flex', 'none', 'important'); e.style.setProperty('min-height', '0', 'important'); } });
  const pick = (least, flat) => { pic(want * least); for (let f = 1; f > .615; f -= .04) { set(f); if (total() <= avail && !(flat && wraps())) return f; } return 0; };
  // a row that is short of room for lines at 88% takes some from the rows of the page that have room to spare
  const moved = {}; set(.88); pic(want * .7); let need = total() - avail;
  if (need > 0) {
    const B = [...b.parentElement.children].filter(x => x !== b && x.matches('.blk') && /^height:[\\d.]+px/.test(x.getAttribute('style') || '') && !x.querySelector('.pick'));
    const spare = B.map(x => { const H = parseFloat(x.style.height); return Math.max(0, .85 * Math.min(...[...x.querySelectorAll('.cell')].map(y => {
      if (y.matches('.mstep') || y.closest('.warmrow')) return 0;
      const keep = [...y.children].map(e => [e, e.getAttribute('style')]); keep.forEach(([e]) => e.style.setProperty('flex', 'none', 'important'));
      const n = keep.reduce((n, [e]) => n + (e.matches('.gridpad') ? 90 : e.matches('.gapfill') ? 0 : tall(e)), 0); keep.forEach(([e, t]) => t === null ? e.removeAttribute('style') : e.setAttribute('style', t));
      return H - n - [...x.children].filter(e => e.matches('.bar')).reduce((n, e) => n + e.offsetHeight, 0) - 26; }))); });
    const all = spare.reduce((n, v) => n + (isFinite(v) ? v : 0), 0), take = Math.min(need, all);
    if (take > 4) { B.forEach((x, i) => { const v = isFinite(spare[i]) ? spare[i] * take / all : 0; if (v) moved[x.dataset.bi] = [parseFloat(x.style.height), parseFloat(x.style.height) - v]; x.style.height = parseFloat(x.style.height) - v + 'px'; });
      moved[b.dataset.bi] = [parseFloat(b.style.height), parseFloat(b.style.height) + take]; b.style.height = parseFloat(b.style.height) + take + 'px'; avail += take; }
  }
  const best = () => pick(.8, 1) || pick(.6, 1) || pick(.4, 1) || pick(.8, 0) || pick(.6, 0) || pick(.4, 0);
  let f = best(), cols = 0;
  if (f < .8 && P.length > 1 && P.length < 4 && P.every(p => p.parentElement === c)) {      // side by side when that is larger
    const g = document.createElement('div'), old = others.slice(); P[0].before(g); g.append(...P); P.forEach(p => p.style.setProperty('width', 'auto', 'important'));
    others.splice(0, others.length, ...old.filter(e => !P.includes(e)), g); let f2 = 0, n2 = 0;
    for (const n of P.length === 3 ? [3, 2] : [2]) {
      ncol = n;
      g.style.cssText = 'display:grid;grid-template-columns:repeat(' + n + ',auto);justify-content:space-evenly;align-items:center;width:100%;flex:none';
      for (const least of [.8, .5]) { pic(want * least); let k = 1; for (; k > .615; k -= .04) { set(k); if (total() <= avail && !wraps() && g.scrollWidth <= inner + 6 && P.reduce((w, p) => Math.max(w, p.getBoundingClientRect().width), 0) * n < inner - 12 * n) break; } if (k > .615) { if (k > f2 + .04) { f2 = k; n2 = n; } break; } }
    }
    ncol = 0;
    if (f2 > f + .04) { f = f2; cols = n2; g.style.gridTemplateColumns = 'repeat(' + n2 + ',auto)'; } else { g.before(...P); g.remove(); others.splice(0, others.length, ...old); }
  }
  const over = !f; set(f || .62);
  let h = 0; if (s) { pic(10); h = Math.max(want * .3, Math.min(want, avail - total() + 10)); pic(h); }
  const left = avail - total(); grid = grid && f > .8 && left > 60;
  return { q, moved, cols, crop, f: f || .62, h, w: s ? h * vb.width / vb.height : 0, grid, over, had: !!G };
}))`;

function inCell(t, q, fn) {
  const m = new RegExp(`<div\\b[^>]*data-q="${q}"[^>]*>`).exec(t), re = /<div\b|<\/div>/g; re.lastIndex = m.index; let d = 0, x;
  while ((x = re.exec(t))) { d += x[0] === '</div>' ? -1 : 1; if (!d) break; }
  return t.slice(0, m.index) + fn(t.slice(m.index, re.lastIndex)) + t.slice(re.lastIndex);
}

(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 1200 } }); await p.emulateMedia({ media: 'print' });
  const force = process.argv.includes('--force');        // on a page of its own: written also when it is a little over (balance_rows.js looks again)
  const room = +((process.argv.find(a => a.startsWith('--room=')) || '=12').split('=')[1]);
  for (const a of process.argv.slice(2).filter(a => !a.startsWith('--'))) {
    const [f, ids] = a.split('@'); await p.goto(`http://127.0.0.1:${srv.address().port}/${path.relative(ROOT, path.resolve(f))}`); await p.evaluate(() => document.fonts.ready);
    let t = fs.readFileSync(f, 'utf8');
    for (const r of await p.evaluate(`${measure}(${JSON.stringify(ids.split(','))}, ${room}, ${scale})`)) {
      if (r.none) { console.log(f, r.q, 'NOT THERE'); continue; }
      if (!r.over || force) for (const [bi, [h0, h1]] of Object.entries(r.moved)) t = t.replace(new RegExp(`<div style="height:[\\d.]+px" data-bi="${bi}"`), `<div style="height:${h1.toFixed(3)}px" data-bi="${bi}"`);
      if (!r.over || force) t = inCell(t, r.q, c => {
        if (r.f < .999) c = c.replace(/<p class="(?:ans|frame|choices)[^>]*>[\s\S]*?<\/p>/g, m => scale(m, r.f));
        if (r.cols) { const L = c.match(/<p class="(?:ans|frame|choices)[^>]*>[\s\S]*?<\/p>/g), i = c.indexOf(L[0]), j = c.lastIndexOf(L[L.length - 1]) + L[L.length - 1].length; c = c.slice(0, i) + `<div class="lcols" style="display:grid;grid-template-columns:repeat(${r.cols},auto);justify-content:space-evenly;align-items:center;width:100%">` + c.slice(i, j) + '</div>' + c.slice(j); }
        if (r.h) c = c.replace(/<svg\b[^>]*>/, m => { m = m.replace(/ style="[^"]*"/g, ''); if (r.crop) m = m.replace(/viewBox="[^"]*"/, `viewBox="${r.crop}"`).replace(/ (width|height)="[^"]*"/g, ''); return m.slice(0, -1) + ` style="max-height:none !important;max-width:none !important;width:${r.w.toFixed(1)}px !important;height:${r.h.toFixed(1)}px !important;min-height:0 !important;margin-left:auto !important;margin-right:auto !important">`; }).replace(/<div class="vis"[^>]*>/, '<div class="vis" style="min-height:0 !important">');
        if (r.had && !r.grid) c = c.replace(/<div class="gridpad"[^>]*><\/div>/, '').replace(/\bhasgrid /, '');
        return c;
      });
      if (r.over || process.env.SHOW) console.log(f, r.q, r.over ? 'OVER' : r.cols ? 'side by side' : '', 'lines', r.f.toFixed(2), 'picture', Math.round(r.w), 'x', Math.round(r.h), r.had ? (r.grid ? 'grid' : 'no grid') : '');
    }
    fs.writeFileSync(f, t);
  }
  await b.close(); srv.close();
})();
