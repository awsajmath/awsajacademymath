// Share and group Show me, round 2 (design spec 12 Dec, section 4): multiply (groups of), fraction of an amount (half,
// quarter, third, 3/4 of 8), missing factor (4 × ? = 24), count in 2s / 5s / 10s, and the limit rule (at most 12 plates and
// 12 on a plate for the groups-of plans; past what the tool can draw Load keeps the problem's numbers: 43 × 3 is never
// 3 groups of 40). The ÷ plan built on 11 Dec stays as it was.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/equalgroups_round2_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// { t: text, ans: [answers], ex, exA, cfg, g: grade, n: steps (0 = no plan), last: words the last step says,
//   eq: words the equation has, plates: counters on each plate at the end, total: counters at the end, out: plates outlined }
const CASES = [
  { t: '3 groups of 2 =', ans: [6], cfg: { groups: 3, each: 2, total: 6 }, n: 3, last: ['4 + 2 = 6.', '3 groups of 2 make 6.'], mid: 'Count in 2s: 2, 4, ?', eq: ['groups of'], total: 6, hideT: true },
  { t: '8 × 2 =', ans: [16], ex: { a: 8, op: '*', b: 2, r: null }, cfg: { groups: 8, each: 2, total: 16 }, n: 3, last: ['8 × 2 = 16.', '8 groups of 2 make 16.'], mid: 'Count in 2s: 2, 4, 6, 8, 10, 12, 14, ?', noLast: ['added'], total: 16, hideT: true },
  { t: '10 × 6 =', ans: [60], ex: { a: 10, op: '*', b: 6, r: null }, cfg: { groups: 6, each: 10, total: '?', answer: 60 }, n: 3, last: ['50 + 10 = 60.', '10 × 6 = 60.'], total: 60 },
  { t: '3 rows of 4 dots: 3 × 4 =', ans: [12], ex: { a: 3, op: '*', b: 4, r: null }, cfg: { groups: 3, each: 4, total: '?', answer: 12 }, n: 3, last: ['3 × 4 = 12.', '3 groups of 4 make 12.'], total: 12 },
  { t: '4 groups of 4 =', ans: [16], g: 'K', cfg: { groups: 4, each: 4, total: 16 }, n: 3, last: ['12 + 4 = 16.', '4 groups of 4 make 16.'], noLast: ['×'], eq: ['groups of'], total: 16 },
  // the limit rule
  { t: '43 × 3 =', ans: [129], ex: { a: 43, op: '*', b: 3, r: null }, cfg: { groups: 3, each: 43, total: '?', answer: 129 }, n: 4, last: ['120 + 9 = 129.', '43 × 3 = 129.'], mid: 'Split 43 into 40 and 3.', big: [3, 43, 129] },
  { t: '13 × 12 =', ans: [156], ex: { a: 13, op: '*', b: 12, r: null }, cfg: { groups: 13, each: 12, total: '?', answer: 156 }, n: 3, last: ['13 × 12 = 156.'] },
  { t: '6 × 15 =', ans: [90], ex: { a: 6, op: '*', b: 15, r: null }, cfg: { groups: 6, each: 15, total: '?', answer: 90 }, n: 4, last: ['60 + 30 = 90.', '6 × 15 = 90.'], mid: 'Split 15 into 10 and 5.' },
  { t: '102 groups of 18', ans: [], cfg: { groups: 102, each: 18, total: 1840, remainder: 4 }, n: 0, big: [102, 18, 1840] },
  // fraction of an amount
  { t: 'Half of 14 =', ans: [7], cfg: { groups: 2, each: 7, total: 14 }, n: 3, last: ['7 on each plate.', 'Half of 14 is 7.', '7 + 7 = 14.'], first: 'Half means 2 equal groups.', eq: ['1/2', 'of'], plates: 7 },
  { t: 'Find half of 20 counters. Half of 20 is .', ans: [], cfg: { groups: 2, each: 10, total: 20, item: 'counters' }, n: 3, last: ['Half of 20 is 10.'], plates: 10 },
  { t: 'Find 1/4 of 20.', ans: [5], cfg: { groups: 4, each: 5 }, n: 3, last: ['1/4 of 20 is 5.', '5 + 5 + 5 + 5 = 20.'], eq: ['1/4'], plates: 5 },
  { t: 'What is a quarter of 12?', ans: [3], cfg: { groups: 4, each: 3, total: 12 }, n: 3, last: ['A quarter of 12 is 3.'], first: 'A quarter means 4 equal groups.', plates: 3 },
  { t: 'Find a third of 9.', ans: [3], cfg: { groups: 3, each: 3, total: 9 }, n: 3, last: ['A third of 9 is 3.'], plates: 3 },
  { t: '3/4 of 8 =', ans: [6], cfg: { groups: 4, each: 2, total: 8 }, n: 4, last: ['3 plates: 2 + 2 + 2 = 6.', '3/4 of 8 is 6.'], eq: ['3/4'], plates: 2, out: 3 },
  { t: 'Half of 10 =', ans: [6], cfg: { groups: 2, each: 5, total: 10 }, n: 0 },          // an answer that is not the half: no plan
  // missing factor
  { t: '4 × □ = 24', ans: [6], ex: { a: 4, op: '*', b: null, r: 24, miss: 'b' }, cfg: { groups: 4, each: 6, total: 24 }, n: 4, last: ['6 on each plate.', '4 × 6 = 24.'], plates: 6 },
  { t: '□ × 2 = 14', ans: [7], exA: { a: null, op: '*', b: 2, r: 14, miss: 'a' }, cfg: { groups: 2, each: 7, total: 14 }, n: 4, last: ['7 × 2 = 14.'], plates: 7 },
  { t: 'The answer is 12. Write a multiplication. ___ × = 12', ans: [], cfg: { groups: 2, each: 6, total: 12 }, n: 3, last: ['3 × 4 = 12.', 'Other pairs work too.'] },
  // count in 2s, 5s, 10s
  { t: 'Count in 5s.', ans: [15], cfg: { groups: 3, each: 5, total: 15 }, n: 3, last: ['10 + 5 = 15.', 'Count in 5s to 15.'], total: 15 },
  { t: 'Count in 10s: 50, 60,', ans: [70], cfg: { groups: 7, each: 10, total: '?', answer: 70 }, n: 3, last: ['60 + 10 = 70.', 'Count in 10s to 70.'], total: 70 },
  { t: 'Count in 2s. 2, 4, 6,', ans: [8], cfg: { groups: 4, each: 2, total: 8 }, n: 3, last: ['6 + 2 = 8.', 'Count in 2s to 8.'], total: 8 },
  { t: 'Count in 2s, 5s and 10s. Count the rods in 10s.', ans: [], cfg: { groups: 6, each: 10, total: 60 }, n: 3, last: ['6 groups of 10 make 60.', '6 × 10 = 60.'], total: 60 },
  { t: 'Count in 2s.', ans: [], cfg: { groups: 3, each: 5, total: 15 }, n: 3, last: ['3 groups of 5 make 15.'] },
  { t: 'Count the groups of 2. Circle the number.', ans: [], cfg: { groups: 3, each: 2, total: 6 }, n: 3, last: ['3 groups of 2 make 6.'] },
  { t: 'Circle all the pictures with equal groups.', ans: [], cfg: { groups: 3, each: 4, total: 12 }, n: 3, last: ['3 groups of 4 make 12.'] },
  // the ÷ plan (built 11 Dec) as it was
  { t: '20 ÷ 2 =', ans: [10], ex: { a: 20, op: '/', b: 2, r: null }, cfg: { groups: 2, each: 10 }, n: 4, last: ['10 on each plate.', '20 ÷ 2 = 10.'], plates: 10 },
  { t: 'Find 26 ÷ 4.', ans: [6, 2], ex: { a: 26, op: '/', b: 4, r: null }, cfg: { groups: 6, each: 4 }, n: 5, last: ['6 r 2'], plates: 6 },
  { t: 'What if there are 3 plates? Share the dates.', ans: [], g: 'PK', cfg: { groups: 3, each: 3, total: 9, item: 'dates' }, n: 4, last: ['9 shared by 3 = 3.'], plates: 3 },
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.equalgroups, null, { timeout: 25000 });
  for (const C of CASES) {
    const r = await p.evaluate(C => {
      const d = window.AwsajTK.defs.equalgroups, L = window.LESSON = window.LESSON || {}, g0 = L.grade; L.grade = C.g || 'G3';
      try {
        const P = { text: C.t, ans: C.ans, ex: C.ex || null, exA: C.exA || null, gives: [] };
        let cfg = Object.assign({ k: 'equalgroups' }, C.cfg);
        if (P.ex && d.fromSum) { const c2 = d.fromSum(Object.assign({}, cfg), P.ex); if (c2) cfg = Object.assign({ k: 'equalgroups' }, c2); }
        if (d.fromProb) { const c3 = d.fromProb(Object.assign({}, cfg), P); if (c3) cfg = Object.assign({ k: 'equalgroups' }, c3); }
        const S0 = d.init(cfg); S0.col = {}; S0.ink = [];
        const ctx0 = { s: S0, shown: k => !!S0.rev[k] };
        const out = { big: S0.big ? [S0.G, S0.E, S0.bigT] : null, hidT: !(S0.rev || {}).t, read: d.read(ctx0).map(x => x.val) };
        const plan = d.demo({ start: JSON.stringify(S0), s: S0, def: d, key: d.key, loaded: cfg }, P);
        // a loaded problem with no plan: no general steps of the tool's own, no Show answer
        if (!plan) return Object.assign(out, { own: S0.big ? 0 : d.steps({ s: S0, loaded: cfg, dplan: null, shown: k => !!S0.rev[k] }).length, hasAns: d.hasAnswer({ s: S0, loaded: cfg, dplan: null }) });
        const S = JSON.parse(JSON.stringify(S0)), says = [], aAt = []; let own = true;
        // pile: the "Left over" column is drawn at that step; np: counters in it
        const pile = [], np = [];
        plan.steps.forEach(st => { st.run(S); if (S.work || S.D) own = false; says.push(st.say); aAt.push(!!S.dmA); pile.push(!d.lay(S).noPile); np.push(d.pileOf(S).length); });
        const tx = h => h.replace(/<br>/g, ' ').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ');
        const cnt = Array.from({ length: S.G }, (_, k) => S.items.filter(it => it.g === k).length);
        return Object.assign(out, { n: plan.steps.length, says: says.map(tx), raw: says, aAt, ownPic: own, eq0: tx(plan.eq(false)), eq1: tx(plan.eq(true)), eqRaw0: plan.eq(false),
          cnt, total: S.items.length, out: S.dmOut || 0, tags: says[says.length - 1], pile, np });
      } finally { L.grade = g0; }
    }, C);
    const id = C.t;
    if (C.big) {
      ok(r.big && r.big.join() === C.big.join(), `${id}: Load keeps the numbers ${C.big} (got ${r.big})`);
      ok(!r.read.includes('40') && !r.read.includes('120'), `${id}: no cut numbers in the readings (${r.read})`);
    }
    if (!C.n) { ok(!r.n, `${id}: no plan (got ${r.n} steps: ${(r.says || []).join(' | ')})`); ok(!r.own, `${id}: no general steps of the tool's own (${r.own})`); ok(r.hasAns === false, `${id}: no Show answer with no plan`); continue; }
    ok(r.n === C.n, `${id}: ${r.n} steps (want ${C.n}): ${(r.says || []).join(' | ')}`); if (!r.n) continue;
    const last = r.says[r.n - 1];
    (C.last || []).forEach(w => ok(last.includes(w), `${id}: the last step says "${w}" ("${last}")`));
    (C.noLast || []).forEach(w => ok(!last.includes(w), `${id}: the last step does not say "${w}" ("${last}")`));
    if (C.first) ok(r.says[0] === C.first, `${id}: step 1 is "${C.first}" ("${r.says[0]}")`);
    if (C.mid) ok(r.says.includes(C.mid), `${id}: a step says "${C.mid}"`);
    ok(/dm-why-t/.test(r.tags) && /dm-echo-t/.test(r.tags), `${id}: the last step has Why and Class echo`);
    ok(/dm-a/.test(r.raw[r.n - 1]), `${id}: the answer is blue on the last step`);
    // the answer is not on the picture or in the step words before the step that finds it (the count step for groups of)
    const firstA = r.raw.findIndex(x => /dm-a/.test(x)), firstPic = r.aAt.indexOf(true);
    ok(firstA >= r.n - 2 && (firstPic === -1 || firstPic >= firstA), `${id}: the answer first shows at step ${firstA + 1} (picture ${firstPic + 1}) of ${r.n}`);
    ok(/eq-box/.test(r.eqRaw0), `${id}: the equation's answer box is empty before the end ("${r.eq0}")`);
    (C.eq || []).forEach(w => ok(r.eq1.includes(w), `${id}: the equation has "${w}" ("${r.eq1}")`));
    if (C.plates != null) ok(r.cnt.every(x => x === C.plates), `${id}: ${C.plates} on each plate at the end (${r.cnt})`);
    if (C.total != null) ok(r.total === C.total, `${id}: ${C.total} counters at the end (${r.total})`);
    if (C.out) ok(r.out === C.out, `${id}: ${C.out} plates outlined blue (${r.out})`);
    if (C.hideT) ok(r.hidT, `${id}: Load hides the total (the answer)`);
    // the "Left over" column only at a step with counters to share in it, or the remainder (design review 12 Dec)
    // (steps with a picture of their own, S.D or S.work, 26 Dec, do not draw the plates)
    if (r.ownPic) r.pile.forEach((on, i) => ok(on === (r.np[i] > 0), `${id}: step ${i + 1} ${on ? 'draws' : 'leaves out'} the Left over column with ${r.np[i]} counters in it`));
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
