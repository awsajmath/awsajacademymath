/* Try it, one step at a time, on the shape family (Tim, 22 Dec: "visually, pedagogically, mathematically, step by step").
   node lessons/_kit/handoff/team/tests/tryit_shape_test.js [port] ; ONLY=<tool,tool> ; SIZE=820x1180 for the upright tablet ;
   PART=i/n ; SHOTS=dir (a picture of every task) ; needs a server at the repo root. Real problems, the real way in, real taps.
   On each problem: press Try it; every step wrong first ("Not yet", the hint does not say the answer), then right ("Right!"),
   to the last step. In a move (window.AwsajTap, tk/shapes2d.js) every place is on top and 48 px or more, and Check does not pass
   with nothing touched, nor with a wrong place. No page errors, the card is not cut off. Rows: lesson, problem, kind. */
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const port = process.argv[2] || 8998, only = process.env.ONLY, [w, h] = (process.env.SIZE || '1366x768').split('x').map(Number), SHOTS = process.env.SHOTS;
const S = process.env.ROWS ? JSON.parse(require('fs').readFileSync(process.env.ROWS)) : {
/*ROWS*/
};
(async () => {
  const b = await chromium.launch(); let bad = 0, n = 0, moves = 0; const by = {}; let R = Object.entries(S).filter(([t]) => !only || only.split(',').includes(t)).flatMap(([t, L]) => L.map(r => [...r, t])).sort((x, y) => x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0);
  if (process.env.PART) { const [i, m] = process.env.PART.split('/').map(Number), z = Math.ceil(R.length / m); R = R.slice(i * z, (i + 1) * z); }
  let cur = '', p = null;
  for (const [L, Q, kind, K] of R) {
    const er = m => { bad++; console.log(`FAIL ${K} ${kind} ${L} ${Q}: ${m}`); }; const mv0 = moves;
    try {
      n++;
      if (cur !== L) {
        if (p) await p.close(); p = await b.newPage({ viewport: { width: w, height: h } }); p.setDefaultTimeout(25000);
        await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
        await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); p.on('pageerror', e => { bad++; console.log('PAGE ERROR', L, e.message); }); p.on('console', m => { if (/try it|steps motion/.test(m.text())) { bad++; console.log('WARN', L, m.text().slice(0, 200)); } });
        await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 60000 }); cur = L;
      }
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(x => x.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(500);
      await p.evaluate(k => { const f = () => [...document.querySelectorAll('.gbb')].find(x => x.dataset.k === k); if (!f()) { try { AwsajPlayer.guide(true); } catch (e) { /* open */ } } f().click(); }, K); await p.waitForTimeout(700);
      const C = f => p.evaluate(`(() => { const c = AwsajTK.live().filter(x => x.root.isConnected).pop(); return (${f})(c); })()`);
      const st = () => C(`c => c.tr ? { k: c.tr.k, read: !!c.tr.read, done: !!c.tr.done, bad: !!c.tr.bad, move: !!c.tr.move, msg: String(c.tr.msg || ''), slots: c.tr.slots.map(s => ({ a: s.a, opts: s.opts, say: s.say })), t: c.root.querySelector('.dm-t').innerText, n: c.stp.list.length, tap: c.tr.tap ? { t: c.tr.tap.t, n: c.tr.tap.n, one: c.tr.tap.one, on: c.tr.tap.on, P: (c.tr.tap.P || []).map((p, i) => { const e = c.root.querySelector('[data-tap="' + i + '"]'), r = e && e.getBoundingClientRect(); if (!r) return null; const z = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return { ok: p.ok, x: r.x + r.width / 2, y: r.y + r.height / 2, s: Math.min(r.width, r.height), top: !!(z && z.closest('[data-tap]') || c.v.box.contains(z)) }; }) } : null } : null`);
      const btn = async s => { const r = await C(`c => { const e = c.root.querySelector('${s}'); if (!e) return null; e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }`); if (!r) return false; await p.mouse.click(...r); await p.waitForTimeout(50); return true; };
      const check = async () => { await btn('[data-dm="tcheck"]'); return st(); };
      const shot = async t => { if (SHOTS) { require('fs').mkdirSync(SHOTS, { recursive: true }); const e = await p.evaluateHandle(() => AwsajTK.live().filter(x => x.root.isConnected).pop().root); await e.screenshot({ path: `${SHOTS}/${K}_${L}_${Q}_${t}.png` }); } };
      const fill = async (sl, right) => { for (let j = 0; j < sl.length; j++) { const s = sl[j]; if (s.say) continue; await btn(`[data-dm="tslot"][data-i="${j}"]`); if (s.opts) await btn(`[data-dm="topt"][data-v="${right || j ? s.a : s.opts.find(o => o !== s.a)}"]`); else { for (let q = 0; q < 3; q++) await btn('[data-dm="tkey"][data-v="del"]'); for (const d of right ? s.a.replace(/,/g, '') : '99') await btn(`[data-dm="tkey"][data-v="${d}"]`); } } };
      await C(`c => { const x = c.root.querySelector('[data-mode="try"]'); if (x) x.click(); }`); await p.waitForTimeout(300);
      let t = await st(), end = false; if (!t) { er('no Try it steps'); continue; } if (t.n < 2 || t.n > 6) er(`${t.n} steps`);
      for (let i = 0; i < 16 && !end; i++) {
        t = await st(); await shot(`${t.k + 1}${t.done ? 'b' : 'a'}`); if (process.env.SAY) console.log('   ', t.move ? 'M' : t.read ? '-' : t.done ? '=' : '?', t.t.replace(/\s+/g, ' ').slice(0, 170));
        if (t.read || t.done) { if (t.k === t.n - 1) { end = true; break; } await btn('[data-dm="tnext"]'); await p.waitForTimeout(t.read ? 250 : 450); continue; }
        if (t.move) {
          moves++; const T = t.tap; if (!T || !T.P.length || T.P.some(x => !x)) { er(`step ${t.k + 1}: no place to touch`); break; } if (T.P.some(x => !x.top)) er(`step ${t.k + 1}: a place is covered`); const small = Math.min(...T.P.map(x => x.s)); if (small < 47) er(`step ${t.k + 1}: a touch place of ${Math.round(small)} px`);
          await fill(t.slots, true); let z = await check(); if (z.done) { er(`step ${t.k + 1}: Check passed with no move`); break; } if (!z.msg) er(`step ${t.k + 1}: no hint`);
          const tap = async i => { await p.mouse.click(T.P[i].x, T.P[i].y); await p.waitForTimeout(50); }, all = T.P.map((_, i) => i), order = T.t === 'order' ? all.slice().sort((x, y) => T.P[x].ok - T.P[y].ok) : T.t === 'pick' ? all.filter(i => T.P[i].ok) : T.t === 'fill' ? all.slice(0, T.n) : all;
          const wrong = T.t === 'pick' ? all.find(i => !T.P[i].ok) : T.t === 'fill' && T.n > 1 ? 0 : T.t === 'each' ? 0 : null;
          if (wrong != null) { await tap(wrong); z = await check(); if (z.done) { er(`step ${t.k + 1}: a wrong place passed`); break; } if (!/Not yet/.test(z.t)) er(`step ${t.k + 1}: no "Not yet"`); await shot(`${t.k + 1}w`); if (z.tap.on.length !== 1) er(`step ${t.k + 1}: the tap did not mark 1 place (${z.tap.on.length})`); await tap(wrong); }
          for (const i of order) await tap(i); z = await st(); if (JSON.stringify(z.tap.on) !== JSON.stringify(T.one ? order.slice(-1) : order)) er(`step ${t.k + 1}: taps ${JSON.stringify(z.tap.on)} for ${JSON.stringify(order)}`); await shot(`${t.k + 1}r`); z = await check(); if (!z.done) { er(`step ${t.k + 1}: the right move was not taken (${z.msg})`); break; } if (!/Right!/.test(z.t)) er(`step ${t.k + 1}: no "Right!"`); await p.waitForTimeout(350); continue;
        }
        if (t.slots.length && !t.slots[0].say) {
          await fill(t.slots, false); const z = await check(); if (!z.bad) { er(`step ${t.k + 1}: a wrong answer was not marked`); break; } if (!/Not yet/.test(z.t)) er(`step ${t.k + 1}: no "Not yet"`);
          if (t.slots.some(s => /^\d+$/.test(s.a) && new RegExp(`(^|\\D)${s.a}(\\D|$)`).test(z.msg.replace(/<[^>]+>/g, '').replace(/99/g, '')))) er(`step ${t.k + 1}: the hint says the answer: ${z.msg}`);
        }
        await fill(t.slots, true); const z = await check(); if (!z.done) { er(`step ${t.k + 1}: the right answer was not taken (${z.msg})`); break; } if (!t.slots.some(s => s.say) && !/Right!/.test(z.t)) er(`step ${t.k + 1}: no "Right!"`); await p.waitForTimeout(350);
      }
      if (await C(`c => { const d = c.v.dm.getBoundingClientRect(), r = c.root.getBoundingClientRect(); return d.bottom > innerHeight + 2 || d.right > r.right + 2; }`)) er('the card is cut off');
      if (/move$/.test(kind) && moves === mv0) er('no move'); (by[K] = by[K] || [0, 0])[0]++; by[K][1] += moves - mv0;
    } catch (e) { er(String(e).slice(0, 160)); cur = ''; }
  }
  console.log(JSON.stringify(by)); console.log(`${bad ? 'FAILED ' + bad : 'OK'}: ${n} problems, ${moves} moves, ${w}x${h}`); await b.close(); process.exit(bad ? 1 : 0);
})();
