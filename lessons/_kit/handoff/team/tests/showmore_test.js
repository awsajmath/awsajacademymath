/* The Show me steps of tk/showmore.js and tk/more/*.js, without a browser: one real problem for each rule must still end on the same words.
   Run: node lessons/_kit/handoff/team/tests/showmore_test.js     (WRITE=1 writes the endings again; read the difference before you commit)
   A case: { at: lesson and problem, Q: what tk.js moreOf hands over, end: the last step's words, parts split by " // " }. It also checks that no step
   has empty, NaN, undefined or half written words, and that a tool with nothing to say gives null. */
const fs = require('fs'), path = require('path'), vm = require('vm');
const TK = path.join(__dirname, '../../../../player/tk'), FILE = path.join(__dirname, 'showmore_cases.json');
const w = {}, C = vm.createContext({ window: w, console });
for (const f of ['showmore.js', ...fs.readdirSync(TK + '/more').sort().map(x => 'more/' + x)]) vm.runInContext(fs.readFileSync(path.join(TK, f), 'utf8'), C, { filename: f });

const CASES = JSON.parse(fs.readFileSync(FILE, 'utf8'));
let pass = 0, fail = 0;
const ok = (good, words) => { if (good) pass++; else { fail++; console.log('FAIL ' + words); } };
const setups = r => Array.isArray(r) ? r.map(p => p.set[0]) : [r];
const ending = r => setups(r).map(c => c._p && c._p.end ? c._p.end.s : JSON.stringify(Object.keys(c))).join(' // ');

for (const c of CASES) {
  const Q = JSON.parse(JSON.stringify(c.Q)), name = `${Q.k} ${c.at}`;
  if (Q.X == null) Q.X = Q.W;
  let r = null;
  try { r = w.AwsajShowMore(Q); } catch (e) { ok(false, `${name}: ${e.message}`); continue; }
  ok(!!r, `${name}: no steps`);
  if (!r) continue;
  const now = ending(r);
  if (process.env.WRITE) c.end = now;
  ok(now === c.end, `${name}: ends "${now}", not "${c.end}"`);
  for (const s of setups(r)) if (s._p && s._p.st) {
    const words = s._p.st.map(x => x.s).concat(s._p.end ? s._p.end.s : []);
    ok(words.length > 0 && words.every(x => typeof x === 'string' && x.trim() && !/NaN|undefined|Infinity|\[object|&(?:amp|gt|lt);/.test(x)), `${name}: a step's words are broken: ${words.join(' / ')}`);
  }
}
for (const k of ['numberline', 'pvchart', 'base10', 'array', 'countingstick']) ok(!w.AwsajShowMore({ g: 'g3', k, c: { k }, W: 'Talk with your partner.', X: 'Talk with your partner.', K: '' }), `${k}: steps for a problem with no math in it`);
if (process.env.WRITE) fs.writeFileSync(FILE, '[\n' + CASES.map(c => JSON.stringify(c)).join(',\n') + '\n]\n');
console.log(`showmore: ${CASES.length} problems, ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
