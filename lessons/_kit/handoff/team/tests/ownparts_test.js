// The hand-written parts of lessons/player/tk/ownparts.js and tk/own/<grade>.js: every problem named there still has that answer key, its tools go through all the parts
// with their own closing lines, every sum they say is true, and no Best tool of these problems stops before the answer (tool_judge.js; the tools after the first three leave the row when they do).
//   node ownparts_test.js [lesson ...]        (starts its own small server; about 3 minutes for all)
const fs = require('fs'), path = require('path'), vm = require('vm'), KIT = path.resolve(__dirname, '..', '..', '..');
const { openLessons, ROOT } = require(path.join(KIT, 'tool_open.js')), { judgeRow, isExtra } = require(path.join(KIT, 'tool_judge.js'));
let ok = 0, bad = 0; const is = (c, w, x) => { if (c) ok++; else { bad++; console.log('FAIL', w, x === undefined ? '' : JSON.stringify(x)); } };
const box = { window: {}, location: { pathname: '/' } }; vm.createContext(box);
['ownparts.js', ...fs.readdirSync(path.join(ROOT, 'lessons/player/tk/own')).filter(f => /\.js$/.test(f)).map(f => 'own/' + f)].forEach(f => vm.runInContext(fs.readFileSync(path.join(ROOT, 'lessons/player/tk', f), 'utf8'), box));
const ALL = box.window.AwsajOwnParts.all, only = process.argv.slice(2), slugs = [...new Set(Object.keys(ALL).map(k => k.split('|')[0]))].filter(s => !only.length || only.includes(s));
const flat = t => String(t || '').replace(/<\/?[a-z][^>]*>/gi, '').replace(/−|–/g, '-').replace(/\s+/g, ''), seen = new Set();
// "12 − 5 = 7" with two whole numbers or decimals on the left; a remainder or an "about" is left alone
const N = '(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', SUM = new RegExp(`(?<![\\d/.,:\\w]|[+−×÷=(]\\s*|(?<!\\d\\s*)[-−])${N}\\s*([+−×÷])\\s*${N}\\s*=\\s*${N}(?![\\d/%:]|[.,]\\d|\\s*[+−×÷r=])`, 'g'), num = t => +t.replace(/,/g, '');
// (a line break is lost when a step is read: "the other 5." and "5 × 18" come as 5.5 × 18, so the number after the point counts too)
const right = m => [m[1], m[1].split('.')[1]].some(x => x && holds(x, m)), holds = (x, m) => { const a = num(x), b = num(m[3]), r = num(m[4]), v = { '+': a + b, '−': a - b, '×': a * b, '÷': a / b }[m[2]]; return Math.abs(v - r) < 1e-6 || m[2] === '÷' && Math.floor(v) === r; };
openLessons(slugs, (slug, r) => {
  is(!r.fail && !r.errors.length, slug + ' opens without a script error', r.fail || r.errors);
  for (const p of r.problems || []) {
    const id = slug + '|' + p.q, e = ALL[id]; if (!e) continue; seen.add(id); let used = 0;
    judgeRow(p).forEach((j, i) => is(j.is !== 'off' || isExtra(p.tools[i]), `${id} ${p.tools[i].k}: reaches the answer`, j.why));
    for (const t of p.tools) {
      const L = e.tools[t.k2] || e.tools[t.k] || e.tools['*'], own = !!(e.tools[t.k2] || e.tools[t.k]), S = (t.parts || []).map(x => x.steps); if (!L) continue;
      const mine = S.length === L.length && L.every((o, i) => S[i].length && (!o.fin || flat(S[i][S[i].length - 1]).includes(flat(o.fin)))); if (mine) used++;
      if (own) is(mine, `${id} ${t.k}: goes through its ${L.length} part(s) with their closing lines`, S.map(s => s[s.length - 1]));
      if (mine) S.forEach((s, i) => s.forEach(x => [...x.matchAll(SUM)].forEach(m => is(right(m), `${id} ${t.k} part ${i + 1}: a true sum`, m[0]))));
    }
    is(used > 0, id + ': its parts are in use');
  }
}, { workers: 6, same: (s, p) => !ALL[s + '|' + p.q] }).then(() => {
  Object.keys(ALL).filter(k => slugs.includes(k.split('|')[0])).forEach(k => is(seen.has(k), k + ': the problem is still there'));
  console.log(`ownparts_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
});
