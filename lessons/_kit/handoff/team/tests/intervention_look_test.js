// The Intervention strand pages as one chart with three rows (Tim, 23 Dec: "B: One chart, three rows"; lessons/intervention/pathway.js):
// the strand assessment first, then 1 Grade, 2 Unit, 3 Lessons. On all 8 strand pages, every grade, Short path and Full path:
//  - the strand assessment (Form A and Form B) is at the top, before the chart
//  - each grade: the step check Before, its lessons in chain order, the step check After (Version A, and After B for students who missed skills)
//  - every step of the pathway (pathways.json) is on the page once, on one line; the units together hold every lesson of the grade
//  - every row: PDF, Slides, Fluency | Print, HW, Extra Practice, Mastery Practice | Group, More resources; no Parts, no Answer key (it is in the lesson)
//  - every link goes to a real file; "Builds on" / "Needed for" links go to a real step; More resources opens and its links are well formed
//  - Short path hides the steps that are not on it; wording: no em dash, no "TA", "assessment" and never "test"
// In the home app (index.html), the same chart in the Intervention pathway.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/intervention_look_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const PJ = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8')), STRANDS = PJ.strands.map(x => x.id);
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

(async () => {
  const b = await chromium.launch();
  const strand = async S => {
    const L = S, D = PJ.strands.find(z => z.id === S), ctx = await b.newContext({ viewport: { width: 1600, height: 900 } });
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(B + `lessons/intervention/${S}/`); await p.waitForSelector('.pw-rung [data-mr-btn]', { state: 'attached', timeout: 30000 }); await p.waitForTimeout(500);
    const top = await p.evaluate(() => { const s = document.querySelector('.pw-start'), c = document.querySelector('.pw-ladder'); return { t: s.innerText, above: s.getBoundingClientRect().bottom <= document.querySelector('[data-pw-step]').getBoundingClientRect().top + 1, rl: [...c.querySelectorAll('.pc-rl')].map(e => e.textContent.trim()) }; });
    ok(/Strand assessment/i.test(top.t) && /Form A/.test(top.t) && /Form B/.test(top.t) && top.above && /0 or 1 right/.test(top.t), `${L}: the strand assessment (Form A and Form B) comes first`);
    const grades = await p.$$eval('[data-pw-step]', E => E.map(e => e.dataset.pwStep).filter(Boolean));
    ok(grades.join() === D.rungs.map(r => r.grade).join(), `${L}: one cell per grade, low to high (${grades})`);
    let text = '', nRow = 0;
    for (const view of ['crit', 'full']) { await p.click(`.pw-views [data-view=${view}]`); await p.waitForTimeout(100);
      for (const R of D.rungs) { const G = `${L} ${R.grade} ${view}`; await p.click(`[data-pw-step="${R.grade}"]`); await p.waitForTimeout(80);
        const r = await p.evaluate(async g => { const wait = () => new Promise(z => setTimeout(z, 0)), rung = document.querySelector(`.pw-rung[data-grade="${g}"]`), vis = e => !!e.offsetParent, seen = {}, out = { heads: [...document.querySelectorAll('.pw-rung')].filter(vis).length, rows: [], tall: 0 };
          const us = [...document.querySelectorAll('[data-pw-unit]')].filter(vis).map(e => e.dataset.pwUnit);
          for (const u of us.length ? us : [null]) { const c = u != null && [...document.querySelectorAll('[data-pw-unit]')].find(e => vis(e) && e.dataset.pwUnit === u); if (c) { c.click(); await wait(); }
            [...rung.querySelectorAll('[data-step]')].filter(vis).forEach(e => { seen[e.id.replace(/^step-/, '')] = 1; const w = e.matches('.pc-row') ? e : e.querySelector('.pc-row') || e; if (w.classList.contains('big')) (out.bigs = out.bigs || {})[e.id] = 1; else out.tall = Math.max(out.tall, w.getBoundingClientRect().height); }); }
          const all = [...document.querySelectorAll('[data-pw-unit]')].filter(vis).find(e => /^All lessons/.test(e.innerText.trim().replace(/^\S+\s+/, '')) || e.dataset.pwUnit === 'all'); if (all) { all.click(); await wait(); }
          out.steps = Object.keys(seen).sort(); out.big = Object.keys(out.bigs || {}).length; out.txt = rung.innerText;
          const list = [...rung.querySelectorAll('[data-step], [data-step-check]')].filter(vis); out.first = list.length ? list[0].dataset.stepCheck || '' : ''; out.last = list.length ? list[list.length - 1].dataset.stepCheck || '' : '';
          return out; }, R.grade);
        const want = R.steps.filter(z => view === 'full' || z.short).map(z => String(z.step)).sort();
        ok(r.heads === 1, `${G}: one grade on the page (${r.heads})`);
        ok(r.steps.join() === want.join(), `${G}: every lesson of the path is there (${r.steps.length} of ${want.length})`);
        ok(r.big === want.length, `${G}: every lesson is big (${r.big} of ${want.length})`);
        ok(r.tall < 70, `${G}: one line for each lesson (tallest ${r.tall})`);
        text += r.txt + '\n'; nRow += r.steps.length; } }
    const chk = await p.evaluate(() => [...document.querySelectorAll('.pw-rung')].map(r => [r.dataset.grade, /Before/.test(r.textContent), /After/.test(r.textContent), !!r.querySelector('[data-after-b]')]));
    ok(chk.every(c => c[1] && c[2]), `${L}: a step check Before and After on every grade ${JSON.stringify(chk.filter(c => !c[1] || !c[2]))}`);
    ok(chk.some(c => c[3]), `${L}: After B, for students who missed skills`);
    const rows = await p.evaluate(() => [...document.querySelectorAll('.pw-rung .pc-row.pc-iv:not(.pc-lh)')].map(r => ({ id: r.dataset.lessonRow, none: !!r.querySelector('.ll-none'), mr: !!r.querySelector('[data-mr-btn]'), parts: !!r.querySelector('[data-parts]'),
      btns: [...r.querySelectorAll('.ll-lb .ll-gb > *:not(.awp-t):not(.ll-sup)')].map(x => (x.dataset.mrBtn !== undefined ? 'More' : x.textContent.trim().replace(/ \u00b7 coming$/, ''))), hrefs: [...r.querySelectorAll('.ll-lb a')].map(a => a.href) })));
    const built = rows.filter(r => !r.none), want = t => /^(PDF,)?Slides,Group,(Fluency,)?Print,HW,Extra Practice,Mastery( Practice)?,More$/.test(t.join());
    ok(built.length > 10 && built.every(r => want(r.btns)), `${L}: every row's buttons in order (${built.filter(r => !want(r.btns)).slice(0, 2).map(r => r.id + ':' + r.btns.join('|')).join('; ')})`);
    ok(rows.every(r => !r.parts) && built.every(r => r.mr), `${L}: no Parts; every lesson has More resources`);
    const hrefs = [...new Set(await p.$$eval('#pw a[href]', A => A.map(a => a.href)))], badL = [];
    for (const h of hrefs) { const u = new URL(h); if (u.host !== `127.0.0.1:${PORT}` || /#step-/.test(h)) continue; const f = path.join(ROOT, decodeURIComponent(u.pathname)), file = u.pathname.endsWith('/') ? path.join(f, 'index.html') : f; if (!fs.existsSync(file)) badL.push(u.pathname); for (const k of ['src', 'pdf']) { const v = u.searchParams.get(k); if (v && !fs.existsSync(path.join(ROOT, v))) badL.push(k + ' ' + v); } }
    ok(hrefs.length > built.length && !badL.length, `${L}: every row and assessment link is a real file (${badL.length} bad of ${hrefs.length}: ${badL.slice(0, 3).join('; ')})`);
    // Links: Builds on / Needed for go to real steps
    const lk = await p.$$('.pw-rung [data-pw-links]'); let badS = [], nS = 0;
    for (const h of lk.slice(0, 12)) { await h.evaluate(e => e.click()); await p.waitForTimeout(30);
      for (const x of await p.$$eval('.pw-links a', A => A.map(a => a.getAttribute('href')))) { nS++; const [pth, id] = x.split('#'), sl = pth ? pth.replace(/^.*?([a-z-]+)\/?$/, '$1') : S, s2 = PJ.strands.find(z => z.id === sl); if (!s2 || !s2.rungs.some(q => q.steps.some(z => 'step-' + z.step === id))) badS.push(x); }
      await p.keyboard.press('Escape'); await p.waitForTimeout(20); }
    ok(!lk.length || (nS > 0 && !badS.length), `${L}: "Builds on" / "Needed for" go to a real step (${nS} checked; ${badS.slice(0, 3)})`);
    // More resources: the panel opens under the row, its links are well formed, nothing that is already on the row
    const mr = await p.evaluate(async () => { const v = [...document.querySelectorAll('.pw-rung [data-mr-btn]')].filter(e => e.offsetParent).slice(0, 8), out = []; for (const e of v) { e.click(); await new Promise(z => setTimeout(z, 60)); const P = document.querySelector('.ll-mrp'); out.push(P ? { t: P.innerText, l: [...P.querySelectorAll('a')].map(a => a.href) } : null); e.click(); await new Promise(z => setTimeout(z, 20)); } return out; });
    ok(mr.length && mr.every(m => m && m.l.every(h => { try { return !!new URL(h); } catch (e) { return false; } }) && !m.l.some(h => /sheet\.pdf$|extra\.pdf$/.test(h)) && !/\u2014/.test(m.t)), `${L}: More resources opens (${mr.filter(Boolean).length} of ${mr.length})`);
    const ck = await p.evaluate(() => { const c = [...document.querySelectorAll('.pw-rung .as-ck')].find(e => e.offsetParent); if (!c) return null; c.click(); return !!document.querySelector('.as-pop'); }); ok(ck, `${L}: the Checklist opens`);
    text += top.t; const bad = /.{0,20}(\u2014|\bTA\b|teaching assistant|\btests?\b|pre-test|post-test).{0,20}/i.exec(text);
    ok(!bad, `${L}: wording: no em dash, no "TA", no "test" (${bad && bad[0]})`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    console.log(`  ${L}: ${rows.length} rows, ${nRow} seen on the two paths`);
    await ctx.close();
  };
  const Q = STRANDS.slice(), go = async () => { while (Q.length) { const s = Q.shift(); try { await strand(s); } catch (e) { ok(false, s + ' crashed: ' + String(e.stack || e).slice(0, 400)); } } };
  await Promise.all([go(), go(), go(), go()]);
  // the home app: the same chart in the Intervention pathway
  {
    const L = 'home app';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
    await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300);
    await p.waitForSelector('#maStrands [data-strand]');
    await p.click('#maStrands [data-strand=geometry]'); await p.waitForSelector('#maStrand .pw-rung [data-mr-btn]', { state: 'attached', timeout: 20000 });
    const h = await p.evaluate(() => ({ before: !!document.querySelector('#maStrand .pw-start'), cards: document.querySelectorAll('#maStrand .pw-rung').length, rows: document.querySelectorAll('#maStrand .pw-rung .pc-iv').length, clips: document.querySelectorAll('#maStrand [data-mr-btn]').length }));
    ok(h.before && h.cards >= 4 && h.rows > 10 && h.clips > 0, `${L}: the strand's chart ${JSON.stringify(h)}`);
    await p.click('#maStrand [data-pw-step=G1]');   // wave 2 (20 Dec): step 2 picks the grade whose screen shows
    await p.evaluate(() => { const r = [...document.querySelectorAll('#maStrand .pw-rung[data-grade=G1] .pc-iv')].find(e => e.offsetParent && e.querySelector('[data-mr-btn]')); r.querySelector('[data-mr-btn]').click(); }); await p.waitForTimeout(100);
    ok(await p.evaluate(() => !!document.querySelector('#maStrand .ll-mrp [data-clip-sec]')), `${L}: More resources opens its panel under the row`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  // the MathWorksheets4Kids sheets: the same lesson gives the same sheets on the grade page and on the strand page
  {
    const L = 'WR4K preview', K = 'g4-compare-and-order-numbers-to-100000', GR = 'G4', TITLE = 'Compare and order numbers to 100,000', STRAND = 'counting-place-value';
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 404, body: '' }));
    const errs = [];
    const sheets = P => P.evaluate(() => { const R = document.querySelector('.ll-mrp'); return R ? [...R.querySelectorAll('.ws-tile')].map(t => t.dataset.wsName + ' ' + ((t.querySelector('a') || t).href || '')).sort() : null; });
    const pp = await ctx.newPage(); pp.on('pageerror', e => errs.push('lessons ' + e));
    await pp.addInitScript(g => { if (!sessionStorage.getItem('wrInit')) { localStorage.setItem('awsaj_grade_sub_' + g, JSON.stringify('pick')); localStorage.setItem('awsaj_route', JSON.stringify({ g })); sessionStorage.setItem('wrInit', '1'); sessionStorage.setItem('awsajSeen', '1'); /* not a new visit: home.js opens a new visit on Today */ } }, GR);
    await pp.goto(B + 'index.html'); await pp.waitForSelector('#maTop', { timeout: 30000 }); await pp.waitForSelector('#maLessonList [data-lesson-row]', { timeout: 30000 }); await pp.waitForTimeout(800);
    const findRow = t => pp.evaluate(t => { const r = [...document.querySelectorAll('#maLessonList [data-lesson-row]')].find(x => (x.querySelector('.pc-t b') || {}).textContent === t); if (!r) return false; r.querySelector('[data-more-res]').setAttribute('data-wr-test', '1'); return true; }, t);
    let found = await findRow(TITLE);
    for (const u of await pp.$$eval('.pc-rw.do [data-unit]', L => L.map(x => x.dataset.unit))) { if (found) break; await pp.click(`.pc-rw.do [data-unit="${u}"]`); await pp.waitForTimeout(150);
      for (const k of await pp.$$eval('.pc-rw.un [data-gp-unit]', L => L.map(x => x.dataset.gpUnit))) { if (found) break; await pp.click(`.pc-rw.un [data-gp-unit="${k}"]`); await pp.waitForTimeout(60); found = await findRow(TITLE); } }
    ok(found, `${L}: the Lessons tab has the row of "${TITLE}"`);
    let A = null; if (found) { await pp.$eval("[data-wr-test]", e => e.click()); await pp.waitForTimeout(800); A = await sheets(pp); }
    // the Intervention pathway (its strand page): the same lesson's paperclip
    const ip = await ctx.newPage(); ip.on('pageerror', e => errs.push('intervention ' + e));
    await ip.goto(B + 'lessons/intervention/' + STRAND + '/'); await ip.waitForSelector('.pw-rung [data-mr-btn]', { state: 'attached', timeout: 20000 });
    await ip.click('[data-view=full]'); await ip.click(`[data-pw-step=${GR}]`); await ip.waitForTimeout(200);
    await ip.$eval(`.pw-rung [data-mr-btn="${K}"]`, e => e.click()); await ip.waitForTimeout(800); const I = await sheets(ip);
    ok(A && I && I.length > 4 && JSON.stringify(I) === JSON.stringify(A), `${L}: More resources lists the same sheets on both pages (${I && I.length} and ${A && A.length})`);
    await ip.$eval(`.pw-rung [data-mr-btn="${K}"]`, e => e.click()); await ip.waitForTimeout(100); ok(!(await ip.$('.ll-mrp')), `${L}: a second press closes it`);
    ok(!errs.length, `${L}: no page errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  await b.close();
  console.log(`intervention_look_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
