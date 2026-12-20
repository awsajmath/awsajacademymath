// The grade page lesson list, week by week (Tim, 4 Dec: option 2b, handoff/mockups/lesson-list/option-2b.png), on the site
// (root index.html):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/lessonlist_test.js PORT [--no-shots]
// For every grade, every domain block and every pacing (Standard, Priority, Essential), at 1366 px:
//  - units never interleave: once a unit's lessons stop, they never start again in the block; the at-a-glance unit bars
//    (B2 progress bars, 13 Dec) sit one under another, one row per unit, in the same order, without overlapping
//  - each unit's start card comes right before its first lesson; its STOP card (post-assessment) after its last lesson
//  - each lesson of the pacing appears in exactly one block (weeks shared by two domains are split at the domain exam)
//  - the pacing tab counts equal the lessons listed (no domain exam or MAP entries are counted or listed)
//  - every Sheet / Slides / Print / Group button links to a real file
//  - wording: no "Review and support lessons", no "lesson to build", no "test", no em dash
//  - each unit has its own color (Tim, 4 Dec): neighboring units differ, a unit keeps its color on every pacing and in every
//    domain; unit text and buttons have contrast >= 4.5 (bar, card title and kicker, pre/post buttons, the "Unit:" line)
// At 390 px (every grade and block, Standard pacing): no sideways scroll, nothing past the right edge, buttons >= 44 px.
// Dark color scheme: the unit card text is readable (contrast >= 4.5) in every block of Grades 3 and 5.
// Screenshots -> lessons/_kit/handoff/team/qa/lessonlist/.
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8841);
const BASE = `http://127.0.0.1:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
const SHOTS = argv.includes('--no-shots') ? null : path.resolve(__dirname, '../qa/lessonlist');
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], PACES = ['Standard', 'Priority', 'Essential'];

async function open(b, W, H, theme) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: theme || 'light' });
  await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('llInit')) { localStorage.clear(); sessionStorage.setItem('llInit', '1'); } } catch (e) { } });
  const p = await ctx.newPage();
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 15000 });
  return { ctx, p };
}
async function grade(p, g) {
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(150);
  await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]');
  await p.waitForFunction(() => !/Loading the lessons/.test(document.querySelector('#maLessonList').textContent), null, { timeout: 10000 });
}
const blocksOf = p => p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => e.dataset.unit));
async function pick(p, sel) { await p.click(sel); await p.waitForTimeout(60); }
// the pacing tabs (Tim, 4 Dec: the old look is back)
async function setPace(p, pace) { await pick(p, `#maUnits [data-pace-btn="${pace}"]`); }

// everything the checks need from the block on screen
const read = p => p.evaluate(() => {
  const L = document.querySelector('#maLessonList');
  const rows = [...L.querySelectorAll('[data-lesson-row]')].map(r => ({ u: r.dataset.lessonUnit || '', src: r.dataset.src, wk: r.dataset.week, other: r.dataset.other || '',
    title: r.querySelector('.t b').textContent, hrefs: [...r.querySelectorAll('a.ll-b')].map(a => a.getAttribute('href')), hw: !!r.querySelector('[data-hw-lesson]') }));
  const seq = [...L.querySelectorAll('[data-lesson-row], [data-unit-card], [data-unit-stop]')].map(e => e.dataset.unitCard ? 'card:' + e.dataset.unitCard : e.dataset.unitStop ? 'stop:' + e.dataset.unitStop : 'row:' + (e.dataset.lessonUnit || ''));
  const bars = [...L.querySelectorAll('[data-glance-unit]')].map(e => { const r = e.getBoundingClientRect(); return { u: e.dataset.glanceUnit, from: +e.dataset.from, to: +e.dataset.to, l: r.left, r: r.right, t: Math.round(r.top) }; });
  const U = document.querySelector('#maUnits');   // the pacing sits in the page header since 20 Dec (wave 2)
  const counts = Object.fromEntries([...U.querySelectorAll('[data-pace-count]')].map(e => [e.dataset.paceCount, parseInt(e.textContent.replace(/\D+/g, ''), 10)]));
  const pace = (U.querySelector('[data-pace]') || {}).dataset ? U.querySelector('[data-pace]').dataset.pace : '';
  const colors = [...L.querySelectorAll('[data-ucolor]')].map(e => [e.dataset.unitCard || e.dataset.unitStop || e.dataset.glanceUnit || e.dataset.lessonUnit, e.dataset.ucolor]);
  return { rows, seq, bars, counts, pace, colors, text: document.querySelector('#maUnits').innerText, enrich: L.dataset.kind === 'enrich' };
});
// every lesson of a pacing (domain exams and MAP left out), as "week:index" like data-src
const expected = (p, g, pace) => p.evaluate(([g, tr]) => { const pg = PAC.grades[g], out = [], kind = Object.values(pg.units).some(u => u.kind);
  const wn = x => parseInt(String(x).slice(1), 10);
  for (const w of pg.weeks || []) (((w.t || {})[tr] || {}).st || []).forEach((st, si) => {
    if (st.f === 'exam' || st.f === 'map' || /^domain exam/i.test(st.n || '')) return;
    const dom = Object.values(pg.units).some(u => u.kind === 'domain' && wn(u.a) <= wn(w.wk) && wn(w.wk) <= wn(u.z));
    const inBlock = kind ? Object.values(pg.units).some(u => wn(u.a) <= wn(w.wk) && wn(w.wk) <= wn(u.z) && ((u.kind === 'enrich') === (st.e != null) || (u.kind === 'enrich' && !dom))) : pg.units[st.b] != null;
    if (inBlock) out.push(w.wk + ':' + si); else out.push('!' + w.wk + ':' + si + ' ' + st.n);
  });
  return out; }, [g, pace.toLowerCase()]);

