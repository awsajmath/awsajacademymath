// R06 + R09 (Tim, 20 Dec): every top bar marks only the current page (black fill / ink ring + gold underline); Home marks none.
// The strand pages use the site top bar (strandbar.js) with a breadcrumb, and its links go where the site's bar goes.
// node lessons/_kit/handoff/team/tests/topbar_current_test.js PORT
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000, B = `http://localhost:${PORT}`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const cur = p => p.evaluate(() => {
  const bar = document.getElementById('maTop') || document.getElementById('nfTop');
  const items = [...bar.querySelectorAll('a,button')].filter(e => !e.closest('.ma-toppw') && !e.closest('#lkSlot') && !e.closest('[role=menu]') && e.offsetParent);
  const black = items.filter(e => getComputedStyle(e).backgroundColor === 'rgb(26, 22, 20)').map(e => e.textContent.trim());
  const current = items.filter(e => e.getAttribute('aria-current') === 'page').map(e => e.getAttribute('data-nav') || e.getAttribute('data-grade') || e.getAttribute('data-top-strand') || e.textContent.trim());
  return { black, current };
});
(async () => {
  const br = await chromium.launch(), ctx = await br.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage();
  const app = async (route, pw) => { await p.goto(B + '/index.html'); await p.waitForSelector('#maTop'); await p.waitForTimeout(500); await p.evaluate(([r, w]) => { localStorage.setItem('awsaj_route', r); localStorage.setItem('awsaj_pathway', w); }, [route, pw]); await p.reload(); await p.waitForSelector('#maTop'); await p.waitForTimeout(1500); return cur(p); };
  let r = await app('null', 'grade'); ok(r.current.length === 0 && r.black.length === 0, 'Home: nothing current, nothing black ' + JSON.stringify(r));
  r = await app('null', 'intervention'); ok(r.current.length === 0 && r.black.length === 0, 'Home (Intervention): nothing current ' + JSON.stringify(r));
  r = await app('{"p":"track"}', 'grade'); ok(r.current.join() === 'track' && r.black.length === 1 && /My Teaching/.test(r.black[0]), 'My Teaching: only My Teaching is black ' + JSON.stringify(r));
  r = await app('{"p":"assess"}', 'grade'); ok(r.current.join() === 'assess' && r.black.length === 1, 'Assessments: only Assessments is black ' + JSON.stringify(r));
  r = await app('{"g":"G3"}', 'grade'); ok(r.current.join() === 'G3' && r.black.length === 0, 'Grade 3: only the 3 pill is current, nothing black ' + JSON.stringify(r));
  const und = await p.evaluate(() => getComputedStyle(document.querySelector('#maTop [data-grade=G3]'), '::after').backgroundColor);
  ok(und === 'rgb(246, 201, 106)', 'Grade 3 pill has the gold underline ' + und);
  await p.goto(B + '/number-fluency.html'); await p.waitForSelector('#nfTop'); r = await cur(p);
  ok(r.current.length === 1 && r.black.length === 1 && /Number Fluency/.test(r.black[0]), 'Number Fluency: only Number Fluency is black ' + JSON.stringify(r));
  // the strand page
  const SL = 'multiplication-division-operations';
  await p.goto(`${B}/lessons/intervention/${SL}/`); await p.waitForSelector('#maTop[data-strand-bar]'); await p.waitForSelector('.pwp, [data-strand-title]'); r = await cur(p);
  ok(r.current.join() === SL && r.black.length === 0, 'strand page: only this strand pill is current ' + JSON.stringify(r));
  const S = await p.evaluate(() => ({ sw: !!document.querySelector('.pw-switch,.pw-top'), crumbs: [...document.querySelectorAll('.ma-crumbs li')].map(l => l.textContent.trim()).join(' › '),
    nav: [...document.querySelectorAll('#maTop [data-nav]')].map(e => e.dataset.nav), pills: document.querySelectorAll('#maTop [data-top-strand]').length,
    iv: document.querySelector('#maTop [data-top-pathway=intervention]').getAttribute('aria-pressed'), ts: document.querySelectorAll('#maTop .sb-ts button').length,
    nf: document.querySelector('#maTop [data-nav=fluency]').getAttribute('href'), st: document.querySelector('#maTop [data-top-strand=geometry]').getAttribute('href'),
    top: Math.round(document.getElementById('maTop').getBoundingClientRect().top) }));
  ok(!S.sw, 'strand page: the old pathway switch bar and loose buttons are gone');
  ok(S.crumbs === 'Home › Intervention › Multiplication and Division', 'strand page breadcrumb ' + S.crumbs);
  ok(['home', 'track', 'assess', 'fluency', 'school'].every(n => S.nav.includes(n)) && S.pills === 8 && S.iv === 'true' && S.ts >= 2, 'strand page bar has every entry ' + JSON.stringify(S));
  ok(S.nf === '../../../number-fluency.html' && S.st === '../geometry/' && S.top === 0, 'strand page links ' + JSON.stringify(S));
  await p.click('#maTop [data-nav=school]'); ok(await p.isVisible('#maTop [role=menu] [data-page=extra]'), 'More opens its menu'); await p.keyboard.press('Escape');
  await p.click('#maTop [data-nav=track]'); await p.waitForSelector('#maTop [data-nav=track][aria-current=page]', { timeout: 15000 }).then(() => ok(true), () => ok(false, 'My Teaching link opens My Teaching'));
  await p.goto(`${B}/lessons/intervention/${SL}/`); await p.waitForSelector('#maTop[data-strand-bar]');
  await p.click('#maTop [data-top-strand=geometry]'); await p.waitForSelector('#maTop [data-top-strand=geometry][aria-current=page]', { timeout: 15000 }).then(() => ok(true), () => ok(false, 'a strand pill opens that strand page'));
  await p.click('.ma-crumbs [data-crumb=intervention]'); await p.waitForSelector('.pw-tiles'); r = await cur(p);
  ok(r.current.length === 0 && (await p.evaluate(() => [...document.querySelectorAll('.ma-crumbs li')].map(l => l.textContent.trim()).join(' › '))) === 'Home › Intervention', 'all strands page: crumb, nothing current');
  await p.click('#maTop [data-top-pathway=grade]'); await p.waitForSelector('#maTop [data-grade=G3]', { timeout: 15000 }).then(() => ok(true), () => ok(false, 'Grade level opens the site on the grade level pathway'));
  // keyboard focus stays visible
  await p.goto(`${B}/lessons/intervention/${SL}/`); await p.waitForSelector('#maTop[data-strand-bar]'); await p.focus('#maTop [data-nav=track]'); await p.keyboard.press('Shift+Tab'); await p.keyboard.press('Tab');
  ok(await p.evaluate(() => getComputedStyle(document.activeElement).outlineStyle !== 'none'), 'keyboard focus is visible in the strand bar');
  await br.close(); console.log(`topbar_current_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
