/* Try it, one step at a time, on the measure, time and money tools (Tim, 23 Dec: "one step at a time").
   node lessons/_kit/handoff/team/tests/tryit_measure_test.js [port] ; ONLY=<tool,tool> ; SIZE=820x1180 for the upright tablet ;
   ROWS=file.json: other rows [lesson, problem, kind, tool] ; SHOT=dir: a picture of every stop. Needs a server at the repo root.
   Real problems, the real way in, real taps: every step wrong first ("Not yet", the hint does not say the answer), then right
   ("Right!"), to the last step. In a move the place to touch is on top and big (48 px; a clock is touched in 12 slices, from its
   middle to past its rim), and Check does not pass before it is done.
   No page errors, the card is not cut off. S.cm (tk/scale.js, AwsajTry) says which taps finish a move. */
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright'), fs = require('fs');
const port = process.argv[2] || 8998, only = (process.env.ONLY || '').split(',').filter(Boolean), [w, h] = (process.env.SIZE || '1366x768').split('x').map(Number), SHOT = process.env.SHOT, LIM = +(process.env.LIM || 1e6) * 1000, T0 = Date.now();
const S = {
};
(async () => {
  const b = await chromium.launch(); let bad = 0, n = 0, moves = 0, skip = 0; if (SHOT) fs.mkdirSync(SHOT, { recursive: true });
  const R = (process.env.ROWS ? JSON.parse(fs.readFileSync(process.env.ROWS)) : Object.entries(S).flatMap(([t, L]) => L.map(r => [...r, t]))).filter(r => !only.length || only.includes(r[3])).sort((x, y) => x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0);
  let cur = '', p = null;
  for (const [L, Q, kind, K] of R) {
    if (Date.now() - T0 > LIM) { skip++; continue; }
    const er = m => { bad++; console.log(`FAIL ${K} ${kind} ${L} ${Q}: ${m}`); };
    try {
      n++;
      if (cur !== L) {
        if (p) await p.close(); p = await b.newPage({ viewport: { width: w, height: h } }); p.setDefaultTimeout(20000);
        await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
        await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); p.on('pageerror', e => { bad++; console.log('PAGE ERROR', L, e.message); });
        await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 60000 }); cur = L;
      }
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(x => x.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(500);
      const o = await p.evaluate(k => { const e = [...document.querySelectorAll('.gbb')].find(x => x.dataset.k === k); if (e) e.click(); return !!e; }, K); if (!o) { er('no button for the tool'); continue; } await p.waitForTimeout(600);
      const C = f => p.evaluate(`(() => { const c = AwsajTK.live().filter(x => x.root.isConnected).pop(); return (${f})(c); })()`);
      const st = () => C(`c => c.tr ? { k: c.tr.k, read: !!c.tr.read, done: !!c.tr.done, bad: !!c.tr.bad, ok: c.tr.ok, move: !!c.tr.move, msg: String(c.tr.msg || ''), slots: c.tr.slots.map(s => ({ a: s.a, opts: s.opts, say: s.say })), t: c.root.querySelector('.dm-t').innerText, n: c.stp.list.length, cm: c.s.cm || null } : null`);
      const btn = async s => { const r = await C(`c => { const e = c.root.querySelector('${s}'); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }`); if (!r) return false; await p.mouse.click(...r); await p.waitForTimeout(50); return true; };
      const check = async () => { await btn('[data-dm="tcheck"]'); return st(); };
      const place = a => C(`c => { const e = [...c.root.querySelectorAll('svg [data-mv]')].find(x => x.dataset.a === ${JSON.stringify(a)}); if (!e) return null; const r = e.querySelector('rect').getBoundingClientRect(), x = r.x + r.width / 2, y = r.y + r.height / 2, t = document.elementFromPoint(x, y); return [x, y, Math.round(Math.min(r.width, r.height)), !!(t && t.closest('[data-mv]') === e)]; }`);
      const fill = async (sl, right) => { for (let j = 0; j < sl.length; j++) { const s = sl[j]; if (s.say) continue; await btn(`[data-dm="tslot"][data-i="${j}"]`); if (s.opts) { const v = right || j ? s.a : s.opts.find(o => o !== s.a); await btn(`[data-dm="topt"][data-v=${JSON.stringify(v).replace(/'/g, "\\'")}]`); } else { for (let q = 0; q < 8; q++) await C(`c => { const s = c.tr.slots[${j}]; if (s.v) c.root.querySelector('[data-dm="tkey"][data-v="del"]').click(); }`); for (const d of right ? s.a.replace(/,/g, '') : '99') await btn(`[data-dm="tkey"][data-v="${d}"]`); } } };
      let sh = 0; const shot = async x => { if (!SHOT) return; await p.waitForTimeout(250); const c = await C(`c => { const r = c.root.getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height }; }`); await p.screenshot({ path: `${SHOT}/${K}__${L}__${Q}__${String(sh++).padStart(2, '0')}${x}.png`, clip: c }); };
      await C(`c => { const x = c.root.querySelector('[data-mode="try"]'); if (x) x.click(); }`); await p.waitForTimeout(250);
      let t = await st(), end = false; if (!t) { er('no Try it steps'); continue; } if (t.n < 2 || t.n > 6) er(`${t.n} steps`);
      const low = async () => { if (await C(`c => { const d = c.v.dm.getBoundingClientRect(), r = c.root.getBoundingClientRect(); return d.bottom > innerHeight + 2 || d.right > r.right + 2; }`)) er(`step ${t.k + 1}: the card is cut off`); };
      for (let i = 0; i < 16 && !end; i++) {
        t = await st(); await low();
        if (t.read || t.done) { if (t.read) await shot('r'); if (t.k === t.n - 1) { if (t.done) { await p.waitForTimeout(400); await shot('z'); } end = true; break; } await btn('[data-dm="tnext"]'); await p.waitForTimeout(t.read ? 300 : 450); continue; }
        await shot(t.move ? 'm' : 'q');
        if (t.move && t.cm && ['pick', 'step', 'bank'].includes(t.cm.t)) {
          moves++; await fill(t.slots, true); let z = await check(); if (z.done) { er(`step ${t.k + 1}: Check passed with no move`); break; } if (!z.msg) er(`step ${t.k + 1}: no hint`);
          const m = t.cm, tap = async a => { const q = await place(String(a)); if (!q || !q[3]) { er(`step ${t.k + 1}: ${q ? 'the place to touch is covered' : 'no place to touch'} (${a})`); return false; } if (q[2] < (K === 'clock' && m.t === 'pick' ? 24 : 48)) er(`step ${t.k + 1}: a touch place of ${q[2]} px (${a})`); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(40); return true; };
          let ok = true;
          if (m.t === 'step' && m.want < m.v) { for (let j = m.v; j > m.want - 1 && j > m.min && ok; j--) ok = await tap('-'); if (ok && m.min < m.want) { z = await check(); if (z.done || !/Not yet/.test(z.t)) er(`step ${t.k + 1}: one too many was taken`); await shot('w'); ok = await tap('+'); } }
          else if (m.t === 'step') { for (let j = m.v; j < m.want + 1 && j < m.max && ok; j++) ok = await tap('+'); if (ok && m.max > m.want) { z = await check(); if (z.done || !/Not yet/.test(z.t)) er(`step ${t.k + 1}: one too many was taken`); await shot('w'); ok = await tap('-'); } }
          else if (m.t === 'bank') { for (const v of m.sol) if (ok) ok = await tap(v); if (ok) ok = await tap(m.vals[0]); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(`step ${t.k + 1}: too much was taken`); await shot('w'); if (ok) ok = await tap('-'); }
          else { const all = await C(`c => [...c.root.querySelectorAll('svg [data-mv]')].map(e => e.dataset.a)`), no = m.no != null ? m.no : all.find(a => !m.want.includes(a)); if (no != null) { ok = await tap(no); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(`step ${t.k + 1}: a wrong tap was taken`); await shot('w'); if (ok && !m.one) ok = await tap(no); }
            else if (m.seq) { for (const a of m.want.slice().reverse()) if (ok) ok = await tap(a); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(`step ${t.k + 1}: the wrong order was taken`); await shot('w'); for (const a of m.want) if (ok) ok = await tap(a); } for (const a of m.want) if (ok) ok = await tap(a); }
          if (!ok) break; await shot('y'); z = await check(); if (!z.done) { er(`step ${t.k + 1}: not done after the right taps (${z.msg})`); break; } if (!/^Step \d+ of \d+\s*Right!/.test(z.t.trim())) er(`step ${t.k + 1}: no "Right!"`); await p.waitForTimeout(400); await shot('d'); continue;
        }
        if (t.move) { er(`step ${t.k + 1}: a move this test does not know`); break; }
        if (t.slots.length && !t.slots[0].say) {
          await fill(t.slots, false); const z = await check(); if (!z.bad) { er(`step ${t.k + 1}: a wrong answer was not marked`); break; } if (!/Not yet/.test(z.t)) er(`step ${t.k + 1}: no "Not yet"`);
          if (t.slots.some(s => /^\d+$/.test(s.a) && new RegExp(`(^|\\D)${s.a}(\\D|$)`).test(z.msg.replace(/<[^>]+>/g, '').replace(/99/g, '')))) er(`step ${t.k + 1}: the hint says the answer: ${z.msg}`);
        } else er(`step ${t.k + 1}: a word to say, no choice (${t.slots.map(s => s.a).join()})`);
        await fill(t.slots, true); const z = await check(); if (!z.done) { er(`step ${t.k + 1}: the right answer was not taken (${z.msg})`); break; } if (!t.slots.some(s => s.say) && !/Right!/.test(z.t)) er(`step ${t.k + 1}: no "Right!"`); await p.waitForTimeout(400);
      }
    } catch (e) { er(String(e).slice(0, 160)); cur = ''; }
  }
  console.log(`${bad ? 'FAILED ' + bad : 'OK'}: ${n} problems, ${moves} moves, ${w}x${h}${skip ? `, ${skip} left out (time)` : ''}`); await b.close(); process.exit(bad ? 1 : 0);
})();
