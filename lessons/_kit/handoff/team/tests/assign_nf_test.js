// Assign Number Fluency (Tim, 24 Dec): the panel on number-fluency.html, every practice as a student page and a PDF, a packet of
// days, the answer key, and the daily fluency part of a lesson (every lesson's level makes its facts).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/assign_nf_test.js PORT [--shots DIR]
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs');
const PORT = process.argv[2] || '8741', BASE = `http://127.0.0.1:${PORT}/`, si = process.argv.indexOf('--shots'), DIR = si > 0 ? process.argv[si + 1] : '';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const pagesOf = async d => (fs.readFileSync(await d.path(), 'latin1').match(/\/Type\/Page\//g) || []).length;
const PRACTICE = ['paper', 'four', 'chain', 'across', 'stacked', 'runs', 'sections', 'each', 'div3', 'pics', 'sprint', 'eight', 'ladder20', 'hwhalf', 'fourcards', 'fourwork', 'chains', 'steppr', 'nod'];
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: DIR ? 2 : 1, acceptDownloads: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const errs = [], page = async (u, vp) => { const p = await ctx.newPage(); if (vp) await p.setViewportSize(vp); p.on('pageerror', e => errs.push(u + ' ' + e.message)); await p.goto(BASE + u); return p; };
  const shot = (p, n) => (DIR ? p.screenshot({ path: `${DIR}/${n}.png` }) : null);

  async function panel() {
    const p = await page('number-fluency.html', { width: 1440, height: 900 }); await p.evaluate(() => localStorage.setItem('awsajNF:home', '{"g":"G3","l":5}')); await p.reload();
    const B = p.locator('[data-assign-nf]'); await B.waitFor(); ok(await B.getAttribute('data-assign-nf') === 'G3.L5', 'the button knows the grade and level'); await B.scrollIntoViewIfNeeded(); await shot(p, 'nf-page');
    await B.click(); await p.waitForSelector('.asg-ch[data-f]'); await p.waitForTimeout(200); await shot(p, 'nf-panel');
    const chips = () => p.$$eval('.asg-ch[data-f]', e => e.map(x => x.dataset.f)), href = g => p.getAttribute(`[data-go=${g}]`, 'href');
    const all = await chips(); ok(all.length === 18 && !all.includes('steppr') && /Not for these facts: Step practice/.test(await p.innerText('.asg-nf')), 'Level 5 of Grade 3 fits 18 practices: ' + all);
    await p.click('[data-f=div3]'); await p.click('[data-d="5"]'); ok(/\?f=div3&x=G3\.L5&n=\d{4}&d=5$/.test(await href('page')) && /Choose\+the\+day/.test(await href('google')) && /title=Number\+Fluency%3A\+Division\+three\+ways/.test(await href('google')), 'the link: ' + await href('google'));
    await p.click('[data-by=level]'); await p.selectOption('[data-in=g]', 'K'); await p.waitForFunction(() => !document.querySelector('.asg-ch[data-f=stacked]')); const k = await chips();
    ok(!k.some(f => /sprint|stacked|runs|ladder20|fourwork|chain/.test(f)) && /x=K\.L5/.test(await href('page')), 'Kindergarten has only its own practices: ' + k);
    await p.click('[data-by=skill]'); await p.waitForSelector('[data-in=skill]'); await p.selectOption('[data-in=g]', 'G4'); await p.waitForFunction(() => /^G4-/.test(document.querySelector('[data-in=skill]').value)); await p.waitForTimeout(400); ok(/x=G4-/.test(await href('page')), 'one skill');
    await p.click('[data-by=mix]'); await p.waitForSelector('.asg-mix'); ok(await p.isDisabled('[data-go=seesaw]') && !(await href('google')), 'no skill ticked: nothing to send');
    for (let i = 0; i < 6; i++) { await p.locator('.asg-mix input').nth(i).check(); await p.waitForTimeout(120); }
    ok((await href('page')).match(/G4-/g).length === 6 && await p.locator('.asg-mix input:disabled').count() > 0, 'a mix of 6 skills, no more'); await shot(p, 'nf-mix');
    await p.click('[data-by=now]'); await p.click('[data-f=across]'); await p.click('[data-d="2"]');
    const [d] = await Promise.all([p.waitForEvent('download', { timeout: 40000 }), p.click('[data-go=seesaw]')]); ok(d.suggestedFilename() === 'Number Fluency Across the page.pdf' && await pagesOf(d) === 2, 'PDF: ' + d.suggestedFilename() + ' ' + await pagesOf(d)); if (DIR) await d.saveAs(DIR + '/nf-sheet.pdf');
    await p.waitForSelector('.asg-ch:not(:disabled)'); const [e] = await Promise.all([p.waitForEvent('download', { timeout: 40000 }), p.click('[data-go=key]')]); ok(/answer key\.pdf$/.test(e.suggestedFilename()) && await pagesOf(e) === 2, 'answer key'); if (DIR) await e.saveAs(DIR + '/nf-key.pdf');
    await p.keyboard.press('Escape'); ok(!(await p.$('.asg')), 'Escape closes'); await p.close();
  }
  async function students(list) {
    for (const f of list) {
      const x = f === 'steppr' ? 'G1.L1' : 'G3.L5', p = await page(`lessons/student/?f=${f}&x=${x}&n=4821`);
      await p.waitForFunction(() => window.__ready || /There|not/.test((document.querySelector('#msg:not([hidden])') || {}).textContent), null, { timeout: 30000 });
      const r = await p.evaluate(async () => { const c = document.querySelector('#card').getBoundingClientRect(), F = [...document.querySelectorAll('iframe')].map(i => i.contentDocument), t = document.querySelector('#count').textContent; return { t, w: c.width, h: c.height, key: F.some(d => d.querySelector('.key')), box: F.some(d => [...d.querySelectorAll('.db i, .cmp')].some(i => i.textContent.trim())), msg: document.querySelector('#msg').hidden, out: !!document.querySelector('a') }; });
      ok(r.msg && /1 of \d+/.test(r.t) && !r.key && !r.box && !r.out && (r.w > 500 || r.h > 420), f + ': ' + JSON.stringify(r)); if (process.argv.includes('-v')) console.log(f, r.t, Math.round(r.w) + ' x ' + Math.round(r.h));
      await shot(p, 'st-' + f); await p.close();
    }
  }
  async function packet() {
    const p = await page('lessons/student/?f=across&x=G3.L5&n=4821&d=5'); await p.waitForSelector('#days a'); ok(await p.locator('#days a').count() === 5, 'a packet asks which day'); await shot(p, 'st-days');
    await p.click('#days a:nth-child(2)'); await p.waitForFunction(() => window.__ready && !document.querySelector('header').hidden); ok(/Day 2/.test(await p.innerText('#part')), 'day 2');
    const r = await p.locator('#ink').boundingBox(); await p.mouse.click(r.x + r.width * .2, r.y + r.height * .3); await p.keyboard.type('24'); await p.keyboard.press('Enter'); await p.click('#next');
    const [d] = await Promise.all([p.waitForEvent('download'), p.click('#save')]); ok(/Day 2 - my work\.pdf$/.test(d.suggestedFilename()) && await pagesOf(d) === 1, 'one day, one page: ' + d.suggestedFilename()); if (DIR) await d.saveAs(DIR + '/nf-work.pdf');
    for (const [q, m] of [['?f=across&x=../G3&n=4821', /not complete/], ['?f=nope&x=G3.L5&n=4821', /not complete/], ['?f=across&x=G3.L5', /not complete/], ['?f=stacked&x=K.L5&n=4821', /no problems/]]) { await p.goto(BASE + 'lessons/student/' + q); await p.waitForFunction(() => !/Opening/.test(document.querySelector('#msg').textContent)); ok(m.test(await p.innerText('#msg')), 'a bad link: ' + q); }
    await p.close();
  }
  async function lessons() {
    const p = await page('lessons/student/?l=g5-multiply-fractions-by-integers&p=fluency,exit'); await p.waitForFunction(() => window.__ready); ok(/Daily fluency/.test(await p.innerText('#part')) && /Problem 1 of 12/.test(await p.innerText('#count')), 'a lesson: ' + await p.innerText('#count')); await shot(p, 'st-daily');
    const [d] = await Promise.all([p.waitForEvent('download'), p.click('#save')]); if (DIR) await d.saveAs(DIR + '/daily.pdf');
    const bad = await p.evaluate(async () => { const LIST = new Set((await (await fetch('/lessons/index.json')).json()).lessons.map(l => l.path.split('/')[1]));      // the lessons of the site (some old folders are not on its list)
      const out = []; let n = 0; for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) for (const s of Object.keys((await AwsajNF.loadV(g)).lessons)) { if (!LIST.has(s)) continue; const d = await AwsajPartsNF.daily(s); n++; if (!d || d.n !== (/^P?K$/.test(AwsajClassGrade(s)) ? 6 : 10)) out.push(s + ' ' + (d && d.n)); } return { n, out }; });
    ok(!bad.out.length && bad.n > 900, `daily fluency, 10 facts (6 in PK4 and K) in ${bad.n} lessons; not: ` + bad.out.slice(0, 8) + ' (' + bad.out.length + ')'); await p.close();
  }
  await Promise.all([panel(), students(PRACTICE.slice(0, 10)), students(PRACTICE.slice(10)), packet(), lessons()].map(x => x.catch(e => { fail++; console.log('  FAIL ' + e.message.split('\n').slice(0, 3).join(' ')); })));
  ok(!errs.length, 'script errors: ' + errs); console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
