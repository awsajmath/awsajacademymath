// Base-ten blocks, Move blocks (Ana, 28 Dec; lessons/player/tk/base10_move.js):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/base10_move_test.js PORT
// The number on the mat never changes when blocks join, are exchanged or break; adding and taking away change it by that block.
// Mouse and finger; Undo, Start again, Line up; a problem with Show me (into the mode and back); decimals; the larger window.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
const URL0 = `http://127.0.0.1:${PORT}/lessons/g2-add-two-numbers-across-a-10/index.html?layout=aplus&bar=simple`;
let passes = 0, fails = 0; const ok = (c, m, x) => { if (c) passes++; else { fails++; console.log('  FAIL', m, x === undefined ? '' : JSON.stringify(x)); } };
const C = `window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs.base10 && x.root.isConnected)`;
const sum = p => p.evaluate(`(() => { const c = ${C}, s = c.def.blocksMode.on(c) && c.def.summary(c); return s ? { v: s.value[0], L: s.pieces.map(x => x.e + 'x' + x.n).sort().join(' '), P: s.pieces, h: c.hist.length } : null; })()`);
const box = (p, sel, i = 0) => p.evaluate(([s, i]) => { const L = [...document.querySelectorAll(s)], e = i < 0 ? L[L.length + i] : L[i]; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.width, r.height, r.x, r.y]; }, [sel, i]);
const ID = i => `.b10-mv [data-p="${i}"]`, wait = (p, ms = 120) => p.waitForTimeout(ms);
async function open(b, o = {}) {
  const x = await b.newContext({ viewport: { width: o.W || 1366, height: o.H || 768 }, hasTouch: !!o.touch });
  await x.addInitScript(() => { window.AWSAJ_ASK_OFF = true; try { localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } });
  const p = await x.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await p.goto(URL0); await p.waitForFunction(() => window.AwsajTK && window.AwsajAplus && window.AwsajAplus.ready && AwsajTK.defs.base10 && AwsajTK.defs.base10.blocksMode, null, { timeout: 30000 }); await wait(p, 400);
  if (o.key) { await p.evaluate(k => { const t = AwsajNav.toc, it = (typeof t === 'function' ? t() : t).flatMap(z => z.items).find(i => i.key === k); AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); }, o.key); await wait(p, 600); }
  await p.evaluate(c => AwsajTK.open('base10', c), Object.assign({ _as: 1 }, o.cfg)); await p.waitForFunction(`!!(${C})`); await wait(p, 700);
  if (!o.stay) { await p.click('[data-mv]'); await wait(p, 500); }
  return p;
}
async function drag(p, a, b, o = {}) {
  if (o.cdp) { const t = (type, q) => o.cdp.send('Input.dispatchTouchEvent', { type, touchPoints: q ? [{ x: q[0], y: q[1] }] : [] }); await t('touchStart', a); for (let i = 1; i <= 8; i++) await t('touchMove', [a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8]); await t('touchEnd'); } else { await p.mouse.move(a[0], a[1]); await p.mouse.down(); await p.mouse.move(a[0] + 12, a[1] + 12); await p.mouse.move(b[0], b[1], { steps: 6 }); await p.mouse.up(); }
  await wait(p, o.ms || 150);
}
async function ring(p, r) { const [x, y, X, Y] = r; await p.mouse.move(x, y); await p.mouse.down(); for (const q of [[X, y], [X, Y], [x, Y], [x, y + 4]]) await p.mouse.move(q[0], q[1], { steps: 5 }); await p.mouse.up(); await wait(p, 750); }
const mat = async p => { const m = await box(p, '.b10-mat'); return [m[4] + 4, m[5] + 4, m[4] + m[2] - 4, m[5] + m[3] - 4]; };

