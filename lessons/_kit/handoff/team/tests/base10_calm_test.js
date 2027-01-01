// Base-ten blocks: the new set-up (Tim, 21 Dec; mockup tools-audit-18dec/45-base-ten-family) in flat blocks
// (Tim, 26 Dec, base-ten-look/4-rod-styles, style 1; the strong colours and green hundreds are from 21 Dec, sheet 46):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/base10_calm_test.js PORT
//  1. The flat look: cubes, rods and flats are one front face with no top or side, their grid inside it; only the big cube
//     keeps its lighter top and darker side face (.b10-shade t / s), its grid over all three faces; no gradients or filters
//     in the picture, no glow on a column of 10 or more.
//  2. The blocks of a column never overlap (their boxes), whatever the number (3,851, 19 tens, 2.381, a + and a − mat).
//  3. True scale (front faces): a rod is 10 cubes long and 1 cube wide, a flat 10 x 10 cubes, a big cube's front face one flat; in decimal
//     mode (a flat is 1 whole) the hundredth cube is one square of the flat; a rod has 9 grid lines, a flat 18.
//  4. Colours follow the block (the old strong colours): ones red, tens yellow, hundreds green (the counters' green),
//     thousands blue, the same in decimal mode.
//  5. Counters | Blocks: base-ten blocks open the Place value chart with the same number (and decimal places) and back,
//     also with "open tools blank" on; no Blocks button for a number base ten cannot show (12,345; 2.375).
//  6. The Hundred flat problem (G2 Estimate on a number line to 1,000, I Do 1): its ★ chip opens base-ten blocks with the
//     halfway plan (4 flats, 5 rods in half the next flat, 400 + 50 = 450; then 850); Try it hides the answers.
//  7. The board's Hundred flat piece: strong green with a dark grid and a dark outline.
//  8. The sum on 3 rows (Tim, 26 Dec, base-ten-look, layout A), Show me of a real + and a real − problem: both numbers' rows and
//     the answer row on every step; the place a step works on wider than the others; at the end the right blocks in every
//     place of every row, no two overlapping, the answer row's digits the answer.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
const BASE = `http://127.0.0.1:${PORT}/`;
const LESSON = 'lessons/g3-6-times-table-and-division-facts/index.html';
const FLAT_LESSON = 'lessons/g2-estimate-on-a-number-line-to-1000/index.html';
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function open(b, url, o = {}) {
  const ctx = await b.newContext({ viewport: { width: o.W || 1366, height: o.H || 768 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(o => {
    try { if (!sessionStorage.getItem('bcInit')) { localStorage.clear(); sessionStorage.setItem('bcInit', '1'); if (o.blank) localStorage.setItem('awsajTK:loadProblem2', 'false'); }
      localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { }
  }, o);
  const p = await ctx.newPage(); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(BASE + url + '?layout=aplus&bar=simple');
  await p.waitForFunction(() => window.AwsajTK && window.AwsajPlayer && window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 30000 });
  await sleep(400);
  return { ctx, p };
}
// open a kit tool with exactly this set-up (the sister-tool path: not the problem's own set-up), in Try it
async function tool(p, cfg) {
  await p.evaluate(c => window.AwsajTK.open(c.k, Object.assign({}, c, { _as: 1 })), cfg);
  await p.waitForFunction(k => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected), cfg.k, { timeout: 8000 });
  await sleep(500);
  await p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected); const t = c && c.mode === 'show' && c.v.mrow.querySelector('[data-mode="try"]'); if (t) t.click(); }, cfg.k);
  await sleep(150);
}
const C = `(k => window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected))`;

