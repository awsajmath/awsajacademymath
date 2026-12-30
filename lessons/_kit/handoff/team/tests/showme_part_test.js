// Show me in the part and whole tools, on real problems (22 Dec): node showme_part_test.js <port> [tool]
// Each row is a problem on the site: [lesson, problem, tool, the answer the last step shows (null = no Show me here), 'boxes' = the slide has a box for each step's number too].
// Checks: opens with Show me, 2 to 6 steps, every sum on every step is right, the blue answer only on the last step (the fact
// family finds its missing number first), nothing out of the picture or the step card, the steps move, and stopping a motion
// leaves the picture that is drawn without motion.
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const ROWS = require('./showme_part_rows.json');
const port = process.argv[2] || 8999, only = process.argv[3];
const PART = (([i, n]) => (x, j) => !n || j % n === +i)((process.env.SHARD || '').split('/'));   // SHARD=0/4 runs the first of 4 parts
const byL = {}; ROWS.filter(r => !only || r[2] === only).forEach(r => (byL[r[0]] = byL[r[0]] || []).push(r));
let ok = 0, bad = 0; const no = (r, m) => { bad++; console.log('FAIL', r.slice(0, 3).join(' '), '-', m); };
const sums = t => { const out = []; t = t.replace(/[^.;]* is (?:not right|false|wrong)\b/g, ' ').replace(/,(?=\d{3})/g, '').replace(/−/g, '-').replace(/×/g, '*').replace(/÷/g, '/');
  for (const m of t.matchAll(/(?<![\d.*/+-])(?<![*+/-] )(\d+(?:\.\d+)?(?: ?[-+*/] ?\d+(?:\.\d+)?)+) ?= ?(\d+(?:\.\d+)?)(?!\d| ?[-+*/] ?\d)/g)) { const v = Function(`return ${m[1]}`)(); if (Math.abs(v - +m[2]) > 1e-6) out.push(m[0]); } return out; };