// text contrast of every unit colored element in the block on screen: [label, ratio]
const CONTRAST = () => {
  const rgb = s => (s.match(/[\d.]+/g) || []).slice(0, 3).map(Number), lum = a => { const [r, g, b] = a.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const cr = (f, bg) => { const a = lum(rgb(f)), d = lum(rgb(bg)); return (Math.max(a, d) + 0.05) / (Math.min(a, d) + 0.05); };
  const bgOf = e => { for (let x = e; x; x = x.parentElement) { const c = getComputedStyle(x).backgroundColor; if (c && !/rgba\(.*,\s*0\)$|transparent/.test(c)) return c; } return 'rgb(255,255,255)'; };
  const out = [], add = (label, e) => { if (e) out.push([label, +cr(getComputedStyle(e).color, bgOf(e)).toFixed(2)]); };
  document.querySelectorAll('#maLessonList .gb-ub').forEach(e => add('bar ' + e.dataset.glanceUnit, e.querySelector('strong')));
  document.querySelectorAll('#maLessonList .ll-ub').forEach(e => { const id = e.dataset.unitCard; add('card kicker ' + id, e.querySelector('.k')); add('card title ' + id, e.querySelector('h2 span'));
    add('card line ' + id, e.querySelector('.s')); e.querySelectorAll('.as-unit .as-b').forEach(b => add('pre button ' + id, b)); e.querySelectorAll('.as-strand .as-b').forEach(b => add('strand button ' + id, b)); });
  document.querySelectorAll('#maLessonList .ll-ue .as-b').forEach(b => add('post button ' + b.closest('.ll-ue').dataset.unitStop, b));
  document.querySelectorAll('#maLessonList .ll-ls:not(.o) small i').forEach(e => add('row unit ' + e.closest('.ll-ls').dataset.lessonUnit, e));
  return out;
};
const fileOk = h => { const m = /^lessons\/paper\/\?src=([^&#]+)/.exec(h); if (m) return fs.existsSync(path.join(ROOT, decodeURIComponent(m[1])));   // HW: the homework paper
  const f = h.split('#')[0]; return fs.existsSync(path.join(ROOT, f.endsWith('/') ? f + 'index.html' : f)); };

async function desktop(b) {
  const { ctx, p } = await open(b, 1366, 900);
  for (const g of GRADES) {
    await grade(p, g);
    const blocks = await blocksOf(p), seen = {}, nRows = {}, ucol = new Map();
    const FAM = c => (c === '5' ? '0' : c);   // teal and cyan count as alike
    for (const pace of PACES) {
      seen[pace] = new Map(); nRows[pace] = 0;
      // the pacing is set on a domain and kept for every block (the enrichment lessons follow it too)
      await pick(p, `#maUnits [data-unit="${blocks[0]}"]`); await setPace(p, pace);
      for (const blk of blocks) {
        await pick(p, `#maUnits [data-unit="${blk}"]`);
        const R = await read(p), L = `${g} ${blk} ${pace}`;
        ok(R.enrich || R.pace === pace, `${L}: pacing kept (${R.pace})`);
        // units never interleave
        const done = new Set(); let prev = null, bad = [];
        R.rows.filter(r => r.u).forEach(r => { if (r.u !== prev) { if (done.has(r.u)) bad.push(r.u); if (prev) done.add(prev); prev = r.u; } });
        ok(!bad.length, `${L}: units interleave (${bad.join(', ')})`);
        // the bars (B2 progress bars, 13 Dec): one row per unit, one under another, in lesson order, no overlap
        ok(new Set(R.bars.map(x => x.t)).size === R.bars.length, `${L}: one row per unit bar`);
        ok(R.bars.every((x, i) => !i || (x.from > R.bars[i - 1].to && x.t > R.bars[i - 1].t)), `${L}: unit bars one under another, in lesson order ${JSON.stringify(R.bars.map(x => [x.u, x.from, x.to]))}`);
        // start card right before the unit's first lesson, STOP card after its last
        for (const x of R.seq.filter(s => s.startsWith('card:'))) { const id = x.slice(5), i = R.seq.indexOf(x);
          ok(R.seq[i + 1] === 'row:' + id && R.seq.indexOf('row:' + id) === i + 1, `${L}: ${id} card right before its first lesson`); }
        for (const x of R.seq.filter(s => s.startsWith('stop:'))) { const id = x.slice(5), i = R.seq.indexOf(x);
          ok(R.seq.slice(i + 1).every(s => s !== 'row:' + id), `${L}: ${id} STOP card after its last lesson`); }
        const cards = R.seq.filter(s => s.startsWith('card:')).map(s => s.slice(5)), units = [...new Set(R.rows.filter(r => r.u).map(r => r.u))];
        ok(cards.length === units.length && units.every(u => cards.includes(u)), `${L}: one card per unit (${cards.length} cards, ${units.length} units)`);
        // counts: the tab says what is listed; no exams listed
        // re-audit 20 Dec (R01, home/when.js): the count is the domain's LESSONS; a lesson the calendar lists twice counts once
        const nDist = new Set(R.rows.map(r => String(r.title || '').toLowerCase())).size;
        if (!R.enrich) ok(R.counts[pace] === nDist, `${L}: tab count ${R.counts[pace]} = ${nDist} different lessons listed (${R.rows.length} rows)`);
        ok(!R.rows.some(r => /domain exam|^MAP\b/i.test(r.title)), `${L}: no domain exam or MAP rows`);
        // links
        const badL = R.rows.flatMap(r => r.hrefs).filter(h => !fileOk(h));
        ok(!badL.length, `${L}: every lesson button links to a real file (${badL.slice(0, 3).join(', ')})`);
        ok(R.rows.every(r => r.hrefs.length === 0 || (r.hrefs.some(h => /#slides$/.test(h)) && r.hrefs.some(h => /#print$/.test(h)) && r.hrefs.some(h => /group\.html$/.test(h)) && r.hw)), `${L}: lesson rows keep Sheet / Slides / Print / Group, plus HW (Tim, 4 Dec)`);
        // wording
        ok(!/Review and support lessons|lesson to build/i.test(R.text), `${L}: no "Review and support lessons" / "lesson to build"`);
        ok(!/\btests?\b/i.test(R.text), `${L}: says "assessment", never "test" (${(R.text.match(/.{20}\btests?\b.{20}/i) || [''])[0]})`);
        ok(!/\u2014/.test(R.text), `${L}: no em dash`);
        // unit colors: one per unit for the whole grade, neighbors differ, text readable
        const cbad = R.colors.filter(([id, c]) => { if (!ucol.has(id)) ucol.set(id, c); return ucol.get(id) !== c; });
        ok(!cbad.length, `${L}: a unit keeps one color (${cbad.slice(0, 2).join('; ')})`);
        const bc = R.bars.map(x => ucol.get(x.u));
        ok(bc.every((c, i) => c != null && (!i || FAM(c) !== FAM(bc[i - 1]))), `${L}: neighboring units have different colors ${JSON.stringify(R.bars.map((x, i) => [x.u, bc[i]]))}`);
        if (pace === 'Standard' || blk === blocks[0]) { const lo = (await p.evaluate(CONTRAST)).filter(([, v]) => v < 4.5);
          ok(!lo.length, `${L}: unit text contrast >= 4.5 (${lo.slice(0, 3).map(x => x.join(' ')).join('; ')})`); }
        R.rows.forEach(r => { const m = seen[pace]; m.set(r.src, (m.get(r.src) || []).concat(blk)); });
        nRows[pace] += R.rows.length;
      }
    }
    for (const pace of PACES) {
      const exp = await expected(p, g, pace), m = seen[pace], L = `${g} ${pace}`;
      const dup = [...m].filter(([, v]) => v.length > 1).map(([k, v]) => k + ' in ' + v.join('+'));
      const ghosts = exp.filter(x => x.startsWith('!'));
      const missing = exp.filter(x => !x.startsWith('!') && !m.has(x));
      const extra = [...m.keys()].filter(k => !exp.includes(k));
      ok(!dup.length, `${L}: each lesson in exactly one block (twice: ${dup.slice(0, 4).join('; ')})`);
      ok(!missing.length && !extra.length, `${L}: every lesson of the pacing is listed once (missing ${missing.slice(0, 4).join(', ')}; extra ${extra.slice(0, 4).join(', ')})`);
      if (ghosts.length) console.log(`  note ${L}: ${ghosts.length} pacing entries fall outside every block's weeks: ${ghosts.slice(0, 3).join('; ')}`);
      console.log(`  ${L}: ${nRows[pace]} lessons in ${blocks.length} blocks`);
    }
  }
  ok(!p.errs.length, `1366: console errors ${p.errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

async function phone(b) {  // (the Group planner below the list is its own component and is not checked here)
  const { ctx, p } = await open(b, 390, 844);
  for (const g of GRADES) {
    await grade(p, g);
    for (const blk of await blocksOf(p)) {
      await pick(p, `#maUnits [data-unit="${blk}"]`);
      if (await p.$('#maUnits [data-pace-btn]')) await setPace(p, 'Standard');
      const r = await p.evaluate(() => {
        const d = document.documentElement.scrollWidth - innerWidth;
        const over = [...document.querySelectorAll('#maUnits *')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return false;
          for (let x = e.parentElement; x && x !== document.body; x = x.parentElement) { const o = getComputedStyle(x).overflowX; if (o === 'hidden' || o === 'auto' || o === 'clip') { const b = x.getBoundingClientRect(); if (b.right <= innerWidth + 1) return false; } }
          return r.right > innerWidth + 1; }).slice(0, 3).map(e => e.className || e.tagName);
        const small = [...document.querySelectorAll('#maUnits nav button, #maLessonList a, #maLessonList button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 43.5; }).slice(0, 3).map(e => e.textContent.trim().slice(0, 20) + ' ' + Math.round(e.getBoundingClientRect().height));
        return { d, over, small };
      });
      const L = `390 ${g} ${blk}`;
      ok(r.d <= 1, `${L}: no sideways scroll (${r.d})`);
      ok(!r.over.length, `${L}: nothing past the right edge (${r.over.join(', ')})`);
      ok(!r.small.length, `${L}: targets >= 44 px (${r.small.join(', ')})`);
    }
  }
  ok(!p.errs.length, `390: console errors ${p.errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

// dark color scheme: the unit card text stays readable
async function dark(b) {
  const { ctx, p } = await open(b, 1366, 900, 'dark');
  for (const g of ['G3', 'G5']) {
    await grade(p, g);
    for (const blk of await blocksOf(p)) {
      await pick(p, `#maUnits [data-unit="${blk}"]`);
      const lo = (await p.evaluate(CONTRAST)).filter(([, v]) => v < 4.5);
      ok(!lo.length, `dark ${g} ${blk}: unit text contrast >= 4.5 (${lo.slice(0, 3).map(x => x.join(' ')).join('; ')})`);
    }
  }
  await grade(p, 'G5'); await pick(p, '#maUnits [data-unit="2"]');
  if (SHOTS) await p.screenshot({ path: path.join(SHOTS, 'g5-d2-dark.jpg'), type: 'jpeg', quality: 70 });
  ok(!p.errs.length, `dark: console errors ${p.errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  try { await desktop(b); await phone(b); await dark(b); }
  catch (e) { ok(false, 'crashed: ' + (e.stack || e)); }
  await b.close();
  console.log(`\nlessonlist_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
