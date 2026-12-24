/* node lessons/_kit/mw4k_steps_test.js : checks home/mw4k_steps.json and the step maker (lessons/sheet/steps.js).
   The answer of every problem is worked out again here in a different way, and must be in the last step. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..');
const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/mw4k_steps.json'), 'utf8')), { KINDS } = require('../sheet/steps.js');
const val = s => { const m = /^(?:(\d+) )?(\d+)(?:\/(\d+))?$/.exec(s); return (+m[1] || 0) + m[2] / (m[3] || 1); };
const WANT = { more: ([a, na, b, nb, q]) => (q === 'more') === (a > b) ? na : nb, add: ([a, b]) => a + b, apart: ([a, b]) => a + b, story: ([a, b, u]) => u === '$' ? '$' + (a + b) : a + b + ' ' + u,
  like: ([a, b]) => ['<', '=', '>'][Math.sign(a - b) + 1], of: ([n, d, t]) => n * t / d, sub: null };
let n = 0, bad = 0; const fail = (...m) => { bad++; console.log('FAIL', ...m); };
for (const [id, d] of Object.entries(D)) d.p.forEach((pg, i) => { if (pg.length !== d.at.length) fail(id, 'page', i + 1, 'has', pg.length, 'problems,', d.at.length, 'places');
  pg.forEach((x, j) => { n++; const m = KINDS[d.kind](x), t = JSON.stringify(m) + m.line(true) + m.line(false), where = `${id} page ${i + 1} problem ${j + 1}`;
    if (/NaN|undefined|Infinity/.test(t)) fail(where, 'bad number in', x); if (!m.tools.length || m.tools.length > 3) fail(where, 'needs 1 to 3 tools');
    if (d.kind === 'sub') { const v = val(x[0]) - val(x[1]); if (!(v > 0) || Math.abs(v - val(m.ans)) > 1e-9 || Math.abs(v - m.val) > 1e-9) fail(where, x, m.ans); }
    else { if (WANT[d.kind](x) !== m.ans) fail(where, x, m.ans); if (d.kind === 'of' && x[2] % x[1]) fail(where, 'rows are not equal'); if (/>\?</.test(m.line(true))) fail(where, 'answer box still empty'); } }); });
console.log(`${n} problems, ${bad} wrong`); process.exit(bad ? 1 : 0);
