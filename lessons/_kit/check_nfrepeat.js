// Repeat check for the Number Fluency practice sheets (Tim 20 Dec): no fact is printed more than twice on any sheet.
// Builds every page type (nfprint.js, nfpages-a.js, nfpages-b.js) for every grade and level, plus a few mixed picks,
// with and without twin sets, and counts each fact on each sheet (the doc's items list, one per set).
// Also checks the grade fit table (AwsajNFPrint.fitFor): PK and K hide the timed, crowded and written-method pages.
// Run: node lessons/_kit/check_nfrepeat.js [--grades PK,K] [--verbose]
'use strict';
const fs = require('fs'), path = require('path');
global.window = {};
for (const f of ['nfprint.js', 'nfpages-a.js', 'nfpages-b.js']) require(path.join(__dirname, '../player', f));
const NP = window.AwsajNFPrint;
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const GRADES = arg('grades', 'PK,K,G1,G2,G3,G4,G5').split(','), VERB = process.argv.includes('--verbose');
const DIR = path.join(__dirname, '../player/fluency');
const keyOf = f => (f.d || f.p ? 'How many?' : f.t.replace(/ = □$/, '')) + '|' + f.a + '|' + (f.d || '') + (f.p ? f.p.length : '');
let docs = 0, sheets = 0, bad = [], worst = {};
for (const g of GRADES) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8'));
  const skill = id => D.skills.find(s => s.id === id);
  const picksets = D.levels.map(lv => [{ name: 'Level ' + lv.l, level: lv.l, grade: g, facts: lv.facts }]);
  D.levels.filter((lv, i) => i % 6 === 2).forEach(lv => picksets.push(lv.skills.slice(0, 3).map(id => skill(id)).filter(Boolean).map(s => ({ name: s.name, level: lv.l, grade: g, facts: s.facts }))));
  for (const P of picksets) for (const t of NP.TYPES) for (const opt of [{}, { sets: 2, count: 30 }, { timer: 60 }].concat(/^(PK|K)$/.test(g) ? [{ small: true }, { small: true, sets: 2 }] : [])) {
    if (opt.small && !NP.fitFor(t.id, g).ok) continue;
    if (!NP.plan(t.id, P, opt).ok) continue;
    const doc = NP.doc(t.id, P, Object.assign({ code: 4242 }, opt));
    if (!doc) { bad.push([g, t.id, P.map(p => p.name).join('+'), JSON.stringify(opt), 'plan said yes but no sheet was made']); continue; }
    docs++;
    if (opt.small && t.id === 'across' && doc.n > 12) bad.push([g, t.id, P.map(p => p.name).join('+'), 'PK4/K sheet has ' + doc.n + ' problems (most 12)']);
    // a sheet = one A4 page of problems; step practice is two pages (sections A to C, then D to F)
    const pages = doc.items.flatMap(it => t.id === 'steppr' && it.secs && it.secs[3] ? [it.list.slice(0, it.secs[3].from), it.list.slice(it.secs[3].from)] : [it.list]);
    for (const list of pages) {
      sheets++;
      const c = new Map(); list.forEach(f => { const k = keyOf(f); c.set(k, (c.get(k) || 0) + 1); });
      const mx = Math.max(0, ...c.values());
      worst[t.id] = Math.max(worst[t.id] || 0, mx);
      if (mx > 2) { const k = [...c].find(x => x[1] === mx)[0]; bad.push([g, t.id, P.map(p => p.name).join('+'), JSON.stringify(opt), k.split('|')[0] + ' x' + mx]); }
    }
  }
}
// 23 Dec Across, 27 Dec every page type (opt.even): no sheet of a packet of 5 prints a fact twice in a row. Four-box cards and
// chains are cut or read card by card, so only the problems of one card or chain count.
let side = 0;
for (const g of GRADES) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8')), one = s => ({ name: s.name, level: 0, grade: g, facts: s.facts });
  const sets = D.levels.map(l => [{ name: 'Level ' + l.l, level: l.l, grade: g, facts: l.facts }]).concat(D.levels.map(l => l.skills.slice(0, 4).map(id => one(D.skills.find(s => s.id === id)))), D.skills.map(s => [one(s)]));
  for (const P of sets) for (const t of NP.TYPES) {
    const opt = { code: 4242, sets: 5, fresh: true, mix: true, even: true, small: /K/.test(g) };
    if (!NP.fitFor(t.id, g).ok || !NP.plan(t.id, P, opt).ok) continue;
    const doc = NP.doc(t.id, P, opt); if (!doc) { bad.push([g, t.id, P.map(p => p.name).join('+'), 'packet: plan said yes but no sheet was made']); continue; }
    docs++;
    doc.items.forEach((it, d) => { const cut = new Set(/cards|chains/.test(t.id) ? (it.secs || []).map(x => x.from) : []);
      it.list.forEach((f, i) => { if (i && !cut.has(i) && keyOf(f) === keyOf(it.list[i - 1])) { side++; bad.push([g, t.id, 'packet sheet ' + (d + 1), P.map(p => p.name).join('+'), f.t + ' twice in a row']); } });
      const c = new Map(); it.list.forEach(f => c.set(keyOf(f), (c.get(keyOf(f)) || 0) + 1));
      if (t.id !== 'steppr' && Math.max(0, ...c.values()) > 2) bad.push([g, t.id, 'packet sheet ' + (d + 1), P.map(p => p.name).join('+'), 'a fact more than twice']); });
  }
}
// 22 Dec audit: things the printed page must keep true (read from the HTML, not from the plan)
let auditBad = 0;
const FAILA = m => { auditBad++; console.log('  FAIL ' + m); };
const strip = h => h.replace(/<[^>]+>/g, ''), n0 = s => +String(s).replace(/,/g, '');
for (const g of GRADES) {
  const D = JSON.parse(fs.readFileSync(path.join(DIR, g + '.json'), 'utf8'));
  const picks = D.levels.map(l => ({ name: 'Level ' + l.l, level: l.l, grade: g, facts: l.facts })).concat(D.skills.map(s => ({ name: s.name, level: 0, grade: g, facts: s.facts })));
  for (const p of picks) {
    // step practice: the bar's ? is the number the student writes, and the bar never prints the answer
    if (NP.plan('steppr', [p], {}).ok) for (const code of [11, 12, 13]) {
      const key = NP.doc('steppr', [p], { code }).html.split('<section class="sheet key')[1] || '';
      for (const c of key.split('<span class="nbbar">').slice(1)) {
        const w = /class="w">([^<]*)</.exec(c)[1], pp = [.../<span class="pp">(.*?)<\/span><\/span>/.exec(c)[1].matchAll(/>([\d,?]+)/g)].map(m => m[1]), ans = n0(strip(/class="db">(.*?)<\/span>/.exec(c)[1]));
        const q = w === '?' ? n0(pp[0]) + n0(pp[1]) : n0(w) - n0(pp.find(x => x !== '?'));
        if ([w, ...pp].filter(x => x === '?').length !== 1 || q !== ans) FAILA(`${g} ${p.name} step practice bar ${w} | ${pp} but the answer is ${ans}`);
      }
    }
    // ladder: every set climbs
    if (NP.fitFor('ladder20', g).ok && NP.plan('ladder20', [p], {}).ok) NP.doc('ladder20', [p], { code: 11, sets: 3 }).items.forEach((it, i) => {
      const z = it.list.map(f => Math.max(...((f.t + ' ' + f.a).match(/\d[\d,]*(\.\d+)?/g) || ['0']).map(n0)));
      if (z.some((v, j) => j && v < z[j - 1])) FAILA(`${g} ${p.name} ladder set ${i + 1} does not climb: ${z.join(' ')}`);
    });
    // a week pack names the day on every type of sheet
    if (p.level === 9) for (const t of ['hwhalf', 'eight', 'ladder20', 'across', 'fourcards']) if (NP.plan(t, [p], {}).ok && !/>Wednesday</.test(NP.doc(t, [p], { code: 11, sets: 5, week: true }).html)) FAILA(`${g} ${t} week pack without the day names`);
  }
}
// grade fit
const fit = NP.fitFor;
const must = { PK: ['sprint', 'stacked', 'runs', 'fourwork', 'chains'], K: ['sprint', 'stacked', 'runs', 'fourwork', 'chains'], G1: ['fourwork'], G2: ['fourwork'] };
let fitBad = 0;
if (typeof fit !== 'function') { fitBad++; console.log('  FAIL no AwsajNFPrint.fitFor'); }
else {
  for (const g in must) for (const t of must[g]) if (fit(t, g).ok) { fitBad++; console.log('  FAIL', t, 'shows for', g); }
  for (const g of ['G3', 'G4', 'G5']) for (const t of NP.TYPES) if (!fit(t.id, g).ok) { fitBad++; console.log('  FAIL', t.id, 'hidden for', g); }
  if (!fit('across', 'PK').ok || !fit('pics', 'K').ok) { fitBad++; console.log('  FAIL across or pics hidden for PK/K'); }
}
console.log(`${docs} documents, ${sheets} sheets; most repeats of one fact by type: ${JSON.stringify(worst)}`);
(VERB ? bad : bad.slice(0, 25)).forEach(b => console.log('  REPEAT ' + b.join(' · ')));
console.log(`${bad.length} faults (a fact more than twice, or twice side by side); ${fitBad} grade-fit failures; ${auditBad} audit failures.`);
process.exit(bad.length || fitBad || auditBad ? 1 : 0);
