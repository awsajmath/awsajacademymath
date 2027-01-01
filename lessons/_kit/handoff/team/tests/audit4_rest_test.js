// Audit 4, 1 Jan 2027: what was left of its step 3.
//  - a feedback note on a hanging line is kept when the page closes, sent once on the next visit; with no storage and no line
//    the words stay on the screen (sitefb.js, player.js)
//  - the teacher cards of a group packet print 1/3, never "1 3" (shortprint.js)
//  - "Circle all" keys ring every right choice (key_fill/page.js named(), key_fills.json)
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/audit4_rest_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), B = `http://127.0.0.1:${+(process.argv[2] || 8762)}/`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' };
async function feedback(b, [name, url, btn, box, go, modal]) {
  const c = await b.newContext({ viewport: { width: 1280, height: 800 } }); let mode = 'hang', got = [];
  await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => { const q = r.request(); if (!/api\/feedback/.test(q.url())) return r.abort(); if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: CORS });
    if (mode === 'hang') return; if (mode === 'off') return r.abort(); got.push(JSON.parse(q.postData()).text); return r.fulfill({ status: 200, headers: CORS, body: '{}' }); });
  const open = async () => { const p = await c.newPage(); await p.goto(B + url); await p.waitForSelector(btn, { state: 'attached' }); await p.waitForTimeout(1500); return p; };
  const queue = p => p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_feedback_queue') || '[]').map(x => x.text)), tap = (p, s) => p.evaluate(s => document.querySelector(s).click(), s);
  const send = async (p, t) => { await tap(p, btn); await p.fill(box, t); await tap(p, go); await p.waitForTimeout(500); };
  let p = await open(); await send(p, 'slow'); ok((await queue(p)).join() === 'slow', name + ': a note on its way is saved on the device first'); await p.close();
  mode = 'ok'; p = await open(); await p.waitForTimeout(1500); ok(got.join() === 'slow' && !(await queue(p)).length, `${name}: the next visit sends it once (${got})`);
  got = []; await send(p, 'good'); ok(got.join() === 'good' && !(await queue(p)).length, `${name}: a good line sends it once and keeps nothing (${got})`);
  mode = 'off'; await p.evaluate(() => { Storage.prototype.setItem = () => { throw new Error('full'); }; }); await send(p, 'keep me');
  ok(await p.evaluate(([m, x]) => document.querySelector(m).classList.contains('open') && document.querySelector(x).value === 'keep me', [modal, box]), name + ': nothing can be saved or sent: the words stay on the screen'); await c.close();
}
// HF-07, HF-20, HF-22, HF-06: what is sent and who reads it, the question without its answer, words kept, a refused note comes back
async function words(b, [name, url, btn, box, go, modal, sent, msg]) {
  const c = await b.newContext({ viewport: { width: 1366, height: 768 } });
  await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => !/api\/feedback/.test(r.request().url()) ? r.abort() : r.fulfill({ status: r.request().method() === 'OPTIONS' ? 204 : 400, headers: CORS, body: '{}' }));
  const p = await c.newPage(); await p.goto(B + url); await p.waitForSelector(btn, { state: 'attached' }); await p.waitForTimeout(2500);
  const tap = s => p.evaluate(s => document.querySelector(s).click(), s), val = () => p.evaluate(x => document.querySelector(x).value, box), T = s => p.evaluate(s => document.querySelector(s).textContent, s);
  await tap(btn); ok(/Sent with your note: .*device\. Only the site owner reads it\./.test(await T(sent)), name + ': says what is sent and who reads it');
  await p.fill(box, 'half'); if (/^#sfb/.test(modal)) await p.mouse.click(5, 400); else await p.keyboard.press('Escape');
  ok(!await p.evaluate(m => document.querySelector(m).classList.contains('open'), modal), name + ': closes'); await tap(btn); ok(await val() === 'half', name + ': the words come back');
  await tap(go); await p.waitForTimeout(800);
  ok(await val() === 'half' && /shorter/.test(await T(msg)) && await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_feedback_queue') || '[]').length === 0), name + ': a refused note comes back and does not wait');
  await tap(modal === '#fbm' ? '#fbCancel' : '#sfbCancel'); await tap(btn); ok(await val() === '', name + ': Cancel drops the words'); await c.close();
}
async function noAnswer(b) {
  const p = await b.newPage(); await p.goto(B + 'lessons/g3-fractions-on-a-number-line/index.html?layout=aplus&bar=simple'); await p.waitForFunction(() => window.AwsajNav && AwsajNav.ask && window.AwsajAplus && AwsajAplus.ready, null, { timeout: 40000 }); await p.waitForTimeout(800);
  const t = await p.evaluate(() => { const it = AwsajNav.toc.flatMap(t => t.items).find(x => x.key === 'warm-1'); AwsajPlayer.nav.go(it.slide, it.pick); AwsajPlayer.feedback(); return document.getElementById('fbOnText').textContent; });
  ok(/47 \+ 47 = □/.test(t) && !/94/.test(t), 'the Feedback window shows the question, not the answer (' + t + ')'); await p.close();
}
async function packet(b) {
  const c = await b.newContext({ viewport: { width: 1366, height: 900 } }); await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); const p = await c.newPage();
  await p.goto(B + 'lessons/g4-subtract-from-a-mixed-number-breaking-the-whole/index.html?layout=aplus&bar=simple'); await p.waitForFunction(() => window.AwsajShort && window.AwsajShort.setGroups); await p.waitForTimeout(1500);
  await p.evaluate(() => { window.AwsajShort.setGroups(2); window.AwsajShort.setOn(true); }); const [w] = await Promise.all([c.waitForEvent('page'), p.evaluate(() => { window.AwsajShort.print('adult'); })]); await w.waitForSelector('.it .ln', { timeout: 25000 }); await w.waitForTimeout(1500);
  const t = await w.evaluate(() => [...document.querySelectorAll('.it .ln')].map(e => e.innerText).join(' ').replace(/\s+/g, ' ')); ok(/enough to take 4\/5/.test(t) && /4 2\/5 = 3 7\/5/.test(t) && !/\d \d+ \d/.test(t), 'teacher cards: fractions keep their line'); await c.close();
}
async function keys(b) {
  const p = await b.newPage();
  for (const [u, q, want] of [['g1-the-5-and-10-times-tables/extra', 'youdo-2', 'BDF'], ['g2-add-1s-across-a-10/extra', 'youdo-5', 'ACD'], ['g3-round-to-the-nearest-1000/sheet', 'youdo-6', 'FGHIJ'], ['g5-translations/sheet', 'wedo-3', 'AC'], ['g3-estimate-with-money-us-dollars-cents/extra', 'youdo-5', 'AB']]) {
    await p.goto(B + 'lessons/' + u + '.html?key'); await p.waitForTimeout(400);
    const got = await p.evaluate(q => [...document.querySelectorAll(`[data-q="${q}"] .lc`)].filter(e => e.matches('.kring') || e.querySelector('.kring')).map(e => e.querySelector('.L').textContent.trim()).join(''), q); ok(got === want, `${u} ${q}: rings ${want} (${got})`);
  }
  await p.close();
}
(async () => { const b = await chromium.launch(); await Promise.all([feedback(b, ['site', 'index.html', '#sfbBtn', '#sfbText', '#sfbSend', '#sfbM']), feedback(b, ['lesson', 'lessons/g4-factors/index.html', '#fbBtn', '#fbText', '#fbSend', '#fbm']), words(b, ['site', 'index.html', '#sfbBtn', '#sfbText', '#sfbSend', '#sfbM', '#sfbM .sent', '#sfbMsg']), words(b, ['lesson', 'lessons/g4-factors/index.html', '#fbBtn', '#fbText', '#fbSend', '#fbm', '#fbOnSent', '#fbMsg']), noAnswer(b), packet(b), keys(b)].map(x => x.catch(e => ok(false, String(e.message).split('\n')[0]))));
  await b.close(); console.log(`audit4_rest_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
