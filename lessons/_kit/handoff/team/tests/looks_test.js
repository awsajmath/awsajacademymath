// Looks (UX wave 3, looks.js + looks.css): Light / Dark / Soft lavender, one choice in the player's More menu and on
// number-fluency.html, saved on the device (awsajPlayer:aplus:theme), shared by the lesson player and Number Fluency.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/looks_test.js PORT
require('./teacher_view.js');
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');
const port = process.argv[2] || 8000, BASE = `http://127.0.0.1:${port}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const LESSON = 'lessons/g3-multiply-by-10/index.html?layout=aplus&bar=simple';
const BARS = { light: 'rgb(255, 255, 255)', dark: 'rgb(14, 12, 11)', lavender: 'rgb(59, 53, 148)' };

const contrast = () => {
  const rgb = s => { const n = (s.match(/[\d.]+/g) || []).map(Number); return /^color\(/.test(s) ? n.map((v, i) => i < 3 ? v * 255 : v) : n; };
  const lum = c => { const a = c.slice(0, 3).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * a[0] + .7152 * a[1] + .0722 * a[2]; };
  const bgOf = e => { while (e) { if (e.nodeType === 1 && getComputedStyle(e).display !== 'contents') { const c = rgb(getComputedStyle(e).backgroundColor); if (c.length >= 3 && (c[3] === undefined || c[3] > .5)) return c; } e = e.parentElement || (e.getRootNode && e.getRootNode().host); } return [255, 255, 255]; };
  const cr = e => { const a = lum(rgb(getComputedStyle(e).color)), b = lum(bgOf(e)); return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); };
  const low = [];
  ['#coachRow .pb-name', '#coachRow .pb-lab', '#aphdr .ttl b', '#lyBot #sbCount', '#lyBot .ly-ut b', '#lyBot .sb-b', '#guide .g3it', '#guide .g3tsh', '#guide .g3mat', '#apTabbar .ap-tab .tn']
    .forEach(s => document.querySelectorAll(s).forEach(e => { if (e.offsetWidth && cr(e) < 4.5) low.push(s + ' "' + e.textContent.trim().slice(0, 16) + '" ' + cr(e).toFixed(2)); }));
  return low;
};

(async () => {
  // the generated Number Fluency dark rules match numfluency.js and number-fluency.html
  try { execFileSync('python3', [path.join(ROOT, 'lessons/_kit/build_looks.py'), '--check'], { stdio: 'pipe' }); ok(true); } catch (e) { ok(false, 'looks.css is out of date: run python3 lessons/_kit/build_looks.py'); }

  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(BASE + LESSON + '#slide=2'); await p.waitForTimeout(4500);
  let s = await p.evaluate(() => ({ look: document.documentElement.dataset.look, slides: document.documentElement.dataset.slides, api: !!window.AwsajLooks }));
  ok(s.api && s.look === 'light' && s.slides === 'white', `starts on Light, slides white ${JSON.stringify(s)}`);

  // More has the Look block: three looks, the Slides choice only in Dark
  await p.click('#sbMoreBtn'); await p.waitForTimeout(500);
  s = await p.evaluate(() => ({ lk: [...document.querySelectorAll('#sbMore .lk-menu [data-lk]')].map(b => b.textContent.trim()), on: document.querySelector('#sbMore [data-lk].on')?.dataset.lk,
    slidesShown: !document.querySelector('#sbMore .lk-slides').hidden, first: document.querySelector('#sbMore').firstElementChild.className }));
  ok(s.lk.join() === 'Light,Dark,Soft lavender' && s.on === 'light' && s.first === 'lk-menu', `More: Look block first, Light / Dark / Soft lavender ${JSON.stringify(s)}`);
  ok(!s.slidesShown, 'More: the Slides choice is hidden in Light');
  ok(await p.evaluate(() => !document.querySelector('#apSet [data-th]')), 'no second theme control in Settings');

  for (const look of ['dark', 'lavender', 'light']) {
    await p.click(`#sbMore [data-lk=${look}]`); await p.waitForTimeout(450);
    s = await p.evaluate(() => ({ look: document.documentElement.dataset.look, saved: localStorage.getItem('awsajPlayer:aplus:theme'), open: !document.querySelector('#sbMore').hidden,
      bar: getComputedStyle(document.querySelector('#aphdr')).backgroundColor, bot: getComputedStyle(document.querySelector('#lyBot')).backgroundColor,
      rail: getComputedStyle(document.querySelector('#apPen')).backgroundColor, slidesShown: !document.querySelector('#sbMore .lk-slides').hidden }));
    ok(s.look === look && s.saved === JSON.stringify(look) && s.open, `${look}: chosen in More, saved, More stays open ${JSON.stringify(s)}`);
    ok(s.bar === BARS[look] && s.rail === BARS[look], `${look}: top bar and rail in the look's bar colour ${s.bar} ${s.rail}`);
    if (look !== 'light') ok(s.bot === BARS[look], `${look}: bottom bar in the bar colour ${s.bot}`);
    ok(s.slidesShown === (look === 'dark'), `${look}: Slides choice shown only in Dark`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    const low = await p.evaluate(contrast);
    ok(!low.length, `${look}: main words 4.5:1 or more ${JSON.stringify(low)}`);
    await p.click('#sbMoreBtn'); await p.waitForTimeout(400);
  }

  // Dark + Match the look: the slide follows, the student sheet stays white paper
  await p.click('#sbMore [data-lk=dark]'); await p.waitForTimeout(300);
  await p.click('#sbMore [data-lks=match]'); await p.waitForTimeout(400);
  s = await p.evaluate(() => ({ slides: document.documentElement.dataset.slides, saved: localStorage.getItem('awsajPlayer:aplus:dim'), f: getComputedStyle(document.querySelector('#stage')).filter,
    sheet: [...document.querySelectorAll('.spage')].slice(0, 3).map(x => getComputedStyle(x).filter + ' ' + getComputedStyle(x).backgroundColor) }));
  ok(s.slides === 'match' && s.saved === 'true' && /invert/.test(s.f), `Dark: Match the look recolours the slide ${JSON.stringify(s)}`);
  ok(s.sheet.every(x => /^none rgb\(255, 255, 255\)/.test(x)), `the student sheet stays white paper ${JSON.stringify(s.sheet)}`);
  await p.click('#sbMore [data-lks=white]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('#stage')).filter === 'none' && document.documentElement.dataset.slides === 'white'), 'Dark: Keep white keeps the slide white');

  // remembered over a reload; Number Fluency (its shadow root) follows the same choice
  await p.goto(BASE + LESSON + '&nf=1#slide=2'); await p.waitForTimeout(5000);
  s = await p.evaluate(() => { const h = document.getElementById('nfRoot'), nf = h && h.shadowRoot && h.shadowRoot.querySelector('.nf');
    return { look: document.documentElement.dataset.look, host: h && h.dataset.look, css: !!(h && h.shadowRoot.querySelector('link[href*="looks.css"]')), bg: nf && getComputedStyle(nf).backgroundColor }; });
  ok(s.look === 'dark' && s.host === 'dark' && s.css && s.bg === 'rgb(39, 34, 31)', `Number Fluency in the lesson follows Dark ${JSON.stringify(s)}`);

  // number-fluency.html: the same saved choice, and its own Look switch
  await p.goto(BASE + 'number-fluency.html'); await p.waitForTimeout(3000);
  s = await p.evaluate(() => ({ look: document.documentElement.dataset.look, seg: [...document.querySelectorAll('#lkSlot [data-lk]')].map(b => b.dataset.lk + (b.classList.contains('on') ? '*' : '')), bg: getComputedStyle(document.body).backgroundColor }));
  ok(s.look === 'dark' && s.seg.join() === 'light,dark*,lavender' && s.bg === 'rgb(39, 34, 31)', `number-fluency.html follows Dark and has the Look switch ${JSON.stringify(s)}`);
  await p.click('#lkSlot [data-lk=lavender]'); await p.waitForTimeout(400);
  s = await p.evaluate(() => ({ look: document.documentElement.dataset.look, saved: localStorage.getItem('awsajPlayer:aplus:theme') }));
  ok(s.look === 'lavender' && s.saved === '"lavender"', `number-fluency.html: Soft lavender chosen and saved ${JSON.stringify(s)}`);
  await p.goto(BASE + LESSON + '#slide=2'); await p.waitForTimeout(4000);
  ok(await p.evaluate(() => document.documentElement.dataset.look) === 'lavender', 'the lesson opens in the look chosen on number-fluency.html');

  // an old "auto" still works (the screen's own light or dark)
  const c2 = await b.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'dark' });
  await c2.addInitScript(() => localStorage.setItem('awsajPlayer:aplus:theme', '"auto"'));
  const p2 = await c2.newPage(); await p2.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); await p2.goto(BASE + LESSON + '#slide=2'); await p2.waitForTimeout(4000);
  ok(await p2.evaluate(() => document.documentElement.dataset.look) === 'dark', 'an old "auto" with a dark screen opens Dark');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(`looks: ${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
