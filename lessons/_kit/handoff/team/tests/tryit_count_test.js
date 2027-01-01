/* Try it, one step at a time, on the count family (Tim, 22 Dec: "visually, pedagogically, mathematically, step by step").
   node lessons/_kit/handoff/team/tests/tryit_count_test.js [port] ; ONLY=<tool> for one tool ; SIZE=820x1180 for the upright
   tablet ; needs a server at the repo root. Real problems, the real way in, real taps. On each problem: press Try it; every
   step wrong first ("Not yet", the hint does not say the answer), then right ("Right!"), to the last step. In a move the
   blue dashed place is on top (a tap reaches it) and big, and Check does not pass before the last tap. No page errors, the
   card is not cut off. Rows: lesson, problem, kind. */
require('./teacher_view.js');
require('./tools_ready.js');
const { report } = require('./still_there.js'), GONE = [];      // a tool that its problem does not offer any more is left out and named
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const port = process.argv[2] || 8998, only = process.env.ONLY, [w, h] = (process.env.SIZE || '1366x768').split('x').map(Number);
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
const S = {
  objects: [
    ['k-measure-capacity', 'warm-0', 'count'],
    ['k-measure-capacity', 'pre-1', 'count'],
    ['k-count-objects', 'ido-0', 'count'],
    ['k-count-objects', 'warm-0', 'count']],
  dice: [
    ['pk-explain-shape-arrangements', 'warm-2', 'sum'],
    ['pk-find-9-and-10', 'warm-0', 'count'],
    ['pk-find-a-balance', 'warm-0', 'count'],
    ['pk-patterns-in-the-environment', 'warm-3', 'match']],
  fingers: [
    ['g1-add-across-a-10', 'warm-0', 'sum'],
    ['g1-add-by-making-10', 'warm-0', 'sum'],
    ['k-count-by-making-groups-of-tens', 'warm-3', 'sum'],
    ['pk-add-more', 'pre-1', 'one'],
    ['pk-find-9-and-10', 'ido-0', 'count'],
    ['pk-find-9-and-10', 'wedo-2', 'count']],
  rekenrek: [
    ['g1-add-across-a-10', 'pre-0', 'sum'],
    ['g1-recognise-tens-and-ones', 'pre-0', 'count'],
    ['g1-subtract-from-a-10', 'pre-0', 'sum'],
    ['g1-subtract-from-a-10', 'pre-1', 'sum'],
    ['k-add-or-subtract-1-or-2', 'warm-0', 'count'],
    ['pk-continue-patterns-beyond-10-10-13', 'wedo-0', 'nb'],
    ['pk-find-9-and-10', 'pre-1', 'count']],
  cube: [
    ['k-compare-mass', 'warm-2', 'add'],
    ['k-compare-mass', 'wedo-2', 'order'],
    ['k-heavier-and-lighter', 'ido-2', 'cmp'],
    ['k-make-doubles', 'ido-0', 'add'],
    ['k-make-doubles', 'wedo-1', 'words'],
    ['k-make-doubles', 'youdo-4', 'add'],
    ['k-measure-mass', 'youdo-7', 'scale'],
    ['k-subtraction-counting-back', 'pre-1', 'shift'],
    ['k-subtraction-find-a-part', 'pre-2', 'count'],
    ['k-subtraction-find-a-part', 'warm-3', 'count'],
    ['k-subtraction-finding-the-difference', 'pre-2', 'line'],
    ['k-subtraction-finding-the-difference', 'youdo-6', 'x']],
  scale: [
    ['g1-compare-mass', 'wedo-1', 'cubes'],
    ['g1-compare-mass', 'youdo-7', 'claim'],
    ['k-heavier-and-lighter', 'wedo-3', 'words'],
    ['k-heavier-and-lighter', 'youdo-4', 'whichpicture'],
    ['k-heavier-and-lighter', 'youdo-6', 'words'],
    ['k-measure-mass', 'wedo-1', 'claim'],
    ['k-measure-mass', 'youdo-6', 'balanced'],
    ['k-measure-mass', 'youdo-7', 'takecubesaway'],
    ['pk-find-a-balance', 'ido-1', 'balanced'],
    ['pk-find-a-balance', 'wedo-2', 'morecubes']],
  countmat: [
    ['k-count-objects', 'pre-1', 'count'],
    ['k-count-objects', 'wedo-0', 'count'],
    ['k-compare-numbers-with-the-same-number-of-tens', 'warm-0', 'count'],
    ['k-count-by-making-groups-of-tens', 'pre-2', 'count']],
  balance: [
    ['k-compare-mass', 'pre-1', 'biggernumber'],
    ['k-compare-mass', 'wedo-2', 'order'],
    ['k-compare-mass', 'wedo-3', 'oneway'],
    ['k-compare-mass', 'youdo-4', 'howmuchheavier'],
    ['k-compare-mass', 'youdo-6', 'oneway'],
    ['k-compare-mass', 'youdo-7', 'words']],
  dotcards: [
    ['k-add-or-subtract-1-or-2', 'warm-0', 'count'],
    ['k-compare-mass', 'warm-0', 'sum'],
    ['k-make-doubles', 'youdo-0', 'double'],
    ['pk-continue-patterns-beyond-10-10-13', 'warm-3', 'match']],
  storymat: [
    ['k-add-by-counting-on-within-20', 'ido-0', 'None'],
    ['k-add-by-counting-on-within-20', 'ido-1', 'None'],
    ['k-add-or-subtract-1-or-2', 'wedo-0', 'x'],
    ['k-add-or-subtract-1-or-2', 'youdo-2', 'x']],
  counters: [
    ['g1-add-by-making-10', 'warm-1', 'sum'],
    ['g1-add-by-making-10', 'warm-3', 'sum'],
    ['g1-compare-mass', 'youdo-2', 'count'],
    ['g1-recognise-tens-and-ones', 'warm-3', 'skip'],
    ['g2-odd-and-even-numbers', 'ido-0', 'even'],
    ['g2-odd-and-even-numbers', 'ido-1', 'bond'],
    ['g2-odd-and-even-numbers', 'pre-2', 'match']],
  expression: [
    ['g5-evaluate-expressions-with-parentheses-brackets-and-braces', 'exit-1', 'nested'],
    ['g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words', 'pre-2', 'one sign'],
    ['g5-evaluate-expressions-with-parentheses-brackets-and-braces', 'pre-0', 'None'],
    ['g5-evaluate-expressions-with-parentheses-brackets-and-braces', 'pre-1', 'None']]
};
const SMALL = { rekenrek: w < 900 ? 24 : 40, cube: 40, scale: 40, balance: 40, expression: 18 };   // the smallest touch place, px (48 for the others)
(async () => {
  const b = await chromium.launch(); let bad = 0, n = 0, moves = 0; const R = Object.entries(S).filter(([t]) => !only || t === only).flatMap(([t, L]) => L.map(r => [...r, t])).sort((x, y) => x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0);
  let cur = '', p = null;
  for (const [L, Q, kind, K] of R.filter(PART)) {
    const er = m => { bad++; console.log(`FAIL ${K} ${kind} ${L} ${Q}: ${m}`); };
    try {
      n++;
      if (cur !== L) {
        if (p) await p.close(); p = await b.newPage({ viewport: { width: w, height: h } }); p.setDefaultTimeout(20000);
        await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
        await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); p.on('pageerror', e => { bad++; console.log('PAGE ERROR', L, e.message); });
        await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 60000 }); cur = L;
      }
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(x => x.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(600);
      if (!await p.evaluate(k => [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].some(x => x.dataset.k === k), K)) { GONE.push(`${L} ${Q} ${K}`); continue; }
      await p.evaluate(k => [...(document.querySelector('.gbest-top[data-best]') || document).querySelectorAll('.gbb')].find(x => x.dataset.k === k).click(), K); await p.waitForTimeout(700);
      const C = f => p.evaluate(`(() => { const c = AwsajTK.live().filter(x => x.root.isConnected).pop(); return (${f})(c); })()`);
      const st = () => C(`c => c.tr ? { k: c.tr.k, read: !!c.tr.read, done: !!c.tr.done, bad: !!c.tr.bad, ok: c.tr.ok, move: !!c.tr.move, msg: String(c.tr.msg || ''), slots: c.tr.slots.map(s => ({ a: s.a, opts: s.opts, say: s.say })), t: c.root.querySelector('.dm-t').innerText, n: c.stp.list.length, see: !!(c.s.cm && ['still', 'see'].includes(c.s.cm.t)) } : null`);
      const btn = async s => { const r = await C(`c => { const e = c.root.querySelector('${s}'); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }`); if (!r) return false; await p.mouse.click(...r); await p.waitForTimeout(70); return true; };
      const check = async () => { await btn('[data-dm="tcheck"]'); return st(); };
      // the next place to touch: [x, y, its size, on top]; where there is more than one, the one that still needs it
      const next = () => C(`c => { const s = c.s, m = s.cm || {}, box = e => { const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, Math.round(Math.min(r.width, r.height))]; };
        if (m.t === 'slide') { const A = [...c.root.querySelectorAll('circle')].filter(x => x.getAttribute('stroke-dasharray')); let q = A[0]; if (m.dir) { const R = m.dir.map((d, i) => d && (d > 0 ? s.rows[i] < 10 : s.rows[i] > 0) ? i : -1).filter(i => i >= 0); q = A[R.findIndex(i => s.rows[i] !== m.goal[i])]; } return q ? [...box(q), true] : null; }
        const A = [...c.root.querySelectorAll('svg [data-mv="go"]')], e = m.t === 'build' ? A.find(x => s.dm.T[+x.dataset.a.slice(1)].cs.length < m.need[+x.dataset.a.slice(1)]) : m.t === 'sign' ? A[(m.pk < 0 ? 0 : A.findIndex(x => +x.dataset.a.slice(1) === m.pk) + 1) % A.length] : A[0];
        if (!e) return null; const r = box(e.querySelector('rect')), t = document.elementFromPoint(r[0], r[1]); return [...r, !!(t && t.closest('[data-mv="go"]'))]; }`);
      const fill = async (sl, right) => { for (let j = 0; j < sl.length; j++) { const s = sl[j]; if (s.say) continue; await btn(`[data-dm="tslot"][data-i="${j}"]`); if (s.opts) await btn(`[data-dm="topt"][data-v="${right || j ? s.a : s.opts.find(o => o !== s.a)}"]`); else { for (let q = 0; q < 3; q++) await btn('[data-dm="tkey"][data-v="del"]'); for (const d of right ? s.a.replace(/,/g, '') : '99') await btn(`[data-dm="tkey"][data-v="${d}"]`); } } };
      await C(`c => { const x = c.root.querySelector('[data-mode="try"]'); if (x) x.click(); }`); await p.waitForTimeout(300);
      let t = await st(), end = false; if (!t) { er('no Try it steps'); continue; } if (t.n < 2 || t.n > 6) er(`${t.n} steps`);
      for (let i = 0; i < 16 && !end; i++) {
        t = await st();
        if (t.read || t.done) { if (t.k === t.n - 1) { end = true; break; } await btn('[data-dm="tnext"]'); await p.waitForTimeout(t.read ? 350 : 600); continue; }
        if (t.move && !t.see) {
          moves++; await fill(t.slots, true); let z = await check(); if (z.done) { er(`step ${t.k + 1}: Check passed with no move`); break; } if (!z.msg) er(`step ${t.k + 1}: no hint`);
          let taps = 0, small = 999, stop = false; while (taps < 40 && !z.done && !stop) { const q = await next(); if (!q || !q[3]) { er(`step ${t.k + 1}: ${q ? 'the place to touch is covered' : 'no place to touch'}`); stop = true; break; } small = Math.min(small, q[2]); await p.mouse.click(q[0], q[1]); taps++; await p.waitForTimeout(60); z = await check(); if (z.done && !/^Step \d+ of \d+\s*Right!/.test(z.t.trim())) er(`step ${t.k + 1}: no "Right!"`); }
          if (stop) break; if (!z.done) { er(`step ${t.k + 1}: not done after ${taps} taps (${z.msg})`); break; } if (small < (SMALL[K] || 48)) er(`step ${t.k + 1}: a touch place of ${small} px`); await p.waitForTimeout(500); continue;
        }
        if (t.slots.length && !t.slots[0].say) {
          await fill(t.slots, false); const z = await check(); if (!z.bad) { er(`step ${t.k + 1}: a wrong answer was not marked`); break; } if (!/Not yet/.test(z.t)) er(`step ${t.k + 1}: no "Not yet"`);
          if (t.slots.some(s => /^\d+$/.test(s.a) && new RegExp(`(^|\\D)${s.a}(\\D|$)`).test(z.msg.replace(/<[^>]+>/g, '').replace(/99/g, '')))) er(`step ${t.k + 1}: the hint says the answer: ${z.msg}`);
        }
        await fill(t.slots, true); const z = await check(); if (!z.done) { er(`step ${t.k + 1}: the right answer was not taken (${z.msg})`); break; } if (!t.slots.some(s => s.say) && !/Right!/.test(z.t)) er(`step ${t.k + 1}: no "Right!"`); await p.waitForTimeout(500);
      }
      if (await C(`c => { const d = c.v.dm.getBoundingClientRect(), r = c.root.getBoundingClientRect(); return d.bottom > innerHeight + 2 || d.right > r.right + 2; }`)) er('the card is cut off');
    } catch (e) { er(String(e).slice(0, 160)); cur = ''; }
  }
  if (!only && !report(GONE, n)) bad++;
  console.log(`${bad ? 'FAILED ' + bad : 'OK'}: ${n} problems, ${moves} moves, ${w}x${h}`); await b.close(); process.exit(bad ? 1 : 0);
})();
