// Fit the problems that run out of their box on published papers (print audit, 23 Dec), in place, no re-render.
//   node lessons/_kit/fit_cells.js [--check] <paper.html> ...      then re-print the changed files: reprint_text.py
// 1. Lettered choices: the letter is already in the blue ring, so a second letter in the words goes ("C  c) 3 tenths" -> "C  3 tenths"; never the "a." of "a.m.").
// 2. A choice too wide for its box gets smaller type (all choices of that problem alike); two columns get room for their widest word.
// 3. A problem whose answer line, box or picture leaves its box, or whose picture covers the question: first the answer line is
//    made smaller until it fits (often it then stays on one line), then the picture. Boxes to write in keep their size.
// 4. No-writing cards: a word too long for its card gets smaller type.
// Words, numbers, boxes and answers are unchanged. Assessments: give the page AND its -key page.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf' };
const DUP = /(<span class="L">([A-H])<\/span><span class="v">(?:<span class="[^"]*">)?)\(?([A-Ha-h])[.)](?!m\.)(?:\s|&nbsp;)*(?=[^\s<]|<)/g;

// runs in the page: fits every problem and returns the edits [{q, cls, n, style}], n = the n-th element of that kind in the problem
function fitPage() {
  const mm = 96 / 25.4, edits = [], left = [];
  const textRects = el => {
    const out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let t;
    while ((t = w.nextNode())) {
      if (!t.textContent.trim() || t.parentElement.closest('svg, .ccss, .knote, .dtag')) continue;
      const fs = parseFloat(getComputedStyle(t.parentElement).fontSize), r = document.createRange(); r.selectNodeContents(t);
      for (const b of r.getClientRects()) { const cy = (b.top + b.bottom) / 2; if (b.width > 1) out.push({ left: b.left, right: b.right, top: cy - fs * .36, bottom: cy + fs * .36, e: t.parentElement }); }
    }
    return out;
  };
  const inside = c => {                                  // null when all is well, else what is wrong
    const C = c.getBoundingClientRect(), T = textRects(c), pad = 1.2 * mm;
    for (const x of T) if (x.right > C.right - pad || x.left < C.left + pad * .5 || x.bottom > C.bottom - pad * .5) return x.e.closest('.lch') ? 'choice' : 'line';
    const B = [...c.querySelectorAll('.box, .fbox, .ch, .choices')].filter(e => !e.closest('svg')).map(e => e.getBoundingClientRect());
    for (const b of B) if (b.right > C.right - pad * .5 || b.left < C.left + pad * .5 || b.bottom > C.bottom - pad * .5) return 'line';
    const S = [...c.querySelectorAll('.vis svg, .vis img')].filter(e => !e.parentElement.closest('svg')).map(e => e.getBoundingClientRect());
    for (const s of S) {
      if (s.right > C.right + 1 || s.bottom > C.bottom + 1) return 'pic';
      for (const x of T) if (Math.min(s.right, x.right) - Math.max(s.left, x.left) > 2 && Math.min(s.bottom, x.bottom) - Math.max(s.top, x.top) > 2 && !x.e.closest('.vis')) return x.e.closest('p.ans, .choices, .lch') ? 'line' : 'pic';
      for (const b of B) if (Math.min(s.right, b.right) - Math.max(s.left, b.left) > 2 && Math.min(s.bottom, b.bottom) - Math.max(s.top, b.top) > 3) return 'line';
    }
    const lines = [...c.querySelectorAll('p.ans')];
    for (let i = 0; i < lines.length; i++) for (const b of lines[i].querySelectorAll('.box')) { const r = b.getBoundingClientRect(); for (const x of T) if (!b.contains(x.e) && Math.min(r.right, x.right) - Math.max(r.left, x.left) > 2 && Math.min(r.bottom, x.bottom) - Math.max(r.top, x.top) > 2.5) return 'line'; }
    const V = [...c.querySelectorAll('.lch .lc')].map(l => [l.querySelector('.L'), l.querySelector('.v')]);
    for (const [, v] of V) for (const [L2] of V) if (L2 && v && !L2.parentElement.contains(v)) { const a = v.getBoundingClientRect(), b = L2.getBoundingClientRect(); if (a.right > b.left && a.left < b.left && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 4) return 'choice'; }
    return null;
  };
  const px = e => parseFloat(getComputedStyle(e).fontSize);
  document.querySelectorAll('.page').forEach(pg => pg.querySelectorAll('.cell[data-q]').forEach(c => {
    let bad = inside(c); if (!bad) return;
    const q = c.dataset.q, first = bad, note = (cls, el, prop) => edits.push({ q, cls, n: [...c.querySelectorAll(cls === 'svg' ? '.vis svg[data-wp]' : cls)].indexOf(el), prop });
    const lch = c.querySelector('.lch');
    if (lch && bad === 'choice') {
      const f0 = px(lch), cols = (lch.className.match(/cols(\d)/) || [0, 1])[1] | 0;
      const widest = () => Math.max(...[...lch.querySelectorAll('.lc')].map(l => { const L = l.querySelector('.L'), v = l.querySelector('.v'), r = document.createRange(); r.selectNodeContents(v); return r.getBoundingClientRect().right - (L || v).getBoundingClientRect().left; }));
      const grid = cols > 1 ? `repeat(${cols}, ${(widest() * 1.04 / f0).toFixed(2)}em)` : '';
      if (grid) lch.style.gridTemplateColumns = grid;
      for (let k = 1; k > .5 && inside(c) === 'choice'; k -= .03) lch.style.fontSize = (f0 * k / mm).toFixed(2) + 'mm';
      note('.lch', lch, (grid ? `;grid-template-columns:${grid}` : '') + (lch.style.fontSize ? `;font-size:${lch.style.fontSize}` : ''));
      bad = inside(c);
    }
    if (bad) {
      const A = [...c.querySelectorAll('p.ans, p.choices')].filter(p => !p.closest('.lch')), f0 = A.map(px), inner = A.map(p => [...p.querySelectorAll('.u.nu[style*="font-size"]')].map(u => [u, px(u)]));
      const V = [...c.querySelectorAll('.vis svg[data-wp]')], s0 = V.map(s => { const r = s.getBoundingClientRect(); return [r.width, r.height]; });
      const line = k => A.forEach((p, i) => { p.style.fontSize = (f0[i] * k / mm).toFixed(2) + 'mm'; });
      const pic = k => V.forEach((s, i) => { s.style.width = (s0[i][0] * k).toFixed(1) + 'px'; s.style.height = (s0[i][1] * k).toFixed(1) + 'px'; s.style.minHeight = '0'; if (k < 1) s.closest('.vis').style.setProperty('min-height', '0', 'important'); else s.closest('.vis').style.removeProperty('min-height'); });
      let best = null;
      for (const kp of [1, .94, .88, .82, .76, .7, .64, .58, .52]) { for (const kl of [1, .95, .9, .85, .8, .75, .7, .65]) {
        const cost = (1 - kp) * 1.1 + (1 - kl); if (best && cost >= best.cost) continue;
        line(kl); pic(kp); if (!inside(c)) best = { cost, kp, kl };
      } }
      if (!best) { line(1); pic(1); left.push(q + ' ' + first); return; }
      line(best.kl); pic(best.kp);
      if (best.kl < 1) A.forEach(p => note(p.matches('p.ans') ? 'p.ans' : 'p.choices', p, `;font-size:${p.style.fontSize}`));
      if (best.kp < 1) V.forEach(s => note('svg', s, `;width:${s.style.width};height:${s.style.height};min-height:0`));
      if (best.kp < 1) new Set(V.map(s => s.closest('.vis'))).forEach(v => note('.vis', v, ';min-height:0 !important'));
    }
  }));
  document.querySelectorAll('.pg').forEach((pg, pi) => pg.querySelectorAll('.card .word').forEach(w => {
    const c = w.closest('.card'), G = c.parentElement.getBoundingClientRect(), room = G.width / getComputedStyle(c.parentElement).gridTemplateColumns.split(' ').length;
    const f0 = px(w); let k = 1; const need = () => c.querySelector('.wrow').scrollWidth > room - 4 * mm || (w.getBoundingClientRect().width + ((c.querySelector('.wrow:not(.col) .wpic') || { getBoundingClientRect: () => ({ width: 0 }) }).getBoundingClientRect().width)) > room - 9 * mm;
    while (k > .5 && need()) { k -= .04; w.style.fontSize = (f0 * k * .75).toFixed(1) + 'pt'; }
    if (k < 1) edits.push({ word: [...document.querySelectorAll('.card .word')].indexOf(w), fs: w.style.fontSize });
  }));
  return { edits, left };
}

// the source text of one problem: [start, end) of <div data-q="q" ...> ... </div>
function cellSpan(h, q) {
  const m = new RegExp(`<div\\b[^>]*data-q="${q}"[^>]*>`).exec(h); if (!m) return null;
  const re = /<div\b|<\/div>/g; re.lastIndex = m.index; let d = 0, t;
  while ((t = re.exec(h))) { d += t[0] === '</div>' ? -1 : 1; if (!d) return [m.index, re.lastIndex]; }
  return null;
}
const OPEN = { '.lch': /<div\b[^>]*class="lch\b[^>]*>/g, 'p.ans': /<p\b[^>]*class="[^"]*\bans\b[^>]*>/g, 'p.choices': /<p\b[^>]*class="[^"]*\bchoices\b[^>]*>/g, svg: /<svg\b[^>]*data-wp[^>]*>/g, '.vis': /<div\b[^>]*class="vis"[^>]*>/g };
function addStyle(tag, s) { const o = tag.replace(/\sstyle="([^"]*)"/, (m, a) => ` style="${a.replace(/;\s*$/, '')}${s}"`); return o !== tag ? o : tag.replace(/>$/, ` style="${s.slice(1)}">`); }
function apply(h, edits) {
  for (const e of edits.filter(e => e.q)) {
    const sp = cellSpan(h, e.q); let i = -1;
    const body = h.slice(...sp).replace(OPEN[e.cls], t => (++i === e.n ? addStyle(t, e.prop) : t));
    h = h.slice(0, sp[0]) + body + h.slice(sp[1]);
  }
  const words = new Map(edits.filter(e => e.fs).map(e => [e.word, e.fs])); let i = -1;
  return words.size ? h.replace(/<div class="word" style="font-size:[^"]*"/g, t => (words.has(++i) ? `<div class="word" style="font-size:${words.get(i)}"` : t)) : h;
}

(async () => {
  const args = process.argv.slice(2), check = args.includes('--check'), files = args.filter(a => !a.startsWith('--'));
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1000, height: 1200 }, serviceWorkers: 'block' }), page = await ctx.newPage();
  let now = null;
  await ctx.route('**/*', r => {
    const u = new URL(r.request().url()); if (u.host !== 'papers.local') return r.abort();
    const f = path.join(ROOT, decodeURIComponent(u.pathname)); if (path.resolve(now[0]) === f) return r.fulfill({ contentType: 'text/html', body: now[1] });
    return fs.existsSync(f) ? r.fulfill({ contentType: TYPE[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' });
  });
  await page.emulateMedia({ media: 'print' });
  let bad = 0;
  for (const f of files) {
    const h0 = fs.readFileSync(f, 'utf8'); let dup = 0;
    let h = h0.replace(DUP, (m, a, L, x) => (x.toUpperCase() === L ? (dup++, a) : m));
    now = [f, h];
    await page.goto('http://papers.local/' + path.relative(ROOT, path.resolve(f)).split(path.sep).join('/')); await page.evaluate(() => document.fonts.ready);
    const { edits, left } = await page.evaluate(fitPage);
    h = apply(h, edits);
    if (h !== h0 || left.length) { bad++; console.log(f, [dup ? dup + ' second letters' : '', [...new Set(edits.map(e => e.q || 'card'))].join(','), left.length ? 'STILL OVER: ' + left.join('; ') : ''].filter(Boolean).join(' | ')); }
    if (h !== h0 && !check) fs.writeFileSync(f, h);
  }
  await b.close(); if (check && bad) process.exit(1);
})();
