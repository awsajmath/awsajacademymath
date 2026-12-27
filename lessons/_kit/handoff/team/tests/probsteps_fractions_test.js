// Fractions and decimals in the Steps and the Guide panel look like the slide (Tim, 10 Dec; lessons/player/probsteps.js,
// lessons/player/guide3.js):
// - a slide fraction (.sfrac) is never flattened ("1 1 4", "334"): the problem line, the goal, the steps and the answer
//   boxes stack it; a mixed number is its whole number beside a stacked fraction;
// - an improper fraction or mixed number answer shows both ways on the last step (16/5 = 3 1/5);
// - the Guide panel's SAY / ASK / LOOK FOR stack fractions too;
// - a decimal is never split ("2 . 48") or cut ("So 62 = 4 + 0.6 + 0.02" for 4.62); the SAY line reads it with its place
//   value ("4 and 62 hundredths"), the problem line and the steps keep its digits.
//   node lessons/_kit/handoff/team/tests/probsteps_fractions_test.js PORT
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const PORT = +(process.argv[2] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
// open a problem's Steps, go to the last step: its problem line, goal, steps, last step's stacked fractions, the Guide panel
async function run(b, slug, q) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */, p = await ctx.newPage();
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 });
  await wait(600);
  const opened = await p.evaluate(q => window.AwsajSteps.open(q), q); await wait(400);
  const M = opened ? (await p.evaluate(() => window.AwsajSteps.state())).total : 0;
  for (let k = 1; k < M; k++) { await p.evaluate(() => window.AwsajSteps.next()); await wait(120); }
  await wait(700);
  const r = await p.evaluate(async q => {
    const S = window.AwsajSteps, st = S.state(), L = document.querySelector('.ps-layer');
    const frs = sel => [...(L ? L.querySelectorAll(sel + ' .ps-fr') : [])].map(f => f.querySelector('.ps-fn').textContent + '/' + f.querySelector('.ps-fd').textContent);
    const g = await S.guide(q).catch(() => null), say = document.querySelector('#guide .g3-say');
    return { st, q: L ? L.querySelector('.ps-q').textContent : '', qFr: frs('.ps-q'), lastFr: frs('.ps-note.ps-last'),
      guide: g ? g.steps.map(s => s.say + ' | ' + s.ask).join(' || ') : '', say: say ? say.textContent : '',
      sayFr: say ? [...say.querySelectorAll('.g3fr')].map(f => f.querySelector('.g3fn').textContent + '/' + f.querySelector('.g3fd').textContent) : [] };
  }, q);
  await ctx.close(); r.opened = opened; return r;
}
(async () => {
  const b = await chromium.launch();
  // a mixed number times an integer: 2 1/5 × 3 = 6 3/5 (33/5), both ways on the last step and in the Guide panel
  let r = await run(b, 'g4-multiply-a-mixed-number-by-an-integer', 'ido-0');
  ok(r.opened && r.qFr.includes('1/5') && !/\b2 1 5\b|215/.test(r.q), `g4 mixed × integer ido-0: the problem line stacks 2 1/5 (${r.q} / ${r.qFr})`);
  ok(r.lastFr.includes('3/5') && r.lastFr.includes('33/5'), `g4 mixed × integer ido-0: the last step shows 33/5 = 6 3/5 stacked (${r.lastFr})`);
  ok(/6 3\/5/.test(r.guide) && /33\/5 = 6 3\/5/.test(r.guide) && !/\b635\b|6 3 5/.test(r.guide), `g4 mixed × integer ido-0: the Guide steps read 6 3/5 and 33/5 (${r.guide.slice(-160)})`);
  ok(r.sayFr.length > 0, `g4 mixed × integer ido-0: the Guide panel SAY stacks its fractions (${r.say})`);
  // a count in quarters: the answer 1 1/4 never "114"
  r = await run(b, 'g3-count-beyond-1', 'youdo-4');
  ok(r.opened && !/\b114\b/.test(r.st.steps.join(' ') + r.guide) && r.lastFr.includes('1/4'), `g3 count beyond 1 youdo-4: 1 1/4 stacked, never 114 (${r.st.steps.slice(-1)} / ${r.lastFr})`);
  // tenths and hundredths: 2/10 + 5/100, never "2 10 + 5 100"
  r = await run(b, 'g4-add-tenths-and-hundredths-rename-tenths-as-hundredths', 'wedo-0');
  ok(r.opened && r.qFr.includes('2/10') && !/2 10 \+/.test(r.st.goal), `g4 add tenths and hundredths wedo-0: 2/10 + 5/100 stacked (${r.st.goal} / ${r.qFr})`);
  // decimals: 4.62 whole in the goal and the So line; the SAY line reads it with place value words
  r = await run(b, 'g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form', 'wedo-1');
  ok(r.opened && /4\.62/.test(r.q) && /4\.62/.test(r.st.goal) && /So 4\.62 = 4 \+ 0\.6 \+ 0\.02/.test(r.st.steps.join(' ')) && !/So 62\b/.test(r.st.steps.join(' ')), `g5 decimals wedo-1: 4.62 stays whole (${r.st.goal} / ${r.st.steps.slice(-1)})`);
  ok(/4 and 62 hundredths = 4 \+ 6 tenths \+ 2 hundredths/.test(r.say) && !/4\.62/.test(r.say), `g5 decimals wedo-1: SAY reads 4.62 as 4 and 62 hundredths (${r.say})`);
  // a decimal is never split by its point: 2.48, 2.5
  r = await run(b, 'g3-compare-decimals', 'youdo-4');
  ok(r.opened && /2\.48/.test(r.q) && /2\.5\b/.test(r.q) && !/\d \. \d/.test(r.q + ' ' + r.st.goal), `g3 compare decimals youdo-4: 2.5 and 2.48 not split (${r.q} / ${r.st.goal})`);
  await b.close();
  console.log(`probsteps_fractions: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