// the blocks on the mat: kind, its box (the block's own shapes), the front face of a big cube, grid lines, the fill colour
const BLOCKS = C => {
  const c = eval(C)('base10'); if (!c) return null;
  const un = (els) => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; els.forEach(e => { const b = e.getBBox(); x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y); x1 = Math.max(x1, b.x + b.width); y1 = Math.max(y1, b.y + b.height); }); return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 }; };
  return [...c.v.box.querySelectorAll('g.b10-p[data-p]')].map(g => {
    const k = +(g.getAttribute('class').match(/\bk(\d)\b/) || [0, -1])[1], bs = [...g.querySelectorAll('.b10-b')], front = g.querySelector('rect.b10-b'), gl = g.querySelector('.b10-gl');
    const fb = front.getBBox();
    return { k, box: un(bs), front: { w: fb.width, h: fb.height }, lines: gl ? (gl.getAttribute('d').match(/M/g) || []).length : 0, fill: getComputedStyle(front).fill,
      sh: [g.querySelectorAll('.b10-shade.t').length, g.querySelectorAll('.b10-shade.s').length], glTop: gl ? /l[\d.]+ -[\d.]+/.test(gl.getAttribute('d')) : false,
      faces: bs.length, glIn: !gl || (b => b.x >= fb.x - 0.1 && b.y >= fb.y - 0.1 && b.x + b.width <= fb.x + fb.width + 0.1 && b.y + b.height <= fb.y + fb.height + 0.1)(gl.getBBox()) };
  });
};

