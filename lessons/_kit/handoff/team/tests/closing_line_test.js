// A tool's last step answers a "Is Ali right?" or "True or False?" slide in the slide's own word ("So the answer is No."): tk.js verdictEnd.
// The word comes from the answer key, and only when the tool has shown the key's sum.
//   node closing_line_test.js        (starts its own small server)
const path = require('path'), { openLessons } = require(path.resolve(__dirname, '..', '..', '..', 'tool_open.js'));
let ok = 0, bad = 0; const is = (c, w, x) => { if (c) ok++; else { bad++; console.log('FAIL', w, x === undefined ? '' : JSON.stringify(x)); } };
const LINE = /So the answer is (Yes|No|True|False)\./g;
openLessons(['g2-add-and-subtract-100s', 'g3-subtract-two-fractions', 'g4-multiples-of-10-100-and-1000'], (slug, r) => {
  is(!r.fail && !r.errors.length, slug + ' opens without a script error', r.fail || r.errors); let n = 0;
  for (const p of r.problems || []) for (const t of p.tools) {
    const says = (t.parts || []).map(x => x.steps.join(' ').match(LINE) || []), all = says.flat(), key = (p.key || p.said).match(/^\W*(Yes|No|True|False)\b/), at = `${slug} ${p.q} ${t.k}`;
    n += all.length; is(all.length <= 1, at + ': the line stands there once at most', all);
    if (all.length) { is(key && all[0] === `So the answer is ${key[1]}.`, at + ': the word is the key\'s', [all[0], p.key]); is(says[says.length - 1].length === 1 && t.parts[t.parts.length - 1].steps.slice(-1)[0].includes(all[0]), at + ': it is in the last step', says); }
    if (!key) is(!all.length, at + ': no line on another kind of problem', all);
  }
  if (slug !== 'g4-multiples-of-10-100-and-1000') is(n > 2, slug + ' has the line', n);
}).then(() => { console.log(`closing_line_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0); });
