// The Steps of the challenge problems: each opens from its own data (lessons/steps-write/<slug>.json), with its goal, Why and
// last ("So ...") step as written. Like handoff/team/tests/steps_write_test.js, for these problems only.
//   python3 -m http.server PORT (from the repo root), then: node steps_test.js PORT slug,slug ...
require('../handoff/team/tests/teacher_view.js');
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const PORT = +(process.argv[2] || 8977), ROOT = path.resolve(__dirname, '../../..'), DIR = path.join(ROOT, 'lessons/steps-write');
let pass = 0, fail = 0; const bad = m => { fail++; console.log('FAIL ' + m); };
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(DIR).filter(x => process.argv[3].split(',').includes(x.slice(0,-5))).sort()) {
    const slug = f.replace(/\.json$/, ''), W0 = JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')), AP = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/_kit/lesson_challenge/applied.json')))[slug], W = Object.fromEntries(Object.values(AP).map(v => [v.q, W0[v.q]]));
    // the data itself: a goal, 2 or more steps, a So last step and a Why
    for (const [q, w] of Object.entries(W)) {
      if (!/^We (find|decide)\b/.test(w.goal || '')) bad(`${slug} ${q}: goal "${w.goal}"`); else pass++;
      if (!(w.steps || []).length || !/^So\b/.test(w.steps[w.steps.length - 1])) bad(`${slug} ${q}: last step is not a So line`); else pass++;
      if (!w.why || /point to the part of the picture|the step that found/i.test(w.why)) bad(`${slug} ${q}: Why "${w.why}"`); else pass++;
    }
    const ctx = await b.newContext({ serviceWorkers: 'block', viewport: { width: 1366, height: 768 } }); await ctx.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; });
    const p = await ctx.newPage(); await p.route(/bundles\/.*\.z/, r => r.abort()); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 45000 });
    const res = await p.evaluate(async W => { const A = window.AwsajSteps, list = A.list().map(x => x.q), out = {};
      for (const q of Object.keys(W)) { if (!list.includes(q)) { out[q] = { off: 1 }; continue; }
        const ok = await A.open(q); const s = A.state(); out[q] = { ok: !!ok, src: s.source, goal: s.goal, why: s.why, last: (s.steps || [])[(s.steps || []).length - 1] }; A.close(); await new Promise(r => setTimeout(r, 20)); }
      return out; }, W);
    let on = 0;
    for (const [q, r] of Object.entries(res)) { if (r.off) continue; on++; const w = W[q];   // a problem with no Steps button yet (draft PR 69 tags it) is skipped
      if (!r.ok || r.src !== 'write') { bad(`${slug} ${q}: source ${r.src}`); continue; } pass++;
      if (r.goal !== w.goal) bad(`${slug} ${q}: goal shown "${r.goal}"`); else pass++;
      if (r.why !== 'Why? ' + w.why) bad(`${slug} ${q}: why shown "${r.why}"`); else pass++;
      if (r.last !== w.steps[w.steps.length - 1]) bad(`${slug} ${q}: last step shown "${r.last}"`); else pass++; }
    if (errs.length) bad(`${slug}: page errors ${errs.slice(0, 2).join(' | ')}`); else pass++;
    console.log(`  ${slug}: ${on} of ${Object.keys(W).length} problems open from Write it data`);
    await ctx.close();
  }
  await b.close(); console.log(`steps_write: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
