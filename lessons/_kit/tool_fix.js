// The work list of older tools that stop before the full answer: plays the listed problems and prints what is still wrong.
//   node lessons/_kit/tool_fix.js LIST.json OUT.json LESSON|PREFIX ... [--why] [--all] [--fit]
// LIST: [{ lesson, problem, tool }] (problem = its name in the lesson, "Extra Practice 6 ★★"). Prints each problem's own name for
// lessons/player/tk/own/<grade>.js (lesson|problem), its words, its answer key, and each tool with its set-up and the last line it says.
//   --why  why a part did not fit: what the tool says for it     --fit  the tools that now reach the answer, with their last lines
//   --all  every tool of these problems, not only the listed ones
const fs = require('fs'), { openLessons } = require('./tool_open.js'), { judgeRow } = require('./tool_judge.js');
const args = process.argv.slice(2).filter(a => !a.startsWith('--')), flag = f => process.argv.includes('--' + f), [LIST, OUT, ...WHO] = args;
const rows = JSON.parse(fs.readFileSync(LIST)).filter(r => WHO.some(w => r.lesson === w || r.lesson.startsWith(w + '-') && /^(pk|k|g\d)$/.test(w))), listed = {};
rows.forEach(r => { const id = r.lesson + '|' + r.problem; (listed[id] = listed[id] || []).push(r.tool); });
const out = [], why = [], short = (t, n) => String(t || '').replace(/\s+/g, ' ').slice(0, n);
openLessons([...new Set(rows.map(r => r.lesson))], (slug, r) => {
  if (r.fail || (r.errors || []).length) console.log('ERROR', slug, r.fail || r.errors);
  for (const p of r.problems || []) if (listed[slug + '|' + p.label]) { const J = judgeRow(p); p.lesson = slug; p.tools.forEach((t, i) => { t.is = J[i].is; t.why = J[i].why; }); out.push(p); }
}, { workers: +process.env.WORKERS || 3, same: (s, p) => !listed[s + '|' + p.label], why: flag('why') ? (s, t) => why.push(s + ' ' + t) : null }).then(() => {
  const n = {}; out.sort((a, b) => a.lesson < b.lesson ? -1 : a.lesson > b.lesson ? 1 : 0);
  for (const p of out) {
    const mine = p.tools.filter(t => listed[p.lesson + '|' + p.label].includes(t.name)); mine.forEach(t => { n[t.is] = (n[t.is] || 0) + 1; });
    const L = (flag('all') ? p.tools : mine).filter(t => flag('fit') ? t.is !== 'off' : flag('all') || t.is === 'off'); if (!L.length) continue;
    console.log(`\n# '${p.lesson}|${p.q}' (${p.label})\n  WORDS ${short(p.words, 420)}\n  KEY   ${short(p.key, 300) || '(none) said: ' + short(p.said, 200)}`);
    L.forEach(t => console.log(`  - ${t.k2 || t.k}: ${t.is}, ${t.why || 'ends on the answer'}\n      set-up ${short(JSON.stringify(t.cfg), 260)}\n      ends   ${(t.parts || []).map(x => short(x.steps[x.steps.length - 1].split('Why?')[0].slice(-150), 150)).join(' // ')}`));
    if (flag('why')) [...new Set(why.filter(w => w.startsWith(p.lesson + ' ' + p.q + ' ')))].forEach(w => console.log('    why ' + short(w.slice(p.lesson.length + p.q.length + 2), 900)));
  }
  if (OUT) fs.writeFileSync(OUT, JSON.stringify(out)); console.log('\nlisted tools:', JSON.stringify(n), 'problems found:', out.length, 'of', Object.keys(listed).length); process.exit();
});
