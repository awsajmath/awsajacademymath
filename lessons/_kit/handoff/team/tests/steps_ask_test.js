// steps_ask_test: the question written for one step of the Steps (lessons/_kit/steps_ask.py; "asks" in lessons/steps-write).
//   node lessons/_kit/handoff/team/tests/steps_ask_test.js PORT [HOW MANY LESSONS A GRADE, 2] [SEED, 1]
// Serve the repo root first: python3 -m http.server PORT. Reads steps-write itself, not the packed copy.
// Clicks through every problem with a question in those lessons:
// - the question shows alone in its card, before the words of its step, and the next press shows the step
// - every card is in view, the Guide asks the same question, and the last screen says why
// - no page errors
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const PORT = +(process.argv[2] || 8977), N = +(process.argv[3] || 2); let seed = +(process.argv[4] || 1);
const KIT = path.join(__dirname, '../../..'), rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
let pass = 0, fail = 0; const old = []; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const flat = t => String(t || '').replace(/[\s\u00a0/\u2044]+/g, '').toLowerCase();   // a fraction in a card is drawn: 5 over 6 reads "56"
(async () => {
  const jobs = [];
  for (const f of fs.readdirSync(path.join(KIT, 'steps_ask'))) { const D = JSON.parse(fs.readFileSync(path.join(KIT, 'steps_ask', f))), S = Object.keys(D);
    for (let i = 0; i < N && S.length; i++) { const s = S.splice(Math.floor(rnd() * S.length), 1)[0]; jobs.push([s, D[s]]); } }
  const b = await chromium.launch(); let done = 0;
  await Promise.all([1, 2, 3, 4].map(async () => { while (jobs.length) { const [s, qs] = jobs.pop();
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route(/^https?:\/\/(?!localhost|127)/, r => r.abort()); await p.route(/\/bundles\//, r => r.abort());
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajSteps && AwsajSteps.ready && window.AwsajAplus && AwsajAplus.ready && window.AwsajCPATypes, null, { timeout: 60000 }); await p.waitForTimeout(800);
    for (const [q, v] of Object.entries(qs)) {
      const at = `${s} ${q}`; await p.evaluate(q => AwsajSteps.open(q), q); await p.waitForTimeout(150); let seen = 0, other = 0, prev = null, last = null;
      for (let n = 0; n < 40; n++) {
        const x = await p.evaluate(() => { const S = AwsajSteps.state(); if (!S.open) return null; const B = document.querySelector('.ps-short'), L = B && B.querySelector('.ps-cards'), now = L && L.querySelector('.ps-cnow'), g = document.querySelector('#guideBody');
          return { ask: S.ask && S.ask.text, own: !!(S.ask && S.ask.own), card: now ? now.textContent : '', over: L ? L.scrollHeight - L.clientHeight : 0, know: !!(B && B.querySelector('.ps-know:not([hidden])')), why: !!(B && /why/i.test((B.querySelector('.ps-know') || {}).textContent || '')), guide: g ? g.textContent : '', end: /Done/.test((document.querySelector('.ps-stepnav .ps-nt') || {}).textContent || '') }; });
        if (!x) break; last = x;
        if (x.own) { seen++; ok(flat(x.card).includes(flat(v.ask)), `${at}: the card asks "${v.ask}" (${x.card})`); ok(!flat(x.card).includes(flat(v.step)) || flat(v.ask).includes(flat(v.step)), `${at}: the answer waits`); ok(flat(x.guide).includes(flat(v.ask)), `${at}: the Guide asks it`); ok(x.over <= 1, `${at}: every card in view while it asks (${x.over})`); }
        if (!x.own && (x.ask || /\?/.test(x.card))) other++;
        if (prev && prev.own) ok(!x.own, `${at}: the next press shows the step`);
        prev = x; if (x.end) break; await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(60);
      }
      if (!seen && other) old.push(at); else ok(seen === 1, `${at}: asks once (${seen})`);      // its step was written anew after the question: the Steps ask a question of their own
      ok(last && last.why, `${at}: says why at the end`); done++;
      await p.evaluate(() => AwsajSteps.close && AwsajSteps.close());
    }
    ok(!errs.length, `${s}: no page errors ${errs[0] || ''}`); await c.close();
  } }));
  if (old.length) console.log(`  their step has other words now, and a question of its own: ${old.join(', ')}`);
  await b.close(); console.log(`steps_ask: ${done} problems, ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
