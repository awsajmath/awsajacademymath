// Detectors (a)-(d) over every lesson folder (lessons/*/index.html + sheet.html). Tim, 27 Nov: "Identify a set" Check.
//   node sweep.js PORT REPO_ROOT OUT.json [filterSubstr] [--workers=6]
// Serve the repo root first:  python3 -m http.server PORT
// (a) bestname : a best-tool / support-tool button whose visible name is not the catalogue tool name (a config label leaking)
//                -- every .gbest/.gstool in the lesson's guide notes is filled with the player's own bestFill, then checked
// (b) clip     : picture content cut by its svg viewport (nested <svg> or the picture's own svg), or spilling over the card
//                frame it sits in (frame rect + inner picture), or the picture wider/taller than its sheet cell
// (c) target   : "circle the one that is the same / match" target card (yellow #fff7d6) in ONE ROW with the choice cards
//                and not set apart (gap target->choices not clearly bigger than between choices, no divider)
// (d) badge    : problem badge (sheet .num, slide .badge) crossing its cell border; player 💬 sheet chips (L.sheetMap)
//                sitting on a cell border or on the neighbouring cell
const {chromium} = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
const [PORT, ROOT, OUT] = process.argv.slice(2, 5);
const opt = {}; let filter = '';
process.argv.slice(5).forEach(a => { const m = a.match(/^--(\w+)=(.*)$/); if (m) opt[m[1]] = m[2]; else filter = a; });
const W = +(opt.workers || 6);
const slugs = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html')) && (!filter || d.includes(filter))).sort();