const { keyed, report } = require('./still_there.js'), GONE = []; let cases = 0;
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1366, height: 768 } });
  await c.addInitScript(() => { try { localStorage.clear(); } catch (e) { return; } localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
  await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  for (const L of Object.keys(byL).filter(PART)) {
    const p = await c.newPage(), errs = []; await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.on('pageerror', e => errs.push(String(e)));
    await p.goto(`http://127.0.0.1:${port}/lessons/${L}/index.html?layout=aplus&bar=simple`);
    await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready, null, { timeout: 30000 }); await p.waitForTimeout(400);
    for (const r of byL[L]) {
      const [, key, k, ans] = r, was = bad;
      const res = await p.evaluate(async ([key, k]) => {
        const W = ms => new Promise(x => setTimeout(x, ms)), P = AwsajPlayer, TK = AwsajTK, T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc;
        try { P.guide(true); } catch (e) { /* on already */ }
        const it = T.flatMap(t => t.items).find(i => i.slide != null && i.key === key); if (!it) return { fail: 'no problem' };
        P.nav.go(it.slide, it.pick != null ? it.pick : -1); await W(300);
        const row = document.querySelector('.gbest-top[data-best]'); if (!row) return { fail: 'no row' };
        const raw = JSON.parse(row.dataset.best).find(x => x.k === k); if (!raw) return { fail: 'no chip' };
        const j = P.bestParse(row).list.findIndex(q => JSON.stringify(q) === JSON.stringify(P.toolSwap(Object.assign({}, raw)))), bt = [...row.querySelectorAll('.gbb:not(.gbecho)')][j]; if (!bt) return { fail: 'no button' };
        const pre = new Set(TK.live()); bt.click(); let t = null; for (let q = 0; q < 30 && !t; q++) { await W(60); t = TK.live().find(x => !pre.has(x) && x.root.isConnected); } if (!t) return { fail: 'did not open' };
        await W(150); const num = /-?\d+(?:\.\d+)?/g, alike = (x, y) => { if (x.replace(num, '#') !== y.replace(num, '#')) return false; const a = x.match(num) || [], b = y.match(num) || []; return a.every((v, i) => Math.abs(v - b[i]) < 30); };
        const refit = (x, y) => { const h = q => (q.match(/height="(\d+)"/) || [])[1], say = q => { const d = document.createElement('div'); d.innerHTML = '<svg>' + q + '</svg>'; return [...d.querySelectorAll('text')].map(e => e.textContent + (e.getAttribute('fill') || '')).join('|'); }; return h(x) !== h(y) && say(x) === say(y); };      // the step's words changed the room, so the picture has another size: the same numbers in the same colors      // the room may be a few pixels different
        const out = [], dp = t.dplan, tidy = s => { const q = s.cloneNode(true); q.querySelectorAll('.mo-x').forEach(e => e.remove()); return q.innerHTML; };
        if (dp) for (let i = 0; i < dp.steps.length; i++) {
          if (i) { t.root.querySelector('[data-dm="next"]').click(); await W(170); }
          const moved = !!(t.hop && t.hop.ms > 0); if (t.hop && t.hop.stop) t.hop.stop(); await W(i ? 130 : 300);
          const sv = t.svg(), A = tidy(sv), left = sv.getAnimations ? sv.getAnimations({ subtree: true }).filter(a => a.playState === 'running' && !(a instanceof CSSTransition)).length : 0;
          t._ang = null; const s = sv.getBoundingClientRect(), o = [];
          sv.querySelectorAll('text').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.left < s.left - 3 || q.right > s.right + 3 || q.top < s.top - 3 || q.bottom > s.bottom + 3)) o.push(e.textContent); });
          const cd = t.root.querySelector('.dm-card'), R = t.root.getBoundingClientRect(); if (cd.scrollHeight > cd.clientHeight + 4) o.push('step card'); if (s.right > R.right + 3 || s.bottom > R.bottom + 3) o.push('picture');
          t.draw(); const B = tidy(t.svg());
          out.push({ say: cd.querySelector('.dm-t').textContent, pic: [...t.svg().querySelectorAll('text')].map(e => e.textContent).join(' ; '), blue: t.root.querySelectorAll('.eq-a').length, ansCard: [...cd.querySelectorAll('.dm-a')].map(e => e.textContent).join(' '), o, moved, same: (alike(A, B) || refit(A, B)), left });;
        }
        const eqa = [...t.root.querySelectorAll('.eq-a')].map(e => e.textContent).join(' ');
        const w = t.root.closest('.panel,.aptool,.apw,.tkwin'), x = w && w.querySelector('.close,.pclose,[data-act="close"],.tk-close,[aria-label="Close"]'); if (x) x.click(); await W(60);
        return { out, eqa, kind: dp && dp.kind };
      }, [key, k]);
      cases++; if (/^no (problem|chip|button|row)$/.test(res.fail || '')) { GONE.push(r.slice(0, 3).join(' ')); continue; } if (res.fail) { no(r, res.fail); continue; }
      const S = res.out, n = S.length;
      if (ans === null) { n ? no(r, 'has a Show me, it cannot fit') : ok++; continue; }
      if (n < 2 || n > 6) { no(r, n + ' steps'); continue; }
      S.forEach((s, i) => {
        sums(s.say + ' ; ' + s.pic).forEach(x => no(r, `step ${i + 1}: ${x}`));
        if (s.o.length) no(r, `step ${i + 1} out of its box: ${s.o.join(', ')}`);
        if (!s.same) no(r, `step ${i + 1}: stop does not leave the end picture `);
        if (s.left) no(r, `step ${i + 1}: ${s.left} still moving after stop`);
        if (i < n - 1 && s.blue) no(r, `step ${i + 1}: the answer shows early`);
        if (i < n - 1 && s.ansCard && k !== 'factfamily' && r[4] !== 'boxes' && !/ /.test(String(ans))) no(r, `step ${i + 1}: blue answer in the words early (${s.ansCard})`);
        if (i && !s.moved && !(i === n - 1 && /^\s*From (smallest|greatest) to|Circle [A-D]\.|^[\d,]+ is [a-z]+ (hundred|thousand)/.test(s.say))) no(r, `step ${i + 1} does not move`);      // (the closing line of an order, a choice or a number name only says it)
      });
      if (!/Class echo/.test(S[n - 1].say) || !/Why\?/.test(S[n - 1].say)) no(r, 'no Why or Class echo');
      if (res.eqa.replace(/,/g, '') !== String(ans).replace(/,/g, '')) if (await keyed(p, [res.eqa])) GONE.push(r.slice(0, 3).join(' ')); else no(r, `the answer is "${res.eqa}", not "${ans}"`);
      if (bad === was) ok++;
    }
    if (errs.length) { bad++; console.log('FAIL', L, errs[0].slice(0, 200)); }
    await p.close();
  }
  if (!only && !report(GONE, cases)) no(['all'], 'too few cases are left');
  await b.close(); console.log(`${ok} problems right, ${bad} failures`); process.exit(bad ? 1 : 0);
})();
