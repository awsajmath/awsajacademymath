// Area tiles / Grid paper Show me, round 2 (Fable spec 12 Dec, section 5): the walk the edge perimeter plan (rectangle
// and square, sides from the problem's words), the area guard (area plan only for area or "rows of" words, a rectangle,
// and rows × columns = the answer), "rows of" wording with no "area" / "squares", and no plan for the rest.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/grid_round2_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [text, answers, set-up, want: null (no plan) or { C, R, kind, last (words in the last step), echo, eq0 }, or only what it
//   says: { says (words in the last step), not (a stored answer that does not fit the sides: never said), all (words in a step) }]
const CASES = [
  // perimeter: walk the edge
  ['Perimeter of a 9 cm by 4 cm rectangle?', [26], { k: 'grid', cols: 9, rows: 9 },
    { C: 9, R: 4, kind: 'per', first: 'Perimeter is the way around the shape. It has 4 sides.', last: '13 + 13 = 26. The perimeter is 26 cm.', why: 'Perimeter is the way around.', echo: 'Add every side to find the perimeter.' }],
  ['Perimeter of a 7 cm square?', [28], { k: 'grid', cols: 9, rows: 9 },
    { C: 7, R: 7, kind: 'per', first: 'Perimeter is the way around the shape.', last: '4 × 7 = 28. The perimeter is 28 cm.', why: 'A square has 4 sides the same.', echo: 'The way around is 28 cm.' }],
  ['Perimeter of a square with 5 cm sides?', [20], { k: 'grid', cols: 7, rows: 7 },
    { C: 5, R: 5, kind: 'per', last: '4 × 5 = 20. The perimeter is 20 cm.', echo: 'The way around is 20 cm.' }],
  ['A rectangle is 5 cm long and 3 cm wide. Find the perimeter.', [], { k: 'areatiles' },
    { C: 5, R: 3, kind: 'per', last: '5 + 3 + 5 + 3 = 16. The perimeter is 16 cm.', echo: 'The way around is 16 cm.' }],
  ['A rectangle is 3 cm by 8 cm. Find the perimeter.', [22], { k: 'grid', cols: 3, rows: 8 },
    { C: 8, R: 3, kind: 'per', last: '11 + 11 = 22. The perimeter is 22 cm.', echo: 'Add every side to find the perimeter.' }],
  // perimeter words, no plan
  ['A square has a perimeter of 28 cm. How long is one side?', [7], { k: 'grid', cols: 9, rows: 9 }, null],
  ['Rectangle A is 4 cm by 2 cm. It is enlarged by scale factor 3 to make B. 1. Find the perimeter of A and of B.', [], { k: 'grid', cols: 14, rows: 8 }, null],
  ['A regular hexagon has sides of 4 cm. Find the perimeter.', [24], { k: 'grid', cols: 8, rows: 8 }, { says: '6 × 4 = 24. The perimeter is 24 cm.' }],
  ['A rectangle is 5 cm long and 20 mm wide. Find the perimeter in cm.', [14], { k: 'grid', cols: 8, rows: 8 }, null],
  ['Perimeter of a 9 cm by 4 cm rectangle?', [36], { k: 'grid', cols: 9, rows: 4 }, null],
  ['Find the perimeter of a 5 cm by 3 cm rectangle.', [15], { k: 'areatiles' }, { says: '5 + 3 + 5 + 3 = 16.', not: '15' }],
  // area: guarded
  ['A rectangle is 6 cm by 4 cm. Find its area.', [], { k: 'grid', cols: 8, rows: 6 },
    { C: 6, R: 4, kind: 'area', last: 'The area is 24 square cm.', echo: '4 rows of 6 is 24 square cm.' }],
  ['Area of a 5 cm by 3 cm rectangle = square cm', [15], { k: 'areatiles' },
    { C: 5, R: 3, kind: 'area', last: 'The area is 15 square cm.', echo: '3 rows of 5 is 15 square cm.' }],
  ['Find the area.6 cm5 cm7 cm × = cm²', [], { k: 'grid', cols: 9, rows: 6 }, { says: '5 × 6 = 30. The area is 30 square cm.' }],
  ['Find the area of the parallelogram. 7 cm by 5 cm', [35], { k: 'grid', cols: 7, rows: 5 }, null],
  ['Circle the shape with an area of 6 squares.ABC', [], { k: 'areatiles', cols: 3, rows: 3 }, null],
  ['Area of a 5 cm by 3 cm rectangle = square cm', [24], { k: 'areatiles' }, { says: '5 × 3 = 15.', not: '24' }],
  // rows of: no "area", no "squares" unless the words say them
  ['3 rows of 4. How many dots?', [12], { k: 'grid', cols: 4, rows: 3 },
    { C: 4, R: 3, kind: 'rows', last: '3 rows of 4 is 12.', echo: '3 rows of 4 is 12.', ball: 1 }],
  ['3 rows of 4. How many dots?', [], { k: 'grid', cols: 4, rows: 3 },
    { C: 4, R: 3, kind: 'rows', last: '3 rows of 4 is 12.', echo: '3 rows of 4 is 12.', ball: 1 }],
  ['A rectangle is 6 cm by 4 cm.', [24], { k: 'areatiles' }, null],
  ['3 rows of 5 is', [15], { k: 'grid', cols: 5, rows: 3 },
    { C: 5, R: 3, kind: 'rows', last: '3 rows of 5 is 15.', echo: '3 rows of 5 is 15.' }],
  ['3 rows of 4 counters: 4 + 4 + 4 =', [12], { k: 'areatiles', cols: 4, rows: 3 },
    { C: 4, R: 3, kind: 'rows', last: '3 rows of 4 is 12.', echo: '3 rows of 4 is 12.', ball: 1 }],
  ['3 rows of 5 dots. 3 × 5 =', [15], { k: 'grid', cols: 3, rows: 5 },
    { C: 5, R: 3, kind: 'rows', last: '3 rows of 5 is 15.', echo: '3 rows of 5 is 15.', ball: 1 }],
  // other: no plan
  ['Which number is a factor of 24? Circle.5788', [8], { k: 'grid', cols: 8, rows: 3 }, null],
  ['Draw an isosceles triangle on the grid.', [], { k: 'areatiles', cols: 10, rows: 6 }, { says: 'It is an isosceles triangle.', all: 'An isosceles triangle has 2 equal sides.' }],
  ['Draw a shape with a line of symmetry.', [], { k: 'areatiles', cols: 6, rows: 4 }, null],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g4-area-of-rectangles/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.grid, null, { timeout: 25000 });
  for (const [text, ans, setup, want] of CASES) {
    const r = await p.evaluate(([text, ans, setup]) => {
      const TK = window.AwsajTK, d = TK.defs.grid, P = { text, ex: TK.probExpr(text), ans };
      const cfg = d.fromProb(Object.assign({}, setup), P) || Object.assign({}, setup);
      const S0 = d.init(cfg, {}); S0.col = {}; S0.ink = [];
      const plan = d.demo({ start: JSON.stringify(S0), s: S0, def: d, key: d.key, loaded: cfg }, P);
      if (!plan) return { S0, plan: null };
      const S = JSON.parse(JSON.stringify(S0)), seen = []; let ownPic = true;
      plan.steps.forEach(s => { s.run && s.run(S); if (S.D) ownPic = false; seen.push({ a: !!S.rev.a, p: !!S.rev.p, walk: S.walk, lit: S.lit, ball: S.ball }); });
      const txt = h => h.replace(/<br>/g, ' ').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
      const says = plan.steps.map(s => txt(s.say));
      return { S0, plan: true, n: says.length, says, seen, ownPic, eq0: plan.eq(false), eq1: plan.eq(true) };
    }, [text, ans, setup]);
    const nm = `${text} (${ans})`;
    if (!want) { ok(!r.plan, `${nm}: no Show me plan`); continue; }
    ok(r.plan, `${nm}: Show me has a plan`); if (!r.plan) continue;
    if (want.says) { const e = r.says[r.n - 1]; ok(e.includes(want.says) && (!want.not || !e.includes(want.not)) && (!want.all || r.says.join(' ').includes(want.all)), `${nm}: the last step says "${want.says}"${want.not ? `, never ${want.not}` : ''} ("${e}")`); continue; }
    ok(r.S0.C === want.C && r.S0.R === want.R, `${nm}: rectangle ${want.C} by ${want.R} from the words (got ${r.S0.C} by ${r.S0.R})`);
    ok(r.n >= 3 && r.n <= 5, `${nm}: 3 to 5 steps (${r.n})`);
    const last = r.says[r.n - 1], early = r.says.slice(0, -1).join(' | ');
    ok(last.includes(want.last), `${nm}: last step "${want.last}" in "${last}"`);
    ok(/Why\?/.test(last) && last.includes('Class echo ' + want.echo), `${nm}: Why + echo "${want.echo}" in "${last}"`);
    if (want.why) ok(last.includes('Why? ' + want.why), `${nm}: Why "${want.why}"`);
    if (want.first) ok(r.says[0] === want.first, `${nm}: first step "${want.first}" (got "${r.says[0]}")`);
    ok(!/Class echo|Why\?/.test(early), `${nm}: Why and echo only on the last step`);
    ok(!/eq-a/.test(r.eq0) && /eq-a/.test(r.eq1), `${nm}: equation answer box empty, then filled`);
    if (want.kind === 'per' && !r.ownPic) {      // the plan that adds as it walks (S.D, 26 Dec) has a picture of its own
      ok(!early.includes(String(ans[0])), `${nm}: the perimeter is said only on the last step`);
      ok(!/area|square (cm|m)|rows? of/i.test(r.says.join(' ')), `${nm}: no area words in a perimeter plan`);
    } else if (want.kind === 'per') {
      ok(r.seen.slice(0, -1).every(x => !x.p) && r.seen[r.n - 1].p, `${nm}: the perimeter shows only on the last step`);
      ok(r.seen[1].walk === 2 && r.seen[r.n - 1].walk === 4, `${nm}: the dot walks the top and side, then all 4 sides`);
      ok(!/area|square (cm|m)|rows? of/i.test(r.says.join(' ')), `${nm}: no area words in a perimeter plan`);
      const sq = want.C === want.R;
      ok(sq ? /eq-w">4<.*×/.test(r.eq0) : (r.eq0.match(/eq-g/g) || []).length === 4, `${nm}: equation ${sq ? '4 × side' : 'a + b + a + b'}`);
    } else {
      ok(r.seen.slice(0, -1).every(x => !x.a) && r.seen[r.n - 1].a && r.seen[r.n - 1].lit === want.R, `${nm}: the area shows only on the last step, every row lit`);
    }
    if (want.kind === 'rows') {
      const all = r.says.join(' ');
      ok(!/\barea\b/i.test(all) && (/squares/i.test(text) || !/squares/i.test(all)), `${nm}: no "area" and no "squares" the problem does not say`);
      ok(/rows? of/.test(r.eq0) && !/Area of/.test(r.eq0), `${nm}: equation "${want.R} rows of ${want.C} = ?"`);
      ok(!!r.seen[0].ball === !!want.ball, `${nm}: ${want.ball ? 'round counters' : 'squares'} in the picture`);
    }
  }
  console.log(`grid_round2_test: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