async function gloss(b) {
  console.log('1-4. The flat look, no overlap, true scale, the strong colours');
  const { ctx, p } = await open(b, LESSON);
  const cases = [
    { k: 'base10', a: 3851, op: 'show', cols: ['Th', 'H', 'T', 'O'] }, { k: 'base10', a: 1111, op: 'show' }, { k: 'base10', a: '3.45', op: 'show', whole: 'flat' },
    { k: 'base10', a: '1.11', op: 'show', whole: 'flat' }, { k: 'base10', a: '2.381', op: 'show', whole: 'cube' }, { k: 'base10', a: 356, b: 247, op: '+' },
    { k: 'base10', a: 4215, b: 1342, op: '-', cols: ['Th', 'H', 'T', 'O'] }, { k: 'base10', a: 9999, op: 'show' }, { k: 'base10', a: 47, b: 74, op: 'show' }];
  for (const cfg of cases) {
    await tool(p, cfg);
    const r = await p.evaluate(([C, B]) => {
      const c = eval(C)('base10'), svg = c.v.box.querySelector('svg'), L = eval(B)(C);
      let ov = 0; for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i].box, q = L[j].box; if (a.x < q.x + q.w - 0.5 && q.x < a.x + a.w - 0.5 && a.y < q.y + q.h - 0.5 && q.y < a.y + a.h - 0.5) ov++; }
      const by = k => L.find(x => x.k === k);
      return { n: L.length, ov, flat: L.every(x => x.k === 3 ? x.faces === 3 && x.sh[0] === 1 && x.sh[1] === 1 : x.faces === 1 && !x.sh[0] && !x.sh[1]), glIn: L.every(x => x.k === 3 || x.glIn), fx: svg.querySelectorAll('linearGradient, radialGradient, filter, pattern').length,
        k0: by(0), k1: by(1), k2: by(2), k3: by(3), value: c.def.summary(c).value };
    }, [C, `(${BLOCKS})`]);
    const tag = `${cfg.a}${cfg.b != null ? ' ' + cfg.op + ' ' + cfg.b : ''}${cfg.whole ? ' (' + cfg.whole + ')' : ''}`;
    ok(r.n > 0, `${tag}: blocks drawn (${r.n})`);
    ok(r.flat && !r.fx, `${tag}: only big cubes have a shaded top and side, the other blocks are flat, no gradients / filters (${r.flat}, ${r.fx})`);
    if (r.k3) ok(r.k3.glTop, `${tag}: a big cube's grid runs over its top and side faces`);
    ok(r.glIn, `${tag}: the grid of flats and rods stays inside the front face`);
    ok(!r.ov, `${tag}: no two blocks overlap (${r.ov} pairs)`);
    const u = r.k0 ? r.k0.front.w : r.k1 ? r.k1.front.w : null, near = (x, y) => Math.abs(x - y) < 0.6;
    if (r.k0) ok(near(r.k0.front.w, r.k0.front.h), `${tag}: a small cube is square (${r.k0.front.w} x ${r.k0.front.h})`);
    if (r.k1 && u) ok(near(r.k1.front.w, u) && near(r.k1.front.h, 10 * u) && r.k1.lines === 9, `${tag}: a rod is 1 x 10 cubes with 9 lines (${r.k1.front.w} x ${r.k1.front.h}, cube ${u}, ${r.k1.lines} lines)`);
    if (r.k2 && u) ok(near(r.k2.front.w, 10 * u) && near(r.k2.front.h, 10 * u) && r.k2.lines === 18, `${tag}: a flat is 10 x 10 cubes (${r.k2.front.w} x ${r.k2.front.h}, cube ${u}, ${r.k2.lines} lines)`);
    if (r.k3 && r.k2) ok(near(r.k3.front.w, r.k2.front.w) && near(r.k3.front.h, r.k2.front.h), `${tag}: a big cube's front face is one flat (${r.k3.front.w} vs ${r.k2.front.w})`);
    if (r.k3 && u) ok(near(r.k3.front.w, 10 * u), `${tag}: a big cube's front face is 10 cubes wide`);
    // hundreds green, tens yellow, ones red; in decimals the color follows the PLACE (tenths pink, hundredths purple, thousandths teal; audit #35)
    const col = { '-3': 'rgb(46, 159, 176)', '-2': 'rgb(125, 91, 166)', '-1': 'rgb(232, 111, 166)', 0: 'rgb(232, 53, 46)', 1: 'rgb(255, 210, 31)', 2: 'rgb(63, 155, 58)', 3: 'rgb(61, 139, 224)' };
    const off = cfg.whole ? { rod: 1, flat: 2, cube: 3 }[cfg.whole] : 0;
    [0, 1, 2, 3].forEach(k => { const x = r['k' + k]; if (x) ok(x.fill === col[k - off], `${tag}: block ${k} is ${col[k - off]} (${x.fill})`); });
  }
  // a column of 10 or more: a plain thicker outline, no glow
  await tool(p, { k: 'base10', a: 9, op: 'show', cols: ['T', 'O'] });
  const t = await p.evaluate(async C => { const c = eval(C)('base10'); const plus = c.root.querySelector('.wy-top [data-cc="cnt"][data-cd="1"]'); if (plus) plus.click(); await new Promise(r => setTimeout(r, 200));
    const ten = c.v.box.querySelector('.b10-cell.ten'); return { ten: !!ten, filter: ten ? getComputedStyle(ten).filter : null, n: c.def.summary(c).rows[0][0] }; }, C);
  ok(t.ten && t.filter === 'none', `10 ones: the column is marked with no glow (${JSON.stringify(t)})`);
  ok(!p.errs.length, `1-4: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
  await ctx.close();
}

async function swap(b) {
  console.log('5. Counters | Blocks keep the number');
  for (const blank of [false, true]) {
    const { ctx, p } = await open(b, LESSON, { blank });
    const trip = async (cfg, wantPv, wantCols, wantB10) => {
      await tool(p, cfg);
      const a = await p.evaluate(C => { const c = eval(C)('base10'), bt = c.root.querySelector('.wy-swap'); const r = bt ? bt.getBoundingClientRect() : null; return { has: !!bt, txt: bt ? bt.textContent.trim() : '', vis: !!r && r.width > 0 && r.height >= 44 }; }, C);
      ok(a.has && a.txt === 'Counters' && a.vis, `${cfg.a}${blank ? ' (blank)' : ''}: base-ten blocks have one Counters button (${JSON.stringify(a)})`);
      await p.evaluate(C => eval(C)('base10').root.querySelector('.wy-swap').click(), C);
      await p.waitForFunction(() => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs.pvchart && x.root.isConnected), null, { timeout: 6000 }).catch(() => { });
      await sleep(400);
      const pv = await p.evaluate(C => { const c = eval(C)('pvchart'), b = eval(C)('base10'); if (!c) return null; const bt = c.root.querySelector('.wy-swap');
        return { v: c.def.valueTxt(c.s), cols: c.s.cols, b10: !!b, btn: bt ? bt.textContent.trim() : '', vis: !!bt && bt.getBoundingClientRect().height >= 44 }; }, C);
      ok(pv && pv.v === wantPv && JSON.stringify(pv.cols) === JSON.stringify(wantCols), `${cfg.a}${blank ? ' (blank)' : ''}: Counters opens the Place value chart with ${wantPv} (${JSON.stringify(pv)})`);
      ok(pv && !pv.b10 && pv.btn === 'Blocks' && pv.vis, `${cfg.a}${blank ? ' (blank)' : ''}: in base ten's place, with a Blocks button`);
      if (!pv || !pv.btn) return;
      await p.evaluate(C => eval(C)('pvchart').root.querySelector('.wy-swap').click(), C);
      await p.waitForFunction(() => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs.base10 && x.root.isConnected), null, { timeout: 6000 }).catch(() => { });
      await sleep(400);
      const bb = await p.evaluate(C => { const c = eval(C)('base10'); if (!c) return null; const m = c.def.summary(c); return { v: m.value[0], off: m.off, pv: !!eval(C)('pvchart') }; }, C);
      ok(bb && bb.v === wantB10.v && bb.off === wantB10.off && !bb.pv, `${cfg.a}${blank ? ' (blank)' : ''}: Blocks goes back to base-ten blocks with the same number (${JSON.stringify(bb)})`);
    };
    await trip({ k: 'base10', a: 3851, op: 'show', cols: ['Th', 'H', 'T', 'O'] }, '3,851', [3, 2, 1, 0], { v: '3,851', off: 0 });
    await trip({ k: 'base10', a: '3.45', op: 'show', whole: 'flat' }, '3.45', [0, -1, -2], { v: '3.45', off: 2 });
    await trip({ k: 'base10', a: 46, op: 'show', cols: ['T', 'O'] }, '46', [1, 0], { v: '46', off: 0 });
    if (!blank) {
      for (const [d, want] of [[12345, false], ['2.375', false], [905, true], ['0.6', true]]) {
        await tool(p, { k: 'pvchart', digits: d });
        const h = await p.evaluate(C => !!eval(C)('pvchart').root.querySelector('.wy-swap'), C);
        ok(h === want, `Place value chart ${d}: ${want ? 'a' : 'no'} Blocks button (${h})`);
      }
    }
    ok(!p.errs.length, `5${blank ? ' (blank)' : ''}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    await ctx.close();
  }
}

async function flat(b) {
  console.log('6-7. The Hundred flat problem: the halfway plan; the board piece');
  for (const [W, H] of [[1920, 1080], [1366, 768]]) {
    const { ctx, p } = await open(b, FLAT_LESSON, { W, H });
    await p.evaluate(() => { try { window.AwsajPlayer.guide(true); } catch (e) { } });
    // the slide whose ★ row has the halfway set-up (I Do 1)
    const n = await p.evaluate(() => document.querySelectorAll('#stage section').length);
    let found = -1;
    for (let i = 0; i < n && found < 0; i++) {
      await p.evaluate(i => window.AwsajPlayer.show(i), i); await sleep(300);
      const has = await p.evaluate(() => { const r = document.querySelector('.gbest-top[data-best]'); if (!r) return false; try { return JSON.parse(r.dataset.best).some(c => c.k === 'base10' && c.ask === 'halfway') && !JSON.parse(r.dataset.best).some(c => c.k === 'flat'); } catch (e) { return false; } });
      if (has) found = i;
    }
    ok(found >= 0, `${W}: the I Do 1 ★ row has base-ten blocks (halfway) in place of the Hundred flat chip`);
    if (found < 0) { await ctx.close(); continue; }
    await p.evaluate(() => document.querySelector('.gbest-top[data-best] .gbb[data-k="base10"]').click());
    await p.waitForFunction(() => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs.base10 && x.root.isConnected), null, { timeout: 8000 });
    await sleep(800);
    const st = async () => p.evaluate(C => { const c = eval(C)('base10'), svg = c.v.box.querySelector('svg'), t = c.v.dm.querySelector('.dm-t');
      const e = document.createElement('div'); e.innerHTML = c.dplan && c.dplan.eq ? c.dplan.eq(c.stp && c.stp.i >= c.stp.list.length) : '';
      const hf = svg.querySelector('.b10-hf'), hb = hf ? hf.getBBox() : null, rods = [...svg.querySelectorAll('g.b10-p.k1 rect.b10-b')].map(g => g.getBBox()), flats = svg.querySelectorAll('g.b10-p.k2').length;
      const box = c.root.getBoundingClientRect(), sb = svg.getBoundingClientRect();
      return { mode: c.mode, plan: !!c.dplan, n: c.dplan ? c.dplan.steps.length : 0, i: c.stp ? c.stp.i : 0, say: t ? t.textContent.replace(/\s+/g, ' ').trim() : '', aria: svg.getAttribute('aria-label'),
        ans: [...svg.querySelectorAll('.b10-anst')].map(x => x.textContent), eq: [...e.querySelectorAll('.eq-a')].map(x => x.textContent), flats,
        rodsIn: hb ? rods.filter(r => r.x >= hb.x - 0.5 && r.x + r.width <= hb.x + hb.width / 2 + 0.5).length : -1, rods: rods.length, inside: sb.right <= box.right + 1 && sb.bottom <= box.bottom + 1 }; }, C);
    const next = async () => { await p.evaluate(C => { const b = eval(C)('base10').v.dm.querySelector('.dm-next[data-dm="next"]'); if (b) b.click(); }, C); await sleep(200); };
    let s = await st();
    ok(s.plan && s.mode === 'show' && s.n === 4, `${W}: the chip opens base-ten blocks in Show me with the halfway plan (4 steps: ${JSON.stringify(s).slice(0, 160)})`);
    ok(s.flats === 4 && s.rods === 0 && /400/.test(s.aria) && /between 400 and 500/.test(s.say), `${W}: step 1: 4 flats, the next flat faint, between 400 and 500 (${s.flats} flats, ${s.say})`);
    await next(); s = await st();
    ok(s.rods === 5 && s.rodsIn === 5 && /half/.test(s.say), `${W}: step 2: 5 rods fill the left half of the next flat (${s.rodsIn} of ${s.rods})`);
    await next(); s = await st();
    ok(s.ans.join() === '450' && /make 450/.test(s.aria) && /400 \+ 50 = 450/.test(s.say), `${W}: step 3: 400 + 50 = 450, the answer box 450 (${s.ans} | ${s.say})`);
    ok(s.inside, `${W}: the halfway picture fits the tool`);
    await next(); s = await st();
    ok(s.i === 4 && s.flats === 8 && s.ans.join() === '850' && /800 \+ 50 = 850/.test(s.say) && s.eq.join() === '450,850', `${W}: step 4: 850 the same way; the equation shows 450 and 850 (${s.ans} | ${s.eq} | ${s.say})`);
    // Try it: the same steps with things to do (the answers stay hidden)
    await p.evaluate(C => eval(C)('base10').v.mrow.querySelector('[data-mode="try"]').click(), C); await sleep(300);
    const tr = await p.evaluate(C => { const c = eval(C)('base10'); return { shows: c.def.shows(c), seen: c.root.textContent + [...c.root.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).join(' '), btn: !!c.root.querySelector('.wy-swap') }; }, C);
    ok(!/450|850/.test(tr.seen) && !tr.shows.some(x => /450|850/.test(x)), `${W}: Try it opens with the answers hidden (${tr.shows.join(' | ')})`);
    ok(!p.errs.length, `${W}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    // the board's Hundred flat piece (Manipulatives): strong green, dark grid
    if (W === 1366) {
      await p.evaluate(() => { const b = document.querySelector('#p-base10 .wy-close, #p-base10 [data-close]'); void b; });
      const pc = await p.evaluate(async () => { const T = window.LESSON_TOOLS_EXTRA || {}; window.AwsajAplus.openTool('flat'); await new Promise(r => setTimeout(r, 500));
        const el = document.querySelector('.piece.flat'); if (!el) return null; const cs = getComputedStyle(el); return { bg: cs.backgroundColor, bd: cs.borderTopColor, bw: cs.borderTopWidth, img: cs.backgroundImage, sh: cs.boxShadow, w: el.offsetWidth }; });
      ok(pc && pc.bg === 'rgb(63, 155, 58)' && pc.bd === 'rgb(23, 70, 26)' && pc.sh === 'none' && /rgb\(23, 70, 26\)/.test(pc.img), `the board's Hundred flat piece: strong green, dark green outline and grid (${JSON.stringify(pc)})`);
    }
    await ctx.close();
  }
}

