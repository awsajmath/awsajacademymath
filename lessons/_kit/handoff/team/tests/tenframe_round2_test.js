// Ten frame Show me, round 2 (Fable spec 12 Dec, /mnt/project-files/tools-audit/REDESIGN_SPEC_12DEC.md section 2):
// count, double, 1 more / 1 less, how many more make 5 or 10, the "boxes" typo, no plan for the rest, and the built
// + / − plans still landing on their answers. Each plan's last step must say the answer; the picture after the last
// step must show it.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/tenframe_round2_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [name, text, answers, sum (P.ex) or null, set-up, want: null (no plan) or { n steps, total counters after, answer, has: [words], eq, extra }]
const CASES = [
  // two colored parts in the words (design review 12 Dec): the parts in their colors, counted on
  ['count 6 (4 red and 2 yellow)', '4 red and 2 yellow. Count the counters.', [], null, { count: 6 }, { n: 3, total: 6, ans: 6, has: ['Count the red: 1, 2, 3, 4.', 'Count on the yellow: 5, 6.', 'There are 6.', 'Why? 4 and 2 make 6.', 'Class echo 4 and 2 make 6.'], eq: 'How many?', nums: 6, red: 4, yellow: 2 }],
  ['count 6 (no colors in the words)', 'Count the counters.', [], null, { count: 6 }, { n: 3, total: 6, ans: 6, has: ['The top row is full. That is 5.', 'Count on: 6.', 'There are 6.', '5 and 1 make 6.'], nums: 1 }],
  ['count: colors that do not add up', '4 red and 3 yellow. Count the counters.', [], null, { count: 6 }, { n: 3, total: 6, ans: 6, has: ['Count on: 6.'] }],
  ['count 5 (five frame)', 'How many counters? Circle the number. 456', [], null, { count: 5, five: true }, { n: 3, total: 5, ans: 5, has: ['Count: 1, 2, 3, 4, 5.', 'There are 5.'], nums: 5 }],
  ['count 8', 'Count the dots. How many?', [], null, { count: 8 }, { n: 3, total: 8, ans: 8, has: ['Count on: 6, 7, 8.', 'There are 8.', '5 and 3 make 8.'], nums: 3 }],
  ['count 13', 'Count the counters.', [], null, { count: 10, count2: 3 }, { n: 3, total: 13, ans: 13, has: ['A full frame is 10.', 'Count on: 11, 12, 13.', '10 and 3 make 13.'], nums: 3 }],
  ['count "seven ="', 'seven =', [], null, { count: 7 }, { n: 3, total: 7, ans: 7, has: ['There are 7.'] }],
  ['count: answer not on the picture', 'Count the counters.', [7], null, { count: 8 }, { says: ['5 and 2 make 7.'] }],
  ['count: "how many red"', 'How many counters are red?', [], null, { count: 4, count2: 3, frames: 1 }, null],
  ['double 6', 'Double 6 =', [], null, { count: 6, count2: 6, frames: 2 }, { n: 4, total: 12, ans: 12, has: ['Put in 6.', 'Double means 6 and 6 more.', 'Make a ten. Move 4.', '10 and 2 make 12. Double 6 is 12.', 'Double is the number 2 times.'], eq: 'Double', full: 0 }],
  ['double 4', 'Double 4 is', [], null, { count: 4, count2: 4 }, { n: 3, total: 8, ans: 8, has: ['4 and 4 make 8. Double 4 is 8.'] }],
  ['double 2 (draw)', '★Draw the same in the bottom row. Show double 2.2 dots drawn in the bottom row: double 2 is 4', [], null, { count: 2, count2: 2 }, { n: 3, total: 4, ans: 4, has: ['Double 2 is 4.'] }],
  ['double: no number', 'Extra PracticeDoubles to 10 (find a double) ★★★ Circle 2 cards that make a double.', [5, 5, 10], null, { count: 5, count2: 5 }, { says: ['So 5 + 5 = 10.'] }],
  ['double: wrong answer', 'Double 6 =', [10], null, { count: 6, count2: 6, frames: 2 }, null],
  ['1 less than 17', '1 less than 17 is', [], null, { count: 10, count2: 7 }, { n: 3, total: 16, ans: 16, gone: 1, has: ['Here is 17.', '1 less: take 1 away.', '1 less than 17 is 16.'], eq: '1 less than' }],
  ['7 counters. 1 more.', '7 counters. 1 more. Circle how many. 678 8', [], null, { count: 7, count2: 1 }, { n: 3, total: 8, ans: 8, ring: 1, has: ['Here is 7.', '1 more: put in 1 counter.', '1 more than 7 is 8.'] }],
  ['1 more than 1', 'Extra Practice1 more ★ Circle 1 more than 1. 12345678', [2], null, { count: 1 }, { n: 3, total: 2, ans: 2, ring: 1, has: ['1 more than 1 is 2.'] }],
  ['1 less and 1 more than 15', 'Extra Practice1 more and 1 less ★★ Write 1 less and 1 more than 15. 1 lessNumber151 more', [14, 16], null, { count: 15, frames: 2 }, { n: 5, total: 16, ans: 16, ring: 1, has: ['1 less than 15 is 14.', 'Back to 15. 1 more: put in 1 counter.', '1 more than 15 is 16.'] }],
  ['1 more: not on the picture', '1 more than 12 is', [], null, { count: 5 }, { says: ['1 more than 12 is 13.'] }],
  ['more to make 10', '7 counters. How many more make 10?', [], null, { count: 7, frames: 1 }, { n: 3, total: 10, ans: 3, has: ['Fill the frame. That makes 10.', 'Count the green: 1, 2, 3.'], eq: '?' }],
  ['more to make 5 (five frame)', '3 counters. Find how many more make 5.', [], null, { count: 3 }, { n: 3, total: 5, ans: 2, five: true, has: ['Fill the frame. That makes 5.', 'So 3 + 2 = 5.'] }],
  ['more to make 10 (gaps)', 'We DoBonds to 10 (2 parts) Count the gaps. How many more make 10?', [4, 6, 4, 10], null, { count: 6 }, { n: 3, total: 10, ans: 4 }],
  ['more to make: words and picture differ', '5 counters. How many more make 10?', [], null, { count: 7 }, null],
  ['no plan: represent', 'We DoRepresent 6, 7 and 8 Show the dots on the ten frame.', [8, 5, 3], null, { count: 8 }, null],
  ['no plan: circle the frames', 'We DoUnderstand 20 Circle the ten frames that show 20. AB', [], null, { count: 10, count2: 8, frames: 2 }, null],
  ['built: 7 + 3', '7 + 3 =', [], { a: 7, op: '+', b: 3, r: null }, { count: 7, count2: 3, frames: 1 }, { n: 3, total: 10, ans: 10 }],
  ['built: 12 − 5', '12 − 5 =', [], { a: 12, op: '-', b: 5, r: null }, { count: 10, count2: 2 }, { n: 5, total: 7, ans: 7 }],
  ['built: 7 − 3', '7 apples. Cross out 3. 7 − 3 =', [], { a: 7, op: '-', b: 3, r: null }, { count: 7 }, { n: 3, total: 4, ans: 4 }],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g1-subtraction-crossing-10/index.html`).catch(() => {});
  if (!(await p.evaluate(() => !!(window.AwsajTK && window.AwsajTK.defs)).catch(() => false))) await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.tenframe, null, { timeout: 25000 });
  for (const [name, text, ans, ex, cfg, want] of CASES) {
    const r = await p.evaluate(([text, ans, ex, cfg]) => {
      const d = window.AwsajTK.defs.tenframe, S0 = d.init(Object.assign({ k: 'tenframe' }, cfg)); S0.col = {};
      const plan = d.demo({ start: JSON.stringify(S0), s: S0, def: d, key: d.key, loaded: Object.assign({ k: 'tenframe' }, cfg) }, { text, ans, ex });
      if (!plan) return null;
      const T = x => x.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,:])/g, '$1').trim();
      const S = JSON.parse(JSON.stringify(S0)), ansIn = [];
      plan.steps.forEach((st, i) => { st.run(S); ansIn.push(/class="dm-a"/.test(st.say) ? i : -1); });
      const last = plan.steps[plan.steps.length - 1].say;
      return { n: plan.steps.length, total: S.f.filter(Boolean).length, five: !!S.five, full0: S.f.slice(0, 10).every(Boolean),
        red: S.f.filter(x => x === 1).length, yellow: S.f.filter(x => x === 2).length, gone: Object.keys(S.gone || {}).length, ring: Object.keys(S.ring || {}).length, nums: Object.keys(S.num || {}).length,
        words: plan.steps.map(s => T(s.say)), last: T(last), lastBlue: (last.match(/class="dm-a">([^<]*)</g) || []).map(x => x.replace(/.*>/, '').replace('<', '')),
        why: /dm-why-t/.test(last) && /dm-echo-t/.test(last), eq0: plan.eq ? T(plan.eq(false)) : '', eqDone: plan.eq ? T(plan.eq(true)) : '',
        firstBlue: ansIn.find(i => i >= 0) };
    }, [text, ans, ex, cfg]);
    if (!want) { ok(!r, `${name}: no plan (got ${r && JSON.stringify(r.words)})`); continue; }
    ok(r, `${name}: Show me has a plan`); if (!r) continue;
    if (want.says) { want.says.forEach(w => ok(r.words.some(x => x.includes(w)), `${name}: a step says "${w}" (${JSON.stringify(r.words)})`)); continue; }      // plans of 26 Dec for problems that had none
    ok(r.n === want.n, `${name}: ${r.n} steps (want ${want.n}) ${JSON.stringify(r.words)}`);
    ok(r.n >= 3 && r.n <= 5, `${name}: 3 to 5 steps`);
    ok(r.total === want.total, `${name}: ${r.total} counters at the end (want ${want.total})`);
    ok(r.lastBlue.includes(String(want.ans)), `${name}: the last step says the answer ${want.ans} in blue ("${r.last}")`);
    ok(r.why, `${name}: Why and Class echo on the last step`);
    ok(!new RegExp(`(^|\\D)${want.ans}(\\D|$)`).test(r.eq0), `${name}: the answer is not in the equation before the end ("${r.eq0}")`);
    ok(new RegExp(`(^|\\D)${want.ans}(\\D|$)`).test(r.eqDone), `${name}: the equation shows the answer at the end ("${r.eqDone}")`);
    if (want.eq && want.eq !== '?') ok(r.eq0.includes(want.eq), `${name}: equation "${r.eq0}" has "${want.eq}"`);
    (want.has || []).forEach(h => ok(r.words.some(w => w.includes(h)), `${name}: a step says "${h}" (${JSON.stringify(r.words)})`));
    if (want.nums != null) ok(r.nums === want.nums, `${name}: ${r.nums} counters numbered (want ${want.nums})`);
    if (want.red != null) ok(r.red === want.red && r.yellow === want.yellow, `${name}: ${r.red} red and ${r.yellow} yellow (want ${want.red} and ${want.yellow})`);
    if (want.gone != null) ok(r.gone === want.gone, `${name}: ${r.gone} crossed out (want ${want.gone})`);
    if (want.ring != null) ok(r.ring === want.ring, `${name}: ${r.ring} blue ring (want ${want.ring})`);
    if (want.five) ok(r.five, `${name}: a five frame`);
    if (want.full != null) ok(r.full0, `${name}: the first frame is full (made a ten)`);
    ok(r.words.every(w => !/boxs/.test(w)), `${name}: no "boxs"`);
  }
  // the "boxes" typo in the tool's own Show steps (free play, nothing loaded): "4 empty boxes"
  const t = await p.evaluate(() => { const d = window.AwsajTK.defs.tenframe, s = d.init({ k: 'tenframe', count: 6 }); s.col = {}; return (d.steps({ s, loaded: null }) || []).map(x => x.say); });
  ok(t.some(x => /4 empty boxes/.test(x)) && !t.some(x => /boxs/.test(x)), `Show steps says "4 empty boxes" (${JSON.stringify(t)})`);
  const t1 = await p.evaluate(() => { const d = window.AwsajTK.defs.tenframe, s = d.init({ k: 'tenframe', count: 9 }); s.col = {}; return (d.steps({ s, loaded: null }) || []).map(x => x.say); });
  ok(t1.some(x => /1 empty box:/.test(x)), `Show steps says "1 empty box" (${JSON.stringify(t1)})`);
  // a loaded problem with no plan: no counting steps of the tool's own
  const t2 = await p.evaluate(() => { const d = window.AwsajTK.defs.tenframe, s = d.init({ k: 'tenframe', count: 8 }); s.col = {}; return (d.steps({ s, loaded: { k: 'tenframe', count: 8 }, dplan: null }) || []).length; });
  ok(t2 === 0, `loaded with no plan: no Show steps of its own (${t2})`);
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
