// Number Fluency, Grades 2 to 5 ladders in Common Core order (Grade 3 first, then 2, 4 and 5) (Tim 20 Dec, option B: core facts first + topic of the week strip).
// Data: 18 levels named after their new skill, x and / within 10 x 10, a topic for every school week, lessons at their
// calendar level. Board round: a G3 lesson shows its level and the topic of the week strip; "Use the topic facts" makes
// the topic the pick and "Back to the ladder" returns. Print: the topic strip sits in the sheet's foot without making it taller.
//   node lessons/_kit/handoff/team/tests/nf_ccss_ladder_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/G3.json'), 'utf8'));
ok(D.levels.length === 18, '18 levels');
ok(D.levels[2].name === '5s and 10s: × and ÷' && D.levels[3].name === '2s, 4s and 8s: × and ÷', 'levels are named after their new skill');
const big = D.levels.flatMap(L => L.facts).filter(f => { const m = /^(\d+|□) ([×÷]) (\d+|□)(?: = (\d+))?$/.exec(f.t); if (!/[×÷]/.test(f.t)) return false; if (!m) return true;
  const [x, y, z] = [m[1], m[3], m[4] || f.a].map(v => v === '□' ? +f.a : +v); return m[2] === '×' ? x > 10 || y > 10 || z > 100 : x > 100 || y > 10 || +f.a > 10; });
ok(!big.length, 'no x or / fact past 10 x 10: ' + big.slice(0, 3).map(f => f.t).join(', '));
ok(!D.levels.flatMap(L => L.facts).some(f => /\b1[12] ×|× 1[12]\b/.test(f.t)), 'no 11s or 12s');
const wk = new Set(); (D.topics || []).forEach(t => { for (let w = t.weeks[0]; w <= t.weeks[1]; w++) wk.add(w); });
ok(wk.size === 38, 'a topic for each of the 38 weeks (' + wk.size + ')');
ok((D.topics || []).every(t => t.skills.every(id => D.skills.some(s => s.id === id))), 'every topic skill exists');
ok(D.lessons['g3-round-to-the-nearest-10'] === 1 && D.lessons['g3-multiply-by-10'] === 4 && D.lessons['g3-what-is-area'] === 10, 'lessons at their calendar level');

// PK, K and Grade 1 (helper nfa, 20 Dec): 18 levels named after their new skill, no x or / (times tables from Grade 3),
// numbers within the grade's counting range, a topic for every week, lessons at their calendar level
const EARLY = { PK: { top: 20, names: { 2: 'How many? 1 to 3', 12: 'Doubles to 10' }, lessons: { 'pk-1-more': 3, 'pk-find-9-and-10': 10 } },
  K: { top: 100, names: { 1: 'How many? (to 10)', 6: 'Teen numbers: 10 and some more', 13: 'Add within 5' }, lessons: { 'k-count-objects': 1, 'k-understand-11-12-and-13': 6, 'k-number-bonds-to-10': 11 } },
  G1: { top: 120, names: { 4: 'Make 10 (7 + □ = 10)', 5: 'Make 10 to add (8 + 5)' }, lessons: { 'g1-recognise-tens-and-ones': 1, 'g1-bonds-to-10': 3, 'g1-add-by-making-10': 3 } } };
for (const [g, E] of Object.entries(EARLY)) {
  const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/' + g + '.json'), 'utf8'));
  const lf = G.levels.flatMap(L => L.facts);
  ok(G.levels.length === 18, g + ': 18 levels');
  ok(Object.entries(E.names).every(([l, n]) => G.levels[l - 1].name === n), g + ': levels are named after their new skill');
  ok(!lf.some(f => /[×÷]/.test(f.t)), g + ': no times tables');
  const big = lf.filter(f => Math.max(0, ...(f.t.match(/\d+/g) || []).map(Number), /^\d+$/.test(f.a) ? +f.a : 0) > E.top);
  ok(!big.length, g + ': numbers within ' + E.top + ': ' + big.slice(0, 3).map(f => f.t).join(', '));
  const w = new Set(); (G.topics || []).forEach(t => { for (let i = t.weeks[0]; i <= t.weeks[1]; i++) w.add(i); });
  ok(w.size === 38, g + ': a topic for each of the 38 weeks (' + w.size + ')');
  ok((G.topics || []).every(t => t.skills.every(id => G.skills.some(s => s.id === id && s.facts.length))), g + ': every topic skill exists and has facts');
  ok(Object.entries(E.lessons).every(([s, l]) => G.lessons[s] === l), g + ': lessons at their calendar level');
}
{ const g_pk = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/fluency/PK.json'), 'utf8'));
  ok(!g_pk.levels.flatMap(L => L.facts).some(f => /[+−=]/.test(f.t)), 'PK: no written equations (pictures and spoken questions only)'); }
