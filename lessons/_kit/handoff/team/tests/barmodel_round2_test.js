// Bar model Show me, round 2 (REDESIGN_SPEC_12DEC section 3): compare 2 bars (the gap, which is longer, the two-step story,
// never NaN), equal groups with the total unknown, group (how many parts), part-whole and share set-ups with no stored
// answer (the answer worked out), and no plan for algebra pairs and set-ups that do not fit. Each case runs the player's
// own load path for the set-up (hideAnswer when the problem has an answer, then fromProb) and the tool's demo.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/barmodel_round2_test.js PORT
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [name, text, answers, cfg, expected step words (exact, tags stripped) or null (no plan), sum (P.ex)]
const CASES = [
  ['compare, numbers as names', '40 − 15 =', [25], { mode: 'compare', bars: [{ label: '40', value: 40 }, { label: '15', value: 15 }], diff: '?', answer: 25 },
    ['The long bar is 40. The short bar is 15.', 'Line them up. The gap is the difference.', '40 − 15 = 25. The gap is 25. Why? 15 + 25 = 40. Class echo 40 is 25 more than 15.']],
  ['compare, named bars (spec words)', 'Bar A is 6. Bar B is 10. How big is the gap?', [4], { mode: 'compare', bars: [{ label: 'Bar A', value: 6 }, { label: 'Bar B', value: 10 }], diff: '?' },
    ['Bar B is 10. Bar A is 6.', 'Line them up. The gap is the difference.', '10 − 6 = 4. The gap is 4. Why? 6 + 4 = 10. Class echo 10 is 4 more than 6.']],
  ['compare, no stored answer', 'How many more is 13 than 8?', [], { mode: 'compare', bars: [{ label: '13', value: 13 }, { label: '8', value: 8 }], diff: '?' },
    ['The long bar is 13. The short bar is 8.', 'Line them up. The gap is the difference.', '13 − 8 = 5. The gap is 5. Why? 8 + 5 = 13. Class echo 13 is 5 more than 8.']],
  ['compare, which is longer', 'Mo has 215 cm of ribbon. Amir has 345 cm. Which ribbon is longer?', [], { mode: 'compare', bars: [{ label: 'Mo', value: 215 }, { label: 'Amir', value: 345 }], diff: '?' },
    ['Amir is 345. Mo is 215.', 'Amir is longer. Why? 345 is more than 215. Class echo Amir is longer than Mo.']],
  ['two-step story, fewer + altogether (no NaN)', 'Huda scores 1,353 points. Ali scores 230 points fewer than Huda. How many points do they score altogether?', [],
    { mode: 'compare', bars: [{ label: 'Huda', value: 1353 }, { label: 'Ali', value: 1123 }], diff: '?' },
    ['Huda has 1,353.', 'Ali has 230 fewer: 1,353 − 230 = 1,123.', 'In all: 1,353 + 1,123 = 2,476. Why? The two bars together: Huda 1,353 and Ali 1,123. Class echo Huda and Ali have 2,476 in all.'], null,
    // the top line is the story in three chips (design review 12 Dec), not "1,353 + ( 1,353 − 230 ) ="
    ['Huda 1,353 · Ali 230 fewer · In all', 'Huda 1,353 · Ali 230 fewer · In all 2,476']],
  ['two-step story, more + in all (spec)', 'Ben has 24 stickers. Sam has 13 more stickers than Ben. How many stickers do they have in all?', [61],
    { mode: 'compare', bars: [{ label: 'Ben', value: 24 }, { label: 'Sam', value: '?' }], diff: '?' },
    ['Ben has 24.', 'Sam has 13 more: 24 + 13 = 37.', 'In all: 24 + 37 = 61. Why? The two bars together: Ben 24 and Sam 37. Class echo Ben and Sam have 61 in all.'], null,
    ['Ben 24 · Sam 13 more · In all', 'Ben 24 · Sam 13 more · In all 61']],
  ['compare, nothing to work out: no plan, no NaN', 'Compare the bars.', [], { mode: 'compare', bars: [{ label: 'A', value: '?' }, { label: 'B', value: '?' }], diff: '?' }, null],
  ['equal groups 3 × 12 (spec)', '3 × 12 =', [36], { mode: 'equal', groups: 3, each: 12, total: '?' },
    ['3 equal parts. Each part is 12.', 'Count in 12s: 12, 24, 36.', '3 × 12 = 36. Why? 12 + 12 + 12 = 36. Class echo 3 twelves are 36.']],
  ['equal groups, more than 6 parts', '8 × 9 =', [72], { mode: 'equal', groups: 8, each: 9, total: '?' },
    ['8 equal parts. Each part is 9.', 'Count in 9s: 9, 18, ... 72.', '8 × 9 = 72. Why? 8 groups of 9 make 72. Class echo 8 nines are 72.']],
  ['equal groups, the problem order (30 × 4)', '30 × 4 =', [120], { mode: 'equal', groups: 4, each: 30, total: '?', answer: 120 },
    ['4 equal parts. Each part is 30.', 'Count in 30s: 30, 60, 90, 120.', '30 × 4 = 120. Why? 30 + 30 + 30 + 30 = 120. Class echo 4 thirties are 120.'], { a: 30, op: '*', b: 4 }],
  ['equal groups, 3 kg in g', '3 kg = g', [3000], { mode: 'equal', groups: 3, each: 1000, total: '?', answer: 3000, unit: 'g' },
    ['3 equal parts. Each part is 1,000 g.', 'Count in 1,000s: 1,000, 2,000, 3,000.', '3 × 1,000 = 3,000. Why? 1,000 + 1,000 + 1,000 = 3,000. Class echo 3 groups of 1,000 g are 3,000 g.']],
  ['equal groups, share "1/3 of an amount is 20" (whole worked out)', '1/3 of an amount is 20. Find the whole. The whole is', [], { mode: 'share', total: 60, groups: 3, each: 20 },
    ['3 equal parts. Each part is 20.', 'Count in 20s: 20, 40, 60.', '3 × 20 = 60. Why? 20 + 20 + 20 = 60. Class echo 3 twenties are 60.']],
  ['group, no stored answer', 'How many groups of 3 can be made from 30? 30 ÷ 3 =', [], { mode: 'group', total: 30, each: 3, groups: 10 },
    ['The whole is 30. Each part is 3.', 'Count parts of 3 until we reach 30: 3, 6, ... 30.', '10 parts. 30 ÷ 3 = 10. Why? 10 × 3 = 30. Class echo There are 10 threes in 30.'], null, null, { grow: 10 }],
  ['group 27 ÷ 9 (spec)', '27 ÷ 9 =', [3], { mode: 'group', total: 27, each: 9, groups: '?' },
    ['The whole is 27. Each part is 9.', 'Count parts of 9 until we reach 27: 9, 18, 27.', '3 parts. 27 ÷ 9 = 3. Why? 3 × 9 = 27. Class echo There are 3 nines in 27.']],
  ['part-whole, whole worked out (spec)', 'The parts are 8, 6, 4 and 3. Find the whole.', [], { mode: 'partwhole', whole: 21, parts: [8, 6, 4, 3] },
    ['The parts are 8, 6, 4 and 3.', 'Add the parts: 8 + 6 + 4 + 3.', 'The whole is 21. Why? The parts make the whole: 8 + 6 + 4 + 3 = 21. Class echo 8, 6, 4 and 3 make 21.']],
  ['part-whole, missing part worked out', '8 = 3 +', [], { mode: 'partwhole', whole: 8, parts: [3, 5] },
    ['The whole is 8.', 'One part is 3.', 'Find the missing part: 8 − 3.', 'So 8 − 3 = 5. Why? The parts make the whole: 3 + 5 = 8. Class echo 3 and 5 make 8.']],
  ['share, no stored answer', '96 ÷ 4 =', [], { mode: 'share', total: 96, groups: 4, each: 24 },
    ['The whole is 96.', 'Cut the bar into 4 equal shares. Each share is the same.', 'Find one share: 96 ÷ 4.', 'So 96 ÷ 4 = 24. Why? 4 equal shares of 24 make the whole: 4 × 24 = 96. Class echo There are 4 groups of 24 in 96.']],
  ['equal groups, each unknown (3x = 21)', 'Solve 3x = 21. x =', [], { mode: 'equal', groups: 3, each: '?', total: 21 },
    ['The whole is 21.', 'Cut the bar into 3 equal groups. Each group is the same.', 'Find one group: 21 ÷ 3.', 'So 21 ÷ 3 = 7. Why? 3 equal groups of 7 make the whole: 3 × 7 = 21. Class echo There are 3 sevens in 21.']],
  ['cookies (the set-up answers a different question): no plan', 'Recipes 6 cookies use 60 g chocolate chips. Amir has 240 g. Find the greatest number of cookies. ___ cookies', [], { mode: 'group', total: 240, each: 60, groups: '?', answer: 4 }, null],
  ['algebra pairs: no plan', '3a + b = 12. Find every pair of whole numbers that works.', [], { mode: 'partwhole', whole: 12, parts: [2, 2, 2, 6] }, null],
  ['algebra pairs with a "?": no plan', 'a + b = 10. Find all the pairs.', [7], { mode: 'partwhole', whole: 10, parts: [3, '?'] }, null],
  ['factor set-up that does not add up (7 × 4 is not 30): no plan', 'Is 4 a factor of 30?', [], { mode: 'equal', groups: 7, each: 4, total: 30 }, null],
  ['a split with nothing to find (43 into 40 and 3, ÷ 10): no plan', 'Dexter finds 43 ÷ 10. He splits 43 into 40 and 3. Complete.', [], { mode: 'partwhole', whole: 43, parts: [40, 3] }, null],
  ['regression: part-whole 425 + 238', 'A school has 425 books. It buys 238 more. Find how many books it has now.', [663], { mode: 'partwhole', whole: '?', parts: [425, 238], answer: 663 },
    ['One part is 425.', 'The other part is 238.', 'Add the parts: 425 + 238.', 'The whole is 663. Why? The parts make the whole: 425 + 238 = 663. Class echo 425 and 238 make 663.']],
  ['regression: share 1,000 ÷ 10', '1,000 ÷ 10 =', [100], { mode: 'share', total: 1000, groups: 10, each: '?', answer: 100 },
    ['The whole is 1,000.', 'Cut the bar into 10 equal shares. Each share is the same.', 'Find one share: 1,000 ÷ 10.', 'So 1,000 ÷ 10 = 100. Why? 10 equal shares of 100 make the whole: 10 × 100 = 1,000. Class echo There are 10 hundreds in 1,000.']],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.barmodel, null, { timeout: 25000 });
  for (const [name, text, ans, cfg, want, ex, eqWant, more] of CASES) {
    const r = await p.evaluate(([text, ans, cfg, ex]) => {
      const d = window.AwsajTK.defs.barmodel, P = { text, ans, ex: ex || null };
      // the player's load: the answer hidden (when the problem has one and does not give it), then fromProb
      let c = Object.assign({ k: 'barmodel' }, JSON.parse(JSON.stringify(cfg)));
      if (ans.length) { const gives = (text.match(/\d[\d,]*(?:\.\d+)?/g) || []).map(x => +x.replace(/,/g, '')); c = d.hideAnswer(c, { hit: v => ans.some(a => Math.abs(a - v) < 1e-9) && !gives.some(g => Math.abs(g - v) < 1e-9) }) || c; }
      const c3 = d.fromProb(Object.assign({}, c), P); if (c3) c = Object.assign({ k: 'barmodel' }, c3);
      const S0 = d.init(c, {}); S0.rev = S0.rev || {}; S0.col = {}; S0.ink = [];
      const plan = d.demo({ start: JSON.stringify(S0), loaded: c }, P);
      let oldSteps = []; try { oldSteps = (d.steps({ s: S0 }) || []).map(s => s.say); } catch (e) { oldSteps = ['ERR ' + e]; }
      const eqOf = done => { const x = document.createElement('div'); x.innerHTML = plan.eq(done); return x.textContent.replace(/\s+/g, ' ').trim(); };
      if (!plan) return { none: true, oldSteps };
      const says = plan.steps.map(s => { const x = document.createElement('div'); x.innerHTML = s.say.replace(/<br\s*\/?>/gi, ' ').replace(/<span class="dm-(whyl|echo)"/g, ' $&'); return x.textContent.replace(/\s+/g, ' ').replace(/\?(?=\S)/, '? ').trim(); });
      // each step's run applies from the loaded state without error (the picture of every step)
      let runErr = ''; const S = JSON.parse(JSON.stringify(S0)); plan.steps.forEach((s, i) => { try { if (s.run) s.run(S); } catch (e) { runErr = `step ${i + 1}: ${e}`; } });
      // the group count (design review 12 Dec): the parts are not all drawn before they are counted; they appear one by one
      let grow = null; const st2 = plan.steps[1];
      if (st2 && st2.anim) { const box = document.createElement('div'); box.innerHTML = '<svg>' + Array.from({ length: 10 }, (_, k) => `<g data-p="e${k}"><rect/></g>`).join('') + '</svg>';
        const h = st2.anim({ v: { box } }), hid = () => [...box.querySelectorAll('g')].filter(g => g.style.visibility === 'hidden').length;
        grow = { at0: hid(), h }; window.__bmGrow = { box, hid, h }; }
      return { says, eq0: eqOf(false), eq1: eqOf(true), runErr, oldSteps, dmA: S.dmA, grow: grow && grow.at0 };
    }, [text, ans, cfg, ex]);
    ok(!(r.oldSteps || []).some(s => /NaN/.test(s)), `${name}: Show steps never say NaN (${(r.oldSteps || []).join(' | ')})`);
    if (want === null) { ok(r.none, `${name}: no plan (got ${r.says && r.says.join(' | ')})`); continue; }
    ok(!r.none, `${name}: has a plan`); if (r.none) continue;
    const says = r.says.map(s => s.replace(/Why\? ?/, 'Why? ').replace(/Class echo ?/, 'Class echo '));
    ok(says.length === want.length && says.every((s, i) => s === want[i]), `${name}:\n   got  ${says.join(' | ')}\n   want ${want.join(' | ')}`);
    ok(says.length >= 2 && says.length <= 5, `${name}: 2 to 5 steps`);
    ok(!says.some(s => /NaN|undefined/.test(s)), `${name}: no NaN`);
    const last = says[says.length - 1];
    ok(/Why\?/.test(last) && /Class echo/.test(last), `${name}: the last step has Why and Class echo`);
    ok(!says.slice(0, -1).some(s => /Class echo|Why\?/.test(s)), `${name}: Why and echo only on the last step`);
    ok(!r.runErr, `${name}: every step runs on the picture (${r.runErr})`);
    ok(!!r.dmA, `${name}: the last step shows the answer blue on the picture`);
    // (chips: their text joined without the spaces the layout gives them)
    const sq = x => x.replace(/\s+/g, '');
    if (eqWant) { ok(sq(r.eq0) === sq(eqWant[0]), `${name}: the top line before the end is "${eqWant[0]}" (got "${r.eq0}")`); ok(sq(r.eq1) === sq(eqWant[1]), `${name}: the top line at the end is "${eqWant[1]}" (got "${r.eq1}")`); }
    if (more && more.grow) {
      ok(r.grow === more.grow, `${name}: the count step starts with no part drawn (${r.grow} of ${more.grow} hidden)`);
      await p.waitForTimeout(800); const mid = await p.evaluate(() => window.__bmGrow.hid());
      ok(mid > 0 && mid < more.grow, `${name}: the parts appear one by one (${mid} still hidden after 0.8 s)`);
      await p.waitForTimeout(2600); const end = await p.evaluate(() => window.__bmGrow.hid());
      ok(end === 0, `${name}: every part is drawn when the count ends (${end} hidden)`);
    }
    // the answer box is empty until the end
    ok(!/\d\s*$/.test(r.eq0.replace(/\)$/, '')) || r.eq0 === '', `${name}: the equation's answer box is empty before the end (${r.eq0})`);
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
