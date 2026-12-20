// Math check for the Number Fluency practice sheets (lessons/player/nfprint.js).
// The answers themselves are checked by check_number_fluency.py. This checks what the sheets add:
//   - picture facts: the counters, dots or array drawn give the fact's answer
//   - stacked facts: top, sign and bottom give the answer
//   - division three ways: dividend ÷ divisor = answer, a whole number
//   - every page type builds for every grade and level, numbers and keys line up
//   - the level pill reads "Grade 3 · Level 5" (PK4, K, Grade 1 to 5); no other grade words on the paper
// Run: node lessons/_kit/check_nfprint.js
'use strict';
const fs = require('fs'), path = require('path');
global.window = {};
require(path.join(__dirname, '../player/nfprint.js'));
const NP = window.AwsajNFPrint, I = NP._internal;
const DIR = path.join(__dirname, '../player/fluency');
const num = s => +String(s).replace(/,/g, '');
let checked = 0, wrong = [], pages = 0;
for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8'));
  const all = D.skills.flatMap(s => s.facts);
  for (const f of all) {
    const k = I.picKind(f);
    if (k && k !== 'count') {
      let m, want;
      if (k === 'make10') { m = /(\d+)/.exec(f.t); want = 10 - +m[1]; }
      if (k === 'double') { m = /(\d+)/.exec(f.t); want = 2 * +m[1]; }
      if (k === 'add') { m = /^(\d+) \+ (\d+)$/.exec(f.t); want = +m[1] + +m[2]; }
      if (k === 'take') { m = /^(\d+) − (\d+)$/.exec(f.t); want = +m[1] - +m[2]; }
      if (k === 'array') { m = /^(\d+) × (\d+)$/.exec(f.t); want = +m[1] * +m[2]; }
      checked++; if (want !== num(f.a)) wrong.push([g, 'picture', f.t, f.a, want]);
    }
    if (k === 'count') { checked++; if (f.d && f.d !== num(f.a)) wrong.push([g, 'dots', f.d, f.a]); }
    if (I.isVert(f)) {
      const m = /^(\d[\d,]*) ([+−×]) (\d[\d,]*)$/.exec(f.t), a = num(m[1]), b = num(m[3]);
      const want = m[2] === '+' ? a + b : m[2] === '−' ? a - b : a * b;
      checked++; if (want !== num(f.a)) wrong.push([g, 'stacked', f.t, f.a, want]);
    }
    const d = I.divOf(f);
    if (d) { checked++; if (num(d[0]) / num(d[1]) !== num(d[2])) wrong.push([g, 'division', d.join(' ')]); }
  }
  // every page type, every level, with and without the timer and twin sets
  for (const lv of D.levels) {
    const P = [{ name: 'Level ' + lv.l, level: lv.l, grade: g, facts: lv.facts }];
    const GN = { PK: 'PK4', K: 'K', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' }[g];
    for (const t of NP.TYPES) for (const opt of [{}, { timer: 60, sets: 2, count: 30 }]) {
      if (!NP.plan(t.id, P, opt).ok) continue;
      const doc = NP.doc(t.id, P, Object.assign({ code: 4242 }, opt));
      const sheets = doc.html.split('<section class="sheet').slice(1);
      pages += sheets.length;
      for (const sh of sheets) {
        const ns = [...sh.matchAll(/<b class="n">(\d+)<\/b>/g)].map(x => +x[1]);
        const ok = ns.every((n, i) => n === i + 1);
        const tot = /\/ (\d+)<\/span><\/div><\/div>/.exec(sh);
        if (!ok || ns.length !== doc.n || (tot && +tot[1] !== doc.n)) wrong.push([g, 'page', t.id, 'Level ' + lv.l, 'numbers ' + ns.length + ' vs ' + doc.n]);
        // Tim 20 Dec: the level pill names the grade ("Grade 3 · Level 5"), so sheets for different groups are not mixed up.
        // No other grade words on the paper.
        const pill = GN + ' · Level ' + lv.l;
        if (/<span class="tag( lv)?">/.test(sh) && /class="tag lv"/.test(sh) && sh.indexOf(pill) < 0) wrong.push([g, 'page', t.id, 'level pill without "' + pill + '"']);
        if (/Grade|Kindergarten|PK4/.test(sh.split(pill).join(''))) wrong.push([g, 'page', t.id, 'shows a grade outside the level pill']);
      }
    }
  }
}
console.log(`${checked} facts checked, ${wrong.length} wrong; ${pages} pages built.`);
wrong.slice(0, 30).forEach(w => console.log('  ' + w.join(' · ')));
process.exit(wrong.length ? 1 : 0);
