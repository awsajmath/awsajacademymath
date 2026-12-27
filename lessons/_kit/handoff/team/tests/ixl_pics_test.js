// The big picture previews of IXL skills and MW4K sheets (Tim, 23 Dec, look A):
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/ixl_pics_test.js PORT
//  - every IXL skill of home/ixl_links.json has a drawing of our own that can be drawn, and none of it comes from IXL
//  - the lesson's Resources panel: IXL and MW4K tiles, 3 across, 3 of each group shown, "Show all"; a sheet opens in the player;
//    a sheet whose page will not load says PDF; a lesson with no IXL skill keeps its Search IXL button
//  - More resources on a strand page (home/stdpop.js, home/wsprev.js): the same, 4 across (2 in a narrow panel), with the name under each picture
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), PORT = +(process.argv[2] || 8841), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const P = require(path.join(ROOT, 'home/ixlpics.js')), rd = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')), X = rd('home/ixl_links.json'), D = rd('home/ixl_pics.json');
for (const g in X.s) for (const [n, s] of X.s[g]) { const q = D[X.g[g] + '/' + s] || D[s]; let h = ''; try { h = q && P.svg(q); } catch (e) { } ok(h && !/NaN|undefined|<image|https?:/.test(h), `${g} ${n}: a drawing`); }
const files = fs.readdirSync(path.join(ROOT, 'lessons/player/res')).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5));
const none = files.find(s => !X.l[s] && (rd(`lessons/player/res/${s}.json`).ixl || []).some(x => /^Search IXL/.test(x.n)));
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), errs = [];
  await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 404, body: '' }));
  const lesson = async s => { const p = await c.newPage(); p.on('pageerror', e => errs.push(s + ' ' + e)); await p.goto(B + `lessons/${s}/?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajRes, null, { timeout: 20000 }); await p.evaluate(() => window.AwsajRes.open()); await p.waitForSelector('#navResBox .rg', { timeout: 20000 }); return p; };
  const S = 'g4-convert-improper-fractions-to-mixed-numbers', p = await lesson(S), e = rd(`lessons/player/res/${S}.json`);
  const G = await p.evaluate(() => [...document.querySelectorAll('#navResBox .px-g')].map(g => { const t = [...g.children]; return { head: g.previousElementSibling.textContent, n: t.length, shown: t.filter(x => x.offsetParent).length, cols: getComputedStyle(g).gridTemplateColumns.split(' ').length, pics: t.filter(x => x.querySelector('svg.ixp')).length, href: t[0].getAttribute('href') }; }));
  const ix = G.filter(g => /^IXL/.test(g.head)), mw = G.filter(g => /^MW4K/.test(g.head)), L = X.l[S];
  ok(ix.reduce((a, g) => a + g.n, 0) === ['c', 'r', 'p'].reduce((a, k) => a + (L[k] || []).length, 0) && ix.every(g => g.pics === g.n && /^https:\/\/www\.ixl\.com\/math\/grade-/.test(g.href)), 'player: every IXL skill is a picture that opens IXL');
  ok(mw.reduce((a, g) => a + g.n, 0) === ['c', 'r', 'p'].reduce((a, k) => a + (e.ws[k] || []).length, 0) && mw.every(g => /\/lessons\/player\/\.\.\/sheet\/\?/.test(g.href)), 'player: every MW4K sheet is a picture that opens in the player');
  ok(G.every(g => g.cols === 3 && g.shown === Math.min(3, g.n)), 'player: 3 across, 3 shown');
  await p.waitForTimeout(500); ok(await p.evaluate(() => { document.querySelectorAll('#navResBox .px-p.pg img').forEach(i => { i.loading = 'eager'; }); return new Promise(r => setTimeout(() => r([...document.querySelectorAll('#navResBox .px-p.pg')].every(x => x.textContent === 'PDF')), 1500)); }), 'player: PDF when a page will not load');
  await p.click('#navResBox [data-all]'); ok(await p.evaluate(() => { const w = document.querySelector('#navResBox [data-all]'); return w.textContent === 'Show fewer' && [...w.parentNode.querySelectorAll('.px-t')].every(t => t.offsetParent); }), 'player: Show all');
  await p.close();
  if (none) { const q = await lesson(none); ok(await q.evaluate(() => /Search IXL|IXL search|IXL/.test(document.querySelector('#navResBox .rs a[href*="ixl.com"]')?.textContent || '') && !document.querySelector('#navResBox .px-t[href*="ixl.com"]')), `${none}: the Search IXL button`); await q.close(); }
  const q = await c.newPage(); q.on('pageerror', x => errs.push('strand ' + x)); await q.goto(B + 'lessons/intervention/fractions-decimals-percentages/'); await q.waitForSelector(`[data-mr-btn="${S}"]`, { state: 'attached', timeout: 20000 });
  await q.click('.pw-views [data-view=full]'); await q.click('[data-pw-step=' + await q.$eval(`[data-mr-btn="${S}"]`, e => e.closest('.pw-rung').dataset.grade) + ']'); await q.$eval(`[data-mr-btn="${S}"]`, e => e.click()); await q.waitForSelector('.ll-mrp .px-t', { timeout: 10000 });
  const M = await q.evaluate(() => ({ g: [...document.querySelectorAll('.ll-mrp .px-g')].map(g => [getComputedStyle(g).gridTemplateColumns.split(' ').length, [...g.children].filter(x => x.offsetParent).length, g.children.length, g.querySelectorAll('svg.ixp').length]), w: [...document.querySelectorAll('.ll-mrp .ws-tile')].map(t => t.querySelector('.ws-tn').textContent === t.dataset.wsName), wide: document.querySelector('.ll-mrp .mr-c3').offsetWidth / document.querySelector('.ll-mrp').offsetWidth }));
  ok(M.g.length === 3 && M.g.every(([k, s, n, v]) => k === 4 && s === Math.min(4, n) && v === n), 'More resources: IXL pictures, 4 across, as on the grade page ' + JSON.stringify(M.g)); ok(M.w.length && M.w.every(Boolean), 'More resources: the name under every sheet'); ok(M.wide > .85, 'More resources: tiles across the whole panel');
  await q.click('.ll-mrp [data-ixl-all]'); ok(await q.evaluate(() => { const w = document.querySelector('.ll-mrp [data-ixl-all]'); return w.textContent === 'show fewer' && [...w.parentNode.querySelectorAll('.px-t')].every(t => t.offsetParent); }), 'More resources: show all');
  await q.setViewportSize({ width: 390, height: 800 }); ok(await q.evaluate(() => getComputedStyle(document.querySelector('.ll-mrp .px-g')).gridTemplateColumns.split(' ').length === 2), 'More resources on a phone: 2 across');
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close(); console.log(`${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})().catch(e => { console.log('CRASH', e.message); process.exit(1); });
