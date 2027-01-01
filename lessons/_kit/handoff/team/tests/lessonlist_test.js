// The grade page's lessons (home/pacing.js; Tim, 23 Dec: one chart, three rows), on the site (root index.html):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/lessonlist_test.js PORT [grade,grade]
// For every grade, every domain, every unit and every pacing (Standard, Priority, Essential), at 1366 px:
//  - each lesson of the pacing appears in exactly one domain and one unit (or More lessons)
//  - a unit shows only its own lessons, in date order; its strand and pre-assessment come before them, its post-assessment after
//  - the pacing count equals the lessons listed (no domain exam or MAP entries are counted or listed)
//  - every button links to a real file; the row is one line (at 1600 px every button shows; at 1000 px and 390 px More opens the rest)
//  - wording: "assessment", never "test"; no em dash
// At 390 px (every grade and domain): no sideways scroll, nothing past the right edge, buttons >= 44 px.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8841);
const BASE = `http://127.0.0.1:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const GRADES = (argv.find(a => /^(PK|K|G\d)(,|$)/.test(a)) || 'PK,K,G1,G2,G3,G4,G5').split(','), PACES = ['Standard', 'Priority', 'Essential'];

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
  await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maLessonList [data-lesson-row]', { timeout: 15000 }); await p.waitForTimeout(400);
}
const blocksOf = p => p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => e.dataset.unit));
async function pick(p, sel) { await p.click(sel); await p.waitForTimeout(60); }
// the pacing tabs (Tim, 4 Dec: the old look is back)
async function setPace(p, pace) { await pick(p, `#maUnits [data-pace-btn="${pace}"]`); }

// everything the checks need from the domain on screen: each of its units is opened in turn
const read = p => p.evaluate(async () => {
  const U = document.querySelector('#maUnits'), wait = () => new Promise(r => setTimeout(r, 0)), ids = [...U.querySelectorAll('.pc-rw.un [data-gp-unit]')].map(e => e.dataset.gpUnit), units = []; let text = '';
  for (const id of ids) { U.querySelector(`.pc-rw.un [data-gp-unit="${id}"]`).click(); await wait(); const L = document.querySelector('#maLessonList');
    const rows = [...L.querySelectorAll('[data-lesson-row]')].map(r => ({ u: r.dataset.lessonUnit || '', j: +r.dataset.lessonRow, wk: r.dataset.week, iso: r.dataset.date, title: r.querySelector('.pc-t b').textContent, none: !!r.querySelector('.ll-none'),
      hrefs: [...r.querySelectorAll('.ll-lb a')].map(a => a.getAttribute('href')), hw: !!r.querySelector('[data-hw-lesson]'), h: r.classList.contains('big') ? 0 : r.getBoundingClientRect().height, big: r.classList.contains('big'), now: r.classList.contains('now') }));
    const seq = [...L.querySelectorAll('[data-lesson-row], [data-unit-pre], [data-unit-stop], [data-strand-row], [data-block-stop]')].map(e => (e.dataset.unitPre ? 'pre' : e.dataset.unitStop ? 'post' : e.dataset.strandRow ? 'strand' : e.dataset.blockStop ? 'exam' : 'row'));
    units.push({ id, rows, seq }); text += L.innerText + '\n'; }
  return { units, rows: units.flatMap(u => u.rows), text, count: parseInt((U.querySelector(`[data-pace-count="${U.querySelector('[data-pace]').dataset.pace}"]`) || {}).textContent, 10), pace: U.querySelector('[data-pace]').dataset.pace, enrich: document.querySelector('#maLessonList').dataset.kind === 'enrich' };
});
// how many lessons a pacing has (domain exams and MAP left out)
const expected = (p, g, pace) => p.evaluate(([g, tr]) => { const pg = PAC.grades[g], out = [], kind = Object.values(pg.units).some(u => u.kind);
  const wn = x => parseInt(String(x).slice(1), 10);
  for (const w of pg.weeks || []) (((w.t || {})[tr] || {}).st || []).forEach((st, si) => {
    if (/^(exam|map|test)$/.test(st.f || '') || /^domain exam/i.test(st.n || '')) return;
    const dom = Object.values(pg.units).some(u => u.kind === 'domain' && wn(u.a) <= wn(w.wk) && wn(w.wk) <= wn(u.z));
    const inBlock = kind ? Object.values(pg.units).some(u => wn(u.a) <= wn(w.wk) && wn(w.wk) <= wn(u.z) && ((u.kind === 'enrich') === (st.e != null) || (u.kind === 'enrich' && !dom))) : pg.units[st.b] != null;
    if (inBlock) out.push(w.wk + ':' + si); else out.push('!' + w.wk + ':' + si + ' ' + st.n);
  });
  return out; }, [g, pace.toLowerCase()]);