// ---- in-page: svg geometry checks (b, c) over a root element ----
function geo(root, where) {
  const out = { clip: [], target: [] };
  const sw = el => parseFloat(el.getAttribute('stroke-width') || getComputedStyle(el).strokeWidth || 0) || 0;
  const scaleOf = el => { const m = el.getScreenCTM && el.getScreenCTM(); return m ? Math.hypot(m.a, m.b) : 1; };
  const qOf = el => { const c = el.closest('[data-q], .cell, .ccell, .acell, .ycell, section'); const t = c && (c.querySelector('.qtxt, .ctxt, .ytxt, .q, .bar') || c); return (c && c.dataset && c.dataset.q ? c.dataset.q + ' ' : '') + ((t && t.textContent) || '').trim().slice(0, 60); };
  const LEAF = 'rect,circle,ellipse,polygon,polyline,path,line,text,image';
  // (b1) clipped by a viewport: each leaf vs its nearest svg ancestor
  root.querySelectorAll('svg').forEach(sv => {
    // a nested <svg>: Chrome's getBoundingClientRect gives the box of its CONTENT, not its viewport, so a stroke on the
    // content's edge read as "cut" (pictures2, 28 Nov: the 6.8 px weight handles). Use the viewport (x, y, width, height).
    const vp = el => { const m = el.parentNode.getScreenCTM(); if (!m) return el.getBoundingClientRect();
      const x = el.x.baseVal.value, y = el.y.baseVal.value, w = el.width.baseVal.value, h = el.height.baseVal.value;
      const P = [[x, y], [x + w, y], [x, y + h], [x + w, y + h]].map(([a, c]) => [m.a * a + m.c * c + m.e, m.b * a + m.d * c + m.f]);
      const X = P.map(q => q[0]), Y = P.map(q => q[1]); const l = Math.min(...X), t = Math.min(...Y), r = Math.max(...X), b = Math.max(...Y);
      return { left: l, top: t, right: r, bottom: b, width: r - l, height: b - t }; };
    const R = sv.parentElement.closest('svg') ? vp(sv) : sv.getBoundingClientRect(); if (R.width < 8 || R.height < 8) return;
    if (getComputedStyle(sv).overflow === 'visible' && sv.parentElement.closest('svg')) return;
    let worst = 0, what = '';
    [...sv.children].forEach(function walk(el) {
      if (el.tagName === 'svg') return;                    // its own viewport, checked on its own
      if (/^(defs|clipPath|mask|pattern|symbol|marker)$/.test(el.tagName)) return;
      if (el.hasAttribute('clip-path') || el.hasAttribute('mask')) return;      // clipped on purpose (water in a glass)
      if (el.tagName === 'g' || el.tagName === 'a') return [...el.children].forEach(walk);
      if (!el.matches(LEAF)) return;
      const fill = el.getAttribute('fill'), stroke = el.getAttribute('stroke');
      if (fill === 'none' && (!stroke || stroke === 'none')) return;
      if ((el.getAttribute('opacity') || '1') === '0') return;
      const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
      const s = (stroke && stroke !== 'none' ? sw(el) / 2 : 0) * scaleOf(el);
      // text: only the ink width matters (its box carries the font's ascent / descent, which is not drawn)
      // A TURNED text (an axis title) shows its ascent / descent sideways, so the same rule must drop them there too:
      // its ink box is the glyph run along the baseline, 0.8 em up and 0.25 em down, mapped to the screen (pictures2).
      const tm = el.tagName === 'text' && el.getScreenCTM(), turned = tm && Math.abs(tm.b) > 0.5 * Math.hypot(tm.a, tm.b);
      const inkTurned = () => { const bb = el.getBBox(), fs = parseFloat(getComputedStyle(el).fontSize) || 16;
        const y = el.y && el.y.baseVal.numberOfItems ? el.y.baseVal.getItem(0).value : 0;
        const P = [[bb.x, y - 0.8 * fs], [bb.x + bb.width, y - 0.8 * fs], [bb.x, y + 0.25 * fs], [bb.x + bb.width, y + 0.25 * fs]]
          .map(([a, c]) => [tm.a * a + tm.c * c + tm.e, tm.b * a + tm.d * c + tm.f]);
        const X = P.map(q => q[0]), Y = P.map(q => q[1]);
        return Math.max(R.left - Math.min(...X), Math.max(...X) - R.right, R.top - Math.min(...Y), Math.max(...Y) - R.bottom); };
      const over = el.tagName === 'text' ? (turned ? inkTurned() : Math.max(R.left - r.left, r.right - R.right))
        : Math.max(R.left - (r.left - s), (r.right + s) - R.right, R.top - (r.top - s), (r.bottom + s) - R.bottom);
      const size = Math.max(r.width, r.height, 1);
      // big background rects that fill the whole viewport are intended (bleed); count only real cuts
      if (over > Math.max(2, 0.06 * size) && over > worst && !(r.width >= R.width * 0.98 && r.height >= R.height * 0.98)) { worst = over; what = el.tagName; }
    });
    if (worst) out.clip.push({ where, kind: 'viewport', px: +worst.toFixed(1), el: what, q: qOf(sv) });
  });
  // (b2) picture spilling over its card frame: a rect that is the first child, followed by the picture (g or svg)
  root.querySelectorAll('svg > rect:first-child, g > rect:first-child').forEach(fr => {
    const nx = fr.nextElementSibling; if (!nx || !/^(g|svg)$/.test(nx.tagName)) return;
    const rx = parseFloat(fr.getAttribute('rx') || 0); if (!(rx > 0)) return;           // card frames are rounded
    const F = fr.getBoundingClientRect(); if (F.width < 10) return;
    let worst = 0;
    nx.querySelectorAll(LEAF).forEach(el => {
      if (el.closest('[clip-path], [mask], defs, clipPath, pattern, mask, symbol, marker')) return;
      const fill = el.getAttribute('fill'), stroke = el.getAttribute('stroke');
      if (fill === 'none' && (!stroke || stroke === 'none')) return;
      const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
      const over = Math.max(F.left - r.left, r.right - F.right, F.top - r.top, r.bottom - F.bottom);
      if (over > Math.max(2, 0.04 * F.width)) worst = Math.max(worst, over);
    });
    if (worst) out.clip.push({ where, kind: 'frame-spill', px: +worst.toFixed(1), q: qOf(fr) });
  });
  // (c) target card in one row with the choices
  root.querySelectorAll('rect[fill="#fff7d6"], rect[fill="#FFF7D6"]').forEach(t => {
    const top = t.ownerSVGElement && (t.closest('.vis, .cvis, .avis, .yvis, .vis2') || t.ownerSVGElement); const T = t.getBoundingClientRect();
    if (!top || T.width < 8) return;
    const svgTop = [...top.querySelectorAll('svg')].concat(top.tagName === 'svg' ? [top] : []);
    const cards = [...top.querySelectorAll('rect[rx]')].filter(r => r !== t && r.getAttribute('fill') !== '#fff7d6' && /#777|#9aa3ad|#888/i.test(r.getAttribute('stroke') || ''))
      .map(r => r.getBoundingClientRect()).filter(r => r.width > T.width * 0.4 && r.width < T.width * 2.5 && r.top < T.bottom && r.bottom > T.top && r.left >= T.right - 1)
      .sort((a, b) => a.left - b.left);
    if (!cards.length) return;
    const gapT = cards[0].left - T.right, gaps = cards.slice(1).map((c, i) => c.left - cards[i].right), gapC = gaps.length ? Math.min(...gaps) : 0;
    const divider = [...top.querySelectorAll('line, rect, path')].some(el => { if (el.dataset && el.dataset.sep) return true; const r = el.getBoundingClientRect();
      return r.left >= T.right - 1 && r.right <= cards[0].left + 1 && r.height > T.height * 0.6 && r.width < 12; });
    if (!divider && gapT < Math.max(gapC * 1.8, T.width * 0.45)) out.target.push({ where, gapT: +gapT.toFixed(1), gapC: +gapC.toFixed(1), q: qOf(t) });
  });
  return out;
}

// ---- in-page: (d) badges vs cell borders ----
function badges(root, where, sel, cellSel) {
  const bad = [];
  root.querySelectorAll(sel).forEach(b => {
    const c = b.closest(cellSel); if (!c) return;
    const B = b.getBoundingClientRect(), C = c.getBoundingClientRect(), cs = getComputedStyle(c);
    if (!B.width || !C.width) return;
    const bl = parseFloat(cs.borderLeftWidth) || 0, bt = parseFloat(cs.borderTopWidth) || 0;
    const over = Math.max(C.left + bl - B.left, C.top + bt - B.top, B.right - (C.right - (parseFloat(cs.borderRightWidth) || 0)));
    if (over > 0.5) bad.push({ where, badge: b.textContent.trim().slice(0, 4), px: +over.toFixed(1) });
  });
  return bad;
}

// ---- in-page: (a) best-tool names ----
function bestNames() {
  const AP = window.AwsajPlayer || {}, T = AP.TOOLS || {}, L = window.LESSON || {};
  if (!AP.bestFill) return { err: 'no bestFill' };
  const htmls = [];
  const g = L.guide || {}; Object.values(g).forEach(h => typeof h === 'string' && htmls.push(h));
  (L.guideSlides || []).forEach(h => typeof h === 'string' && htmls.push(h));
  Object.values(L.guideProblems || {}).forEach(p => p && typeof p.html === 'string' && htmls.push(p.html));
  const strip = s => String(s || '').replace(/[\u{1F000}-\u{1FFFF}☀-➿️]/gu, '').replace(/\s+/g, ' ').trim();
  const bad = [], seen = new Set(); let n = 0;
  htmls.forEach(h => {
    const d = document.createElement('div'); d.innerHTML = h;
    d.querySelectorAll('.gbest, .gstool').forEach(el => {
      const key = el.outerHTML; if (seen.has(key)) return; seen.add(key);
      AP.bestFill(el);
      let meta = {}; try { meta = JSON.parse(el.dataset.meta || '{}') || {}; } catch (e) { }
      el.querySelectorAll('.gbb').forEach(b => {
        n++;
        const k = b.dataset.k, want = strip(T[k] ? T[k][0] : (meta[k] && meta[k].name) || k), g = b.querySelector('.gbt'), got = strip(g ? [...g.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('') : '');
        if (got !== want) bad.push({ k, shown: got, tool: want });
      });
    });
  });
  return { n, bad };
}

async function one(page, slug) {
  const R = { slug, a: null, b: [], c: [], d: [], err: [] };
  const base = `http://127.0.0.1:${PORT}/lessons/${slug}/`;
  try {
    // sheet.html as printed (all pages visible)
    await page.goto(base + 'sheet.html', { waitUntil: 'load', timeout: 30000 }); await page.waitForTimeout(150);
    const s = await page.evaluate(([g, bd]) => { const geo = eval('(' + g + ')'), badges = eval('(' + bd + ')');
      const o = geo(document.body, 'sheet');
      // the picture bigger than its cell (cut by the cell)
      document.querySelectorAll('.cell .vis > svg, .cell .vis > img').forEach(v => { const c = v.closest('.cell'), V = v.getBoundingClientRect(), C = c.getBoundingClientRect();
        const over = Math.max(C.left - V.left, V.right - C.right, V.bottom - C.bottom); if (over > 2) o.clip.push({ where: 'sheet', kind: 'cell', px: +over.toFixed(1), q: (c.dataset.q || '') + ' ' + ((c.querySelector('.qtxt') || {}).textContent || '').slice(0, 50) }); });
      o.badge = badges(document.body, 'sheet', '.cell > .num', '.cell'); return o; }, [geo.toString(), badges.toString()]);
    R.b.push(...s.clip); R.c.push(...s.target); R.d.push(...s.badge);
  } catch (e) { R.err.push('sheet: ' + String(e.message).split('\n')[0].slice(0, 120)); }
  try {
    await page.goto(base + '#slides', { waitUntil: 'load', timeout: 30000 }); await page.waitForSelector('#count', { timeout: 10000 }); await page.waitForTimeout(300);
    R.a = await page.evaluate(bestNames);
    // every slide visible at once, for the svg checks and the slide badges
    await page.addStyleTag({ content: '#stage > section{display:block!important;position:relative!important;visibility:visible!important;opacity:1!important;transform:none!important;left:auto!important;top:auto!important}' });
    await page.waitForTimeout(100);
    const s = await page.evaluate(([g, bd]) => { const geo = eval('(' + g + ')'), badges = eval('(' + bd + ')'); const o = { clip: [], target: [], badge: [] };
      document.querySelectorAll('#stage > section').forEach((sec, i) => { const r = geo(sec, 'slide ' + (i + 1)); o.clip.push(...r.clip); o.target.push(...r.target);
        o.badge.push(...badges(sec, 'slide ' + (i + 1), '.badge', '.ccell, .acell, .wcell, .ycell, .cell')); });
      return o; }, [geo.toString(), badges.toString()]);
    R.b.push(...s.clip); R.c.push(...s.target); R.d.push(...s.badge);
  } catch (e) { R.err.push('slides: ' + String(e.message).split('\n')[0].slice(0, 120)); }
  try {   // (d) the player's 💬 chips on the sheet view, measured: on a cell border or on the neighbouring cell
    await page.goto('about:blank'); await page.goto(base + '#sheet', { waitUntil: 'load', timeout: 30000 });
    await page.waitForSelector('.sqfb', { timeout: 8000 }).catch(() => { }); await page.waitForTimeout(200);
    R.d.push(...await page.evaluate(() => { const L = window.LESSON || {}, M = L.sheetMap || [], out = [];
      const pages = [...document.querySelectorAll('#sheet .spage')];
      document.querySelectorAll('.sqfb').forEach(ch => { const [p, q] = ch.dataset.id.split('|'); const pg = pages[+p]; if (!pg) return;
        const P = pg.getBoundingClientRect(), C = ch.getBoundingClientRect();
        const box = m => ({ l: P.left + m.l * P.width, r: P.left + m.r * P.width, t: P.top + m.t * P.height, b: P.top + m.b * P.height });
        const me = M.find(m => m.p === +p && m.q === q); if (!me) return; const cell = box(me);
        const hits = (a, b) => a.left < b.r - 1 && a.right > b.l + 1 && a.top < b.b - 1 && a.bottom > b.t + 1;
        const onBorder = (C.left < cell.l && C.right > cell.l) || (C.top < cell.t && C.bottom > cell.t) || (C.left < cell.r && C.right > cell.r);
        const onOther = M.some(o => o !== me && o.p === +p && hits(C, box(o)));
        if (onBorder || onOther) out.push({ where: 'player-sheet', badge: '💬 ' + q, onBorder, onOther });
      }); return out; }));
  } catch (e) { R.err.push('player sheet: ' + String(e.message).split('\n')[0].slice(0, 120)); }
  return R;
}

(async () => {
  const b = await chromium.launch();
  const res = {}; let i = 0;
  async function worker() {
    const ctx = await b.newContext({ viewport: { width: 1400, height: 900 } }); const page = await ctx.newPage();
    page.on('dialog', d => d.dismiss().catch(() => { }));
    while (i < slugs.length) { const s = slugs[i++]; res[s] = await one(page, s); if (i % 50 === 0) process.stderr.write(i + ' '); }
    await ctx.close();
  }
  await Promise.all(Array.from({ length: W }, worker));
  await b.close();
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  const L = Object.values(res), cnt = f => L.filter(f).length, sum = f => L.reduce((a, r) => a + f(r), 0);
  console.log(`lessons ${L.length}`);
  console.log(`(a) best-tool name != tool name : ${cnt(r => r.a && r.a.bad && r.a.bad.length)} lessons, ${sum(r => r.a && r.a.bad ? r.a.bad.length : 0)} buttons (of ${sum(r => r.a && r.a.n || 0)})`);
  const bk = k => L.filter(r => r.b.some(x => x.kind === k));
  console.log(`(b) clipped pictures : viewport ${bk('viewport').length} lessons (${sum(r => r.b.filter(x => x.kind === 'viewport').length)}), frame-spill ${bk('frame-spill').length} lessons (${sum(r => r.b.filter(x => x.kind === 'frame-spill').length)}), cell ${bk('cell').length} lessons (${sum(r => r.b.filter(x => x.kind === 'cell').length)})`);
  console.log(`(c) target not set apart : ${cnt(r => r.c.length)} lessons, ${sum(r => r.c.length)} pictures`);
  const dk = w => L.filter(r => r.d.some(x => w(x.where)));
  console.log(`(d) badges on cell borders : sheet .num ${dk(w => w === 'sheet').length} lessons, slide badges ${dk(w => /^slide/.test(w)).length} lessons, player 💬 chips ${dk(w => w === 'player-sheet').length} lessons (${sum(r => r.d.filter(x => x.where === 'player-sheet').length)} chips)`);
  console.log(`errors: ${cnt(r => r.err.length)}`);
})();