// the 3-row picture: its row boxes (r 0-2 from the top, places left to right) with the blocks in each, by their middle
const ROWS = () => {
  const svg = window.__c.v.box.querySelector('svg'), bx = e => { const b = e.getBBox(); return { x: b.x, y: b.y, w: b.width, h: b.height }; };
  const sc = [...svg.querySelectorAll('.b10-sum .b10-sc')].map(e => Object.assign(bx(e), { ans: e.classList.contains('ans'), z: e.classList.contains('z') }));
  const ys = [...new Set(sc.map(c => Math.round(c.y)))].sort((a, b) => a - b), xs = [...new Set(sc.map(c => Math.round(c.x)))].sort((a, b) => a - b);
  const n = ys.map(() => xs.map(() => 0)), kinds = xs.map(() => new Set()), L = [...svg.querySelectorAll('.b10-p')].map(g => ({ k: +g.getAttribute('class').match(/k(\d)/)[1], b: bx(g.querySelector('.b10-o')) }));
  let lost = 0, ov = 0;
  L.forEach(({ k, b }) => { const c = sc.find(c => b.x >= c.x - 0.5 && b.x + b.w <= c.x + c.w + 0.5 && b.y >= c.y - 0.5 && b.y + b.h <= c.y + c.h + 0.5); if (!c) return lost++; const i = xs.indexOf(Math.round(c.x)); n[ys.indexOf(Math.round(c.y))][i]++; kinds[i].add(k); });
  L.forEach((p, i) => L.slice(i + 1).forEach(q => { const a = p.b, b = q.b; if (a.x < b.x + b.w - 0.3 && b.x < a.x + a.w - 0.3 && a.y < b.y + b.h - 0.3 && b.y < a.y + a.h - 0.3) ov++; }));
  const top = sc.filter(c => Math.round(c.y) === ys[0]);
  return { rows: ys.length, ans: ys.map(y => sc.filter(c => Math.round(c.y) === y).every(c => c.ans)), n, kinds: kinds.map(s => [...s].join()), lost, ov, on: top.filter(c => c.z).map(c => c.w), off: top.filter(c => !c.z).map(c => c.w),
    dig: [...svg.querySelectorAll('.b10-anst')].map(e => e.textContent), aria: svg.getAttribute('aria-label'), steps: window.__c.dplan.steps.length };
};
async function rows(b) {
  console.log('8. The sum on 3 rows');
  for (const [lesson, slide, pick, cfg, want, ans] of [
    ['g3-partition-a-mixed-number', 1, 2, { a: 456, b: 238, op: '+' }, [[4, 5, 6], [2, 3, 8], [6, 9, 4]], '694'],
    ['g4-decimals-up-to-2-decimal-places', 1, 3, { a: 406, b: 258, op: '-' }, [[3, 9, 16], [2, 5, 8], [1, 4, 8]], '148']]) {
    const { ctx, p } = await open(b, `lessons/${lesson}/index.html`), tag = `${cfg.a} ${cfg.op} ${cfg.b}`;
    await p.evaluate(() => { try { window.AwsajPlayer.guide(true); } catch (e) { } });
    await p.evaluate(([s, q]) => window.AwsajPlayer.nav.go(s, q), [slide, pick]); await sleep(500);
    const hit = await p.evaluate(cfg => { const row = document.querySelector('.gbest-top[data-best]'); if (!row) return false; const i = window.AwsajPlayer.bestParse(row).list.findIndex(c => c.k === 'base10' && +c.a === cfg.a && +c.b === cfg.b && c.op === cfg.op), bt = [...row.querySelectorAll('.gbb:not(.gbecho)')][i]; if (!bt) return false; bt.click(); return true; }, cfg);
    ok(hit, `${tag}: its star chip is there`); if (!hit) { await ctx.close(); continue; }
    await p.waitForFunction(() => (window.__c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs.base10 && x.root.isConnected)), null, { timeout: 8000 }); await sleep(600);
    // a step's move is over (it ends by itself)
    const rest = async () => { await sleep(150); await p.waitForFunction(() => !window.__c._tw, null, { timeout: 5000 }); return p.evaluate(ROWS); };
    let s = await rest(), mid = 0; const N = s.steps;
    for (let i = 1; i <= N; i++) {
      if (i > 1) { await p.evaluate(() => window.__c.root.querySelector('[data-dm="next"]').click()); s = await rest(); }
      ok(s.rows === 3 && s.ans.join() === 'false,false,true', `${tag} step ${i}: 2 number rows and the answer row at the bottom (${s.rows}, ${s.ans})`);
      ok(!s.lost && !s.ov, `${tag} step ${i}: every block is inside its place, none overlap (${s.lost}, ${s.ov})`);
      if (s.on.length && s.off.length) { mid++; ok(Math.min(...s.on) > 1.3 * Math.max(...s.off), `${tag} step ${i}: the working place is wider than the others (${s.on.map(Math.round)} / ${s.off.map(Math.round)})`); }
      if (i < N) ok(!s.aria.includes(ans), `${tag} step ${i}: the answer waits (${s.aria})`);
    }
    ok(mid >= 3, `${tag}: a step for each place works in a wide place (${mid})`);
    ok(JSON.stringify(s.n) === JSON.stringify(want), `${tag}: at the end the blocks of each row are ${JSON.stringify(want)} (${JSON.stringify(s.n)})`);
    ok(s.kinds.join('|') === '2|1|0', `${tag}: flats, rods and cubes in their own places (${s.kinds.join('|')})`);
    ok(!s.on.length && s.dig.includes(ans) && s.aria.includes(`= ${ans}`), `${tag}: the last step shows it all, the answer ${ans} (${s.dig})`);
    ok(!p.errs.length, `${tag}: no console errors (${p.errs.join(' | ').slice(0, 200)})`);
    await ctx.close();
  }
}

(async () => {
  const t0 = Date.now(), b = await chromium.launch();
  for (const f of [gloss, swap, flat, rows]) { try { await f(b); } catch (e) { ok(false, `${f.name} crashed: ${String(e).slice(0, 300)}`); } }
  await b.close();
  console.log(`\n${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fails ? 1 : 0);
})();
