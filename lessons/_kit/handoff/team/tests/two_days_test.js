// The stop point after We Do in the 11 longest lessons (lessons/player/twodays.js). node two_days_test.js PORT
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = 'http://localhost:' + (process.argv[2] || 8123), SHOT = process.env.SHOT;
let ok = 0, bad = 0; const t = (n, c, x) => { c ? ok++ : bad++; if (!c) console.log('FAIL', n, x === undefined ? '' : JSON.stringify(x)); };
(async () => {
  const br = await chromium.launch();
  const lesson = async (slug, q = '', size = { width: 1440, height: 810 }) => {
    const cx = await br.newContext({ viewport: size, serviceWorkers: 'block' }), p = await cx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
    await p.goto(`${B}/lessons/${slug}/?layout=aplus&bar=simple${q}`); await p.waitForFunction(() => window.AwsajParts && window.AwsajParts.plan().length && window.AwsajTwoDays && window.AwsajEndLesson && document.querySelector('#lyBot [data-sb="next"]'), null, { timeout: 60000 }); await p.waitForTimeout(1500); return p; };
  const at = p => p.evaluate(() => { const L = window.AwsajParts.plan(), f = n => L.find(x => x.name === n).idx, w = f('We Do'); return { cur: window.AwsajPlayer.nav.cur(), we: w[w.length - 1], you: f('You Do')[0], open: AwsajTwoDays.isOpen(), flags: document.querySelectorAll('#partbar .two-flag').length }; });
  const go = async (p, i) => { await p.evaluate(i => AwsajPlayer.nav.go(i), i); await p.waitForTimeout(500); };
  // nothing in the lesson-parts row is cut off: the same row without the flag is the measure at narrow screens
  const fits = async (p, slug, where) => { for (const w of [1920, 1440, 1366, 1280]) { await p.setViewportSize({ width: w, height: 800 }); await p.waitForTimeout(350);
    const cut = () => p.evaluate(() => { AwsajFitParts(); const e = document.querySelector('#partbar'), k = e.querySelector('.pb-track'); return Math.max(k.scrollWidth - k.clientWidth, e.scrollWidth - e.clientWidth); });
    const c1 = await cut(); let c0 = 0; if (c1 > 1) { await p.evaluate(() => { document.querySelector('.two-flag').style.display = 'none'; }); c0 = await cut(); await p.evaluate(() => AwsajParts.render()); }
    t(`${slug} the row fits on ${where} at ${w}`, c1 <= 1, { cut: c1, withoutFlag: c0 }); } await p.setViewportSize({ width: 1440, height: 810 }); await p.waitForTimeout(300); };
  const next = async p => { await p.click('#lyBot [data-sb="next"]'); await p.waitForTimeout(700); };
  const p0 = await lesson('g5-short-division'), LIST = await p0.evaluate(() => AwsajTwoDays.LIST); await p0.context().close();
  t('11 lessons', LIST.length === 11);
  const one = async slug => {
    const p = await lesson(slug); let a = await at(p);
    t(slug + ' You Do comes right after We Do', a.you === a.we + 1, a); t(slug + ' one flag', a.flags === 1, a);
    t(slug + ' flag sits before You Do', await p.evaluate(() => { const f = document.querySelector('.two-flag'); return f.previousElementSibling.dataset.name === 'We Do' && f.nextElementSibling.dataset.name === 'You Do'; }));
    await go(p, a.we - 1); await next(p); a = await at(p); t(slug + ' closed on the last We Do', !a.open && a.cur === a.we, a);
await fits(p, slug, 'We Do');
    await next(p); a = await at(p); t(slug + ' card opens after We Do', a.open && a.cur === a.you, a);
    await fits(p, slug, 'You Do');
    if (SHOT) await p.screenshot({ path: `${SHOT}/${slug}.png` });
    await p.click('[data-ts="on"]'); await next(p); a = await at(p); t(slug + ' Keep going goes on', !a.open && a.cur > a.you, a);
    // day 2: the lesson opens at You Do
    await go(p, a.we); await next(p); await p.goto(`${B}/lessons/${slug}/?layout=aplus&bar=simple`); await p.waitForTimeout(4000); a = await at(p); t(slug + ' opens at You Do the next day', a.cur === a.you && !a.open, a);
    await go(p, 1); await p.click('.two-flag'); await p.waitForTimeout(500); a = await at(p); t(slug + ' the flag goes to You Do', a.cur === a.you && !a.open, a);
    t(slug + ' no errors', !p.errs.length, p.errs); await p.context().close();
  };
  for (let i = 0; i < LIST.length; i += 3) await Promise.all(LIST.slice(i, i + 3).map(one));
  { const p = await lesson('g4-add-whole-numbers-with-more-than-four-digits'); let a = await at(p); await go(p, a.we); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(700); t('the right arrow opens it', (await at(p)).open);
    await p.keyboard.press('Escape'); t('Esc closes it', !(await at(p)).open);
    await go(p, a.we); await next(p); await p.click('#lyBot [data-sb="back"], #lyBot [data-sb="prev"]').catch(() => { }); await p.waitForTimeout(600); 
    await go(p, a.we); await next(p); await Promise.all([p.waitForNavigation({ timeout: 8000 }).catch(() => { }), p.click('[data-ts="end"]')]); t('Finish day 1 leaves the lesson', !/g4-add-whole/.test(p.url()), p.url()); await p.context().close(); }
  { const p = await lesson('g4-add-whole-numbers-with-more-than-four-digits'); let a = await at(p); await p.click('[data-groups="2"]'); await p.click('#gpPop .gp-s'); await p.waitForTimeout(1200);
    const y = await p.evaluate(() => AwsajShort.on()); a = await at(p); t('2 groups: no flag', y && a.flags === 0, { y, a });
    await go(p, a.we); await next(p); t('2 groups: no card', !(await at(p)).open); await p.context().close(); }
  { const cx = await br.newContext({ viewport: { width: 1440, height: 810 }, serviceWorkers: 'block' }), p = await cx.newPage(); await p.goto(`${B}/lessons/g4-round-to-check-answers/?layout=aplus&bar=simple`); await p.waitForTimeout(5000);
    t('another lesson: no flag, no card', await p.evaluate(() => !AwsajTwoDays.has() && !document.querySelector('.two-flag'))); await cx.close(); }
  console.log(ok + ' passed, ' + bad + ' failed'); await br.close(); process.exit(bad ? 1 : 0);
})();
