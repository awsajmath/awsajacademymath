// The lesson's top bar over Number Fluency (Tim 23 Dec: "resources should still open on this screen")
//   Resources, Print, How this works and More (with its Settings, Feedback, Stations timer) stand in front of the panel,
//   a running drill and the answers screen; a running round waits; a lesson button in More brings the lesson to the front
//   node lessons/_kit/handoff/team/tests/nf_topbar_test.js PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const start = async (mode, size) => {
    const p = await b.newPage({ viewport: size || { width: 1766, height: 830 } }); p.on('pageerror', e => ok(false, 'page error ' + e.message));
    await p.addInitScript(() => localStorage.setItem('awsajNF:set', JSON.stringify({ sec: 'tap', count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: false, echoEnd: false, sound: 'off', oneBy: 1 })));
    await p.goto(`${B}/lessons/g1-measure-in-centimetres/index.html?layout=aplus&bar=simple`);
    await p.waitForFunction(() => window.AwsajNF && document.querySelector('#apNF') && document.querySelector('#aphdr #sbMoreBtn') && document.querySelector('#lyHow'), null, { timeout: 30000 }); await p.waitForTimeout(1500);
    await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(400);
    if (mode !== 'panel') { await p.evaluate(() => window.AwsajNF.act({ act: 'play', who: 'class' })); await p.locator('#nfRoot [data-act=asksec][data-v="tap"]').click(); await p.waitForSelector('#nfRoot .bigf'); }
    if (mode === 'answers') for (let i = 0; i < 10; i++) await p.locator('#nfRoot [data-act=next]').click();
    // in front: the middle and the four corners of the box belong to it
    p.front = sel => p.evaluate(s => { const e = document.querySelector(s); if (!e || !e.getClientRects().length) return 0; const r = e.getBoundingClientRect(), x0 = Math.max(r.left, 0) + 20, x1 = Math.min(r.right, innerWidth) - 20, y0 = Math.max(r.top, 0) + 20, y1 = Math.min(r.bottom, innerHeight) - 20;
      return [[(x0 + x1) / 2, (y0 + y1) / 2], [x0, y0], [x1, y0], [x0, y1], [x1, y1]].filter(([x, y]) => { const q = document.elementFromPoint(x, y); return q && (e === q || e.contains(q)); }).length; }, sel);
    p.up = sel => p.evaluate(s => { const e = document.querySelector(s); return !!(e && e.getClientRects().length); }, sel);
    p.waits = () => p.locator('#nfRoot .adj').count(); return p;
  };
  const four = async (mode, size) => {
    const p = await start(mode, size), w = mode + ' ' + (size ? size.width : '') + ': ';
    for (const [n, btn, box] of [['Resources', '#apRes', '#navResBox'], ['Print', '#apHdrPrint', '#navPrintBox'], ['How this works', '#lyHow', '#lyMap'], ['More', '#sbMoreBtn', '#sbMore']]) {
      await p.click(btn); await p.waitForTimeout(400); ok(await p.front(box) >= 4, w + n + ' shows in front');
      if (mode === 'drill') ok(await p.waits() === 1, w + n + ' makes the round wait');
      if (n === 'How this works') ok(/Number Fluency/.test(await p.innerText('#lyMap')) && !/The slide/.test(await p.innerText('#lyMap')), w + 'the map tells of this screen, not of the slide under it');
      if (n === 'More') await p.click(btn); else await p.keyboard.press('Escape');
      await p.waitForTimeout(250); ok(!await p.up(box), w + n + ' closes'); ok(await p.evaluate(() => window.AwsajNF.isOpen() && !window.AwsajNF.isAway()), w + n + ': Number Fluency is still there');
      if (mode === 'drill') { ok(await p.waits() === 1, w + n + ' closed: still paused'); await p.locator('#nfRoot .adj .go').click(); }
    } await p.close();
  };
  const more = async (label, box) => {
    const p = await start('drill'); await p.click('#sbMoreBtn'); await p.waitForTimeout(300); await p.locator('#sbMore [data-sb]', { hasText: label }).first().click(); await p.waitForTimeout(700);
    if (box) ok(await p.front(box) >= 4, 'More > ' + label + ' shows in front');
    else { ok(await p.evaluate(() => window.AwsajNF.isAway()), 'More > ' + label + ' brings the lesson to the front'); await p.evaluate(() => window.AwsajNF.away(false)); ok(await p.locator('#nfRoot .bigf').count() === 1, label + ': the round is still there'); }
    await p.close();
  };
  await Promise.all([four('panel'), four('drill'), four('answers'), four('answers', { width: 1366, height: 768 })]);
  await Promise.all([more('Settings', '#apSet .sh, #apSet'), more('Feedback', '#fbm .box'), more('Stations timer', '#stPanel'), more('Guide'), more('Highlight')]);
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
