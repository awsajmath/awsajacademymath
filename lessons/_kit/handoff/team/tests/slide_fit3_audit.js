// Slide fit part 3 audit (Tim, 5 Dec, night; handoff/slide-fit-3/STATUS.md):
// - overlap: no two boxes on a slide overlap (title bar, "I can" line, "Say it" strip, problem badge, the Steps / Regenerate
//   buttons, and each block of the problem: prompt, picture, problem line, answer box); on warm-up / check / exit boxes,
//   the same inside each box; on the You Do list, the rows and their buttons; nothing past the slide or its box;
// - picture rule: a one-problem slide (or a box) with one picture: the picture fills the height beside the words, or the
//   full width under them (at least RULE of the room the problem has);
// - buttons: every Steps / Regenerate button sits inside its own problem box (the box, the list row, or the slide under
//   its title bar).
// Measured in the player (A+ layout, guide open, "I can" on: ?stems=auto), in slide px (1600 x 900).
//   node slide_fit3_audit.js PORT [out.jsonl] [--sizes=1366x768,1920x1080] [--only=regex] [--every=N] [--part=i/n] [--jobs=4] [--sec=Learn]
// Writes one JSON line per hit; prints counts per check. Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2);
const PORT = +(args.find(a => /^\d+$/.test(a)) || 8977);
const OUT = args.find(a => /\.jsonl$/.test(a)) || '';
const opt = (k, d) => { const a = args.find(x => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const SEC = opt('sec', '');
const SIZES = opt('sizes', '1366x768,1920x1080').split(',').map(s => s.split('x').map(Number));
const ONLY = new RegExp(opt('only', '.'));
const EVERY = +opt('every', 1), JOBS = +opt('jobs', 4);
const ROOT = path.resolve(__dirname, '../../../../..');
const wait = ms => new Promise(r => setTimeout(r, ms));

const LESSONS = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(pk|k|g\d)-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html')))
  .sort().filter(d => ONLY.test(d)).filter((d, i) => i % EVERY === 0)
  .filter((d, i) => { const m = /^(\d+)\/(\d+)$/.exec(opt('part', '')); return !m || i % +m[2] === +m[1] - 1; });   // --part=1/3: every 3rd lesson from the 1st

// in the page: measure the slide shown now
const MEASURE = (RULE) => {
  const P = window.AwsajPlayer, sec = P.slides[P.nav.cur()], stage = document.getElementById('stage');
  const T = stage.getBoundingClientRect(), k = T.width / 1600;
  const R = r => ({ x: (r.left - T.left) / k, y: (r.top - T.top) / k, w: r.width / k, h: r.height / k });
  const vis = e => { if (!e) return false; const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return false; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  const SKIP = '.rgb, .psb, .pm, template, style, script, .fillwork, .ps-layer, #ydpop';
  // the ink of an element: its text lines, pictures, answer boxes (not inside svg)
  function ink(root, skip) {
    const rs = [], add = r => { if (r.width > 1 && r.height > 1) rs.push(r); };
    const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || p.closest(SKIP) || (skip && p.closest(skip)) || p.closest('svg')) continue;
      if (getComputedStyle(p).visibility === 'hidden') continue;
      // a text line's box is taller than its letters (the font's line gap above and below): 12% off each side
      const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(r => add(new DOMRect(r.left, r.top + r.height * 0.12, r.width, r.height * 0.76)));
    }
    root.querySelectorAll('img, svg, canvas, .sbox, .jbox, td, th').forEach(e => {
      if (e.closest(SKIP) || (skip && e.closest(skip)) || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg'))) return;
      if (getComputedStyle(e).visibility === 'hidden') return; add(e.getBoundingClientRect()); });
    if (root.matches && root.matches('img, svg, canvas, .sbox, .jbox')) add(root.getBoundingClientRect());
    if (!rs.length) return null;
    const x0 = Math.min(...rs.map(r => r.left)), y0 = Math.min(...rs.map(r => r.top)), x1 = Math.max(...rs.map(r => r.right)), y1 = Math.max(...rs.map(r => r.bottom));
    const u = R({ left: x0, top: y0, width: x1 - x0, height: y1 - y0 }); u.rs = rs.map(R); return u;
  }
  const txt = e => (e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 50);
  const ov1 = (a, b, t) => Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > t && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > t;
  // two boxes overlap when any of their parts do (a block's text lines, pictures and answer boxes, not the block's outline)
  const ov = (a, b, t) => ov1(a, b, t) && (a.rs || [a]).some(x => (b.rs || [b]).some(y => ov1(x, y, t)));
  // how deep the overlap is (slide px): the larger of the smaller side of each overlapping pair of parts
  const depth = (a, b) => { let m = 0; (a.rs || [a]).forEach(x => (b.rs || [b]).forEach(y => {
    const w = Math.min(x.x + x.w, y.x + y.w) - Math.max(x.x, y.x), h = Math.min(x.y + x.h, y.y + y.h) - Math.max(x.y, y.y);
    if (w > 0 && h > 0) m = Math.max(m, Math.min(w, h)); })); return Math.round(m); };
  const out = (a, b, t) => a.x < b.x - t || a.y < b.y - t || a.x + a.w > b.x + b.w + t || a.y + a.h > b.y + b.h + t;
  const hits = [];
  const btns = host => [...host.querySelectorAll('.rgb-b, .ps-btn, .pm-b')].filter(b => vis(b) && !b.closest('.rgb-all[style*="none"]') && !b.closest('.ps-layer'))
    .filter(b => { const c = b.closest('.rgb, .psb, .pm'); const h = c && (c.parentElement.closest('.wcell, .ccell, .ecell, .acell, .ylist > li, section')); return h === host || (!h && host === sec); })
    .map(b => ({ kind: 'button', name: (b.textContent || b.title || '').trim().slice(0, 12), r: R(b.getBoundingClientRect()), el: b }));
  const blocks = (area, skip) => { const inn = area && (area.querySelector(':scope > .fillin') || area); if (!inn) return [];
    return [...inn.children].filter(e => vis(e) && !e.matches(SKIP)).map(e => ({ kind: e.matches('.pvis, .evis, .cvis, .wvis, .avis, .lvis, .learn:has(> .lvis)') ? 'picture' : 'words', name: e.className.split(' ')[0] + ':' + txt(e), r: ink(e, skip), el: e })).filter(x => x.r); };
  const pairCheck = (items, where) => {
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const a = items[i], b = items[j];
      if (a.kind === 'button' && b.kind === 'button') continue;
      if (ov(a.r, b.r, 3)) hits.push({ check: 'overlap', where, a: a.kind + ' ' + a.name, b: b.kind + ' ' + b.name, px: depth(a.r, b.r) });
    }
  };
  const S = { x: 0, y: 0, w: 1600, h: 900 };
  let picRule = null;
  const rule = (area, items, where) => {
    const pics = items.filter(x => x.kind === 'picture'), words = items.filter(x => x.kind === 'words');
    if (pics.length !== 1 || !words.length) return;
    const A = R(area.getBoundingClientRect()), p = pics[0].r;
    const fh = p.h / A.h, fw = p.w / A.w, beside = words.every(w => w.r.x + w.r.w <= p.x + 3 || w.r.x >= p.x + p.w - 3);
    const okk = fh >= RULE - 0.005 || fw >= RULE - 0.005;
    const rec = { where, fh: +fh.toFixed(3), fw: +fw.toFixed(3), beside, ar: +(p.w / p.h).toFixed(2), pass: okk };
    if (where === 'slide') picRule = rec;
    if (!okk) hits.push(Object.assign({ check: 'picture' }, rec));
    return rec;
  };
  const cells = [...sec.querySelectorAll('.w4grid > .wcell, .agrid > .acell, .cgrid > .ccell, .egrid > .ecell')].filter(vis);
  const top = [];
  const bar = sec.querySelector(':scope > .bar'); if (vis(bar)) top.push({ kind: 'bar', name: 'title bar', r: R(bar.getBoundingClientRect()) });
  const sl = document.getElementById('stemLayer');
  if (sl && !sl.hidden) {
    // the "I can" line: its chip and its words (cut off with an ellipsis at the strip's end)
    const ic = sl.querySelector('.st-ican'); if (vis(ic)) { const cb = ic.querySelector('b'), sp = ic.querySelector('span'), r = ink(ic);
      if (r && cb && sp) { const a = R(cb.getBoundingClientRect()), s0 = R(sp.getBoundingClientRect()), t = ink(sp);
        const sw = t ? { x: s0.x, y: s0.y, w: Math.min(s0.w, t.x + t.w - s0.x), h: s0.h } : s0;
        r.rs = [a, sw]; r.x = a.x; r.w = sw.x + sw.w - a.x; }
      if (r) top.push({ kind: 'ican', name: 'I can', r }); }
    const sy = sl.querySelector('.st-say'); if (vis(sy)) top.push({ kind: 'say', name: 'Say it', r: R(sy.getBoundingClientRect()) });
  }
  sec.querySelectorAll(':scope > .badge, :scope > .enrbadge').forEach(e => { if (vis(e)) top.push({ kind: 'badge', name: 'badge ' + txt(e), r: R(e.getBoundingClientRect()) }); });
  const rules = [];
  if (cells.length) {
    pairCheck(top, 'slide');
    cells.forEach((c, ci) => {
      const cr = R(c.getBoundingClientRect()), where = (c.className.match(/\b(wcell|acell|ccell|ecell)\b/) || [''])[0] + ' ' + (ci + 1);
      const own = [];
      c.querySelectorAll(':scope > .wtag, :scope > .badge, :scope > .aval').forEach(e => { if (vis(e)) own.push({ kind: e.matches('.aval') ? 'answer' : 'label', name: (e.className.split(' ')[0]) + ' ' + txt(e), r: e.matches('.aval') ? ink(e) || R(e.getBoundingClientRect()) : R(e.getBoundingClientRect()) }); });
      const area = c.querySelector(':scope > .fillarea'); const bl = blocks(area || c, '.wtag, .badge, .aval');
      const bt = btns(c);
      const items = own.concat(bl, bt);
      pairCheck(items, where);
      items.forEach(x => { if (out(x.r, cr, 3)) hits.push({ check: 'past box', where, a: x.kind + ' ' + x.name }); });
      top.forEach(t => { if (ov(t.r, cr, 3)) hits.push({ check: 'overlap', where, a: t.kind + ' ' + t.name, b: 'box' }); });
      if (area && !c.matches('.acell')) { const r = rule(area, bl, where); if (r) rules.push(r); }
    });
  } else {
    const area = sec.querySelector(':scope > .fillarea');
    const list = sec.querySelector('.ylist');
    let items = top.slice();
    if (list) {
      const lis = [...list.querySelectorAll(':scope > li')].filter(vis);
      const lead = area ? [...(area.querySelector(':scope > .fillin') || area).children].filter(e => vis(e) && !e.contains(list) && !e.matches(SKIP)) : [];
      lead.forEach(e => { const r = ink(e); if (r) items.push({ kind: 'words', name: txt(e), r }); });
      lis.forEach((li, i) => { const r = ink(li); if (r) items.push({ kind: 'row', name: (i + 1) + ' ' + txt(li), r });
        const lr = R(li.getBoundingClientRect());
        btns(li).forEach(b => { items.push(b); if (out(b.r, lr, 3)) hits.push({ check: 'button outside', where: 'row ' + (i + 1), a: b.name }); }); });
    } else {
      const bl = blocks(area || sec, '.bar, .badge, .enrbadge, .answer');
      items = items.concat(bl);
      if (area && !/Title|Answer/.test(sec.dataset.sec)) { const r = rule(area, bl, 'slide'); if (r) rules.push(r); }
    }
    const bt = btns(sec); items = items.concat(bt);
    // buttons inside the problem's room: under the title bar (and the "I can" line), inside the slide
    const under = Math.max(0, ...top.filter(t => t.kind === 'bar' || t.kind === 'ican').map(t => t.r.y + t.r.h));
    bt.forEach(b => { if (b.r.y < under - 2 || out(b.r, S, 0)) hits.push({ check: 'button outside', where: 'slide', a: b.name }); });
    pairCheck(items, 'slide');
  }
  // the same in cells: every button inside its box
  cells.forEach((c, ci) => { const cr = R(c.getBoundingClientRect()); btns(c).forEach(b => { if (out(b.r, cr, 2)) hits.push({ check: 'button outside', where: 'box ' + (ci + 1), a: b.name }); }); });
  // nothing past the slide
  const all = [...sec.querySelectorAll('.fillin > *, .wtag, .aval, .badge, .rgb-b, .ps-btn, .pm-b')].filter(e => vis(e) && !e.closest('.ps-layer, template'));
  all.forEach(e => { const r = e.matches('.rgb-b, .ps-btn, .pm-b, .badge, .wtag') ? R(e.getBoundingClientRect()) : ink(e); if (r && out(r, S, 3)) hits.push({ check: 'past slide', where: 'slide', a: e.className.split(' ')[0] + ' ' + txt(e) }); });
  return { sec: sec.dataset.sec, hits, rules };
};

module.exports = { MEASURE };
if (require.main === module) (async () => {
  const b = await chromium.launch();
  const queue = [];
  LESSONS.forEach(slug => SIZES.forEach(([w, h]) => queue.push({ slug, w, h })));
  const counts = {}, rules = { slide: [0, 0], box: [0, 0] };
  let done = 0, errors = 0;
  const outF = OUT ? fs.createWriteStream(OUT) : null;
  async function worker() {
    for (;;) {
      const job = queue.shift(); if (!job) return;
      const ctx = await b.newContext({ viewport: { width: job.w, height: job.h } }); const p = await ctx.newPage();
      const lr = { slide: [0, 0], box: [0, 0] };
      try {
        await p.goto(`http://localhost:${PORT}/lessons/${job.slug}/index.html?stems=auto`, { waitUntil: 'load', timeout: 60000 });
        await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajPlayer.slides, null, { timeout: 30000 });
        await p.waitForFunction(() => (!document.querySelector('script[src*="probsteps"]') || (window.AwsajSteps && window.AwsajSteps.ready)), null, { timeout: 20000 }).catch(() => {});
        await wait(600);
        const n = await p.evaluate(() => window.AwsajPlayer.slides.length);
        const secs = await p.evaluate(() => window.AwsajPlayer.slides.map(s => s.dataset.sec));
        for (let i = 0; i < n; i++) {
          if (SEC && secs[i] !== SEC) continue;      // --sec=Learn: measure only that section's slides
          await p.evaluate(i => window.AwsajPlayer.show(i), i);
          await wait(220);
          let m = await p.evaluate(MEASURE, 0.85);
          if (m.hits.length) { await wait(500); m = await p.evaluate(MEASURE, 0.85); }      // late fills (fonts, Steps column): measure again
          if (m.sec === 'Title') continue;
          m.rules.forEach(r => { const g = r.where === 'slide' ? 'slide' : 'box'; rules[g][0]++; lr[g][0]++; if (r.pass) { rules[g][1]++; lr[g][1]++; } });
          m.hits.forEach(hh => { const key = hh.check + (hh.check === 'picture' ? (hh.where === 'slide' ? ' (slide)' : ' (box)') : ''); counts[key] = (counts[key] || 0) + 1;
            if (outF) outF.write(JSON.stringify(Object.assign({ slug: job.slug, vp: job.w, slide: i + 1, sec: m.sec }, hh)) + '\n'); });
        }
      } catch (e) { errors++; console.log('  ERROR', job.slug, job.w, e.message.split('\n')[0]); }
      if (outF) outF.write(JSON.stringify({ slug: job.slug, vp: job.w, check: 'done', rules: lr }) + '\n');
      await ctx.close(); done++;
      if (done % 50 === 0) console.log(`  ${done} / ${LESSONS.length * SIZES.length}`, JSON.stringify(counts));
    }
  }
  await Promise.all(Array.from({ length: JOBS }, worker));
  await b.close(); if (outF) outF.end();
  console.log(`lessons ${LESSONS.length}, sizes ${SIZES.map(s => s.join('x')).join(' ')}, errors ${errors}`);
  console.log(`picture rule: one-problem slides ${rules.slide[1]} of ${rules.slide[0]} pass; boxes ${rules.box[1]} of ${rules.box[0]} pass`);
  Object.keys(counts).sort().forEach(k => console.log(`  ${k}: ${counts[k]}`));
  console.log('RESULT ' + JSON.stringify({ counts, rules, errors }));
})();
