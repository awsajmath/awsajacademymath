// A problem that was replaced on a printed page may need more or less room than the one before it. The rows of a page have
// fixed heights that fill the page and a new picture is put in at the size of the old one. Here, on the pages of the problems named:
//   1. a row that is too short takes room from the rows that have some to spare
//   2. still too short: four or more short choices stand in two columns, True / False boxes get smaller
//   3. still too short: the picture of that problem gets smaller
//   4. a new picture that is small in its box grows until it fills it
//   node lessons/_kit/balance_rows.js <paper.html>@<problem id>,<problem id> ...      then reprint_text.py
// --room=8: leave that many px free under each problem (for a page that reprint_text.py says runs over)
// --grow: rows stay; every picture on those pages grows into the free room of its box (after a run that made pictures smaller)
// Words, numbers and answers do not change. Pages where every problem fits keep their rows.
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf' };

// the test of fit_cells.js (null when a problem fits its box), read from there so that both agree
const F = fs.readFileSync(path.join(__dirname, 'fit_cells.js'), 'utf8'), INSIDE = F.slice(F.indexOf('  const textRects = el'), F.indexOf('  const px = e =>'));

const PICK = 'padding:1.2mm 5mm;font-size:13pt;line-height:1.2;min-height:0', LINE = 'margin:1mm 0;font-size:16pt;line-height:1.35';   // True / False boxes on a page with little room

