/* node lessons/_kit/mw4k_showsteps_test.js [port] [part of parts, e.g. 0/4] [each: how many problems of each kind, 12]
   ONLY=tools: only the problems with no steps in ownsteps.js, each one once (these need a tool that can show them)
   In the browser: samples of every kind of problem on the MW4K sheets have steps, from one of the problem's tools (its Show me) or
   from ownsteps.js, as the Steps tab picks them. Needs a server on the repo (python3 -m http.server 8811). */
require('./handoff/team/tests/teacher_view.js');
require('./handoff/team/tests/tools_ready.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { T, words, parts } = require('../sheet/types.js'), { own, first } = require('../sheet/ownsteps.js');
const [port = 8811, pt = '0/1', each = 12] = process.argv.slice(2), [a, b] = pt.split('/').map(Number), by = {}, seen = new Set();
fs.readFileSync(path.join(__dirname, 'mw4k_p1.jsonl'), 'utf8').split('\n').filter(Boolean).forEach(l => { const o = JSON.parse(l); [o.p || []].concat((o.more || []).map(m => m.p || [])).forEach((pg, q) => pg.forEach((x, j) => {
  const mine = typeof x[0] === 'string' && T[x[0]] && x[0] !== o.t, all = mine ? x : [o.t, ...(x[0] === o.t ? x.slice(1) : x)]; (parts(all) || [{ x: all }]).forEach(({ x: v }) => { if (process.env.ONLY) { const k = JSON.stringify(v); if (seen.has(k) || own(v[0], v.slice(1))) return; seen.add(k); } (by[v[0]] = by[v[0]] || []).push([`${o.id} page ${q + 1} problem ${j + 1}`, v]); }); })); });
let J = []; for (const k in by) { const L = by[k], st = Math.max(1, L.length / each); for (let q = 0; q < L.length; q += st) J.push(L[Math.floor(q)]); } J = J.filter((_, i) => i % b === a);
(async () => {
  const br = await chromium.launch(), p = await (await br.newContext({ viewport: { width: 1300, height: 800 }, serviceWorkers: 'block' })).newPage(); let bad = 0, tool = 0, mine = 0;
  await p.goto(`http://localhost:${port}/lessons/g4-fraction-of-an-amount/?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && window.AwsajTK && window.LESSON_TOOLS_EXTRA && window.LESSON_TOOLS_EXTRA.piegraph); await p.waitForTimeout(800);
  for (const [at, v] of J) {
    const m = T[v[0]](...v.slice(1)), o = own(v[0], v.slice(1)); if (o && first(v[0], v.slice(1))) { mine++; continue; }
    const r = await p.evaluate(([tools, w]) => {
      const d = document.createElement('div'), an = document.createElement('div'); d.textContent = w.text + ' '; if (w.ans) { an.className = 'answer'; an.textContent = 'Answer: ' + w.ans; d.append(an); } window.AwsajSheetProblem = d;
      let h = document.getElementById('mwtest'); if (!h) { h = document.createElement('div'); h.id = 'mwtest'; h.style.cssText = 'position:fixed;right:0;top:100px;width:420px;height:560px;z-index:99999;background:#fff;display:flex;flex-direction:column'; document.body.append(h); }
      for (const t of tools) { h.innerHTML = ''; let c = null; try { c = AwsajTK.embed(t.k, h, t); } catch (e) { continue; } if (!c) continue; const pl = c.dplan && c.dplan.steps.map(s => String(s.say)); c.destroy(); if (pl) return pl; } return null; }, [m.tools, words(v[0], v.slice(1), m)]);
    if (r) { tool++; if (/NaN|undefined/.test(r.join())) { bad++; console.log('FAIL broken words', at, JSON.stringify(v)); } } else if (o) mine++; else { bad++; console.log('FAIL no steps', at, JSON.stringify(v).slice(0, 90)); }
  }
  console.log(`part ${pt}: ${J.length} problems, ${tool} with a tool's Show me, ${mine} with steps of their own, ${bad} wrong`); await br.close(); process.exit(bad ? 1 : 0);
})();
