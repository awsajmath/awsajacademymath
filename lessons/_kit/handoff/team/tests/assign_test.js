// Assign (Tim, 23 Dec): the button on a lesson row and an assessment, the parts panel, the PDF for Seesaw, the Google Classroom
// link, and the student page (write, type, undo, erase, reload, save as PDF; no Guide, no answers).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/assign_test.js PORT [--shots DIR]
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs');
const PORT = process.argv[2] || '8741', BASE = `http://127.0.0.1:${PORT}/`, si = process.argv.indexOf('--shots'), DIR = si > 0 ? process.argv[si + 1] : '';
const S = 'g5-multiply-fractions-by-integers';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const pagesOf = async d => (fs.readFileSync(await d.path(), 'latin1').match(/\/Type\/Page\//g) || []).length;
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1440, height: 860 }, deviceScaleFactor: DIR ? 2 : 1, permissions: ['clipboard-read', 'clipboard-write'] });
  await ctx.addInitScript(() => { window.AWSAJ_TODAY = '2026-12-08'; });   // the week this lesson is taught: the grade page opens on this week
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const errs = [], page = async (u, vp) => { const p = await ctx.newPage(); if (vp) await p.setViewportSize(vp); p.on('pageerror', e => errs.push(u + ' ' + e.message)); await p.goto(BASE + u); return p; };
  const shot = (p, n) => (DIR ? p.screenshot({ path: `${DIR}/${n}.png` }) : null);

  async function site() {
    const p = await page('index.html'); await p.waitForTimeout(2500);
    await p.evaluate(() => [...document.querySelectorAll('button,a')].find(e => /^5\s*Grade 5/.test(e.innerText.trim())).click());
    const B = p.locator(`[data-assign-lesson*="${S}"]`).first(); await B.waitFor({ timeout: 15000 });
    const cnt = await p.evaluate(() => [document.querySelectorAll('[data-assign-lesson]').length, document.querySelectorAll('.ll-g-practice .ll-b:first-child').length]); ok(cnt[0] > 5 && cnt[0] === cnt[1], 'every lesson row has Assign: ' + cnt);
    await p.evaluate(S => { const e = document.querySelector(`[data-assign-lesson*="${S}"]`); window.scrollBy(0, e.getBoundingClientRect().top - 140); }, S); await p.waitForTimeout(300);
    const row = await B.evaluate(e => { const g = e.parentElement, r = g.getBoundingClientRect(), x = e.getBoundingClientRect(); return { names: [...g.children].map(c => c.innerText.trim()), inside: x.right <= r.right + 1 && g.scrollWidth <= g.clientWidth + 1 }; });
    ok(row.names.join() === 'Print,HW,Extra,Mastery,Assign' && row.inside, 'the row fits: ' + JSON.stringify(row)); await shot(p, 'row');
    await B.click(); await p.waitForSelector('.asg-g label'); await p.waitForTimeout(200);
    const P = await p.evaluate(() => ({ t: document.querySelector('#asgT').textContent, l: [...document.querySelectorAll('.asg-g label')].map(l => l.innerText.replace(/\n/g, ': ') + (l.querySelector('input').checked ? ' ✓' : '')), k: document.querySelector('.asg-k').textContent, g: document.querySelector('[data-go=google]').href, s: document.querySelector('[data-go=page]').href }));
    ok(P.t === 'Assign · Multiply fractions by integers' && P.l.length === 8 && P.k === '2 parts · 6 problems', 'panel: ' + JSON.stringify(P));
    const g = new URL(P.g); ok(g.host === 'classroom.google.com' && g.pathname === '/share' && g.searchParams.get('url') === P.s && /\?l=g5-[a-z0-9-]+&p=youdo,exit$/.test(P.s), 'Classroom link: ' + P.g); await shot(p, 'panel');
    await p.click('[data-go=copy]'); await p.waitForSelector('.asg-m p'); ok(await p.evaluate(() => navigator.clipboard.readText()) === P.s, 'copy the link');
    const [d] = await Promise.all([p.waitForEvent('download', { timeout: 30000 }), p.click('[data-go=seesaw]')]);
    ok(d.suggestedFilename() === 'Multiply fractions by integers.pdf' && await pagesOf(d) === 3, 'PDF: ' + d.suggestedFilename() + ' ' + await pagesOf(d));
    await p.waitForSelector('.asg-open'); await p.waitForTimeout(150); await shot(p, 'seesaw');
    await p.waitForSelector('.asg-g input:not(:disabled)'); while (await p.locator('.asg-g input:checked').count()) await p.locator('.asg-g input:checked').first().uncheck();
    ok(await p.locator('[data-go=seesaw]').isDisabled() && !(await p.getAttribute('[data-go=google]', 'href')), 'nothing ticked: nothing to send');
    await p.keyboard.press('Escape'); ok(!(await p.$('.asg')) && await B.evaluate(e => e === document.activeElement), 'Escape closes, back to the button');
    // the assessment
    const T = p.locator('[data-assign-test="g5-fractions-b/standard-pre"]').first(); await T.scrollIntoViewIfNeeded(); await shot(p, 'test-row'); await T.click(); await p.waitForSelector('.asg-all');
    ok(/17 questions/.test(await p.innerText('.asg-all')) && /\?t=g5-fractions-b\/standard-pre$/.test(await p.getAttribute('[data-go=page]', 'href')), 'assessment panel'); await shot(p, 'test-panel');
    await p.close();
  }
  async function student() {
    const u = `lessons/student/?l=${S}&p=youdo,exit`, p = await page(u, { width: 1180, height: 820 }); await p.waitForFunction(() => window.__ready);
    const words = await p.innerText('body'); ok(!/Guide|answer key|Show answer/i.test(words) && !(await p.$('a')), 'no Guide, no answers, no way out');
    const box = async () => (await p.locator('#ink').boundingBox()), n = () => p.evaluate(() => Object.values(JSON.parse(sessionStorage.getItem('awsajWork:' + location.search) || '{}')).flat().length);
    let r = await box(); const at = (x, y) => [r.x + r.width * x, r.y + r.height * y];
    const line = async pts => { await p.mouse.move(...at(...pts[0])); await p.mouse.down(); for (const q of pts.slice(1)) await p.mouse.move(...at(...q), { steps: 6 }); await p.mouse.up(); };
    ok(await p.getAttribute('[data-tool=type]', 'aria-pressed') === 'true', 'a Chromebook starts on Type'); await p.click('[data-tool=pen]');
    await line([[.85, .43], [.8, .47], [.8, .5], [.84, .5], [.84, .475], [.8, .48]]); ok(await n() === 1, 'pen');
    await p.click('[data-tool=type]'); await p.mouse.click(...at(.8, .573)); await p.keyboard.type('7'); await p.keyboard.press('Enter'); ok(await n() === 2, 'type'); await shot(p, 'student');
    await p.mouse.click(...at(.81, .573)); await p.keyboard.type('1'); await p.keyboard.press('Enter'); ok(await n() === 2 && await p.evaluate(() => Object.values(JSON.parse(sessionStorage.getItem('awsajWork:' + location.search))).flat().pop().t) === '71', 'typed words open again');
    await p.keyboard.press('Control+z'); ok(await n() === 1, 'undo'); await p.mouse.click(...at(.8, .573)); await p.keyboard.type('7'); await p.click('#next'); ok(await n() === 2, 'words still being typed are kept on Next');
    await p.keyboard.press('ArrowLeft'); ok(/1 of 6/.test(await p.innerText('#count')), 'left arrow'); await p.keyboard.press('ArrowRight');
    ok(/2 of 6/.test(await p.innerText('#count')), 'Next'); await p.reload(); await p.waitForFunction(() => window.__ready); await p.waitForTimeout(200); ok(await n() === 2, 'the writing is still there after a reload');
    const blue = await p.evaluate(() => { const c = document.querySelector('#ink'), a = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 3; i < a.length; i += 4) if (a[i]) k++; return k; }); ok(blue > 200, 'and drawn');
    await p.click('[data-tool=erase]'); r = await box(); await p.mouse.click(...at(.8, .49)); ok(await n() === 1, 'eraser');
    const [d] = await Promise.all([p.waitForEvent('download'), p.click('#save')]); ok(/my work\.pdf$/.test(d.suggestedFilename()) && await pagesOf(d) === 3, 'save my work'); if (DIR) await d.saveAs(DIR + '/work.pdf');
    await p.waitForSelector('#done:not([hidden])'); await shot(p, 'done'); await p.click('#close'); await p.close();
  }
  async function others() {
    {   // a weekly quiz's page is only in its folder's packed file on the site: still one card for each question. A paper in frames: whole pages
      const p = await ctx.newPage(); await p.route(/tests\/quiz-[^/]+\/[^/]+\.(html|json)$/, r => r.fulfill({ status: 404, body: '' })); await p.goto(BASE + 'lessons/student/'); await p.waitForFunction(() => window.AwsajParts);
      const q = await p.evaluate(async () => { const o = []; for (const t of ['quiz-g5-standard/w13', 'diagnostic/place-value']) { const x = await window.AwsajParts.load({ t }); o.push(x.title, x.items.length, !!x.items[0].whole); } return o.join('|'); });
      ok(q === 'Week 3 quiz: Multiply fractions; scaling; area|5|false|Assessment|9|true', 'packed quiz, framed paper: ' + q); await p.close();
    }
    for (const [q, m] of [[`?l=${S}`, /not complete/], ['?t=g5-fractions-b/standard-pre-key', /not complete/], ['?l=../../x&p=exit', /not complete/]]) { const p = await page('lessons/student/' + q); await p.waitForTimeout(300); ok(m.test(await p.innerText('#msg')), 'a wrong link says so: ' + q); await p.close(); }
    const p = await page(`lessons/student/?l=${S}&p=mastery,hw`, { width: 390, height: 780 }); await p.waitForFunction(() => window.__ready, null, { timeout: 30000 });
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth && document.querySelector('#card').getBoundingClientRect().width > 300), 'a phone: it fits'); await shot(p, 'phone');
    const t = await page('lessons/student/?t=g5-fractions-b/standard-pre', { width: 1180, height: 820 }); await t.waitForFunction(() => window.__ready); ok(/1 of 17/.test(await t.innerText('#count')), 'the assessment: 17 questions'); await shot(t, 'student-test');
  }
  await Promise.all([site(), student(), others()].map(x => x.catch(e => { fail++; console.log('  FAIL ' + e.message.split('\n').slice(0, 3).join(' ')); })));
  ok(!errs.length, 'script errors: ' + errs); console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