const balance = `((ids, ROOM, GROW) => {
  const mm = 96 / 25.4, out = { rows: [], svg: {}, vis: {}, lch: {}, grid: [], pick: [], left: [] };
${INSIDE}
  const PICK = '${PICK}', LINE = '${LINE}', R = e => e.getBoundingClientRect(), pics = c => [...c.querySelectorAll('svg[data-wp]')].filter(s => !s.parentElement.closest('svg'));
  // stricter than fit_cells.js: boxes to circle, squared paper and pictures outside .vis count too, a picture may not touch the question,
  // and the problem may not be taller than its row
  const bad = c => {
    if (inside(c)) return true;
    const C = R(c), B = c.closest('.blk'), q = c.querySelector('.qh .prompt'), Q = q && R(q);
    if (B && C.bottom > R(B).bottom + 1.5) return true;
    if ([...c.querySelectorAll('.pick, .mgrid, .cgrid, .gridpad, .wline, .lch, p')].some(e => e.offsetHeight && R(e).bottom > C.bottom + 1 - (/grid/.test(e.className) ? 0 : ROOM))) return true;
    return pics(c).some(s => { const S = R(s); return S.bottom > C.bottom + 1 || S.right > C.right + 1 || S.left < C.left - 1 || (Q && Q.height && S.top < Q.bottom - 5 && S.left < Q.right && S.right > Q.left); });
  };
  const cells = b => [...b.querySelectorAll('.cell[data-q]')], full = b => cells(b).some(bad), STEP = 6;
  document.querySelectorAll('.pbody').forEach(pb => {
    let mine = cells(pb).filter(c => ids.includes(c.dataset.q)); if (!mine.length) return;
    if (GROW) mine = cells(pb);
    const B = [...pb.children].filter(b => b.matches('.blk') && /^height:[\\d.]+px/.test(b.getAttribute('style') || ''));
    const H = B.map(b => parseFloat(b.style.height)), h = H.slice(), set = (i, v) => { h[i] = v; B[i].style.height = v + 'px'; };
    const was = B.map(b => cells(b).filter(bad).length);
    // the PDF printer draws boxes to circle wider than the browser: a row that has some gives no room
    const keeps = B.map(b => !!b.querySelector('.pick'));
    const share = () => {
      const dry = new Set(B.map((b, j) => j).filter(j => keeps[j]));
      for (let k = 0; k < 300; k++) {
        const i = B.findIndex(full); if (i < 0) return true;
        // the row with the most room gives a little, as long as its own problems still fit
        const from = B.map((b, j) => j).filter(j => !dry.has(j) && j !== i && !full(B[j])).sort((a, b) => h[b] - h[a]); let gave = 0;
        for (const j of from) { set(j, h[j] - STEP); if (full(B[j]) || h[j] < 90) { set(j, h[j] + STEP); dry.add(j); continue; } gave = 1; set(i, h[i] + STEP); break; }
        if (!gave) return false;
      }
      return false;
    };
    if (!GROW && (mine.some(bad) || mine.some(c => c.closest('.blk') && full(c.closest('.blk'))))) {
      // lines to write on and squared paper under them: the lines are enough
      for (const c of mine) if (bad(c) && c.querySelector('.wline') && c.querySelector('.gridpad')) { c.querySelector('.gridpad').remove(); out.grid.push(c.dataset.q); }
      let ok = share();
      const small = k0 => { for (const c of B.flatMap(cells)) for (let k = 0; k < k0 && bad(c) && pics(c).length; k++) pics(c).forEach(s => size(s, .95)); };
      if (!ok) { small(4); ok = share(); }
      if (!ok) for (const c of B.flatMap(cells)) {
        const l = c.querySelector('.lch.cols1.bot'), n = l ? l.children.length : 0;
        if (l && n > 3 && !l.querySelector('svg')) {
          const f = parseFloat(getComputedStyle(l).fontSize), w = Math.max(...[...l.querySelectorAll('.v')].map(v => { const r = document.createRange(); r.selectNodeContents(v); return r.getBoundingClientRect().width; })) + 2.6 * f;
          if (w * 2 < R(c).width - 16) { const g = 'repeat(' + Math.ceil(n / 2) + ', auto)', w2 = 'repeat(2, ' + (w / f).toFixed(2) + 'em)';
            l.className = l.className.replace('cols1', 'cols2'); l.style.gridTemplateRows = g; l.style.gridTemplateColumns = w2; out.lch[c.dataset.q] = 'grid-template-rows:' + g + ';grid-template-columns:' + w2; }
        }
        if (bad(c) && c.querySelector('.pick')) { c.querySelectorAll('.pick').forEach(p => p.style.cssText += ';' + PICK); c.querySelectorAll('p.frame').forEach(p => p.style.cssText += ';' + LINE); out.pick.push(c.dataset.q); }
      }
      ok = ok || share();
      if (!ok) { small(10); ok = share(); }
      if (!ok) B.flatMap(cells).filter(bad).forEach(c => out.left.push(c.dataset.q));
    }
    if (h.some((v, i) => v !== H[i])) out.rows.push({ bi: B.map(b => b.dataset.bi), H, R: h.map(r => +r.toFixed(3)) });
    if (GROW) for (const c of mine) {
      const P = pics(c), v = P.length === 1 && P[0].closest('.vis'); if (!v || bad(c)) continue;
      const s = P[0], n = parseFloat(s.getAttribute('width')) || s.viewBox.baseVal.width, W0 = R(s).width, had = s.style.cssText, row = R(c.closest('.blk') || c).height;
      const most = Math.min(Math.max(n * 1.05, R(c).width * .75), R(c).width * .9, R((v.closest('.mleft, td, [style*="table-cell"]') || c)).width - 6); let W = W0;
      while (W * 1.06 <= most && R(s).height * 1.06 <= row * .55) { const st = s.style.cssText; size(s, 1.06); if (bad(c)) { s.style.cssText = st; break; } W = R(s).width; }
      if (W < W0 * 1.12) { s.style.cssText = had; delete out.svg[s.dataset.wp]; } else out.svg[s.dataset.wp] = [R(s).width, R(s).height];
    }
    if (!GROW) for (const c of mine) {                                            // a small picture grows, up to its own size
      const P = pics(c); if (P.length !== 1 || bad(c)) continue;
      const s = P[0], n = parseFloat(s.getAttribute('width')) || s.viewBox.baseVal.width, W0 = R(s).width, fit0 = out.svg[s.dataset.wp], back = () => { if (fit0) out.svg[s.dataset.wp] = fit0; else delete out.svg[s.dataset.wp]; }; let W = W0;   // fit0 = the size it was made smaller to, above
      while (W * 1.04 <= Math.min(n * 1.05, R(c).width * .92)) { const st = s.style.cssText; size(s, 1.04); if (bad(c)) { s.style.cssText = st; back(); if (W > W0) out.svg[s.dataset.wp] = [R(s).width, R(s).height]; break; } W = R(s).width; }
      if (W < W0 * 1.12 && W > W0) back();
    }
    // the PDF printer does not make a wide picture narrower to fit: every picture says its real size
    for (const c of mine) for (const s of pics(c)) { const w = R(s); if (!out.svg[s.dataset.wp] && Math.abs((/px$/.test(s.style.width) ? parseFloat(s.style.width) : 0) - w.width) > 2) out.svg[s.dataset.wp] = [w.width, w.height]; }
  });
  function size(s, k) { const r = R(s), w = r.width * k, t = r.height * k; ['width', 'height', 'min-height', 'max-width', 'max-height'].forEach((p, i) => s.style.setProperty(p, [w + 'px', t + 'px', '0', 'none', 'none'][i], 'important')); if (k < 1 && s.closest('.vis')) { s.closest('.vis').style.minHeight = '0'; out.vis[s.dataset.wp] = 1; } out.svg[s.dataset.wp] = [w, t]; }
  return out;
})`;

