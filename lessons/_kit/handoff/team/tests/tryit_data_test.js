/* Try it, one step at a time, on the data and position tools (Tim, 22 and 23 Dec).
   node lessons/_kit/handoff/team/tests/tryit_data_test.js [port] ; ONLY=<tool> ; SIZE=820x1180 ; PART=i/n ; SHOT=<dir> pictures ;
   LIST=<file> other rows. Needs a server at the repo root. Real problems, the real way in, real taps. Every step wrong first ("Not yet",
   the hint does not say the answer), then right ("Right!"), to the last step. In a tap step nothing passes before the taps, the blue
   dashed places are on top and big enough. No page errors, the card is not cut off. Rows: lesson, problem, tool, moves at least. */
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright'), fs = require('fs'), path = require('path');
const port = process.argv[2] || 8983, only = process.env.ONLY, [w, h] = (process.env.SIZE || '1366x768').split('x').map(Number), SHOT = process.env.SHOT, [pi, pn] = (process.env.PART || '0/1').split('/').map(Number);
const CASES = process.env.LIST ? JSON.parse(fs.readFileSync(process.env.LIST)) : JSON.parse(fs.readFileSync(path.join(__dirname, 'tryit_data_cases.json')));
const R = CASES.filter(r => !only || only.split(',').includes(r[2])).filter((_, i) => i % pn === pi).sort((x, y) => x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0);
(async () => {
  const b = await chromium.launch(); let bad = 0, n = 0; const mv = {}; let cur = '', p = null; if (SHOT) fs.mkdirSync(SHOT, { recursive: true });
  for (const [L, Q, K, min] of R) {
    const er = m => { bad++; console.log(`FAIL ${K} ${L} ${Q}: ${m}`); }; let nm = 0; n++;
    try {
      if (cur !== L) {
        if (p) await p.close(); p = await b.newPage({ viewport: { width: w, height: h } }); p.setDefaultTimeout(20000);
        await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
        await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); p.on('pageerror', e => { bad++; console.log('PAGE ERROR', L, e.message); }); p.on('console', m => { if (/try it/.test(m.text())) { bad++; console.log('TRY ERROR', L, m.text().slice(0, 200)); } });
        await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 60000 }); cur = L;
      }
      await p.evaluate(q => { const T = AwsajNav.toc, t = (typeof T === 'function' ? T() : T).flatMap(x => x.items).find(i => i.key === q); AwsajPlayer.nav.go(t.slide, t.pick != null ? t.pick : -1); }, Q); await p.waitForTimeout(600);
      await p.evaluate(k => { const B = [...document.querySelectorAll('.gbb')]; (B.find(x => x.dataset.k === k) || B.find(x => (AwsajTK.defs[x.dataset.k] || {}).key === (AwsajTK.defs[k] || {}).key)).click(); }, K); await p.waitForTimeout(800);
      const C = f => p.evaluate(`(() => { const c = AwsajTK.live().filter(x => x.root.isConnected).pop(); return (${f})(c); })()`);
      const st = () => C(`c => c.tr ? { k: c.tr.k, read: !!c.tr.read, done: !!c.tr.done, bad: !!c.tr.bad, move: !!c.tr.move, msg: String(c.tr.msg || ''), slots: c.tr.slots.map(s => ({ a: s.a, opts: s.opts, say: s.say })), t: c.root.querySelector('.dm-t').innerText, n: c.stp.list.length } : null`);
      const btn = async s => { const r = await C(`c => { const e = [...c.root.querySelectorAll('${s}')].find(e => e.offsetParent); if (!e) return null; e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }`); if (!r) return false; await p.mouse.click(...r); await p.waitForTimeout(60); return true; };
      const check = async () => { await p.waitForTimeout(120); await btn('[data-dm="tcheck"]'); return st(); }, shot = async x => { if (SHOT) { await p.screenshot({ path: `${SHOT}/${K}_${L}_${Q}_${x}.png` }); } };
      // a tap place: in the middle, on top, its size
      const place = id => C(`c => { const e = c.root.querySelector('[data-tap="${id}"] rect'); if (!e) return null; const r = e.getBoundingClientRect(); for (const [a, b] of [[.5, .5], [.12, .5], [.5, .15]]) { const x = r.x + r.width * a, y = r.y + r.height * b, t = document.elementFromPoint(x, y), g = t && t.closest('[data-tap]'); if (g && g.dataset.tap === '${id}') return [x, y, Math.round(Math.min(r.width, r.height)), true]; } return [r.x + r.width / 2, r.y + r.height / 2, Math.round(Math.min(r.width, r.height)), false]; }`);
      const tap = async id => { const q = await place(id); if (!q) return er('no place to tap: ' + id); if (!q[3]) er('the place to tap is covered: ' + id); if (q[2] < 24) er(`a tap place of ${q[2]} px`); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(60); };
      const fill = async (sl, right) => { for (let j = 0; j < sl.length; j++) { const s = sl[j]; if (s.say) continue; await btn(`[data-dm="tslot"][data-i="${j}"]`); if (s.opts) await C(`c => { const v = ${JSON.stringify(right || j ? s.a : s.opts.find(o => o !== s.a))}; [...c.root.querySelectorAll('[data-dm="topt"]')].find(x => x.dataset.v === v).click(); }`); else { for (let q = 0; q < 6; q++) await btn('[data-dm="tkey"][data-v="del"]'); for (const d of right ? s.a.replace(/,/g, '') : s.a === '9' ? '8' : '9') await btn(`[data-dm="tkey"][data-v="${d}"]`); } } };
      await C(`c => { const x = c.root.querySelector('[data-mode="try"]'); if (x) x.click(); }`); await p.waitForTimeout(350);
      let t = await st(), end = false; if (!t) { er('no Try it steps'); continue; }
      for (let i = 0; i < 16 && !end; i++) {
        t = await st(); const S = 'step ' + (t.k + 1) + ': ';
        if (t.read || t.done) { await shot(`${t.k + 1}z`); if (t.k === t.n - 1) { end = true; break; } await btn('[data-dm="tnext"]'); await p.waitForTimeout(SHOT ? 1500 : 350); continue; }
        await shot(`${t.k + 1}a`);
        if (t.move) {
          nm++; let z = await check(); if (z.done) { er(S + 'Check passed with no tap'); break; } if (!z.msg) er(S + 'no hint');
          const T = await C(`c => { const T = c._tap; return T.add ? { from: T.add.from || 0, to: T.add.to, max: T.add.max || T.add.to + 5 } : { ans: T.pick ? T.pick : T.ans.map(String), any: !!T.any, ids: [...c.root.querySelectorAll('[data-tap]')].map(e => e.dataset.tap) }; }`);
          if (T.to != null && T.max === T.to) { if (T.to > 1) { for (let q = T.from; q < T.to - 1; q++) await tap('plus'); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(S + 'too few was taken'); await shot(`${t.k + 1}b`); } await tap('plus'); z = await check(); }
          else if (T.to != null) { for (let q = T.from; q < T.to + 1; q++) await tap('plus'); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(S + 'too many was taken'); await shot(`${t.k + 1}b`); await tap('less'); z = await check(); }
          else { const wr = T.ids.find(x => !T.ans.includes(x)); if (wr) { await tap(wr); z = await check(); if (z.done || !/Not yet/.test(z.t)) er(S + 'a wrong tap was taken'); await shot(`${t.k + 1}b`); if (!T.any && T.ans.length > 1) await tap(wr); } else if (!T.any && T.ans.length < 2) er(S + 'nothing to choose from'); for (const x of T.any ? T.ans.slice(0, 1) : T.ans) await tap(x); z = await check(); }
          if (!z.done) { er(S + `the right taps were not taken (${z.msg})`); break; } if (!/Right!/.test(z.t)) er(S + 'no "Right!"'); await p.waitForTimeout(SHOT ? 1500 : 350); continue;
        }
        if (t.slots.length && !t.slots[0].say) {
          await fill(t.slots, false); const z = await check(); if (!z.bad) { er(S + 'a wrong answer was not marked'); break; } if (!/Not yet/.test(z.t)) er(S + 'no "Not yet"');
          if (t.slots.some(s => /^\d+$/.test(s.a) && new RegExp(`(^|\\D)${s.a}(\\D|$)`).test(z.msg.replace(/<[^>]+>/g, '').replace(/^[89] is/, '')))) er(S + 'the hint says the answer: ' + z.msg);
        }
        await fill(t.slots, true); const z = await check(); if (!z.done) { er(S + `the right answer was not taken (${z.msg})`); break; } if (!t.slots.some(s => s.say) && !/Right!/.test(z.t)) er(S + 'no "Right!"'); await p.waitForTimeout(SHOT ? 1300 : 350);
      }
      if (!end) er('did not get to the end'); if (await C(`c => { const d = c.v.dm.getBoundingClientRect(), r = c.root.getBoundingClientRect(); return d.bottom > innerHeight + 2 || d.right > r.right + 2; }`)) er('the card is cut off');
      if (nm < (min || 0)) er(`${nm} moves, ${min} wanted`); mv[K] = (mv[K] || 0) + nm;
    } catch (e) { er(String(e).slice(0, 160)); cur = ''; }
  }
  console.log(`${bad ? 'FAILED ' + bad : 'OK'}: ${n} problems, ${w}x${h}, moves ${JSON.stringify(mv)}`); await b.close(); process.exit(bad ? 1 : 0);
})();
