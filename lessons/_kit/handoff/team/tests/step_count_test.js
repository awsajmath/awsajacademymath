// The Steps window and the Guide say the same thing about a problem, and a tool's own A+ works in the side panel:
//   1. the window's "Step 2 of 5" and the Guide's "Write it · step 2 of 5" have the same numbers on every step of every problem
//      (a card of the window can hold two steps; the Guide used to count the steps, not the cards);
//   2. the blue number in the window is the problem's number on its slide (Mastery Practice 9 showed 10, Homework 1 showed 2);
//   3. More > A+ Bigger and A− Smaller change a tool that sits in the side panel (the panel's own size undid the press).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/step_count_test.js PORT [lesson ...]
//   PARTS=mastery,hw checks only the problems whose key starts so.
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = `http://127.0.0.1:${process.argv[2] || 8741}/lessons/`, PARTS = (process.env.PARTS || '').split(',').filter(Boolean);
const L = process.argv.length > 3 ? process.argv.slice(3) : ['g4-multiply-a-mixed-number-by-an-integer', 'g2-multiplication-equal-groups', 'g5-add-and-subtract-decimals', 'k-count-in-5s'];
let pass = 0, fail = 0; const bad = {}; const ok = (c, m, k) => { if (c) pass++; else { fail++; k = k || m; bad[k] = (bad[k] || 0) + 1; if (bad[k] < 4) console.log('  FAIL ' + m); } };
const open = async (b, slug) => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.goto(B + slug + '/index.html'); await p.waitForFunction(() => window.AwsajSteps && window.AwsajPlayer && window.AwsajAplus && window.AwsajAplus.ready && document.querySelector('.pm [data-pm=steps]'), null, { timeout: 30000 }); await p.waitForTimeout(700); return p; };

async function counts(b, slug) {
  const p = await open(b, slug), R = await p.evaluate(async PARTS => {
    const W = t => new Promise(r => setTimeout(r, t)), P = window.AwsajPlayer, A = window.AwsajSteps, G = window.LESSON.guideProblems || {}, out = [], vis = q => [...document.querySelectorAll(q)].find(e => e.offsetParent);
    const qs = [...new Set([...document.querySelectorAll('.pm [data-pm=steps]')].map(e => e.closest('.pm').dataset.q))].filter(q => !PARTS.length || PARTS.some(k => q.startsWith(k)));
    for (const q of qs) { const ix = [...P.slides].indexOf(document.querySelector(`.pm[data-q="${CSS.escape(q)}"]`).closest('section')); if (ix < 0) continue;
      P.nav.go(ix); await W(60); A.open(q); for (let k = 0; k < 60 && (A.state() || {}).problem !== q; k++) await W(50);   // it opens a little later on a busy computer: wait for this problem, never read the last one
      await W(60); const of = vis('.ps-shof'); if (!of) { A.close(); continue; }   // the larger window (rounding and others) covers the Guide
      const o = { q, label: (G[q] || {}).label || '', num: (vis('.ps-shn') || {}).textContent || '', st: [] }; out.push(o);
      for (let k = 0; k < 24; k++) { const g = vis('.g3stepl'); o.st.push([(vis('.ps-shof') || {}).textContent || '', g ? g.textContent : '']);
        const n = [...document.querySelectorAll('.ps-next')].find(e => e.offsetParent && !e.disabled); if (!n || /Done/.test(n.textContent)) break; n.click(); await W(50); }
      A.close(); await W(20); }
    return out; }, PARTS);
  const nn = t => (/step (\d+) of (\d+)/i.exec(t) || []).slice(1).join('/');
  ok(R.length, slug + ': no problem opened its Steps');
  for (const x of R) { for (const [w, g] of x.st) if (g) ok(nn(w) === nn(g), `${slug} ${x.q}: the window "${w}", the Guide "${g}"`, slug + ' count');
    const n = /^[^\d]*(\d+)(?=\s|$)/.exec(x.label); if (n && x.num) ok(n[1] === x.num, `${slug} ${x.q}: ${x.label} shows the number ${x.num}`, slug + ' number'); }
  ok(!p.errs.length, slug + ': page errors ' + p.errs.slice(0, 2)); await p.close();
}
async function bigger(b, kind) {
  const p = await open(b, 'g3-6-times-table-and-division-facts');
  await p.evaluate(k => window.AwsajAplus.openTool(k), kind); await p.waitForFunction(k => window.AwsajTK.live().some(x => x.def === window.AwsajTK.defs[k] && x.root.isConnected), kind); await p.waitForTimeout(600);
  const z = () => p.evaluate(k => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); return { z: c.z, panel: window.AwsajAplus.textSize(), px: Math.min(...[...c.root.querySelectorAll('.wy-f, .wy-cl, .wy-note')].filter(e => e.offsetParent && e.textContent.trim()).map(e => parseFloat(getComputedStyle(e).fontSize))) }; }, kind);
  const tap = async s => { await p.evaluate(([k, s]) => { const c = window.AwsajTK.live().find(x => x.def === window.AwsajTK.defs[k]); (c.win || c.root).querySelector(s).click(); }, [kind, s]); await p.waitForTimeout(500); };
  const a = await z(); await tap('.ph .zp, .wyzi'); await tap('.ph .zp, .wyzi'); const c = await z(); await tap('.ph .zm, .wyzo'); const d = await z();
  ok(c.z > a.z + .2 && c.panel > a.panel, `${kind}: A+ twice makes it bigger ${JSON.stringify([a, c])}`); ok(d.z < c.z - .1 && d.panel < c.panel, `${kind}: A− makes it smaller ${JSON.stringify([c, d])}`);
  if (kind === 'equalgroups') ok(a.px >= 16 && c.px > a.px, `${kind}: its words are at least 16 px and grow ${a.px} to ${c.px}`);
  ok(!p.errs.length, kind + ': page errors ' + p.errs.slice(0, 2)); await p.close();
}
(async () => {
  const b = await chromium.launch(), jobs = [...L.map(s => () => counts(b, s)), ...(process.argv.length > 3 ? [] : ['equalgroups', 'array', 'clock'].map(k => () => bigger(b, k)))];
  await Promise.all([0, 1, 2, 3].map(async () => { while (jobs.length) { const j = jobs.shift(); try { await j(); } catch (e) { ok(false, 'crashed: ' + e.message.slice(0, 200)); } } }));
  await b.close(); console.log(`step_count_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
