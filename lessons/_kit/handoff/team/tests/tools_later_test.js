// node tools_later_test.js [port] : a lesson's tools come after the lesson is ready (lessons/player/tk/later.js). The tool files are held back here, as on
// slow internet: the lesson works, a tool tapped early opens by itself, the tabs of last time come back, and a tool file that never comes breaks nothing.
'use strict';
require('./teacher_view.js');
const { execFileSync } = require('child_process'), path = require('path');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const PORT = process.argv[2] || 8977, B = `http://127.0.0.1:${PORT}/lessons/`;
let ok = 0, bad = 0; const T = (n, c, x) => { if (c) ok++; else { bad++; console.log('  FAIL ' + n + (x !== undefined ? ': ' + JSON.stringify(x) : '')); } };
(async () => {
  const b = await require(PW).chromium.launch();
  async function open(slug, hash, o = {}) {
    const c = o.c || await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), p = await c.newPage(), er = [], held = []; let hold = true;
    p.on('pageerror', e => er.push(String(e).slice(0, 160)));
    await p.route('**/player/tk/*.js*', r => { const u = r.request().url(); if (/\/(later|names|motion|hop)\.js/.test(u)) return r.continue(); if (o.lose && o.lose.test(u)) return r.abort(); if (!hold) return r.continue(); held.push(r); });
    await p.goto(B + slug + '/?layout=aplus&bar=simple' + (hash || ''), { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(700);
    return { c, p, er, held, let: async () => { hold = false; held.splice(0).forEach(r => r.continue()); await p.evaluate(() => AwsajToolsReady); await p.waitForTimeout(700); },
      st: () => p.evaluate(() => ({ early: !!AwsajTK.later, tabs: AwsajAplus.S.tabs.map(t => t.id).filter(x => /^tool:/.test(x)), active: AwsajAplus.S.active, rows: [...document.querySelectorAll('.gbest-top .gbb')].map(x => x.dataset.k), n: document.querySelectorAll('.wyp').length })) };
  }
  const tap = (p, k) => p.evaluate(k => document.querySelector(`.gbest-top .gbb[data-k="${k}"]`).click(), k);
  const jobs = {
    async names() { let r = 0; try { execFileSync('node', [path.join(__dirname, '../../../build_tool_names.js'), '--check']); } catch (e) { r = 1; } T('tk/names.js is up to date (node lessons/_kit/build_tool_names.js)', !r); },
    async early() {
      const L = await open('g4-factors', '#slide=8'); let s = await L.st();
      T('the lesson is ready before the tools', s.early && !s.n, s); T('the Best tools row is there', s.rows.includes('array') && s.rows.includes('factorpairs'), s.rows);
      await tap(L.p, 'array'); await tap(L.p, 'factorpairs'); 
      T('a message says the tool is on its way', await L.p.waitForFunction(() => /Getting the tool ready/.test(document.body.innerText), null, { timeout: 5000 }).then(() => true, () => false));
      await L.let(); s = await L.st(); T('the last tool tapped opens by itself, on top', s.tabs.join() === 'tool:p-factorpairs' && s.active === s.tabs[0] && s.n === 1, s);
      T('it knows its problem (its feedback button)', await L.p.evaluate(() => { const t = document.getElementById('p-factorpairs')._tool; return t && t.k === 'factorpairs' && !!t.q; }));
      // the tabs of last time, on slow internet too
      const M = await open('g4-factors', '#slide=8', { c: L.c }); s = await M.st(); T('back in the lesson: the Guide first', s.early && !s.tabs.length && s.active === 'guide', s);
      await M.p.evaluate(() => AwsajAplus.S && window.dispatchEvent(new Event('resize'))); await M.let(); s = await M.st(); T('then the tabs of last time', s.tabs.join() === 'tool:p-factorpairs', s);
      const N = await open('g4-factors', '#slide=8', { c: L.c }); await N.p.evaluate(() => AwsajPlayer.nav.go(12)); await N.p.waitForTimeout(500); await N.let(); s = await N.st();
      T('the class moved on first: they stay closed', !s.tabs.length, s); T('no errors', !L.er.concat(M.er, N.er).length, L.er.concat(M.er, N.er)); await L.c.close();
    },
    async rounding() {
      const L = await open('g3-round-to-the-nearest-10', '#slide=8'); let s = await L.st(); T('rounding problem: the row before the tools', s.early && s.rows[0] === 'numberline', s.rows);
      await L.let(); s = await L.st(); T('rounding problem: Rounding comes first when the tools are here', s.rows[0] === 'rounding', s.rows); T('rounding: no errors', !L.er.length, L.er); await L.c.close();
    },
    async link() { const L = await open('g4-factors', '#slide=8&slides&tool=array'); await L.p.waitForTimeout(500); await L.let(); await L.p.waitForTimeout(500); const s = await L.st(); T('a link to a tool opens it', s.tabs.join() === 'tool:p-array', s); await L.c.close(); },
    async menu() {
      const L = await open('k-describe-turns', '#slide=8'); await L.p.evaluate(() => AwsajAplus.showTools(true)); const n = await L.p.evaluate(() => document.querySelectorAll('#apTools [data-tool]').length);
      T('the Tools menu lists every tool early', n > 60, n); await L.let(); T('and keeps them', await L.p.evaluate(n => document.querySelectorAll('#apTools [data-tool]').length >= n, n)); T('menu: no errors', !L.er.length, L.er); await L.c.close();
    },
    async lost() {
      const L = await open('g4-factors', '#slide=8', { lose: /\/array\.js/ }); await tap(L.p, 'factorpairs'); await L.let(); const s = await L.st(); T('one tool file lost: the others open', s.tabs.join() === 'tool:p-factorpairs', s); await L.c.close();
      const M = await open('g4-factors', '#slide=8', { lose: /./ }); await tap(M.p, 'factorpairs'); await M.let(); T('all lost: the lesson still turns its slides', await M.p.evaluate(() => { AwsajPlayer.nav.go(9); return AwsajPlayer.nav.cur() === 9; })); await M.c.close();
    },
  };
  await Promise.all(Object.entries(jobs).map(([n, f]) => f().catch(e => T(n + ' ran', false, String(e).slice(0, 300)))));
  await b.close(); console.log(`tools_later_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
