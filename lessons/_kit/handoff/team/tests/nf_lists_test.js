// Number Fluency, Practice a skill: every ladder, strand and grade is a list that opens and closes (Ana 28 Dec, choice B).   node nf_lists_test.js PORT [picture folder]
//  - every list is closed when the screen first opens, in all three tabs; a tap on a heading opens or closes only that list
//  - the open lists stay open after a skill is checked, and on the way back from another tab; the heading counts the checked skills, open or closed
//  - checking a skill keeps the place in the list
//  - the search box (one skill) opens that skill's grade with the skill in view; the headings work from the keyboard; the words can be read in the Dark look
require('./teacher_view.js');
const { chromium } = require('playwright'), B = `http://127.0.0.1:${process.argv[2] || 8977}/`, OUT = process.argv[3];
let good = 0, bad = 0; const ok = (c, m) => { if (c) good++; else { bad++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), errs = [], open = async (dark) => { const c = await b.newContext({ viewport: { width: 1528, height: 880 }, serviceWorkers: 'block' }); await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    const p = await c.newPage(); p.setDefaultTimeout(15000); p.on('pageerror', e => errs.push(String(e).slice(0, 160))); await p.goto(B + 'lessons/g5-factors/index.html?layout=aplus&bar=simple'); await p.waitForFunction(() => window.AwsajNF && document.getElementById('apNF'));
    if (dark) await p.evaluate(() => { document.documentElement.dataset.look = 'dark'; }); await p.evaluate(() => AwsajNF.open('pick')); p.q = s => p.locator('#nfRoot ' + s); await p.q('[data-ptab=strand]').click(); await p.q('.fold').first().waitFor(); if (dark) await p.evaluate(() => { document.getElementById('nfRoot').dataset.look = 'dark'; }); return p; };
  const pic = (p, n) => OUT ? p.screenshot({ path: `${OUT}/${n}.png` }) : 0;
  const jobs = [async () => { const p = await open(), tab = t => p.q(`[data-ptab=${t}]`).click(), n = s => p.q(s).count();
    for (const [t, k] of [['ladder', 7], ['strand', 6], ['grade', 7]]) { await tab(t); ok(await n('.fold') === k && await n('.fold.open') === 0 && await n('.tabpanel .row') === 0, `${t}: ${k} lists, all closed`); await pic(p, 'lists-' + t); }
    ok(await n('.pick') === 1, 'the lesson’s level is the choice'); await tab('ladder'); ok(/1 checked/.test(await p.q('[data-fold="ladder:G5"]').innerText()), 'a closed list counts its checked level');
    await p.q('[data-fold="ladder:G5"]').click(); await p.q('.fold .row').first().waitFor(); ok(await n('.fold.open') === 1 && await n('.fold .lad .n') === 18, 'Grade 5 opens its 18 levels'); await p.q('[data-fold="ladder:G2"]').click(); await p.q('.fold .lad').nth(1).waitFor(); ok(await n('.fold.open') === 2, 'two can be open');
    await p.q('[data-fold="ladder:G2"]').click(); ok(await n('.fold.open') === 1 && await p.q('[data-fold="ladder:G2"]').getAttribute('aria-expanded') === 'false', 'a second tap closes it');
    await tab('strand'); await p.q('[data-fold="strand:muldiv"]').click(); await p.q('.fold .row').nth(1).click(); await p.q('.row.on').waitFor(); await p.mouse.move(5, 870); ok(await n('.fold.open') === 1 && await n('.row.on') === 1 && /1 checked/.test(await p.q('[data-fold="strand:muldiv"]').innerText()), 'the list stays open when a skill is checked'); await p.waitForTimeout(400); await pic(p, 'lists-open');
    const y = () => p.q('.tabpanel').evaluate(e => e.scrollTop); await p.q('.sgs [data-v=all]').click(); await p.q('.fold .row').nth(40).click(); await p.q('.row.on').nth(1).waitFor(); ok(await y() > 500 && await n('.row.on') === 2, 'checking a skill far down keeps the place in the list ' + [await y(), await n('.row.on')]);
    await tab('grade'); ok(await y() === 0, 'another tab starts at its top'); await tab('strand'); ok(await n('.fold.open') === 1, 'it is still open after another tab'); await p.q('[data-fold="strand:muldiv"]').focus(); await p.keyboard.press('Enter'); ok(await n('.fold.open') === 0, 'Enter closes it'); await p.keyboard.press('Enter'); ok(await n('.fold.open') === 1, 'and the heading keeps the focus: Enter opens it again'); },
  async () => { const p = await open(), sk = require('../../../../player/fluency/index.json').grades.G4.skills.slice(-1)[0]; await p.evaluate(id => AwsajNF.act({ act: 'only', g: 'G4', id }), sk[0]); await p.q('.row.on').waitFor();
    await p.waitForTimeout(300); ok(await p.q('.fold.open').count() === 1 && await p.q('.row.on').evaluate(e => { const r = e.getBoundingClientRect(), t = e.closest('.tabpanel').getBoundingClientRect(); return r.top >= t.top && r.bottom <= t.bottom; }), 'the search box: Grade 4 is open, with the skill in view'); },
  async () => { const p = await open(true); await p.waitForTimeout(300); const R = await p.evaluate(() => { const L = c => { const [r, g, b] = c.match(/[\d.]+/g).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
      return [...document.getElementById('nfRoot').shadowRoot.querySelectorAll('.fold')].map(f => Math.min(...['.fh', '.tl'].map(q => { const s = getComputedStyle(f.querySelector(q)), a = L(s.backgroundColor), c = L(s.color); return (Math.max(a, c) + .05) / (Math.min(a, c) + .05); }))); });
    ok(R.length === 6 && R.every(x => x > 4.5), 'Dark: the headings and the big tiles can be read ' + R.map(x => x.toFixed(1))); await pic(p, 'lists-dark'); }];
  await Promise.all(jobs.map(j => j().catch(e => ok(false, String(e.message).split('\n')[0]))));
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | ')); await b.close(); console.log(`nf_lists: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