// Grades 2, 4 and 5 (nfb, 20 Dec): same rules. G2 has no x or / at all (times tables start in Grade 3); G4 and G5 no 11s or 12s.
const OTHER = {
  G2: { names: [[0, 'Doubles and near doubles (7 + 7, 7 + 8)'], [1, '10 or 100 more or less'], [4, 'Add and subtract two 2-digit numbers (34 + 25)'], [5, 'Bonds to 100 (35 + 65)']], lessons: { 'g2-find-1-10-or-100-more-or-less': 2, 'g2-add-and-subtract-100s': 3, 'g2-complements-to-100': 5, 'g2-tell-the-time-to-5-minutes': 10 } },
  G4: { names: [[0, '1,000, 10,000 and 100,000 more or less'], [3, 'Divide by 10, 100 and 1,000'], [16, 'Factor pairs to 100 (4 × □ = 64)']], lessons: { 'g4-powers-of-10': 1, 'g4-multiply-by-10-100-and-1000': 3, 'g4-factors': 17, 'g4-decimals-up-to-2-decimal-places': 10 } },
  G5: { names: [[0, 'Powers of 10 (10³ = 1,000)'], [5, 'Add and subtract fractions: unlike denominators (1/2 + 1/4)'], [8, 'Fractions as division (3 ÷ 4 = 3/4)']], lessons: { 'g5-powers-of-10': 1, 'g5-multiply-by-10-100-and-1000': 3, 'g5-fractions-as-division': 8, 'g5-round-any-integer': 15 } },
};
for (const [g, X] of Object.entries(OTHER)) {
  const E = JSON.parse(fs.readFileSync(path.join(ROOT, `lessons/player/fluency/${g}.json`), 'utf8'));
  const facts = E.levels.flatMap(L => L.facts);
  ok(E.levels.length === 18 && E.levels.every(L => L.facts.length >= 38), g + ': 18 levels of about 40 facts');
  ok(X.names.every(([i, n]) => E.levels[i].name === n), g + ': levels are named after their new skill (' + X.names.map(([i]) => E.levels[i].name).join(' / ') + ')');
  ok(new Set(E.levels.map(L => L.name)).size === 18, g + ': 18 different level names');
  if (g === 'G2') ok(!facts.some(f => /[×÷]/.test(f.t)), 'G2: no x or / facts (times tables start in Grade 3)');
  else {   // a times-table fact with 11 or 12 (12 × 4, 44 ÷ 11, 132 ÷ 12 = 11); 12 ÷ 3 and 13 × 4 are fine
    const t12 = f => { const m = /^([\d,]+|□) ([×÷]) ([\d,]+|□)(?: = [\d,]+)?$/.exec(f.t); if (!m || !/^[\d,]+$/.test(f.a)) return false;
      const [x, y] = [m[1], m[3]].map(v => +(v === '□' ? f.a : v).replace(/,/g, '')), T = v => v === 11 || v === 12;
      return m[2] === '×' ? (T(x) && y <= 12) || (T(y) && x <= 12) : y <= 12 && (T(y) || (x % y === 0 && T(x / y))); };
    ok(!facts.some(t12), g + ': no 11s or 12s: ' + facts.filter(t12).slice(0, 3).map(f => f.t).join(', '));
  }
  const w = new Set(); (E.topics || []).forEach(t => { for (let i = t.weeks[0]; i <= t.weeks[1]; i++) w.add(i); });
  ok(w.size === 38, g + ': a topic for each of the 38 weeks (' + w.size + ')');
  ok((E.topics || []).every(t => t.skills.every(id => E.skills.some(s => s.id === id))), g + ': every topic skill exists');
  ok(Object.entries(X.lessons).every(([s, l]) => E.lessons[s] === l), g + ': lessons at their calendar level (' + Object.keys(X.lessons).map(s => E.lessons[s]).join(', ') + ')');
  ok(E.skills.filter(s => s.levels.length).every(s => s.ccss), g + ': every ladder skill has its Common Core code');
}

