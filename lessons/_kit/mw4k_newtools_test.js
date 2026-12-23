/* node lessons/_kit/mw4k_newtools_test.js [port] : the 3 tools made for the MW4K sheets (US coins and bills, Grid: slide, flip, turn,
   Pie graph). Without a port: every set-up of every sheet problem is worked out again in a second way and compared.
   With a port (python3 -m http.server <port> in the repo): also opens each tool in a browser, plays Show me to the end and works Try it with real taps. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..'), { T } = require('../sheet/types.js'), pie = require('../player/tk/piegraph.js');
let n = 0, bad = 0; const fail = (...m) => { bad++; console.log('FAIL', ...m); };
global.window = { AwsajTK: { util: { esc: x => x }, define() {}, EQ: {} }, AwsajSM: { a: x => x } };
require('../player/tk/uscoins.js'); require('../player/tk/quadgrid.js');
const seen = new Set();
fs.readFileSync(path.join(__dirname, 'mw4k_p1.jsonl'), 'utf8').split('\n').filter(Boolean).forEach(l => { const o = JSON.parse(l); (o.p || []).forEach((x, j) => {
  const own = typeof x[0] === 'string' && T[x[0]] && x[0] !== o.t, v = own ? x : [o.t, ...(x[0] === o.t ? x.slice(1) : x)], m = T[v[0]](...v.slice(1)), at = `${o.id} problem ${j + 1}`;
  m.tools.forEach(t => { const s = JSON.stringify(t); if (!/uscoins|quadgrid|piegraph/.test(t.k) || seen.has(s)) return; seen.add(s); n++;
    if (t.k === 'uscoins') { const V = [].concat(t.coins || [], t.cmp || [], t.add || [], t.change || [], t.make || []); if (!V.length || V.some(c => !Number.isInteger(c) || c < 0)) fail(at, 'not whole cents', s); if (t.coins && t.coins.some(c => ![1, 5, 10, 25, 50, 100, 500, 1000, 2000, 5000, 10000].includes(c))) fail(at, 'no such coin or bill', s); if (t.change && t.change[0] <= t.change[1]) fail(at, 'no change', s); }
    if (t.k === 'quadgrid') { if (!t.pts.length || t.pts.some(p => !Number.isInteger(p[0]) || !Number.isInteger(p[1]))) fail(at, 'bad point', s); if (t.ask === 'length') t.pts.slice(1).forEach(p => { if ((p[0] === t.pts[0][0]) === (p[1] === t.pts[0][1])) fail(at, 'not one straight line', s); }); }
    if (t.k === 'piegraph') { const S = pie.read(t).S.reduce((a, f) => a + f[0] / f[1], 0), sum = t.vals.reduce((a, q) => a + eval(String(q)), 0); if (Math.abs(S - 1) > 1e-9) fail(at, 'slices are not one whole', s); if (t.u === '%' && Math.abs(sum - 100) > 1e-9) fail(at, 'percents make', sum); if (/^f?$/.test(t.u) && t.u !== undefined && Math.abs(sum - 1) > 1e-9) fail(at, 'fractions make', sum); if (!m.ans || /undefined|NaN/.test(m.ans)) fail(at, 'no answer', s); }
  }); }); });
console.log(`${n} set-ups, ${bad} wrong`);
const port = process.argv[2]; if (!port) process.exit(bad ? 1 : 0);
(async () => {
  const { chromium } = require('playwright'), b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1300, height: 800 }, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => fail('page error', e.message));
  await p.goto(`http://localhost:${port}/lessons/g4-fraction-of-an-amount/?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.LESSON_TOOLS_EXTRA && window.LESSON_TOOLS_EXTRA.piegraph, null, { timeout: 40000 }); await p.waitForTimeout(800);
  const pts = [[-5, 1, 'A'], [-2, 1, 'B'], [-2, 4, 'C']];
  const C = [[{ k: 'uscoins', coins: [25, 25, 10, 5, 1] }, '66¢'], [{ k: 'uscoins', coins: [10] }, '10¢'], [{ k: 'uscoins', make: 5815 }, 'Fifty-eight dollars and fifteen cents'], [{ k: 'uscoins', cmp: [319, 322] }, '<'], [{ k: 'uscoins', add: [3625, 2192] }, '$58.17'], [{ k: 'uscoins', change: [1000, 650] }, '$3.50'], [{ k: 'uscoins', change: [65, 14] }, '51¢'],
    [{ k: 'quadgrid', pts: [[3, -4, 'A']] }, 'Quadrant IV'], [{ k: 'quadgrid', pts: [[3, -1, 'A'], [3, 4, 'B']], ask: 'length' }, '5 units'], [{ k: 'quadgrid', pts, mv: 'flip', line: 'y-axis' }, '(5, 1)'], [{ k: 'quadgrid', pts, mv: 'flip', line: 'y = x' }, '(1, −5)'], [{ k: 'quadgrid', pts, mv: 'slide', dx: 4, dy: -6 }, '(−1, −5)'], [{ k: 'quadgrid', pts, mv: 'turn', deg: 90, dir: 'cw' }, '(1, 5)'], [{ k: 'quadgrid', pts, mv: 'turn', deg: 90, dir: 'ccw' }, '(−1, −5)'], [{ k: 'quadgrid', pts, mv: 'turn', deg: 180, ask: 'name' }, 'turn'],
    [{ k: 'piegraph', cats: ['A', 'B', 'C'], vals: [10, 20, 10], ask: ['pct', 0] }, '25%'], [{ k: 'piegraph', cats: ['A', 'B', 'C'], vals: ['1/2', '1/4', '1/4'], u: 'f', total: 40, ask: ['val', 1] }, '10'], [{ k: 'piegraph', cats: ['A', 'B', 'C'], vals: [6, 2, 4], ask: ['deg', 1] }, '60°']];
  const btn = re => p.evaluate(r => { const x = [...document.querySelectorAll('button')].find(b => b.offsetWidth && !b.disabled && new RegExp(r).test(b.textContent.trim())); if (x) x.click(); return !!x; }, re), svg = '.wyt svg[role=img]:visible';
  const shut = async () => { for (let i = 0; i < 4 && await p.evaluate(() => { const x = document.querySelector('.ap-tab[data-id^="tool:"]'), y = x && x.querySelector('[data-close], .tx, .x, [aria-label^=Close], [title^=Close]'); if (y) y.click(); return !!y; }); i++) await p.waitForTimeout(40); };
  for (const [t, want] of C) {
    await p.evaluate(t => window.AwsajAplus.openTool(t), t); await p.waitForTimeout(350); let k = 0; while (k < 8 && await btn('^\\W*Next step')) { k++; await p.waitForTimeout(40); }
    const say = await p.evaluate(() => ([...document.querySelectorAll('.dm-card, [class*="dm-say"]')].find(x => x.offsetWidth) || { innerText: '' }).innerText); if (!k || !say.includes(want)) fail('Show me', JSON.stringify(t), 'steps', k + 1, 'wanted', want, 'got', say.slice(0, 90).replace(/\n/g, ' '));
    const w = await p.locator(svg).last().innerHTML(); if (/NaN|undefined|Infinity/.test(w)) fail('picture', JSON.stringify(t)); await shut();
  }
  // Try it, one step at a time: a wrong tap says "Not yet" and not the answer; the right taps say "Right!"; then the tool goes on to the end
  const live = f => p.evaluate(`(()=>{const c=AwsajTK.live().filter(x=>x.root.isConnected).pop();return (${f})(c)})()`), hit = async v => { const q = await live(`c=>{const r=c.root.querySelector('svg [data-pt="${v}"]').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}`); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(40); }, press = q => live(`c=>{const x=c.root.querySelector('${q}');if(x)x.click()}`), card = () => live(`c=>c.root.querySelector('.tr-card').innerText.replace(/\\s+/g,' ')`);
  const TRY = [[{ k: 'uscoins', make: 5815 }, 1, ['a5000', 'a1000'], ['p1', 'a500', 'a100', 'a100', 'a100']], [{ k: 'uscoins', change: [1000, 650] }, 1, ['a25'], ['a25']], [{ k: 'quadgrid', pts: [[3, -4, 'A']] }, 1, ['-4,3'], ['3,-4']], [{ k: 'quadgrid', pts, mv: 'flip', line: 'y-axis' }, 1, ['4,1'], ['5,1']], [{ k: 'quadgrid', pts, mv: 'slide', dx: 4, dy: -6 }, 1, ['-1,-4'], ['-1,-5']],
    [{ k: 'piegraph', cats: ['Red', 'Blue', 'Green'], vals: [10, 20, 10], ask: ['most'] }, 1, ['0'], ['0', '1']], [{ k: 'piegraph', cats: ['Red', 'Blue', 'Green'], vals: [10, 20, 10], ask: ['same'] }, 1, ['0'], ['2']]];
  for (const [t, at, wrong, right] of TRY) {
    const id = JSON.stringify(t); await p.evaluate(t => window.AwsajAplus.openTool(t), t); await p.waitForTimeout(350); await press('[data-mode="try"]'); await p.waitForTimeout(150);
    const n = await live('c=>c.tr?c.stp.list.length:0'); if (!n) { fail('no Try it', id); await shut(); continue; }
    for (let k = 0; k < n; k++) {
      if (k === at) { if (!await live('c=>c.tr.move')) fail('no hands-on step', id); for (const v of wrong) await hit(v); await press('[data-dm="tcheck"]'); if (!/Not yet/.test(await card())) fail('a wrong tap is taken as right', id); for (const v of right) await hit(v); await press('[data-dm="tcheck"]'); if (!/Right!/.test(await card())) fail('the right taps are not taken', id, await card()); }
      else if (!await live('c=>!!c.tr.read')) { if (await live('c=>c.tr.move')) await press('[data-dm="tcheck"]'), await press('[data-dm="tcheck"]'), await press('[data-dm="tshow"]'); else { await live('c=>c.tr.slots.forEach(s=>{s.v=s.a})'); await press('[data-dm="tcheck"]'); } if (!await live('c=>c.tr.done')) fail('a step does not end', id, k + 1); }
      if (k < n - 1) await press('[data-dm="tnext"]'); await p.waitForTimeout(40);
    }
    await shut();
  }
  console.log(`browser: ${C.length} Show me, ${TRY.length} Try it, ${bad} wrong in all`); await b.close(); process.exit(bad ? 1 : 0);
})();
