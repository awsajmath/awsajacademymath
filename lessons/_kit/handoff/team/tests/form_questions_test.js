// The Google Form version of the assessment questions (lessons/student/form-questions.js + lessons/tests/form-own.json):
//   node lessons/_kit/handoff/team/tests/form_questions_test.js [--paper]     (--paper lists the questions that stay on paper)
'use strict';
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../../../../..'), T = path.join(R, 'lessons/tests');
const F = require(path.join(R, 'lessons/student/form-questions.js')), own = JSON.parse(fs.readFileSync(path.join(T, 'form-own.json')));
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; if (fail < 40) console.log('  FAIL ' + m); } };
const all = [], walk = (o, d) => { if (!o || typeof o !== 'object') return; if (o.prompt && o.id) { all.push([d, o]); return; } Object.values(o).forEach(v => walk(v, d)); };
fs.readdirSync(T).filter(d => !d.startsWith('quiz-') && fs.existsSync(path.join(T, d, 'items.json'))).forEach(d => walk(JSON.parse(fs.readFileSync(path.join(T, d, 'items.json'))), d));
const used = new Set(), paper = {}; let on = 0, n = 0, pics = 0;
for (const [d, it] of all) {
  const b = F.boxes(it, own), at = d + ' ' + it.id; if (own['#' + it.id]) used.add('#' + it.id); used.add(it.prompt + ' | ' + (it.answer_full || it.paper_answer));
  if (!b) { paper[it.prompt] = (paper[it.prompt] || 0) + 1; continue; }
  on++; n += b.length;
  ok(b.length && b.length <= 9, at + ': ' + b.length + ' boxes');
  for (const x of b) {
    ok(x.q && x.q.length < 600 && !/\(Teacher:|; between|\([a-z]\) ?_/.test(x.q), at + ' words: ' + x.q);
    ok(x.keys.length && x.keys.every(k => k && k !== 'undefined'), at + ' no key');
    if (x.type !== 'text') ok(new Set(x.options).size === x.options.length && x.options.length > 1 && x.keys.every(k => x.options.includes(k)) && (x.type === 'many' || x.keys.length === 1), at + ' choices: ' + JSON.stringify(x));
    ok(x.image === (it.image || ''), at + ' picture on every part'); if (x.image) { pics++; ok(fs.existsSync(R + x.image), at + ' picture file'); }
  }
  if (b.length > 1) ok(new Set(b.map(x => x.q)).size === b.length, at + ' two boxes ask the same: ' + b[0].q);
}
Object.keys(own).filter(k => k !== 'about').forEach(k => ok(used.has(k), 'form-own.json has a question no assessment has now: ' + k));
const w = a => F.ways(a); ok(w('48,000').includes('48000') && w('0.5').includes('.5') && w('8 cubes').includes('8') && w('(3, 6)').includes('(3,6)') && w('3:20 p.m.').includes('3:20'), 'ways to type an answer');
if (process.argv.includes('--paper')) Object.entries(paper).sort((a, b) => b[1] - a[1]).forEach(([p, c]) => console.log(String(c).padStart(4), p));
console.log(`form_questions_test: ${pass} passed, ${fail} failed · ${all.length} questions: ${on} on a Form (${n} boxes, ${pics} with the picture), ${all.length - on} stay on paper`);
process.exit(fail ? 1 : 0);