const T = {
  async add(b) {
    const p = await open(b, { cfg: { a: 27, b: 15, op: '+' } }); let s = await sum(p); ok(s && s.v === '42' && s.P.length === 15, '27 + 15: both numbers on the mat', s);
    const ones = s.P.filter(x => x.e === 0).map(x => x.i), free = await mat(p);
    // move one block to an empty spot: nothing joins, it is where it was let go
    await drag(p, await box(p, ID(ones[0])), [free[2] - 40, free[3] - 40]); s = await sum(p); const at = await box(p, ID(ones[0])); ok(s.P.length === 15 && Math.abs(at[0] - free[2] + 40) < 14 && Math.abs(at[1] - free[3] + 40) < 14, 'a block stays where it is let go', at);
    // one after the other on the same block: a group that grows, and at 10 it is 1 ten
    for (let i = 1; i < 9; i++) await drag(p, await box(p, ID(ones[i])), await box(p, ID(ones[0]))); s = await sum(p); ok(s.v === '42' && s.L.includes('0x9'), '9 ones joined', s.L);
    ok(await box(p, '.b10-chip'), 'the new group is picked, with its Take apart button');
    await drag(p, await box(p, ID(ones[9])), await box(p, ID(ones[0])), { ms: 800 }); s = await sum(p); ok(s.v === '42' && s.L === '0x1 0x1 1x1 1x1 1x1 1x1', 'the 10th makes a ten', s.L);
    await p.evaluate(`${C}.undo()`); s = await sum(p); ok(s.L.includes('0x9') && s.v === '42', 'Undo brings the 9 and the 1 back', s.L);
    await p.click('[data-t="reset"]'); await wait(p, 300); s = await sum(p); ok(s && s.P.length === 15, 'Start again: the problem again, still in Move blocks', s && s.L);
    // ring all: the ones first, 2 stay
    await ring(p, await mat(p)); s = await sum(p); ok(s.v === '42' && s.L === '0x1 0x1 1x1 1x1 1x1 1x1', 'a ring around all: 10 ones make 1 ten, 2 stay', s.L);
    const ten = s.P.find(x => x.e === 1).i, c = await box(p, ID(ten)); await p.mouse.click(c[0], c[1]); await wait(p); await p.click('.b10-chip rect'); await wait(p, 800); s = await sum(p); ok(s.v === '42' && s.L.split('0x1').length === 13, 'Break into 10 ones', s.L);
    await p.click('[data-cc="make"]'); await wait(p, 800); s = await sum(p); ok(s.v === '42' && s.P.length === 6, 'the Exchange button', s.L);
    const q = await box(p, '[data-add="0"]'); await p.mouse.click(q[0], q[1]); await wait(p, 200); s = await sum(p); ok(s.v === '43', 'a tap on + one adds 1', s.v);
    await drag(p, await box(p, '[data-add="1"]'), [(free[0] + free[2]) / 2, free[3] - 80]); s = await sum(p); ok(s.v === '53', 'a ten dragged out of the box', s);
    await drag(p, await box(p, ID(s.P.find(x => x.e === 1 && x.n === 1).i)), await box(p, '.b10-tray')); s = await sum(p); ok(+s.v <= 43, 'dragged into the box: taken away', s.v);
    await p.click('[data-cc="tidy"]'); await wait(p, 200); ok((await sum(p)).v === s.v, 'Line up keeps the number');
    await p.click('[data-t="clear"]'); await wait(p, 200); s = await sum(p); ok(s && s.v === '0', 'Clear', s);
    await p.click('[data-mv]'); await wait(p, 300); ok(!(await sum(p)) && await p.evaluate(`${C}.def.summary(${C}).value.join()`) === '27,15', 'out of the mode: the two rows as before'); return p;
  },
  async plan(b) {
    const p = await open(b, { key: 'ido-0', cfg: { a: 138, b: 124, op: '+' }, stay: 1 }); const mode = () => p.evaluate(`(() => { const c = ${C}; return [c.mode, !!c.tr, !!c.dplan, c.def.blocksMode.on(c)].join(); })()`);
    ok(await mode() === 'show,false,true,false', 'opens on Show me', await mode()); await p.click('[data-mv]'); await wait(p, 500); let s = await sum(p); ok(s && s.v === '262', 'Move blocks from Show me', s);
    ok(await p.evaluate(() => [...document.querySelectorAll('.wy-mode button')].filter(x => x.getAttribute('aria-pressed') === 'true').length) === 1, 'one button of the switch is on');
    await p.click('[data-cc="make"]'); await wait(p, 800); s = await sum(p); ok(s.v === '262' && s.P.filter(x => x.e === 0).length === 2, 'ones first', s.L);
    await p.click('.tpl[title="Larger window"]'); await wait(p, 900); s = await sum(p); const m = await mat(p), all = await p.evaluate(() => [...document.querySelectorAll('.b10-mv [data-p]')].map(e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; }));
    ok(s.v === '262' && all.every(r => r[0] >= m[0] - 6 && r[1] >= m[1] - 6 && r[2] <= m[2] + 6 && r[3] <= m[3] + 6), 'the larger window keeps the blocks, all on the mat');
    ok(await p.evaluate(() => { const r = document.querySelector('.b10-mat').getBoundingClientRect(); return r.height > 380 && r.width > 600; }), 'the mat is big in the larger window');
    await p.click('[data-mode="show"]'); await wait(p, 700); ok(await mode() === 'show,false,true,false', 'back to Show me', await mode()); await p.click('[data-mode="try"]'); await wait(p, 500); ok(/^\w+,true,true,false$/.test(await mode()), 'Try it, step by step as before', await mode());
    await p.click('[data-mv]'); await wait(p, 400); ok((await sum(p)).v === '262', 'Move blocks from Try it'); await wait(p, 300);
    await p.evaluate(`${C}.destroy()`); await p.evaluate(c => AwsajTK.open('base10', c), { a: 138, b: 124, op: '+', _as: 1 }); await wait(p, 900); ok(/,true,false$/.test(await mode()), 'opened again: Show me works, not half in the mode', await mode()); return p;
  },
  async big(b) {
    const p = await open(b, { cfg: { a: 1235, op: 'show' } }); let s = await sum(p); ok(s.v === '1,235', '1,235', s.v);
    let c = await box(p, ID(s.P.find(x => x.e === 3).i)); await p.mouse.dblclick(c[0], c[1]); await wait(p, 900); s = await sum(p); ok(s.v === '1,235' && s.P.filter(x => x.e === 2).length === 12, 'a thousand breaks into 10 hundreds', s.L);
    await p.click('[data-cc="make"]'); await wait(p, 800); s = await sum(p); ok(s.v === '1,235' && s.P.filter(x => x.e === 3).length === 1, '10 hundreds make a thousand', s.L);
    c = await box(p, ID(s.P.find(x => x.e === 2).i)); await p.mouse.dblclick(c[0], c[1]); await wait(p, 900); s = await sum(p); ok(s.v === '1,235' && s.P.filter(x => x.e === 1).length === 13, 'a hundred breaks into 10 tens', s.L);
    // no two blocks lie on each other after a break
    const v = s.P.map(x => { const k = x.e, w = k === 3 ? 14 : k === 2 ? 10 : 1, h = k === 3 ? 14 : k ? 10 : 1; return [x.x, x.y, x.x + w, x.y + h]; }); ok(!v.some((a, i) => v.some((d, j) => j > i && a[0] < d[2] - 0.01 && d[0] < a[2] - 0.01 && a[1] < d[3] - 0.01 && d[1] < a[3] - 0.01)), 'a break finds room of its own'); return p;
  },
  async decimals(b) {
    const p = await open(b, { cfg: { a: 2.45, op: 'show' } }); let s = await sum(p); ok(s.v === '2.45', '2.45', s.v); const c = await box(p, ID(s.P.find(x => x.e === 0).i)); await p.mouse.dblclick(c[0], c[1]); await wait(p, 900); s = await sum(p); ok(s.v === '2.45' && s.P.filter(x => x.e === -1).length === 14, '1 whole is 10 tenths', s.L); return p;
  },
  async touch(b) {
    const p = await open(b, { W: 1024, touch: 1, cfg: { a: 42, b: 15, op: '-' } }), cdp = await p.context().newCDPSession(p); let s = await sum(p); ok(s.v === '42', '42 − 15: only the 42 is on the mat', s.v);
    const o = s.P.filter(x => x.e === 0).map(x => x.i); await drag(p, await box(p, ID(o[0])), await box(p, ID(o[1])), { cdp }); s = await sum(p); ok(s.L.includes('0x2'), 'a finger joins 2 ones', s.L);
    const c = await box(p, ID(s.P.find(x => x.e === 1).i)); for (let i = 0; i < 2; i++) await p.touchscreen.tap(c[0], c[1]); await wait(p, 900); s = await sum(p); ok(s.v === '42' && s.P.filter(x => x.e === 0 && x.n === 1).length === 10, 'a double tap breaks a ten', s.L);
    await drag(p, await box(p, ID(s.P.find(x => x.e === 1).i)), await box(p, '.b10-tray'), { cdp }); s = await sum(p); ok(s.v === '32', 'a finger takes a ten away', s.v); return p;
  },
};
(async () => {
  const b = await chromium.launch(), only = process.argv.slice(2).filter(a => T[a]);
  await Promise.all((only.length ? only : Object.keys(T)).map(async k => { try { const p = await T[k](b); ok(!p.errs.length, k + ': no errors on the page', p.errs); } catch (e) { ok(false, k + ' stopped: ' + String(e).slice(0, 400)); } }));
  await b.close(); console.log(`base10_move_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