(async () => {
  const b = await chromium.launch(), errs = [];
  const page = async () => { const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); p.on('pageerror', e => errs.push(e.message)); return p; };
  const S = (p, fn) => p.evaluate(f => new Function('r', f)(document.querySelector('#nfRoot').shadowRoot), fn);
  for (const [slug, lv, topic] of [['g3-round-to-the-nearest-10', 1, 'Round to 10 and 100'], ['g3-6-times-table-and-division-facts', 5, 'Add and subtract within 1,000'],
      ['pk-1-more', 3, 'Count the dots (to 5)'], ['k-number-bonds-to-10', 11, 'Add and subtract within 10'], ['g1-bonds-to-10', 3, 'Bonds to 100 with 10s'], ['g2-add-and-subtract-100s', 3, 'Add and subtract within 1,000'], ['g4-multiply-by-10-100-and-1000', 3, 'bonds to 1,000'], ['g5-fractions-as-division', 8, 'Divide with unit fractions']]) {
    const p = await page();
    await p.goto(`${B}/lessons/${slug}/?layout=aplus&bar=simple&nf=1`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => { const r = document.querySelector('#nfRoot'); return r && r.shadowRoot && r.shadowRoot.querySelector('.nftopic'); }, null, { timeout: 15000 }).catch(() => {});
    const t = await S(p, "const t = r.querySelector('.nftopic'); return t ? t.innerText : ''");
    const head = await S(p, "return [...r.children].map(x => x.innerText || '').join(' ')");
    ok(t.includes(topic), slug + ': topic strip "' + topic + '" (got ' + t.replace(/\n/g, ' / ') + ')');
    ok(head.includes('Level ' + lv + ' of 18'), slug + ': Level ' + lv);
    await S(p, "r.querySelector('[data-act=topic]').click()"); await p.waitForTimeout(300);
    ok(await S(p, "return /Back to the ladder/.test(r.querySelector('.nftopic').innerText) && /own pick/.test([...r.children].map(x => x.innerText || '').join(' '))"), slug + ': Use the topic facts makes the topic the pick');
    await p.close();
  }
  // print: the strip in the foot (nfprint opt.topic)
  const p = await page();
  await p.goto(`${B}/lessons/player/fluency/index.json`);
  await p.addScriptTag({ url: `${B}/lessons/player/nfprint.js` });
  const r = await p.evaluate(D => {
    const NP = window.AwsajNFPrint, pick = [{ name: 'Level 5', level: 5, facts: D.levels[4].facts }];
    const one = topic => { const d = NP.doc('across', pick, { count: 30, key: true, code: 1234, topic }); const f = document.createElement('iframe'); f.style.cssText = 'width:900px;height:1300px'; document.body.appendChild(f); f.contentDocument.write(d.html); f.contentDocument.close(); return f; };
    const a = one(null), t = one({ name: 'Area facts', weeks: 'Weeks 20-22', ex: ['4 rows of 6 squares = ___ squares'] });
    const h = f => f.contentDocument.querySelector('.foot').getBoundingClientRect().height;
    return { hA: h(a), hT: h(t), tw: t.contentDocument.querySelectorAll('.foot .tw').length, nA: a.contentDocument.querySelectorAll('.foot .tw').length, dash: /—/.test(t.contentDocument.body.innerText) };
  }, D);
  ok(r.tw === 2 && r.nA === 0, 'topic strip on the sheet and its key, none without a topic');
  ok(Math.abs(r.hA - r.hT) < 1, 'the foot is no taller with the strip (' + r.hA + ' vs ' + r.hT + ')');
  ok(!r.dash, 'no em dash on the sheet');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`nf_ccss_ladder: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