const once = (t, a, b, f) => { if (t.split(a).length !== 2) { console.log(f, 'not found once:', a.slice(0, 60)); return t; } return t.replace(a, () => b); };
// the source of one problem, written again
function inCell(t, q, fn) {
  const m = new RegExp(`<div\\b[^>]*data-q="${q}"[^>]*>`).exec(t), re = /<div\b|<\/div>/g; re.lastIndex = m.index; let d = 0, x;
  while ((x = re.exec(t))) { d += x[0] === '</div>' ? -1 : 1; if (!d) break; }
  return t.slice(0, m.index) + fn(t.slice(m.index, re.lastIndex)) + t.slice(re.lastIndex);
}

(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 1200 } }); let n = 0;
  await p.emulateMedia({ media: 'print' });
  const room = +((process.argv.find(a => a.startsWith('--room=')) || '=0').split('=')[1]);
  for (const a of process.argv.slice(2).filter(a => !a.startsWith('--'))) {
    const [f, ids] = a.split('@');
    await p.goto(`http://127.0.0.1:${srv.address().port}/${path.relative(ROOT, path.resolve(f))}`); await p.evaluate(() => document.fonts.ready);
    const E = await p.evaluate(`${balance}(${JSON.stringify(ids.split(','))}, ${room}, ${process.argv.includes('--grow')})`), t0 = fs.readFileSync(f, 'utf8'); let t = t0;
    for (const e of E.rows) e.bi.forEach((bi, i) => { t = once(t, `<div style="height:${e.H[i].toFixed(3)}px" data-bi="${bi}"`, `<div style="height:${e.R[i].toFixed(3)}px" data-bi="${bi}"`, f); });
    for (const [wp, [w, h]] of Object.entries(E.svg)) t = t.replace(new RegExp(`<svg\\b[^>]*data-wp="${wp}"[^>]*>`), m => {
      const s = `max-height:none !important;max-width:none !important;width:${w.toFixed(1)}px !important;height:${h.toFixed(1)}px !important;min-height:0 !important;margin-left:auto !important;margin-right:auto !important`;
      return / style="/.test(m) ? m.replace(/ style="[^"]*"/, ` style="${s}"`) : m.replace(/>$/, ` style="${s}">`);
    });
    for (const wp of Object.keys(E.vis)) t = t.replace(new RegExp(`<div class="vis"( style="[^"]*)?("?)>(?=<svg\\b[^>]*data-wp="${wp}")`), (m, s) => `<div class="vis"${s ? s + ';' : ' style="'}min-height:0 !important">`);
    for (const [q, s] of Object.entries(E.lch)) t = inCell(t, q, c => c.replace(/<div class="(lch [^"]*)cols1([^"]*)" style="grid-template-rows:repeat\(\d+, auto\)/, (m, x, y) => `<div class="${x}cols2${y}" style="${s}`));
    for (const q of E.grid) t = inCell(t, q, c => c.replace(/<div class="gridpad"[^>]*><\/div>/, ''));
    for (const q of E.pick) t = inCell(t, q, c => c.replace(/class="pick"/g, 'class="pick" style="' + PICK + '"').replace(/<p class="frame">/g, '<p class="frame" style="' + LINE + '">'));
    if (t !== t0) { n++; fs.writeFileSync(f, t); if (process.argv.includes('--grow')) console.log('GREW', f); }
    if (E.left.length || E.pick.length || Object.keys(E.lch).length) console.log(f, 'two columns:', Object.keys(E.lch).join(' ') || '-', 'smaller boxes:', E.pick.join(' ') || '-', 'STILL OVER:', E.left.join(' ') || '-');
  }
  console.log(n, 'pages changed'); await b.close(); srv.close();
})();
