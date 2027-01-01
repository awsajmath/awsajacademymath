// Shape, measure, time, money, data and position tools on REAL lesson pages (Tim, 22 Dec: every Best tool loads its problem,
// works it step by step, and its steps move). Each case opens a lesson, goes to the problem, taps the tool in the Guide's
// Best tools row, and plays every step.
//   node tools_smd_test.js [PORT] [--list cases.json] [--part i/n] [--shots DIR]     (serve the repo root on PORT, default 8977)
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), opt = n => { const i = A.indexOf(n); return i < 0 ? '' : A[i + 1]; };
const PORT = /^\d+$/.test(A[0]) ? A[0] : 8977, SHOTS = opt('--shots');
let C = JSON.parse(fs.readFileSync(opt('--list') || path.join(__dirname, 'tools_smd_cases.json')));
if (opt('--part')) { const [i, n] = opt('--part').split('/').map(Number), L = [...new Set(C.map(c => c.l))]; C = C.filter(c => L.indexOf(c.l) % n === i); }
const { report } = require('./still_there.js'), GONE = []; let ok = 0, bad = 0; const out = [];
const say = (c, w) => { bad++; console.log('FAIL', c.k, c.l, c.q, w); };
(async () => {
  const b = await chromium.launch(), by = {}; C.forEach(c => (by[c.l] = by[c.l] || []).push(c));
  for (const L in by) {
    const x = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' }), p = await x.newPage(), errs = []; await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.setDefaultTimeout(12000);
    p.on('pageerror', e => errs.push(String(e).slice(0, 160))); p.on('console', m => { if (/steps motion/.test(m.text())) errs.push(m.text().slice(0, 160)); });
    try {
      await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(400);
      await p.evaluate(() => { try { AwsajPlayer.guide(true); } catch (e) { /* open already */ } });
      for (const c of by[L]) {
        errs.length = 0;
        const st = await p.evaluate(async c => {
          const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = T.flatMap(t => t.items).find(i => i.key === c.q && i.slide != null); if (!it) return 'no problem on a slide';
          AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : -1); await new Promise(r => setTimeout(r, 500));
          const row = document.querySelector('.gbest-top[data-best]'); if (!row) return 'no Best tools row';
          const raw = JSON.parse(row.dataset.best), i = raw.findIndex(s => s.k === c.k); if (i < 0) return 'tool not in the row';
          const list = AwsajPlayer.bestParse(row).list, sw = AwsajPlayer.toolSwap(Object.assign({}, raw[i])), js = JSON.stringify(sw); let j = list.findIndex(s => JSON.stringify(s) === js); if (j < 0) j = list.findIndex(s => s.k === sw.k);
          const bt = [...row.querySelectorAll('.gbb:not(.gbecho)')][j]; if (!bt) return 'no button'; if (bt.classList.contains('planned')) return 'coming soon';
          const was = new Set(AwsajTK.live()); bt.click(); await new Promise(r => setTimeout(r, 900));
          const v = AwsajTK.live().filter(t => t.root && t.root.isConnected), t = v.find(t => !was.has(t)) || v[v.length - 1]; if (!t) return 'did not open'; window.__t = t;
          return { key: t.key, n: t.dplan ? t.dplan.steps.length : 0, mode: t.mode };
        }, c);
        if (st === 'tool not in the row') { GONE.push(`${c.k} ${c.l} ${c.q}`); continue; }      // its problem has other tools now
        if (typeof st === 'string') { say(c, st); continue; }
        if (!st.n || st.mode !== 'show') { out.push(Object.assign({ st }, c)); if (!c.noplan) say(c, 'no Show me'); else ok++; continue; }
        let still = 0, early = 0, last = '';
        const answer = () => p.evaluate(() => { const e = __t.root.querySelector('.wy-eqn, .dm-eqn, .wy-eq'); return e ? e.textContent : ''; });
        for (let i = 0; i < st.n; i++) {
          if (i) await p.evaluate(() => { const n = __t.root.querySelector('[data-dm="next"]'); if (n) n.click(); });
          const mv = await p.evaluate(async i => { let n = 0; for (let k = 0; k < 6; k++) { await new Promise(r => setTimeout(r, 60)); n = Math.max(n, [...__t.root.querySelectorAll('svg, svg *, [data-mo]')].filter(e => e.getAnimations && e.getAnimations().length).length); if (__t.hop) n = Math.max(n, 1); } return n; }, i);
          if (i && !mv) still++;
          await p.evaluate(() => { if (__t.hop && __t.hop.stop) __t.hop.stop(); });
          last = await p.evaluate(() => { const d = __t.root.querySelector('.dm-card'); return d ? d.textContent.replace(/\s+/g, ' ') : ''; });
          if (i < st.n - 1 && /Class echo/.test(last)) early++;
        }
        void answer;
        if (SHOTS) { await p.waitForTimeout(150); const f = path.join(SHOTS, `${c.k}__${c.l}__${c.q}.png`); const e = await p.$('.appane-tool:not([hidden])') || p; try { await e.screenshot({ path: f }); } catch (z) { await p.screenshot({ path: f }); } }
        const w = [still && `${still} of ${st.n - 1} steps do not move`, early && 'the end comes early', !/Class echo/.test(last) && 'no Class echo on the last step: ' + last.slice(0, 60), /NaN|undefined/.test(last) && 'NaN in the words', errs.length && errs[0]].filter(Boolean);
        if (w.length) say(c, w.join('; ')); else ok++;
        await p.evaluate(() => { try { AwsajPlayer.closeTools && AwsajPlayer.closeTools(); } catch (e) { /* next one opens over it */ } });
      }
    } catch (e) { by[L].forEach(c => say(c, 'page: ' + String(e).slice(0, 100))); }
    await x.close();
  }
  if (!report(GONE, C.length)) { bad++; console.log('FAIL too few cases are left'); }
  console.log(ok, 'passed,', bad, 'failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
