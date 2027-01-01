// The site shell, UX wave 19 Dec (Team 1; mockups /mnt/project-files/ux-audit/mockups 18b, 02, 06, 07, 05, 15c, 15d):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/site_shell_test.js PORT
//  - no purple UPDATED strip, no footer legend
//  - top bar: My Teaching, Assessments, Number Fluency (number-fluency.html), then the Grade level | Intervention switch, then the pills;
//    the current page is underlined (ma-cur); one row at 1440 and 1280 on both pathways
//  - the breadcrumb under the top bar on inner pages; Home goes home; the Assessments part goes back to all assessments
//  - the shared lesson row: TEACH / PRACTICE / HELP groups, every button there, Answer key purple
//  - Assessments (Grade 3): one name per assessment (chips with a tip, no "placement test" / "strand test"), the names key,
//    the three-part block (Paper | On the board | Key) starts at the same x on every row, equal parts, with Assign as a fourth where the assessment can be sent, the form switch swaps the links
//  - no console errors
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const open = async (W) => { const ctx = await b.newContext({ viewport: { width: W || 1440, height: 900 } }); const p = await ctx.newPage(); const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
    await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop'); await p.waitForTimeout(600); return { ctx, p, errs }; };
  let { ctx, p, errs } = await open();
  const T = await p.evaluate(() => { const t = document.getElementById('maTop'), kids = [...t.children];
    const ix = sel => kids.findIndex(k => k.matches(sel) || k.querySelector(sel));
    return { strip: !!document.getElementById('pvbar'), legend: /CCSS custom, build required/.test(document.body.innerText),
      order: [ix('[data-nav=track]'), ix('[data-nav=assess]'), ix('[data-nav=fluency]'), ix('.ma-toppw'), ix('[data-grade]')],
      nf: (t.querySelector('[data-nav=fluency]') || {}).getAttribute && t.querySelector('[data-nav=fluency]').getAttribute('href'), crumbs: !!document.querySelector('.ma-crumbs') }; });
  ok(!T.strip && !T.legend, 'no UPDATED strip, no footer legend');
  ok(T.order.every((x, i) => x >= 0 && (!i || x > T.order[i - 1])), 'top bar order: My Teaching, Assessments, Number Fluency, switch, grade pills ' + T.order);
  ok(T.nf === 'number-fluency.html', 'Number Fluency links to number-fluency.html');
  ok(!T.crumbs, 'no breadcrumb on Home');
  // grade page: underline, breadcrumb, lesson rows
  await p.click('[data-grade=G3]'); await p.waitForSelector('.ll-lb3'); await p.waitForTimeout(800);
  const G = await p.evaluate(() => { const rows = [...document.querySelectorAll('#maLessonList .pc-row .ll-lb3')];
    const r0 = rows[0], labels = [...r0.querySelectorAll('.ll-gl')].map(e => e.textContent);
    const ak = document.querySelector('#maLessonList .ab3-blk .ab3-key');
    return { cur: !!document.querySelector('#maTop [data-grade=G3].ma-cur'), crumb: document.querySelector('.ma-crumbs').innerText.replace(/\n/g, ' > '),
      labels, rows: rows.length, teach: [...r0.querySelectorAll('.ll-g-teach .ll-b')].map(e => e.textContent.trim()), prac: [...r0.querySelectorAll('.ll-g-practice .ll-b')].map(e => e.textContent.trim()),
      help: !!r0.querySelector('.ll-g-teach [data-group-view]') && !!r0.querySelector('.ll-g-help [data-more-res]'), akey: ak ? getComputedStyle(ak).backgroundColor : '' }; });
  ok(G.cur, 'Grade 3 pill underlined');
  ok(/^Home > Grade 3 > .+/.test(G.crumb), 'breadcrumb: ' + G.crumb);
  ok(G.rows > 2 && /TEACH,PRACTICE,HELP/i.test(G.labels.join()), 'lesson rows in TEACH / PRACTICE / HELP ' + G.labels);
  ok(G.teach.slice(0, 2).join() === 'PDF,Slides' && G.prac[0] === 'HW' && !G.prac.includes('Print') && G.prac.some(t => /^Advanced/.test(t)) && !G.prac.includes('Answer key') && G.help, 'every button in its group ' + G.teach + ' | ' + G.prac);
  ok(G.akey === 'rgb(91, 63, 168)', 'the Key part is purple ' + G.akey);
  const tr = await p.evaluate(() => { const L = [...document.querySelectorAll('#maLessonList .pc-test .ab3-blk')].map(b => Math.round(b.getBoundingClientRect().right - b.closest('.pc-test').getBoundingClientRect().right)); return { n: L.length, xs: [...new Set(L)] }; });
  ok(tr.n > 3 && tr.xs.length === 1, 'lesson list assessment rows: the block sits at the same place in every row ' + JSON.stringify(tr));
  await p.click('.ma-crumbs [data-crumb=home]'); await p.waitForTimeout(400);
  ok(!(await p.$('.ma-crumbs')), 'breadcrumb Home goes home');
  // Assessments
  await p.click('#maTop [data-nav=assess]'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => !!document.querySelector('#maTop [data-nav=assess].ma-cur')), 'Assessments underlined');
  await p.click('[data-al-grade=G3]'); await p.waitForSelector('.ab3-blk'); await p.waitForTimeout(400);
  const A = await p.evaluate(() => { const blks = [...document.querySelectorAll('.al-blk .al-row > .al-main > .ab3 .ab3-blk')];
    const w = [...blks[0].children].map(c => Math.round(c.getBoundingClientRect().width));
    return { crumb: document.querySelector('.ma-crumbs').innerText.replace(/\n/g, ' > '), n: blks.length, xs: [...new Set(blks.map(b => Math.round(b.getBoundingClientRect().left)))], w, parts: [...blks[0].children].map(c => (c.className.match(/ab3-(paper|board|key|assign)/) || [])[1]).join(),
      words: [...blks[0].querySelectorAll('small')].map(s => s.textContent).join(), chips: document.querySelectorAll('.an-chip .an-tip').length,
      bad: /placement test|strand test/i.test(document.body.innerText), key: !!document.querySelector('.an-key') }; });
  ok(A.crumb === 'Home > Assessments > Grade 3', 'breadcrumb: ' + A.crumb);
  ok(A.n > 10 && A.xs.length === 1, 'the three-part block starts at the same place on every row ' + JSON.stringify(A.xs));
  ok(/^paper,board,key(,assign)?$/.test(A.parts) && Math.max(...A.w) - Math.min(...A.w) <= 1, 'Paper, On the board, Key and Assign are equal parts ' + A.parts + ' ' + A.w);
  ok(/Print,Show,Check/i.test(A.words), 'Print / Show / Check words ' + A.words);
  ok(A.chips > 5 && A.key && !A.bad, 'assessment chips with tips, the names key, no "placement test" / "strand test"');
  const sw = await p.evaluate(() => { const w = document.querySelector('.ab3 .ab3-sw .ab3-f + .ab3-f').closest('.ab3'); const before = w.querySelector('.ab3-paper').getAttribute('href');
    w.querySelector('.ab3-f + .ab3-f').click(); return { before, after: w.querySelector('.ab3-paper').getAttribute('href'), pressed: w.querySelector('.ab3-f + .ab3-f').getAttribute('aria-pressed') }; });
  ok(sw.before !== sw.after && sw.pressed === 'true', 'the form switch swaps the links ' + JSON.stringify(sw));
  await p.click('.ma-crumbs [data-crumb="1"]'); await p.waitForTimeout(400);
  ok(await p.evaluate(() => !!document.querySelector('[data-al-grade]')), 'the Assessments part goes back to all assessments');
  ok(!errs.length, 'no console errors ' + errs.slice(0, 3).join(' | '));
  await ctx.close();
  // one row top bar on both pathways
  for (const W of [1440, 1280]) { ({ ctx, p, errs } = await open(W));
    const h1 = await p.evaluate(() => document.getElementById('maTop').offsetHeight);
    await p.click('[data-top-pathway=intervention]'); await p.waitForTimeout(400);
    const h2 = await p.evaluate(() => document.getElementById('maTop').offsetHeight);
    ok(h1 < 90 && h2 < 90, `${W}: top bar is one row on both pathways (${h1}, ${h2})`);
    await p.click('[data-top-pathway=grade]'); await ctx.close(); }
  await b.close();
  console.log(`site_shell_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