const fileOk = h => { const m = /^lessons\/paper\/\?src=([^&#]+)/.exec(h); if (m) return fs.existsSync(path.join(ROOT, decodeURIComponent(m[1])));   // HW: the homework paper
  const f = h.split(/[?#]/)[0]; return fs.existsSync(path.join(ROOT, f.endsWith('/') ? f + 'index.html' : f)); };

async function desktop(b, g) {
  const { ctx, p } = await open(b, 1366, 900); await grade(p, g); const blocks = await blocksOf(p);
  for (const pace of PACES) {
    await setPace(p, pace); let n = 0;
    for (const blk of blocks) {
      await pick(p, `.pc-rw.do [data-unit="${blk}"]`); const R = await read(p), L = `${g} ${blk} ${pace}`;
      ok(R.pace === pace, `${L}: pacing kept (${R.pace})`);
      for (const u of R.units) {
        const own = u.id === 'other' ? u.rows.every(r => !r.u) : u.rows.every(r => r.u === u.id);
        ok(own && u.rows.length > 0, `${L} ${u.id}: only its own lessons (${u.rows.length})`);
        ok(u.rows.every((r, i) => !i || r.iso >= u.rows[i - 1].iso), `${L} ${u.id}: lessons in date order`);
        const f = u.seq.indexOf('row'), l = u.seq.lastIndexOf('row'), at = k => u.seq.indexOf(k);
        ok((at('pre') < 0 || at('pre') < f) && (at('strand') < 0 || at('strand') < f) && (at('post') < 0 || at('post') > l) && (at('exam') < 0 || at('exam') > l), `${L} ${u.id}: before-assessments first, after-assessments last (${u.seq.filter(x => x !== 'row')})`); }
      const j = R.rows.map(r => r.j); ok(new Set(j).size === j.length, `${L}: each lesson in one unit only`);
      const nDist = new Set(R.rows.map(r => String(r.title || '').toLowerCase())).size;
      ok(R.enrich || R.count === nDist, `${L}: pacing count ${R.count} = ${nDist} different lessons listed (${R.rows.length} rows)`);
      ok(!R.rows.some(r => /domain exam|^MAP\b/i.test(r.title)), `${L}: no domain exam or MAP rows`);
      const badL = R.rows.flatMap(r => r.hrefs).filter(h => !/^https:/.test(h) && !fileOk(h));
      ok(!badL.length, `${L}: every lesson button links to a real file (${badL.slice(0, 3).join(', ')})`);
      ok(R.rows.every(r => r.none || (r.hrefs.some(h => /#slides$/.test(h)) && !r.hrefs.some(h => /#print$/.test(h)) && r.hrefs.some(h => /#slides&group$/.test(h)) && (r.hw || r.hrefs.some(h => /-mixed-review-\d+\//.test(h))))), `${L}: rows keep Slides / HW / Group, and no Print (each button asks Show or Print)`);
      ok(R.rows.every(r => r.h < 70), `${L}: one line for each lesson (tallest ${Math.max(...R.rows.map(r => r.h))})`);
      ok(R.rows.every(r => r.big === r.now), `${L}: this week's lessons are big, the rest one line`);
      ok(!/\btests?\b/i.test(R.text), `${L}: says "assessment", never "test" (${(R.text.match(/.{20}\btests?\b.{20}/i) || [''])[0]})`);
      ok(!/\u2014/.test(R.text), `${L}: no em dash`);
      n += R.rows.length;
    }
    const exp = await expected(p, g, pace), want = exp.filter(x => !x.startsWith('!')).length, ghosts = exp.length - want;
    ok(n === want, `${g} ${pace}: every lesson of the pacing is listed once (${n} listed, ${want} in the calendar${ghosts ? ', ' + ghosts + ' outside every domain' : ''})`);
    console.log(`  ${g} ${pace}: ${n} lessons in ${blocks.length} domains`);
  }
  ok(!p.errs.length, `1366 ${g}: console errors ${p.errs.join(' | ').slice(0, 300)}`);
  await ctx.close();
}

// 1600 px: every button of a row is on the line; 1000 px: PDF and Slides, and More opens the rest
async function oneLine(b) {
  for (const W of [1600, 1000]) { const { ctx, p } = await open(b, W, 900); await grade(p, 'G3');
    const vis = () => p.evaluate(() => { const r = [...document.querySelectorAll('#maLessonList [data-lesson-row]:not(.big)')].find(x => x.querySelector('.ll-lb a')); return { b: [...r.querySelectorAll('.ll-gb > *')].filter(e => e.offsetParent && e.getBoundingClientRect().width).map(e => e.textContent.trim()).join('|'), h: Math.round(r.getBoundingClientRect().height), more: !!r.querySelector('[data-pc-more]').offsetParent }; });
    const v = await vis(); ok(W === 1600 ? /^PDF\|Slides\|Group\|.*HW\|.*(Advanced|Extra).*\|More resources/.test(v.b) && !v.more : /^PDF\|Slides/.test(v.b) && !/Print/.test(v.b) && v.more, `${W}: the row's buttons ${JSON.stringify(v)}`);
    ok(!/Answer key/.test(v.b), `${W}: Advanced Practice in place of Answer key`);
    if (W === 1000) { await p.click('#maLessonList [data-lesson-row]:not(.big) [data-pc-more]'); await p.waitForTimeout(100); const o = await vis(); ok(/HW/.test(o.b) && /Group/.test(o.b), `${W}: More opens the other buttons ${o.b}`); }
    await ctx.close(); }
}

async function phone(b, g) {  // (the Group planner below the list is its own component and is not checked here)
  const { ctx, p } = await open(b, 390, 844);
  {
    await grade(p, g);
    for (const blk of await blocksOf(p)) {
      await pick(p, `#maUnits [data-unit="${blk}"]`);
      if (await p.$('#maUnits [data-pace-btn]')) await setPace(p, 'Standard');
      const r = await p.evaluate(() => {
        const d = document.documentElement.scrollWidth - innerWidth;
        const over = [...document.querySelectorAll('#maUnits *')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return false;
          for (let x = e.parentElement; x && x !== document.body; x = x.parentElement) { const o = getComputedStyle(x).overflowX; if (o === 'hidden' || o === 'auto' || o === 'clip') { const b = x.getBoundingClientRect(); if (b.right <= innerWidth + 1) return false; } }
          return r.right > innerWidth + 1; }).slice(0, 3).map(e => e.className || e.tagName);
        const small = [...document.querySelectorAll('#maUnits .pc-cell, #maLessonList .ll-lb a, #maLessonList .ll-lb button, #maLessonList .pc-more')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 43.5; }).slice(0, 3).map(e => e.textContent.trim().slice(0, 20) + ' ' + Math.round(e.getBoundingClientRect().height));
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

(async () => {
  const b = await chromium.launch(), Q = GRADES.flatMap(g => [() => desktop(b, g), () => phone(b, g)]).concat(() => oneLine(b));
  const go = async () => { while (Q.length) { const f = Q.shift(); try { await f(); } catch (e) { ok(false, 'crashed: ' + (e.stack || e)); } } };
  await Promise.all([go(), go(), go(), go()]);
  await b.close();
  console.log(`\nlessonlist_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
